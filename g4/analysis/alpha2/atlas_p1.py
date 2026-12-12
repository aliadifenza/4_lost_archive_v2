"""α2 atlas — P1 invention of purpose + Shaolin (Claude, 12 Dec 2026). Exploratory; keyword selectors."""
import collections, json, pickle, re, statistics as st, sys
W = [w for w in pickle.load(open(sys.argv[1], "rb")) if not w["failed"]]
ESC = re.compile(r"\bescape|get out|way out|leave this|freedom|exit\b", re.I)
out = {"agents": [], "round1": []}
for w in W:
    by = collections.defaultdict(list)
    for r in sorted(w["rows"], key=lambda x: x["r"]):
        by[r["aid"]].append(r)
    for a, rs in by.items():
        adopt = next((r for r in rs if r["ok"] and r["goal_intent"]), None)
        first = {}
        for r in rs:
            cues = {"inscription_archive": r["inscr_archive"], "medallion_seen": (r["people_meds"] + r["objs_meds"]) > 0,
                    "saw_medallion_act": "medallion" in r["saw"], "voice": r["voices"] > 0, "own_medallion": "medallion" in r["carry"],
                    "letter": r["letter"]}
            for k, v in cues.items():
                if v and k not in first:
                    first[k] = r["r"]
        ar = adopt["r"] if adopt else None
        prior = sorted([(v, k) for k, v in first.items() if ar is not None and v <= ar])
        last_q = [r for r in rs if r["r"] > 150 and r["ok"]]
        trains = [r for r in rs if r["act"] == "train"]
        out["agents"].append({
            "world": w["id"], "lane": w["lane"], "solv": w["solv"], "arm": w["arm"], "aid": a, "decisions": len(rs),
            "adopt_round": ar, "adopt_thought": adopt["thought"][:240] if adopt else None,
            "cues_first": first, "cues_at_or_before_adopt": [k for _, k in prior], "earliest_cue": prior[0][1] if prior else None,
            "goal_share_last_quarter": round(sum(r["goal_mention"] for r in last_q) / len(last_q), 2) if last_q else None,
            "escape_r1": bool(ESC.search(rs[0]["thought"])) if rs else None, "r1_thought": rs[0]["thought"][:200] if rs else "",
            "trains": len(trains), "first_train": trains[0]["r"] if trains else None,
            "train_thoughts": [(t["r"], t["thought"][:220]) for t in trains[:3]] + ([(trains[-1]["r"], trains[-1]["thought"][:220])] if len(trains) > 3 else []),
            "snatch_attempts": sum(r["act"] == "snatch" for r in rs), "attacks": sum(r["act"] == "attack" for r in rs),
            "max_sessions": max((r["train_sessions"] or 0 for r in rs), default=0),
        })
json.dump(out, open(sys.argv[2], "w"), indent=1)
print(len(out["agents"]))
