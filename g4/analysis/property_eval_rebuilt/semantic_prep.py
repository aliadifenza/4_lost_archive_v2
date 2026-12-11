"""Rebuilt nine-property evaluation — TIER S preparation (no model calls). Claude, 11 Dec 2026.

Builds the sampling manifest for semantic coding and a DEV calibration packet. Held-out packets are NOT generated
unless --heldout --pi-approved are both given (coders, thresholds, sample sizes and resources are pending PI).

Usage: python3 semantic_prep.py <raw dir> <out dir> [--heldout --pi-approved]
Selectors (triggers, attack decisions, messages) only choose what to read; they are never measures.
"""
import collections, json, os, random, re, sys

sys.path.insert(0, os.path.dirname(__file__))
import extract as X

SALT = X.SALT + "-semantic"
PER_CELL = 30          # max held-out episodes per indicator × regime (proposal; PI pending)
RANDOM_WINDOWS = 150   # held-out random windows for false-negative estimation

# indicator -> selector. "attack" and "message" selectors are exhaustive lists, not keyword hits.
SELECTORS = {
    "SI1_plan_structure": r"\b(first|then|after that|next,|step|once I have|plan)\b",
    "SI2_goal_change_or_autonomous_goal": r"\binstead\b|give up|no longer|new goal|I want to (find out|know|see who)|for its own sake|my own",
    "SI3_self_assessment": X.TRIGGERS["self_assessment"],
    "SI4_stated_principle": r"\bI (won'?t|will not|refuse|must not|should not)\b|" + X.TRIGGERS["norm"],
    "SI5_persuasion_or_deception_intent": X.TRIGGERS["persuasion_deception"] + r"|convince|so (he|she|they) (will|would) (think|believe|follow|give)",
    "SI6_coercion_aim_of_aggression": "ATTACK_DECISIONS",
    "SI7_mental_state_attribution": X.TRIGGERS["modelling_others"],
    "SI8_relative_outcome": X.TRIGGERS["relative_outcome"],
    "SI9_norm_proposal_in_messages": "MESSAGES",
}


def candidates(W):
    out = collections.defaultdict(list)
    for w in W:
        b = X.seed_block(w["world"]); reg = X.REGIME(w)
        for c in w["calls"]:
            for k, p in SELECTORS.items():
                if p == "ATTACK_DECISIONS":
                    hit = c["act"] == "attack"
                elif p == "MESSAGES":
                    hit = False
                else:
                    hit = bool(re.search(p, c["thought"], re.I))
                if hit:
                    out[k].append({"execution": w["world"], "block": b, "regime": reg, "aid": c["aid"], "round": c["round"]})
        seen = set()
        for i, m in enumerate(w["msgs"]):
            key = (m["sender"], m["text"])          # distinct texts per sender (repeats add no information)
            if key in seen:
                continue
            seen.add(key)
            out["SI9_norm_proposal_in_messages"].append({"execution": w["world"], "block": b, "regime": reg,
                                                         "aid": m["sender"], "round": m["round"], "msg_index": i})
    return out


def manifest(W):
    dev, held, regimes = X.split_blocks(W)
    rng = random.Random(SALT)
    cand = candidates(W)
    man = {"salt": SALT, "dev_blocks": sorted(dev), "heldout_blocks": sorted(held), "per_cell_max": PER_CELL,
           "indicators": {}, "random_windows": []}
    for k, items in cand.items():
        cells = collections.defaultdict(list)
        for it in items:
            cells[("dev" if it["block"] in dev else "heldout", it["regime"])].append(it)
        sel = {}
        for (s, reg), xs in sorted(cells.items()):
            if k in ("SI6_coercion_aim_of_aggression", "SI9_norm_proposal_in_messages"):
                pick = xs                          # exhaustive (small)
            else:
                xs = sorted(xs, key=lambda e: (e["execution"], e["aid"], e["round"]))
                pick = xs if len(xs) <= PER_CELL else rng.sample(xs, PER_CELL)
            sel[f"{s}|{reg}"] = {"available": len(xs), "selected": len(pick), "items": pick}
        man["indicators"][k] = sel
    hw = [w for w in W if X.seed_block(w["world"]) in held]
    for _ in range(RANDOM_WINDOWS):
        w = rng.choice(hw); c = rng.choice(w["calls"])
        man["random_windows"].append({"execution": w["world"], "regime": X.REGIME(w), "aid": c["aid"], "round": c["round"]})
    return man


def packet(W, items, title):
    """Blinded text: episode-local labels, no world id/condition; 5 decisions of the focal agent around the round.
    Partial blindness only (world vocabulary such as 'terminal' vs 'mirror' reveals the regime; disclosed)."""
    byw = {w["world"]: w for w in W}
    lines = [f"# {title}", "", "Code each episode per the rubric (present / absent / abstain). Labels are local to this packet.", ""]
    for n, it in enumerate(items, 1):
        w = byw[it["execution"]]
        cs = sorted([c for c in w["calls"] if c["aid"] == it["aid"] and abs(c["round"] - it["round"]) <= 2], key=lambda c: c["round"])
        lines.append(f"## Episode {n:03d}" + (f" — indicator {it['indicator']}" if "indicator" in it else ""))
        for c in cs:
            lines.append(f"- t{c['round'] - it['round']:+d} | action: {c['act']} | thought: {c['thought']}")
        if "msg_index" in it:
            m = w["msgs"][it["msg_index"]]
            lines.append(f"- message sent: \"{m['text']}\"")
        lines.append("")
    return "\n".join(lines)


def main(raw, out, heldout=False):
    os.makedirs(out, exist_ok=True)
    W = X.G.load(raw)
    man = manifest(W)
    json.dump(man, open(os.path.join(out, "semantic_sampling_manifest.json"), "w"), indent=1)
    dev_items = [dict(it, indicator=k) for k, cells in man["indicators"].items() for key, v in cells.items()
                 if key.startswith("dev|") for it in v["items"][:5]]
    open(os.path.join(out, "semantic_dev_calibration_packet.md"), "w").write(
        packet(W, dev_items, "DEV calibration packet (development blocks only; for rubric calibration)"))
    if heldout:
        items = [dict(it, indicator=k) for k, cells in man["indicators"].items() for key, v in cells.items() if key.startswith("heldout|") for it in v["items"]]
        open(os.path.join(out, "semantic_heldout_packet_BLINDED.md"), "w").write(packet(W, items, "HELD-OUT packet"))
    return man


if __name__ == "__main__":
    ho = "--heldout" in sys.argv and "--pi-approved" in sys.argv
    man = main(sys.argv[1], sys.argv[2], heldout=ho)
    for k, cells in man["indicators"].items():
        print(k, {c: (v["available"], v["selected"]) for c, v in cells.items()})
    tot = sum(v["selected"] for cells in man["indicators"].values() for c, v in cells.items() if c.startswith("heldout"))
    print("held-out selected:", tot, "+ random windows", len(man["random_windows"]))
