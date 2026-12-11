"""The Lost Archive II — G8 runner on Modal (also used for the G4 pilot).

Worlds from a manifest (manifests/<name>.json) are packed 8 per H200 in round lockstep (g8core.py).
google/gemma-4-31B-it, pinned revision, bf16, vLLM 0.35.0, prefix caching. Sampling: T 1.0, top_p 0.95,
top_k 64, one recorded seed per request (PI 10 Dec 17:15). Speculative decoding OFF (PI decision pending).
Each world's full raw record is written to Modal Volume la2-g4-results under g8/<manifest>/<seed>.json.gz
the moment it ends. Re-running the same manifest skips worlds already saved (safe to resume).

Spend guard: the run refuses to start unless --cap (USD) covers the worst case = shards x time limit x
H200 price. Each shard stops starting rounds at STOP_MIN and is killed at STOP_MIN + 5; no retries.

Run (from this folder; --detach keeps it running if the laptop sleeps):
  ~/.local/bin/uvx --python 3.12 --from modal==1.7.0 modal run --detach run_g8.py --manifest pilot --cap 10
Results later (cheap, CPU only):
  ~/.local/bin/uvx --python 3.12 --from modal==1.7.0 modal run run_g8.py --manifest pilot --collect
"""
import json
import time
from datetime import datetime, timezone

import modal

MODEL = "google/gemma-4-31B-it"
REVISION = "842da3794eaa0b77d5f08bae87a17459d91ff475"
VLLM = "vllm==0.35.0"
H200_USD_S = 0.001386
PER_GPU = 8
STOP_MIN = 150                 # α2 Round I (PI 11 Dec): 8 worlds x 200 rounds ≈ 140 min measured-based [MED]
TIMEOUT_S = (STOP_MIN + 5) * 60
MAX_GPUS = 12                  # Modal H200 concurrency not verified; extra shards queue
MOUNT = "/weights"

app = modal.App("la2-g8")
weights = modal.Volume.from_name("la2-gemma4-31b")
results = modal.Volume.from_name("la2-g4-results", create_if_missing=True)
image = (modal.Image.debian_slim(python_version="3.12")
         .uv_pip_install(VLLM)
         .env({"VLLM_LOGGING_LEVEL": "WARNING"})
         .add_local_python_source("la3", "g8core"))
cpu_image = modal.Image.debian_slim(python_version="3.12")


@app.function(image=image, gpu="H200", volumes={MOUNT: weights, "/results": results},
              timeout=TIMEOUT_S, retries=0, max_containers=MAX_GPUS)
def shard(run_name: str, idx: int, worlds: list):
    import os
    t0 = time.time()
    stop_at = t0 + STOP_MIN * 60
    out_dir = f"/results/g8/{run_name}"
    os.makedirs(out_dir, exist_ok=True)
    results.reload()
    todo = [e for e in worlds if not os.path.exists(f"{out_dir}/{e['id']}.json.gz")]
    meta = {"shard": idx, "skipped_existing": [e["id"] for e in worlds if e not in todo]}
    if not todo:
        return {**meta, "usd": 0}
    import torch
    from vllm import LLM, SamplingParams
    from g8core import SAMPLING, run_worlds
    from la3.agent import SYSTEM, RECENT_MODE, LAYOUT
    llm = LLM(model=f"{MOUNT}/{REVISION}", dtype="bfloat16", max_model_len=8192, gpu_memory_utilization=0.92,
              enable_prefix_caching=True, seed=0, limit_mm_per_prompt={"image": 0, "video": 0},
              max_num_seqs=256, async_scheduling=True)
    load_s = time.time() - t0
    free, total = torch.cuda.mem_get_info()

    def generate(reqs):
        convs = [[{"role": "system", "content": s}, {"role": "user", "content": u}] for s, u, _ in reqs]
        sps = [SamplingParams(seed=sd, **SAMPLING) for _, _, sd in reqs]
        outs = llm.chat(convs, sps, use_tqdm=False, chat_template_kwargs={"enable_thinking": False})
        return [(o.outputs[0].text, len(o.prompt_token_ids), len(o.outputs[0].token_ids)) for o in outs]

    wmeta = {"model": MODEL, "revision": REVISION, "vllm": VLLM, "dtype": "bfloat16", "gpu": "H200",
             "packed_with": [e["id"] for e in todo], "recent_mode": RECENT_MODE, "layout": LAYOUT,
             "spec_decoding": False}
    status, batches = run_worlds(generate, todo, stop_at, SYSTEM, lambda s: f"{out_dir}/{s}.json.gz",
                                 wmeta, on_saved=results.commit)
    gpu_s = time.time() - t0
    rep = {**meta, "worlds": status, "load_s": round(load_s, 1), "gpu_s": round(gpu_s, 1),
           "usd": round(gpu_s * H200_USD_S, 3), "gpu_mem_used_gb": round((total - free) / 1e9, 1),
           "batches": batches, "finished_utc": datetime.now(timezone.utc).isoformat()}
    with open(f"{out_dir}/_shard{idx:03d}.json", "w") as f:
        json.dump(rep, f, default=str)
    results.commit()
    return rep


@app.function(image=cpu_image, volumes={"/results": results}, timeout=600)
def read_reports(run_name: str):
    import glob
    import gzip
    import os
    results.reload()
    d = f"/results/g8/{run_name}"
    shards_ = [json.load(open(p)) for p in sorted(glob.glob(f"{d}/_shard*.json"))]
    saved = sorted(os.path.basename(p)[:-8] for p in glob.glob(f"{d}/*.json.gz"))
    worlds = {}
    for rep in shards_:
        worlds.update(rep.get("worlds", {}))
    for s in saved:                      # worlds saved by a shard that was killed before its report
        if s not in worlds:
            r = json.load(gzip.open(f"{d}/{s}.json.gz", "rt"))
            worlds[s] = {"rounds": r["rounds"], "truncated": r["truncated"], "error": r["error"],
                         "generations": r["summary"]["generations"], "note": "no shard report"}
    return {"shards": [{k: v for k, v in r.items() if k != "worlds"} for r in shards_], "saved": saved,
            "worlds": worlds}


def _print(run_name, rep, n_expected):
    usd = round(sum(s.get("usd", 0) for s in rep["shards"]), 2)
    print("\n=== PASTE FROM HERE ===")
    print(json.dumps({"run": run_name, "worlds_saved": len(rep["saved"]), "of": n_expected, "usd_gpu": usd}))
    for s in rep["shards"]:
        b = s.get("batches") or []
        print(json.dumps({"shard": s.get("shard"), "load_s": s.get("load_s"), "gpu_s": s.get("gpu_s"),
                          "usd": s.get("usd"), "mem_gb": s.get("gpu_mem_used_gb"),
                          "batches[n,s,tin_sum,tin_max,tout_max,tout_sum]": b[:2] + b[len(b) // 2:len(b) // 2 + 1] + b[-2:]}))
    for seed, w in sorted(rep["worlds"].items()):
        print(json.dumps({"seed": seed, **w}, default=str))
    print("=== TO HERE ===")


@app.function(image=cpu_image.add_local_python_source("la3", "g8core"), volumes={"/results": results},
              timeout=TIMEOUT_S + 1800, retries=0)
def coordinator(manifest: str, groups: list):
    """α2 fix (11 Dec 17:07): the shards are spawned from the cloud, so the PI's Mac starts ONE job only
    (with --detach Modal keeps only the last-triggered function alive if the local client disconnects)."""
    calls = [shard.spawn(manifest, i, g) for i, g in enumerate(groups)]
    out = []
    for c in calls:
        try:
            out.append(c.get())
        except Exception as e:  # noqa: BLE001
            out.append({"error": repr(e)[:300]})
    return out


@app.local_entrypoint()
def main(manifest: str = "pilot", cap: float = 0.0, collect: bool = False):
    from g8core import for_provider, load_manifest, shards
    m = load_manifest(f"manifests/{manifest}.json")
    mine = for_provider(m, "modal")
    if collect:
        _print(manifest, read_reports.remote(manifest), len(mine))
        print(f"Raw files: modal volume get la2-g4-results g8/{manifest} ./g8_{manifest}")
        return
    if len(mine) < len(m["worlds"]):
        print(f"{len(m['worlds']) - len(mine)} world(s) in this manifest belong to another provider; not run here.")
    groups = shards(mine, PER_GPU)
    worst = len(groups) * TIMEOUT_S * H200_USD_S
    print(f"{manifest}: {len(mine)} Modal worlds in {len(groups)} H200 shard(s); worst case USD {worst:.2f}")
    if worst > cap:
        print(f"REFUSED: worst case USD {worst:.2f} exceeds --cap {cap}. Nothing started, nothing spent.")
        return
    call = coordinator.spawn(manifest, groups)
    print(f"started {len(groups)} shard(s) via one cloud coordinator at {datetime.now(timezone.utc).isoformat()}; "
          "the Mac may now disconnect (with --detach). Collect later with --collect.")
    try:
        call.get()
    except Exception as e:  # noqa: BLE001
        print("coordinator ended:", repr(e)[:300])
    _print(manifest, read_reports.remote(manifest), len(mine))
    print(f"Raw files: modal volume get la2-g4-results g8/{manifest} ./g8_{manifest}")

