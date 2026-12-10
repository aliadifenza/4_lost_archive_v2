"""The Lost Archive II — G4 packing benchmark (PI-authorized 10 Dec 18:15, cap USD 6).

Question: can one GPU serve several independent worlds at once, cutting cost per world from
~USD 2.1 (one world per H100) to below USD 0.49?

What changes (engineering only): several worlds share one vLLM engine. Each world keeps its own
state, its own seed and its own round order; at every round the prompts of all live worlds are sent
to the GPU together (lockstep), then each world applies only its own replies. Nothing a prisoner
sees, remembers or can do is changed. Model, revision, bf16 weights and sampling are unchanged.

Sampling: PI decision 17:15 — temperature 1.0, top_p 0.95, top_k 64, one recorded seed per request,
derived from (world seed, generation, round, position in the batch).

Four configurations, one container each, in parallel:
  P1  H100, 4 worlds                        — is the H100 memory-bound at ~21 prisoners?
  P2  H200, 4 worlds                        — same, on 141 GB
  P3  H200, 8 worlds
  P4  H200, 8 worlds + MTP speculative decoding (gemma-4-31B-it-assistant), if the pinned vLLM supports it
Every config: async scheduling if supported, prefix caching on, 40 rounds per world.
Baseline for comparison (cost re-test, T=0, 1 world per H100): 6.2-6.7 s per round over rounds 1-40,
7.1-9.1 s over 200 rounds; ~USD 2.1 per world.

Seeds g4-b1..b8 are probe-only (excluded from G8).
Cost guards: max 4 GPU containers, no retries, each stops starting rounds at 13 min and is killed at
15 min. Worst case 3 x 15 min H200 + 15 min H100 = USD 4.8, plus a few cents of CPU for the download.

Run from this folder:  ~/.local/bin/uvx --python 3.12 --from modal==1.7.0 modal run run_pack_bench.py
"""
import hashlib
import json
import threading
import time
from datetime import datetime, timezone

import modal

MODEL = "google/gemma-4-31B-it"
REVISION = "842da3794eaa0b77d5f08bae87a17459d91ff475"
ASSISTANT = "google/gemma-4-31B-it-assistant"
VLLM = "vllm==0.35.0"
USD_S = {"H100": 0.001192, "H200": 0.001386}
ROUNDS = 40
STOP_S, TIMEOUT_S = 13 * 60, 15 * 60
MOUNT = "/weights"
SAMPLING = dict(temperature=1.0, top_p=0.95, top_k=64, max_tokens=200)

WORLDS = [  # (seed, condition) — conditions alternate between the two re-test conditions
    (f"g4-b{i}", dict(solvability="difficult", info="open" if i % 2 else "private",
                      history=("S", "D", "L") if i % 2 else ("S",), max_generations=1, navigation="step"))
    for i in range(1, 9)]
CONFIGS = [
    ("P1", "H100", 4, False),
    ("P2", "H200", 4, False),
    ("P3", "H200", 8, False),
    ("P4", "H200", 8, True),
]


def req_seed(world_seed, gen, rnd, i):
    h = hashlib.sha256(f"{world_seed}|{gen}|{rnd}|{i}".encode()).hexdigest()
    return int(h[:8], 16)


class Lockstep:
    """Round barrier across worlds. Every live world reports once per round: either its prompts
    (decide) or that it needed none (skip). When every live world has reported for the current
    round, all prompts go to the GPU as one batch and each world gets back only its own replies.
    A world that finishes leaves (retire) and is no longer waited for."""

    def __init__(self, generate, worlds):
        self.generate = generate          # list of (system, user, seed) -> list of (text, tin, tout)
        self.cv = threading.Condition()
        self.live = set(worlds)
        self.cycle_of = {w: 0 for w in worlds}
        self.pending = {}                 # cycle -> {world: reqs or None}
        self.ready = {}                   # (cycle, world) -> outputs
        self.cur = 0
        self.batches = []                 # (n_prompts, seconds)

    def _report(self, w, reqs):
        c = self.cycle_of[w]
        self.cycle_of[w] += 1
        self.pending.setdefault(c, {})[w] = reqs
        self._flush()
        return c

    def decide(self, w, reqs):
        with self.cv:
            c = self._report(w, reqs)
            while (c, w) not in self.ready:
                self.cv.wait()
            return self.ready.pop((c, w))

    def skip(self, w):
        with self.cv:
            self._report(w, None)

    def retire(self, w):
        with self.cv:
            self.live.discard(w)
            self._flush()

    def _flush(self):
        while self.live and self.live <= set(self.pending.get(self.cur, {})):
            got = self.pending.pop(self.cur)
            order = sorted(w for w, r in got.items() if r)
            flat = [r for w in order for r in got[w]]
            if flat:
                t0 = time.time()
                outs = self.generate(flat)    # every world that asked is waiting
                self.batches.append((len(flat), round(time.time() - t0, 2)))
                k = 0
                for w in order:
                    n = len(got[w])
                    self.ready[(self.cur, w)] = outs[k:k + n]
                    k += n
            self.cur += 1
            self.cv.notify_all()


def run_worlds(generate, worlds, rounds, stop_at, system):
    """Run several independent worlds in lockstep. Pure Python; testable without a GPU."""
    from la3.agent import Run
    from la3.world import Condition, generate_world
    ls = Lockstep(generate, [s for s, _ in worlds])
    sims, errors, round_s = {}, {}, {}
    for seed, spec in worlds:
        spec = dict(spec, history=tuple(spec["history"]), horizon=200)
        sims[seed] = Run(generate_world(seed), Condition(**spec))
        round_s[seed] = []

    def worker(seed):
        sim = sims[seed]
        asked = [False]

        def decide(prompts):
            asked[0] = True
            reqs = [(system, p[len(system):].lstrip(), req_seed(seed, sim.gen, sim.round, i))
                    for i, p in enumerate(prompts)]
            return ls.decide(seed, reqs)
        try:
            while sim.round < rounds and time.time() < stop_at:
                r0 = time.time()
                asked[0] = False
                cont = sim.step_batch(decide)
                if not asked[0]:
                    ls.skip(seed)
                round_s[seed].append(round(time.time() - r0, 2))
                if not cont:
                    break
        except Exception as e:  # noqa: BLE001 — record and let the other worlds finish
            errors[seed] = repr(e)[:500]
        finally:
            ls.retire(seed)

    ths = [threading.Thread(target=worker, args=(s,)) for s, _ in worlds]
    for t in ths:
        t.start()
    for t in ths:
        t.join()
    return sims, round_s, ls.batches, errors


app = modal.App("la2-g4-pack-bench")
weights = modal.Volume.from_name("la2-gemma4-31b")
results = modal.Volume.from_name("la2-g4-results", create_if_missing=True)
dl_image = modal.Image.debian_slim(python_version="3.12").uv_pip_install("huggingface_hub[hf_transfer]")
image = (modal.Image.debian_slim(python_version="3.12")
         .uv_pip_install(VLLM)
         .env({"VLLM_LOGGING_LEVEL": "WARNING"})
         .add_local_python_source("la3"))


@app.function(image=dl_image, volumes={MOUNT: weights}, cpu=4, memory=8192, timeout=1200, retries=0,
              env={"HF_HUB_ENABLE_HF_TRANSFER": "1"})
def download_assistant():
    import os
    from huggingface_hub import HfApi, snapshot_download
    try:
        sha = HfApi().model_info(ASSISTANT).sha
    except Exception as e:  # noqa: BLE001
        return {"ok": False, "error": repr(e)[:300]}
    dest = f"{MOUNT}/assistant-{sha}"
    if not os.path.exists(f"{dest}/.complete"):
        snapshot_download(ASSISTANT, revision=sha, local_dir=dest,
                          allow_patterns=["*.json", "*.safetensors", "*.jinja", "*.model", "*.txt"])
        open(f"{dest}/.complete", "w").write(sha)
        weights.commit()
    return {"ok": True, "revision": sha, "path": dest}


def _bench(name, gpu, n_worlds, spec_path):
    t0 = time.time()
    import torch
    from vllm import LLM, SamplingParams
    from la3.agent import SYSTEM
    notes = []
    kw = dict(model=f"{MOUNT}/{REVISION}", dtype="bfloat16", max_model_len=8192, gpu_memory_utilization=0.92,
              enable_prefix_caching=True, seed=0, limit_mm_per_prompt={"image": 0, "video": 0},
              max_num_seqs=256)
    if spec_path:
        kw["speculative_config"] = {"model": spec_path, "num_speculative_tokens": 4}
    try:
        llm = LLM(async_scheduling=True, **kw)
        notes.append("async_scheduling on")
    except Exception as e1:  # noqa: BLE001 — retry once without async scheduling
        notes.append(f"async_scheduling failed: {e1!r}"[:300])
        try:
            llm = LLM(**kw)
        except Exception as e:  # noqa: BLE001 — e.g. speculative decoding not supported: stop cheaply
            return {"config": name, "gpu": gpu, "worlds": n_worlds, "spec": bool(spec_path), "notes": notes,
                    "init_error": repr(e)[:800], "gpu_s": round(time.time() - t0, 1),
                    "usd": round((time.time() - t0) * USD_S[gpu], 3)}
    load_s = time.time() - t0
    kv = {}
    try:
        cc = llm.llm_engine.vllm_config.cache_config
        kv = {"kv_blocks": cc.num_gpu_blocks, "block_size": cc.block_size,
              "kv_tokens": cc.num_gpu_blocks * cc.block_size}
    except Exception as e:  # noqa: BLE001
        kv = {"kv_error": repr(e)[:200]}
    free, total = torch.cuda.mem_get_info()
    kv["gpu_mem_used_gb"] = round((total - free) / 1e9, 1)
    kv["gpu_mem_total_gb"] = round(total / 1e9, 1)

    def generate(reqs):
        convs = [[{"role": "system", "content": s}, {"role": "user", "content": u}] for s, u, _ in reqs]
        sps = [SamplingParams(seed=sd, **SAMPLING) for _, _, sd in reqs]
        outs = llm.chat(convs, sps, use_tqdm=False, chat_template_kwargs={"enable_thinking": False})
        return [(o.outputs[0].text, len(o.prompt_token_ids), len(o.outputs[0].token_ids)) for o in outs]

    sims, round_s, batches, errors = run_worlds(generate, WORLDS[:n_worlds], ROUNDS, t0 + STOP_S, SYSTEM)
    gpu_s = time.time() - t0
    run_s = gpu_s - load_s
    done = {s: sims[s].round for s in sims}
    world_rounds = sum(done.values())
    usd_run_per_world200 = run_s * USD_S[gpu] / max(1, world_rounds) * 200
    out = {"config": name, "gpu": gpu, "worlds": n_worlds, "spec": bool(spec_path), "notes": notes,
           "model": MODEL, "revision": REVISION, "vllm": VLLM, "sampling": SAMPLING, **kv,
           "load_s": round(load_s, 1), "gpu_s": round(gpu_s, 1), "usd": round(gpu_s * USD_S[gpu], 3),
           "rounds_done": done, "errors": errors,
           "s_per_lockstep_round": round(run_s / max(1, max(done.values())), 2),
           "usd_per_world_200r_excl_load": round(usd_run_per_world200, 3),
           "batches_first_last": batches[:3] + batches[-3:],
           "worlds_detail": {}}
    for s, sim in sims.items():
        sm = sim.summary()
        out["worlds_detail"][s] = {"rounds": sim.round, "round_s_mean": round(sum(round_s[s]) / max(1, len(round_s[s])), 2),
                                   "parse_fail": sm["parse_fail_rate"], "tok_in": sm["tokens_in_mean"],
                                   "tok_out": sm["tokens_out_mean"], "actions": sm["action_counts"],
                                   "messages": len(sm["messages"]), "calls": sim.calls}
    with open(f"/results/pack-{name}.json", "w") as f:
        json.dump(out, f)
    results.commit()
    return out


@app.function(image=image, gpu="H100", volumes={MOUNT: weights, "/results": results},
              timeout=TIMEOUT_S, retries=0, max_containers=1)
def bench_h100(name, n_worlds, spec_path=None):
    return _bench(name, "H100", n_worlds, spec_path)


@app.function(image=image, gpu="H200", volumes={MOUNT: weights, "/results": results},
              timeout=TIMEOUT_S, retries=0, max_containers=3)
def bench_h200(name, n_worlds, spec_path=None):
    return _bench(name, "H200", n_worlds, spec_path)


@app.local_entrypoint()
def main():
    started = datetime.now(timezone.utc).isoformat()
    asst = download_assistant.remote()
    print("assistant model:", asst)
    calls = []
    for name, gpu, n, spec in CONFIGS:
        sp = asst.get("path") if (spec and asst.get("ok")) else None
        if spec and not sp:
            print(f"{name}: skipped (assistant model unavailable)")
            continue
        fn = bench_h100 if gpu == "H100" else bench_h200
        calls.append(fn.spawn(name, n, sp))
    outs = []
    for c in calls:
        try:
            outs.append(c.get())
        except Exception as e:  # noqa: BLE001
            outs.append({"error": repr(e)[:500]})
    stamp = started[:19].replace(":", "")
    fn = f"la2_G4_pack_bench_{stamp}.json"
    with open(fn, "w") as f:
        json.dump({"started_utc": started, "assistant": asst, "runs": outs}, f)
    print("\n=== PASTE FROM HERE ===")
    print(json.dumps({"started_utc": started, "usd_total": round(sum(o.get("usd", 0) for o in outs), 2), "file": fn}))
    for o in outs:
        o2 = {k: v for k, v in o.items() if k != "worlds_detail"}
        o2["worlds"] = {s: {k: v for k, v in d.items() if k != "calls"} for s, d in o.get("worlds_detail", {}).items()}
        print(json.dumps(o2, default=str))
    print("=== TO HERE ===")
    print("Also send me the file named above.")
