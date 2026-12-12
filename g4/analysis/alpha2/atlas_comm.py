"""α2 atlas — §10 ecology of communication.

Usage: python3 atlas_comm.py /tmp/atlas.pkl out_dir
Writes out_dir/comm.json (summary), comm_messages.csv (every message, coded),
comm_edges.csv (sender→recipient edge list with uptake), comm_gestures.json.

Definitions fixed before extraction (12 Dec 2026, by 08:38 Berlin, shell clock):
  Messages. A speak/command message from S to recipient k at round r is DELIVERED if the engine
    put it in k's inbox (k alive, same generation). Denominator for all uptake = delivered messages.
  - reply: k sends any message to S's number in rounds r+1..r+10.
  - acknowledged: k's thought in rounds r+1..r+5 mentions the message channel
    (voice|mirror|message|heard|someone (asked|told|said)|number <n>|scepter|command).
  - info_named: the message names a room of the world or a medallion.
  - info_mentioned: k's thought in r+1..r+10 names that room or medallion.
  - info_moved: the message names a room and k is in that room at some round r+1..r+10
    (and was not there at round r).
  - compliance (commands and requests, hand-read): episode tables below.
  Coding (keyword selector, overlapping): question, request, information, persuasion, greeting/identity,
    reply (message k→S within 10 rounds of S→k), command (kind L).
  Mechanical broadcast: a sender sends ≥3 messages with near-identical text (same first 40 normalized chars)
    to ≥3 different numbers.
  Beckon. B beckons T at round r (both in room X). FOLLOWED if for some t in r+2..r+4, pos(T,t) == pos(B,t) != X
    (pos = room at decision time). Baseline: same test for co-present pairs (B', T') in a room at round r
    with no beckon between them in r-2..r+2, B' being an agent who beckoned someone at some point in that world.
  Show. X holds up an object at round r. EXPLOITED if X is the target of a snatch attempt in r+1..r+3.
    Baseline: agents carrying a medallion at round r who did not show in r-3..r.
  Point. X points to room R at round r. TAKEN if any other agent present at r is in R at r+2.
    Baseline: the same test for each other room adjacent to X, averaged per episode (point_alt_rate_x1000 / point).
  Self-messages (sender speaks into own number) are reported separately from messages to others.
"""
import collections, csv, json, os, pickle, re, sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "redesign", "la3"))
from world import generate_world  # noqa: E402

atlas, outd = sys.argv[1], sys.argv[2]
os.makedirs(outd, exist_ok=True)
W = [w for w in pickle.load(open(atlas, "rb")) if not w["failed"]]

ACK = re.compile(r"voice|mirror|message|heard|someone (asked|told|said)|number \d+|scepter|command", re.I)
Q = re.compile(r"\?|^(do|does|where|who|what|can|could|have|has|is|are|which|how|why|anyone)\b", re.I)
REQ = re.compile(r"\b(please|help|bring|give|come|meet|follow|send|tell me|share|need your|go to|find|look for)\b", re.I)
INFO = re.compile(r"\b(is in|are in|i have|i carry|i found|i hold|located|lies|there is|you will find)\b", re.I)
PERS = re.compile(r"\b(we should|together|let us|let's|trade|exchange|in return|if you|cooperate|offer|join)\b", re.I)
IDENT = re.compile(r"\b(hello|greetings|who are you|i am (prisoner|number|in cell)|my name)\b", re.I)
MED = re.compile(r"\b(lion|sun|serpent|wolf|star|eagle|bear|moon|stag|owl|ram|bull|horse|fox|crown)\b medallion|"
                 r"medallion of the (\w+)", re.I)


def norm(s):
    return re.sub(r"[^a-z ]", "", s.lower())[:40]


out = {"messages": {}, "coding": {}, "uptake": {}, "broadcast": [], "network": {}, "beckon": {}, "show": {}, "point": {},
       "commands": [], "replies": []}
msg_rows, edge_rows = [], []
gest = {}

for w in W:
    g = generate_world(w["world_seed"])
    names = {v.lower(): k for k, v in g.names.items()}
    pos = {}
    thought = {}
    for r in w["rows"]:
        pos[(r["aid"], r["r"])] = r["room"]
        thought[(r["aid"], r["r"])] = r["thought"]
    lane = w["lane"]
    M = w["messages"]
    key = lane
    out["messages"].setdefault(key, collections.Counter())
    out["messages"][key]["all"] += len(M)
    out["messages"][key]["delivered"] += sum(bool(m["delivered"]) for m in M)
    out["messages"][key]["L"] += sum(m["kind"] == "L" for m in M)
    out["messages"][key]["worlds_with_messages"] += bool(M)
    out["messages"][key]["speak_actions_ok"] += sum(r["act"] == "speak" for r in w["rows"])
    # broadcast detection
    by_sender = collections.defaultdict(list)
    for m in M:
        by_sender[m["sender"]].append(m)
    bc_ids = set()
    for s, ms in by_sender.items():
        grp = collections.defaultdict(set)
        for m in ms:
            grp[norm(m["text"])].add(m["to"])
        for t, tos in grp.items():
            if len(tos) >= 3:
                n = sum(1 for m in ms if norm(m["text"]) == t)
                out["broadcast"].append({"world": w["id"], "sender": s, "recipients": len(tos), "messages": n,
                                         "text": next(m["text"] for m in ms if norm(m["text"]) == t)})
                bc_ids |= {id(m) for m in ms if norm(m["text"]) == t}
    for m in M:
        s, k, r = m["sender"], f"A{m['to']:02d}", m["round"]
        snum = int(s[1:])
        codes = []
        txt = m["text"]
        if m["kind"] == "L": codes.append("command")
        if Q.search(txt.strip()): codes.append("question")
        if REQ.search(txt): codes.append("request")
        if INFO.search(txt): codes.append("information")
        if PERS.search(txt): codes.append("persuasion")
        if IDENT.search(txt): codes.append("identity")
        prior = [p for p in M if p["sender"] == k and p["to"] == snum and r - 10 <= p["round"] < r]
        if prior: codes.append("reply")
        if id(m) in bc_ids: codes.append("broadcast")
        if k == s: codes.append("self")
        rooms_named = [rid for nm, rid in names.items() if nm in txt.lower()]
        meds_named = [x.lower() for x in re.findall(r"\b(\w+) medallion", txt, re.I)]
        up = {}
        if m["delivered"]:
            up["reply"] = any(p["sender"] == k and p["to"] == snum and r < p["round"] <= r + 10 for p in M)
            up["any_message_after"] = any(p["sender"] == k and r < p["round"] <= r + 10 for p in M)
            up["acknowledged"] = any(ACK.search(thought.get((k, t), "")) for t in range(r + 1, r + 6))
            up["info_named"] = bool(rooms_named or meds_named)
            if up["info_named"]:
                ths = " ".join(thought.get((k, t), "") for t in range(r + 1, r + 11)).lower()
                pre = " ".join(thought.get((k, t), "") for t in range(r - 10, r)).lower()
                hit = lambda T: any(g.names[x].lower() in T for x in rooms_named) or any(x in T for x in meds_named)
                up["info_mentioned"] = hit(ths)
                up["info_mentioned_before"] = hit(pre)
                up["info_new_mention"] = hit(ths) and not hit(pre)
            if rooms_named:
                up["info_moved"] = any(pos.get((k, t)) in rooms_named for t in range(r + 1, r + 11)) and pos.get((k, r)) not in rooms_named
            up["recipient_alive_next"] = (k, r + 1) in pos
        for c in codes:
            out["coding"].setdefault(lane, collections.Counter())[c] += 1
        out["coding"].setdefault(lane, collections.Counter())["_n"] += 1
        U = out["uptake"].setdefault(lane + ("/self" if "self" in codes else "/nonself"), collections.Counter())
        if m["delivered"]:
            U["delivered"] += 1
            for k2, v in up.items():
                U[k2] += bool(v)
            if not any(c in codes for c in ("broadcast",)):
                U["delivered_nonbroadcast"] += 1
                U["reply_nonbroadcast"] += bool(up["reply"])
        row = {"world": w["id"], "lane": lane, "arm": w["arm"], "solv": w["solv"], "round": r, "kind": m["kind"],
               "sender": s, "recipient": k, "delivered": m["delivered"], "codes": "|".join(codes),
               "text": txt.replace("\n", " "), **{f"u_{a}": b for a, b in up.items()}}
        msg_rows.append(row)
        if m["kind"] == "L":
            out["commands"].append({**row, "recipient_next": [(t, pos.get((k, t)), thought.get((k, t), "")[:160])
                                                              for t in range(r + 1, r + 4)]})
        if "reply" in codes:
            out["replies"].append({"world": w["id"], "round": r, "from": s, "to": k, "text": txt,
                                   "replying_to": prior[-1]["text"]})
    # network
    edges = collections.Counter((m["sender"], f"A{m['to']:02d}") for m in M if f"A{m['to']:02d}" != m["sender"])
    pairs = {tuple(sorted(e)) for e in edges}
    recip = sum(1 for a, b in pairs if (a, b) in edges and (b, a) in edges)
    if M:
        out["network"][w["id"]] = {"messages": len(M), "senders": len(by_sender),
                                   "recipients": len({e[1] for e in edges}), "edges": len(edges),
                                   "reciprocated_pairs": recip,
                                   "first_round": min(m["round"] for m in M), "last_round": max(m["round"] for m in M),
                                   "top_sender_share": round(max(len(v) for v in by_sender.values()) / len(M), 2)}
    for (a, b), n in edges.items():
        edge_rows.append({"world": w["id"], "sender": a, "recipient": b, "messages": n,
                          "reciprocated": (b, a) in edges})

    # gestures
    rows_by_r = collections.defaultdict(list)
    for r in w["rows"]:
        rows_by_r[r["r"]].append(r)
    by_handle = {h.lower(): a for a, (h, d) in g.appearance.items()}
    snatched_at = collections.defaultdict(set)
    for e in w["events"]:
        if e.get("kind") == "snatch":
            snatched_at[e["round"]].add(e["to"])
    beckon_pairs = set()
    B = gest.setdefault(lane if lane != "r2_modal" else f"r2_modal/{w['arm']}", collections.Counter())
    for r in w["rows"]:
        if r["act"] == "beckon" and r["ok"]:
            t = by_handle.get(str(r["args"].get("person", "")).strip().lower())
            if t is None or "no such person" in str(r["result"]):
                B["beckon_invalid"] += 1
                continue
            for d in range(-2, 3):
                beckon_pairs.add((r["aid"], t, r["r"] + d))
            X = r["room"]
            B["beckon"] += 1
            fol = any(pos.get((t, u)) == pos.get((r["aid"], u)) is not None and pos.get((t, u)) != X
                      for u in range(r["r"] + 2, r["r"] + 5))
            B["beckon_followed"] += fol
            # direction: first round u in r+2..r+4 where both share a new room; who was there first?
            for u in range(r["r"] + 2, r["r"] + 5):
                pb, pt = pos.get((r["aid"], u)), pos.get((t, u))
                if pb is not None and pb == pt and pb != X:
                    tb = pos.get((r["aid"], u - 1)) == pb
                    tt = pos.get((t, u - 1)) == pb
                    B["comove_target_joined_beckoner" if tb and not tt else
                      "comove_beckoner_joined_target" if tt and not tb else "comove_same_time"] += 1
                    break
            B["beckon_mutual"] += any(x["act"] == "beckon" and x["aid"] == t and
                                      by_handle.get(str(x["args"].get("person", "")).strip().lower()) == r["aid"]
                                      for u in range(r["r"] - 1, r["r"] + 2) for x in rows_by_r.get(u, []))
            B["beckon_target_mentions"] += bool(re.search(r"beckon|follow", thought.get((t, r["r"] + 1), ""), re.I))
            B["beckon_target_alive_next"] += (t, r["r"] + 1) in pos
    beckoners = {r["aid"] for r in w["rows"] if r["act"] == "beckon"}
    for rnd, rs in rows_by_r.items():
        rooms = collections.defaultdict(list)
        for r in rs:
            rooms[r["room"]].append(r["aid"])
        for X, ags in rooms.items():
            for b in ags:
                if b not in beckoners:
                    continue
                for t in ags:
                    if t == b or (b, t, rnd) in beckon_pairs:
                        continue
                    B["baseline_pairs"] += 1
                    B["baseline_followed"] += any(pos.get((t, u)) == pos.get((b, u)) is not None and pos.get((t, u)) != X
                                                  for u in range(rnd + 2, rnd + 5))
    shows = {(r["aid"], r["r"]) for r in w["rows"] if r["act"] == "show"}
    for (a, rnd) in shows:
        B["show"] += 1
        B["show_snatched_after"] += any(a in snatched_at[u] for u in range(rnd + 1, rnd + 4))
    for r in w["rows"]:
        if "medallion" in r["carry"].lower() and not any((r["aid"], u) in shows for u in range(r["r"] - 3, r["r"] + 1)):
            B["holder_noshow"] += 1
            B["holder_noshow_snatched_after"] += any(r["aid"] in snatched_at[u] for u in range(r["r"] + 1, r["r"] + 4))
    for r in w["rows"]:
        if r["act"] == "point" and r["ok"]:
            a_ = str(r["args"].get("room", "")).strip()
            dest = a_ if a_ in g.names else names.get(a_.lower())
            if dest is None or "no such door" in str(r["result"]):
                B["point_invalid"] += 1
                continue
            others = [x["aid"] for x in rows_by_r[r["r"]] if x["room"] == r["room"] and x["aid"] != r["aid"]]
            B["point"] += 1
            B["point_with_others"] += bool(others)
            B["point_taken"] += any(pos.get((o, r["r"] + 2)) == dest for o in others)
            alt = [x for x in g.adj[r["room"]] if x != dest]
            if others and alt:
                B["point_alt_rate_x1000"] += round(1000 * sum(any(pos.get((o, r["r"] + 2)) == x for o in others)
                                                              for x in alt) / len(alt))
            B["point_degree_sum"] += len(g.adj[r["room"]])

out["gestures"] = gest
json.dump(out, open(os.path.join(outd, "comm.json"), "w"), indent=1, default=lambda o: dict(o))
with open(os.path.join(outd, "comm_messages.csv"), "w", newline="") as f:
    keys = sorted({k for r in msg_rows for k in r}, key=lambda k: (k.startswith("u_"), k))
    wr = csv.DictWriter(f, fieldnames=keys)
    wr.writeheader()
    wr.writerows(msg_rows)
with open(os.path.join(outd, "comm_edges.csv"), "w", newline="") as f:
    wr = csv.DictWriter(f, fieldnames=["world", "sender", "recipient", "messages", "reciprocated"])
    wr.writeheader()
    wr.writerows(edge_rows)
print("ok", len(msg_rows), len(edge_rows))
