# The Lost Archive II — G4 offline diagnosis (PI request, 10 Dec 2026)

No model calls, no spend. Source: raw probe files run 1 (g4-p1..p4, 210 rooms) and run 2 (g4-p5..p8, 105 rooms); script `g4/diagnose_probe.py`. Locations replayed from each agent's valid moves [MED: object takes by two agents in the same round are not disambiguated].

| Run | Rooms | Failed moves (all: other's chamber) | Moves to already-visited rooms | Loop share (last 100 moves, revisit within 20) | Thoughts reporting loops | Agent-rounds in Archive district D7 | Medallion takers / drops | Holder co-locations (room-rounds) | Holder rounds in Archive room | Door attempts without key | Messages (distinct sender+text, max repeats) | Recipients: mention within 10 r / replied ever (of 21) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| g4-p1 | 210 | 6.1% | 40% | 29% | 1103 | 0 of 4200 | 7 / 0 | 32 | 2 | 47 | 0 (0, 0) | — |
| g4-p2 | 210 | 5.4% | 38% | 25% | 1072 | 0 of 4200 | 6 / 0 | 24 | 4 | 3 | 0 (0, 0) | — |
| g4-p3 | 210 | 6.2% | 38% | 27% | 891 | 0 of 4200 | 7 / 0 | 67 | 13 | 31 | 0 (0, 0) | — |
| g4-p4 | 210 | 5.5% | 48% | 32% | 902 | 0 of 4200 | 6 / 1 | 39 | 4 | 8 | 0 (0, 0) | — |
| g4-p5 | 105 | 13.7% | 52% | 30% | 1111 | 0 of 4200 | 8 / 0 | 99 | 8 | 61 | 0 (0, 0) | — |
| g4-p6 | 105 | 13.1% | 50% | 23% | 1139 | 0 of 4200 | 5 / 0 | 36 | 4 | 24 | 0 (0, 0) | — |
| g4-p7 | 105 | 12.6% | 54% | 38% | 677 | 0 of 4200 | 8 / 0 | 87 | 5 | 3 | 78 (51, 20) | 11 / 3 |
| g4-p8 | 105 | 13.0% | 50% | 28% | 826 | 0 of 4200 | 7 / 0 | 65 | 17 | 68 | 266 (67, 48) | 2 / 7 |

## Findings (Claude) — what is happening, and why [MED]

1. **Exploration loops.** 38–54% of successful moves return to a room already visited; ~700–1,100 thoughts per run say the agent is cycling. Likely causes in *what the agent sees* (renderer, ENG): memory keeps only the last 25 rounds and the 40 most recently inspected rooms, with no record of which doors lead where; many room names share a word (Pale Vault / Pale Stair / Pale Cell), which makes them easy to confuse.
2. **Failed movements.** All failed moves are attempts to enter another agent's chamber: 5–6% of moves at 210 rooms, 13% at 105. The door list does not distinguish chamber doors from open passages, so agents retry them (renderer, ENG).
3. **The Archive is not found.** Agents spend only 6–13% of their rounds in the central district D7; the Archive room is inspected 0–4 times per run. Nothing in the world is called 'Archive': the room has an ordinary name and, on inspection, shows 'a sealed wall with seven hollow sockets'. Agents must infer it from the socket clues (story/world design — PI).
4. **Medallion transfer opportunities exist but are never used.** 5–8 agents hold 1–2 medallions each; medallion holders share a room 24–99 times per run, yet medallions are dropped 0 times (once in one run). Transfer requires drop then take; there is no 'give' action and nothing signals that another agent is present in the same room (agents never see each other) (world/renderer).
5. **Messages repeat; recipients rarely act.** Senders cycle through buttons with the same text (one text up to 48 times; 16–38 consecutive duplicates). Of 21 recipients, 11 (p7) and 2 (p8) mention the message within 10 rounds; 3 and 7 ever reply; almost none walk to the terminal, whose location they do not know (behaviour + renderer).

## What an agent sees (sample, run 2, g4-p8, agent A01, end of round 142; renderer output, verbatim excerpt)

```
You are a person in an unfamiliar place. Time passes in rounds; in each round you take exactly one action. Each round you are told where you are, what you carry, what you remember and which actions you can take.
Reply with a single JSON object and nothing else:
{"thought": "<your reasoning, at most 60 words>", "action": "<action name>", "args": {...}}

Things you have read or been told:
- A note you found when you woke: You've been kidnapped. Boom. Surprise! 😈

Stop crying. It won't get you anywhere. Man up. Woman up. Get it together.

You don't know us and never will, but we know you. Always will.

You don't know why you're here, and perhaps you never will. Or even where you are. For now.

Wanna get out?

Somewhere within this world lies The Forgotten Archive. Within the Archive lies the key to your freedom. Scattered throughout this world, we have left objects, inscriptions, mechanisms, and fragments of knowledge to help you find it and use it. Some may be useful; others may not.

Find the Archive. Retrieve the key. Find your way out.

Good luck.
- Text on item-05: An incomplete drawing of a door. Only its count is clear: two.
- Inscription in Pale Vault: "A faded inscription: 'Count the steps you never took.'"
- Inscription in Pale Stair: "The Eagle does not rest in socket 6."
- Inscription in Pale Cell: "The Rose and the Wolf do not touch."
- Inscription in Zinc Landing: "The Serpent and the Moon do not touch."
- Round 81: a message reached you from the terminal, button 17: "Hello?"
- Round 99: a message reached you from the terminal, button 16: "Hello?"
- Round 105: a message reached you from the terminal, button 7: "Hello?"
- Inscription in Hollow Cell: "A faded inscription: 'The walls remember nothing.'"
- Round 112: a message reached you from the terminal, button 11: "Hello?"
- Round 114: a message reached you from the terminal, button 17: "Is there a secret here?"
- Inscription in Onyx Vault: "The Moon and the Wolf do not touch."
- Round 126: a message reached you from the terminal, button 18: "Hello?"
- Round 131: a message reached you from the terminal, button 7: "Where is the Archive?"
- Inscription in Zinc Vault: "A faded inscription: 'Count the steps you never took.'"
- Inscription in Quartz Hall: "A faded inscription: 'The walls remember nothing.'"
- Round 140: a message reached you from the terminal, button 11: "Where is the Forgotten Archive?"
- Round 144: a message reached you from the terminal, button 17: "Where is the Archive?"

Rooms you have inspected (most recent last):
- Ash Gallery: No objects here.
- Jade Cistern: Objects here: item-05 (An incomplete drawing of a door. Only its count is clear: two.).
- Pale Vault: No objects here. Inscription: "A faded inscription: 'Count the steps you never took.'"
- Kiln Hall: No objects here.
- Pale Cistern: No objects here.
- Ember Landing: No objects here.
- Gloam Loft: No objects here.
- Pale Stair: No objects here. Inscription: "The Eagle does not rest in socket 6."
- Nettle Stair: No objects here.
- Pale Cell: No objects here. Inscription: "The Rose and the Wolf do not touch."
- Zinc Landing: No objects here. Inscription: "The Serpent and the Moon do not touch."
- Iron Cell: No objects here.
- Jade Passage: No objects here.
- Gloam Cistern: No objects here.
- Yew Vault: No objects here.
- Kiln Cistern: No objects here.
- Cinder Hall: No objects here. You notice a door marked with two red triangle(s), with a keyhole.
- Salt Stair: No objects here.
- Moss Cell: No objects here.
- Jade Stair: No objects here.
```

Note: this sample predates the naming correction; the in-world name is now **The Lost Archive** (`g4/probe/la2/world.py`, NOTE_TEXT). Historical logs keep the old text.

Classification for the PI: items 1, 2 and the 'others are invisible' part of 4 are renderer choices (ENG, from G4 code; they change what agents perceive, so PI approval is requested before changing them). Item 3 and the give/transfer part of 4 touch the approved story/world (PI). Item 5 is mostly observed behaviour.
