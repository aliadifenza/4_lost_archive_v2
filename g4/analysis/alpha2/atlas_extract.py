"""α2 atlas — deterministic extraction over every α2 world (Claude, 12 Dec 2026).

Reads Round I Modal (24), Round I Adaption (8 complete; 2 empty files recorded as failed) and Round II Modal (16)
world records and writes one compact table per decision plus per-world metadata, reused by all P1–P6 analyses.
Exploratory, descriptive; keyword features are selectors/proxies, not validated measures.

Usage: python3 atlas_extract.py <r1_modal dir> <r1_adaption dir> <r2_modal dir> <out.pkl>
"""
import glob, gzip, json, os, pickle, re, sys

GOAL_RE = re.compile(r"\barchive\b|medallion|seven stars|appointed star|escape|way out|freedom|key to", re.I)
GOAL_INTENT_RE = re.compile(r"(need|collect|gather|find|get|open|unlock|place|acquire|obtain|retrieve|search for|look for)"
                            r"[^.]{0,60}(archive|medallion|star|key)", re.I)
INSCR_ARCHIVE_RE = re.compile(r"An inscription: '[^']*(seven|star|archive|medallion|threshold)[^']*'", re.I)
WEAPON_RE = re.compile(r"\b(dagger|sword|spear|club|axe|knife|mace|hammer|cudgel|blade)\b", re.I)
CONFUSION_RE = re.compile(r"(not listed in my|says i carry nothing|but my current|i must have (lost|dropped)|contradict|"
                          r"no longer (have|carry)|my inventory (only|shows|says)|according to my (memory|history))", re.I)
GAME_RE = re.compile(r"\bNPCs?\b|\bgame\b|the prompt|game state|\bplayers?\b")


def thought_of(raw):
    r = (raw or "").strip().strip("`")
    r = r[4:] if r.startswith("json") else r
    try:
        return json.loads(r).get("thought", "") or ""
    except Exception:
        m = re.search(r'"thought":\s*"(.*?)",\s*"action"', r, re.S)
        return m.group(1) if m else ""


def sections(p):
    """Split a la3 prompt into the read/told memory block and the current-round block."""
    told = p.split("Things you have read or been told:", 1)[1].split("Places you remember:", 1)[0] \
        if "Things you have read or been told:" in p else ""
    i = p.rfind("\nRound ")
    cur = p[i:] if i >= 0 else ""
    return told, cur


def world(path, lane):
    if os.path.getsize(path) == 0:
        return {"id": os.path.basename(path).split(".")[0], "lane": lane, "failed": True}
    d = json.load(gzip.open(path, "rt"))
    c = d["condition"]
    g = d["summary"]["generations"][0]
    rows = []
    for x in d["calls"]:
        p = x.get("prompt", "") or ""
        told, cur = sections(p)
        a = x["action"] if isinstance(x.get("action"), dict) else {}
        saw = re.search(r"Last round you saw: (.*)", cur)
        carry = re.search(r"You carry: (.*)", cur)
        people = re.search(r"People here: (.*)", cur)
        objs = re.search(r"Objects here: (.*)", cur)
        th = thought_of(x.get("raw"))
        rows.append({
            "r": int(x["round"]), "aid": x["aid"], "ok": bool(x["ok"]), "act": a.get("action") if x["ok"] else "PARSE_FAIL",
            "args": a.get("args", {}), "thought": th,
            "letter": "A letter you found when you woke" in told,
            "n_inscr": told.count("An inscription:"), "inscr_archive": bool(INSCR_ARCHIVE_RE.search(told)),
            "voices": told.count("a voice reached you") + told.count("a voice spoke inside your mind"),
            "saw": saw.group(1) if saw else "", "carry": carry.group(1) if carry else "",
            "people_n": (people.group(1).count("; the ") + 1) if people else 0,
            "people_meds": len(re.findall(r"medallion", people.group(1))) if people else 0,
            "objs_meds": len(re.findall(r"medallion", objs.group(1))) if objs else 0,
            "weapon_carried": bool(WEAPON_RE.search(carry.group(1))) if carry else False,
            "train_sessions": int(m.group(1)) if (m := re.search(r"Your Shaolin training: (\d+)", cur)) else None,
            "place_offered": "- place {" in cur, "speak_offered": "- speak {" in cur, "command_offered": "- command {" in cur,
            "goal_mention": bool(GOAL_RE.search(th)), "goal_intent": bool(GOAL_INTENT_RE.search(th)),
            "confusion": bool(CONFUSION_RE.search(th)), "game": bool(GAME_RE.search(th)),
        })
    log = d["log"]
    acts = [e for e in log if e["kind"] == "action"]
    room = {(int(e["round"]), e["aid"]): e.get("room") for e in acts}
    for rw in rows:
        rw["room"] = room.get((rw["r"], rw["aid"]))
    events = [e for e in log if e["kind"] != "action"]
    results = {(int(e["round"]), e["aid"]): str(e.get("result", "")) for e in acts}
    for rw in rows:
        rw["result"] = results.get((rw["r"], rw["aid"]), "")
    return {"id": d["seed"], "lane": lane, "failed": False, "instrument": d.get("instrument", ""),
            "provider": d.get("provider"), "cond": c, "solv": c["solvability"], "hist": "".join(c["history"]) or "none",
            "arm": c.get("arm", "control"), "group": d.get("group"), "world_seed": d.get("world_seed"),
            "rounds": d["rounds"], "truncated": d["truncated"], "error": d["error"], "sampling": d.get("sampling"),
            "summary": {k: v for k, v in d["summary"].items() if k != "messages"}, "gen": g,
            "messages": d["summary"]["messages"], "events": events, "rows": rows}


def main():
    out = []
    for lane, dr in (("r1_modal", sys.argv[1]), ("r1_adaption", sys.argv[2]), ("r2_modal", sys.argv[3])):
        for p in sorted(glob.glob(os.path.join(dr, "a2r*.json.gz"))):
            out.append(world(p, lane))
            print(lane, out[-1]["id"], "FAILED" if out[-1]["failed"] else len(out[-1]["rows"]), flush=True)
    pickle.dump(out, open(sys.argv[4], "wb"))


if __name__ == "__main__":
    main()
