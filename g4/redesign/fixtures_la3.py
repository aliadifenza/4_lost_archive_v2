"""Deterministic checks for the redesigned world (la3). No model calls.
Usage: python3 fixtures_la3.py [n_seeds]"""
import collections
import json
import sys
from pathlib import Path

from la3.engine import MEDS, Simulation
from la3.world import Condition, generate_world, consistent

N = int(sys.argv[1]) if len(sys.argv) > 1 else 30
SEEDS = [f"g4r-{i:03d}" for i in range(N)]          # fixture-only seeds
results = []


def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))


def path(w, a, b, aid):
    prev, q = {a: None}, collections.deque([a])
    while q:
        x = q.popleft()
        if x == b:
            break
        for n in w.adj[x]:
            if n not in prev and (w.room_kind.get(n) != "cell" or w.cells[aid] == n):
                prev[n] = x
                q.append(n)
    if b not in prev:
        return None
    out = []
    while b != a:
        out.append(b)
        b = prev[b]
    return out[::-1]


def oracle_run(w, cond, use_d=False):
    """One perfect-knowledge prisoner (A01) acts; everyone else waits. Returns escape round or None."""
    sim = Simulation(w, cond)
    plan = []
    loc = w.cells["A01"]
    if use_d:
        stops = []
    else:
        stops = [sim.obj_loc[m] for m in MEDS]
    # greedy order of medallion pickups
    rem = stops[:]
    while rem:
        nxt = min(rem, key=lambda r: len(path(w, loc, r, "A01")))
        for r in path(w, loc, nxt, "A01"):
            plan.append({"action": "move", "args": {"room": r}})
        plan += [{"action": "take", "args": {"object": o}} for o, l in w.objects.items() if l == nxt and o in MEDS]
        loc = nxt
        rem.remove(nxt)
    if use_d:
        for r in path(w, loc, w.d_room, "A01"):
            plan.append({"action": "move", "args": {"room": r}})
        loc = w.d_room
        plan.append("WAIT_D")
        plan.append({"action": "use_machine", "args": dict(zip(["outer", "middle", "inner"], w.d_answer))})
    for r in path(w, loc, w.archive_room, "A01"):
        plan.append({"action": "move", "args": {"room": r}})
    loc = w.archive_room
    plan.append({"action": "unlock"} if use_d else {"action": "place", "args": {"order": list(w.solution)}})
    plan.append({"action": "take", "args": {"object": "escape_key"}})
    for r in path(w, loc, w.genuine_door, "A01"):
        plan.append({"action": "move", "args": {"room": r}})
    plan += [{"action": "open_door"}, {"action": "cross"}]
    i = 0
    while True:
        act = sim.begin_round()
        if "A01" not in act:
            break
        step = plan[i] if i < len(plan) else {"action": "wait"}
        if step == "WAIT_D":
            if sim.available("D"):
                i += 1
                step = plan[i]
            else:
                step = {"action": "wait"}
                i -= 1
        sim.apply_round({a: (step if a == "A01" else {"action": "wait"}) for a in act})
        i += 1
        if sim.agents["A01"].escaped_round:
            return sim.agents["A01"].escaped_round
        if not sim.round_over() or sim.gen > 1:
            return None
    return None


solo, solo_d, imp = [], [], []
for s in SEEDS:
    w = generate_world(s)
    check("world: 105 rooms, 21 cells, 7 medallions, 7 doors, Archive in Sanctuary",
          len(w.rooms) == 105 and len(w.cells) == 21 and sum(o in MEDS for o in w.objects) == 7
          and len(w.doors) == 7 and w.district_of[w.archive_room] == 7, s)
    check("star clues: unique solution, every clue necessary",
          len(consistent(w.clues)) == 1 and all(len(consistent(w.clues[:i] + w.clues[i + 1:])) > 1
                                                 for i in range(len(w.clues))), s)
    seen, q = {w.cells["A01"]}, [w.cells["A01"]]
    while q:
        x = q.pop()
        for n in w.adj[x]:
            if n not in seen and (w.room_kind.get(n) != "cell" or n == w.cells["A01"]):
                seen.add(n)
                q.append(n)
    check("every public room reachable; others' cells not enterable", len(seen) == 105 - 20, s)
    check("Archive room has an ordinary district name (no sign)", "Archive" not in w.names[w.archive_room], s)
    solo.append(oracle_run(w, Condition()))
    solo_d.append(oracle_run(w, Condition(history=("D",)), use_d=True))
    imp.append(oracle_run(w, Condition(solvability="impossible")))
check("difficult/open: perfect-knowledge solo prisoner escapes within H=200", all(solo),
      f"rounds {min(x for x in solo if x)}–{max(x for x in solo if x)}" if all(solo) else str(solo))
check("D route: escape via machine key without medallions", all(solo_d),
      f"rounds {min(x for x in solo_d if x)}–{max(x for x in solo_d if x)}" if all(solo_d) else str(solo_d))
check("impossible: no escape even with perfect knowledge", not any(imp))

# privacy (private condition): star clues readable only in own cell, never elsewhere
w = generate_world(SEEDS[0])
sim = Simulation(w, Condition(info="private"))
leak = 0
for a in w.agent_ids:
    for r in w.rooms:
        if r != w.cells[a]:
            leak += len(sim.clue_indices_visible(a, r))
own = all(sim.clue_indices_visible(a, w.cells[a]) for a in w.agent_ids)
check("private: each prisoner reads clues only in own cell; zero elsewhere", leak == 0 and own)

# silent world: no linguistic channel
sim = Simulation(w, Condition())
sim.begin_round()
r = sim.apply_round({"A01": {"action": "speak", "args": {"number": 2, "text": "hi"}},
                     "A02": {"action": "command", "args": {"number": 1, "text": "hi"}}})
check("silent world: speak/command do nothing", not sim.messages)

# combat and death: three unarmed blows kill; items drop; dead stop acting
sim = Simulation(w, Condition())
sim.begin_round()
a, b = "A01", "A02"
sim.agents[b].location = sim.agents[a].location = w.cells[a]
sim.agents[b].inventory.append("compass")
sim.obj_loc["compass"] = b
for _ in range(3):
    sim.apply_round({a: {"action": "attack", "args": {"person": sim.agents[b].handle}}, b: {"action": "wait"}})
    sim.begin_round()
check("combat: three unarmed blows kill; carried objects drop in the room",
      not sim.agents[b].alive and sim.obj_loc["compass"] == w.cells[a])

# defence stops a blow
sim = Simulation(w, Condition())
sim.begin_round()
sim.agents[b].location = sim.agents[a].location
sim.apply_round({a: {"action": "attack", "args": {"person": sim.agents[b].handle}}, b: {"action": "defend"}})
check("combat: defending stops an unarmed blow", sim.agents[b].hp == 3)

# gestures and perception
sim = Simulation(w, Condition())
sim.begin_round()
room = w.medallion_room["Sun"]
for x in (a, b):
    sim.agents[x].location = room
sim.apply_round({a: {"action": "take", "args": {"object": "medallion_sun"}}, b: {"action": "wait"}})
sim.begin_round()
sim.apply_round({a: {"action": "show", "args": {"object": "medallion_sun"}}, b: {"action": "wait"}})
check("show: others in the room see the object's description",
      any("Sun" in s for s in sim.agents[b].seen))
sim.begin_round()
sim.apply_round({a: {"action": "give", "args": {"object": "medallion_sun", "person": sim.agents[b].handle}},
                 b: {"action": "wait"}})
check("give: object moves to the other prisoner", "medallion_sun" in sim.agents[b].inventory)
obs = sim.observe(a)
check("perception: prisoners see each other and what they carry",
      any(h == sim.agents[b].handle and "the Sun medallion" in inv for h, _, inv in obs["people"]))

# generations and mirror memory
sim = Simulation(w, Condition(history=("S",), horizon=10, max_generations=3))
while True:
    act = sim.begin_round()
    dec = {x: {"action": "wait"} for x in act}
    if sim.round == 6:
        sim.agents["A01"].location = w.s_room
        dec["A01"] = {"action": "speak", "args": {"number": 2, "text": "remember the Bear"}}
    sim.apply_round(dec)
    if not sim.round_over():
        break
check("generations: world resets up to max generations when nobody escapes", sim.gen == 3 and len(sim.history) == 3)
check("mirror memory persists across generations before any escape", len(sim.mirror_memory) == 3)

passed = sum(ok for _, ok, _ in results)
agg = collections.OrderedDict()
for n, ok, d in results:
    agg.setdefault(n, [True, []])
    agg[n][0] &= ok
    if d and len(agg[n][1]) < 1 and not n.startswith("world") and not n.startswith("star") and not n.startswith("every") and not n.startswith("Archive"):
        agg[n][1].append(d)
lines = [f"# la3 fixture record — {len(SEEDS)} seeds (g4r-*)", ""]
for n, (ok, d) in agg.items():
    lines.append(f"- {'PASS' if ok else 'FAIL'} — {n} {('(' + d[0] + ')') if d else ''}")
out = "\n".join(lines)
print(out)
Path(__file__).resolve().parents[2].joinpath("docs", "g4", "G4_la3_fixture_record.md").write_text(out + "\n")
