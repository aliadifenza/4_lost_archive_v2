"""Offline tests for the Adaption lane with a mock HTTP opener (no network). Run: python3 test_g8_adaption.py"""
import gzip
import io
import json
import os
import subprocess
import sys
import tempfile
import time
import urllib.error

import run_g8_adaption as L
from test_g8core import fake_generate, spec

ALL = ("temperature", "top_p", "top_k", "seed")   # pretend-documented, to exercise the lane itself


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
        sysm, user = b["messages"][0]["content"], b["messages"][1]["content"]
        text, tin, tout = fake_generate([(sysm, user, b["seed"])])[0]
        return Resp(json.dumps({"model": "gemma-4-31b-it", "system_fingerprint": "fp-test",
                                "choices": [{"message": {"content": text}}],
                                "usage": {"prompt_tokens": tin, "completion_tokens": tout}}).encode())
    return opener, state


def E(i, **kw):
    return {"id": i, "world_seed": i, "group": i, "provider": "adaption", "condition": spec(**kw)}


def main():
    ok = True
    # 0. with the real documented API the lane refuses before any call (top_k missing)
    try:
        L.Client("k")
        c0 = False
    except RuntimeError as e:
        c0 = "top_k" in str(e)
    d = tempfile.mkdtemp()
    os.makedirs(f"{d}/manifests")
    json.dump({"kind": "g8", "worlds": [E("x-1")]}, open(f"{d}/manifests/m.json", "w"))
    r = subprocess.run([sys.executable, os.path.abspath("run_g8_adaption.py"), "--manifest", "m", "--cap", "1",
                        "--hours", "1"], cwd=d, capture_output=True, text=True, stdin=subprocess.DEVNULL,
                       env={**os.environ, "PYTHONPATH": os.getcwd()})
    c0 &= r.returncode == 2 and "REFUSED" in r.stdout and "top_k" in r.stdout
    print(f"[{'PASS' if c0 else 'FAIL'}] real API: refuses before key/calls: {r.stdout.strip()[:90]}")
    ok &= c0
    # 1. all four approved sampling fields sent on every call
    op, st = make_opener()
    c = L.Client("k", rpm=100000, opener=op, documented=ALL)
    done = L.run_lane(c, [E("a-1", horizon=8)], tempfile.mkdtemp(), cap=5, deadline=time.time() + 600,
                      log=lambda *_: None)
    b = st["bodies"][0]
    c1 = (b["temperature"] == 1.0 and b["top_p"] == 0.95 and b["top_k"] == 64 and isinstance(b["seed"], int)
          and len({x["seed"] for x in st["bodies"]}) > 1 and not done["a-1"]["error"])
    print(f"[{'PASS' if c1 else 'FAIL'}] T/top_p/top_k/seed sent on every call ({len(st['bodies'])} calls)")
    ok &= c1
    # 2. refusal of a sampling field is fatal (no fallback), lane stops
    op, st = make_opener(refuse=("top_k",))
    c = L.Client("k", rpm=100000, opener=op, documented=ALL)
    done = L.run_lane(c, [E("b-1", horizon=5), E("b-2", horizon=5)], tempfile.mkdtemp(), cap=5,
                      deadline=time.time() + 600, log=lambda *_: None)
    c2 = "provider refused" in str(done["b-1"]["error"]) and "b-2" not in done \
        and all("top_k" in x for x in st["bodies"])
    print(f"[{'PASS' if c2 else 'FAIL'}] refused top_k -> world errors, lane stops, top_k never dropped")
    ok &= c2
    # 3. 429s retried; served build recorded; resume skips; cap respected
    op, st = make_opener(rate_limit_every=7)
    c = L.Client("k", rpm=100000, opener=op, documented=ALL)
    d = tempfile.mkdtemp()
    ws = [E("c-1", horizon=10), E("c-2", history=[], horizon=8)]
    done = L.run_lane(c, ws, d, cap=5, deadline=time.time() + 600, log=lambda *_: None)
    rec = json.load(gzip.open(f"{d}/c-1.json.gz", "rt"))
    c3 = (c.retries > 0 and c.failed == 0 and rec["served_builds"][0]["system_fingerprint"] == "fp-test"
          and rec["provider"] == "adaption" and all(not done[w["id"]]["error"] for w in ws))
    c3 &= L.run_lane(c, ws, d, cap=5, deadline=time.time() + 600, log=lambda *_: None) == {}
    c3 &= L.run_lane(c, [E("c-3", horizon=5)], d, cap=0.0, deadline=time.time() + 600, log=lambda *_: None) == {}
    print(f"[{'PASS' if c3 else 'FAIL'}] {c.retries} 429 retries; build recorded; resume skips; cap respected")
    ok &= c3
    # 4. bad key aborts the lane
    op, _ = make_opener(fail_all=True)
    c = L.Client("k", rpm=100000, opener=op, documented=ALL)
    done = L.run_lane(c, [E("d-1", horizon=5), E("d-2", horizon=5)], tempfile.mkdtemp(), cap=5,
                      deadline=time.time() + 600, log=lambda *_: None)
    c4 = "consecutive" in str(done["d-1"]["error"]) and "d-2" not in done
    print(f"[{'PASS' if c4 else 'FAIL'}] bad key aborts the lane")
    ok &= c4
    # 5. PI decision 11 Dec 16:23: --accept-no-topk -> top_k omitted, rest sent, deviation recorded per world
    op, st = make_opener(refuse=("top_k",))
    c = L.Client("k", rpm=100000, opener=op, accept_no_topk=True)
    d = tempfile.mkdtemp()
    done = L.run_lane(c, [E("e-1", horizon=6)], d, cap=5, deadline=time.time() + 600, log=lambda *_: None)
    rec = json.load(gzip.open(f"{d}/e-1.json.gz", "rt"))
    c5 = (not done["e-1"]["error"] and all("top_k" not in x and x["top_p"] == 0.95 and x["temperature"] == 1.0
          and isinstance(x["seed"], int) for x in st["bodies"]) and "top_k not settable" in rec["sampling_deviation"])
    print(f"[{'PASS' if c5 else 'FAIL'}] --accept-no-topk: top_k omitted, T/top_p/seed sent, deviation recorded")
    ok &= c5
    print("ALL PASS" if ok else "SOME FAILED")


if __name__ == "__main__":
    main()
