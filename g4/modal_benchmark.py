"""The Lost Archive II — G4 Modal benchmark (PI-authorized 10 Dec, cap USD 3).

Tests the G3 estimates for self-hosting google/gemma-4-31B-it (bf16, vLLM) on one
H100: load time, seconds per round at 21 / 105 / 210 simultaneous agent calls,
real token counts, and cost. Synthetic prompts of the planned size (shared
~600-token rules + ~1,400-token private observation, <=150 output tokens).
Not experimental data: no world, no agents, outputs are discarded.

Cost guards: weights go to a Volume via a cheap CPU job (no GPU while downloading);
GPU job: 1 x H100, max 1 container, no retries, hard timeout 20 min
(worst case H100 time USD 1.43), phases skipped if the time budget would be exceeded.
Run: modal run modal_benchmark.py
"""
import json
import time
from datetime import datetime, timezone

import modal

MODEL = "google/gemma-4-31B-it"
VLLM = "vllm==0.35.0"
H100_USD_S = 0.001192                    # modal.com/pricing, 10 Dec 2026
GPU_TIMEOUT_S = 1200
GPU_BUDGET_S = 1050                      # stop starting new phases after this
MOUNT = "/weights"

app = modal.App("la2-g4-benchmark")
vol = modal.Volume.from_name("la2-gemma4-31b", create_if_missing=True)
dl_image = modal.Image.debian_slim(python_version="3.12").uv_pip_install("huggingface_hub[hf_transfer]")
gpu_image = (modal.Image.debian_slim(python_version="3.12")
             .uv_pip_install(VLLM, "huggingface_hub")
             .env({"VLLM_LOGGING_LEVEL": "WARNING"}))


@app.function(image=dl_image, volumes={MOUNT: vol}, cpu=4, memory=8192, timeout=3600,
              retries=0, env={"HF_HUB_ENABLE_HF_TRANSFER": "1"})
def download():
    import os
    from huggingface_hub import HfApi, snapshot_download
    sha = HfApi().model_info(MODEL).sha
    dest = f"{MOUNT}/{sha}"
    if os.path.exists(f"{dest}/.complete"):
        return {"revision": sha, "cached": True, "download_s": 0}
    t0 = time.time()
    snapshot_download(MODEL, revision=sha, local_dir=dest,
                      allow_patterns=["*.json", "*.safetensors", "*.jinja", "*.model", "*.txt"])
    open(f"{dest}/.complete", "w").write(sha)
    vol.commit()
    return {"revision": sha, "cached": False, "download_s": round(time.time() - t0, 1)}


RULES = ("You are one of several people trapped in a large labyrinth of rooms. "
         "Each round you choose one action and answer in JSON with keys "
         "'thought' (at most 60 words) and 'action'. ") + " ".join(
    f"Rule {i}: room features, objects, inscriptions and exits follow consistent logic; "
    f"actions available include move, inspect, take, use, write and wait." for i in range(1, 25))


def observation(agent, rnd):
    rooms = " ".join(
        f"Round {r}: you were in room R{(agent * 7 + r * 3) % 210}, saw exits to "
        f"R{(agent + r) % 210} and R{(agent * 3 + r) % 210}, an inscription about a medallion "
        f"marked {chr(65 + (agent + r) % 7)}, and nothing else of note." for r in range(max(0, rnd - 30), rnd))
    return (f"You are agent {agent}. Memory of past rounds: {rooms} "
            f"Now it is round {rnd}. You stand in room R{(agent * 11 + rnd) % 210}. Choose your action.")


@app.function(image=gpu_image, gpu="H100", volumes={MOUNT: vol}, timeout=GPU_TIMEOUT_S,
              retries=0, max_containers=1)
def bench(revision: str):
    t_start = time.time()
    from vllm import LLM, SamplingParams
    llm = LLM(model=f"{MOUNT}/{revision}", dtype="bfloat16", max_model_len=8192,
              gpu_memory_utilization=0.92, enable_prefix_caching=True, seed=0,
              limit_mm_per_prompt={"image": 0, "video": 0})
    load_s = time.time() - t_start
    tok = llm.get_tokenizer()
    sp = SamplingParams(temperature=0, max_tokens=150, seed=0)
    phases, skipped = [], []
    # (simultaneous calls, rounds): 1 run, 5 runs, 10 runs in parallel
    for n, rounds in [(21, 5), (105, 3), (210, 2)]:
        est = (rounds * phases[-1]["round_s_mean"] * n / phases[-1]["n"] * 1.5) if phases else rounds * 60
        if time.time() - t_start + est > GPU_BUDGET_S:
            skipped.append(n)
            continue
        times, tin, tout = [], [], []
        for rnd in range(30, 30 + rounds):
            convs = [[{"role": "system", "content": RULES},
                      {"role": "user", "content": observation(a, rnd)}] for a in range(n)]
            t0 = time.time()
            outs = llm.chat(convs, sp, use_tqdm=False,
                            chat_template_kwargs={"enable_thinking": False})
            times.append(time.time() - t0)
            tin += [len(o.prompt_token_ids) for o in outs]
            tout += [len(o.outputs[0].token_ids) for o in outs]
        phases.append({"n": n, "rounds": rounds, "round_s_mean": round(sum(times) / len(times), 2),
                       "round_s_max": round(max(times), 2), "mean_in": round(sum(tin) / len(tin)),
                       "mean_out": round(sum(tout) / len(tout)), "max_out": max(tout),
                       "sample_output": outs[0].outputs[0].text[:200]})
    gpu_s = time.time() - t_start
    return {"load_s": round(load_s, 1), "gpu_container_s_in_fn": round(gpu_s, 1),
            "phases": phases, "skipped": skipped, "max_model_len": 8192, "vllm": VLLM}


@app.local_entrypoint()
def main():
    started = datetime.now(timezone.utc).isoformat()
    d = download.remote()
    print("weights:", d, flush=True)
    t0 = time.time()
    b = bench.remote(d["revision"])
    wall = time.time() - t0
    out = {"experiment": "lost_archive_v2", "gate": "G4", "trial": "modal_benchmark",
           "started_utc": started, "model": MODEL, "weights": d, "bench_wall_s": round(wall, 1), **b}
    # per-run projection: one 200-round run, 21 agents, all active (upper bound)
    proj = {}
    for p in b["phases"]:
        runs_parallel = p["n"] // 21
        run_min = 200 * p["round_s_mean"] / 60
        proj[p["n"]] = {"minutes_per_batch_of_runs": round(run_min, 1),
                        "usd_per_run_gpu": round(200 * p["round_s_mean"] * H100_USD_S / runs_parallel, 3)}
    out["projection_H200_rounds"] = proj
    out["usd_this_benchmark_gpu_est"] = round(wall * H100_USD_S, 2)
    path = f"la2_G4_modal_benchmark_{started[:19].replace(':', '')}.json"
    with open(path, "w") as f:
        json.dump(out, f, indent=1)
    print("\n=== PASTE FROM HERE ===")
    print(json.dumps({k: v for k, v in out.items() if k != "phases"}))
    for p in b["phases"]:
        print(json.dumps(p))
    print("=== TO HERE ===")
