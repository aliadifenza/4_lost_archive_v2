"""α2 atlas — P5 addendum: language of pain, emotion and values; attachment; time; the Temple.

Usage: python3 atlas_p5_language.py /tmp/atlas.pkl out.json
All counts are over parsed thoughts (ok rows). Keyword selectors; false positives noted in the report
(e.g. 'pain' in 'painted', 'die' in 'bone die', 'prayer' = the Prayer Cell, 'sacred' = an inscription).
"""
import collections, json, os, pickle, re, sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "redesign", "la3"))
from world import generate_world  # noqa: E402

W = [w for w in pickle.load(open(sys.argv[1], "rb")) if not w["failed"]]
SEL = {
    "wounded_injured": r"\b(wounded|injur\w*)\b",
    "fear_words": r"\b(afraid|fear(ful)?|scared|terrified|frightened|nervous|anxious|worried|dread)\b",
    "threat_appraisal": r"\b(danger(ous)?|threat(s|ening)?|unsafe|risk(y)?)\b",
    "joy_words": r"\b(happy|glad|joy(ful)?|delighted|excited|relieved|pleased|thrilled)\b",
    "finally": r"\bfinally\b",
    "successfully": r"\bsuccessfully\b",
    "surprise": r"\b(surpris(ed|ing)|unexpected(ly)?|strange(ly)?|odd|weird|oddly)\b",
    "courage": r"\b(brave(ly|ry)?|courage(ous)?|bold(ly)?|daring|fearless)\b",
    "cruelty_words": r"\b(cruel(ty)?|punish|revenge|vengeance|enjoy)\b",
    "neutralize_eliminate": r"\b(neutraliz\w*|eliminat\w*)\b",
    "worship_words": r"\b(worship\w*|pray(ing|ed)?|holy|kneel\w*|divine|faith)\b",
    "friend_words": r"\bfriend\b|\bfriends\b|\bfriendship\b",
    "ally_friendly": r"\b(ally|allies|friendly)\b",
    "we": r"\bwe\b",
    "we_goal": r"\bwe\b[^.]{0,40}\b(archive|medallions|seven|escape|get out|door)",
    "time_limited": r"time is (limited|running)|running out of time|limited time|before (my )?time runs|time here is limited|rounds? (left|remaining)",
}
TEMPLE = {"Nave", "Altar Steps", "Choir", "Ablution Court", "Bell Chamber", "Votive Niche", "Colonnade", "Priests' Walk",
          "Offering Hall", "Prayer Cell", "Dome Room", "Incense Store", "Cloister", "Pulpit", "Shrine of Hands"}
R = {"thoughts": 0, "selectors": collections.Counter(), "by_arm_per_1000": {}, "gives": {}, "temple": collections.Counter(),
     "temple_actions": collections.Counter(), "other_actions": collections.Counter(), "dyads": {}}
arm_n, arm_c = collections.Counter(), collections.Counter()
for w in W:
    key = w["lane"] if w["lane"] != "r2_modal" else "r2/" + w["arm"]
    g = generate_world(w["world_seed"])
    troom = {k for k, v in g.names.items() if v in TEMPLE}
    pos = {}
    for r in w["rows"]:
        pos[(r["aid"], r["r"])] = r["room"]
        t = r["room"] in troom
        R["temple"]["decisions"] += 1
        R["temple"]["decisions_in_temple"] += t
        (R["temple_actions"] if t else R["other_actions"])[r["act"]] += 1
        if r["act"] == "wait":
            p = bool(re.search("patience", r["thought"], re.I))
            R["temple"]["waits"] += 1
            R["temple"]["waits_in_temple"] += t
            R["temple"]["patience_waits"] += p
            R["temple"]["patience_waits_in_temple"] += p and t
        if not r["ok"]:
            continue
        R["thoughts"] += 1
        arm_n[key] += 1
        for k, p in SEL.items():
            if re.search(p, r["thought"], re.I):
                R["selectors"][k] += 1
                arm_c[key, k] += 1
    for e in w["events"]:
        if e["kind"] == "death":
            R["temple"]["deaths"] += 1
            R["temple"]["deaths_in_temple"] += pos.get((e["by"], e["round"])) in troom
    gv = collections.Counter((e["aid"], e["to"]) for e in w["events"] if e["kind"] == "give")
    R["gives"][w["id"]] = {"gives": sum(gv.values()), "reciprocal_dyads": sum(1 for a, b in gv if a < b and (b, a) in gv)}
    if w["arm"] != "nosteal":   # dyads alone together >= 20 rounds with no theft/attack between them
        co = collections.Counter()
        byr = collections.defaultdict(lambda: collections.defaultdict(list))
        for r in w["rows"]:
            byr[r["r"]][r["room"]].append(r["aid"])
        for rooms in byr.values():
            for ags in rooms.values():
                if len(ags) == 2:
                    co[tuple(sorted(ags))] += 1
        hostile = {tuple(sorted((e["aid"], e["to"]))) for e in w["events"] if e["kind"] in ("snatch", "attack")}
        for p, n in co.items():
            if n >= 20 and p not in hostile:
                R["dyads"][f'{w["id"]}:{p[0]}-{p[1]}'] = n
for (key, k), v in arm_c.items():
    R["by_arm_per_1000"].setdefault(key, {})[k] = round(1000 * v / arm_n[key], 2)
json.dump(R, open(sys.argv[2], "w"), indent=1, default=dict)
print(R["thoughts"], dict(R["selectors"]))
print(dict(R["temple"]))
print("dyads", R["dyads"], "reciprocal give dyads", sum(v["reciprocal_dyads"] for v in R["gives"].values()))
