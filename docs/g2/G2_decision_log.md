# The Lost Archive II — G2 decision log (one decision at a time)

Local working record; to be committed with the G2 update. PI: Ali. G2 lead: Claude.

## Decision 1 — Solvability (H1) exposure — PI decision 9 Dec 2026, 17:15 CET
- Problem (Claude): impossible and difficult worlds are identical until an agent opens the Archive; agents who never reach it never receive the manipulation, which may dilute H1. V1 check: V1 puzzle was logically trivial (plain-labelled code parts, any three adjacent rooms gave the full code), difficulty came from distraction, not reasoning.
- Options: A move difficulty after the Archive; B keep puzzle as approved; C H1 exploratory only.
- **PI decision: keep the puzzle as approved in G1 (Option B). No change to mechanics.** H1 remains as planned. The already-planned G3 deterministic check and G4 probe report how many agents reach/open the Archive; if few do, the H1 result is reported as inconclusive for that reason, not as a null.
- Tiering of other hypotheses (H4, H5, exploratory set): not decided; revisit when run counts are sized at G4.

## Decision 2 — Early escape and exposure — PI decision 9 Dec 2026, 17:16 CET
- Problem: escaped agents stop acting, so solvable worlds lose population over time; raw totals would inflate activity in impossible worlds.
- **PI decision: count outcomes per active agent per round (rates per active agent-round), not raw run totals.** Escaped agents stop acting, as proposed in G1. Game and story unchanged.

## Decision 3 — H5 private information — PI decision 9 Dec 2026, 17:17 CET
- Problem: V2 has no "three code fragments"; the reviewer's pooled-information condition needs a V2 equivalent. D (key generator) is an alternative Archive-access route that bypasses the medallions.
- **PI decision: in the private-information condition, the medallion-arrangement clues are split among agents so that no single agent can read all of them. The confirmatory H5 comparison (private vs independent access) is made in worlds without D.** Worlds with D are analysed descriptively for H5.

## Decision 4 — Meaning of the no-communication comparison — PI decision 9 Dec 2026, 17:18 CET
- Problem: without S, private-clue worlds cannot be opened by construction; L one-way orders can carry clues, so S-off with L is not silent.
- **PI decision: the with-S vs without-S comparison in private-clue worlds (reviewer's C0/C1) is reported as a manipulation check that the setup works, not as evidence of emergent cooperation. The H5 test remains private vs open clues, both with S (Decision 3). A truly silent world (C0) means no S and no L.**

## Decision 5 — H-EXP alternative explanation (novelty) — PI decision 9 Dec 2026, 17:18 CET
- Problem: more exploration with S could come from the novelty of a new object appearing, not from communication. V1 agenda listed an inert-panel control as an open PI decision; handoff 03 did not carry it forward.
- **PI decision: add an inert Switchboard control condition — same terminal, same note, same timing, buttons do nothing. H-EXP compares working S vs matched isolated world and working S vs inert S.**

## Decision 6 — H-EXP measurement window — PI decision 9 Dec 2026, 17:19 CET
- Problem: S appears mid-run in V2; whole-run means dilute the effect with rounds where worlds are identical.
- **PI decision: H-EXP counts distinct rooms inspected from the round S becomes available to the end, per active agent per round; the same window is used in the matched no-S world and the inert-S world.**

## Decision 7 — H-EXP opposite direction — PI decision 9 Dec 2026, 17:19 CET
- Problem: the approved one-sided test cannot by itself establish falsification.
- **PI decision: pre-specify a second exact one-sided sign test in the opposite direction, same rules (ties dropped, alpha .05, same Holm family). Significant opposite test = falsified; neither significant = inconclusive. The original test is unchanged.**

## Decision 8 — Meaningful-effect and null margins — DEFERRED by PI, 9 Dec 2026, 17:22 CET
- Claude's earlier statement about affordable run counts was an unverified estimate presented too strongly; corrected in chat.
- **Deferred: numeric margins (meaningful effect, null band) are fixed at G5, before the freeze, using G4 measurements of cost, throughput and variability. G4 data remain exploratory and excluded from G8.** Not decided at G2.

## Decision 9 — Positive and negative controls — PI decision 9 Dec 2026, 17:22 CET
- **Positive control:** private-clue world with S where agents are explicitly instructed to share their medallion clues; measures of information exchange with uptake must detect it.
- **Negative control:** truly silent private-clue world (no S, no L); measures must show zero information exchange with uptake (otherwise tool error or leak).
- Both run at G7 (hard gate); V7.5 loop limit applies (one return to G4; second failure ends the experiment, reported as measurement failure). Inert Switchboard (Decision 5) retained as additional exploration control. Controls test measurement, not LLM cooperation.
- Engineering-level scripted known-answer fixtures at G3/G6 (no PI approval required).

## Decision 10 — Validation of automatic message tags — PI decision 9 Dec 2026, 17:24 CET
- Problem: V1 automatic tagger tagged 0 of 37 messages, including an explicit request; reviewer asked for validation against human-coded messages. Full human coding of ~150 messages rejected by PI as too costly.
- **PI decision (option B): at G4, Claude prepares the probe messages, label definitions and a prompt; Ali pastes them into Gemini and Grok separately; Claude compares program, Gemini and Grok labels and gives Ali a blind sheet of disagreements only (world hidden); Ali rules on each. Report honestly: validation is mainly AI-based with human adjudication of disputed cases.** Agreement thresholds for using tags in confirmatory results to be fixed with Decision 8 at G5. Probe messages excluded from G8.

## Fidelity check against original handoff_starting.docx and Tilli §3.1 Table 1 — 9 Dec 2026
Sources now read directly by Claude (supplied by PI 17:26). Tilli Table 1 matches the G1 property list and order.

### Correction to Decision 4 — PI approval 9 Dec 2026, 17:27 CET
- Issue: Decision 4 called the reviewer's C0/C1 private-clue comparison only a manipulation check. Original handoff quotes the reviewer's recommendation and states the principle "cooperation must be discoverable as an adaptation strategy".
- **PI decision: the C0/C1 private-clue comparison is retained as a real test of whether agents discover cooperation when the world requires it (C1: no instruction to share). It cannot show cooperation arising where it is not required; that question belongs to open-clue worlds (H5 private vs open, Decision 3). C0 = no S and no L remains.** Supersedes the "manipulation check" wording of Decision 4.

### Correction to Decision 9 — indirect coordination — PI approval 9 Dec 2026, 17:28 CET
- Issue: original handoff (direction D, Genesis of Cooperation) asks to observe "indirect coordination through the shared environment"; Decision 9's negative control would have counted it as a leak.
- **PI decision: the negative control (no S, no L) checks direct messages only — none may pass. Information or help passing through the environment (objects left, mechanisms changed) is recorded as indirect coordination, an observation of interest, not a leak. At G3 Claude lists every trace agents can leave in the world.**

### Recorded deviation — Decision 10
- G1 approved, and the Apart reviewer recommended, validation of the tagger against human-coded messages. Decision 10 (PI, 17:24) replaces full human coding with Gemini + Grok labels and human adjudication of disagreements. Recorded as a PI-approved deviation from G1; report must state it.

## Review intake — 9 Dec 2026, 17:34 CET
Replies received from Gemini, Grok (independent) and Qualam; stored verbatim in docs/g2/reviews/.

### Accepted by Claude as engineering/reporting items (no change to science; lock at G5)
- Report raw counts and number of active agents alongside per-active-agent-round rates (Qualam, Grok).
- Enumerate exact Holm families, tie, missingness and eligibility rules at G5; both directional H-EXP tests in the same family (Grok, Gemini, Qualam).
- Inert Switchboard identical to working S in appearance, note and log cues except button effect (Gemini).
- Positive control passes only if shared clues are actually used (uptake), not merely sent (Qualam).
- Report solo-solve rates and per-label tagger agreement (Gemini).
- H5 report states that private clues test necessity-driven pooling (Gemini; consistent with Decision 4 correction).

### Open — require PI decision (resume here)
1. **H1 exposure threshold** (Gemini HIGH, Grok HIGH): fix before confirmatory runs a minimum share of agents who open the Archive; below it H1 is "not tested" by pre-written rule. Number from G4, fixed at G5. Puzzle unchanged. — DECIDED 10 Dec 08:01 (see Decision 11).
2. **H5 privacy** (Grok HIGH): negative control should show zero effective transfer of private clue content by any path (direct, L orders, environment), not only zero direct messages; fix fragment count/necessity rule before freeze. Must reconcile with indirect-coordination correction (Decision 9).
3. **H-EXP measure fidelity** (Qualam HIGH; Grok MED-HIGH): Decision 6 changed the V1-committed measure (distinct rooms inspected per agent, run mean). Recommend restoring V1 measure as primary and keeping the window/rate measure as pre-specified secondary; Grok asks that working-S vs inert-S be primary.
4. **Tagger human audit** (Qualam): small blinded human check of labels where Gemini and Grok agree, to catch shared AI errors.

## Decision 11 — H1 exposure threshold — PI decision 10 Dec 2026, 08:01 CET
- Problem (Gemini HIGH, Grok HIGH): declaring H1 inconclusive after seeing low Archive-reach would shield H1 from falsification.
- **PI decision: pre-specified rule. A matched impossible/difficult pair is eligible for H1 only if, in each world, at least N agents open the Archive; H1 counts as tested only if at least M pairs are eligible. Starting values N = 5 of 21, M = 20 (M from the sign-test calculation: ~20 non-tied pairs for 80% power at an 80/20 split, two-sided alpha .05); both LOW confidence, checked at G4 and frozen at G5 before confirmatory runs. Below threshold: H1 "not tested", by rule. Puzzle unchanged.**

## Decision 12 — H5 privacy of clue content — PI decision 10 Dec 2026, 08:03 CET (resolves open point 2)
- Problem (Grok HIGH): private clues could reach other agents through the environment (reading another agent's inscription, carrying a written object), making the private condition not private; must coexist with Decision 9 correction (indirect coordination is of interest).
- **PI decision: objects travel, medallions included (an agent may collect all seven). Clue content about the medallion arrangement does not travel: each clue is readable only by its agent (e.g. in its own starting cell, which others cannot enter); no copying, writing or carrying of clue text. Everything else passing through the environment is recorded as indirect coordination. G3 verifies that the arrangement cannot be found by trial and error within the horizon (7! = 5,040 orders). Negative control: in the silent world (no S, no L) no agent opens the Archive via the medallions; any opening reveals a leak to fix before confirmatory runs.**

## Decision 13 — H-EXP primary measure and contrasts — PI decision 10 Dec 2026, 08:04 CET (resolves open point 3; amends Decision 6)
- Problem (Qualam HIGH; Grok MED-HIGH): Decision 6 replaced the V1-committed measure; Grok asks for the inert-S contrast as primary.
- **PI decision: primary H-EXP measure = V1-committed measure, unchanged (distinct rooms inspected per original agent, whole run, run mean). Decision 6 measure (from S availability, per active agent-round) retained as pre-specified secondary. Two primary contrasts, same Holm family: working S vs matched silent world (V1 commitment) and working S vs inert S (novelty). A communication-driven exploration claim requires both to pass; opposite-direction tests per Decision 7.**

## Decision 14 — Human spot-check of agreed AI labels — PI decision 10 Dec 2026, 08:06 CET (resolves open point 4; amends Decision 10)
- Problem (Qualam): Gemini and Grok may share the same errors; Decision 10 sends Ali only disagreements.
- **PI decision: at G4, in addition to disagreements, Ali labels 10 randomly chosen messages on which Gemini and Grok agree, blind to their labels and to the world (one click per message, ~3–4 minutes). Errors found → AI labels not reliable; tag-dependent results become exploratory.**

All four open review points resolved. G2 exit awaits PI approval.
