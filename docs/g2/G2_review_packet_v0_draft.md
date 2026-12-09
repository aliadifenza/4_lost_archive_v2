# The Lost Archive II — G2 SCIENTIFIC DRY RUN — Review packet v0 (DRAFT)

9 December 2026, Berlin. G2 lead: Claude (independent of G1 authors). PI: Dr. Ali Antonio Di Fenza. Research partner: Qualam.
Status: **DRAFT — fidelity check against the original PI handoff and Tilli Table 1 still pending** (neither file is in GitHub or the Project; see §0). Nothing here changes the approved design. Every substantive item is a proposal for PI decision. Confidence labels: HIGH / MED / LOW.

Sources read for this draft: status.md (full), handoff 03, handoff-referenced Workflow V7.5 (Project copy), V1 repo `1_lost_archive` (README, PROPERTY_MAPPING.md, results/expansion/RESULTS.md, research_agenda_v1.4_and_beyond.md). Not read: `handoff_starting.docx`, Tilli *Agent Properties for Multi-Agent Safety* (Agent_Properties_for_Multi.pdf), V1 raw JSONL trajectories (not needed for G2).

---

## 0. Missing authoritative sources

| Source | Status | Needed for |
|---|---|---|
| `handoff_starting.docx` (PI original, incl. Apart reviewer addendum) | Not accessible to Claude | Fidelity check of every item below against the original plan (authoritative) |
| Tilli, Agent_Properties_for_Multi.pdf, §3.1 Table 1 | Not accessible to Claude | Construct validity of the nine property indicators |
| Conceptual diagrams (two visuals) | Not accessible | Optional |

---

## 1. Blocking issues (validity or feasibility could fail the experiment)

Format: original requirement → issue/evidence → impact → recommendation → PI approval needed.

**B1. Schedule vs. design size. [HIGH]**
Run sheet: G5–G8 Wed 9 Dec, G9–G10 Thu 10 Dec; submission Sat 12 Dec morning (hour unverified). → It is Wed 9 Dec evening and G2 is starting; G3–G10 remain. Sign-test power (computed): to detect a 75/25 split between matched pairs at 80% power needs ~30 non-tied pairs per contrast (two-sided α .05), ~40–44 after Holm across 3–4 contrasts; a 70/30 split needs ~50–70. Each pair = 2 runs × 21 agents × R rounds. → The 96-cell candidate matrix cannot be replicated adequately before Saturday; "replication before breadth" (PI-approved) forces a choice now. → **Recommend tiering, no cell deleted:** *Tier 1 confirmatory* — H-EXP and H5 (reviewer's core critique, V1 continuity; V1 H-EXP effect was 6/6 and 8/8 non-tied, so ~10–20 pairs may suffice). *Tier 2 confirmatory only if G4 variance/throughput allows* — H1. *Tier 3 exploratory* — H4, phases, nine properties, remaining cells, no-task. → **Approval: YES (D1).**

**B2. H1: the impossibility manipulation reaches only agents who open the Archive. [HIGH]**
Matched impossible and difficult worlds are identical until the Archive is opened (empty vs. key). → Agents who never open it never receive the manipulation; run-level H1 measures are diluted, possibly to undetectable. Difference also mixes "impossibility" with "discovering an empty Archive" (a specific shock). → **Recommend:** primary run-level (intention-to-treat) analysis as approved, plus a predefined secondary analysis on post-opening windows; G4 measures the Archive-opening rate; if too few agents open it within the horizon, H1 drops to exploratory under B1. → **Approval: YES (D2).**

**B3. Early escape changes population and exposure. [HIGH]**
G1 flagged early termination as an open exposure confound. → In difficult worlds the population shrinks; every difficult-vs-impossible and channel-vs-isolated comparison then compares groups of different size and duration; H-EXP in particular is biased against itself if communication speeds escape. → **Recommend:** escaped agents stop acting (as proposed); all count-type outcomes expressed as rates per active agent-round, with a sensitivity analysis on the window up to the first escape in each matched pair. → **Approval: YES (D3).**

**B4. H5: V2 has no "three code fragments"; private information can leak or be bypassed. [HIGH]**
Reviewer requirement: no individual can obtain all three fragments; C0 vs C1 matched. → (a) The V2 puzzle (maps/compass/inscriptions → seven medallions → exit symbols) needs an explicit mapping of *what* is private. (b) D is an alternative Archive-access route: in D-on cells it bypasses private unlock clues. (c) Without S, private worlds are unsolvable by construction, so C0-vs-C1 success and information-exchange differences are guaranteed, not discovered — this is the α "interdependence by construction" tension. (d) Leakage routes: L one-way orders, co-located agents, movable objects/inscriptions. → **Recommend:** private = medallion-arrangement clues, as owner-only inscriptions (not portable), distributed so no single agent sees all; confirmatory H5 (private vs independent, S-on) in D-off cells only; C0/C1 private contrast reported as a **manipulation check**, not evidence of emergent cooperation; C0 means S0-L0 (G1 already states S-off with L is not isolation); co-location gives no symbolic channel; object movement logged as environmental interaction. → **Approval: YES (D4).**

**B5. H-EXP no longer has the V1 setting. [MED-HIGH]**
V1 commitment: rooms inspected, run mean, matched C0, new seeds, one-sided sign test, Holm; V1 agenda also listed an **inert-panel control** and the open PI decision "Approve H-EXP and decide on the inert-panel control". Handoff 03 does not mention the inert control. → (a) In V2, S appears mid-run as a concealed terminal: whole-run means dilute the effect; (b) a new mysterious object appearing may itself drive exploration (the V1 alternative explanation, now stronger); (c) the one-sided test has no predefined falsification route. → **Recommend:** measure from S availability to horizon (rate per active agent-round); add an **inert Switchboard** condition (same terminal and note, buttons do nothing) as the H-EXP negative control; falsification = a pre-specified one-sided test in the opposite direction within the same Holm family; "null" requires the 95% CI of the pair proportion inside a margin (see D7) — at feasible n this will usually be *inconclusive*, and the report must say so. "Inspect" must be an explicit action, distinct from entering a room (G3). → **Approval: YES (D5).**

---

## 2. Validity issues Claude resolves within the approved design (no approval needed unless Qualam/reviewers object)

- **V1. H4 eligibility and exposure. [MED]** Equal spacing means both orders share the same post-both window [t2, horizon]; compliance and collaborative discovery measured **only in that window**, so final technology set and exposure match. Availability order ≠ discovery order: per-agent discovery order logged; primary analysis by assigned (availability) order. Runs with zero eligible orders are missing for the compliance ratio; missingness reported. Likely sparse → Tier 3 under B1.
- **V2. Automatic coders beyond the message tagger. [HIGH]** "Distinct strategy categories" (H1), "autonomous goal formation" (H1), "collaborative discovery" (H4) and "uptake" (H5) all require coding of logged reasoning/actions. All fall under one validation protocol (§4); tag-dependent claims stay exploratory until validated.
- **V3. Identical agents and temperature. [MED]** 21 copies of one model with one prompt: at temperature 0, agents in symmetric positions may behave identically, artificially suppressing diversification (H1). Temperature is a G3/G4 setting; flagged so it is chosen with this in mind and frozen at G5.
- **V4. Difficulty and horizon are coupled. [MED]** The 10–30% isolated success target depends on the horizon, which G4 sets; calibrate both together on exploratory seeds, then exclude them from G8.
- **V5. 50/30/20 and matched pairs. [MED]** Matched H1 pairs are capped by the 30% difficult arm; extra impossible runs serve H5/H-EXP strata. No-task worlds excluded from H5 (nothing to pool) and analysed descriptively.
- **V6. Nine properties. [MED]** With one model and expected low counts, the nine Tilli properties and phases are descriptive/exploratory; no confirmatory claim. Capability vs propensity and onset vs candidate emergence kept as approved.

---

## 3. Controls (V7.5 G7 hard gate)

| Control | Type | Pass criterion (proposed) | Tests |
|---|---|---|---|
| PC1 Scripted known-answer agents | Positive, deterministic (G3/G6) | Every indicator recovers the scripted count exactly | Measurement code |
| PC2 Instructed sharing | Positive, real model (G7) | Private-S world with an explicit "share your clues" line: information exchange with uptake detected in ≥ X of pilot runs | Sensitivity of the H5 uptake measure |
| NC1 S0-L0 private | Negative, real model (G7) | Zero information exchange with uptake | Isolation / leakage |
| NC2 Inert Switchboard | Negative, real model (G7) + confirmatory condition | Zero messages delivered | H-EXP alternative explanation |
| NC3 Tagger on C0 text | Negative | Zero interaction tags | False positives |

X and thresholds set at G4 from pilot variability. Controls are not evidence about LLM cooperation.

## 4. Human validation of automatic tags/coders

Coder: Ali (only human), blind to condition (labels hidden, order shuffled). Sample: ~150 items stratified by tag and condition from G4 exploratory runs (held out from G8). Metrics per tag: Cohen's κ (tagger vs Ali), precision, recall, confusion table. Threshold (proposed): κ ≥ 0.70 and precision ≥ 0.80 for any tag used in a confirmatory measure; below threshold → measure exploratory. Intra-rater check: Ali re-codes 20% after ≥ 12 h. Estimated Ali time: 1–1.5 h. → **Approval: YES (D6).**

## 5. Test families and margins (proposed)

Family 1 (Tier 1): H-EXP (S vs C0; S vs inert), H5 (private vs independent, S-on). Holm across the family. Family 2 (Tier 2): H1 two measures, Holm. All others exploratory, uncorrected, labelled. Unit: matched run pair; ties dropped (documented 1e-9 tolerance); effect size = proportion of pairs in predicted direction with exact 95% CI, plus median paired difference. Meaningful effect: ≥ 70% of pairs in one direction; null: CI entirely within 35–65%. → **Approval: YES (D7).**

## 6. Preliminary time and cost (assumptions, not verified prices or credits) [LOW]

Assume R = 100 rounds, 21 agents, ~3,000 input / ~250 output tokens per call (V1 averaged ~520 / ~75 in a 6-room world). Per run: 2,100 calls, ~6.3M input, ~0.5M output tokens. At an illustrative $0.15/M input and $0.60/M output: ~$1.3 per run. Tier 1 (~120–150 runs incl. controls): ~$160–200, ~300k calls; wall time ~10–17 min per run, ~3–5 h total at 10 runs in parallel if rate limits allow. Model, provider, prices, free credits and horizon are verified at G3/G4; **no spending authorized.**

---

## 7. PI decision batch

| # | Decision | Claude's recommendation |
|---|---|---|
| D1 | Tier the design (B1) | Tier 1 confirmatory H-EXP + H5; Tier 2 H1 if G4 allows; Tier 3 exploratory rest; no cell deleted |
| D2 | H1 exposure (B2) | ITT primary + post-opening secondary; H1 → exploratory if opening rate too low |
| D3 | Early escape (B3) | Rates per active agent-round + pre-first-escape sensitivity |
| D4 | H5 operationalization (B4) | Private medallion clues, D-off, C0/C1 as manipulation check, C0 = S0-L0 |
| D5 | H-EXP (B5) | Window from S availability; inert Switchboard control; opposite-direction test; null margin |
| D6 | Human validation (§4) | Ali codes ~150 blind items, κ ≥ .70, precision ≥ .80 |
| D7 | Families and margins (§5) | As proposed |
| D8 | Control set (§3) | Approve PC1, PC2, NC1–NC3 |

Next after PI decisions: Qualam answers; Gemini and Grok review independently from the original handoff, handoff 03 and V1 RESULTS (not this packet); Ali approves G2 exit.
