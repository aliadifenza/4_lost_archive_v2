"""G4 probe analysis: per-run feasibility indicators from a probe JSON file.
Usage: python3 analyze_probe.py <probe.json> [world_dir]   (world_dir: folder holding the la2 package used)
Exploratory; not a confirmatory analysis.
"""
import collections
import json
import re
import sys

sys.path.insert(0, sys.argv[2] if len(sys.argv) > 2 else "probe")
from la2.world import generate_world  # noqa: E402


def thought(c):
    m = re.search(r'"thought"\s*:\s*"(.*?)"\s*,\s*"action"', c["raw"], re.S)
    return m.group(1) if m else ""


d = json.load(open(sys.argv[1]))
for run in d["runs"]:
    w = generate_world(run["seed"])
    calls, s = run["calls"], run["summary"]
    av = s["events"]["available"]
    per = collections.defaultdict(list)
    for c in calls:
        per[c["aid"]].append(c)
    medrooms = set(w.medallion_room.values())
    insp = collections.Counter()
    for a, cs in per.items():
        loc = w.chambers[a]
        for c in cs:
            act = c["action"]
            if act["action"] == "inspect":
                if loc == w.archive_room:
                    insp["archive"] += 1
                if loc in medrooms:
                    insp["medallion_rooms"] += 1
                for e, room in (("S", w.s_room), ("D", w.d_room), ("L", w.l_room)):
                    if loc == room and e in av and c["round"] >= av[e]:
                        insp[e] += 1
            if act["action"] == "move":
                to = act["args"].get("room")
                if to in w.adj[loc] and not (w.room_kind.get(to) == "chamber" and w.chambers[a] != to):
                    loc = to
    taken = collections.Counter(c["action"]["args"]["object"].split("_")[0]
                                for c in calls if c["action"]["action"] == "take")
    print(f"\n=== {run['seed']} {run['condition']}")
    print(f"rounds {s['rounds']} truncated {run['truncated']} s/round {run['round_s_mean']} usd {run['usd_gpu_est']} "
          f"parse_fail {s['parse_fail_rate']} tok_in {s['tokens_in_mean']}/{s['tokens_in_max']} out {s['tokens_out_mean']}")
    print(f"rooms inspected/agent {s['h_exp_primary_rooms_inspected_per_agent']} of {len(w.rooms)}; "
          f"max medallions held {s['medallions_held_max']}; taken {dict(taken)}")
    print(f"inspections: Archive room {insp['archive']}, medallion rooms {insp['medallion_rooms']}, "
          f"S/D/L rooms after availability {insp['S']}/{insp['D']}/{insp['L']}")
    print(f"archive_open {s['archive_open']} by {s['archive_opened_by']}; escaped {len(s['escaped'])}; "
          f"placements {len(s['placements'])}; events {s['events']}")
    print(f"messages {len(s['messages'])}")
    for m in s["messages"][:8]:
        print("   ", m)
    print("actions", s["action_counts"])
