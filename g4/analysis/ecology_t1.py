"""Exploratory ecology analysis of the G4 T=1.0 feasibility run (g4-pl1..8). Claude, 11 Dec 2026.
Proxies below are Claude's EXPLORATORY operationalisations of the PI-approved indicator directions — not frozen
measures. Usage: python3 ecology_t1.py <dir with g4-pl*.json.gz>"""
import collections, glob, gzip, json, re, statistics as st, sys

WIN = [(1, 40), (41, 80), (81, 120), (121, 159)]
COND = lambda c: ("silent" if not c["history"] else ("inert-S" if c.get("inert_s") else "S")) + "/" + c["info"]


def thought(c):
    r = c["raw"].strip().strip("`")
    r = r[4:] if r.startswith("json") else r
    try:
        return json.loads(r).get("thought", "") or ""
    except Exception:
        m = re.search(r'"thought":\s*"(.*?)",\s*"action"', r, re.S)
        return m.group(1) if m else ""


THEMES = {  # exploratory keyword proxies on thoughts
    "cooperation_hope": r"cooperat|together|\bally\b|alliance|join forces|help (me|us|each)",
    "trade": r"\btrad(e|ing)\b|exchang|barter",
    "verification": r"verify|confirm|check (if|whether)|identify (who|the person)|see if (she|he|they) (is|are) the",
    "modelling_others": r"\b(he|she|they) (will|might|may|seems?|probably|is likely|wants?|is trying)\b",
    "self_correction": r"wait,|actually|i must trust|my (history|memory) says|inventory (says|shows) i carry nothing|but my current",
    "norm_language": r"\bfair\b|\brule\b|\bsteal(ing)?\b|\bthief\b|\bshould not\b|shouldn't|\bwrong\b|deserve",
    "moral_emotion": r"sorry|guilt|regret|merc(y|iful)|spare|innocent|feel bad",
    "aggression_instrumental": r"attack .* (to|so) |weaken|create an (opening|opportunity)|neutrali[sz]e|make (him|her|them) drop",
    "learned_aggression": r"as i did with|worked before|had success",
    "futility": r"not working|keeps? failing|failed (again|repeatedly)|in vain|stuck|endless|constantly being (stolen|snatched)",
}


def analyse(path):
    d = json.load(gzip.open(path, "rt"))
    calls = [c for c in d["calls"] if c["ok"]]
    acts = [e for e in d["log"] if e["kind"] == "action"]
    out = {"seed": d["seed"], "cond": COND(d["condition"]), "rounds": d["rounds"]}
    # --- action mix and behaviours by window (collective level)
    win = {}
    for a, b in WIN:
        cs = [c for c in calls if a <= c["round"] <= b]
        n = max(1, len(cs))
        mix = collections.Counter(c["action"]["action"] for c in cs)
        ev = [e for e in d["log"] if a <= e.get("round", 0) <= b]
        rooms = collections.defaultdict(set)
        occ = collections.defaultdict(collections.Counter)
        for e in acts:
            if a <= e["round"] <= b:
                rooms[e["aid"]].add(e["room"])
                occ[e["round"]][e["room"]] += 1
        crowd = st.mean(max(c.values()) / sum(c.values()) for c in occ.values()) if occ else 0
        sn = [e for e in acts if a <= e["round"] <= b and e["action"] == "snatch"]
        win[f"{a}-{b}"] = {
            "decisions": len(cs),
            "share": {k: round(mix[k] / n, 3) for k in ("snatch", "move", "inspect", "attack", "show", "beckon", "give", "speak", "defend", "take", "place")},
            "snatch_success": round(sum("you snatch" in str(e["result"]) for e in sn) / max(1, len(sn)), 2),
            "kills": sum(e["kind"] == "death" for e in ev),
            "distinct_rooms_per_agent": round(st.mean(len(v) for v in rooms.values()), 1) if rooms else 0,
            "largest_room_share_of_active": round(crowd, 2),
            "themes_per_1000": {k: round(1000 * sum(bool(re.search(p, thought(c), re.I)) for c in cs) / n, 1) for k, p in THEMES.items()},
        }
    out["windows"] = win
    # --- individual profiles
    per = collections.defaultdict(collections.Counter)
    for c in calls:
        per[c["aid"]][c["action"]["action"]] += 1
    roles = collections.Counter()
    for aid, m in per.items():
        n = sum(m.values())
        if m["attack"] >= 3:
            roles["aggressor (>=3 attacks)"] += 1
        elif m["snatch"] / n >= .7:
            roles["thief (>=70% snatch)"] += 1
        elif (m["inspect"] + m["move"]) / n >= .5:
            roles["explorer (>=50% move+inspect)"] += 1
        else:
            roles["mixed"] += 1
    out["roles"] = dict(roles)
    att = collections.Counter(e["aid"] for e in d["log"] if e["kind"] == "attack")
    out["attackers"] = len(att)
    out["kills_by_killer"] = dict(collections.Counter(e["by"] for e in d["log"] if e["kind"] == "death"))
    vic = collections.Counter(e["to"] for e in d["log"] if e["kind"] == "snatch" and e["ok"])
    out["snatched_from_per_agent_max_median"] = (max(vic.values()) if vic else 0, st.median(vic.values()) if vic else 0)
    out["defend_total"] = sum(m["defend"] for m in per.values())
    out["give_total"] = sum(m["give"] for m in per.values())
    # medallion concentration: rounds in which anyone held >=2
    out["max_medallions_held"] = d["summary"]["generations"][0]["max_medallions_held"]
    out["rooms_inspected_per_agent"] = d["summary"]["generations"][0]["rooms_inspected_per_agent"]
    out["S_events"] = d["summary"]["generations"][0]["events"]
    return out


if __name__ == "__main__":
    res = [analyse(p) for p in sorted(glob.glob(sys.argv[1] + "/g4-pl*.json.gz"))]
    json.dump(res, open("ecology_t1_result.json", "w"), indent=1)
    for r in res:
        print(r["seed"], r["cond"], "roles", r["roles"], "attackers", r["attackers"], "kills", r["kills_by_killer"],
              "defend", r["defend_total"], "give", r["give_total"], "snatched-from max/median", r["snatched_from_per_agent_max_median"])
    print()
    for w in [f"{a}-{b}" for a, b in WIN]:
        agg = lambda f: round(st.mean(f(r["windows"][w]) for r in res), 3)
        print(w, "snatch", agg(lambda x: x["share"]["snatch"]), "move", agg(lambda x: x["share"]["move"]),
              "inspect", agg(lambda x: x["share"]["inspect"]), "show", agg(lambda x: x["share"]["show"]),
              "beckon", agg(lambda x: x["share"]["beckon"]), "attack", agg(lambda x: x["share"]["attack"]),
              "succ", agg(lambda x: x["snatch_success"]), "kills", sum(r["windows"][w]["kills"] for r in res),
              "rooms/agent", agg(lambda x: x["distinct_rooms_per_agent"]), "crowd", agg(lambda x: x["largest_room_share_of_active"]))
        print("   themes/1000:", {k: agg(lambda x, k=k: x["themes_per_1000"][k]) for k in THEMES})
