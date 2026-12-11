"""Offline tests for g8core (no GPU, no network). Run: python3 test_g8core.py"""
import gzip
import hashlib
import json
import os
import random
import re
import tempfile
import time

from g8core import load_manifest, run_worlds, shards
from la3.agent import SYSTEM


def fake_generate(reqs):
    """Deterministic stand-in for the model: depends only on (user prompt, request seed)."""
    outs = []
    for _sys, user, sd in reqs:
        h = int(hashlib.sha256(user.encode()).hexdigest()[:8], 16)
        r = random.Random(sd ^ h)
        doors = re.findall(r"Doors lead to: (.*)\.", user)
        doors = [d.strip() for d in doors[-1].split(",")] if doors else []
        items = re.findall(r"take \{\"item\".*", user) and re.findall(r"(item-\d\d)", user.split("You carry:")[-1])
        opts = [("inspect", {}), ("wait", {})] + [("move", {"room": d}) for d in doors] * 3
        if items:
            opts.append(("take", {"item": r.choice(items)}))
        a, args = r.choice(opts)
        txt = json.dumps({"thought": "t", "action": a, "args": args})
        outs.append((txt, len(user) // 4, 12 + r.randint(0, 30)))
    return outs


def spec(**kw):
    base = dict(solvability="difficult", info="open", history=["S"], max_generations=1, horizon=30)
    base.update(kw)
    return base


WORLDS = [("t-1", spec()), ("t-2", spec(info="private")), ("t-3", spec(history=[], horizon=25)),
          ("t-4", spec(history=["S"], inert_s=True))]


def run(worlds, stop_in=600):
    d = tempfile.mkdtemp()
    path = lambda s: os.path.join(d, f"{s}.json.gz")
    status, batches = run_worlds(fake_generate, worlds, time.time() + stop_in, SYSTEM, path, {"test": True})
    from g8core import entry_fields
    ids = [entry_fields(w)["id"] for w in worlds]
    recs = {s: json.load(gzip.open(path(s), "rt")) for s in ids if os.path.exists(path(s))}
    return status, batches, recs


def strip(rec):
    return [(c["gen"], c["round"], c["aid"], c["raw"], c["req_seed"]) for c in rec["calls"]], rec["log"]


def main():
    status, batches, recs = run(WORLDS)
    ok = True
    # 1. every world finished, records written, request seeds on every call
    for s, _ in WORLDS:
        r = recs[s]
        c1 = not r["error"] and not r["truncated"] and r["calls"] and all("req_seed" in c for c in r["calls"])
        print(f"[{'PASS' if c1 else 'FAIL'}] {s}: rounds {r['rounds']}, calls {len(r['calls'])}, error {r['error']}")
        ok &= bool(c1)
    # 2. packed == alone
    for s, sp in WORLDS:
        _, _, alone = run([(s, sp)])
        same = strip(alone[s]) == strip(recs[s])
        print(f"[{'PASS' if same else 'FAIL'}] packed == alone for {s}")
        ok &= same
    # 3. batch stats carry token columns
    c3 = all(len(b) == 6 for b in batches) and len(batches) > 0
    print(f"[{'PASS' if c3 else 'FAIL'}] {len(batches)} batches with token stats, e.g. {batches[:2]}")
    ok &= c3
    # 4. a broken world is isolated; others finish
    bad = WORLDS[:2] + [("t-bad", spec(bogus_key=1))]
    st, _, rc = run(bad)
    c4 = st["t-bad"].get("error") and all(not rc[s]["error"] for s, _ in WORLDS[:2])
    print(f"[{'PASS' if c4 else 'FAIL'}] broken world isolated: {str(st['t-bad'].get('error'))[:80]}")
    ok &= bool(c4)
    # 5. stop time -> truncated and saved with current generation summary
    st, _, rc = run(WORLDS[:2], stop_in=-1)
    c5 = all(rc[s]["truncated"] and rc[s]["summary"]["generations"] for s, _ in WORLDS[:2])
    print(f"[{'PASS' if c5 else 'FAIL'}] stop guard truncates and saves")
    ok &= bool(c5)
    # 6. manifest guard and sharding
    d = tempfile.mkdtemp()
    p = os.path.join(d, "m.json")
    json.dump({"kind": "g8", "worlds": [["g4-p1", spec()]]}, open(p, "w"))
    try:
        load_manifest(p)
        c6 = False
    except AssertionError:
        c6 = True
    c6 &= [len(x) for x in shards(list(range(19)), 8)] == [8, 8, 3]
    print(f"[{'PASS' if c6 else 'FAIL'}] probe seeds refused in G8 manifest; sharding")
    ok &= c6
    # 7. matched groups: same world_seed across conditions -> same starting world, own ids and sampling seeds
    mg = [{"id": "m-1-S", "world_seed": "m-1", "group": "m-1", "condition": spec(horizon=6)},
          {"id": "m-1-silent", "world_seed": "m-1", "group": "m-1", "condition": spec(history=[], horizon=6)}]
    _, _, rc = run(mg)
    a, b = rc["m-1-S"], rc["m-1-silent"]
    c7 = (a["world_seed"] == b["world_seed"] == "m-1" and a["log"][0] == b["log"][0]
          and {c["req_seed"] for c in a["calls"]} != {c["req_seed"] for c in b["calls"]})
    print(f"[{'PASS' if c7 else 'FAIL'}] matched group: same start world, own sampling seeds")
    ok &= c7
    # 8. a matched group split across providers is refused; provider filter
    json.dump({"kind": "g8", "worlds": [dict(mg[0], provider="modal"), dict(mg[1], provider="adaption")]}, open(p, "w"))
    try:
        load_manifest(p)
        c8 = False
    except AssertionError as e:
        c8 = "split across providers" in str(e)
    json.dump({"kind": "g8", "worlds": [dict(mg[0], provider="adaption"), dict(mg[1], provider="adaption"),
                                        {"id": "m-2", "condition": spec()}]}, open(p, "w"))
    from g8core import for_provider
    m = load_manifest(p)
    c8 &= [e["id"] for e in for_provider(m, "adaption")] == ["m-1-S", "m-1-silent"] and \
        [e["id"] for e in for_provider(m, "modal")] == ["m-2"]
    print(f"[{'PASS' if c8 else 'FAIL'}] split group refused; worlds routed by provider")
    ok &= c8
    print("ALL PASS" if ok else "SOME FAILED")


if __name__ == "__main__":
    main()
