"""α2 Round I (a2r1) rapid ecological readout — Claude, 11 Dec 2026. Exploratory; reuses ecology_t1.analyse and
deterministic_eval.run7 (G4 tools) on the 24 Modal GPU worlds. Usage: python3 round1_readout.py <modal_gpu dir> <out.json>"""
import collections, glob, gzip, json, os, re, statistics as st, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, os.path.join(HERE, "..", "property_eval_rebuilt"))
import ecology_t1 as E
import g4_all_runs as G
import deterministic_eval as D

E.WIN = [(1, 50), (51, 100), (101, 150), (151, 200)]
E.COND = lambda c: c["solvability"] + "/" + ("".join(c["history"]) or "none")


def load(p):
    d = json.load(gzip.open(p, "rt")); g = d["summary"]["generations"]
    return d, dict(run="alpha2 Round I", world=d["seed"], family="la3 new world", T=1.0, cond=d["condition"],
                   rounds=d["rounds"], truncated=d["truncated"], bug=None, calls=G.norm_calls(d["calls"]),
                   msgs=G.norm_msgs(d["summary"]["messages"]), outcome=G.gen_outcome(g), log=d["log"])


def snatch_results(d):
    c = collections.Counter()
    for e in d["log"]:
        if e["kind"] == "action" and e["action"] == "snatch":
            r = str(e["result"])
            c["success" if r.startswith("you snatch") else "lost_race" if r.startswith("too late") else
              "not_carrying" if "is not carrying" in r else "not_within_reach" if "not within reach" in r else "other:" + r[:40]] += 1
    return dict(c)


out = []
for p in sorted(glob.glob(sys.argv[1] + "/a2r1-*.json.gz")):
    d, w = load(p)
    eco = E.analyse(p)
    try:
        r7 = D.run7(w)
    except Exception as ex:  # noqa: BLE001
        r7 = {"error": repr(ex)[:200]}
    g = d["summary"]["generations"][0]
    out.append({"seed": d["seed"], "group": d["group"], "solv": d["condition"]["solvability"],
                "history": "".join(d["condition"]["history"]) or "none", "eco": eco, "run7": r7,
                "snatch_results": snatch_results(d), "tech": g["events"], "summary_actions": d["summary"]["action_counts"],
                "messages": d["summary"]["messages"], "gives": g["gives"], "attacks": g["attacks"], "killed": g["killed"],
                "snatches_ok": g["snatches"], "max_med": g["max_medallions_held"], "insp": g["rooms_inspected_per_agent"],
                "placements": g.get("placements")})
json.dump(out, open(sys.argv[2], "w"), indent=1, default=str)
print("worlds", len(out))
