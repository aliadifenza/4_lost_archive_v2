"""The Lost Archive II — G4 cost re-test on Adaption (PI-authorized 10 Dec 16:57/16:58, cap USD 2).

Same world as the Modal re-test (seed g4-c1, difficult/open, S·D·L), gemma-4-31b-it via the Adaption Responses
API, temperature 0, 40 rounds in each navigation mode ("step" and "walk"), run side by side under one shared
rate limit (48 requests/min, below the account's 50). Measures provider-reported cost and calls per round and
extrapolates to a 200-round world. Exploratory; not experimental data. Standard library only.
Run from this folder:  uv run --python 3.12 --no-project run_retest_adaption.py
"""
from __future__ import annotations

import getpass
import json
import os
import threading
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

from la3.agent import SYSTEM, Run
from la3.world import Condition, generate_world

URL = "https://api.prod.adaptionlabs.ai/api/v1/responses"
MODEL = "gemma-4-31b-it"
ROUNDS, CAP_USD, RPM = 40, 2.00, 48
SPEC = dict(solvability="difficult", info="open", history=("S", "D", "L"), max_generations=1)


class Limiter:
    def __init__(self, rpm):
        self.gap, self.lock, self.next = 60.0 / rpm, threading.Lock(), time.monotonic()

    def wait(self):
        with self.lock:
            now = time.monotonic()
            t = max(now, self.next)
            self.next = t + self.gap
        time.sleep(max(0.0, t - now))


limiter = Limiter(RPM)
spent = {"usd": 0.0, "calls": 0, "retries": 0}
lock = threading.Lock()


def call(key, prompt):
    body = {"model": MODEL, "temperature": 0, "max_output_tokens": 200, "store": False,
            "instructions": SYSTEM, "input": [{"role": "user", "content": prompt[len(SYSTEM):].lstrip()}]}
    data = json.dumps(body).encode()
    for attempt in range(6):
        limiter.wait()
        req = urllib.request.Request(URL, data=data, method="POST",
                                     headers={"authorization": f"Bearer {key}", "content-type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                p = json.loads(r.read().decode())
            u = p.get("usage") or {}
            text = p.get("output_text") or "".join(
                c.get("text", "") for o in p.get("output", []) for c in (o.get("content") or []) if isinstance(c, dict))
            with lock:
                spent["usd"] += float(u.get("cost") or 0)
                spent["calls"] += 1
            return text, u.get("input_tokens", 0), u.get("output_tokens", 0)
        except urllib.error.HTTPError as e:
            with lock:
                spent["retries"] += 1
            if e.code == 429:
                time.sleep(float(e.headers.get("Retry-After", "20")))
                continue
            if e.code >= 500:
                time.sleep(5)
                continue
            return "", 0, 0
        except Exception:
            time.sleep(5)
    return "", 0, 0


def run_world(key, nav, out):
    sim = Run(generate_world("g4-c1"), Condition(navigation=nav, **SPEC))
    t0 = time.time()

    def decide(prompts):
        with ThreadPoolExecutor(max_workers=21) as ex:
            return list(ex.map(lambda p: call(key, p), prompts))

    while sim.round < ROUNDS and spent["usd"] < CAP_USD:
        if not sim.step_batch(decide):
            break
        print(f"  [{nav}] round {sim.round}: {len([c for c in sim.calls])} calls so far, "
              f"USD {spent['usd']:.3f} total", flush=True)
    s = sim.summary()
    cost_world = sum(1 for _ in sim.calls)
    out[nav] = {"rounds": sim.round, "calls": s["calls"], "auto_moves": s.get("auto_moves"),
                "interrupts": s.get("interrupts_by_cause"), "parse_fail": s["parse_fail_rate"],
                "tok_in": s["tokens_in_mean"], "tok_out": s["tokens_out_mean"], "wall_s": round(time.time() - t0),
                "calls_per_round": round(s["calls"] / max(1, sim.round), 2), "summary": s, "calls_raw": sim.calls}


def main():
    key = os.environ.get("ADAPTION_API_KEY") or getpass.getpass("Adaption API key (not shown): ").strip()
    started = datetime.now(timezone.utc).isoformat()
    out = {}
    th = [threading.Thread(target=run_world, args=(key, nav, out)) for nav in ("step", "walk")]
    for t in th:
        t.start()
    for t in th:
        t.join()
    usd = spent["usd"]
    calls = spent["calls"]
    usd_per_call = usd / max(1, calls)
    res = {"started_utc": started, "model": MODEL, "seed": "g4-c1", "rounds_each": ROUNDS, "usd_total": round(usd, 4),
           "calls_total": calls, "retries": spent["retries"], "usd_per_call": round(usd_per_call, 6)}
    for nav in ("step", "walk"):
        o = out.get(nav, {})
        if o:
            res[nav] = {k: o[k] for k in ("rounds", "calls", "calls_per_round", "auto_moves", "interrupts",
                                          "parse_fail", "tok_in", "tok_out", "wall_s")}
            res[nav]["usd_per_200_rounds_est"] = round(o["calls_per_round"] * 200 * usd_per_call, 3)
            res[nav]["minutes_per_200_rounds_at_50rpm"] = round(o["calls_per_round"] * 200 / 50, 1)
    path = os.path.expanduser(f"~/la2_G4_adaption_retest_{started[:19].replace(':', '')}.json")
    with open(path, "w") as f:
        json.dump({**res, "raw": {k: {"summary": v["summary"], "calls": v["calls_raw"]} for k, v in out.items()}},
                  f, default=str)
    print("\n=== ADAPTION: PASTE FROM HERE ===")
    print(json.dumps(res, default=str))
    print(f"file: {path}")
    print("=== TO HERE ===")


if __name__ == "__main__":
    main()
