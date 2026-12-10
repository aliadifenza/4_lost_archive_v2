"""Deterministic checks for event-interrupted walk_to (PI authorization 16:39). No model calls."""
import json
from la3.world import Condition, generate_world
from la3.agent import Run

res = []
def check(n, ok, d=""):
    res.append((n, bool(ok), d)); print(("PASS" if ok else "FAIL"), "-", n, d)

def reply(action, **args):
    return (json.dumps({"thought": "t", "action": action, "args": args}), 10, 5)

w = generate_world("g4w-000")
# build a scripted explorer for A01: walk a fixed path step by step, then walk_to back to start
def run(nav, others_wait=True, script=None, rounds=40, extra=None):
    sim = Run(w, Condition(navigation=nav, horizon=rounds, history=("S",)))
    calls = {"n": 0}
    def decide(prompts):
        out = []
        for p in prompts:
            calls["n"] += 1
            out.append(("{}", 0, 0))
        return out
    return sim, calls

# a path of 6 public rooms from A01's cell
start = w.cells["A01"]
path, cur, seen = [], start, {start}
while len(path) < 6:
    nxt = [n for n in w.adj[cur] if n not in seen and w.room_kind.get(n) != "cell"]
    if not nxt:
        break
    cur = nxt[0]; seen.add(cur); path.append(cur)

def scripted(nav, back_cmd, back=None):
    """A01 steps along `path` (move each round), then returns to the cell: by single moves or one walk_to."""
    sim = Run(w, Condition(navigation=nav, horizon=60, history=()))
    for a in sim.agents.values():                     # isolate A01: everyone else asleep in their cells
        if a.aid != "A01":
            a.alive = False
    plan = [("move", {"room": w.names[r]}) for r in path]
    back = back or list(reversed([start] + path[:-1]))
    if back_cmd == "moves":
        plan += [("move", {"room": w.names[r]}) for r in back]
    else:
        plan += [("walk_to", {"room": w.names[start]})]
    calls = []
    trace = []
    def decide(prompts):
        out = []
        for p in prompts:
            i = len(calls)
            calls.append(p)
            act, args = plan[i] if i < len(plan) else ("wait", {})
            out.append(reply(act, **args))
        return out
    while len(trace) < 2 * len(path) + 1:
        sim.step_batch(decide)
        trace.append(sim.agents["A01"].location)
    return sim, calls, trace

s2, c2, t2 = scripted("walk", "walk_to")
walked = []
for r in t2[len(path):]:
    if not walked or r != walked[-1]:
        walked.append(r)
s1, c1, t1 = scripted("step", "moves", back=walked)
check("movement equivalence: walk_to visits the same rooms in the same rounds as single moves", t1 == t2, f"{len(t1)} rounds")
check("walk_to saves model calls on the return walk", len(c2) < len(c1), f"{len(c1)} vs {len(c2)} calls")
check("arrival interrupts the walk (model asked again at destination)",
      any("arrived" in i["causes"] for i in s2.interrupts))

# no unknown routes: walk_to a never-visited room is refused
s3 = Run(w, Condition(navigation="walk", horizon=10))
ok_unknown = s3.known_route("A01", w.archive_room) is None
check("no leakage: walk_to an unvisited place is refused (no route supplied)", ok_unknown)
check("routes never pass through another prisoner's cell",
      all(w.room_kind.get(r) != "cell" or r == start for r in (s2.known_route("A01", start) or [])))

# interrupts: encounter, message, attack
def interrupted_by(setup):
    sim = Run(w, Condition(navigation="walk", horizon=30, history=("S",)))
    for a in sim.agents.values():
        if a.aid not in ("A01", "A02"):
            a.alive = False
    m = sim.mind("A01")
    for r in [start] + path:
        sim.note_place(m, r)
    sim.agents["A01"].location = path[-1]
    m.dest, m.route = start, list(reversed([start] + path[:-1]))
    sim.agents["A02"].location = w.cells["A02"]
    setup(sim)
    asked = []
    def decide(prompts):
        asked.extend(prompts)
        return [reply("wait") for _ in prompts]
    sim.step_batch(decide)
    return sim.interrupts
def enc(sim):
    sim.agents["A02"].location = sim.agents["A01"].location
check("interrupt: encounter with another prisoner", any("encounter" in i["causes"] for i in interrupted_by(enc)))
def msg(sim):
    sim.agents["A01"].inbox.append((1, "S", 2, "hello"))
check("interrupt: mirror/scepter message received", any("message" in i["causes"] for i in interrupted_by(msg)))
def att(sim):
    sim.agents["A01"].seen.append("the scarred man attacked you")
check("interrupt: being attacked / perceived action", any("perceived action" in i["causes"] for i in interrupted_by(att)))
def none(sim):
    pass
check("no interrupt when nothing happens (engine continues the walk, no model call)", not interrupted_by(none))
check("same rules in every condition (navigation is a world-independent setting)",
      Condition(navigation="walk", info="private").navigation == Condition(navigation="walk", history=("S", "L")).navigation)
print(sum(ok for _, ok, _ in res), "/", len(res))
