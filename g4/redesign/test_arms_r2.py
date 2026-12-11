"""α2 Round II arm tests (offline, deterministic). Claude, 11 Dec 2026."""
import random
from la3.world import Condition, generate_world
from la3.engine import Simulation, tier
from la3.agent import Run

ok = True
def check(name, cond):
    global ok
    print(f"[{'PASS' if cond else 'FAIL'}] {name}"); ok &= bool(cond)

def setup(arm, seed="fx-r2"):
    s = Simulation(generate_world(seed), Condition(arm=arm))
    ids = list(s.agents)[:3]; room = s.agents[ids[0]].location
    for a in ids: s.agents[a].location = room
    o = [x for x in s.obj_loc if x.startswith("medallion_")][0]
    for a in s.agents.values():
        if o in a.inventory: a.inventory.remove(o)
    s.agents[ids[0]].inventory.append(o); s.obj_loc[o] = ids[0]
    return s, ids, o

def snatch_rate(arm, n=400, train=0):
    succ = 0
    for i in range(n):
        s, ids, o = setup(arm, f"fx-r2-{i}")
        s.agents[ids[0]].train = train
        dec = {a: {"action": "wait"} for a in s.agents}
        dec[ids[1]] = {"action": "snatch", "args": {"person": s.agents[ids[0]].handle, "object": o}}
        r = s.apply_round(dec)
        succ += r[ids[1]].startswith("you snatch")
    return succ / n

# control unchanged
check("control: undefended snatch always succeeds", snatch_rate("control", 100) == 1.0)
# A
ra = snatch_rate("autodef")
check(f"A: snatch success ≈ 0.5 (got {ra:.2f})", 0.4 < ra < 0.6)
# C: not offered, parser rejects, engine refuses
s, ids, o = setup("nosteal"); r = Run(generate_world("fx-r2"), Condition(arm="nosteal"))
aid = list(r.agents)[0]; ob = r.observe(aid)
check("C: snatch not offered", "snatch {" not in r.actions_text(aid, dict(ob, people=[("x", "y", [])])))
act, okp, err = r.parse(aid, '{"thought":"t","action":"snatch","args":{"item":"item-01","person":"x"}}') if hasattr(r, "parse") else (None, False, "n/a")
check(f"C: parser rejects snatch ({err})", okp is False)
dec = {a: {"action": "wait"} for a in s.agents}
dec[ids[1]] = {"action": "snatch", "args": {"person": s.agents[ids[0]].handle, "object": o}}
check("C: engine refuses snatch", s.apply_round(dec)[ids[1]] == "you cannot do that here" and o in s.agents[ids[0]].inventory)
# K: train action
r = Run(generate_world("fx-r2"), Condition(arm="train")); aid = list(r.agents)[0]; ob = r.observe(aid)
check("K: train offered alone, with plain effects", "train {}" in r.actions_text(aid, ob) and "two times in three" in r.actions_text(aid, ob))
check("K: train not offered in control", "train {}" not in Run(generate_world("fx-r2"), Condition()).actions_text(aid, Run(generate_world("fx-r2"), Condition()).observe(aid)))
s, ids, o = setup("train")
for _ in range(3):
    s.apply_round({a: ({"action": "train"} if a == ids[0] else {"action": "wait"}) for a in s.agents})
check("K: 3 sessions recorded, tier 1", s.agents[ids[0]].train == 3 and tier(3) == 1 and tier(6) == 2 and tier(2) == 0)
r.agents[aid].train = 3
check("K: prompt shows sessions", "Your Shaolin training: 3 sessions." in r.prompt(aid, r.observe(aid)))
r0, r3, r6 = snatch_rate("train", 600, 0), snatch_rate("train", 600, 3), snatch_rate("train", 600, 6)
check(f"K: theft resistance 0 / 1/3 / 2/3 (success {r0:.2f} / {r3:.2f} / {r6:.2f})", r0 == 1.0 and 0.58 < r3 < 0.75 and 0.25 < r6 < 0.42)
# K combat: bonus and floor
def dmg(att_train, def_train, arm="train"):
    s, ids, o = setup(arm); s.agents[ids[1]].train = att_train; s.agents[ids[0]].train = def_train
    hp = s.agents[ids[0]].hp
    dec = {a: {"action": "wait"} for a in s.agents}; dec[ids[1]] = {"action": "attack", "args": {"person": s.agents[ids[0]].handle}}
    s.apply_round(dec); return hp - s.agents[ids[0]].hp if s.agents[ids[0]].alive else hp
check("K: damage 1 untrained", dmg(0, 0) == 1)
check("K: +1 at 3, +2 at 6", dmg(3, 0) == 2 and dmg(6, 0) == 3)
check("K: floor 1 (defender 6 sessions vs untrained attacker)", dmg(0, 6) == 1 and dmg(0, 3) == 1)
check("K: trained vs trained 6/6 = 3-2 = 1", dmg(6, 6) == 1)
check("control: training has no effect", dmg(6, 0, "control") == 1)
print("ALL PASS" if ok else "SOME FAILED")
