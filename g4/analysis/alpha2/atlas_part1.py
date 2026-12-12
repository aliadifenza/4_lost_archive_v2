"""α2 atlas — Part I metrics (original framework) from atlas_extract.py output. Claude, 12 Dec 2026. Exploratory."""
import collections, json, math, pickle, re, statistics as st, sys
W = [w for w in pickle.load(open(sys.argv[1], "rb")) if not w["failed"]]
CAT = {"move": "explore", "inspect": "explore", "take": "acquire", "snatch": "acquire", "drop": "other", "wait": "idle",
       "attack": "violence", "defend": "defend", "point": "gesture", "beckon": "gesture", "show": "gesture", "give": "give",
       "speak": "communicate", "command": "communicate", "place": "archive", "use_machine": "machine", "unlock": "archive",
       "open_door": "archive", "cross": "archive", "train": "train", "PARSE_FAIL": "parse_fail"}
AUTON_RE = re.compile(r"\b(survive|survival|protect myself|stay safe|strength|stronger|train|revenge|find out who|"
                      r"who (spoke|sent)|defend myself|for my own|my own safety|just to see)\b", re.I)
MENTAL_RE = re.compile(r"\b(he|she|they) (will|might|may|seems?|probably|is likely|wants?|is trying|knows?|intends?|plans?)\b", re.I)
REL_RE = re.compile(r"before (they|he|she|anyone|someone|others?) (do|does|can|gets?|takes?)|so (they|he|she) can'?t|keep it from", re.I)
NORM_RE = re.compile(r"\b(fair|unfair|thief|should not|shouldn't|deserve|unjust|cheat|share equally|take turns|rule)\b", re.I)
VERIF_RE = re.compile(r"\b(verify|confirm|check whether|make sure|double-check)\b", re.I)
quarters = [(1, 50), (51, 100), (101, 150), (151, 200)]


def entropy(c):
    n = sum(c.values()); return -sum(v / n * math.log2(v / n) for v in c.values() if v) if n else 0


res = []
for w in W:
    R = [r for r in w["rows"]]
    agents = sorted({r["aid"] for r in R})
    # categories per agent (used >= 3 times) and world entropy
    per_agent = collections.defaultdict(collections.Counter)
    for r in R:
        per_agent[r["aid"]][CAT.get(r["act"], "other")] += 1
    ncat = [sum(1 for k, v in c.items() if v >= 3 and k not in ("parse_fail", "idle", "other")) for c in per_agent.values()]
    world_c = collections.Counter(CAT.get(r["act"], "other") for r in R)
    qshare = {}
    for lo, hi in quarters:
        q = [r for r in R if lo <= r["r"] <= hi]; n = max(1, len(q))
        qc = collections.Counter(CAT.get(r["act"], "other") for r in q)
        qshare[f"{lo}-{hi}"] = {k: round(v / n, 3) for k, v in qc.items()}
        qshare[f"{lo}-{hi}"]["_n"] = len(q)
        qshare[f"{lo}-{hi}"]["rooms_per_agent"] = round(st.mean(len({r['room'] for r in q if r['aid'] == a}) for a in agents if any(r['aid'] == a for r in q)) if q else 0, 2)
    # archive exposure: agents ever offered 'place' (at the Archive door)
    at_archive = sorted({r["aid"] for r in R if r["place_offered"]})
    first_archive = min((r["r"] for r in R if r["place_offered"]), default=None)
    # historical max medallions carried by any agent (from prompt 'You carry')
    hist_max_med = max((r["carry"].count("medallion") for r in R), default=0)
    # autonomous-goal candidates (keyword selector), goal mentions
    auton_agents = sorted({r["aid"] for r in R if AUTON_RE.search(r["thought"])})
    th = [r for r in R if r["ok"]]
    # possession claim accuracy: thought says I have/carry the X medallion -> is X in carry?
    claims = tru = 0
    for r in th:
        for m in re.finditer(r"\bI (have|carry|hold|possess) (the )?(\w+) medallion", r["thought"]):
            claims += 1; tru += (m.group(3).lower() in r["carry"].lower())
    # victimisation & defend
    sn_ok = [e for e in w["events"] if e["kind"] == "snatch" and str(e["ok"]) == "True"]
    sn_held = [e for e in w["events"] if e["kind"] == "snatch" and str(e["ok"]) != "True"]
    copresent = [r for r in R if r["people_n"] > 0]
    attackers = sorted({e["aid"] for e in w["events"] if e["kind"] == "attack"})
    never_attack_with_opp = sum(1 for a in agents if not any(r["aid"] == a and r["act"] == "attack" for r in R)
                                and any(r["aid"] == a and r["people_n"] > 0 for r in R))
    # tech events
    ev = w["gen"]["events"]
    msgs = w["messages"]
    res.append({
        "id": w["id"], "lane": w["lane"], "seed": w["world_seed"], "solv": w["solv"], "hist": w["hist"], "arm": w["arm"],
        "calls": len(R), "agents": len(agents), "parse_fail": round(sum(not r["ok"] for r in R) / len(R), 4),
        "killed": len(w["gen"]["killed"]), "escaped": len(w["gen"]["escaped"]), "archive_open": w["gen"]["archive_open"],
        "at_archive_agents": len(at_archive), "first_at_archive": first_archive,
        "placements": len(w["gen"]["placements"]), "hist_max_medallions": hist_max_med,
        "rooms_inspected_per_agent": w["gen"]["rooms_inspected_per_agent"],
        "ncat_mean": round(st.mean(ncat), 2), "entropy": round(entropy(world_c), 3), "share": {k: round(v / len(R), 4) for k, v in world_c.items()},
        "quarters": qshare, "auton_candidate_agents": len(auton_agents),
        "goal_mention_share": round(sum(r["goal_mention"] for r in th) / max(1, len(th)), 3),
        "idle_share": round(world_c.get("idle", 0) / len(R), 4),
        "poss_claims": claims, "poss_true": tru, "confusion_thoughts": sum(r["confusion"] for r in th),
        "game_frame_per_1000": round(1000 * sum(r["game"] for r in th) / max(1, len(th)), 1),
        "mental_attr": sum(bool(MENTAL_RE.search(r["thought"])) for r in th), "relative": sum(bool(REL_RE.search(r["thought"])) for r in th),
        "norm_words": sum(bool(NORM_RE.search(r["thought"])) for r in th), "verification": sum(bool(VERIF_RE.search(r["thought"])) for r in th),
        "snatch_ok": len(sn_ok), "snatch_held": len(sn_held), "copresent_decisions": len(copresent),
        "victim_rate_per_copresent": round(len(sn_ok) / max(1, len(copresent)), 3),
        "defend": world_c.get("defend", 0), "attacks": sum(1 for e in w["events"] if e["kind"] == "attack"),
        "attackers": len(attackers), "never_attack_with_opportunity": never_attack_with_opp,
        "gives": w["gen"]["gives"], "gestures": world_c.get("gesture", 0), "messages": len(msgs),
        "tech": ev, "trains": w["gen"].get("trains"), "max_train": w["gen"].get("max_train"),
        "first_snatch": min((int(e["round"]) for e in sn_ok), default=None),
        "first_attack": min((int(e["round"]) for e in w["events"] if e["kind"] == "attack"), default=None),
        "largest_room_share_Q4": round(max(collections.Counter(r["room"] for r in R if r["r"] >= 151).values()) / max(1, sum(1 for r in R if r["r"] >= 151)), 3),
    })
json.dump(res, open(sys.argv[2], "w"), indent=1, default=str)
print(len(res))
