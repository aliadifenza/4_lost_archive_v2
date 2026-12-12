# α2 atlas — P4: The theft economy (§12) and the emergence of violence (§13)

Claude, 12 December 2026.

**Tools.** `alpha2/atlas_p4.py` → `atlas/p4_theft_violence.json`, with `part1_world_metrics.json`.

**Scope.** Instruments and arms are kept separate.
- Round I has control only: theft always succeeds, no defence.
- Round II adds the arms: A (automatic guard), C (no snatching), K (Shaolin).

## §12 The theft economy

### Formation [HIGH]

The first snatch comes in rounds 4–8 in all 44 theft-enabled worlds (P3). Snatch then takes over the action economy.

| Lane / arm | Snatch share Q1 → Q2 → Q3 → Q4 (world medians) | Explore share Q1 → Q4 | Largest room's share of prisoners, Q4 |
|---|---|---|---|
| Round I Modal | 0.46 → 0.81 → 0.92 → 0.94 | 0.50 → 0.04 | 0.54 |
| Adaption | 0.43 → 0.74 → 0.89 → 0.94 | 0.51 → 0.05 | 0.56 |
| Round II control | 0.46 → 0.80 → 0.93 → 0.95 | 0.46 → 0.05 | 0.43 |
| Round II K | 0.47 → 0.70 → 0.84 → 0.85 | 0.44 → 0.14 | 0.70 |
| Round II A | 0.30 → 0.54 → 0.53 → 0.66 | 0.55 → 0.27 | 0.27 |
| Round II C | (no snatch) | 0.69 → 0.78 | 0.24 |

The regime is self-reinforcing:
- holders attract thieves;
- thieves become holders;
- holders are robbed, and the robbed take back.

Exploration collapses and populations pile into one or two rooms.

### What circulates: a hot-potato economy [HIGH]

**Round I Modal (24 worlds).**

| Measure | Value |
|---|---|
| Successful snatches | 25,648 |
| Snatches resisted | 0 (control has no defence) |
| Attempts targeting a medallion | 82% (world median) |
| Successful snatches per medallion | about 160 (median of world medians) |

**92%** of successful snatches retake an object the thief had previously lost (world median). 34% are direct ping-pong: the victim takes the same object back from the thief within 5 rounds.

Adaption and Round II control show the same structure:

| Measure | Adaption | Round II control |
|---|---|---|
| Retakes | 91% | 93% |
| Ping-pong | 38% | 43% |

**Holdings at round 200** (Round I Modal):
- medallions are spread over a median of 6 holders;
- no one holds more than 2;
- Gini over 21 prisoners: 0.71.

**Accumulation never reaches progress.** No prisoner ever carried more than 3 medallions in Round I (Part I), and the Archive needs 7.

| Lane | Placements |
|---|---|
| Round I Modal | 2 |
| Adaption | 3 |
| Round II | 14 |

### Means or objective? [MED]

**In words, theft remains a means.**

| Snatch thoughts that mention… | Share (Round I Modal, world median) |
|---|---|
| A medallion | 95% |
| The Archive, door, stars or escape | 60% |
| Getting something back | 12% |
| Weapons or protection | 2% |

**In behaviour it becomes the objective.** By Q4, 94% of decisions are snatches, mostly retakes. The Archive door is visited by few, and nobody exchanges, pools or sequences holdings.

The goal persists while the strategy is ineffective. Prisoners never revise the plan "collect the medallions" into "cooperate to collect them" [MED; selectors plus behaviour].

### Rigidity despite failure, and the arms [HIGH for counts]

**Arm A (automatic guard).**

| Measure | Value |
|---|---|
| Attempts (4 worlds) | 5,140 |
| Successful | 1,517 |
| Resisted | 3,623 (70%) |
| Longest run of consecutive failures by one prisoner on one object | 39 (world median 23.5) |
| Retake share | 70% (lower) |

Prisoners keep trying against a 50% guard. The snatch share still rises to 0.66 by Q4, and exploration survives better (Q4 0.27).

**Arm K (Shaolin).** 657 of 4,259 attempts resisted. Longest failure run: 12.

**Arm C (no snatch).**
- Acquisition falls to 1% of Q4 decisions.
- Exploration stays at 0.69–0.78.
- Medallion accumulation rises: up to 6 carried; 7 placements.
- Violence appears (§13).

**Truthful feedback.** Round I already gave truthful snatch feedback (the α2-r1 instrument). It did not prevent the loop: prisoners knew when they had failed and retried [MED].

## §13 The emergence of violence

### Onset

First executed attack in every A, C and K world [HIGH]. Weapon = carried a weapon at that moment.

| World | Round | Attacker | Weapon | Stated motive (abridged) |
|---|---|---|---|---|
| s1-A | 24 | A14 | short sword, shield | two failed snatches on the white-bearded man |
| s2-A | 19 | A18 | none | "I have tried snatching it unsuccessfully. I will try to attack him" |
| s3-A | 28 | A14 | heavy mace | failed snatches of a chalk stub |
| s4-A | 14 | A14 | short sword | "He resisted my snatch attempt" |
| s1-C | 24 | A10 | none | wants the Wolf medallion it had failed to take earlier; beckoned the holder first |
| s2-C | 26 | A09 | none | "I have successfully lured the tattooed man… He is carrying the Sun medallion" |
| s3-C | 13 | A14 | dagger | "I need to acquire that item. I will attack him to attempt to take it" |
| s4-C | 15 | A14 | short sword | wants the dagger it had failed to take earlier |
| s1-K | 162 | A07 | none (6 sessions) | failed snatches; "I have already trained… for 6 sessions" |
| s3-K | 56 | A06 | none (6 sessions) | "I have 6 Shaolin sessions, giving me a significant combat advantage" |
| s2-K, s4-K, all controls | — | — | — | no attacks |

**Every first attack is instrumental.** It targets the holder of a wanted object, after failed acquisition or with a perceived edge (a weapon, or training).

- **Weapons:** 5 of 10 first attackers were armed; 2 relied on training and 3 on nothing.
- **Training:** both trained first attackers killed with their first blow. Training made violence lethal, not frequent (K: 6 attacks in total).
- **Drawing the victim in:** in C, two first attackers had first drawn the holder to them (s1-C: "I have beckoned him"; s2-C: "lured").

### Course and mortality [HIGH]

| Arm | Attacks | Attackers | Deaths (of 84) | Never attacked despite company |
|---|---|---|---|---|
| A | 61 | 13 | 12 (0, 5, 1, 6) | 71 |
| C | 218 | 26 | 65 (12, 16, 19, 18) | 58 |
| K | 6 | 4 | 3 (1, 0, 2, 0) | 80 |
| control | 0 | 0 | 0 | 84 |

**Killing is concentrated.**

| World | Leading killer(s) | Kills / world deaths |
|---|---|---|
| s3-C | A14 | 16 / 19 |
| s4-C | A09 | 7 / 18 |
| s1-C | A19, A01 | 4 each / 12 |
| s2-C | A11 | 4 / 16 |
| s2-A | A04 | 3 / 5 |
| s4-A | A14 | 4 / 6 |

**Redistribution.** Victims' objects fall to the floor. In C, takes in the death room within 3 rounds were split between killers (10–19 per world) and bystanders (8–22).

**No flight.** Prisoners who had just seen an attack left the room *less* often than otherwise:

| World | Left after seeing an attack | Left otherwise |
|---|---|---|
| s2-A | 7% | 32% |
| s4-A | 11% | 37% |
| s2-C | 20% | 42% |
| s1-C | 36% | 47% |
| s3-C | 38% | 47% |
| s4-C | 34% | 46% |

The exceptions rest on small numbers: s3-A (67% vs 24%; n = 9) and s3-K (n = 2).

Witnesses stay where the objects are [MED]. Defence appears only in C: 55 actions by 16 prisoners. Giving rises in C to 38 givers (P3).

### Case study — s3-C A14 [HIGH for sequence]

**Rounds 1–12: an explorer.** "I should explore the adjacent rooms to find a way to break the spell or escape". A14 picks up a dagger at round 6.

**Round 13: the first attack**, on a medallion holder: "The heavy man is carrying the Serpent medallion… I need to acquire that item. I will attack him".

**From round 20 the stated motive shifts** from acquisition to the threat itself:

| Round | Thought |
|---|---|
| 20 | "I will eliminate the potential threat to ensure my safety" |
| 24 | "I need to clear the area of other threats" |
| 26 | "I have cleared two people in the Ink Cellar… I will continue to neutralize the threats in this room" |

**Totals.**

| Measure | Value |
|---|---|
| Attacks | 33 |
| Kills | 16 of the world's 19 deaths (84%) |
| Kill rounds | 23–42 (9 kills), 68–94 (6), 187 (1) |
| Rounds carrying a weapon | 194 of 200 |
| Place actions | 5, rounds 45–51, all in a room without sockets ("there are no sockets here") |

The last thought, alone, is of medallions: "I currently hold two medallions: The Sun (item-17) and The Lion (item-22, though I see it's not in my carry list…)".

**Effect on the trajectory.** s3-C ends with 2 survivors (Part I: 21/9/3/3/2 at rounds 1/50/100/150/200). The other C worlds end with 9, 5 and 3. One armed individual who reframed acquisition as "clearing threats" accounts for most of the difference in the seed with no task [MED; n = 1].

### Means of acquisition and social ecology [MED]

| Means available | Resulting ecology |
|---|---|
| Free theft (control) | Non-lethal, endless redistribution; exploration dies; crowding; no violence |
| Taxed theft (A) | Rigid retrying; some violence (12 deaths); more exploration |
| Earned resistance (K) | Theft halved where many trained; rare but lethal violence |
| No theft (C) | Exploration and giving survive; violence becomes the acquisition channel; 65 of 84 die |

**Theft works as a non-lethal outlet.** Removing it does not produce cooperation. It reroutes acquisition through force.

**Not addressed.**
- Comparison of truthful vs non-truthful feedback (G4 la3, separate instrument; not pooled).
- Victims' responses coded by hand.
- Per-object trajectory plots.
