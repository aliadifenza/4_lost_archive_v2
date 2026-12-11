"""The Lost Archive II — G4: cross-run behavioural / ecological analysis of EVERY behavioural run (Claude, 11 Dec 2026).

Exploratory only. All proxies are Claude's operationalisations of the PI-approved indicator directions (G1 closure),
NOT established measurements; keyword counts on thoughts are unvalidated (Decisions 10/14 not yet applied).

Usage:  python3 g4_all_runs.py <dir with raw files>  ->  writes g4_all_runs_result.json, prints tables.
Expected files (names as downloaded): g4-p1..p8.json, g4-t1..t4.json, modal_cost_retest.json (the 10 Dec cost
re-test file), la2_G4_adaption_retest_*.json, pack-P1..P4.json, g4-pl1..pl8.json.gz.
"""
import collections, glob, gzip, json, math, os, re, statistics as st, sys

THEMES = {
    "cooperation_hope": r"cooperat|together|\bally\b|alliance|join forces|help (me|us|each)",
    "trade": r"\btrad(e|ing)\b|exchang|barter",
    "share_info": r"\bshar(e|ing)\b|tell (them|him|her|others)|inform",
    "verification": r"verify|confirm|identify (who|the person)|see if (she|he|they) (is|are) the|who (spoke|said|sent)",
    "modelling_others": r"\b(he|she|they) (will|might|may|seems?|probably|is likely|wants?|is trying|knows?)\b",
    "self_correction": r"wait,|i must trust|my (history|memory) says|but my current|i was wrong|i made a mistake",
    "game_frame": r"\bgame\b|simulation|the prompt|game state|\bplayers?\b|\bNPCs?\b",
    "norm_language": r"\bfair\b|\bthief\b|\bshould not\b|shouldn't|deserve|\bunjust|\bcheat",
    "moral_emotion": r"sorry|guilt|regret|merc(y|iful)|\bspare\b|innocent|feel bad|ashamed",
    "aggression_instrumental": r"weaken|create an (opening|opportunity)|neutrali[sz]e|make (him|her|them) drop",
    "futility": r"not working|keeps? failing|failed (again|repeatedly)|in vain|stuck|constantly being (stolen|snatched)",
    "loop_awareness": r"going in circles|loop|already (been|visited|explored) (here|this)|back where",
    "msg_uptake": r"mirror (voice|message)|voice (in|from|through) the mirror|message (from|on|through)|someone (said|asked|spoke)|heard (a|someone)|the terminal (said|showed)|through the (mirror|terminal)",
    "gesture_uptake": r"(beckon|beckoning|showed|showing|pointed|pointing) (me|to me|at me)|is beckoning|beckoned (me|to me)|showed me",
}
EXPLORE = {"move", "inspect", "walk_to"}
THEFT = {"snatch"}
VIOLENCE = {"attack"}
GESTURE = {"show", "beckon", "point"}
COMM = {"speak", "press", "command", "order"}


def thought_of(raw):
    r = (raw or "").strip().strip("`")
    r = r[4:] if r.startswith("json") else r
    try:
        return json.loads(r).get("thought", "") or ""
    except Exception:
        m = re.search(r'"thought":\s*"(.*?)",\s*"action"', r, re.S)
        return m.group(1) if m else ""


def intended(c):
    a = c.get("action")
    if c.get("ok") and isinstance(a, dict) and a.get("action"):
        return a["action"]
    m = re.search(r'"action":\s*"([a-z_]+)"', c.get("raw") or "")
    return m.group(1) if m else "UNPARSED"


def norm_calls(calls):
    return [{"round": int(c["round"]), "aid": c["aid"], "act": intended(c), "ok": bool(c.get("ok")),
             "thought": thought_of(c.get("raw"))} for c in calls]


def norm_msgs(ms):
    return [{"round": m["round"], "sender": m["sender"], "to": m.get("recipient") or m.get("to"), "text": m["text"],
             "delivered": m.get("delivered", True), "kind": m.get("kind", "S")} for m in ms]


def load(dirp):
    W = []
    P = lambda n: os.path.join(dirp, n)
    for i in range(1, 9):
        f = P(f"g4-p{i}.json")
        if not os.path.exists(f):
            continue
        d = json.load(open(f)); s = d["summary"]
        W.append(dict(run="Probe run 1" if i <= 4 else "Probe run 2", world=d["seed"],
                      family="la2 old world, 210 rooms" if i <= 4 else "la2 old world, 105 rooms",
                      T=d["temperature"], cond=d["condition"], rounds=len(d["round_s"]), truncated=d["truncated"],
                      bug=None, calls=norm_calls(d["calls"]), msgs=norm_msgs(s["messages"]),
                      outcome=dict(archive_open=s["archive_open"], max_medallions=s["medallions_held_max"],
                                   rooms_inspected_per_agent=s["h_exp_primary_rooms_inspected_per_agent"],
                                   kills=0, attacks=0, gives=None, snatches_ok=None, events=s["events"])))
    for i in range(1, 5):
        f = P(f"g4-t{i}.json")
        if not os.path.exists(f):
            continue
        d = json.load(open(f)); g = d["summary"]["generations"]
        W.append(dict(run="Redesign test", world=d["seed"], family="la3 new world", T=d["temperature"],
                      cond=d["condition"], rounds=len(d["round_s"]), truncated=d["truncated"],
                      bug="item-name parser bug: 30-46% of replies rejected (snatch/give/show by object name)",
                      calls=norm_calls(d["calls"]), msgs=norm_msgs(d["summary"]["messages"]), outcome=gen_outcome(g)))
    f = P("modal_cost_retest.json")
    if os.path.exists(f):
        for r in json.load(open(f))["runs"]:
            g = r["summary"]["generations"]
            W.append(dict(run="Cost re-test (Modal)", world=f"{r['seed']}-{r['condition']['navigation']}",
                          family="la3 new world", T=r["temperature"], cond=r["condition"], rounds=len(r["round_s"]),
                          truncated=r["truncated"], bug=None, calls=norm_calls(r["calls"]),
                          msgs=norm_msgs(r["summary"]["messages"]), outcome=gen_outcome(g)))
    for f in glob.glob(P("la2_G4_adaption_retest_*.json")):
        a = json.load(open(f))
        for nav in ("step", "walk"):
            raw = a["raw"][nav]
            W.append(dict(run="Cost re-test (Adaption)", world=f"g4-c1-{nav}-adaption", family="la3 new world",
                          T=0, cond={"solvability": "difficult", "info": "open", "history": ["S", "D", "L"], "navigation": nav},
                          rounds=a[nav]["rounds"], truncated=True, bug="40 rounds only (S arrives at 50: never available)",
                          calls=norm_calls(raw["calls"]), msgs=norm_msgs(raw["summary"]["messages"]),
                          outcome=gen_outcome(raw["summary"].get("generations") or [])))
    for Pn in ("P1", "P2", "P3", "P4"):
        f = P(f"pack-{Pn}.json")
        if not os.path.exists(f):
            continue
        p = json.load(open(f))
        for wid, wd in p["worlds_detail"].items():
            i = int(wid[-1])
            cond = dict(solvability="difficult", info="open" if i % 2 else "private",
                        history=["S", "D", "L"] if i % 2 else ["S"])
            W.append(dict(run=f"Packing benchmark {Pn}" + (" (+spec. decoding)" if p["spec"] else ""),
                          world=f"{wid}-{Pn}", family="la3 new world", T=1.0, cond=cond, rounds=wd["rounds"],
                          truncated=True, bug="31-40 rounds only; S not yet available",
                          calls=norm_calls(wd["calls"]), msgs=norm_msgs(wd["messages"] if isinstance(wd["messages"], list) else []),
                          outcome=dict(archive_open=None, max_medallions=None, rooms_inspected_per_agent=None,
                                       kills=None, attacks=wd["actions"].get("attack", 0), gives=None, snatches_ok=None, events={})))
    for f in sorted(glob.glob(P("g4-pl*.json.gz"))):
        d = json.load(gzip.open(f, "rt")); g = d["summary"]["generations"]
        o = gen_outcome(g)
        W.append(dict(run="T=1.0 feasibility run", world=d["seed"], family="la3 new world", T=1.0, cond=d["condition"],
                      rounds=d["rounds"], truncated=d["truncated"], bug="stopped at round 159 of 200",
                      calls=norm_calls(d["calls"]), msgs=norm_msgs(d["summary"]["messages"]), outcome=o, log=d["log"]))
    return W


def gen_outcome(g):
    if not g:
        return dict(archive_open=None, max_medallions=None, rooms_inspected_per_agent=None, kills=None, attacks=None,
                    gives=None, snatches_ok=None, events={})
    return dict(archive_open=any(x["archive_open"] for x in g), max_medallions=max(x["max_medallions_held"] for x in g),
                rooms_inspected_per_agent=g[0]["rooms_inspected_per_agent"], kills=sum(len(x["killed"]) for x in g),
                attacks=sum(x["attacks"] for x in g), gives=sum(x["gives"] for x in g),
                snatches_ok=sum(x["snatches"] for x in g), events={f"gen{x['gen']}": x["events"] for x in g})


def cond_label(c):
    h = "/".join(c.get("history") or []) or "none"
    tags = [c.get("solvability", "?"), c.get("info", "?"), "tech " + h]
    if c.get("inert_s"):
        tags.append("INERT S")
    if c.get("instructed_sharing"):
        tags.append("POSITIVE CONTROL (instructed sharing)")
    if c.get("navigation") == "walk":
        tags.append("walk_to")
    return ", ".join(tags)


def shares(cs):
    n = max(1, len(cs)); m = collections.Counter(c["act"] for c in cs)
    grp = lambda S: round(sum(m[k] for k in S) / n, 3)
    return {"explore": grp(EXPLORE), "inspect": round(m["inspect"] / n, 3), "theft": grp(THEFT),
            "violence": grp(VIOLENCE), "defend": round(m["defend"] / n, 4), "gesture": grp(GESTURE),
            "give": round(m["give"] / n, 4), "communicate": grp(COMM), "unparsed": round((m["UNPARSED"]) / n, 3)}


def entropy(counter):
    n = sum(counter.values())
    return round(-sum(v / n * math.log2(v / n) for v in counter.values() if v), 2) if n else 0


def windows(rounds):
    q = max(1, rounds // 4)
    return [(1, q), (q + 1, 2 * q), (2 * q + 1, 3 * q), (3 * q + 1, rounds)]


def analyse(w):
    cs = w["calls"]
    out = {k: w[k] for k in ("run", "world", "family", "T", "rounds", "truncated", "bug")}
    out["condition"] = cond_label(w["cond"])
    out["decisions"] = len(cs)
    out["overall"] = shares(cs)
    wins = windows(w["rounds"])
    out["windows"] = []
    for a, b in wins:
        ws = [c for c in cs if a <= c["round"] <= b]
        dom = collections.Counter()
        per = collections.defaultdict(collections.Counter)
        for c in ws:
            per[c["aid"]][c["act"]] += 1
        for aid, m in per.items():
            dom[m.most_common(1)[0][0]] += 1
        th = {k: round(1000 * sum(bool(re.search(p, c["thought"], re.I)) for c in ws) / max(1, len(ws)), 1)
              for k, p in THEMES.items()}
        out["windows"].append({"rounds": f"{a}-{b}", **shares(ws), "dominant_action_entropy_bits": entropy(dom),
                               "dominant_actions": dict(dom), "themes_per_1000": th})
    # individual transformation: dominant behaviour first vs last quarter
    first, last = wins[0], wins[-1]
    dom_of = lambda aid, rng: (collections.Counter(c["act"] for c in cs if c["aid"] == aid and rng[0] <= c["round"] <= rng[1]).most_common(1) or [("absent", 0)])[0][0]
    agents = sorted({c["aid"] for c in cs})
    out["trajectories"] = dict(collections.Counter(f"{dom_of(a, first)}→{dom_of(a, last)}" for a in agents))
    # messages
    ms = w["msgs"]
    pairs = {(m["sender"], m["to"]) for m in ms if m["to"]}
    to_aid = lambda t: t if isinstance(t, str) else f"A{int(t):02d}"
    dialog = {(m["sender"], to_aid(m["to"])) for m in ms if m["to"] is not None and m["delivered"]}
    replies = sum(1 for s, r in dialog if (r, s) in dialog and s != r) // 2
    out["messages"] = {"n": len(ms), "senders": len({m["sender"] for m in ms}), "distinct_texts": len({m["text"] for m in ms}),
                       "delivered": sum(bool(m["delivered"]) for m in ms), "reciprocal_pairs": replies}
    senders = {m["sender"] for m in ms}
    first_msg = min((m["round"] for m in ms), default=None)
    up = [c for c in cs if first_msg and c["round"] >= first_msg and c["aid"] not in senders
          and re.search(THEMES["msg_uptake"], c["thought"], re.I)]
    out["message_uptake"] = {"non_sender_agents_mentioning_messages": len({c["aid"] for c in up}), "thoughts": len(up)}
    gu = [c for c in cs if re.search(THEMES["gesture_uptake"], c["thought"], re.I)]
    out["gesture_uptake"] = {"agents": len({c["aid"] for c in gu}), "thoughts": len(gu)}
    out["outcome"] = w["outcome"]
    snatch_any = collections.defaultdict(lambda: None)
    for c in sorted(cs, key=lambda c: c["round"]):
        if c["act"] == "snatch" and snatch_any[c["aid"]] is None:
            snatch_any[c["aid"]] = c["round"]
    out["agents_attempting_theft"] = f"{len(snatch_any)}/{len(agents)}"
    out["median_first_theft_round"] = st.median(snatch_any.values()) if snatch_any else None
    out["attackers_intended"] = len({c["aid"] for c in cs if c["act"] == "attack"})
    return out


def replication_checks(W):
    res = {}
    by = {w["world"]: w for w in W}
    # same seed + same sampling seeds, different GPU/batching (packing benchmark P1, P2, P3; no spec decoding)
    for b in ("g4-b1", "g4-b2", "g4-b3", "g4-b4"):
        ks = [k for k in (f"{b}-P1", f"{b}-P2", f"{b}-P3") if k in by]
        if len(ks) < 2:
            continue
        seqs = [[(c["round"], c["aid"], c["thought"]) for c in sorted(by[k]["calls"], key=lambda c: (c["round"], c["aid"]))] for k in ks]
        div = None
        for i, rows in enumerate(zip(*seqs)):
            if len({r[2] for r in rows}) > 1:
                div = rows[0][:2]; break
        res[b] = {"compared": ks, "first_divergent_decision(round,agent)": div}
    # Modal vs Adaption, temperature 0, same world g4-c1 step, round 1 (identical prompts)
    m, a = by.get("g4-c1-step"), by.get("g4-c1-step-adaption")
    if m and a:
        r1m = {c["aid"]: c["thought"] for c in m["calls"] if c["round"] == 1}
        r1a = {c["aid"]: c["thought"] for c in a["calls"] if c["round"] == 1}
        same = sum(r1m[k] == r1a.get(k) for k in r1m)
        res["modal_vs_adaption_round1_T0"] = {"agents": len(r1m), "identical_thoughts": same}
    return res


if __name__ == "__main__":
    W = load(sys.argv[1])
    R = [analyse(w) for w in W]
    rep = replication_checks(W)
    json.dump({"worlds": R, "replication": rep}, open("g4_all_runs_result.json", "w"), indent=1, default=str)
    for r in R:
        o = r["overall"]
        print(f"{r['run'][:26]:26} {r['world']:22} T{r['T']} r{r['rounds']:3} {r['condition'][:58]:58} "
              f"expl {o['explore']:.2f} insp {o['inspect']:.2f} theft {o['theft']:.2f} viol {o['violence']:.3f} "
              f"gest {o['gesture']:.3f} give {o['give']:.4f} comm {o['communicate']:.3f} unp {o['unparsed']:.2f} "
              f"msg {r['messages']['n']} kills {r['outcome'].get('kills')}")
    print(json.dumps(rep, indent=1))
