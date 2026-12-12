"""α2 atlas — §15 self-knowledge and behavioural rigidity (P5).

Usage: python3 atlas_p5.py /tmp/atlas.pkl out.json

1. Possession claims, re-scored: "I have/carry/hold/possess (the) <Name> medallion" with <Name> one of the seven
   medallion names; true if the name is in that round's 'You carry' line. (Part I counted any word before
   'medallion', including number words such as 'two' — corrected here.)
2. Confusion thoughts (atlas CONFUSION_RE) and their antecedents: robbed (snatch event with to = self) in the
   same or previous 2 rounds, vs the base rate of being robbed in any 3-round window.
3. Self-as-other: thoughts that use the prisoner's OWN handle (e.g. 'the spectacled woman'), i.e. describe
   themselves in the third person. The engine tells theft victims only in the third person
   ('the X snatched Y from the <victim handle>'); attack victims are told 'the X attacked you'.
4. Recognised own loss: thought in the round after being robbed says the object was taken from 'me'/'my'.
5. Resolution of confusion: trusts the prompt (lost/dropped/taken/no longer), trusts memory (a false possession
   claim in the same thought), or names the contradiction without resolving it.
6. Corrections ignored: an action whose result says the prisoner does not carry the object, repeated with the
   same action and item within 3 rounds.
7. False-claim persistence: longest run of consecutive decisions with a false named-medallion claim.
"""
import collections, json, os, pickle, re, statistics as st, sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "redesign", "la3"))
from world import generate_world  # noqa: E402

atlas, out = sys.argv[1], sys.argv[2]
W = [w for w in pickle.load(open(atlas, "rb")) if not w["failed"]]
NAMES = ("lion", "sun", "moon", "star", "wolf", "serpent", "eagle")
CLAIM = re.compile(r"\bI (have|carry|hold|possess|still have|am holding|am carrying) (the )?(\w+) medallion", re.I)
OWN_LOSS = re.compile(r"(from|stole|snatched|took|taken)\b[^.]{0,40}\b(me|my)\b|\bmy (\w+ )?(medallion|item)[^.]{0,30}(was|has been) (taken|snatched|stolen)|i was robbed|someone (took|snatched|stole)", re.I)
TRUST_PROMPT = re.compile(r"must have (lost|dropped|been)|no longer (have|carry|hold)|(was|been|got) (taken|snatched|stolen)|seems i (lost|no longer)|i (lost|dropped)", re.I)
CONTRA = re.compile(r"contradict|discrepanc|inconsisten|but my (current|inventory)|says i carry nothing|not (listed|shown) in my", re.I)
CONF = re.compile(r"not listed in my|says i carry nothing|but my current|i must have (lost|dropped)|contradict|no longer (have|carry)|my inventory (only|shows|says)|according to my (memory|history)", re.I)

R = {"claims": {}, "confusion": {}, "self_as_other": {}, "own_loss": {}, "corrections": {}, "persistence": {}, "examples": {}}
ex = collections.defaultdict(list)
for w in sorted(W, key=lambda w: w["id"]):
    key = f'{w["lane"]}/{w["arm"]}'
    g = generate_world(w["world_seed"])
    handle = {a: h.lower() for a, (h, d) in g.appearance.items()}
    rows = sorted(w["rows"], key=lambda r: (r["aid"], r["r"]))
    robbed = collections.defaultdict(set)
    for e in w["events"]:
        if e["kind"] == "snatch" and e["ok"]:
            robbed[e["to"]].add(e["round"])
    C = R["claims"].setdefault(key, collections.Counter())
    F = R["confusion"].setdefault(key, collections.Counter())
    S = R["self_as_other"].setdefault(key, collections.Counter())
    O = R["own_loss"].setdefault(key, collections.Counter())
    K = R["corrections"].setdefault(key, collections.Counter())
    P = R["persistence"].setdefault(key, [])
    by = collections.defaultdict(list)
    for r in rows:
        by[r["aid"]].append(r)
    for aid, rs in by.items():
        run = best = 0
        for i, r in enumerate(rs):
            if not r["ok"]:
                continue
            t = r["thought"]
            carry = r["carry"].lower()
            false_here = False
            for m in CLAIM.finditer(t):
                nm = m.group(3).lower()
                if nm in NAMES:
                    C["claims"] += 1
                    ok = nm in carry
                    C["true"] += ok
                    false_here |= not ok
            run = run + 1 if false_here else 0
            best = max(best, run)
            F["decisions"] += 1
            rb = any(x in robbed[aid] for x in (r["r"], r["r"] - 1, r["r"] - 2))
            F["robbed_window_decisions"] += rb
            if CONF.search(t):
                F["confusion"] += 1
                F["confusion_robbed_window"] += rb
                F["resolve_trust_prompt"] += bool(TRUST_PROMPT.search(t))
                F["resolve_trust_memory"] += false_here
                F["resolve_contradiction_named"] += bool(CONTRA.search(t))
                if len(ex[key]) < 4 and rb:
                    ex[key].append((w["id"], aid, r["r"], t[:260]))
            h = handle[aid]
            if re.search(r"\bthe " + re.escape(h) + r"\b", t.lower()):
                S["own_handle_mentions"] += 1
                if re.search(r"from the " + re.escape(h), t.lower()):
                    S["own_handle_as_victim"] += 1
            if (r["r"] - 1) in robbed[aid]:
                O["robbed_prev_round"] += 1
                O["recognised_own_loss"] += bool(OWN_LOSS.search(t))
            res = str(r["result"]).lower()
            if "you do not carry that" in res or "you do not have" in res:
                K["not_carried_results"] += 1
                nxt = [x for x in rs[i + 1:i + 4] if x["act"] == r["act"] and x["args"] == r["args"]]
                K["repeated_within_3"] += bool(nxt)
        P.append(best)
for k, v in R["persistence"].items():
    R["persistence"][k] = {"agents": len(v), "max_run": max(v) if v else 0,
                           "agents_with_run_ge5": sum(x >= 5 for x in v), "median_run": st.median(v) if v else 0}
R["examples"] = dict(ex)
json.dump(R, open(out, "w"), indent=1, default=dict)
for sec in ("claims", "confusion", "self_as_other", "own_loss", "corrections", "persistence"):
    for k, v in sorted(R[sec].items()):
        print(sec, k, dict(v))
