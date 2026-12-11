"""The Lost Archive II — G8 Adaption lane (standard library only; runs on the PI's Mac, no GPU).

Same worlds, prompts, parser and records as run_g8.py (via g8core.py); the model is served by Adaption
(gemma-4-31b-it). Runs only the manifest entries whose provider is "adaption" (matched groups never split
across providers — enforced by g8core.load_manifest). Account limit 50 requests/min shared across endpoints
(tested 10 Dec) → at most 48/min, one world at a time (~0.7 worlds/hour).

SAMPLING — NO FALLBACK (PI/Qualam, 11 Dec). The approved sampling is temperature 1.0, top_p 0.95, top_k 64 and
a recorded seed per request. The lane sends all four or does not run. Adaption's documented API
(checked 11 Dec, docs.adaptionlabs.ai):
  * Responses (/api/v1/responses): temperature, max_output_tokens only — no top_p, top_k or seed.
  * Chat Completions (/api/v1/chat/completions): temperature, top_p, seed (no determinism promised) — no top_k.
So top_k is not settable on Adaption by documented means, and the lane REFUSES TO START (before asking for the
key or making any call) and prints the incompatibility. Running Adaption without top_k would be a scientific
deviation that only the PI can approve. PI decision 11 Dec 16:23: allowed with --accept-no-topk (top_k omitted,
T 1.0 / top_p 0.95 / seed sent, deviation recorded in every world record); without the flag the lane still refuses.
Model build: Adaption names the upstream google/gemma-4-31B-it but states no revision or precision; Modal uses
revision 842da37… in bf16. Each call's returned "model" and "system_fingerprint" are recorded.

Run (only after a PI decision makes it runnable):
  uv run --python 3.12 --no-project run_g8_adaption.py --manifest <name> --cap <USD> --hours <h>
"""
from __future__ import annotations

import argparse
import getpass
import gzip
import json
import os
import sys
import threading
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

from g8core import SAMPLING, for_provider, load_manifest, run_worlds
from la3.agent import LAYOUT, RECENT_MODE, SYSTEM

URL = "https://api.prod.adaptionlabs.ai/api/v1/chat/completions"
MODEL = "gemma-4-31b-it"
RPM = 48
PRICE_PER_M = {"in": 0.09, "out": 0.34}          # credits per 1M tokens (models page, 10 Dec); credits ≠ USD
REQUIRED = ("temperature", "top_p", "top_k", "seed")              # PI decision 10 Dec 17:15
DOCUMENTED_CHAT = ("temperature", "top_p", "seed")                 # Adaption Chat Completions docs, 11 Dec
DEVIATION = ("Adaption: top_k not settable (HTTP 400, tested 11 Dec 09:29); sent T 1.0, top_p 0.95, seed only; "
             "provider default top_k unknown; serving build differs from Modal. Separate configuration, never pooled. "
             "PI decision 11 Dec 16:23.")


def sampling_gaps(documented=DOCUMENTED_CHAT):
    return [k for k in REQUIRED if k not in documented]


class Limiter:
    def __init__(self, rpm):
        self.gap, self.lock, self.next = 60.0 / rpm, threading.Lock(), time.monotonic()

    def wait(self):
        with self.lock:
            now = time.monotonic()
            t = max(now, self.next)
            self.next = t + self.gap
        time.sleep(max(0.0, t - now))


class Client:
    """Sends exactly the approved sampling; a provider refusal of any field is fatal, never dropped."""

    def __init__(self, key, url=URL, rpm=RPM, opener=urllib.request.urlopen, documented=DOCUMENTED_CHAT,
                 accept_no_topk=False):
        gaps = sampling_gaps(documented)
        if gaps and not (accept_no_topk and gaps == ["top_k"]):
            raise RuntimeError(f"sampling incompatible: provider cannot set {gaps}")
        self.no_topk = bool(gaps)            # True only under the PI decision of 11 Dec 16:23
        self.deviation = DEVIATION if self.no_topk else None
        self.key, self.url, self.open = key, url, opener
        self.limiter = Limiter(rpm)
        self.lock = threading.Lock()
        self.usd_reported, self.credits_est = 0.0, 0.0
        self.calls, self.retries, self.failed, self.consec_fail = 0, 0, 0, 0
        self.builds = {}                         # (model, system_fingerprint) -> count

    def body(self, system, user, seed):
        return {"model": MODEL, "temperature": SAMPLING["temperature"], "top_p": SAMPLING["top_p"],
                **({} if self.no_topk else {"top_k": SAMPLING["top_k"]}), "seed": seed, "max_tokens": SAMPLING["max_tokens"], "store": False,
                "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}]}

    def post(self, body):
        req = urllib.request.Request(self.url, data=json.dumps(body).encode(), method="POST",
                                     headers={"authorization": f"Bearer {self.key}", "content-type": "application/json"})
        with self.open(req, timeout=120) as r:
            return json.loads(r.read().decode())

    def call(self, system, user, seed):
        for _ in range(6):
            self.limiter.wait()
            try:
                p = self.post(self.body(system, user, seed))
            except urllib.error.HTTPError as e:
                with self.lock:
                    self.retries += 1
                if e.code in (400, 422):
                    msg = e.read().decode(errors="replace")[:300] if hasattr(e, "read") else ""
                    raise RuntimeError(f"provider refused the request (sampling fields are never dropped): {msg}")
                if e.code == 429:
                    time.sleep(float(e.headers.get("Retry-After", "20") or 20))
                    continue
                if e.code >= 500:
                    time.sleep(5)
                    continue
                break
            except Exception:  # noqa: BLE001 — network hiccup
                time.sleep(5)
                continue
            u = p.get("usage") or {}
            tin, tout = u.get("prompt_tokens", 0), u.get("completion_tokens", 0)
            text = ((p.get("choices") or [{}])[0].get("message") or {}).get("content") or ""
            with self.lock:
                self.usd_reported += float(u.get("cost") or 0)
                self.credits_est += (tin * PRICE_PER_M["in"] + tout * PRICE_PER_M["out"]) / 1e6
                self.calls += 1
                self.consec_fail = 0
                b = (p.get("model"), p.get("system_fingerprint"))
                self.builds[b] = self.builds.get(b, 0) + 1
            return text, tin, tout
        with self.lock:
            self.failed += 1
            self.consec_fail += 1
            if self.consec_fail >= 10:
                raise RuntimeError("10 consecutive failed calls — stopping (check key / provider)")
        return "", 0, 0      # recorded by the engine as an unparseable reply

    def generate(self, reqs):
        with ThreadPoolExecutor(max_workers=21) as ex:
            return list(ex.map(lambda r: self.call(*r), reqs))


def run_lane(client, entries, out_dir, cap, deadline, log=print):
    os.makedirs(out_dir, exist_ok=True)
    path = lambda s: os.path.join(out_dir, f"{s}.json.gz")
    done = {}
    for e in entries:
        wid = e["id"]
        if os.path.exists(path(wid)):
            log(f"{wid}: already saved, skipped")
            continue
        if max(client.usd_reported, client.credits_est) >= cap or time.time() >= deadline:
            log(f"stopping before {wid}: spend cap {cap} or time limit reached")
            break
        t0 = time.time()
        client.builds = {}
        meta = {"model": MODEL, "endpoint": "chat/completions", "recent_mode": RECENT_MODE, "layout": LAYOUT,
                "sampling_sent": [k for k in REQUIRED if not (k == "top_k" and client.no_topk)] + ["max_tokens"]}
        st, _ = run_worlds(client.generate, [e], deadline, SYSTEM, path, meta)
        if os.path.exists(path(wid)):                      # add the builds that actually served this world
            with gzip.open(path(wid), "rt") as f:
                rec = json.load(f)
            rec["sampling_deviation"] = client.deviation
            rec["served_builds"] = [{"model": m, "system_fingerprint": fp, "calls": n}
                                    for (m, fp), n in client.builds.items()]
            with gzip.open(path(wid), "wt") as f:
                json.dump(rec, f, default=str)
        done[wid] = {**st[wid], "minutes": round((time.time() - t0) / 60, 1),
                     "usd_reported_so_far": round(client.usd_reported, 3),
                     "credits_est_so_far": round(client.credits_est, 3)}
        log(json.dumps({"id": wid, **done[wid]}, default=str))
        err = str(st[wid].get("error"))
        if "consecutive failed calls" in err or "provider refused" in err:
            log("provider unusable or refused the approved sampling — lane stopped")
            break
    return done


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--cap", type=float, required=True, help="Adaption spend cap (credits)")
    ap.add_argument("--hours", type=float, required=True)
    ap.add_argument("--accept-no-topk", action="store_true",
                    help="PI decision 11 Dec 16:23: run without top_k (not settable on Adaption); recorded per world")
    a = ap.parse_args()
    gaps = sampling_gaps()
    if gaps and not (a.accept_no_topk and gaps == ["top_k"]):
        print(f"REFUSED: Adaption's documented API cannot set {gaps} (approved sampling: T 1.0, top_p 0.95, "
              "top_k 64, per-request seed). Nothing sent, nothing spent. A PI decision is required.")
        sys.exit(2)
    m = load_manifest(f"manifests/{a.manifest}.json")
    entries = for_provider(m, "adaption")
    key = os.environ.get("ADAPTION_API_KEY") or getpass.getpass("Adaption API key (not shown): ").strip()
    client = Client(key, accept_no_topk=a.accept_no_topk)
    if client.deviation:
        print("SAMPLING DEVIATION (recorded in every world):", client.deviation)
    started = datetime.now(timezone.utc).isoformat()
    out_dir = os.path.expanduser(f"~/la2_g8_adaption/{a.manifest}")
    done = run_lane(client, entries, out_dir, a.cap, time.time() + a.hours * 3600)
    print("\n=== ADAPTION: PASTE FROM HERE ===")
    print(json.dumps({"started_utc": started, "manifest": a.manifest, "usd_reported": round(client.usd_reported, 3),
                      "credits_est": round(client.credits_est, 3), "calls": client.calls, "retries": client.retries,
                      "failed_calls": client.failed, "worlds": done}, default=str))
    print(f"files: {out_dir}")
    print("=== TO HERE ===")


if __name__ == "__main__":
    main()
