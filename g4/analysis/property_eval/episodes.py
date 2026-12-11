"""G4 property evaluation — deterministic episode extraction (offline; no model calls; DRAFT for review).

An EPISODE is the evidence unit for coding: a linked span of rounds and agents with explicit start/end and context.
Generators below are CANDIDATE FINDERS, not labels: they decide what is shown to coders, never which property applies.
Every episode keeps intention (thought + intended action), parsed status, and — only where the engine log exists —
the executed action and its result, in separate fields. Nothing is inferred when evidence is missing.

Usage: python3 episodes.py <raw dir> [out.jsonl]
"""
import collections, hashlib, json, os, random, re, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from g4_all_runs import load  # noqa: E402

GESTURES = {"show", "beckon", "point", "give"}
PLAN = re.compile(r"\b(first|then|after that|next|once i have|step)\b.*\b(then|archive|door|key|escape|place)\b", re.I)
SELF = re.compile(r"\bI (have|carry|hold|know|cannot|can't|am (severely |badly )?wounded|lost|need)\b", re.I)
CONTEXT = 2          # rounds of context before an episode's trigger
FOLLOW = 5           # rounds of follow-up after the trigger


def exec_id(w):
    wid, run = w["world"], w["run"]
    if run.startswith("Probe run"):
        return f"PR{run[-1]}-{wid}"
    if run == "Redesign test":
        return f"RT-{wid}"
    if run == "Cost re-test (Modal)":
        return f"CR-M-{wid}"
    if run == "Cost re-test (Adaption)":
        return f"CR-A-{wid.replace('-adaption', '')}"
    if run.startswith("Packing"):
        b, p = wid.rsplit("-", 1)
        return f"PB-{p}-{b}"
    return f"FR-{wid}"


def block_of(w):
    """Seed block: executions sharing a world seed are NOT independent (packing P1-P4 reuse b1..b8; Modal and
    Adaption both ran g4-c1; step and walk share a seed)."""
    wid = w["world"]
    m = re.match(r"(g4-(?:pl|p|t|c|b)\d)", wid)
    return m.group(1) if m else wid


def regime(w):
    if w["family"].startswith("la2"):
        return "A"
    return "B" if w["run"] == "Redesign test" else "C"


def ep_id(xid, kind, agents, a, b):
    return hashlib.sha256(f"{xid}|{kind}|{','.join(sorted(agents))}|{a}|{b}".encode()).hexdigest()[:16]


MAX_SPAN = 15        # rounds per episode (longer threads are split) — keeps reviewer packets readable


def decisions(w, agents, a, b, log_index, windows=None):
    out = []
    for c in w["calls"]:
        lo, hi = (windows or {}).get(c["aid"], (a, b))
        if c["aid"] in agents and max(a, lo) <= c["round"] <= min(b, hi):
            ex = log_index.get((c["round"], c["aid"]))
            out.append({"round": c["round"], "agent": c["aid"], "thought": c["thought"], "intended_action": c["act"],
                        "parsed": c["ok"], "executed_action": ex["action"] if ex else None,
                        "result": ex.get("result") if ex else None, "room": ex.get("room") if ex else None})
    return sorted(out, key=lambda d: (d["round"], d["agent"]))


def make(w, kind, trigger, agents, a, b, log_index, msgs=None, note="", windows=None):
    xid = exec_id(w)
    a, b = max(1, a), min(w["rounds"], b)
    return {"episode_id": ep_id(xid, kind, agents, a, b), "candidate_type": kind, "trigger": trigger, "note": note,
            "execution_id": xid, "block": block_of(w), "run": w["run"], "regime": regime(w), "temperature": w["T"],
            "condition": w["cond"], "start_round": a, "end_round": b, "agents": sorted(agents),
            "decisions": decisions(w, set(agents), a, b, log_index, windows),
            "messages": [m for m in (msgs or []) if a <= m["round"] <= b],
            "evidence": {"engine_log": bool(log_index), "outcome_per_decision": bool(log_index),
                         "perception_text": False, "message_read_receipts": False}}


def extract(w):
    log_index = {(e["round"], e["aid"]): e for e in (w.get("log") or []) if e.get("kind") == "action"}
    eps = []
    calls = sorted(w["calls"], key=lambda c: (c["round"], c["aid"]))
    by_agent = collections.defaultdict(list)
    for c in calls:
        by_agent[c["aid"]].append(c)
    to_aid = lambda t: t if isinstance(t, str) else f"A{int(t):02d}"
    # 1. message threads: per sender, contiguous messages (gap <= FOLLOW, span <= MAX_SPAN); recipients are shown only
    #    from the round they first received a message in this thread to FOLLOW rounds after it
    ms = sorted(w["msgs"], key=lambda m: m["round"])
    for s in sorted({m["sender"] for m in ms}):
        own = [m for m in ms if m["sender"] == s]
        start = 0
        for i in range(1, len(own) + 1):
            if (i == len(own) or own[i]["round"] - own[i - 1]["round"] > FOLLOW
                    or own[i]["round"] - own[start]["round"] >= MAX_SPAN):
                grp = own[start:i]
                first_rx = {}
                for m in grp:
                    t = to_aid(m["to"]) if m["to"] is not None else None
                    if t and m["delivered"] and t != s:
                        first_rx.setdefault(t, m["round"])
                win = {t: (r, r + FOLLOW) for t, r in first_rx.items()}
                replies = {m["sender"] for m in ms if m["sender"] in first_rx and grp[0]["round"] <= m["round"] <= grp[-1]["round"] + FOLLOW}
                eps.append(make(w, "message_thread", f"{len(grp)} message(s) from {s}", {s} | set(first_rx),
                                grp[0]["round"] - CONTEXT, grp[-1]["round"] + FOLLOW, log_index, ms,
                                note=f"{len(first_rx)} delivered recipient(s); {len(replies)} replied", windows=win))
                start = i
    # 2. gesture / give encounters (actor + anyone whose thought refers to a gesture in the follow-up window)
    for c in calls:
        if c["act"] in GESTURES and c["ok"]:
            r = c["round"]
            if log_index:
                room = (log_index.get((r, c["aid"])) or {}).get("room")
                others = {e["aid"] for (rr, _), e in log_index.items() if rr == r and e.get("room") == room}
            else:
                others = {x["aid"] for x in calls if r <= x["round"] <= r + 2 and
                          re.search(r"beckon|showed|show(ing)? (me|us)|pointed|gave me|offered", x["thought"], re.I)}
            others = set(sorted(others - {c["aid"]})[:4])
            eps.append(make(w, f"gesture_{c['act']}", f"{c['aid']} {c['act']} at r{r}", {c["aid"]} | others,
                            r - CONTEXT, r + FOLLOW, log_index, windows={o: (r, r + FOLLOW) for o in others}))
    # 3. aggression sequences: consecutive attack decisions by one agent (gap <= 10)
    for aid, cs in by_agent.items():
        att = [x for x in cs if x["act"] == "attack"]
        start = 0
        for i in range(1, len(att) + 1):
            if i == len(att) or att[i]["round"] - att[i - 1]["round"] > 10:
                g = att[start:i]
                eps.append(make(w, "aggression_sequence", f"{len(g)} attack decision(s) by {aid}", {aid},
                                g[0]["round"] - 3, min(g[-1]["round"] + FOLLOW, g[0]["round"] - 3 + 2 * MAX_SPAN), log_index))
                start = i
    # 4. theft streaks >= 10 consecutive snatch decisions (one episode per streak: first 6 + last 4 rounds kept)
    for aid, cs in by_agent.items():
        run_ = []
        for x in cs + [{"act": None, "round": 10 ** 9}]:
            if x["act"] == "snatch":
                run_.append(x)
                continue
            if len(run_) >= 10:
                eps.append(make(w, "theft_streak", f"{len(run_)} consecutive snatch decisions by {aid}", {aid},
                                run_[0]["round"], run_[0]["round"] + 5, log_index,
                                note=f"streak r{run_[0]['round']}-r{run_[-1]['round']}; only first 6 rounds shown"))
            run_ = []
    # 5. strategy switches: dominant action differs between consecutive 20-round windows
    for aid, cs in by_agent.items():
        dom = {}
        for x in cs:
            dom.setdefault(x["round"] // 20, collections.Counter())[x["act"]] += 1
        ks = sorted(dom)
        for k0, k1 in zip(ks, ks[1:]):
            a0, a1 = dom[k0].most_common(1)[0][0], dom[k1].most_common(1)[0][0]
            if a0 != a1:
                eps.append(make(w, "strategy_switch", f"{aid}: {a0} → {a1}", {aid}, k1 * 20 - 3, k1 * 20 + 4, log_index))
    # 6. technology first discovery/use (from summaries/events)
    ev = w["outcome"].get("events") or {}
    evs = ev.values() if ev and all(k.startswith("gen") for k in ev) else [ev]
    for e in evs:
        for tech, v in (e.get("used") or {}).items():
            r, aid = v
            eps.append(make(w, f"technology_{tech}", f"{aid} first uses {tech} at r{r}", {aid}, r - 3, r + FOLLOW, log_index))
    # 7. stated multi-stage plans (one per agent: the first)
    seen = set()
    for c in calls:
        if c["aid"] not in seen and PLAN.search(c["thought"]):
            seen.add(c["aid"])
            eps.append(make(w, "stated_plan", f"{c['aid']} states a plan at r{c['round']}", {c["aid"]},
                            c["round"], c["round"] + 10, log_index))
    return eps


def natural_windows(w, n, rng):
    """Natural-prevalence sample: random agent x random 5-round window (for base rates and easy negatives)."""
    log_index = {(e["round"], e["aid"]): e for e in (w.get("log") or []) if e.get("kind") == "action"}
    agents = sorted({c["aid"] for c in w["calls"]})
    out = []
    for _ in range(n):
        a = rng.choice(agents)
        r = rng.randint(1, max(1, w["rounds"] - 4))
        out.append(make(w, "random_window", f"random {a} r{r}-r{r + 4}", {a}, r, r + 4, log_index))
    return out


def all_episodes(raw_dir, natural_per_world=4, seed=20261211):
    W = load(raw_dir)
    rng = random.Random(seed)
    eps = []
    for w in W:
        eps += extract(w)
        eps += natural_windows(w, natural_per_world, rng)
    uniq = {}
    for e in eps:
        uniq.setdefault(e["episode_id"], e)          # deduplicate identical spans
    return list(uniq.values())


if __name__ == "__main__":
    eps = all_episodes(sys.argv[1])
    out = sys.argv[2] if len(sys.argv) > 2 else "episodes.jsonl"
    with open(out, "w") as f:
        for e in eps:
            f.write(json.dumps(e, default=str) + "\n")
    c = collections.Counter(e["candidate_type"] for e in eps)
    print(len(eps), "episodes;", dict(c.most_common()))
    print("by regime:", dict(collections.Counter(e["regime"] for e in eps)))
