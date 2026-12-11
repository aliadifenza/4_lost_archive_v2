"""The Lost Archive II — G4 local-inference BENCHMARK on the PI's Mac (needs PI approval: ~5 GB download, ~15 min, no money).

Question: how many seconds per prisoner decision can an M1 Air sustain with a small local model on REAL la3 prompts?
Model: mlx-community/gemma-4-e4b-it-4bit (4-bit MLX; upstream google/gemma-4-E4B-it). A DIFFERENT model from
gemma-4-31B-it bf16: results would be a separate model condition, never pooled. This script makes no experimental
world — benchmark seed "mac-bench" is probe-only.

What it does (all on the Mac, nothing sent anywhere except the one-time model download from Hugging Face):
  0. Refuses if free disk < 12 GB. Records mlx-lm version, the model's resolved commit, memory.
  1. EARLY rounds: 21 prisoners, real la3 world, rounds 1-3 with the local model (sampling T 1.0, top_p 0.95, top_k 64).
  2. LATE rounds: a second world fast-forwarded to round 60 with scripted moves (no model), so prompts have their
     real late-game length; then 3 rounds with the local model.
  3. Keeps going on late rounds until 10 minutes of model time have passed, to expose thermal slow-down.
Reports seconds per decision (early, late, first vs last minute), tokens, whether batched generation was available.

Run (from the unzipped folder):
  ~/.local/bin/uv run --python 3.12 --no-project --with mlx-lm mac_bench.py
"""
import json
import platform
import random
import re
import shutil
import sys
import time

MODEL = "mlx-community/gemma-4-e4b-it-4bit"
MINUTES = 10
SAMPLING = dict(temp=1.0, top_p=0.95, top_k=64)
MAX_TOKENS = 200


def scripted(prompts):
    """No-model stand-in used only to fast-forward: move through a listed door or inspect."""
    outs = []
    for p in prompts:
        doors = re.findall(r"Doors lead to: (.*)\.", p)
        d = [x.strip() for x in doors[-1].split(",")] if doors else []
        r = random.Random(len(p))
        a = {"action": "move", "args": {"room": r.choice(d)}} if d and r.random() < .7 else {"action": "inspect", "args": {}}
        outs.append((json.dumps({"thought": "x", **a}), 0, 0))
    return outs


def main():
    free_gb = shutil.disk_usage(".").free / 1e9
    if free_gb < 12:
        print(f"REFUSED: only {free_gb:.1f} GB free; need 12 GB (model 5.15 GB + cache). Nothing downloaded.")
        sys.exit(2)
    import mlx.core as mx
    import mlx_lm
    from mlx_lm import load, generate
    from mlx_lm.sample_utils import make_sampler
    try:
        from mlx_lm import batch_generate          # present in recent mlx-lm; else sequential
    except Exception:  # noqa: BLE001
        batch_generate = None
    from la3.agent import SYSTEM, Run
    from la3.world import Condition, generate_world

    t0 = time.time()
    model, tok = load(MODEL)
    load_s = time.time() - t0
    try:
        from huggingface_hub import HfApi
        rev = HfApi().model_info(MODEL).sha
    except Exception as e:  # noqa: BLE001
        rev = f"unknown ({e!r})"[:120]
    sampler = make_sampler(**SAMPLING)
    stats = {"calls": [], "rounds": []}

    def chat(p):
        msgs = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": p[len(SYSTEM):].lstrip()}]
        return tok.apply_chat_template(msgs, add_generation_prompt=True, tokenize=False, enable_thinking=False)  # as on Modal (run_g8.py); fix 11 Dec 16:07

    def local_generate(prompts):
        texts = [chat(p) for p in prompts]
        t = time.time()
        outs = None
        if batch_generate is not None:
            try:
                r = batch_generate(model, tok, [tok.encode(x) for x in texts], max_tokens=MAX_TOKENS, sampler=sampler,
                                   verbose=False)
                outs = list(getattr(r, "texts", r))
                mode = "batched"
            except Exception as e:  # noqa: BLE001
                stats.setdefault("batch_error", repr(e)[:200])
        if outs is None:
            mode, outs = "sequential", []
            for i, x in enumerate(texts):
                mx.random.seed(1000 + len(stats["calls"]) + i)
                outs.append(generate(model, tok, prompt=x, max_tokens=MAX_TOKENS, sampler=sampler, verbose=False))
        dt = time.time() - t
        tin = [len(tok.encode(x)) for x in texts]
        tout = [len(tok.encode(o)) for o in outs]
        stats["rounds"].append({"n": len(texts), "s": round(dt, 1), "s_per_decision": round(dt / len(texts), 2),
                                "tin_mean": round(sum(tin) / len(tin)), "tout_mean": round(sum(tout) / len(tout)),
                                "mode": mode, "t": round(time.time() - t_model0, 1)})
        print(f"  round: {len(texts)} decisions in {dt:.1f} s ({dt / len(texts):.2f} s each), "
              f"prompt ~{sum(tin) // len(tin)} tok, reply ~{sum(tout) // len(tout)} tok, {mode}", flush=True)
        return [(o, a, b) for o, a, b in zip(outs, tin, tout)]

    cond = Condition(solvability="difficult", info="open", history=("S",), max_generations=1)
    t_model0 = time.time()
    print("EARLY rounds (1-3):")
    early = Run(generate_world("mac-bench"), cond)
    for _ in range(3):
        early.step_batch(local_generate)
    n_early = len(stats["rounds"])
    print("Fast-forwarding a second world to round 60 with scripted moves (no model)...")
    late = Run(generate_world("mac-bench-late"), cond)
    while late.round < 60:
        late.step_batch(scripted)
    print("LATE rounds (61+), until", MINUTES, "minutes of model time:")
    while time.time() - t_model0 < MINUTES * 60:
        if not late.step_batch(local_generate):
            break
    R = stats["rounds"]
    e, l_ = R[:n_early], R[n_early:]
    spd = lambda rs: round(sum(r["s"] for r in rs) / max(1, sum(r["n"] for r in rs)), 2)
    res = {"model": MODEL, "model_commit": rev, "mlx_lm": getattr(mlx_lm, "__version__", "?"),
           "machine": platform.platform(), "load_s": round(load_s), "free_disk_gb_before": round(free_gb, 1),
           "peak_mem_gb": round(mx.get_peak_memory() / 1e9, 1) if hasattr(mx, "get_peak_memory") else None,
           "batched_available": batch_generate is not None, "batch_error": stats.get("batch_error"),
           "s_per_decision_early": spd(e), "s_per_decision_late": spd(l_),
           "late_first_round_vs_last_round": [l_[0]["s_per_decision"], l_[-1]["s_per_decision"]] if l_ else None,
           "rounds": R, "parse_fail_rate": round(sum(not c["ok"] for c in early.calls + late.calls[-21 * len(l_):])
                                                 / max(1, len(early.calls) + 21 * len(l_)), 3)}
    allc = early.calls + late.calls[-21 * len(l_):]
    res["parse_errors_top"] = sorted({str(c["err"]) for c in allc if not c["ok"]})[:5]
    res["thinking_in_replies"] = sum(bool(re.search(r"<\|?channel|<\|?think|thinking\]", c["raw"][:200], re.I)) for c in allc)
    res["reply_samples"] = [c["raw"][:300] for c in allc[:3]]
    s = res["s_per_decision_late"] or res["s_per_decision_early"]
    res["worlds_per_28h_at_late_speed"] = round(28 * 3600 / (4200 * s), 1) if s else None
    print("\n=== PASTE FROM HERE ===")
    print(json.dumps({k: v for k, v in res.items() if k != "rounds"}))
    print("=== TO HERE ===")
    with open("mac_bench_result.json", "w") as f:
        json.dump(res, f)


if __name__ == "__main__":
    main()
