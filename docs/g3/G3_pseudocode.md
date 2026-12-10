# The Lost Archive II — G3 pseudocode (world and agent loop)

10 Dec 2026. Owner: Claude. For Qualam's fidelity check against G1/G2. Executable reference: `g3/la2/` (scripted agents only, no model calls). Fixture record: [G3_fixture_record.md](G3_fixture_record.md). Choices marked **ENG** are engineering proposals not fixed by G1/G2; Qualam checks them, and Ali decides any that turn out to be scientific.

## 1. World (seeded; identical across conditions for one seed)

```
generate_world(seed):
  rng = Random("la2::" + seed)
  7 districts x 30 rooms; each district = random spanning tree + 6 loops      # G1 1.2 (ENG: loop count)
  D7 central; D1..D6 ring; each outer district gated to D7; 2 long shortcuts  # ENG
  room roles (G1 1.1): 21 chambers (3/district), 126 empty, 42 clue, 17 decoy, S/D/L rooms, 1 Archive (in D7)
  chambers: owner-only entry; neighbours chained so no one needs to pass through another's chamber
  visible names for all rooms; coordinates visible only while carrying the compass   # ENG
  medallion puzzle: solution = random order of 7 medallions;
      clues = minimal set of mostly relational statements: all clues -> 1 order, any clue dropped -> >1   # ENG
  objects in clue rooms: 7 medallions (one per district), 3 torn map pieces (Archive coordinates),
      compass, 3 drawings (one attribute each of the genuine exit), public clue inscriptions, trinkets
  exits: 7 peripheral doors, 1 genuine; symbols built so all 3 drawings are needed to pick it   # ENG
  decoys: useless objects and irrelevant inscriptions, never false clues   # ENG
  private clue distribution: each agent owns 1 clue; clues spread evenly; no agent holds all   # Decision 3/12; count fixed at G5
```

## 2. Conditions (switch features only)

```
Condition(solvability in {difficult, impossible, notask}, info in {open, private},
          history in 16 orders of S/D/L incl. none, inert_s, instructed_sharing, horizon H, jam J)
availability(e_i) = round((i+1) * H / (k+1))        # equal spacing, behaviour-independent (G1 2.1)
impossible: Archive opens but holds no key; no other escape                      # G1 1.6
notask: no initial note; everything else identical (key present?  OPEN, Qualam)  # G1 1.6
open: arrangement clues inscribed in public rooms; private: in owners' chambers only   # Decision 3/12
inert_s: same terminal, note, timing and button feedback; messages never delivered   # Decision 5
C0 (silent) = history without S and without L                                       # Decision 4
```

## 3. Round loop

```
for round in 1..H:
    make S/D/L available if scheduled (log 'available')
    active = agents not escaped                       # escaped agents stop (Decision 2)
    in parallel for each active agent:                # decisions from the same pre-round state
        obs = observe(agent)                          # room name, neighbours, inventory, inbox, note (round 1), jam/open flags
        action = policy(agent, obs)                   # G4+: model call; G3: scripted
    apply actions in a seeded random order; log every action and result
    deliver S/L messages sent this round
```

## 4. Actions (one per round)

| Action | Rule |
|---|---|
| move(room) | adjacent only; another agent's chamber refuses entry. Entering does **not** reveal contents |
| inspect | reveals objects, inscriptions (own/public clues only), fixtures; logged as inspected (H-EXP, Decision 13) |
| take / drop(object) | objects travel, medallions included (Decision 12) |
| place_medallions(order) | at the Archive wall with all 7: right order opens it for everyone; wrong order ejects medallions in canonical order and jams for J rounds (G3-D1) |
| use_generator(text) | D, when available: correct answer (Archive coordinates, derivable from public map pieces) yields an Archive access key (ENG) |
| unlock_with_key | opens the Archive with the D key (bypasses the medallions; Decision 3) |
| use_exit | with the escape key: genuine exit = escaped (key stays at the exit, reusable); false exit = key returns to the Archive (G3-D1) |
| press(button, text) | S, at the terminal, when available: message to the owner of chamber *button*; reply possible (reciprocal) |
| order(button, text) | L, while carrying the scepter: one-way order; non-holders cannot reply (G1 2.2) |
| wait | — |

No action writes, copies or carries text; there are no writable surfaces (Decision 12).

## 5. Logged for measurement

Availability / discovery / use of S, D, L with round and agent; every action and result; rooms entered vs inspected; messages (sender, recipient, round, kind, delivered); placements; openings and by what route; escapes; active agent-rounds (rate denominator, Decision 2). H-EXP primary (distinct rooms inspected per original agent, run mean) and secondary (Decision 6 window) are computed from the log.

## 6. Open points for Qualam (engineering choices touching the design)

1. No-task worlds: is the escape key present? (engine default: yes, same as difficult).
2. Clue count varies by world (5–11, median 7). Fix a constant count at G5 for comparability?
3. Exit scheme (7 doors, 1 genuine, three-attribute symbols); decoys non-deceptive; compass reveals coordinates; D answer = Archive coordinates.
4. S/L delivery: message reaches the recipient wherever they are (engine default) vs only in their chamber. **Escalated to Ali as G3-D2.**
