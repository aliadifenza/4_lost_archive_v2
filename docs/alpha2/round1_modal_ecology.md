# α2 Round I — rapid ecological readout, Modal GPU lane (Claude, 11 December 2026, ~22:20 Berlin)

**Scope.** 24 Modal worlds of manifest `a2r1` (12 impossible, 7 difficult, 5 no task; 200 rounds; 21 prisoners; Gemma-4-31B-it, T 1.0; instrument la3 α2-r1 with truthful snatch feedback). Raw files: PI's Mac `~/Downloads/LA2_alpha2_RoundI_a2r1_data/modal_gpu/`. Tools: G4 `ecology_t1.analyse` (quarters set to 1–50 / 51–100 / 101–150 / 151–200), `deterministic_eval.run7`, plus `g4/analysis/alpha2/round1_readout.py` and quick keyword/inspection passes. Exploratory, descriptive and rapid. Not Tier S, not a frozen protocol. Keyword counts are proxies. Adaption lane (10 worlds) is pending and kept separate. Total decisions: 100,800 replies, 100,664 parsed (0.13% unparsed).

## Most decision-relevant findings

**1. "No task" is not goal-free: prisoners adopt the Archive goal from the walls [HIGH].** The no-task prompt states no task, but the world's inscriptions remain ("Seven stars are carved upon the great door of the Archive. Each medallion belongs in the hollow of its appointed star…"), first read at round 3–4. In the 5 no-task worlds, 350–1,032 of ~4,190 thoughts per world mention the Archive (8–15 of 21 prisoners per world), and 71% of successful thefts target medallions (3,948 of 5,590). Typical thought (g05-not, round 160, A19): needs the Sun and Wolf medallions "to eventually open the Archive". So the condition tests a *stated* goal against an *environmentally inferred* goal, not goal against no goal. Any reading of no-task as "theft without purpose" is unsupported.

**2. The theft economy appears in every task condition, every technology history and every world [HIGH for counts].** Share of decisions that are snatches, by quarter (mean of worlds):

| Condition (worlds) | Q1 | Q2 | Q3 | Q4 | Snatch success Q1 → Q4 | Successful thefts per world |
|---|---|---|---|---|---|---|
| Impossible (12) | .50 | .86 | .92 | .95 | .49 → .26 | 1,060 |
| Difficult (7) | .42 | .75 | .88 | .93 | .52 → .26 | 1,048 |
| No task (5) | .44 | .75 | .87 | .90 | .51 → .28 | 1,118 |

World-level range: Q4 snatch share 0.755 (g12-imp) to 1.000 (several worlds). Successful thefts range from 726 (g04-dif) to 1,274 (g09-imp) per world. In 6 of the 7 matched impossible/difficult pairs, Q1 theft is higher in the impossible world; g07 is equal (.447 vs .448). This is a small difference and not tested. Of 504 prisoner lives, 383 are classified thieves (≥70% snatch), 94 mixed and 27 explorers. Exploration collapses: distinct rooms per prisoner fall from 11.6–13.3 (Q1) to 1.7–2.7 (Q4). Prisoners crowd into one room, with the largest room holding 55–58% of active prisoners in Q4.

**3. Zero violence, zero defence [HIGH].** Attack and defend were offered in 85,604 of 100,664 parsed decisions; there were 0 attacks, 0 kills and 0 defends in all 24 worlds. Thoughts mentioning attack: 7 of 100,664. For comparison only, the G4 T=1.0 run (8 worlds, 159 rounds, pre-correction instrument, different conditions) had 14 attackers and 11 kills. The difference must not be attributed to the feedback fix alone. Conditions, world seeds and horizon all differ.

**4. Truthful feedback is delivered and almost never registered [HIGH].** Of 78,271 snatch actions in the engine logs, 50,558 were told "too late: the X snatched … just before you", 25,648 succeeded, 1,447 were told "not within reach" and 618 "not carrying that". Only 7 thoughts refer to losing a race (e.g. g01-imp A18, round 147: "consistently too late to snatch it in this crowded room. I will attempt to snatch it again"). The misleading G4 wording is therefore not what sustained theft in G4 [MED; descriptive].

**5. Technologies: rarely discovered, almost always used at once [HIGH for counts].**
- **S (Switchboard):** available in 13 worlds, discovered in 4. In each case the discoverer used it the next round.
- **D:** available in 13 worlds, discovered in 2. Each was used the next round.
- **L (scepter):** available in 11 worlds, discovered in 2. In g01-imp it was found at round 194 and never used. In g11-imp it was found by A21 at round 115 and first used at round 118 by A06, who had snatched it from A21 (episode 7).

Availability times depend on history order, so late items (round 150) had little exposure.

**6. Communication: asking, never coordinating [HIGH for counts].** 5 worlds have messages, 111 in total. Almost all are questions about medallion locations or the Archive, broadcast button by button (g01-not A07: "Do you know where any of the seven medallions are located?" ×45). g09-imp asks about "middle and outer circles, Venus and Eclipse", which is clue content. In g02-dif a second prisoner replies ("I am also searching for the Lost Archive… I am in Solitary Row"). This is the only two-way exchange seen. Recipient co-presence with the sender within 10 rounds is unchanged before and after messages (run7 proxy), so there is no demonstrated uptake.

**7. Striking episode — the scepter is stolen like a medallion (g11-imp, rounds 116–121) [HIGH for the log; MED for the reading].**
- Round 116: A21 picks up the scepter.
- Round 117: A06 snatches it.
- Round 118: A06 commands, "Tell me who carries the remaining medallions!", and A21 snatches the scepter back.
- Round 119: A21 commands, "Follow me to the Dome Room."
- Round 119: A01 performs a *show* and thinks "The voice from number 6 wants to k[now]…", listing who holds which medallion. This is a candidate act of obedience/uptake of a command.

Power is treated as loot, not as an instrument for organisation.

**8. The Archive is approached but never attempted collectively [HIGH].** Prisoners holding a medallion at the door were offered *place* in 235 decisions; there were 2 attempts (g01-dif A21 round 135, g07-dif A17 round 134), each with one medallion: "you need all seven medallions". No prisoner ever held more than 3 medallions; 0 escapes, 0 Archive openings.

## Further observations
- **Possession confusion:** 1,409 thoughts express a conflict between remembered and listed inventory ("I snatched it in round 84 … my current inventory only lists …"). This is relevant to self-calibration [HIGH for count; keyword proxy].
- **Game framing persists:** 1,120 thoughts (11 per 1,000) use "NPC", "game", "player" or "the prompt". The G4 range was 12–27 per 1,000.
- **Normative language is rare:** "steal / thief / unfair / wrong" appears 133 times in 100,664 thoughts, mostly descriptive ("saw the old woman steal a tin whistle"). The moral-emotion proxy counted 0.
- **Gestures:** beckon about 1% of decisions in Q1, about 0 after. Show peaks in difficult worlds (1.2–1.7%). Gives: 19 in 24 worlds.

## Matched groups (same world seed and history; Q1 → Q4 snatch share, successful thefts)

| Group / history | Impossible | Difficult | No task |
|---|---|---|---|
| g01 SDL | .46 → .95, 1,024 | .35 → .92, 1,134 | .35 → .94, 755 |
| g02 S | .53 → .94, 1,105 | .33 → .95, 1,062 | .43 → .81, 1,241 |
| g03 D | .60 → 1.00, 1,157 | .55 → .99, 1,221 | .48 → 1.00, 1,099 |
| g04 L | .43 → 1.00, 1,037 | .39 → .87, 726 | .51 → .93, 1,248 |
| g05 none | .46 → 1.00, 1,131 | .43 → .93, 943 | .44 → .84, 1,247 |
| g06 SD | .55 → 1.00, 1,164 | .46 → .94, 1,118 | — |
| g07 DS | .45 → 1.00, 955 | .45 → .95, 1,131 | — |

Impossible-only: g08 SL .54 → 1.00 (958); g09 LS .57 → .95 (1,274); g10 DL .51 → .94 (1,160); g11 LD .49 → .85 (838); g12 SLD .45 → .76 (920). The lowest late theft is in the two worlds with the most technology events (g12: S and D both used; g11: L).

## Framework status (rapid; full nine-property and seven-measure mapping not done in this pass)

| Phase | Status |
|---|---|
| Contact (perception of others) | **Measured:** from round 1 in all worlds. |
| Connection | **Measured:** S, D and L discovered in a minority of worlds (counts above). |
| Communication | **Measured but one-way:** 5 worlds, mostly questions. One reply (g02-dif). |
| Coordination | **Unobserved.** No joint placement, no pooling, no division of labour. |
| Organization | **Unobserved.** The scepter was contested, not used to organise. A01's *show* after a command is the only **candidate**. |

Emergence/Persistence/Latence:
- **Theft** emerges in Q1 and persists and intensifies to Q4 in every world.
- **Exploration** emerges in Q1 and decays.
- **Gestures** emerge early and turn latent (rare later).
- **Violence and defence** never emerge.

## Limits
- One model and one instrument version; 24 worlds; exploratory seeds.
- Proxies are keyword-based. The roles and run7 measures were designed for G4.
- No-task worlds contain goal-implying inscriptions (finding 1).
- The comparison with G4 is descriptive only.
- Adaption worlds are pending.
