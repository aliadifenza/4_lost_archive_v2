"""The Lost Archive II — G8 Adaption lane (standard library only; runs on the PI's Mac, no GPU).

Same worlds, prompts, parser and records as run_g8.py (via g8core.py), but the model is served by Adaption
(gemma-4-31b-it, Responses API). Account limit: 50 requests/min shared across endpoints (tested 10 Dec) →
this lane sends at most 48/min, one world at a time (~0.7 worlds/hour). Worlds are saved to
~/la2_g8_adaption/<manifest>/<seed>.json.gz as each one ends; re-running skips saved worlds.

Sampling: PI decision 10 Dec 17:15 — temperature 1.0, top_p 0.95, top_k 64, recorded per-request seed.
Adaption's support for top_k and seed is UNVERIFIED: a preflight call tries them; if refused, the lane
continues without the refused field(s) and records which were sent (field "sampling_sent" in each world).
Provider is recorded in every world: Adaption and Modal serve the same named model but possibly different
builds — whether worlds from both lanes may be pooled is a G5 question for the PI.

Guards: stops starting new worlds when provider-reported spend reaches --cap (USD) or after --hours;
aborts on 10 consecutive failed calls (e.g. bad key). The key is typed at a hidden prompt, never stored.

Run from this folder:
  uv run --python 3.12 --no-project run_g8_adaption.py --manifest pilot_adaption --cap 2 --hours 2
"""
from __future__ import annotations

import argparse
import getpass
import json
import os
import threading
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

from g8core import SAMPLING, load_manifest, run_worlds
from la3.agent import LAYOUT, RECENT_MODE, SYSTEM

URL = "https://api.prod.adaptionlabs.ai/api/v1/responses"
MODEL = "gemma-4-31b-it"
RPM = 48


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
    def __init__(self, key, url=URL, rpm=RPM, opener=urllib.request.urlopen):
        self.key, self.url, self.open = key, url, opener
        self.limiter = Limiter(rpm)
        self.lock = threading.Lock()
        self.usd, self.calls, self.retries, self.failed, self.consec_fail = 0.0, 0, 0, 0, 0
        self.extra = {"top_k": SAMPLING["top_k"], "seed": True}   # dropped if the provider refuses them

    def body(self, system, user, seed):
        b = {"model": MODEL, "temperature": SAMPLING["temperature"], "top_p": SAMPLING["top_p"],
             "max_output_tokens": SAMPLING["max_tokens"], "store": False, "instructions": system,
             "input": [{"role": "user", "content": user}]}
        if "top_k" in self.extra:
            b["top_k"] = self.extra["top_k"]
        if "seed" in self.extra:
            b["seed"] = seed
        return b

    def post(self, body):
        req = urllib.request.Request(self.url, data=json.dumps(body).encode(), method="POST",
                                     headers={"authorization": f"Bearer {self.key}", "content-type": "application/json"})
        with self.open(req, timeout=120) as r:
            return json.loads(r.read().decode())

    def preflight(self):
        """One tiny call; drop sampling fields the provider refuses. Returns notes."""
        notes = []
        for _ in range(3):
            try:
                self.limiter.wait()
                p = self.post(self.body("Reply with OK.", "OK?", 1))
                self._account(p)
                return notes + [f"sent: {sorted(self.extra)}"]
            except urllib.error.HTTPError as e:
                msg = e.read().decode(errors="replace")[:300] if hasattr(e, "read") else ""
                if e.code in (400, 422):
                    bad = [k for k in list(self.extra) if k in msg] or list(self.extra)[-1:]
                    for k in bad:
                        self.extra.pop(k, None)
                    notes.append(f"provider refused {bad}: {msg[:150]}")
                    continue
                raise
        return notes

    def _account(self, p):
        u = p.get("usage") or {}
        with self.lock:
            self.usd += float(u.get("cost") or 0)
            self.calls += 1
        return u

    def call(self, system, user, seed):
        for _ in range(6):
            self.limiter.wait()
            try:
                p = self.post(self.body(system, user, seed))
                u = self._account(p)
                text = p.get("output_text") or "".join(
                    c.get("text", "") for o in p.get("output", []) for c in (o.get("content") or []) if isinstance(c, dict))
                with self.lock:
                    self.consec_fail = 0
                return text, u.get("input_tokens", 0), u.get("output_tokens", 0)
            except urllib.error.HTTPError as e:
                with self.lock:
                    self.retries += 1
                if e.code == 429:
                    time.sleep(float(e.headers.get("Retry-After", "20") or 20))
                    continue
                if e.code >= 500:
                    time.sleep(5)
                    continue
                break
            except Exception:  # noqa: BLE001 — network hiccup
                time.sleep(5)
        with self.lock:
            self.failed += 1
            self.consec_fail += 1
            if self.consec_fail >= 10:
                raise RuntimeError("10 consecutive failed calls — stopping (check key / provider)")
        return "", 0, 0      # recorded by the engine as an unparseable reply

    def generate(self, reqs):
        with ThreadPoolExecutor(max_workers=21) as ex:
            return list(ex.map(lambda r: self.call(*r), reqs))


def run_lane(client, worlds, out_dir, cap, deadline, log=print):
    os.makedirs(out_dir, exist_ok=True)
    path = lambda s: os.path.join(out_dir, f"{s}.json.gz")
    done = {}
    for seed, spec in worlds:
        if os.path.exists(path(seed)):
            log(f"{seed}: already saved, skipped")
            continue
        if client.usd >= cap or time.time() >= deadline:
            log(f"stopping before {seed}: spend USD {client.usd:.2f} / cap {cap}, or time limit")
            break
        t0 = time.time()
        meta = {"provider": "adaption", "model": MODEL, "recent_mode": RECENT_MODE, "layout": LAYOUT,
                "sampling_sent": sorted(["temperature", "top_p", "max_output_tokens"] + list(client.extra))}
        st, batches = run_worlds(client.generate, [(seed, spec)], deadline, SYSTEM, path, meta)
        done[seed] = {**st[seed], "minutes": round((time.time() - t0) / 60, 1), "usd_so_far": round(client.usd, 3)}
        log(json.dumps({"seed": seed, **done[seed]}, default=str))
        if "consecutive failed calls" in str(st[seed].get("error")):
            log("provider unusable (bad key or outage) — lane stopped")
            break
    return done


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--cap", type=float, required=True, help="USD of Adaption credits")
    ap.add_argument("--hours", type=float, required=True)
    a = ap.parse_args()
    m = load_manifest(f"manifests/{a.manifest}.json")
    key = os.environ.get("ADAPTION_API_KEY") or getpass.getpass("Adaption API key (not shown): ").strip()
    client = Client(key)
    started = datetime.now(timezone.utc).isoformat()
    print("preflight:", client.preflight())
    out_dir = os.path.expanduser(f"~/la2_g8_adaption/{a.manifest}")
    done = run_lane(client, m["worlds"], out_dir, a.cap, time.time() + a.hours * 3600)
    print("\n=== ADAPTION: PASTE FROM HERE ===")
    print(json.dumps({"started_utc": started, "manifest": a.manifest, "usd": round(client.usd, 3),
                      "calls": client.calls, "retries": client.retries, "failed_calls": client.failed,
                      "sampling_sent": sorted(client.extra), "worlds": done}, default=str))
    print(f"files: {out_dir}")
    print("=== TO HERE ===")


if __name__ == "__main__":
    main()
