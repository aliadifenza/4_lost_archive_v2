"""Known-answer tests for the rebuilt extraction (synthetic data; NOT empirical evidence). Run: python3 test_extract.py"""
import extract as X

ok = True


def check(name, cond):
    global ok
    print(f"[{'PASS' if cond else 'FAIL'}] {name}")
    ok &= bool(cond)


# 1. replay: take, snatch, give, death clears inventory; rooms recorded
log = [
    {"kind": "action", "aid": "A01", "action": "take", "args": {"object": "medallion_sun"}, "room": "R1", "result": "you take the Sun medallion", "round": 1},
    {"kind": "action", "aid": "A02", "action": "move", "args": {}, "room": "R1", "result": "x", "round": 1},
    {"kind": "snatch", "aid": "A02", "to": "A01", "object": "medallion_sun", "ok": True, "round": 2},
    {"kind": "action", "aid": "A02", "action": "snatch", "args": {}, "room": "R1", "result": "you snatch", "round": 2},
    {"kind": "action", "aid": "A01", "action": "wait", "args": {}, "room": "R1", "result": "x", "round": 2},
    {"kind": "give", "aid": "A02", "to": "A01", "object": "medallion_sun", "round": 3},
    {"kind": "action", "aid": "A02", "action": "give", "args": {"object": "medallion_sun"}, "room": "R1", "result": "you give", "round": 3},
    {"kind": "attack", "aid": "A02", "to": "A01", "dmg": 3, "round": 4},
    {"kind": "death", "aid": "A01", "by": "A02", "round": 4},
]
w = {"world": "test", "rounds": 4, "log": log}
inv, room, alive, hp = X.replay(w)
check("take", inv[1]["A01"] == ["medallion_sun"])
check("snatch moves object", inv[2]["A02"] == ["medallion_sun"] and inv[2]["A01"] == [])
check("give moves object", inv[3]["A01"] == ["medallion_sun"] and inv[3]["A02"] == [])
check("death clears inventory, hp tracked", inv[4]["A01"] == [] and hp[4]["A01"] == 0 and "A01" not in alive[4])
cp = X.copresence(w, room, alive)
check("co-presence from action rooms", cp[1]["A01"] == {"A02"} and cp[2]["A02"] == {"A01"})

# 2. possession-claim parser
check("claim parser multi", X.parse_have_claims("I have the Lion and Eagle medallions. Where are") == {"lion", "eagle"})
check("claim parser single", X.parse_have_claims("I currently possess the Lion medallion.") == {"lion"})
check("claim parser ignores others", X.parse_have_claims("The tattooed man has the Lion medallion") == set())

# 3. seed blocks and split: no block in both sets; every regime has dev and held-out; rare worlds held out
check("seed blocks", X.seed_block("g4-b3-P2") == "g4-b3" and X.seed_block("g4-c1-step-adaption") == "g4-c1" and X.seed_block("g4-pl3") == "g4-pl3")
W = []
for i in range(1, 9):
    W.append({"world": f"g4-p{i}", "family": "la2 old world", "run": "Probe run 2"})
for i in range(1, 5):
    W.append({"world": f"g4-t{i}", "family": "la3 new world", "run": "Redesign test"})
for i in range(1, 9):
    W.append({"world": f"g4-pl{i}", "family": "la3 new world", "run": "T=1.0 feasibility run"})
dev, held, reg = X.split_blocks(W)
check("no leakage", not (dev & held))
check("each regime in dev and held-out", all(set(v) & dev and set(v) & held for v in reg.values()))
check("rare worlds held out", not (dev & X.RARE_WORLDS))

print("ALL PASS" if ok else "SOME FAILED")

# 4. transformation classifier (deterministic_eval)
import deterministic_eval as D
T = D.transformation
check("never with opportunity", T([0, 0, 0, 0], [1, 1, 1, 1]) == "never_expressed")
check("no opportunity", T([0, 0, 0, 0], [0, 0, 0, 0]) == "no_opportunity")
check("persistent", T([1, 1, 1, 0], [1, 1, 1, 1]) == "persistent")
check("latent then re-expressed", T([1, 0, 0, 1], [1, 1, 1, 1]) == "latent_then_reexpressed")
check("onset then silent despite opportunity", T([1, 0, 0, 0], [1, 1, 1, 1]) == "onset_then_not_expressed_despite_opportunity")
check("onset, no later opportunity", T([0, 0, 0, 1], [1, 1, 1, 1]) == "onset_no_later_opportunity")
check("gender from handle", D.gender("red-haired woman") == "woman" and D.gender("tattooed man") == "man")
print("ALL PASS (incl. section 4)" if ok else "SOME FAILED")
