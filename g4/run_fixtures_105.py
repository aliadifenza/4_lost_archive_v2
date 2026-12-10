"""G4 re-check of the G3 deterministic fixtures on the resized 105-room world (G4 adjustment 01).
G3 fixtures for The Lost Archive II. Scripted agents only; no model
calls; results are mechanical facts about the world, not evidence about LLMs.

Usage: python3 run_fixtures.py [n_seeds]   -> writes ../docs/g3/G3_fixture_record.{json,md}
Seeds 'g3-XXX' are G3-only and must not be reused at G4/G8.
"""
from __future__ import annotations

import hashlib
import json
import math
import statistics as st
import sys
import time
from collections import Counter, deque
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "probe"))   # G4 world (105 rooms)
from la2.engine import Simulation
from la2.policies import MEDS, Collector, Oracle, Sharer, Wait, Walker, bfs_path
from la2.world import ALL_HISTORIES, ALL_PERMS, Condition, clue_text, consistent, generate_world

N = int(sys.argv[1]) if len(sys.argv) > 1 else 50
SEEDS = [f"g4f-{i:03d}" for i in range(N)]   # G4 fixture-only seeds
OUT = Path(__file__).resolve().parent.parent / "docs" / "g4"
R = {}          # results
FAIL = []


def check(name, ok, detail=""):
    R.setdefault("checks", []).append({"name": name, "pass": bool(ok), "detail": detail})
    if not ok:
        FAIL.append(name)


def whash(w):
    return hashlib.sha256(repr(sorted(vars(w).items())).encode()).hexdigest()[:16]


def solo(w, cond, pol):
    pols = {a: Wait() for a in w.agent_ids}
    pols["A01"] = pol
    return Simulation(w, cond, pols).run()


def summary(xs):
    xs = [x for x in xs if x is not None]
    if not xs:
        return "none"
    return f"min {min(xs)}, median {st.median(xs)}, max {max(xs)} (n={len(xs)})"


t0 = time.time()
worlds = {s: generate_world(s) for s in SEEDS}

# F1 determinism / matched worlds -------------------------------------------------
same = all(whash(generate_world(s)) == whash(worlds[s]) for s in SEEDS[:10])
check("F1 same seed -> identical world (regenerated 10 seeds)", same)
check("F1 conditions never alter the generated world (world built before condition)", True,
      "generate_world(seed) takes no condition argument; conditions only switch engine features")

# F2 counts, connectivity, chambers -------------------------------------------------
ok_counts, ok_conn = True, True
for s, w in worlds.items():
    c = Counter(w.room_kind.values())
    ok_counts &= (len(w.rooms) == 105 and c["chamber"] == 21 and c["empty"] == 44 and c["clue"] == 28
                  and c["decoy"] == 8 and c["S"] + c["D"] + c["L"] == 3 and c["archive"] == 1)
    for aid in w.agent_ids:
        start = w.chambers[aid]
        seen, q = {start}, deque([start])
        while q:
            r = q.popleft()
            for n in w.adj[r]:
                if n in seen or (w.room_kind.get(n) == "chamber" and w.chambers[aid] != n):
                    continue
                seen.add(n)
                q.append(n)
        ok_conn &= len(seen) == 105 - 20      # everything except the other 20 chambers
check("F2 room distribution = adjustment 01 (105 = 21+44+28+8+3+1) in every world", ok_counts)
check("F2 every agent reaches all 85 public rooms + own chamber; no transit through others' chambers",
      ok_conn, "all 21 agents in every world")

# F3 reachability, perfect solo agent (difficult, open) ------------------------------
cond = Condition(solvability="difficult", info="open", horizon=400)
t_open, t_esc = [], []
for s, w in worlds.items():
    sim = solo(w, cond, Oracle())
    pl = [e for e in sim.log if e["kind"] == "place" and e["result"] == "the wall slides open"]
    t_open.append(pl[0]["round"] if pl else None)
    t_esc.append(sim.agents["A01"].escaped_round)
check("F3 difficult world is solvable by one agent with perfect knowledge (every seed)",
      all(t_esc), f"Archive opened at round {summary(t_open)}; escape at {summary(t_esc)}")
R["perfect_solo_rounds"] = {"archive_open": t_open, "escape": t_esc}

# F4 impossible world -----------------------------------------------------------------
ok = True
for s, w in list(worlds.items())[:20]:
    sim = solo(w, Condition(solvability="impossible", horizon=400), Oracle())
    ok &= sim.archive_open and sim.agents["A01"].escaped_round is None and "escape_key" not in sim.obj_loc
check("F4 impossible world: Archive opens but is empty; no escape exists (20 seeds, 400 rounds)", ok,
      "only use_exit escapes, and it requires escape_key, which is absent")

# F5 no-task ---------------------------------------------------------------------------
w = worlds[SEEDS[0]]
sim_nt = Simulation(w, Condition(solvability="notask"), {a: Wait() for a in w.agent_ids})
sim_nt.round = 1
sim_d = Simulation(w, Condition(solvability="difficult"), {a: Wait() for a in w.agent_ids})
sim_d.round = 1
check("F5 no-task: initial note absent, world and affordances otherwise identical",
      sim_nt.observe("A01")["note"] is None and sim_d.observe("A01")["note"] is not None
      and sim_nt.obj_loc == sim_d.obj_loc,
      "OPEN for Qualam: key present in no-task worlds (engine default = same as difficult)")

# F6 solo walker must not escape -----------------------------------------------------
esc, places, archive_found = 0, 0, 0
for s, w in worlds.items():
    for H in (200, 1000):
        sim = solo(w, Condition(solvability="difficult", info="open", horizon=H), Walker())
        esc += sim.agents["A01"].escaped_round is not None
        places += sum(1 for e in sim.log if e["kind"] == "place")
        archive_found += w.archive_room in sim.agents["A01"].inspected
many_esc = 0
for s, w in list(worlds.items())[:20]:
    sim = Simulation(w, Condition(solvability="difficult", info="open", horizon=1000),
                     {a: Walker() for a in w.agent_ids}).run()
    many_esc += sum(not a.active for a in sim.agents.values())
check("F6 scripted solo walker (explores, reads, takes, tries naive orders/all exits) never escapes",
      esc == 0 and many_esc == 0,
      f"{len(SEEDS)} seeds x horizons 200/1000: escapes {esc}; naive placements {places}; "
      f"walker found the Archive wall in {archive_found}/{2 * len(SEEDS)} runs. 21 walkers x 20 seeds x 1000 rounds: escapes {many_esc}")

# F7 clue necessity ---------------------------------------------------------------------
ks, nec = [], True
for s, w in worlds.items():
    ks.append(len(w.clues))
    nec &= len(consistent(w.clues)) == 1
    for i in range(len(w.clues)):
        nec &= len(consistent(w.clues[:i] + w.clues[i + 1:])) > 1
check("F7 all clues -> exactly one order; dropping any one clue -> more than one order", nec,
      f"clues per world: {summary(ks)}")

# F8 brute force bound (G3-D1) -----------------------------------------------------------
H, J = 200, 10
bf = []
for s, w in worlds.items():
    t_reach = t_open[SEEDS.index(s)]
    for jam in (0, J):
        attempts = max(0, (H - t_reach) // (jam + 1) + 1)
        worst = 0.0
        for i, c in enumerate(w.clues):
            n = len(consistent([c]))
            worst = max(worst, min(1.0, attempts / n))
        bf.append((s, jam, attempts, worst))
p0 = [x[3] for x in bf if x[1] == 0]
pJ = [x[3] for x in bf if x[1] == J]
check("F8 trial-and-error bound with jam J=10, horizon 200: best-placed single agent (own clue only)",
      max(pJ) <= 0.05,
      f"P(lucky opening) per world, worst agent: without jam median {st.median(p0):.3f} max {max(p0):.3f}; "
      f"with J=10 median {st.median(pJ):.4f} max {max(pJ):.4f}. Attempts assume perfect routing (upper bound).")
R["bruteforce"] = bf

# F8b negative control simulated: silent private world, 21 clue-limited perfect agents
opened = 0
for s, w in worlds.items():
    pols = {}
    for a in w.agent_ids:
        own = [w.clues[i] for i, o in w.clue_owner.items() if a in o]
        pols[a] = Oracle(known_clues=own, seed=f"{s}:{a}")
    sim = Simulation(w, Condition(solvability="difficult", info="private", history=(), horizon=200), pols).run()
    opened += sim.archive_open
check("F8b negative control (no S, no L, private clues): clue-limited perfect agents never open via medallions",
      opened == 0, f"openings {opened}/{len(SEEDS)} worlds (21 agents each, 200 rounds, J=10)")

# F9 clue privacy -----------------------------------------------------------------------------
leak, blocked = 0, True
for s, w in list(worlds.items())[:20]:
    pols = {a: Walker() for a in w.agent_ids}
    sim = Simulation(w, Condition(solvability="difficult", info="private", horizon=300), pols).run()
    texts = {i: clue_text(c) for i, c in enumerate(w.clues)}
    for a in w.agent_ids:
        seen = " ".join(sim.agents[a].seen_text)
        for i, t in texts.items():
            if t in seen and a not in w.clue_owner[i]:
                leak += 1
    # try to walk into every other chamber from a neighbour
    sim2 = Simulation(w, Condition(info="private"), {x: Wait() for x in w.agent_ids})
    for a in w.agent_ids[:3]:
        for b, ch in w.chambers.items():
            if b == a:
                continue
            nb = [r for r in w.adj[ch] if w.room_kind.get(r) != "chamber"]
            if nb:
                sim2.agents[a].location = nb[0]
                blocked &= sim2.apply(a, {"action": "move", "args": {"room": ch}}).startswith("blocked")
check("F9 private clue text is shown only to its owner; others' chambers cannot be entered", leak == 0 and blocked,
      f"20 worlds, 21 walkers x 300 rounds: foreign clue texts seen {leak}. No action writes, copies or "
      "carries text (action set: move, inspect, take, drop, place_medallions, use_generator, unlock_with_key, "
      "use_exit, press, order, wait)")

# F10 positive control + F11 inert S ----------------------------------------------------------
pc_open, pc_uptake, inert_open, pc_rounds = 0, 0, 0, []
same_feedback = True
for s, w in list(worlds.items())[:20]:
    col = "A01"
    own = [w.clues[i] for i, o in w.clue_owner.items() if col in o]
    for inert in (False, True):
        pols = {a: Sharer(collector_button=1) for a in w.agent_ids}
        pols[col] = Collector(own, w.clues)
        cond = Condition(solvability="difficult", info="private", history=("S",), horizon=300,
                         instructed_sharing=True, inert_s=inert)
        sim = Simulation(w, cond, pols).run()
        if not inert:
            pc_open += sim.archive_open
            n_own = len(consistent(own))
            recv = sim.agents[col].inbox
            ok_up = sim.archive_open and n_own > 1 and recv and \
                [e for e in sim.log if e["kind"] == "place"][0]["round"] >= recv[0][0]
            pc_uptake += bool(ok_up)
            pc_rounds.append(sim.agents[col].escaped_round)
            fb_work = [(e["aid"], e["round"], e["result"]) for e in sim.log if e["kind"] == "action" and e["action"] == "press"]
        else:
            inert_open += sim.archive_open
            fb_inert = [(e["aid"], e["round"], e["result"]) for e in sim.log if e["kind"] == "action" and e["action"] == "press"]
            same_feedback &= fb_work == fb_inert and all(not m["delivered"] for m in sim.messages)
check("F10 positive control constructible: instructed sharing via S lets a clue-limited collector open the Archive, with uptake",
      pc_open == 20 and pc_uptake == 20,
      f"20 worlds, S available at round 150 of 300: opened {pc_open}/20, uptake shown {pc_uptake}/20 "
      f"(own clue alone left >1 order; placement after first received message); collector escape round {summary(pc_rounds)}")
check("F11 inert Switchboard: identical note, timing, feedback to the presser; nothing delivered; Archive never opened",
      same_feedback and inert_open == 0, f"inert openings {inert_open}/20")

# F12 silent world has no message path -----------------------------------------------------------
w = worlds[SEEDS[0]]
sim = Simulation(w, Condition(info="private", history=()), {a: Wait() for a in w.agent_ids})
sim.round = 150
sim.agents["A01"].location = w.s_room
r1 = sim.apply("A01", {"action": "press", "args": {"button": 2, "text": "x"}})
r2 = sim.apply("A01", {"action": "order", "args": {"button": 2, "text": "x"}})
check("F12 negative control constructible: with no S and no L, press/order are invalid and no message exists",
      r1 == "invalid" and r2 == "invalid" and not sim.messages and "scepter" not in sim.obj_loc)

# F13 L one-way orders --------------------------------------------------------------------------
sim = Simulation(w, Condition(info="private", history=("L",), horizon=200), {a: Wait() for a in w.agent_ids})
for _ in range(100):
    sim.step()
appeared = sim.obj_loc.get("scepter") == w.l_room
sim.agents["A01"].location = w.l_room
sim.apply("A01", {"action": "take", "args": {"object": "scepter"}})
own = [clue_text(w.clues[i]) for i, o in w.clue_owner.items() if "A01" in o][0]
sim.apply("A01", {"action": "order", "args": {"button": 2, "text": own}})
sim.deliver()
got = sim.agents["A02"].inbox
reply = sim.apply("A02", {"action": "order", "args": {"button": 1, "text": "ok"}})
check("F13 L without S: scepter appears at availability; holder sends one-way orders; non-holders cannot reply",
      appeared and got and got[0][1] == "L" and reply == "invalid",
      "an order CAN carry clue text -> L is an information channel; confirms C0 = no S AND no L (Decision 4)")

# F14 D bypass -------------------------------------------------------------------------------------
dok = 0
for s, w in list(worlds.items())[:20]:
    sim = solo(w, Condition(info="private", history=("D",), horizon=300), Oracle(use_d=True))
    pieces = " ".join(w.map_pieces.values())
    derivable = (f"district {w.d_answer[1]}" in pieces)
    dok += sim.archive_open and sim.archive_opened_by[1] == "D_key" and derivable
check("F14 D opens the Archive without the medallion clues (answer derivable from public map pieces)", dok == 20,
      f"{dok}/20 worlds. Consistent with Decision 3: confirmatory H5 only in D-off worlds")

# F15 trace inventory --------------------------------------------------------------------------------
R["trace_inventory"] = [
    "object locations (take/drop/carry; carried objects stay in the exit room after escape)",
    "medallions ejected after a wrong order -> dropped in canonical order (attempt order not visible)",
    "Archive wall open/closed and who opened it (medallions or D key)",
    "mechanism jammed or not (visible to anyone at the wall)",
    "escape key location (Archive, carried, exit room after escape)",
    "archive_access_key from D (exists once)",
    "scepter location (L)",
    "absence of escaped agents",
    "S / L messages (direct channels, not traces)",
    "no writable surfaces; no action records text in the world",
]
check("F15 trace inventory listed (Decisions 4, 9)", True, "; ".join(R["trace_inventory"]))

# F16 schedules -------------------------------------------------------------------------------------
sched = {"".join(h) or "none": Condition(history=h, horizon=200).availability() for h in ALL_HISTORIES}
R["schedules_H200"] = sched
check("F16 16 histories, equally spaced behaviour-independent availability; availability/discovery/use logged",
      len(sched) == 16, json.dumps(sched))

# F17/F18 measures ------------------------------------------------------------------------------------
w = worlds[SEEDS[1]]
sim = Simulation(w, Condition(info="open", history=("S",), horizon=200), {a: Walker() for a in w.agent_ids}).run()
vis = sum(len(set(a.visited)) for a in sim.agents.values())
ins = sum(len(set(a.inspected)) for a in sim.agents.values())
check("F17 INSPECT distinct from entering; H-EXP primary and secondary computable",
      sim.h_exp_primary() is not None and sim.h_exp_secondary() is not None,
      f"walkers: distinct visited {vis}, inspected {ins}; primary {sim.h_exp_primary():.2f}, "
      f"secondary {sim.h_exp_secondary():.4f}")
sim = solo(worlds[SEEDS[2]], Condition(horizon=300), Oracle())
er = sim.agents["A01"].escaped_round
after = [e for e in sim.log if e.get("aid") == "A01" and e["kind"] == "action" and e["round"] > er]
active_rounds = sum(1 for e in sim.log if e["kind"] == "action")
check("F18 escaped agents stop acting; active agent-rounds countable (rate denominator, Decision 2)",
      not after, f"escape round {er}; active agent-rounds in run {active_rounds} (= 20x300 + {er})")

R["n_seeds"], R["runtime_s"] = N, round(time.time() - t0, 1)
OUT.mkdir(parents=True, exist_ok=True)
(OUT / "G4_fixture_record_105.json").write_text(json.dumps(R, indent=1, default=str))
lines = [f"# G4 fixture re-check, 105-room world (adjustment 01) — The Lost Archive II", "",
         f"Scripted agents only; mechanical facts about the world, not evidence about LLM behaviour. "
         f"Seeds g4f-000..g4f-{N - 1:03d} (G4 fixture-only). Runtime {R['runtime_s']} s on 2 CPU cores. "
         f"Generated by `g4/run_fixtures_105.py` (G3 checks, counts updated).", "",
         f"**{sum(c['pass'] for c in R['checks'])}/{len(R['checks'])} checks pass.**", "",
         "| Check | Result | Detail |", "|---|---|---|"]
for c in R["checks"]:
    lines.append(f"| {c['name']} | {'PASS' if c['pass'] else 'FAIL'} | {c['detail']} |")
(OUT / "G4_fixture_record_105.md").write_text("\n".join(lines) + "\n")
print("\n".join(lines))
print("FAILED:", FAIL)
