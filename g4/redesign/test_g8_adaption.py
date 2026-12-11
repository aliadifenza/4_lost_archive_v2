"""Offline tests for the Adaption lane with a mock HTTP opener (no network). Run: python3 test_g8_adaption.py"""
import io
import json
import tempfile
import time
import urllib.error

import run_g8_adaption as L
from test_g8core import fake_generate, spec


class Resp(io.BytesIO):
    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


def make_opener(refuse=(), fail_all=False, rate_limit_every=0):
    state = {"n": 0, "bodies": []}

    def opener(req, timeout=0):
        b = json.loads(req.data)
        state["n"] += 1
        state["bodies"].append(b)
        if fail_all:
            raise urllib.error.HTTPError(req.full_url, 401, "unauthorized", {}, io.BytesIO(b"bad key"))
        for k in refuse:
            if k in b:
                raise urllib.error.HTTPError(req.full_url, 400, "bad", {}, io.BytesIO(f"unknown field {k}".encode()))
        if rate_limit_every and state["n"] % rate_limit_every == 0:
            raise urllib.error.HTTPError(req.full_url, 429, "slow", {"Retry-After": "0"}, io.BytesIO(b""))
        text, tin, tout = fake_generate([(b["instructions"], b["input"][0]["content"], b.get("seed", 0))])[0]
        return Resp(json.dumps({"output_text": text, "usage": {"input_tokens": tin, "output_tokens": tout,
                                                                "cost": 0.0001}}).encode())
    return opener, state


def main():
    ok = True
    # 1. refused field dropped at preflight; T/top_p always sent
    op, st = make_opener(refuse=("top_k",))
    c = L.Client("k", rpm=100000, opener=op)
    notes = c.preflight()
    c1 = "top_k" not in c.extra and "seed" in c.extra and st["bodies"][-1]["temperature"] == 1.0
    print(f"[{'PASS' if c1 else 'FAIL'}] preflight drops refused top_k: {notes}")
    ok &= c1
    # 2. a world runs end to end with 429s; saved; resume skips it
    op, st = make_opener(rate_limit_every=7)
    c = L.Client("k", rpm=100000, opener=op)
    d = tempfile.mkdtemp()
    worlds = [("a-1", spec(horizon=12)), ("a-2", spec(history=[], horizon=10))]
    done = L.run_lane(c, worlds, d, cap=5, deadline=time.time() + 600, log=lambda *_: None)
    c2 = all(done[s]["rounds"] > 0 and not done[s]["error"] for s, _ in worlds) and c.retries > 0 and c.failed == 0
    print(f"[{'PASS' if c2 else 'FAIL'}] 2 worlds run with {c.retries} rate-limit retries, USD {c.usd:.4f}")
    ok &= c2
    again = L.run_lane(c, worlds, d, cap=5, deadline=time.time() + 600, log=lambda *_: None)
    c3 = again == {}
    print(f"[{'PASS' if c3 else 'FAIL'}] resume skips saved worlds")
    ok &= c3
    # 3. spend cap stops before next world
    c4 = L.run_lane(c, [("a-3", spec(horizon=5))], d, cap=0.0, deadline=time.time() + 600, log=lambda *_: None) == {}
    print(f"[{'PASS' if c4 else 'FAIL'}] spend cap respected")
    ok &= c4
    # 4. bad key -> world stops with an error after 10 consecutive failures
    op, _ = make_opener(fail_all=True)
    c = L.Client("k", rpm=100000, opener=op)
    done = L.run_lane(c, [("a-4", spec(horizon=5))], tempfile.mkdtemp(), cap=5, deadline=time.time() + 600,
                      log=lambda *_: None)
    c5 = "consecutive" in str(done["a-4"]["error"])
    print(f"[{'PASS' if c5 else 'FAIL'}] bad key aborts: {str(done['a-4']['error'])[:70]}")
    ok &= c5
    print("ALL PASS" if ok else "SOME FAILED")


if __name__ == "__main__":
    main()
