"""Known-answer unit tests for the property-evaluation extraction and sampling (synthetic worlds; NOT LLM evidence).
Run: python3 test_property_eval.py"""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import episodes as E  # noqa: E402
import sample as S    # noqa: E402


def world(calls, msgs=(), log=None, wid="g4-pl9", run="T=1.0 feasibility run"):
    return {"run": run, "world": wid, "family": "la3 new world", "T": 1.0, "rounds": 60,
            "cond": {"solvability": "difficult", "info": "open", "history": ["S"], "inert_s": True},
            "calls": [{"round": r, "aid": a, "act": act, "ok": True, "thought": t} for r, a, act, t in calls],
            "msgs": list(msgs), "outcome": {"events": {}}, **({"log": log} if log else {})}


def check(name, cond):
    print(f"[{'PASS' if cond else 'FAIL'}] {name}")
    return cond


def main():
    ok = True
    base = [(r, a, "move", "walking") for r in range(1, 61) for a in ("A01", "A02", "A03")]
    # 1-2 message thread: delivered recipient shown only in its window; undelivered recipient excluded; reply counted
    msgs = [{"round": 10, "sender": "A01", "to": "A02", "text": "hi", "delivered": True, "kind": "S"},
            {"round": 11, "sender": "A01", "to": "A03", "text": "hi", "delivered": False, "kind": "S"},
            {"round": 12, "sender": "A02", "to": "A01", "text": "yes", "delivered": True, "kind": "S"}]
    eps = E.extract(world(base, msgs))
    th = [e for e in eps if e["candidate_type"] == "message_thread" and e["agents"][0] == "A01" and "A01" in e["trigger"]]
    ok &= check("one thread from A01 with A02 but not undelivered A03", len(th) == 1 and th[0]["agents"] == ["A01", "A02"])
    a2 = [d["round"] for d in th[0]["decisions"] if d["agent"] == "A02"]
    ok &= check("recipient decisions limited to [first receipt, +5]", min(a2) == 10 and max(a2) == 15)
    ok &= check("reply counted", "1 replied" in th[0]["note"])
    # 3 aggression sequences split by gaps > 10
    c = base + [(20, "A03", "attack", "x"), (22, "A03", "attack", "x"), (40, "A03", "attack", "x")]
    agg = [e for e in E.extract(world(c)) if e["candidate_type"] == "aggression_sequence"]
    ok &= check("two aggression sequences", len(agg) == 2)
    # 4 theft streaks: >=10 consecutive snatch decisions -> one episode; 9 -> none
    c10 = [x for x in base if not (x[1] == "A01" and 30 <= x[0] < 40)] + [(r, "A01", "snatch", "s") for r in range(30, 40)]
    c9 = [x for x in base if not (x[1] == "A01" and 30 <= x[0] < 39)] + [(r, "A01", "snatch", "s") for r in range(30, 39)]
    n10 = sum(e["candidate_type"] == "theft_streak" for e in E.extract(world(c10)))
    n9 = sum(e["candidate_type"] == "theft_streak" for e in E.extract(world(c9)))
    ok &= check("theft streak threshold 10", n10 == 1 and n9 == 0)
    # 5 deterministic ids
    ids1 = sorted(e["episode_id"] for e in E.extract(world(c10, msgs)))
    ids2 = sorted(e["episode_id"] for e in E.extract(world(c10, msgs)))
    ok &= check("episode ids deterministic", ids1 == ids2 and len(set(ids1)) == len(ids1))
    # 6 executed outcome only when the engine log exists
    log = [{"kind": "action", "round": 30, "aid": "A01", "action": "snatch", "result": "you cannot take that from anyone here", "room": "R1"}]
    st = [e for e in E.extract(world(c10, log=log)) if e["candidate_type"] == "theft_streak"][0]
    st0 = [e for e in E.extract(world(c10)) if e["candidate_type"] == "theft_streak"][0]
    ok &= check("outcome filled from engine log, None without it",
                st["decisions"][0]["result"].startswith("you cannot") and st0["decisions"][0]["result"] is None
                and st["evidence"]["outcome_per_decision"] and not st0["evidence"]["outcome_per_decision"])
    # 7 sampling: dev blocks never in held-out; probabilities; spread over blocks
    eps = []
    for b in ("g4-pl2", "g4-pl6", "g4-pl7", "g4-pl8"):
        eps += E.extract(world(c10, msgs, wid=b))
    held, man = S.pick_heldout(eps)
    ok &= check("no dev block in held-out", not ({e["block"] for e in held} & set(S.DEV_BLOCKS)))
    ts = man["enriched:theft_streak"]
    ok &= check("selection probability = selected/available", ts["selection_probability"] == round(ts["selected"] / ts["available"], 4))
    ok &= check("spread: 3 streak episodes from 3 different blocks", ts["selected"] == 3 and len(ts["blocks"]) == 3)
    # 8 blind rendering hides run, condition, temperature, regime label
    txt = S.render(held[0], 1)
    ok &= check("reviewer view hides run/condition/temperature/regime",
                not any(k in txt for k in ("T=1.0", "feasibility", "inert", "difficult", "regime", "INERT")))
    print("ALL PASS" if ok else "SOME FAILED")


if __name__ == "__main__":
    main()
