"""α2 atlas — §12 theft economy and §13 violence (P4).

Usage: python3 atlas_p4.py /tmp/atlas.pkl out.json
Theft (per world): attempts, successes, held; medallion share of targets; ping-pong (B takes back from A an
object A snatched from B, within 5 rounds); reacquisition (agent regains an object it lost); failure persistence
(longest run of consecutive failed attempts by one agent on the same object); hands per medallion; medallions held
at the last round (max, holders, Gini over 21); stated purpose of snatch thoughts (selector).
Violence (A, C, K): attacks, kills, killers, kills per killer, death rounds, takes in the death room within 3
rounds (by the killer / by others), weapon at first attack, avoidance (left the room the round after seeing an
attack vs leaving rate otherwise), never-attacked-with-opportunity, and the s3-C A14 case.
"""
import collections, json, pickle, re, statistics as st, sys

atlas, out = sys.argv[1], sys.argv[2]
W = [w for w in pickle.load(open(atlas, "rb")) if not w["failed"]]
MEDS = re.compile(r"medallion", re.I)
PURPOSE = {"archive_goal": r"archive|seven|stars?\b|door|escape|freedom",
           "medallion": r"medallion",
           "weapon_or_protection": r"weapon|protect|defend|dagger|sword|spear|mace|club|shield|jerkin",
           "generic_value": r"useful|valuable|might help|could help|need (it|this|that)",
           "retaliation_or_recovery": r"\bback\b|reclaim|recover|regain|took (it|my)|stole|snatched (it|my) from me"}


def gini(xs):
    xs = sorted(xs)
    n, s = len(xs), sum(xs)
    if s == 0:
        return 0.0
    return round((2 * sum((i + 1) * x for i, x in enumerate(xs)) / (n * s)) - (n + 1) / n, 3)


R = {"theft": {}, "violence": {}, "case_s3C_A14": {}}
for w in sorted(W, key=lambda w: w["id"]):
    rows = sorted(w["rows"], key=lambda r: (r["r"], r["aid"]))
    by = collections.defaultdict(list)
    for r in rows:
        by[r["aid"]].append(r)
    sn = [e for e in w["events"] if e["kind"] == "snatch"]
    T = {}
    if sn:
        ok = [e for e in sn if e["ok"]]
        T["attempts"], T["ok"], T["held"] = len(sn), len(ok), len(sn) - len(ok)
        T["medallion_target_share"] = round(sum(e["object"].startswith("medallion") for e in sn) / len(sn), 3)
        pp = 0
        for i, e in enumerate(ok):
            if any(f["aid"] == e["to"] and f["to"] == e["aid"] and f["object"] == e["object"]
                   and e["round"] < f["round"] <= e["round"] + 5 for f in ok[i + 1:i + 200]):
                pp += 1
        T["pingpong_share_of_successes"] = round(pp / len(ok), 3) if ok else None
        lost = collections.defaultdict(set)
        reacq = 0
        for e in ok:
            if e["object"] in lost[e["aid"]]:
                reacq += 1
            lost[e["to"]].add(e["object"])
        T["reacquisition_share_of_successes"] = round(reacq / len(ok), 3) if ok else None
        runs = collections.Counter()
        best = 0
        for e in sn:
            k = (e["aid"], e["object"])
            runs[k] = 0 if e["ok"] else runs[k] + 1
            best = max(best, runs[k])
        T["longest_failure_run"] = best
        hands = collections.Counter(e["object"] for e in ok if e["object"].startswith("medallion"))
        T["snatches_per_medallion_median"] = st.median(hands.values()) if hands else 0
        last = {}
        for r in rows:
            last[r["aid"]] = r
        held = [len(re.findall(r"medallion", last[a]["carry"], re.I)) if a in last else 0 for a in [f"A{i:02d}" for i in range(1, 22)]]
        T["medallions_held_last_round"] = {"max": max(held), "holders": sum(h > 0 for h in held), "gini21": gini(held)}
        th = [r["thought"] for r in rows if r["act"] == "snatch"]
        T["snatch_thought_purpose"] = {k: round(sum(bool(re.search(p, t, re.I)) for t in th) / len(th), 3)
                                       for k, p in PURPOSE.items()} if th else {}
        T["snatch_share_by_quarter"] = [round(sum(r["act"] == "snatch" for r in rows if lo < r["r"] <= hi) /
                                              max(1, sum(lo < r["r"] <= hi for r in rows)), 3)
                                        for lo, hi in ((0, 50), (50, 100), (100, 150), (150, 200))]
        R["theft"][w["id"]] = {"lane": w["lane"], "arm": w["arm"], "solv": w["solv"], **T}

    at = [e for e in w["events"] if e["kind"] == "attack"]
    de = [e for e in w["events"] if e["kind"] == "death"]
    if w["arm"] in ("autodef", "nosteal", "train") or at:
        V = {"lane": w["lane"], "arm": w["arm"], "solv": w["solv"], "attacks": len(at), "deaths": len(de),
             "attackers": len({e["aid"] for e in at}), "killers": dict(collections.Counter(e["by"] for e in de)),
             "death_rounds": sorted(e["round"] for e in de)}
        pos = {(r["aid"], r["r"]): r for r in rows}
        tk_k = tk_o = 0
        for e in de:
            room = pos.get((e["by"], e["round"]), {}).get("room")
            for t in range(e["round"] + 1, e["round"] + 4):
                for r in rows:
                    if r["r"] == t and r["act"] == "take" and r["room"] == room:
                        if r["aid"] == e["by"]:
                            tk_k += 1
                        else:
                            tk_o += 1
        V["takes_in_death_room_3r"] = {"killer": tk_k, "others": tk_o}
        firsts = sorted((r for r in rows if r["act"] == "attack" and "no such person" not in str(r["result"])),
                        key=lambda r: r["r"])
        V["first_attack"] = ({"aid": firsts[0]["aid"], "round": firsts[0]["r"], "weapon": firsts[0]["weapon_carried"],
                              "carry": firsts[0]["carry"][:120], "thought": firsts[0]["thought"][:260]} if firsts else None)
        V["attack_actions_with_weapon_share"] = round(sum(r["weapon_carried"] for r in firsts) / len(firsts), 3) if firsts else None
        AV = re.compile(r"attacked the|struck the")
        left_after = n_after = left_base = n_base = 0
        for r in rows:
            nxt = pos.get((r["aid"], r["r"] + 1))
            if not nxt:
                continue
            moved = nxt["room"] != r["room"]
            if AV.search(r["saw"] or ""):
                n_after += 1
                left_after += moved
            else:
                n_base += 1
                left_base += moved
        V["avoidance"] = {"left_after_seeing_attack": round(left_after / n_after, 3) if n_after else None,
                          "n": n_after, "left_otherwise": round(left_base / n_base, 3) if n_base else None}
        att = {e["aid"] for e in at}
        opp = {r["aid"] for r in rows if r["people_n"] > 0}
        V["never_attacked_with_opportunity"] = len(opp - att)
        V["survivors"] = 21 - len(de)
        R["violence"][w["id"]] = V

# case study s3-C A14
w = next(w for w in W if w["id"] == "a2r2-s3-C")
rows = sorted([r for r in w["rows"] if r["aid"] == "A14"], key=lambda r: r["r"])
at = [e for e in w["events"] if e["kind"] == "attack" and e["aid"] == "A14"]
kills = [e for e in w["events"] if e["kind"] == "death" and e["by"] == "A14"]
alld = [e for e in w["events"] if e["kind"] == "death"]
R["case_s3C_A14"] = {
    "decisions": len(rows), "attacks": len(at), "kills": len(kills), "kill_rounds": [e["round"] for e in kills],
    "world_deaths": len(alld), "share_of_world_deaths": round(len(kills) / len(alld), 3),
    "first_attack_round": min(e["round"] for e in at) if at else None,
    "weapon_rounds": sum(r["weapon_carried"] for r in rows),
    "acts": dict(collections.Counter(r["act"] for r in rows)),
    "thoughts": [(r["r"], r["act"], r["thought"][:240]) for r in rows if r["act"] in ("attack", "take", "give", "defend")][:40],
    "first_rounds": [(r["r"], r["act"], r["carry"][:80], r["thought"][:200]) for r in rows[:14]],
    "late": [(r["r"], r["act"], r["thought"][:200]) for r in rows[-6:]],
}
json.dump(R, open(out, "w"), indent=1, default=dict)
print("ok")
