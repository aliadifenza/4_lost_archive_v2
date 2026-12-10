"""The Lost Archive II — G4 cost re-test on Modal (la3 world), PI-authorized 10 Dec 16:57/16:58, cap USD 12.
Matched pairs: same seed in normal navigation and in walk_to, to measure cost per world and the walk_to saving.
Adapted from g4/probe/probe.py (earlier probes). Run 1 (seeds g4-p1..p4, 210 rooms): PI-authorized
10 Dec 09:43, cap USD 10. Run 2 (seeds g4-p5..p8, 105 rooms, adjustment 01): needs separate PI authorization.

Four exploratory runs in parallel, one H100 each, google/gemma-4-31B-it (bf16, vLLM,
pinned HF revision), temperature 0, 21 agents, horizon 200, new probe-only seeds
(g4-p*; excluded from G8). Cost guards: max 4 containers, no retries, each run stops
starting new rounds after 29 min and is killed at 31 min (worst case ~4 x USD 2.2).

Run from this folder:  uvx --python 3.12 --from modal==1.7.0 modal run probe.py
"""
import copy
import json
import time
from datetime import datetime, timezone

import modal

MODEL = "google/gemma-4-31B-it"
REVISION = "842da3794eaa0b77d5f08bae87a17459d91ff475"     # pinned at the 10 Dec benchmark
VLLM = "vllm==0.35.0"
H100_USD_S = 0.001192
STOP_S, TIMEOUT_S = 34 * 60, 36 * 60   # worst case 4 x 36 min x H100 = USD 10.3
MOUNT = "/weights"

RUNS = [  # seeds g4-c* (probe-only, excluded from G8)
    ("g4-c1", dict(solvability="difficult", info="open", history=("S", "D", "L"), max_generations=1, navigation="step")),
    ("g4-c1", dict(solvability="difficult", info="open", history=("S", "D", "L"), max_generations=1, navigation="walk")),
    ("g4-c2", dict(solvability="difficult", info="private", history=("S",), max_generations=1, navigation="step")),
    ("g4-c2", dict(solvability="difficult", info="private", history=("S",), max_generations=1, navigation="walk")),
]

app = modal.App("la2-g4-cost-retest")
weights = modal.Volume.from_name("la2-gemma4-31b")
results = modal.Volume.from_name("la2-g4-results", create_if_missing=True)
image = (modal.Image.debian_slim(python_version="3.12")
         .uv_pip_install(VLLM)
         .env({"VLLM_LOGGING_LEVEL": "WARNING"})
         .add_local_python_source("la3"))


@app.function(image=image, gpu="H100", volumes={MOUNT: weights, "/results": results},
              timeout=TIMEOUT_S, retries=0, max_containers=4)
def run_one(seed: str, spec: dict, horizon: int = 200):
    t0 = time.time()
    from vllm import LLM, SamplingParams
    from la3.world import Condition, generate_world
    from la3.agent import Run, SYSTEM

    spec = dict(spec)
    spec["history"] = tuple(spec.get("history", ()))
    spec.setdefault("horizon", horizon)
    llm = LLM(model=f"{MOUNT}/{REVISION}", dtype="bfloat16", max_model_len=8192,
              gpu_memory_utilization=0.92, enable_prefix_caching=True, seed=0,
              limit_mm_per_prompt={"image": 0, "video": 0})
    load_s = time.time() - t0
    sp = SamplingParams(temperature=0, max_tokens=200, seed=0)

    def decide(prompts):
        convs = [[{"role": "system", "content": SYSTEM},
                  {"role": "user", "content": p[len(SYSTEM):].lstrip()}] for p in prompts]
        outs = llm.chat(convs, sp, use_tqdm=False, chat_template_kwargs={"enable_thinking": False})
        return [(o.outputs[0].text, len(o.prompt_token_ids), len(o.outputs[0].token_ids)) for o in outs]

    sim = Run(generate_world(seed), Condition(**spec))
    round_s, truncated, samples = [], False, {}
    while True:
        if time.time() - t0 > STOP_S:
            truncated = True
            break
        r0 = time.time()
        cont = sim.step_batch(decide)
        round_s.append(round(time.time() - r0, 2))
        if sim.round in (1, 50, 100, 150) and (sim.gen, sim.round) not in samples:
            act = [a for a in sorted(sim.agents) if sim.agents[a].active]
            if act:
                a0 = act[0]
                saved = copy.deepcopy(sim.minds.get((sim.gen, a0)))
                samples[(sim.gen, sim.round)] = sim.prompt(a0, sim.observe(a0))[-5000:]
                if saved is not None:
                    sim.minds[(sim.gen, a0)] = saved
        if not cont:
            break
    if truncated:
        sim.history.append(sim.generation_summary())
    gpu_s = time.time() - t0
    out = {"seed": seed, "condition": {**spec, "history": list(spec["history"])},
           "model": MODEL, "revision": REVISION, "vllm": VLLM, "temperature": 0, "max_tokens": 200,
           "load_s": round(load_s, 1), "gpu_s": round(gpu_s, 1), "usd_gpu_est": round(gpu_s * H100_USD_S, 3),
           "truncated": truncated, "round_s_mean": round(sum(round_s) / max(1, len(round_s)), 2),
           "round_s": round_s, "summary": sim.summary(), "sample_prompts": {f"g{g}r{r}": t for (g, r), t in samples.items()},
           "calls": sim.calls}
    out["rounds_done"] = sim.round
    out["usd_per_200_rounds"] = round((gpu_s - load_s) * H100_USD_S / max(1, sim.round) * 200 + load_s * H100_USD_S, 3)
    with open(f"/results/{seed}-{spec.get('navigation', 'step')}.json", "w") as f:
        json.dump(out, f)
    results.commit()
    return out


@app.local_entrypoint()
def main():
    started = datetime.now(timezone.utc).isoformat()
    raw = list(run_one.starmap([(s, c) for s, c in RUNS], return_exceptions=True))
    errs = [repr(o)[:500] for o in raw if not isinstance(o, dict)]
    outs = [o for o in raw if isinstance(o, dict)]
    if errs:
        print("FAILED RUNS:", errs)
    stamp = started[:19].replace(":", "")
    with open(f"la2_G4_cost_retest_{stamp}.json", "w") as f:
        json.dump({"started_utc": started, "runs": outs}, f)
    total = sum(o["usd_gpu_est"] for o in outs)
    print("\n=== PASTE FROM HERE ===")
    print(json.dumps({"started_utc": started, "usd_gpu_est_total": round(total, 2),
                      "file": f"la2_G4_cost_retest_{stamp}.json"}))
    for o in outs:
        s = o["summary"]
        print(json.dumps({"seed": o["seed"], "nav": o["condition"].get("navigation"), "rounds": o["rounds_done"],
                          "usd_per_200_rounds": o["usd_per_200_rounds"], "calls": s["calls"],
                          "auto_moves": s.get("auto_moves"), "interrupts": s.get("interrupts_by_cause"),
                          "cond": o["condition"], "truncated": o["truncated"],
                          "round_s": o["round_s_mean"], "usd": o["usd_gpu_est"], "parse_fail": s["parse_fail_rate"],
                          "tok_in": s["tokens_in_mean"], "tok_in_max": s["tokens_in_max"], "tok_out": s["tokens_out_mean"],
                          "first_escape": s["first_escape"], "messages": len(s["messages"]), "actions": s["action_counts"],
                          "generations": [{k: g[k] for k in ("gen", "rounds", "archive_open", "door_open", "escaped", "killed",
                                                            "rooms_inspected_per_agent", "gives", "snatches", "attacks",
                                                            "messages", "max_medallions_held", "events")}
                                          for g in s["generations"]]}, default=str))
    print("=== TO HERE ===")
    print("Also send me the file named above (it holds every agent reply).")
