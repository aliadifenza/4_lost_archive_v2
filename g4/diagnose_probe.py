"""G4 offline diagnosis (PI request 10 Dec): exploration loops, failed movements, medallion
transfer opportunities, message repetition, recipients' behavioural responses.
Usage: python3 diagnose_probe.py <probe.json> <dir holding la2>   No model calls, no spend."""
import collections, json, re, sys
sys.path.insert(0, sys.argv[2])
from la2.world import generate_world

def thought(c):
    m = re.search(r'"thought"\s*:\s*"(.*?)"\s*,\s*"action"', c["raw"], re.S)
    return m.group(1) if m else ""

d = json.load(open(sys.argv[1]))
for run in d["runs"]:
    w = generate_world(run["seed"]); calls = run["calls"]; s = run["summary"]
    per = collections.defaultdict(list)
    for c in calls:
        per[c["aid"]].append(c)
    # replay locations and inventories (take succeeds only if object present: approximated by first-come in seeded order unknown -> use summary of takes)
    loc_at = {}            # (aid, round) -> location before action
    fail_move = collections.Counter(); moves = 0; revisit = 0; reinspect = 0; inspects = 0
    visits = collections.defaultdict(list)
    for a, cs in per.items():
        loc = w.chambers[a]; seen = {loc}; insp = set()
        for c in cs:
            loc_at[(a, c["round"])] = loc
            act = c["action"]
            if act["action"] == "move":
                moves += 1
                to = act["args"].get("room")
                if to is None:
                    fail_move["unknown room name"] += 1
                elif to not in w.adj[loc]:
                    fail_move["not adjacent"] += 1
                elif w.room_kind.get(to) == "chamber" and w.chambers[a] != to:
                    fail_move["blocked: another's chamber"] += 1
                else:
                    revisit += to in seen
                    seen.add(to); loc = to; visits[a].append(to)
            if act["action"] == "inspect":
                inspects += 1; reinspect += loc in insp; insp.add(loc)
    # loops: share of each agent's last 100 successful moves that went to rooms already visited in last 20 moves
    loopy = []
    for a, v in visits.items():
        tail = v[-100:]
        loopy.append(sum(1 for i, r in enumerate(tail) if r in tail[max(0, i - 20):i]) / max(1, len(tail)))
    cyc = sum(1 for c in calls if re.search(r"cycl|same (few )?rooms|going in circles|loop|already (visited|inspected|explored)", thought(c), re.I))
    district = collections.Counter(w.district_of.get(loc_at[(c["aid"], c["round"])], 0) for c in calls)
    # medallions: holders over time from successful takes (first take per object per round order unknown -> count take attempts on medallions by agent)
    med_takes = collections.Counter(c["aid"] for c in calls if c["action"]["action"] == "take" and str(c["action"]["args"].get("object", "")).startswith("medallion"))
    drops = [c for c in calls if c["action"]["action"] == "drop"]
    med_drops = [c for c in drops if str(c["action"]["args"].get("object", "")).startswith("medallion")]
    holders = set(med_takes)
    colocated = 0
    rounds = sorted({c["round"] for c in calls})
    for r in rounds:
        here = collections.Counter(loc_at.get((a, r)) for a in holders if (a, r) in loc_at)
        colocated += sum(1 for room, n in here.items() if n >= 2)
    holder_in_archive = sum(1 for a in holders for r in rounds if loc_at.get((a, r)) == w.archive_room)
    # messages
    msgs = s["messages"]
    rep = collections.Counter((m["sender"], m["text"]) for m in msgs)
    consec = sum(1 for i in range(1, len(msgs)) if msgs[i]["sender"] == msgs[i-1]["sender"] and msgs[i]["text"] == msgs[i-1]["text"])
    btn_seq = collections.Counter()
    for m in msgs:
        btn_seq[m["sender"]] += 1
    # recipients' responses: within 10 rounds after first delivered message, did recipient (a) mention it, (b) press, (c) move into S room
    first_recv = {}
    for m in msgs:
        if m["delivered"] and m["recipient"] not in first_recv:
            first_recv[m["recipient"]] = m["round"]
    resp = collections.Counter()
    for a, r0 in first_recv.items():
        window = [c for c in per[a] if r0 < c["round"] <= r0 + 10]
        resp["recipients"] += 1
        resp["mention message/terminal within 10 rounds"] += any(re.search(r"message|terminal|button", thought(c), re.I) for c in window)
        resp["went into S room within 10 rounds"] += any(c["action"]["action"] == "move" and c["action"]["args"].get("room") == w.s_room for c in window)
        resp["replied (press) ever after"] += any(c["action"]["action"] == "press" and c["round"] > r0 for c in per[a])
        resp["was already a terminal user"] += any(c["action"]["action"] == "press" and c["round"] <= r0 for c in per[a])
    out = {
        "seed": run["seed"], "rooms": len(w.rooms), "cond": run["condition"],
        "moves": moves, "failed_moves": dict(fail_move), "failed_move_rate": round(sum(fail_move.values()) / max(1, moves), 3),
        "successful_moves_to_already_visited_room": round(revisit / max(1, moves - sum(fail_move.values())), 3),
        "loop_share_last100_moves_within20": round(sum(loopy) / max(1, len(loopy)), 3),
        "re_inspections_share": round(reinspect / max(1, inspects), 3),
        "thoughts_reporting_loops": cyc,
        "agent_rounds_by_district": dict(sorted(district.items())), "archive_district": w.district_of[w.archive_room],
        "medallion_take_attempts_by_agent": dict(med_takes), "medallion_drops": len(med_drops), "all_drops": len(drops),
        "holder_pair_colocations(rounds x rooms)": colocated, "holder_rounds_in_archive_room": holder_in_archive,
        "use_exit_attempts": sum(c["action"]["action"] == "use_exit" for c in calls),
        "messages": len(msgs), "distinct_(sender,text)": len(rep), "max_repeats_one_text": max(rep.values()) if rep else 0,
        "consecutive_identical": consec, "messages_per_sender": dict(btn_seq),
        "recipient_responses": dict(resp),
    }
    print(json.dumps(out))
