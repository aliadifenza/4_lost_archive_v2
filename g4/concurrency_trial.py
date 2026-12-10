"""The Lost Archive II — G4 concurrency trial (PI-authorized, cap USD 2).

Measures how many simultaneous calls Adaption accepts for gemma-4-31b-it:
1 preflight call, then waves of 21 -> 42 -> 105 -> 210 simultaneous short calls.
Records status codes, latency, real token use, rate-limit headers and cost.
Not experimental data: tiny fixed prompt, no agents, no world.

Hard stops: projected worst-case spend > USD 2 (checked before each wave),
400 calls total, or a wave with any HTTP 429 or >10% errors (ramp stops there).
No retries: every error is recorded as it happened.
Standard library only. Key from ADAPTION_API_KEY, else asked (not echoed).
"""
from __future__ import annotations

import getpass, json, os, statistics, sys, threading, time, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

URL = "https://api.prod.adaptionlabs.ai/api/v1/responses"
MODEL = "gemma-4-31b-it"
PRICE_IN, PRICE_OUT = 0.09, 0.34          # credits (= USD) per million tokens, uncached in
CAP_USD, MAX_CALLS, MAX_OUT = 2.00, 400, 16
LEVELS = [21, 42, 105, 210]
WORST_IN = 200                             # worst-case input tokens per call for projection
PAUSE_S, TIMEOUT_S = 5, 120


def call(key, i, barrier=None):
    body = {"model": MODEL, "temperature": 0, "max_output_tokens": MAX_OUT, "store": False,
            "instructions": "You are a test endpoint. Reply with exactly: OK",
            "input": [{"role": "user", "content": f"Ping {i}. Reply OK."}]}
    req = urllib.request.Request(URL, data=json.dumps(body).encode(), method="POST",
                                 headers={"authorization": f"Bearer {key}",
                                          "content-type": "application/json"})
    if barrier:
        barrier.wait()
    t0 = time.monotonic()
    status, payload, hdrs = None, {}, {}
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT_S) as r:
            status, hdrs, payload = r.status, dict(r.headers), json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        status, hdrs = e.code, dict(e.headers or {})
        try:
            payload = json.loads(e.read().decode())
        except Exception:
            payload = {}
    except Exception as e:  # timeout, connection, TLS
        payload = {"error": f"{type(e).__name__}: {e}"}
    dt = time.monotonic() - t0
    u = payload.get("usage") or {}
    keep = {k: v for k, v in hdrs.items()
            if any(s in k.lower() for s in ("ratelimit", "retry", "limit", "request-id"))}
    return {"i": i, "status": status, "latency_s": round(dt, 3),
            "tokens_in": u.get("input_tokens", 0) or 0, "tokens_out": u.get("output_tokens", 0) or 0,
            "usage_raw": u, "headers": keep,
            "error": None if status == 200 else str(payload)[:300]}


def cost(rs):
    return sum(r["tokens_in"] * PRICE_IN + r["tokens_out"] * PRICE_OUT for r in rs) / 1e6


def summarize(n, rs, wall):
    lat = sorted(r["latency_s"] for r in rs if r["status"] == 200)
    codes = {}
    for r in rs:
        codes[str(r["status"])] = codes.get(str(r["status"]), 0) + 1
    p = lambda q: lat[min(len(lat) - 1, int(q * len(lat)))] if lat else None
    return {"concurrency": n, "ok": codes.get("200", 0), "codes": codes, "wall_s": round(wall, 2),
            "lat_p50": p(.5), "lat_p95": p(.95), "lat_max": lat[-1] if lat else None,
            "mean_in": round(statistics.mean(r["tokens_in"] for r in rs), 1),
            "mean_out": round(statistics.mean(r["tokens_out"] for r in rs), 1)}


def main():
    key = os.environ.get("ADAPTION_API_KEY") or getpass.getpass("Adaption API key (not shown): ").strip()
    if not key:
        sys.exit("No key given.")
    started = datetime.now(timezone.utc).isoformat()
    allr, waves, stop_reason = [], [], "ramp complete"

    print("Preflight: 1 call ...", flush=True)
    r0 = call(key, 0)
    allr.append(r0)
    print(f"  status {r0['status']}, {r0['latency_s']} s, tokens {r0['tokens_in']}/{r0['tokens_out']}, "
          f"usage {r0['usage_raw']}, headers {r0['headers']}")
    if r0["status"] != 200:
        print(f"  error: {r0['error']}")
        if "CERTIFICATE_VERIFY_FAILED" in (r0["error"] or ""):
            print("  Fix: run 'Install Certificates.command' in your Python folder, then rerun.")
        stop_reason = "preflight failed"
    else:
        for n in LEVELS:
            worst = cost(allr) + n * (WORST_IN * PRICE_IN + MAX_OUT * PRICE_OUT) / 1e6
            if worst > CAP_USD or len(allr) + n > MAX_CALLS:
                stop_reason = f"cap would be exceeded before wave {n}"
                break
            time.sleep(PAUSE_S)
            print(f"Wave {n} simultaneous calls ...", flush=True)
            barrier = threading.Barrier(n)
            t0 = time.monotonic()
            with ThreadPoolExecutor(max_workers=n) as ex:
                rs = list(ex.map(lambda i: call(key, i, barrier), range(1, n + 1)))
            s = summarize(n, rs, time.monotonic() - t0)
            waves.append(s)
            allr.extend(rs)
            print(f"  {s}", flush=True)
            errs = [r for r in rs if r["status"] != 200]
            for e in errs[:3]:
                print(f"  sample error: status {e['status']} headers {e['headers']} {e['error']}")
            if any(r["status"] == 429 for r in rs) or len(errs) > 0.10 * n:
                stop_reason = f"errors at concurrency {n}; ramp stopped"
                break

    spent = cost(allr)
    out = {"experiment": "lost_archive_v2", "gate": "G4", "trial": "adaption_concurrency",
           "started_utc": started, "model": MODEL, "url": URL, "max_output_tokens": MAX_OUT,
           "price_credits_per_M": [PRICE_IN, PRICE_OUT], "cap_usd": CAP_USD,
           "calls": len(allr), "spent_usd_est": round(spent, 6), "stop_reason": stop_reason,
           "waves": waves, "results": allr}
    path = os.path.expanduser(f"~/la2_G4_concurrency_{started[:19].replace(':', '')}.json")
    with open(path, "w") as f:
        json.dump(out, f, indent=1)
    print("\n=== PASTE FROM HERE ===")
    print(json.dumps({k: out[k] for k in ("started_utc", "model", "calls", "spent_usd_est",
                                           "stop_reason")}))
    for w in waves:
        print(json.dumps(w))
    print(f"preflight usage: {r0['usage_raw']}  headers: {r0['headers']}")
    print(f"full log: {path}")
    print("=== TO HERE ===")


if __name__ == "__main__":
    main()
