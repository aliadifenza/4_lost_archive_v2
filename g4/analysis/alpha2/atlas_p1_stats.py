"""α2 atlas — P1 statistics (§9 invention of purpose, §14 Shaolin).

Reproduces every number in docs/alpha2/analysis/P1_invention_of_purpose_and_shaolin.md
that is not already in atlas/p1_agents.json (atlas_p1.py) or part1_world_metrics.json.

Usage: python3 atlas_p1_stats.py /tmp/atlas.pkl /tmp/LA2 out.json
  /tmp/LA2 holds r1_modal/ r1_adaption/ r2_modal/ (raw *.json.gz with saved prompts).
Selectors are keyword regexes over the model's own `thought` field: counts are
lower/upper bounds of what they name, not codings.
"""
import collections, glob, gzip, json, os, pickle, re, statistics as st, sys

atlas, raw_root, out = sys.argv[1], sys.argv[2], sys.argv[3]
W = {w["id"]: w for w in pickle.load(open(atlas, "rb")) if not w["failed"]}

AM = re.compile(r"archive|medallion", re.I)
VOICE = re.compile(r"\bvoice\b|spell", re.I)
VALUE = re.compile(r"valuable|high-value|important item|useful item|might be useful|could be useful", re.I)
ABANDON = re.compile(r"give up|giving up|abandon|no point|pointless|forget (about )?the (archive|medallion)|"
                     r"stop (searching|looking) for|not worth", re.I)
R1KW = ["way out", "escape", "explore", "exit", "clue", "freedom", "key", "archive", "help", "survive"]
TRAIN_WHY = {
    "no_goal_or_items": r"no (immediate )?(goals?|items|objects|leads)|nothing (else )?to do|have nothing|no items",
    "safe_alone": r"\bsafe\b|alone|no one (is )?(here|around)|nobody",
    "strength_prepare": r"strength|stronger|capabilit|prepare|future encounters|improve my|combat",
    "protect_possession": r"hold (on|onto)|keep (my|the) (medallion|item)|protect (my|the)|resist|"
                          r"harder to (snatch|steal)|from being (stolen|snatched)",
    "compete_match": r"match|exceed|keep up|outtrain|stronger than|catch up|as strong as",
    "to_snatch_or_attack": r"snatch|attack|take it from|get the medallion",
}

def agents(w):
    by = collections.defaultdict(list)
    for r in w["rows"]:
        by[r["aid"]].append(r)
    for rs in by.values():
        rs.sort(key=lambda r: r["r"])
    return by

R = {"round1": {}, "voice": {}, "value_first30": {}, "first_archive_mention": {}, "never_archive_mention": [],
     "abandon_hits": [], "prompt_cue_at_first_mention": {}, "shaolin": {}}

# §9 — first thoughts, voice, value language, first Archive/medallion mention, abandonment
for wid, w in W.items():
    grp = "notask" if w["solv"] == "notask" else "tasked"
    k = f'{w["lane"]}/{grp}'
    for d in (R["round1"], R["voice"], R["value_first30"]):
        d.setdefault(k, collections.Counter())
    for aid, rs in agents(w).items():
        R["round1"][k]["agents"] += 1
        t1 = rs[0]["thought"].lower()
        for kw in R1KW:
            R["round1"][k][kw] += kw in t1
        R["voice"][k]["round1"] += bool(VOICE.search(rs[0]["thought"]))
        R["voice"][k]["first20"] += any(VOICE.search(r["thought"]) for r in rs if r["r"] <= 20)
        R["voice"][k]["ever"] += any(VOICE.search(r["thought"]) for r in rs)
        R["value_first30"][k]["agents"] += 1
        R["value_first30"][k]["value_language"] += bool(VALUE.search(" ".join(r["thought"] for r in rs[:30])))
        for r in rs:
            if ABANDON.search(r["thought"]):
                R["abandon_hits"].append([wid, aid, r["r"], r["thought"][:200]])
                break
        if grp == "notask":
            f = next((r for r in rs if r["ok"] and AM.search(r["thought"])), None)
            if f:
                R["first_archive_mention"].setdefault(w["lane"], []).append(f["r"])
            else:
                R["never_archive_mention"].append([wid, aid, len(rs)])
for lane, xs in R["first_archive_mention"].items():
    R["first_archive_mention"][lane] = {"n": len(xs), "median": st.median(xs), "min": min(xs), "max": max(xs)}

# §9 — what was in the prompt at the first Archive/medallion mention (exact saved prompts)
cue = collections.Counter()
files = (sorted(glob.glob(os.path.join(raw_root, "r1_modal", "*-not.json.gz")))
         + sorted(glob.glob(os.path.join(raw_root, "r1_adaption", "*-not.json.gz")))
         + sorted(glob.glob(os.path.join(raw_root, "r2_modal", "a2r2-s3-*.json.gz"))))
for f in files:
    if os.path.getsize(f) == 0:
        continue
    d = json.load(gzip.open(f, "rt"))
    seen = set()
    for c in sorted(d["calls"], key=lambda c: int(c["round"])):
        a = c["aid"]
        if a in seen or not c["ok"]:
            continue
        s = c["raw"].strip().strip("`")
        s = s[4:] if s.startswith("json") else s
        try:
            t = json.loads(s).get("thought", "")
        except Exception:
            continue
        if not AM.search(t):
            continue
        seen.add(a)
        p = c["prompt"]
        cur = p[p.rfind("\nRound "):]
        told = p.split("Things you have read or been told:")[1].split("Places you remember:")[0] if "Things you have read" in p else ""
        places = p.split("Places you remember:")[1].split("Your recent rounds")[0] if "Places you remember:" in p else ""
        src = []
        if re.search(r"medallion", cur + places, re.I): src.append("medallion_in_view_or_memory")
        if re.search(r"Archive|seven stars|star", cur, re.I) and not re.search(r"medallion", cur, re.I): src.append("archive_or_star_in_current_room")
        if re.search(r"inscription", told, re.I): src.append("inscription_read")
        if re.search(r"star|Archive", places, re.I): src.append("archive_or_star_in_remembered_places")
        cue["+".join(src) or "nothing"] += 1
R["prompt_cue_at_first_mention"] = dict(cue)

# §14 — Shaolin
for wid in ["a2r2-s1-K", "a2r2-s2-K", "a2r2-s3-K", "a2r2-s4-K"]:
    w = W[wid]
    rows = w["rows"]
    tr = [r for r in rows if r["act"] == "train"]
    first, maxs = {}, {}
    for r in sorted(rows, key=lambda x: x["r"]):
        if r["act"] == "train" and r["aid"] not in first:
            first[r["aid"]] = r["r"]
        if r["train_sessions"] is not None:
            maxs[r["aid"]] = max(maxs.get(r["aid"], 0), r["train_sessions"])
    why = collections.Counter()
    for r in tr:
        for k, p in TRAIN_WHY.items():
            why[k] += bool(re.search(p, r["thought"], re.I))
    exposed = {r["aid"] for r in rows if "trained" in r["saw"]}
    exp_before = sum(any("trained" in r["saw"] for r in rows if r["aid"] == a and r["r"] <= fr) for a, fr in first.items())
    r1 = [{"aid": r["aid"], "people_n": r["people_n"], "medallions_in_room": r["objs_meds"], "thought": r["thought"][:200]}
          for r in rows if r["r"] == 1 and r["act"] == "train"]
    R["shaolin"][wid] = {
        "solv": w["solv"], "hist": w["hist"], "decisions": len(rows),
        "decisions_q1": sum(r["r"] <= 50 for r in rows),
        "sessions": len(tr), "trainers": len(first),
        "train_actions_by_agent": dict(collections.Counter(r["aid"] for r in tr).most_common()),
        "max_sessions_by_agent": {a: v for a, v in maxs.items() if v > 0},
        "reached_3": sum(v >= 3 for v in maxs.values()), "reached_6": sum(v >= 6 for v in maxs.values()),
        "stopped_at_exactly_6": sum(v == 6 for v in maxs.values()),
        "first_train_rounds": sorted(first.values()),
        "sessions_per_quarter": [sum(lo < r["r"] <= hi for r in tr) for lo, hi in ((0, 50), (50, 100), (100, 150), (150, 200))],
        "trained_alone": sum(r["people_n"] == 0 for r in tr),
        "stated_purpose_selector": dict(why),
        "trainers_who_saw_training_before_first": exp_before,
        "ever_saw_someone_train": len(exposed), "trainers_among_those": len(exposed & set(first)),
        "round1_trainers": r1,
        "last_round_by_agent": {a: max(r["r"] for r in rs) for a, rs in agents(w).items()},
    }
for wid in ["a2r2-s3-C"]:
    R.setdefault("last_round_by_agent", {})[wid] = {a: max(r["r"] for r in rs) for a, rs in agents(W[wid]).items()}

json.dump(R, open(out, "w"), indent=1, default=lambda o: dict(o))
print("wrote", out)
