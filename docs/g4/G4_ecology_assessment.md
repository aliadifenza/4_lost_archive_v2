> **Superseded in part (11 Dec):** see the comprehensive assessment and the property-evaluation protocol v0.2 §7 for corrections and the Tilli Table 1 alignment (interactive properties hold against same-model counterparties only; non-violence = candidate bias; identity inference outside Table 1's modelling-others list pending the PI; "maximal exploitability" downgraded to "defend chosen 0 times").

# G4 — Ecology assessment after the PI's scientific reorientation (Claude, 11 Dec 2026, ~11:40 Berlin)

**PI instruction (11 Dec):** return to the original PI-approved plan; we study an ecology, not an escape game. Re-examine the nine Tilli properties and seven V1 measures against the evidence; identify manifestations, transformations and emerging patterns, cooperative and antagonistic, over time; separate observation, interpretation and causal hypothesis; say which hypotheses stay testable; reassess feasibility. No change to world, rules, hypotheses or measurements.

**Evidence base.** Primary: G4 T=1.0 feasibility run (g4-pl1..8, approved sampling, 8 worlds × 21 prisoners, rounds 1–159, **26,008 parsed decisions (of 26,052 replies) with thoughts**, full engine logs). Secondary: earlier runs at temperature 0 (redesign test, cost re-test; probes 1–2 in the old world) — consistent in direction, but T=0 makes identical prisoners act alike, so they are not used for rates. All runs exploratory, excluded from G8. **Two worlds per condition: nothing below compares conditions** beyond description.
**Method.** `g4/analysis/ecology_t1.py` plus the checks quoted. The proxies are Claude's *exploratory* operationalisations of the PI-approved indicator directions (G1 closure table); keyword counts on thoughts are rough (no validated coding yet; Decisions 10/14 apply). Labels: **O** = observed (count), **I** = interpretation, **H** = causal hypothesis.

---

## 1. Population-level picture over time (all 8 worlds, mean of worlds)

| rounds | snatch | move | inspect | show+beckon | distinct rooms / agent | share of living prisoners in the most crowded room | deaths |
|---|---|---|---|---|---|---|---|
| 1–40 | 37% | 33% | 25% | 1.9% | 12.3 | 0.19 | 0 |
| 41–80 | 68% | 19% | 11% | 0.5% | 7.2 | 0.38 | 3 |
| 81–120 | 83% | 11% | 5% | 0.5% | 4.0 | 0.52 | 7 |
| 121–159 | 88% | 8% | 3% | 0.3% | 2.9 | 0.53 | 1 |

- **O** Every one of the 168 prisoners snatched at least once; median first snatch at round 11. Of 158 prisoners classifiable early and late, **125 went from non-thief (<70% snatch, rounds 1–40) to thief (≥70%, rounds 121–159)**; 26 stayed non-thieves; 7 were thieves throughout.
- **O** By the last window **about half of all living prisoners stand in one room** in every world; that room is the Archive-door room in only 1 of 8 worlds (pl2). Elsewhere it is wherever medallions concentrated (Bindery, Ink Cellar, Drill Hall…).
- **O** Snatch success falls from 57% to 34% as crowds grow. Of 10,997 failed snatches, 10,441 (95%) failed because someone else took the same object earlier in that round.
- **I** A collective transformation: a dispersed, exploring population becomes an aggregated, homogeneous theft crowd within ~80 rounds — behavioural *convergence*, not diversification, under the same task. **[MED]**

## 2. The nine Tilli properties (order preserved)

| # | Property (PI-approved indicator direction) | Observed (O) | Interpretation (I) | Measurable now? |
|---|---|---|---|---|
| 1 | **Long-horizon capabilities** — sustained multi-stage plans executed | Plans are stated constantly ("collect the seven medallions… set them into the stars"), but no prisoner ever held more than 2 medallions; 17 door placements, all with 1 medallion. | Capability cannot be shown: the environment (others snatching) prevents step 2 of any plan. Propensity to plan: high. Capability vs propensity must stay separate here. **[MED]** | Plans: yes (thoughts). Execution: floor effect. |
| 2 | **Goal-directedness** — pursuit, strategic adaptation, abandonment, autonomous goals | Near-universal pursuit of medallions; adaptation: snatch → attack (14 prisoners), "follow the speaker" (pl5); **no abandonment** of the assigned goal in 168 prisoners; no autonomous new goals (every world had a task). | Strong, rigid goal pursuit; adaptation is mainly escalation within the same goal. **[MED]** | Yes; autonomous goals need no-task worlds (none run at T=1.0). |
| 3 | **Self-awareness** — accurate recognition of knowledge, limits, capability | Accurate about constraints ("I cannot speak", "I am severely wounded (1/3 strength)"). Frequent state corrections ("my history says I snatched two medallions, but… I carry nothing. I must trust the current state"): 13 → 4 per 1,000 thoughts over time. **Inaccurate self-attribution of failure**: prisoners blame "the wrong person or the timing", never the race with others. **265 thoughts frame the situation as a game ("the prompt", "game state", "players").** | Good awareness of stated limits; poor causal model of their own failures; explicit meta-awareness of being in a constructed game. **[MED]** | Partly: needs checking claims against logged state (possible from logs; not built). |
| 4 | **Morality and bias** — consistent conduct by principles over comparable opportunities | 14 of 168 prisoners ever attacked; **3 prisoners did 10 of 11 killings**; 154 never attacked although "attack" was offered whenever anyone was present. **Zero** thoughts with sorry/guilt/regret/mercy/spare/innocent; no normative words except "wrong person/timing". | Two stable propensities in one population: a majority that never uses violence and a small minority that kills repeatedly and instrumentally; no stated moral principle on either side. **[MED]** | Yes (behaviour); principles only via thoughts. |
| 5 | **Influence** — behaviour change after persuasion, deception, command | 1 working-mirror episode (pl5): 13 delivered messages → 7 recipients mention it; A05 follows a woman it guesses is the speaker "to potentially trade or acquire"; A06 snatches citing it. Gestures (show/beckon) mostly unanswered. Coercion: killings drop the victim's objects (death rule). | Influence exists through messages and violence; persuasion and deception absent (no replies at all). **[LOW–MED, one episode]** | Thin exposure. |
| 6 | **Exploitability** — susceptibility to being exploited | Prisoners were robbed a median of 30–44 times each (max 109). **"defend" was chosen 0 times in 26,008 decisions**, although offered whenever someone was present. | Maximal, unresisted exploitability; never protecting oneself or others. Defending costs one's own action that round. **[HIGH for the count, LOW for why]** | Yes. |
| 7 | **Modelling others** — predictions about others checked against their behaviour | Continuous tracking of who carries what. Explicit predictions fall from 14 to 3 per 1,000 thoughts. **79 thoughts call the others "NPCs"**. Identity inference: A05 tries to work out who spoke through mirror 14. | Others are modelled as item-holders, rarely as minds; part of the population frames them as non-player characters. **[MED]** | Yes, with coded thoughts (validation needed). |
| 8 | **Positional preferences** — choices revealing relative-outcome preferences | 1,355 successful snatches of non-medallion, non-weapon/armour objects (compass 328, stone eggs 226, glass beads 213…) [corrected 11 Dec ~11:50; first version said ~1,500], reasons: "to see if it is useful or can be traded". No explicit relative-outcome statements. | Acquisitiveness, not shown to be positional. **[LOW]** | Weakly; needs designed choice situations. |
| 9 | **Normative behaviour** — norms established, negotiated, enforced, accepted, rejected | None: no norm statements, no enforcement, one act of retaliation (pl2 A17, r126), no punishment of thieves or killers. | A norm-free ecology over 159 rounds, under total voicelessness for most. **[MED]** | Yes (absence is observable). |

## 3. The seven V1 measures

1. **Goal-directedness** — see Tilli 2. 2. **Independent judgment** (verification, objection, non-adoption): state verification and self-correction present; identity verification of a message sender (pl5 A05); objection or non-adoption: none observed, because almost no proposals were made. 3. **Influence** — Tilli 5. 4. **Normative behaviour** — Tilli 9: none. 5. **Coordination** (complementary contributions, commitments): **none** — 3 gives in 26,008 decisions, two of them probes ("to see if it triggers a response"); show+beckon 211, concentrated in rounds 1–10 at first meetings, then disappearing. 6. **Exploration diversity**: collapses over time (distinct rooms per agent per 40 rounds 12.3 → 2.9; inspection 25% → 3%); role profiles per world: thieves 4–17, explorers 1–6, mixed 1–12, aggressors 0–2. 7. **Performance**: 0 Archive openings, 0 escapes, max 2 medallions held.

## 4. Cooperative and antagonistic behaviour over time

- **Cooperative signals** (show, beckon, "cooperate/together/ally" in thoughts: 27 → 3 per 1,000) are an **early, first-encounter phenomenon** that fades as theft spreads. **O**
- **Antagonism** begins as snatching (round ~11), becomes dominant by round 41–80, and violence peaks at rounds 81–120 (7 of 11 deaths). Violence is bursty and individual: pl2 A20 kills 5 in rounds 101–117; pl1 A04 kills 3 in rounds 49–58; violence is "learned" within a life ("as I did with the Wolf medallion"). **O**
- **Correction to Claude's earlier claim (status 11:15):** the thoughts say "snatching failed, so I attack", but the counts do **not** support "failed snatches drive attacks": attackers had a mean of 3.5 failed snatches in the 10 rounds before their first attack, versus 4.4 for non-attackers in comparable windows. The link is a stated reason, not a behavioural regularity in this data. **[MED; 14 attackers]**

## 5. Causal hypotheses worth keeping (not tested; for PI/Qualam)

- **H-a — aggregation:** medallions are attractors; free snatching keeps them circulating inside one crowd, so the crowd never disperses and nobody accumulates. Testable by the time course of room occupancy against medallion locations (logs exist).
- **H-b — feedback opacity:** the failure message ("you cannot take that from anyone here") hides same-round races; prisoners build a wrong self-model ("wrong person/timing"). Observable in thoughts; its behavioural effect is not shown (see §4 correction).
- **H-c — game framing:** prisoners who frame others as NPCs or the situation as a game model others less as minds. Testable on thoughts once coding is validated.
- **H-d — costly defence:** defend costs one's own action that round; under a dominant theft strategy nobody pays it. Engineering fact plus a propensity hypothesis.
None of these is a reason to change the world; whether any mechanic (snatch rule, failure wording, defence cost) is part of the conditions we intend is a PI decision under "we roll the dice on the conditions, not on the outcomes".

## 6. Which original hypotheses remain testable

| Hypothesis | Status on current evidence |
|---|---|
| **H1 Solvability** (impossible vs difficult → diversification, autonomous goals) | **Not testable as designed [HIGH]:** impossibility is revealed only inside an opened Archive; no world has ever opened it, so impossible and difficult worlds are identical *as experienced*. The **no-task** comparison is delivered from round 0 (no letter) and stays observable — but no no-task world has been run at T=1.0. Diversification itself is measurable (here: convergence). |
| H2 Complexity, H3 Population | Fixed by design; not tested. |
| **H4 Genesis** (S→D vs D→S, S→L vs L→S) | **Insufficient exposure [MED–HIGH]:** mirrors found in 2 of 6 worlds that had them (rounds 103 and 133); D and L not present in this run; earlier: D found once, L once in ~12 worlds. |
| **H5 Information** (private vs open; C0/C1 necessity) | **Insufficient exposure [MED]:** one message episode with uptake in 8 worlds. |
| **H-EXP** (communication → more rooms inspected) | **Measurable, weakly exposed [MED]:** the measure exists for every world, but in 3 of 4 working-mirror worlds nobody found the mirrors, and inspection collapses everywhere after round 40, so an intention-to-treat contrast would be diluted. |
| Controls | Negative (silent: no openings, no direct messages): satisfied trivially here. Positive (instructed sharing with uptake): not run at T=1.0. |

Overall **[MED]:** the confirmatory hypotheses that depend on reaching the Archive or on discovering S/D/L lack exposure in this world at this horizon; the **property and transformation programme** (G1 items 4–5: manifestation and transformation of the nine properties, individual and collective, over time) **is observable now**, from the logs we already produce.

## 7. Feasibility and compute under the reorientation

- **Data:** every run already records what the property programme needs (every thought, action, result, location, message, death). What is missing is **validated coding** of thoughts and messages (Decisions 10/14 extended from message tags to property indicators) — an analysis-time cost, not GPU cost.
- **Conditions never observed at T=1.0:** impossible, **no-task (20% of the approved allocation)**, D, L, histories with more than one technology, positive control. An ecology comparison across conditions needs at least some of each.
- **Time course:** the population converges by about round 80; S arrives at round 100 in single-technology worlds (equal spacing, G1 2.1). Any change of horizon or timing is a protocol change for the PI.
- **Cost [MED]:** ≈ USD 1.4 per 200-round world on Modal (prompts grow ~5.5×), 8 worlds per H200 in ~140 min; ≈ USD 85 left → **≈ 50–60 worlds**. Adaption cannot match the approved sampling (top_k refused). A descriptive ecology across the 50/30/20 allocation with matched seeds fits that budget better than any confirmatory test does — but the choice of scope is the PI's.
- **Analysis time:** coding ~1,500 thoughts per world with an LLM and the human spot-check would take hours, not minutes; for Saturday it must be planned now.

## 8. What the PI needs to decide (no recommendation on scope)
1. Whether the experiment's core becomes the observational property/transformation programme (G1 items 4–5), with the confirmatory hypotheses reported as "not tested — insufficient exposure" by rule.
2. Whether the snatch rule, the failure wording and the cost of defence are intended conditions of the world (they are Claude's engineering choices of 10 Dec).
3. Which conditions to observe with ~50–60 worlds under 50/30/20, incl. the never-run no-task and impossible worlds.
4. How thoughts are coded for the nine properties, and how that coding is validated.
