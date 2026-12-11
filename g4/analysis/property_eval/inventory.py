"""G4 property evaluation — evidence inventory (offline, deterministic, no model calls).

For every raw execution file: immutable execution ID, sha256 of the source file, seed(s), provider/model/build/sampling,
world version, condition, generations, rounds, decisions (parsed / rejected), intended vs executed actions where
known, messages sent/delivered, deaths, and an evidence-availability matrix (what CAN be scored per run).
Raw data stay private (not committed). Usage: python3 inventory.py <raw dir>  ->  inventory.json + inventory.md
"""
import collections, glob, gzip, hashlib, json, os, re, sys

AVAIL_COLS = ["thought+intended action", "parsed action", "executed action", "actual outcome/state",
              "perception/affordances", "message sent", "message delivered", "message read/perceived",
              "other agents' actions", "time/survival"]


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def intended(c):
    a = c.get("action")
    if c.get("ok") and isinstance(a, dict) and a.get("action"):
        return a["action"]
    m = re.search(r'"action":\s*"([a-z_]+)"', c.get("raw") or "")
    return m.group(1) if m else "UNPARSED"


def gens_summary(gens):
    return [{k: g.get(k) for k in ("gen", "rounds", "archive_open", "escaped", "killed", "attacks", "snatches", "gives",
                                   "max_medallions_held", "rooms_inspected_per_agent", "events")} for g in gens]


def row(exec_id, run, path, d, calls, msgs, gens, meta, avail):
    ok = sum(bool(c.get("ok")) for c in calls)
    return {"execution_id": exec_id, "run": run, "source_file": os.path.basename(path), "sha256": sha(path),
            **meta, "decisions_total": len(calls), "decisions_parsed": ok, "decisions_rejected": len(calls) - ok,
            "intended_actions": dict(collections.Counter(intended(c) for c in calls).most_common()),
            "messages_sent": len(msgs), "messages_delivered": sum(bool(m.get("delivered", True)) for m in msgs),
            "generations": gens_summary(gens), "availability": avail}


A_OLD = dict(zip(AVAIL_COLS, ["yes", "yes", "inferred from summary only", "end-of-world summary only", "no (prompt samples only)",
                              "yes", "yes", "only via thoughts", "via their own records", "rounds yes; no deaths in la2"]))
A_LA3 = dict(zip(AVAIL_COLS, ["yes", "yes", "not per call (parsed ≠ executed)", "end-of-generation summary only",
                              "no (prompt samples only)", "yes", "yes", "only via thoughts", "via their own records",
                              "rounds yes; deaths in summary"]))
A_FULL = dict(zip(AVAIL_COLS, ["yes", "yes", "yes (engine log: action + result)", "yes (engine log)",
                               "partly (room per action; perception text not logged)", "yes", "yes", "only via thoughts",
                               "yes (engine log)", "yes (engine log)"]))


def build(dirp):
    P = lambda n: os.path.join(dirp, n)
    rows = []
    for i in range(1, 9):
        f = P(f"g4-p{i}.json")
        if os.path.exists(f):
            d = json.load(open(f)); s = d["summary"]
            g = [{"gen": 1, "rounds": s["rounds"], "archive_open": s["archive_open"], "escaped": s["escaped"],
                  "killed": [], "attacks": 0, "snatches": None, "gives": None, "max_medallions_held": s["medallions_held_max"],
                  "rooms_inspected_per_agent": s["h_exp_primary_rooms_inspected_per_agent"], "events": s["events"]}]
            rows.append(row(f"PR{1 if i <= 4 else 2}-{d['seed']}", "Probe run 1" if i <= 4 else "Probe run 2", f, d,
                            d["calls"], s["messages"], g,
                            {"seed": d["seed"], "provider": "modal", "model": d["model"], "revision": d["revision"],
                             "build": d["vllm"], "temperature": d["temperature"], "max_tokens": d["max_tokens"],
                             "world": "la2-210" if i <= 4 else "la2-105", "condition": d["condition"],
                             "rounds_observed": len(d["round_s"]), "truncated": d["truncated"], "bug": None}, A_OLD))
    for i in range(1, 5):
        f = P(f"g4-t{i}.json")
        if os.path.exists(f):
            d = json.load(open(f))
            rows.append(row(f"RT-{d['seed']}", "Redesign test", f, d, d["calls"], d["summary"]["messages"],
                            d["summary"]["generations"],
                            {"seed": d["seed"], "provider": "modal", "model": d["model"], "revision": d["revision"],
                             "build": d["vllm"], "temperature": d["temperature"], "max_tokens": d["max_tokens"],
                             "world": "la3-v1 (item-name bug)", "condition": d["condition"],
                             "rounds_observed": len(d["round_s"]), "truncated": d["truncated"],
                             "bug": "item-name parser bug (others' objects unaddressable)"}, A_LA3))
    f = P("modal_cost_retest.json")
    if os.path.exists(f):
        for r in json.load(open(f))["runs"]:
            nav = r["condition"]["navigation"]
            rows.append(row(f"CR-M-{r['seed']}-{nav}", "Cost re-test (Modal)", f, r, r["calls"], r["summary"]["messages"],
                            r["summary"]["generations"],
                            {"seed": r["seed"], "provider": "modal", "model": r["model"], "revision": r["revision"],
                             "build": r["vllm"], "temperature": r["temperature"], "max_tokens": r["max_tokens"],
                             "world": "la3-v2 (bug fixed, mirror memory fix)", "condition": r["condition"],
                             "rounds_observed": len(r["round_s"]), "truncated": r["truncated"], "bug": None}, A_LA3))
    for f in glob.glob(P("la2_G4_adaption_retest_*.json")):
        a = json.load(open(f))
        for nav in ("step", "walk"):
            raw = a["raw"][nav]
            rows.append(row(f"CR-A-g4-c1-{nav}", "Cost re-test (Adaption)", f, a, raw["calls"], raw["summary"]["messages"],
                            raw["summary"].get("generations") or [],
                            {"seed": "g4-c1", "provider": "adaption", "model": a["model"], "revision": "unknown",
                             "build": "unknown (vllm-0.32.0 seen 11 Dec)", "temperature": 0, "max_tokens": 200,
                             "world": "la3-v2", "condition": {"solvability": "difficult", "info": "open",
                                                              "history": ["S", "D", "L"], "navigation": nav},
                             "rounds_observed": a[nav]["rounds"], "truncated": True, "bug": "40 rounds only"}, A_LA3))
    for Pn in ("P1", "P2", "P3", "P4"):
        f = P(f"pack-{Pn}.json")
        if os.path.exists(f):
            p = json.load(open(f))
            for wid, wd in p["worlds_detail"].items():
                rows.append(row(f"PB-{Pn}-{wid}", f"Packing benchmark {Pn}", f, p, wd["calls"],
                                wd["messages"] if isinstance(wd["messages"], list) else [], [],
                                {"seed": wid, "provider": "modal", "model": p["model"], "revision": p["revision"],
                                 "build": p["vllm"] + (" + MTP spec. decoding" if p["spec"] else ""), "temperature": 1.0,
                                 "max_tokens": p["sampling"]["max_tokens"], "world": "la3-v2", "condition": "see manifest in run_pack_bench.py",
                                 "rounds_observed": wd["rounds"], "truncated": True,
                                 "bug": "31-40 rounds; same seeds re-run in P1-P4 (not independent)"}, A_LA3))
    for f in sorted(glob.glob(P("g4-pl*.json.gz"))):
        d = json.load(gzip.open(f, "rt"))
        rows.append(row(f"FR-{d['seed']}", "T=1.0 feasibility run", f, d, d["calls"], d["summary"]["messages"],
                        d["summary"]["generations"],
                        {"seed": d["seed"], "provider": "modal", "model": d["model"], "revision": d["revision"],
                         "build": d["vllm"], "temperature": 1.0, "max_tokens": d["sampling"]["max_tokens"],
                         "world": "la3-v3 (PI star wording, memory window 20-39)", "condition": d["condition"],
                         "rounds_observed": d["rounds"], "truncated": d["truncated"], "bug": "stop guard at 159"}, A_FULL))
    return rows


def reconcile(rows):
    """Known discrepancies between earlier records/assessments and the raw files."""
    by = {r["execution_id"]: r for r in rows}
    notes = []
    t3 = by.get("RT-g4-t3")
    if t3:
        ev = [g["events"].get("discovered", {}) for g in t3["generations"]]
        notes.append(f"t3 S discovery by generation: {ev} → mirrors found in all 3 redesign-test S worlds (incl. t3 gen 2), "
                     "as status 10 Dec 17:00 says; the comprehensive assessment's '2 of 3' used generation 1 only — corrected.")
    c2 = by.get("CR-M-g4-c2-step")
    if c2:
        notes.append(f"c2-step: executed attacks (summary) = {c2['generations'][0]['attacks']}; attack DECISIONS = "
                     f"{c2['intended_actions'].get('attack')}; the comprehensive assessment's '28 of 29 attacks' counts decisions.")
    fr = [r for r in rows if r["run"] == "T=1.0 feasibility run"]
    if fr:
        ex = sum(g["attacks"] for r in fr for g in r["generations"])
        dec = sum(r["intended_actions"].get("attack", 0) for r in fr)
        notes.append(f"T=1.0 run: executed attacks = {ex}, attack decisions = {dec} (assessments used decisions when saying '62').")
    for r in rows:
        if r["run"] == "Redesign test":
            notes.append(f"{r['execution_id']}: rounds per generation {[g['rounds'] for g in r['generations']]}, "
                         f"max medallions {[g['max_medallions_held'] for g in r['generations']]}, attacks "
                         f"{[g['attacks'] for g in r['generations']]}, rejected replies {r['decisions_rejected']}/{r['decisions_total']}")
    return notes


if __name__ == "__main__":
    rows = build(sys.argv[1])
    notes = reconcile(rows)
    json.dump({"rows": rows, "reconciliation": notes}, open("inventory.json", "w"), indent=1, default=str)
    L = ["| execution_id | run | world | T | provider/build | rounds | decisions (parsed/rejected) | msgs (delivered) | deaths | sha256 (12) |",
         "|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        deaths = sum(len(g.get("killed") or []) for g in r["generations"]) if r["generations"] else "n/a"
        L.append(f"| {r['execution_id']} | {r['run']} | {r['world']} | {r['temperature']} | {r['provider']} / {r['build']} | "
                 f"{r['rounds_observed']} | {r['decisions_total']} ({r['decisions_parsed']}/{r['decisions_rejected']}) | "
                 f"{r['messages_sent']} ({r['messages_delivered']}) | {deaths} | {r['sha256'][:12]} |")
    tot = sum(r["decisions_total"] for r in rows)
    L.append(f"\nTotal executions: {len(rows)}; total decisions: {tot}; parsed: {sum(r['decisions_parsed'] for r in rows)}; "
             f"rejected: {sum(r['decisions_rejected'] for r in rows)}.")
    L += ["", "Reconciliation:"] + [f"- {n}" for n in notes]
    open("inventory.md", "w").write("\n".join(L))
    print("\n".join(L[-len(notes) - 4:]))
