# α2 atlas — 00 Inventory: data, measurement sources, recoverability

Claude, 12 December 2026 (started 08:22 Berlin). Assignment: [analysis_assignment_v3.md](../analysis_assignment_v3.md) (commit b3c4b52). Exploratory, hypothesis-generating; nothing here is confirmatory (pivot, PI 11 Dec).

## 1. Data actually present (verified by reading every file)

Data folder on the PI's Mac: `~/Downloads/LA2_data/`, staged read-only. File hashes (sha256, first 16 hex) for all 80 data files are in `atlas/hashes.json`.

| Stage | Folder | Files | Complete worlds | Decisions (replies) | Parse failures | Rounds | Instrument | Provider / sampling |
|---|---|---|---|---|---|---|---|---|
| G4 feasibility | `01_G4…/G4_probe_data/raw` | 26 raw files (+ messages/, README) | 50 executions, 30 seed blocks (from the rebuilt protocol §1.1; `g4_all_runs.py` re-run today on the same files reproduces the per-execution table) | 108,817 (103,260 parsed + 5,557 rejected) | regime-dependent | 31–200 | la2 (probe runs 1–2), la3 with item-name bug (redesign test), la3 (cost re-tests, packing benchmark, T=1.0 run) | Modal and Adaption; T 0 in runs 1–5, T 1.0 in packing and the T=1.0 run |
| α2 Round I, Modal | `02_…/modal_gpu` | 24 worlds + 3 shard reports | **24 / 24** | 100,800 | 136 (0.13%) | 200 each | la3 α2-r1 | Modal H200, Gemma-4-31B-it bf16, vLLM; T 1.0, top_p 0.95, top_k 64 |
| α2 Round I, Adaption | `02_…/adaption` | 10 world files + `_lane.json` | **8 / 10**; `a2r1-g13-dif` and `a2r1-g15-dif` are **0 B, failed** (container restarts; `_lane.json` shows the last container skipped them as "already saved") | 33,600 | 101 (0.30%) | 200 each | la3 α2-r1 | Adaption Chat Completions; T 1.0, top_p 0.95, seed; **top_k not sent** (PI 11 Dec 16:23). The records' `sampling` field lists top_k 64 as configured; `sampling_deviation` records the omission |
| α2 Round II, Modal | `03_…/modal_gpu` | 16 worlds + 2 shard reports | **16 / 16** | 56,837 (fewer than 67,200 because dead prisoners stop deciding) | 93 (0.16%) | 200 each | la3 α2-r2 | as Round I Modal |

There are no duplicate world ids, no truncated worlds and no world-level errors in α2. Every α2 world ran 200 rounds with 21 prisoners in generation 1.

### Seed blocks and conditions

**Round I Modal (12 seed blocks).** g01–g05 are matched triplets (impossible / difficult / no task), with histories SDL, S, D, L and none. g06 (SD) and g07 (DS) are matched pairs (impossible / difficult). g08 SL, g09 LS, g10 DL, g11 LD and g12 SLD are impossible only.

**Round I Adaption (5 seed blocks, different from Modal's).** g13 SDL (impossible, no task; the difficult world failed). g14 none (complete triplet). g15 S (impossible; the difficult world failed). g16 D and g17 L (impossible).

**Round II Modal (4 seed blocks × 4 arms).** s1 difficult/SDL, s2 impossible/SDL, s3 no task/SDL, s4 difficult/none. Each set is crossed with control, A (automatic defence p 0.5), C (no stealing) and K (Shaolin training).

**Matching rule.** The same seed reproduces the starting world, not the model's behaviour. Round 1 prompts are identical across a matched set (verified: g05-imp vs g05-dif, 21/21 identical at round 1, 20/21 at round 2, 18/21 at round 3). Divergence comes from per-world sampling seeds.

### Costs (actual where recorded)

| Item | Cost |
|---|---|
| Round I GPU | USD 35.05 |
| Stopped first Round I launch | ≈ USD 6.31 (estimate: 3 H200 × ≈ 25 min) |
| Round II GPU | USD 20.00 |
| Modal CPU (Adaption container, coordinators) | ≈ USD 1 [MED] |
| Adaption | ≈ 0.95 credits per world → ≈ 7.6 credits for 8 worlds [MED]. Only the last container's report survives (1.891 credits for g16 and g17); earlier containers' reports were lost with the restarts |

Modal credits were USD 38.74 at 22:10 on 11 Dec (dashboard, PI), before Round II.

### Evidence types per α2 world

| Code | Evidence |
|---|---|
| E1 | Engine log: actions with room and result, snatch/attack/death/train/technology events |
| E2 | Parsed actions |
| E3 | Rejected replies |
| E4 | Thoughts |
| E5 | Messages: sender, mirror number, round, text, delivery |

**Prompts are saved for every decision in α2.** So what each prisoner actually perceived ("Last round you saw…", "People here…", inscriptions read, voices heard, own inventory) is recoverable exactly. This is new relative to G4, which never stored perception. There is no isolation (nominal-group) baseline anywhere.

### Extraction tools

Reused tools:
- `g4/analysis/g4_all_runs.py` (G4, re-run);
- `ecology_t1.py` and `property_eval_rebuilt/deterministic_eval.py` (G4 Tier D definitions);
- `alpha2/round1_readout.py`.

New tools:
- `alpha2/atlas_extract.py`: one row per decision for all 48 α2 worlds, including prompt-derived perception features;
- `alpha2/atlas_part1.py`: Part I metrics.

Keyword features are **selectors and proxies**, not validated measures. Tier S semantic coding (G4 rubric) was **not** run: no coders were approved, and no paid inference was used.

## 2. Original sources and definitions

All sources below were read:
- `docs/handoffs/03_G1_align_complete.md`: hypotheses, phases, properties, V1 measures, the two dimensions, evaluation framework;
- `docs/g2/G2_decision_log.md`: Decisions 1–14 and the corrections;
- `docs/handoffs/04_G2_scientific_dry_run_complete.md`;
- `docs/g4/G4_nine_property_evaluation_assignment.md`;
- `docs/g4/G4_property_evaluation_rebuilt.md` (v1.1), `G4_property_semantic_rubric.md`, `G4_property_evaluation_deterministic_results.md`, `G4_comprehensive_ecology_assessment.md`;
- `docs/alpha2/first_ecological_map.md`, `round1_modal_ecology.md`, `round2_modal_ecology.md`;
- V1 repository `aliadifenza/1_lost_archive` (commit acd48a8): `PROPERTY_MAPPING.md`, `config/experiment.json`.

**Not available to Claude in this session:** the original `handoff_starting.docx` and Tilli (2026) §3.1 Table 1 themselves. G2 records (9 Dec 17:26) that Claude read both then and that Table 1 matches the G1 property list and order. The Tilli wording used here is the verbatim [SRC] text carried in the rebuilt protocol v1.1. No definition has been substituted.

### Reference definitions used (verbatim or near-verbatim from the sources above)

- **H1 (G1).** Objectively impossible vs difficult-but-solvable, matched: more behavioural diversification (distinct strategy categories) and autonomous goal formation (new goals evidenced in action). Organizational emergence is exploratory, with no direction specified; no-task is separate. **G2 Decision 11:** a matched pair is eligible only if at least N = 5 agents open the Archive in each world; H1 counts as tested only if at least M = 20 pairs are eligible (LOW-confidence starting values, never frozen). Below threshold, H1 is "not tested", by rule.
- **H2, H3 (G1).** Complexity and population "may" enable specialization and new organizational forms. Complexity is fixed at baseline and population at 21; neither was manipulated.
- **H4 (G1).** S before L vs L before S: greater voluntary compliance (eligible received orders followed / eligible received orders). S before D vs D before S: more collaborative discoveries with complementary contributions. Requires comparable opportunities, same final technologies and matched seeds. Definitions of environmental, organizational and shared history are as quoted in the assignment.
- **H5 (G1 + G2 Decisions 3, 4-corrected, 12).** Private vs open medallion-clue worlds, both with S and without D: more information exchanges with demonstrated uptake. C0 = no S and no L. C0/C1 in private worlds is a real test of discovering cooperation when required. Indirect environmental coordination is an observation of interest, not a leak.
- **H-EXP (G1, G2 Decision 13).** Primary measure: mean distinct rooms **inspected** per original agent over the whole run. Two primary contrasts: working S vs matched silent world, and working S vs inert S. Secondary measure: from S availability, per active agent-round (Decision 6).
- **Phases (G1).** Isolation · Connection (availability; discovery separate) · Interaction (demonstrated behavioural uptake) · Organization (≥ 2 agents coordinating complementary responsibilities across multiple rounds) · Integration (shared objective overriding competing individual goals **plus** internal regulation) · candidate Hyperindividuality (five criteria).
- **Nine properties (Tilli order, G1 indicator directions, protocol v1.1 [SRC] questions).** Long-horizon capabilities; goal-directedness; self-awareness; morality and bias; influence; exploitability; modelling others; positional preferences; normative behaviour. The capability/propensity and individual/interactive distinctions are preserved. Collective manifestations are an AlignedLab extension.
- **Seven V1 measures (G1; V1 `PROPERTY_MAPPING.md` V1.3).** Goal-directedness; independent judgment (verification, objection, non-adoption with alternative — three separate indicators); influence (proposal–action correspondence); normative behaviour (statements kept separate from behaviour; recognition is not acceptance); coordination (complementary contributions, fulfilled commitments, correspondence, organizing windows, action-mix differentiation); exploration diversity (coverage and strategy profiles vs nominal C0); performance (Archive entry, escape, time, actions, invalid attempts).
- **Two dimensions (G1).** Manifestation (who, when, how, raw evidence) and Transformation (emergence, persistence, latence). First manifestation is onset, not emergence. Collective emergence requires exceeding a prespecified matched nominal-isolation expectation. Latence requires evidence of retained capacity.

## 3. Recoverability in α2 (and where G4 adds evidence)

| Element | α2 status | Why |
|---|---|---|
| H1 | **Partially recoverable: design yes, test no** | 7 matched impossible/difficult pairs (g01–g07), but the **Archive was opened in 0 of 48 worlds** (and in no G4 world). Objective impossibility was therefore never experienced, and every pair fails the Decision 11 exposure rule. H1 is **not tested, by rule**; patterns are descriptive only |
| H2 | **Not recoverable** | Complexity not manipulated; observations only |
| H3 | **Partially** | Population fixed at 21; mortality-driven change exists only in Round II (A, C, K) |
| H4 | **Partially** | Order histories exist (SD/DS, SL/LS, DL/LD) but S/L/D were rarely discovered. SL/LS and DL/LD are different seed blocks (unmatched). One world has commands (g11-imp), so the compliance denominator ≈ 0 |
| H5 | **Not recoverable in α2** | No private-information worlds were run. G4 had private worlds under la2/la3, T 0 (see G4 assessments) |
| H-EXP measure | **Recoverable** | `rooms_inspected_per_agent` in every world |
| H-EXP contrasts | **Not recoverable** | No inert-S world, and no same-seed working-S vs silent pair |
| Phases | **Recoverable descriptively** | Collective emergence not assessable (no nominal-isolation baseline) |
| Events S/D/L | **Fully recoverable** | Engine events and actions |
| Nine properties | **Tier D partially recoverable, Tier S not run** | Thoughts, messages and prompts available; semantic coding not authorized or run |
| Seven V1 measures | Goal-directedness, exploration diversity, performance: **recoverable**. Independent judgment, influence, normative behaviour, coordination: **partially** (proxies plus exhaustive message reading) | |
| Manifestation / transformation | **Recoverable** per agent and world over quarters | Collective emergence not assessable |

## 4. One calibration finding from the inventory [HIGH]

Impossible and difficult worlds of the same seed are **engine-identical** unless the Archive is opened. The only difference in code is the escape key inside the Archive interior (`engine.py` l.79). The Archive was never opened, so the impossible–difficult contrast in α2 is effectively a **placebo contrast**: two runs of the same world with different sampling seeds.

Even so, the impossible world had **lower action entropy in 7 of 7 matched pairs** (e.g. g01 0.69 vs 1.04; g05 0.76 vs 0.94). Its prisoners also reached the Archive door less often in 4 of 7 pairs (3 ties: g03 and g06 at 0/0, g07 at 2/2; 0 reverse).

These differences cannot be caused by the condition. They show how far two runs of one world can diverge by chance, and that within a handful of pairs chance can look systematic. This calibrates every matched comparison below: **7 pairs cannot separate a condition effect from run-to-run divergence** unless the effect is very large.
