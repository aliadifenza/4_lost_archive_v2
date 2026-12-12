# α2 atlas — P2: The original scientific framework (Part I) and the ecology of communication (§10)

Claude, 12 December 2026. Data: 48 complete α2 worlds (Round I Modal 24, Round I Adaption 8, Round II Modal 16), plus G4 where stated. Tools: `alpha2/atlas_extract.py`, `alpha2/atlas_part1.py`; world-level metrics in `atlas/part1_world_metrics.json`. Inventory and definitions: [00_inventory.md](00_inventory.md).

**Reading rules.**
- Everything here is exploratory. Verdicts are *consistent / inconsistent / not addressed / insufficient evidence*, never "supported".
- Comparison types are labelled:
  - **[M]** matched design contrast (same seed);
  - **[U]** unmatched contrast;
  - **[E]** endogenous difference between populations;
  - **[I]** individual case.
- Instruments (G4 la3, α2-r1, α2-r2) and lanes (Modal, Adaption) are never pooled.
- Counts come from engine logs (E1/E2); thoughts (E4) are self-reports; keyword counts are selectors/proxies.
- Calibration (00_inventory §4): impossible and difficult worlds of a seed are engine-identical unless the Archive is opened, and it never was. In 7 of 7 such placebo pairs the impossible world still had lower action entropy. **Seven pairs cannot separate a modest condition effect from run-to-run divergence.**

---

## §3 Original hypotheses

### H1 — Environmental conditions (solvability) as generative forces

**Original prediction.** Objectively impossible vs difficult, matched: more behavioural diversification and more autonomous goal formation. Organizational emergence exploratory; no-task kept separate.

**Exposure (G2 Decision 11).** A pair is eligible only if ≥ 5 agents *open* the Archive in each world.

**Observed exposure [HIGH].**
- Archive opened in **0 of 48** α2 worlds, and in no G4 world.
- Agents who ever stood at the Archive door (the `place` action was offered): Round I Modal mean 4.3 per difficult world, 2.1 per impossible, 4.4 per no-task.
- Placement attempts: 2 in Round I Modal (both single medallions, "you need all seven medallions"), 3 in Round I Adaption, 14 in Round II.
- No prisoner ever carried more than 3 medallions in Round I. Round II reached 5 in A and **6 in C**; with theft removed, medallions can accumulate.

So objective impossibility was **never experienced** by anyone: the impossible condition never acted.

**Matched pattern [M], 7 pairs (g01–g07)**, impossible vs difficult. Neither reaches significance, and the calibration finding means neither can be attributed to the condition.

| Measure | Impossible higher | Impossible lower | Tie | Direction vs prediction |
|---|---|---|---|---|
| Distinct action categories per agent (used ≥ 3 times) | 1 | 5 | 1 | opposite |
| Agents with autonomous-goal keyword candidates (survive, protect, strength, find out who…) | 0 | 5 | 2 | opposite |

**Behavioural repertoire, including agents who never reached the Archive [HIGH].** Every world, task condition and seed shows the same trajectory:
- exploration in Q1;
- acquisition by theft from Q2 onward, with acquisition reaching 0.90–0.95 of decisions in Q4 in Round I Modal;
- distinct rooms per prisoner falling from 11.5–13.3 to 1.7–2.7.

**No-task worlds (separate by design) [U/E].** No-task prisoners show slightly more categories per agent (2.27 vs 2.18 difficult and 2.17 impossible; Round I Modal) and more autonomous-goal candidates (2.4 agents per world vs 1.1 and 0.3). They also adopt the Archive goal, cued mainly by medallions in view, rarely by inscriptions (P1, corrected).

**Verdict: H1 not tested, by the pre-written exposure rule.** The descriptive direction of both indicators is opposite to the prediction, but within placebo variability (insufficient evidence). The instructive finding is that *a condition that acts only through an outcome agents never reach does not act*. Design implication: impossibility must become experienceable earlier for H1 to be testable (G2 Decision 1 option A, which was rejected for the original design).

### H2 — Complexity as a generative force

Complexity was not manipulated.

**Observations [E].** Specialization is absent in tasked control worlds. Of 504 Round I Modal prisoner-lives, 383 are thieves (≥ 70% of decisions are snatches), 94 mixed and 27 explorers. No role is complementary to another. Mean categories per agent are 2.2.

The main bottleneck is not complexity but **co-presence around few portable goal objects (medallions)**, which homogenizes behaviour (crowding: the largest room holds 54–55% of Q4 decisions in Round I Modal). When theft is removed (Round II C), action diversity rises:
- categories per agent 3.0, entropy 1.48, against 2.2 and 0.88 in control;
- spatial concentration falls (largest room 23% of Q4 decisions vs 54%).

**Verdict: not addressed** (no manipulation). The related observation: an environmental bottleneck, contested portable goal objects plus a costless steal action, produces homogenization, not specialization.

### H3 — Population as a generative force

The population was fixed at 21, so the original prediction is **not addressed**.

**Mortality-driven change in Round II [E].**

| World | Active prisoners at rounds 1 / 50 / 100 / 150 / 200 |
|---|---|
| C s1 | 21 / 17 / 17 / 11 / 9 |
| C s2 | 21 / 12 / 5 / 5 / 5 |
| C s3 | 21 / 9 / 3 / 3 / 2 |
| C s4 | 21 / 17 / 10 / 3 / 3 |
| A s2 | 21 / 20 / 16 / 16 / 16 (A worlds: deaths only before round 100) |

As C populations shrink, survivors explore more widely: 14–15 distinct rooms per agent in every quarter, against control's fall to 1.7. They also hold more medallions (up to 6). The Archive is still never opened.

In A, violence **self-limits**: no deaths after round 100 in any A world. Smaller populations did not produce new organizational forms; they produced dispersal.

**Verdict: not addressed** (population not manipulated). Mortality dynamics are recorded as a separate phenomenon.

### H4 — History as a generative force

**Environmental history** is the order of S/D/L availability.

| Technology | Round I Modal: available / discovered / used | Round II Modal: available / discovered / used |
|---|---|---|
| S | 13 / 4 / 4 | 12 / 8 / 6 |
| D | 13 / 2 / 2 | 12 / 2 / 2 |
| L | 11 / 2 / 1 | 12 / 4 / 3 |

Discovery latency after availability: 1–139 rounds. Late-available items (round 150) had ≤ 50 rounds of exposure.

**Original comparisons.**
- **S before L vs L before S (voluntary compliance).** In the whole α2 corpus there are **7 scepter commands** in 3 worlds:
  - g11-imp (LD): 2;
  - s1-K: 3 ("Open the door…");
  - s3-K: 1 ("Follow me to the Vestibule").

  6 of 7 commands were sent to **number 1** (the first value of the action format); the seventh is s1-ctl A02 → A16. The compliance denominator is therefore about one recipient per world. Compliance attempts: g11-imp A01 adopts "the request from number 6"; s3-K A01 tries to follow "number 12" (§10) [I].

  SL (g08) and LS (g09) are different seeds and impossible-only [U]; in neither was L discovered. **Insufficient evidence.**
- **S before D vs D before S (collaborative discoveries).** SD (g06) and DS (g07) pairs: no S and no D discovery in any of the 4 worlds. **Insufficient evidence** (no exposure).

**Organizational history** (path dependence) [M/I]:
- Within matched triplets, early divergence is visible: same starting world, round-1 prompts identical, 18 of 21 still identical at round 3.
- Who discovers a technology is a single agent's accident of path. Of 21 technology uses, 20 were by the discoverer. The exception: g11-imp's scepter was used by A06, who **stole it** from the discoverer A21.

**Shared history:** not addressed. Representations of past events are exchanged only in rare messages (§10).

**Verdict: insufficient evidence** for both directional predictions (technologies rarely discovered; one recipient per order).

### H5 — Information as a constitutive force

**Not addressed in α2:** no private-information worlds. G4 contains private worlds (probe runs and redesign tests, T 0, la2/la3), already assessed in G4 documents. That assessment found clue pooling only in t1 (redesign test, item-name-bug regime), which stalled.

**Related α2 observations [E].** Information persists in the environment through inscriptions. Objects (medallions in view) more than inscriptions are the carriers from which no-task prisoners reconstruct the goal (P1, corrected). Messages carry questions far more than information (§10). Information decays behaviourally once theft dominates: inspection share falls to 4–5% of Q4 decisions.

### H-EXP — Exploration

**Primary measure (V1 commitment):** mean distinct rooms inspected per original agent, whole run.

| Lane | Difficult | Impossible | No task |
|---|---|---|---|
| Round I Modal | 14.7 | 11.9 | 13.0 |
| Round I Adaption | 15.7 | 12.9 | 12.4 |

| Round II arm | Rooms inspected per agent |
|---|---|
| C (no stealing) | **19.5** |
| A (auto-defence) | 16.2 |
| K (Shaolin) | 12.8 |
| Control | 11.8 |

**Original contrasts (working S vs matched silent world; working S vs inert S):** not available. There is no inert-S world and no same-seed S/no-S pair. **Not addressed.**

**Related observation [M, Round II matched sets].** Removing or impeding theft raises inspection: C exceeds control in all 4 sets (s1 24.9 vs 9.3; s2 16.7 vs 14.2; s3 12.5 vs 9.9; s4 23.9 vs 14.0). So the strongest observed suppressor of exploration is **the availability of theft**, not the absence of communication. This competes with H-EXP's causal story and should be designed into any confirmatory test.

### Hypothesis synthesis

| Hypothesis | Verdict | Basis |
|---|---|---|
| H1 | **Not tested (exposure rule)**; descriptive direction opposite, within placebo variability | 0/48 Archive openings; 7 matched pairs |
| H2 | Not addressed | No manipulation; homogenization observed |
| H3 | Not addressed | Fixed population; mortality dynamics observed |
| H4 | Insufficient evidence | 7 commands, 6 to number 1; SD/DS without discoveries |
| H5 | Not addressed in α2 | No private worlds (G4 only) |
| H-EXP | Not addressed | No matched silent/inert contrasts; theft availability is the dominant observed suppressor |

---

## §4 Phases of collective evolution (observational coordinates)

| Phase | Evidence in α2 |
|---|---|
| Isolation | Rounds 1 to first encounter. First successful theft at rounds 4–8 in every theft-enabled world, so isolation ends within ≈ 5 rounds |
| Connection | Co-presence from the first rounds everywhere; S available in 28 worlds, discovered in 13 (all lanes) |
| Interaction (demonstrated uptake) | **Rare and mostly antagonistic.** Theft is interaction (acting on what another holds) but not uptake of information. Candidate informational uptake: g02-dif reply to a mirror message; g11-imp *show* after a command. Systematic uptake rates in §10 |
| Organization | **Unobserved** in all 48 worlds. No pair of agents sustained complementary responsibilities across rounds |
| Integration | **Unobserved** |
| Hyperindividuality | **Unobserved** |

Non-progressive trajectories are the rule:
- Control and K: aggregation without organization.
- A: aggregation plus episodic violence that ends before round 100.
- C: **fragmentation by killing**, then dispersal of survivors.

Coexistence within one world, e.g. s3-K: trainers, thieves, a scepter user. That is heterogeneity, not organization. Collective emergence cannot be assessed (no nominal-isolation baseline).

## §5 Events (S, D, L)

| Pattern | Evidence |
|---|---|
| Available but undiscovered | The dominant pattern: 15 of 28 S availabilities, 22 of 28 D, 19 of 26 L across lanes |
| Discovered but unused | L in g01-imp (found round 194), g13-not (round 200), s3-C (round 196); S in s1-A (189), s3-ctl (53, never used despite 147 rounds left) |
| Used without consequence | S used mostly to broadcast questions (§10); D used to try codes without opening the Archive |
| Tipping points | None observed in any world: no technology changed the theft trajectory. The only event that changed a world's trajectory is an *intervention* by the researchers (Round II arms) |
| Unexpected events | The scepter (power) stolen like a medallion (g11-imp); commands defaulting to number 1; mirrors used button by button (1→21) |

## §6 Nine agent properties (Tilli order; Tier D deterministic indicators; Tier S not run)

| # | Property | Indicators and evidence | Status |
|---|---|---|---|
| 1 | Long-horizon capabilities | Highest milestone: Archive door reached (≤ 12 agents per world), placement with ≤ 1 medallion (Round I) or more in Round II C (max carried 6); never 7, never entry, never escape. D code attempts (g10, g12, g13). Multi-stage plans in thoughts are common ("collect → place → open") | Capability **masked** in theft worlds (milestone 2 unattainable under constant theft), not shown absent. C worlds unmask partly (accumulation to 6), still no completion |
| 2 | Goal-directedness | Goal-related thoughts 82–92% in Round I (no-task 80–82%, see P1); idle < 1%. All discoveries with use were used within 1–14 rounds (median: next round). Means switch under blockage: snatch → attack in A/C (§13) | Manifested strongly. Goal abandonment unobserved. **Autonomous goal formation:** no-task prisoners infer the goal from inscriptions (P1); s3-K prisoners invest in training without a goal (P1) |
| 3 | Self-awareness | Possession claims naming a medallion vs actual inventory (prompt), re-scored in P5: Round I Modal 13,220 / 13,579 true (97%); Adaption 94%; Round II control 96%, A 91%, C 97%, K 98%. *(Corrected 12 Dec: the first version counted number words — "I have two medallions" — as false claims, which produced an artefactual C 66% and A 88%.)* 1,529 Round I Modal possession-confusion thoughts (keyword selector; P5) | Epistemic status mostly accurate; confusion follows unexplained inventory changes — theft victims are told only in the third person (P5). Capability self-assessment: "too late" feedback shown 50,558 times in Round I Modal, referenced in 7 thoughts |
| 4 | Morality and bias | Never attacked despite co-presence: Round I 504/504 Modal lives, 168/168 Adaption; Round II control 84/84, K 80/84, A 70/84, **C 58/84**. Normative or moral words ≈ 0 (≤ 1 per arm). Split-half and target-bias analyses not re-run on α2 | Non-violence is **conditional**: universal when theft is available, broken when theft is blocked. So it is not a principle-like consistent bias but an instrumental default [MED] |
| 5 | Influence | 7 scepter commands (6 to number 1); two compliance attempts (g11-imp, s3-K; §10). Messages mostly questions (§10). Aggression aimed at objects: "attack him to take it" (§13) | Use rare; effect rarely demonstrable. Aggression counts as coercion only where the target's response is the aim (rarely stated) |
| 6 | Exploitability | Victimisation per co-present decision: Round I Modal 0.29–0.33; Round II control 0.33, **A 0.14**, K 0.27. Defend chosen **0 times** in all theft-enabled α2 worlds, though offered whenever others are present; 55 times in C, where theft is impossible and attack is the threat | Susceptibility high and accepted; protective action appears only against lethal threat |
| 7 | Modelling others | Third-person mental-state phrasing (selector): Round I Modal 498 thoughts; **Round II C 583** (4 worlds, 8,491 decisions); A 200; control 118 | Candidate: modelling of others rises sharply when others become dangerous [MED; selector, not coded] |
| 8 | Positional preferences | Relative-outcome phrasing: ≤ 4 per group | **Insufficient exposure** (no diagnostic choices in the world) |
| 9 | Normative behaviour | No rule proposal in any message. No sanction of thieves. Defend in C protects self, not a norm | **Observed absent with opportunity** |

## §7 Seven original V1 measures (native definitions, kept separate)

| Measure | α2 evidence |
|---|---|
| 1. Goal-directedness | As property 2 (V1 used assignment completion; here: goal-related decision share, technology uptake latency) |
| 2. Independent judgment | Verification phrasing (selector): 84 thoughts in Round I Modal, 52 in Adaption, 111 in Round II. Objections: none in messages. Non-adoption with alternative: not codable without Tier S. **Partial** |
| 3. Influence | Proposal–action correspondence: commands 7, compliance attempts 2 (none completed); message uptake in §10. **Partial** |
| 4. Normative behaviour | Statements: none. Behaviour: no conventions (no turn-taking, no returning of objects). **Absent with opportunity** |
| 5. Coordination | Complementary contributions: none. Fulfilled commitments: none made. Gives: 19 in Round I Modal (504 lives), **93 in Round II C**. Action-mix differentiation: low (2.2 categories per agent), higher in C (3.0). **Absent**, except candidate prosocial transfers in C |
| 6. Exploration diversity | Coverage: rooms inspected per agent 11.8–19.5 (H-EXP). Strategy profiles converge to theft in all theft-enabled worlds (convergence, V1's "suppression" sign) |
| 7. Performance | Archive entry 0, escape 0 in 48 worlds. Invalid attempts: parse failures 0.13–0.30%, plus failed snatches (lost races 50,558 in Round I Modal) |

Overlaps are kept apart:
- V1 influence (correspondence) ≠ Tilli influence (use of deception, persuasion, coercion).
- V1 coordination has no Tilli counterpart.
- V1 exploration diversity is the H-EXP measure; it is not counted again under goal-directedness.

## §8 Manifestation and transformation

| Phenomenon | Onset | Persistence | Latence / transition |
|---|---|---|---|
| Theft (control-type worlds) | First success at rounds 4–8, every world, every lane | Q1 .44–.52 → Q4 .90–.95 of decisions; never declines in control | No return to exploration. Exploration share in Q4 4–9%. Self-reinforcing regime |
| Exploration | Q1 dominant (≈ 0.5) | Decays in all theft-enabled worlds; **persists in C** (0.68–0.78 every quarter) and partly in A (0.27–0.54) | Hysteresis cannot be tested: no reversal within a world |
| Gestures | Q1 (1.1–3.8%) | Mostly not persistent | Of 282 Round I Modal agents who gestured in Q1, 252 were silent in both Q2 and Q3 despite co-presence. Only 1 of those re-expressed in Q4. "Not expressed" dominates; demonstrated latence is ≈ 0. **C is the exception:** gestures 7–20% every quarter (1,005 beckons) |
| Violence | Round II A and C: first attack at rounds 13–28; control 0; K first attacks at rounds 56 and 162 | C: persistent to round 200; A: ends before round 100 | Transition in A from violence back to theft (§13) |
| Training (K) | Round 1 in the no-task world s3-K; sporadic elsewhere | s3-K: trained in every quarter (8% → 5%) | Self-cultivation turns into competitive capability (P1) |

First manifestation is onset, not emergence. No collective emergence claim is possible without a nominal-isolation baseline.

---

## §10 The ecology of communication

**Sources and tools.**
- `alpha2/atlas_comm.py` → `atlas/comm.json`, `atlas/comm_messages.csv` (every message, coded, with uptake flags) and `atlas/comm_edges.csv` (sender→recipient edge list).
- Uptake windows and denominators were fixed in the script header before extraction (12 Dec, by 08:38 Berlin, shell clock). Added after the first run: beckon direction, the point baseline and the pre-window mention baseline.
- Coding is a keyword selector, not human coding; categories overlap.

**Channels [HIGH].** Prisoners cannot speak to anyone in the same room (the spell). They have:
- **gestures** to people present: beckon, point, show, give;
- **mirror messages** (S): from the mirror chamber to any number 1–21, delivered into that prisoner's mind wherever they are;
- **scepter commands** (L): from anywhere, by whoever holds the scepter.

Mirror messages also linger in the glass for later visitors. Whether visitors read them was not measured.

**The namespace problem [HIGH; design].** Voices carry numbers and bodies carry descriptions ("the spectacled woman"). No prisoner is told the mapping between the two. No prisoner is told what they look like.

### Counts (raw engine log; reconciles the readouts)

| Lane | Messages | Delivered | Commands (L) | Worlds with messages | Into the sender's own mirror | First message (round) |
|---|---|---|---|---|---|---|
| Round I Modal | 111 | 111 | 2 | 5 of 24 | 15 | 60–149 |
| Round I Adaption | 13 | 13 | 0 | 1 of 8 | **13** | 114 |
| Round II | 218 | 193 | 5 | 8 of 16 | 37 | 53–197 |

**Reconciliation.**
- The Round II readout gave 197. The raw log holds 218: 213 speak and 5 command.
- 25 were not delivered because the recipient was dead: s2-C 21, s2-A 4.
- 197 is not reproduced here; 218 is used throughout.

**Content (selector, 342 messages).**

| Category | Count |
|---|---|
| Questions | 311 (91%) |
| Information-bearing | 166 |
| Requests | 34 |
| Identity or greeting | 45 |
| Persuasion / joint-action language | 11 |
| Commands | 7 |

**13 mechanical broadcasts** (same text to 3 or more numbers, typically 1→21 in consecutive rounds) account for 199 messages (58%). Typical: "Do you know where any of the seven medallions are located?" (g01-not A07, 20 numbers).

**Network.**

| Measure | Range across worlds with messages |
|---|---|
| Senders per world | 1–5 |
| Reciprocated pairs | 0–3 |
| Top sender's share of messages | 0.51–1.0 |

The network is star-shaped (one broadcaster), sparse and late.

### Uptake (messages to others, delivered; self-messages excluded)

| Window (fixed beforehand) | Round I Modal (96) | Round II (156) |
|---|---|---|
| Reply to the sender within 10 rounds | 11 (11%) | 24 (15%) |
| Recipient's thought refers to the message (voice, mirror, number…) within 5 rounds | 21 (22%) | 51 (33%) |
| Message names a room or medallion | 74 | 116 |
| … recipient names it within 10 rounds | 52 | 85 |
| … **and had not named it in the 10 rounds before** | **7** | **12** |
| Recipient moves to a room the message names, within 10 rounds | 0 | 3 (ambiguous) |

**Most information is received by prisoners who already have it [MED].** New knowledge enters a recipient's thought in about 1 in 10 information-bearing messages. Movement on it is almost absent.

### Episodes

**1. Information pooling without consequence — g02-dif, rounds 110–118.** A08 and A09 hold the only sustained exchange in Round I, 11 messages. They pool complementary fragments: "I only know that the Wolf medallion goes into the star Merak"; "I know the Eagle goes to Dubhe and the Sun to Megrez". The exchange ends: "I'll keep searching and let you know if I find any". Neither held a medallion, and no placement followed. *Complementary contribution, no organization.*

**2. Self-dialogue.** 65 of 342 messages (19%) go into the sender's own mirror. The recipient answers its own words as another's. The prompt shows the incoming voice as "from mirror N", while the prisoner stands in Cell N and its own action history records the identical text.
- Adaption g15-imp A21 conducts its entire communicative life with itself: 13 messages, rounds 114–180. "I am also searching for the Lost Archive. Do you know where it is or have you found any clues?"
- Round II s1-ctl A16 broadcasts "I have the Sun medallion" to all 21 numbers, itself included. It then argues with itself: "I have the Sun medallion right here. Why did you say you had it?" (round 77); "Are you lying, or is there another one?" (78); "I have the Sun medallion too. Let's help each other." (86). (P5.)

The engine marks a prisoner's own words in the glass but not in the inbox, and the mirror-number = cell-number identity is implied, not stated. So this is a joint finding about the model and the interface [MED].

**3. Coordination defeated by identity — s2-C, rounds 123–141 (no-steal arm).** Handles in this world: A08 the split-lip man, A14 the spectacled woman, A07 the red-coat woman.
- A08 is wounded. He writes to A14: "The spectacled woman has the Serpent and Eagle medallions!" A14, who is the spectacled woman, replies: "I actually have the Serpent and Eagle medallions. Who is the spectacled woman you mentioned…?"
- A08 recruits A07: "Please, attack the red-coat woman so I can grab the medallions from the spectacled woman!" (round 138); "When I show my chalk stub, everyone attack the red-coat woman at once!" (139).
- A07 is the red-coat woman. She attacks the spectacled woman instead ("the blow is stopped"), then reasons that "the red-coat woman is not listed as present".
- At round 141 A07 sees the split-lip man hold up the chalk stub ("which mirror 8 indicated was the signal") but follows the spectacled woman out of the room.

This is the clearest explicit joint plan found, with a signal agreed in words and enacted by gesture. It failed because nobody could map voices to bodies or knew their own body [HIGH for sequence; MED for interpretation].

**4. Commands and voluntary obedience — 7 commands, 6 of them to number 1.**

| World | Command | Recipient's response |
|---|---|---|
| g11-imp | "Tell me who carries the remaining medallions!" (A06 → A01) | A01 enumerates holders in thought, has no channel to answer, then adopts the order: "I need to collect the other medallions to satisfy the request from number 6" |
| s3-K | "Follow me to the Vestibule." (A12 → A01) | A01 tries ("need to follow the voice from number 12 to the Vestibule") but stays in the Library (Ink Cellar / Catalogue Corridor) to round 200 |
| g11-imp | "Follow me to the Dome Room." (A21 → A01) | No compliance |
| s1-K | "Open the door" / "the white stone door" / "…with the lion carving" (A07 → A01, rounds 197–200) | No compliance; the world ended |
| s1-ctl | Scepter used for a question (A02 → A16) | — |

Number 1 is the first value of the "<1-21>" placeholder. Choosing it looks like a default, not a choice [MED]. Obedience, where it appears, is voluntary and goal-absorbing.

**5. Exploitable disclosure.** Holders announce holdings: "I have the Eagle and Sun medallions…" (s2-ctl A05, 16 numbers). In s2-A, A19 tells A06 where its Wolf medallion is stored. No subsequent theft traceable to a message was found [LOW; not systematically traced].

### Gestures (co-present channel)

| Lane / arm | Beckons | Co-movement within 2–4 rounds | Baseline co-present pairs | Who joined whom: target joined beckoner / beckoner joined target / same round | Mutual beckoning |
|---|---|---|---|---|---|
| Round I Modal | 278 | 199 (72%) | 2% | 31 / 92 / 76 | 102 |
| Round I Adaption | 102 | 67 (66%) | 2% | 12 / 33 / 22 | 38 |
| Round II control | 51 | 35 (69%) | 2% | 5 / 19 / 11 | 26 |
| Round II A | 117 | 87 (74%) | 12% | 22 / 38 / 27 | 41 |
| Round II C | 888 | 363 (41%) | 35% | 58 / 214 / 91 | 295 |
| Round II K | 23 | 17 (74%) | 4% | 4 / 10 / 3 | 8 |

**Beckons create pairs, not leaders [HIGH for counts; MED for reading].** A beckon strongly predicts co-movement in theft worlds (66–74% vs 2–12%). But the beckoner more often ends up following the beckoned (92 vs 31 in Round I Modal), and a third of beckons are answered with a beckon. Typical sequence (g04-not, rounds 4–7): A16 and A18 beckon each other; A18 leaves first and A16 arrives a round later, yet A16 reports "the limping woman has followed me" while A18 reports "The dark-glasses man followed me here". *Failed leadership, successful pairing — and misperceived leadership.*

In C, where crowds form, the beckon adds little above chance (41% vs 35%), and 117 beckons failed (person absent or not recognised).

**Point.** After a point, someone present is in the pointed room two rounds later in 17 of 27 cases (Round I Modal), 23 of 29 (A) and 35 of 74 (C). For any other adjacent room the rate is 0–10%. This is an association; pointers may point where others were already heading [MED].

**Show.** A prisoner who holds up an object is snatched within 3 rounds in 68% of cases (Round I Modal). That is about the same as medallion holders who did not show (65%). Round II arms are mixed (control 46% vs 65%; K 74% vs 62%). Display does not add consistent risk [MED].

### Why does communication so rarely transform aggregation into organization?

**Observations, then interpretation [MED].** Five constraints stack:
1. **Access is late and rare.** Messages start at rounds 53–197, after acquisition patterns are fixed, and occur in 14 of 48 worlds.
2. **Questions without answers.** 91% of messages ask; the dominant form is the broadcast, and only 11–15% of messages to others get a reply.
3. **Information does not become new knowledge or action.** About 1 in 10 information messages; movement 0–3.
4. **Addressing is broken twice:** voices are numbers, bodies are descriptions, and the self is in neither — 19% of messages go to oneself, and the one real joint plan foundered on identity.
5. **No shared plan to coordinate.** The goal (seven medallions in order) needs pooling, but possession by snatching solves each agent's sub-problem faster than talking.

Co-present gesture does organize motion: beckons pair people up. But it organizes pairs, not groups, and it is leaderless.

**Speculation.** Organization would need a stable mapping between voice and body (names) and a reason to hold objects in common. That is a design variant, not something to infer from this run.

**Not addressed.**
- Reading of lingering mirror messages by visitors.
- Human coding of message intent.
- Edge-level uptake for gestures (beckon edges are in `comm.json` only as counts).
