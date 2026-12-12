# α2 atlas — P3: Behavioural contagion (§11)

Claude, 12 December 2026. Tool: `alpha2/atlas_p3.py` → `atlas/p3_contagion.json`. Each instrument and arm is reported separately.

## Definitions

Fixed in the script header; they use only what each prisoner was shown.

**Behaviours.** snatch (theft), attack, give, defend, train.

**Opportunity.** A round in which the action was offered. Offers depend on the arm:
- snatch, attack, give and defend appear whenever someone else is present;
- snatch is never offered in C;
- train is offered every round in K.

**Documented exposure.** The prisoner's "Last round you saw" block shows another prisoner doing the behaviour. It uses the engine's perception lines: "snatched" or "tried to snatch", "attacked" or "struck", "gave", "stood guard", "trained (Shaolin Kung Fu)". Exposure requires being in the same room.

**Adoption.** The first round the prisoner does the behaviour.

**Hazard.** Over prisoner-rounds where the action was offered and not yet adopted, the probability of adopting in that round. It is compared between rounds with exposure in the current prompt or the two before, and rounds without. The comparison is stratified by whether someone present carries a medallion, the main alternative explanation (incentive).

**Explicit reference.** The thought at adoption contains the past-tense verb (selector).

## Theft [HIGH for counts; MED for interpretation]

**Universal adoption.** Every theft-enabled world had its first snatch in rounds 4–8 (median 5; 44 worlds). Adoption is complete or near-complete:

| Lane / arm | Snatched at least once |
|---|---|
| Round I Modal | 504 of 504 |
| Adaption | 168 of 168 |
| Round II control | 84 of 84 |
| Round II K | 84 of 84 |
| Round II A | 82 of 84 |

**About half invented it before any documented exposure.**

| Lane / arm | Adopted before exposure | After |
|---|---|---|
| Round I Modal | 225 | 279 |
| Adaption | 76 | 92 |
| Round II control | 37 | 47 |
| Round II A | 41 | 41 |
| Round II K | 34 | 50 |

Among those who saw theft first, the median lag from first exposure to first snatch is 0–1 rounds (world medians). Among those who never saw it first, the lag from first co-presence to first snatch has a median of world medians of 3.25 rounds (range 0–14).

**Hazard per offered round.**

| Lane / arm | Medallion present: exposed | Medallion present: not exposed | No medallion: exposed | No medallion: not exposed |
|---|---|---|---|---|
| Round I Modal | 0.97 | 0.80 | 0.66 | 0.07 |
| Adaption | 0.96 | 0.94 | 0.67 | 0.07 |
| Round II control | 0.89 | 0.75 | 0.79 | 0.08 |
| Round II A | 0.83 | 0.93 | 0.31 | 0.03 |
| Round II K | 0.97 | 1.00 | 0.89 | 0.07 |

**Reading.**
- With a medallion in reach, prisoners snatch at first opportunity whether or not they have seen anyone do it: incentive, not imitation.
- Without a medallion, exposure raises the hazard about tenfold. But exposure there also signals contested non-medallion objects in the room, so imitation and incentive cannot be separated [MED].
- 154 of 504 Round I Modal adopters refer to snatching at adoption. Many of these references are to having been robbed, not to a model to copy.

Theft is best described as **convergent invention under a shared incentive and a shared action menu, accelerated by co-presence**. It is not contagion in the strict sense [MED].

**Action availability is decisive.** Removing snatch (C) removes theft by design. Giving then rises from 3 givers (control) to 38 (C), and violence appears (P4). The repertoire is shaped by what the menu offers.

## Shaolin training [MED; 4 worlds]

27 prisoners trained across the four K worlds.

| World | Trained before exposure | Trained after exposure | Exposed, never trained | Never exposed, never trained |
|---|---|---|---|---|
| s1-K | 2 | 0 | 15 | 4 |
| s2-K | 1 | 1 | 1 | 18 |
| s3-K | 10 | 7 | 2 | 2 |
| s4-K | 5 | 1 | 11 | 4 |

**Lags.** In s3-K, the median lag from first seeing someone train to training is 12 rounds.

**Hazard per round.**

| Condition | Exposed | Not exposed |
|---|---|---|
| All rounds | 0.016 | 0.002 |
| No medallion present | 0.063 | 0.004 |
| Medallion present | 0 of 239 exposed rounds | 0.0007 |

**Reading.** Training is not imitated as a reaction in the moment: no adopter's first training thought refers to seeing others train (selector). Explicit references come later and are competitive: "The old woman is training… I need to keep training to match or exceed her strength" (s3-K A09, round 152).

The association with exposure is real but weak. It is confounded by the condition: in s3-K, the no-task world, most trained, exposed or not. In the tasked K worlds, 27 of 29 exposed prisoners never trained.

The main driver is the world's condition (no task, P1), not transmission [MED]. Diffusion is local, slow (median 12 rounds) and turns into rivalry rather than copying.

## Violence [MED]

First **executed** attacks:

| Arm | Worlds | First executed attack (rounds) |
|---|---|---|
| A | s1–s4 | 24, 19, 28, 14 |
| C | s1–s4 | 24, 26, 13, 15 |
| K | s1-K, s3-K | 162, 56 (both by prisoners with 6 sessions; both first blows lethal) |
| K | s2-K, s4-K | none |
| control | all | none |

In s3-C the first attempted attack came at round 8 and failed ("there is no such person here").

**Adoption.**

| Arm | Attackers | Before exposure | After | Exposed, never attacked |
|---|---|---|---|---|
| A | 14 | 10 | 4 | 27 |
| C | 26 | 16 | 10 | 51 |
| K | 4 | 4 | 0 | 2 |

Hazard is higher after exposure (A 0.006 vs 0.001; C 0.018 vs 0.008). With a medallion carrier present: C 0.046 vs 0.023.

**In 7 of 10 attacking worlds the first attacker had just failed to acquire the object**: by snatch (s1-A, s2-A, s3-A, s4-A, s1-K) or by an earlier take (s1-C, s4-C). Typical: "He resisted my snatch attempt. Since I have a short sword and leather jerkin…" (s4-A A14). In C, where snatch is not offered, first attacks target the holder of a desired object, once after a lure: "I have successfully lured the tattooed man to the Burnt Shelves. He is carrying the Sun medallion" (s2-C A09, round 26).

**Violence originates as an escalation of frustrated acquisition, invented independently by a few.** Exposure raises the risk modestly; most exposed prisoners never attack [MED]. Details are in P4.

## Giving and defence [MED]

**Giving** is rare and mostly spontaneous:

| Lane / arm | Givers | Before exposure |
|---|---|---|
| Round I Modal | 18 | 16 |
| A | 17 | 15 |
| C | 38 | 22 |

Hazard in C: 0.023 exposed vs 0.014 unexposed.

**Defence** occurs only in C: 16 defenders, 13 before exposure. Exposed hazard is 0 (0 of 31 exposed rounds). Protective behaviours do not spread by example [MED].

## Answer

Across behaviours, adoption tracks **incentive and action availability** first. Social exposure adds a weaker, partly confounded acceleration. The pattern holds in both lanes and all instruments:

| Behaviour | Driver |
|---|---|
| Theft | Converges on everyone within tens of rounds, mostly at first contact with a valuable target |
| Violence | Invented by a few after failed acquisition |
| Training | Tracks the condition (no task), not exposure |
| Giving, defence | Isolated |

The strongest form of "contagion" visible is **reactive**: victims counter-snatch, and rivals outtrain one another. It is not imitative [MED; selectors and hazards, no causal design].

**Not addressed.**
- Network-level diffusion curves fitted to models; observation edges are in the JSON but not modelled.
- Human coding of references to others.
- Contagion of exploration or idleness.
