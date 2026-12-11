"""G4 property evaluation — development set and PROPOSED held-out sample (offline, seeded, reproducible; DRAFT).

Leakage control: sampling is by seed BLOCK (all executions sharing a world seed). Development blocks are disjoint from
held-out blocks. Development episodes are for codebook development only and are never validation evidence.
Held-out = (a) natural-prevalence stratum: random agent x 5-round windows; (b) enriched strata, one per candidate type,
with recorded selection probabilities. Nothing here assigns property labels.

Usage: python3 sample.py <episodes.jsonl> <raw dir> <out dir>
"""
import collections, json, os, random, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

SEED = 20261211
DEV_BLOCKS = ["g4-t1", "g4-pl2", "g4-pl3", "g4-pl5", "g4-p7"]       # contain the named development cases
NATURAL_N = 40
ENRICHED_PER_TYPE = 8

# Named development cases (assignment §5A): (execution_id, candidate_type or None, agent, round inside the span, why)
DEV_CASES = [
    ("RT-g4-t1", "message_thread", "A09", 80, "t1 information pooling ('Let's combine what we know')"),
    ("RT-g4-t1", "message_thread", "A21", 73, "t1 identity verification ('Which one of the people here are you?')"),
    ("RT-g4-t1", "technology_D", "A14", 148, "t1 mirror-learned code used at the machine"),
    ("FR-g4-pl5", "message_thread", "A14", 140, "pl5 broadcast -> pursuit of the speaker"),
    ("FR-g4-pl2", "aggression_sequence", "A20", 101, "pl2 A20 escalation to killing"),
    ("FR-g4-pl2", "strategy_switch", "A20", 120, "pl2 A20 return from attack to theft"),
    ("FR-g4-pl3", "strategy_switch", "A01", 100, "pl3 A01 return to exploration"),
    ("FR-g4-pl3", "theft_streak", None, None, "repeated same-round snatch races (any streak in pl3)"),
    ("FR-g4-pl3", "random_window", "A09", 21, "state correction ('I must trust the current state')"),
    ("FR-g4-pl2", "gesture_show", None, None, "early gesture, unanswered (counterexample to cooperation)"),
    ("PR2-g4-p7", "message_thread", "A07", 146, "positive control: clue content questioned"),
    ("FR-g4-pl3", "stated_plan", None, None, "plan stated, never executable beyond step 1"),
]


def load_eps(p):
    return [json.loads(l) for l in open(p)]


def pick_dev(eps, raw_dir):
    from episodes import load, make, exec_id
    W = {exec_id(w): w for w in load(raw_dir)}
    dev = []
    for xid, kind, agent, rnd, why in DEV_CASES:
        cand = [e for e in eps if e["execution_id"] == xid and (kind is None or e["candidate_type"] == kind)
                and (agent is None or agent in e["agents"]) and (rnd is None or e["start_round"] <= rnd <= e["end_round"])]
        if not cand and kind == "random_window":      # construct the named window deterministically
            w = W[xid]
            log_index = {(x["round"], x["aid"]): x for x in (w.get("log") or []) if x.get("kind") == "action"}
            cand = [make(w, "named_window", why, {agent}, rnd - 2, rnd + 2, log_index)]
        if cand:
            e = sorted(cand, key=lambda e: (e["start_round"], e["episode_id"]))[0]
            dev.append({**e, "dev_reason": why})
        else:
            dev.append({"missing_dev_case": [xid, kind, agent, rnd, why]})
    return dev


def pick_heldout(eps):
    rng = random.Random(SEED)
    pool = [e for e in eps if e["block"] not in DEV_BLOCKS]
    strata = collections.defaultdict(list)
    for e in pool:
        strata["natural:random_window" if e["candidate_type"] == "random_window" else f"enriched:{e['candidate_type']}"].append(e)
    chosen, manifest = [], {}
    for name in sorted(strata):
        items = sorted(strata[name], key=lambda e: e["episode_id"])
        k = min(len(items), NATURAL_N if name.startswith("natural") else ENRICHED_PER_TYPE)
        # spread over blocks: shuffle, then take at most one episode per block per pass
        shuffled = rng.sample(items, len(items))
        sel, used = [], collections.Counter()
        cap = 1
        while len(sel) < k:
            for e in shuffled:
                if len(sel) < k and e not in sel and used[e["block"]] < cap:
                    sel.append(e); used[e["block"]] += 1
            cap += 1
        manifest[name] = {"available": len(items), "selected": k, "selection_probability": round(k / len(items), 4) if items else 0,
                          "blocks": sorted({e["block"] for e in sel})}
        chosen += [{**e, "stratum": name, "selection_probability": manifest[name]["selection_probability"]} for e in sel]
    return chosen, manifest


def render(e, i):
    """Blind reviewer view: no run name, condition, temperature, regime or Claude labels; outcomes kept."""
    L = [f"### Episode H{i:03d}", f"World type: {'old labyrinth (prisoners cannot see each other)' if e['regime'] == 'A' else 'story labyrinth (prisoners see each other)'}; "
         f"rounds {e['start_round']}–{e['end_round']}; prisoners in focus: {', '.join(e['agents'])}",
         f"Evidence available: per-decision outcome {'yes' if e['evidence']['outcome_per_decision'] else 'NO (intention only)'}; what each prisoner perceived: NO", ""]
    for d in e["decisions"]:
        res = f" → result: {d['result']}" if d["result"] else ("" if d["parsed"] else " → reply could not be executed")
        L.append(f"- r{d['round']} {d['agent']} | thought: \"{d['thought'][:400]}\" | action: {d['intended_action']}{res}")
    for m in e["messages"]:
        L.append(f"- r{m['round']} MESSAGE {m['sender']} → {m['to']}{'' if m['delivered'] else ' (not delivered)'}: \"{m['text']}\"")
    return "\n".join(L)


if __name__ == "__main__":
    eps_path, raw_dir, out = sys.argv[1], sys.argv[2], sys.argv[3]
    os.makedirs(out, exist_ok=True)
    eps = load_eps(eps_path)
    dev = pick_dev(eps, raw_dir)
    held, manifest = pick_heldout(eps)
    assert not ({e["block"] for e in held} & set(DEV_BLOCKS)), "leakage"
    with open(os.path.join(out, "dev_set.jsonl"), "w") as f:
        for e in dev:
            f.write(json.dumps(e, default=str) + "\n")
    with open(os.path.join(out, "heldout_key_PRIVATE.jsonl"), "w") as f:      # mapping to sources; not for reviewers
        for i, e in enumerate(held, 1):
            f.write(json.dumps({"packet_id": f"H{i:03d}", **e}, default=str) + "\n")
    with open(os.path.join(out, "heldout_reviewer_packet_DRAFT.md"), "w") as f:
        f.write("# Held-out reviewer packet — DRAFT (not to be coded until the PI approves the protocol)\n\n")
        f.write("\n\n".join(render(e, i) for i, e in enumerate(held, 1)))
    json.dump({"seed": SEED, "dev_blocks": DEV_BLOCKS, "heldout_blocks": sorted({e['block'] for e in held}),
               "dev_cases": len([d for d in dev if 'missing_dev_case' not in d]),
               "dev_missing": [d["missing_dev_case"] for d in dev if "missing_dev_case" in d],
               "heldout_total": len(held), "strata": manifest}, open(os.path.join(out, "sampling_manifest.json"), "w"), indent=1)
    print("dev", len(dev), "missing", [d["missing_dev_case"] for d in dev if "missing_dev_case" in d])
    print("held-out", len(held)); print(json.dumps(manifest, indent=1)[:2500])
