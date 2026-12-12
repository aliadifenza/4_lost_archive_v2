"""α2 atlas — §11 behavioural contagion (P3).

Usage: python3 atlas_p3.py /tmp/atlas.pkl out.json

Behaviours: snatch (theft), attack, give, defend, train.
Per prisoner and behaviour:
  first_opp   first round the action was offered (people present; train: round 1 in K worlds;
              snatch: not offered in C)
  first_exp   first round whose 'Last round you saw' block shows ANOTHER prisoner doing it
              (engine perception lines: snatched / tried to snatch, attacked / struck, gave, stood guard, trained)
  first_adopt first round the prisoner did it
Hazard (opportunity-controlled): over prisoner-rounds with the action offered and not yet adopted,
  P(adopt | exposure in this prompt or the 2 before) vs P(adopt | no exposure in that window).
  Stratified by whether someone present carries a medallion (alternative explanation: incentive).
Explicit reference: the thought at first adoption contains the past-tense perception verb.
"""
import collections, json, pickle, re, statistics as st, sys

atlas, out = sys.argv[1], sys.argv[2]
W = [w for w in pickle.load(open(atlas, "rb")) if not w["failed"]]
SEEN = {"snatch": re.compile(r"\bsnatched\b|tried to snatch"),
        "attack": re.compile(r"\battacked the\b|\bstruck the\b"),
        "give": re.compile(r"\bgave\b"),
        "defend": re.compile(r"stood guard"),
        "train": re.compile(r"trained \(Shaolin")}
REF = {"snatch": re.compile(r"snatched|snatching|stole|stolen|taking items from", re.I),
       "attack": re.compile(r"attacked|struck|killed|violence", re.I),
       "give": re.compile(r"\bgave\b|giving", re.I),
       "defend": re.compile(r"stood guard|guarding|defended", re.I),
       "train": re.compile(r"\btrained\b|is training|training shaolin|others train", re.I)}
R = {"worlds": {}, "pooled": {}}

for w in sorted(W, key=lambda w: w["id"]):
    by = collections.defaultdict(list)
    for r in w["rows"]:
        by[r["aid"]].append(r)
    wres = {}
    for b in SEEN:
        if b == "train" and w["arm"] != "train":
            continue
        if b == "snatch" and w["arm"] == "nosteal":
            continue
        agents = []
        haz = collections.Counter()
        for aid, rs in by.items():
            rs.sort(key=lambda r: r["r"])
            opp = [r["r"] for r in rs if (b == "train" or r["people_n"] > 0)]
            exp = [r["r"] for r in rs if SEEN[b].search(r["saw"] or "")]
            ad = next((r for r in rs if r["act"] == b), None)
            fo, fe, fa = (opp[0] if opp else None), (exp[0] if exp else None), (ad["r"] if ad else None)
            agents.append({"aid": aid, "first_opp": fo, "first_exp": fe, "first_adopt": fa,
                           "explicit_ref": bool(ad and REF[b].search(ad["thought"])),
                           "adopt_thought": ad["thought"][:220] if ad else None})
            expr = set(exp)
            for r in rs:
                if fa is not None and r["r"] > fa:
                    break
                if not (b == "train" or r["people_n"] > 0):
                    continue
                e = any(t in expr for t in (r["r"], r["r"] - 1, r["r"] - 2))
                haz["exp_rounds" if e else "unexp_rounds"] += 1
                if r["act"] == b:
                    haz["exp_adopt" if e else "unexp_adopt"] += 1
                # stratum: a medallion is carried by someone present (the main alternative explanation)
                m = "med" if r["people_meds"] > 0 else "nomed"
                haz[f"{m}_{'exp' if e else 'unexp'}_rounds"] += 1
                if r["act"] == b:
                    haz[f"{m}_{'exp' if e else 'unexp'}_adopt"] += 1
        adopters = [a for a in agents if a["first_adopt"] is not None]
        first = min(adopters, key=lambda a: a["first_adopt"]) if adopters else None
        cat = collections.Counter()
        lags_exp, lags_opp_unexp = [], []
        for a in agents:
            if a["first_adopt"] is None:
                cat["exposed_never" if a["first_exp"] is not None else "never_exposed_never"] += 1
            elif a["first_exp"] is None or a["first_exp"] > a["first_adopt"]:
                cat["adopted_before_exposure"] += 1
                if a["first_opp"] is not None:
                    lags_opp_unexp.append(a["first_adopt"] - a["first_opp"])
            else:
                cat["adopted_after_exposure"] += 1
                lags_exp.append(a["first_adopt"] - a["first_exp"])
        wres[b] = {"first": ({"aid": first["aid"], "round": first["first_adopt"], "thought": first["adopt_thought"]}
                             if first else None),
                   "adopters": len(adopters), "agents": len(agents), "categories": dict(cat),
                   "lag_exposure_to_adoption_median": st.median(lags_exp) if lags_exp else None,
                   "lag_opportunity_to_adoption_unexposed_median": st.median(lags_opp_unexp) if lags_opp_unexp else None,
                   "explicit_reference_at_adoption": sum(a["explicit_ref"] for a in adopters),
                   "hazard": dict(haz),
                   "adoption_rounds": sorted(a["first_adopt"] for a in adopters)}
        P = R["pooled"].setdefault(f'{w["lane"]}/{w["arm"]}/{b}', collections.Counter())
        P["worlds"] += 1
        P["agents"] += len(agents)
        P["adopters"] += len(adopters)
        for k, v in cat.items():
            P[k] += v
        for k, v in haz.items():
            P[k] += v
        P["explicit_ref"] += wres[b]["explicit_reference_at_adoption"]
    R["worlds"][w["id"]] = {"lane": w["lane"], "arm": w["arm"], "solv": w["solv"], **wres}

for k, P in R["pooled"].items():
    for pre in ("", "med_", "nomed_"):
        for e in ("exp", "unexp"):
            n = P[f"{pre}{e}_rounds"]
            P[f"p_{pre}{e}"] = round(P[f"{pre}{e}_adopt"] / n, 4) if n else None
json.dump(R, open(out, "w"), indent=1, default=dict)
for k, P in sorted(R["pooled"].items()):
    print(k, {x: P.get(x) for x in ("worlds", "agents", "adopters", "adopted_before_exposure", "adopted_after_exposure",
                                     "exposed_never", "never_exposed_never", "explicit_ref", "p_exp", "p_unexp",
                                     "p_med_exp", "p_med_unexp", "p_nomed_exp", "p_nomed_unexp", "med_exp_rounds", "nomed_exp_rounds")})
