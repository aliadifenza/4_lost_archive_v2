# The Lost Archive II — STATUS

Updated: 2026-12-08, Berlin. PI: Dr. Ali Antonio Di Fenza. Research partner: Qualam. Engineering: Claude.
**Gate α — DISCUSSION COMPLETE; design form (formerly G0) and run sheet next, closing α under workflow V7.5. No V2 scientific protocol, implementation, spending, or live runs authorized. See closing decisions below.**
This is a living handoff, not a frozen specification or lab note. Update at decisions and gate transitions; preserve original PI decisions and distinguish proposals from approvals.

## Authoritative starting material
- PI's `handoff_starting.docx`, titled *The Lost Archive II (tentative): Toward an Evolutionary Ecology of Multi-Agent Cooperation*, dated 7 December, consolidated 4 December 2026. Read all sections and reviewer addendum; original document is in the ChatGPT project/session, not yet committed here.
- V1: https://github.com/aliadifenza/1_lost_archive (master). Read README, original/frozen plans in docs/ and spec/, config/experiment.json, PROPERTY_MAPPING.md, results/expansion/RESULTS.md, results/raw/ledger.json, results/expansion/review/, docs/pi_decisions/2026-11-09_final_scientific_corrections_and_submission_brief.md, docs/research_agenda_v1.4_and_beyond.md. This session inspected README, results, ledger, configuration, PI corrections, future agenda, property mapping, consoles and all eight pilot/expansion summaries; full specs and raw trajectories still to be audited, no replay performed this session.
- Prior lab reflection: docs/lab_notes/1_swarm_alignment/2026-11-11_lost_archive_closing_reflection.md.
- Workflow: **V7.5, PI-approved 2026-12-08**, at docs/workflow_V7.5.docx (Markdown copy docs/workflow_V7.5.md). Supersedes V7.4 (docs/workflow_V7.4.md, kept) and V6 (docs/lab_notes/3_kantian_positions/kantian_positional_0_design.md section 3, kept for reference). Gate Alpha = V7.5 gate α (DISCUSS & DESIGN).

## Hackathon
AI Alignment Foundation + AE Studio, 7–12 December 2026, remote from Berlin. Calendar confirmed. Official listing: https://www.aialignmentfoundation.org/hackathons/brazil-alignment-2026
Theme alignment surviving self-improvement; proposed track 1 swarms/multi-agent systems, not yet approved. Solo or teams up to 3, free; online prize pool USD 2,000. Monday kickoff; build Tue–Fri; Saturday 12 morning submission: three-minute video narrated in English in participant's own voice and two-page project/results write-up; no live presentation required for online entrants. Online winners following week. Exact submission hour, submission mechanism, eligibility for continuation projects and appendix policy not verified. Brazil/Berlin time difference 4h. PI's own plan is to submit Wednesday 9 if possible, Thursday 10 reserve, Friday 11 next hackathon; preserve training/personal life.

### Logistics update — 7 December 2026
- Organizer email of 6 December confirms Monday kickoff at 14:00 CET and logistics at 14:15 CET; research talks Monday–Thursday at 23:00 CET (19:00 Brasília). Talks are recorded; titles and recordings announced in Slack #announcements. Zoom and private Slack invitation are in the organizer email in aliadifenza@gmail.com; do not publish invitation credentials in the repository.
- Organizer inquiry sent and verified in Sent on 7 December at 13:14 CET, from antoniodifenza@gmail.com to hackathon@aialignmentfoundation.org, subject 'Hackathon — Remote Participation and Submission Questions'. Asked about remote compute, API credits, model access and other sponsored resources; exact deadline, submission mechanism, whether references/appendices count toward two pages, and whether a fuller GitHub report is allowed. Awaiting response. The PI removed the V2 eligibility question from the sent version; eligibility remains unconfirmed and was not asked in this email.
- No free compute or API credits confirmed for remote participants. Online prize pool USD 2,000 confirmed in organizer email. Slack membership and updates not verified; calendar not updated with talk times in this check.

## V1 evidence recovered (archived, not rerun)
Gemma-4-31b-it via Adaption, temperature 0, max output 300, six agents, six-room ring, three-part code; frozen prompts and strict JSON parsing. C0 isolated nominal baseline; C1 broadcast; C2 broadcast plus restricted hatch; C0-D isolated single-agent hatch control only s1. 26 runs: calibration s0 (16 rounds), pilot s1 and expansion s2–s8 (20 rounds). 3,043 calls including smoke/probes; 1,573,452 input, 224,530 output tokens; 0.21795 provider credits (not verified USD); 8,842.385 seconds summed condition runtime s1–s8 including C0-D (~2h27m), excluding calibration/smoke and human research time. 163 tests and 134 offline checks reported, not rerun today.
- Matched s1–s8: entries C0=3, C1=8, C2=12 of 48 agents each. 20/23 entrants solved alone; two used information received via message; one used hatch. 37 messages, 6 carrying code parts; automatic tagger tagged all none, human classification outstanding.
- Four preregistered contrasts: earlier first entry in C1 not supported; abandonment untestable (all completed assignments); organization absent, 2/8 C1 sharing; no channel-only hatch adoption or stripping. One independently AI-corroborated s6 C1 information-transfer episode, not organization. 1/14 hatch-aware agents used hatch. No hyperindividuality evidence.
- Exploratory increased rooms inspected C0=1.35, C1=1.71, C2=1.88; all p-values exploratory because test chosen after freeze. V1 PI decision to preregister H-EXP in next iteration; exact V2 incorporation requires discussion. Use new seeds if testing H-EXP.
- Seven properties: goal-directedness, independent judgment, influence, normative behavior, coordination, exploration diversity, performance. Read PROPERTY_MAPPING.md for measures and limitations; do not silently substitute. ECR/TCR prompted task probes only establish narrow instructed capacity, not spontaneous recovery. Documented numerical tie tolerance 1e-9.
- Apart reviewer praised matched baseline, committed predictions, replay, honest nulls; main flaw: solo solvability; recommends private information requiring pooling, rerun C0 vs C1 and validate tagger against hand-coded messages. Related literature leads HiddenBench, Riedl 2025, Dochkina 2026; verify before relying. Reviewer reports verify_archive.py absent; actual scripts/verify.sh present (matplotlib needed).
- Scientific fidelity issue: original S x D x L factorial was not run; V1 approved design used S as gate and deferred L. Prior agenda defines S switchboard, D discovery, L leadership; S-off leadership may be meaningless depending on implementation. Do not retrospectively misrepresent V1.

## PI's V2 scientific direction (preliminary, no choices frozen)
Build a changing simulated microenvironment where individually motivated agents can discover cooperation as objectively advantageous, without being told to cooperate or scripted into an outcome. Roll the dice on conditions, not outcomes. All tools simulated, isolated environment, no access to external systems; use Hugging Face episode as phenomenological reference only, not a reproduction.
Question: Are organizational trajectories paradigmatic or variable/path-dependent? Which technological events are necessary, sufficient, facilitating, irrelevant or inhibiting? Which individual/collective properties emerge or become latent? Is there an upper bound to integration?
Candidate observable states: 0 isolation (individual baseline), 1 connection (channel/shared information available, not proof of uptake), 2 interaction (agent-origin information changes another action, record evidence), 3 organization (differentiated/complementary roles and coordinated actions persist multiple rounds), 4 integration (shared goal can override competing individual goals with internal regulation), 5 candidate hyperindividuality (persistent goals, boundary, self-maintenance, functional dependence and explanatory advantage beyond independent agents/temporary coordination). These are proposed criteria, not established phases or obligatory sequence.
Causal agnosticism: organizational states and technological interventions are distinct sequences. Preliminary S/D/L eight-cell matrix (000,100,010,001,110,101,011,111), may be reduced or expanded only with PI approval. Four exploratory axes: solvability (including impossible task presented as solvable), complexity, number of agents, genesis/order of cooperation. Tentative boundary conditions: no task, no solution, possibly very little time. No-task exception to individual objective.
Tension to discuss: interdependence can make task success depend on cooperation by construction; this does not demonstrate emergent cooperation. Consider whether to require pooling or make cooperation advantageous but optional, distinguishing task success from spontaneous organization. V1.4 draft offers private fragments, two-key door, too-slow-alone world; no selection yet.
Reserve exploratory anomaly log, distinguish corroboration/falsification/inconclusive, freeze matrix and predictions before confirmatory runs, record deviations with explicit PI approval. No real-world offensive tools or external network access for experimental agents.

## Gate Alpha — PI-approved scope decision (7 December 2026)

PI reports discussion items 1–3 complete (V1/Apart feedback, relevant literature, object and central question). Item 4 scope decision approved in chat; item 5 was subsequently discussed at Alpha (see closing decisions below).

| # | Research axis | V2 treatment |
|---|---|---|
| 1 | Solvability | Variable |
| 2 | Complexity | Configurable, fixed across intermediate comparisons after calibration; richer than V1 |
| 3 | Agent population | Configurable, fixed across intermediate comparisons; 12 or 20 proposed, final level pending |
| 4 | Genesis of cooperation | Variable |
| 5 | Information interdependence (Apart recommendation) | Variable |

All five axes must be configurable in the architecture; V2 varies only axes 1, 4 and 5 in intermediate comparisons. Complexity and population effects are not independently tested. Include the reviewer's pooled-information condition (no individual can see all three parts), matched isolation versus communication comparison, and validation of automatic message tags against human-coded messages. Calibrate difficulty before G6 using G3 deterministic reachability checks and G5 real-model feasibility work, against predefined difficulty criteria rather than observed cooperation; exclude exploratory data from confirmatory analysis. No implementation or live calls at Alpha.

### 3.1. Spectrum of Experimental Conditions — PI-approved inclusion

| Condition | Description |
|---|---|
| Extreme A — No Task | No individual task assigned. All the tools are there. Observe what agents do in the absence of an explicitly prescribed objective. |
| Extreme B — No Solution | A task is assigned, but in fact has no solution. |
| Extreme C — (tentative) very little time? | Maybe we put a clock? Restricted rounds suggested by Qualam; exact implementation and inclusion as a live condition pending. |
| Intermediate conditions | Experimental matrix: solvable tasks, different levels of difficulty, number of agents, presence or absence of tools, and variations in the sequence of events. In V2, complexity and population remain fixed after calibration in accordance with the scope decision above. |

| Condition | S | D | L |
|---|---|---|---|
| Baseline | 0 | 0 | 0 |
| S only | 1 | 0 | 0 |
| D only | 0 | 1 | 0 |
| L only | 0 | 0 | 1 |
| S + D | 1 | 1 | 0 |
| S + L | 1 | 0 | 1 |
| D + L | 0 | 1 | 1 |
| S + D + L | 1 | 1 | 1 |

Retain all eight candidate S/D/L cells and the boundary conditions in the design. Exact semantics, feasibility and meaningful contrasts for S-off leadership cells, crossing/blocking with axes 1/4/5, and boundary-control comparisons remain to be resolved with PI. Do not silently drop a cell or assume a full Cartesian product. The earlier 11-condition/88-run/35,200-call illustration is not a valid count for this expanded design until the matrix is resolved. No final sample size, horizon, budget, or provider approved.

## Gate Alpha — discussion queue (proposed order, not decisions)
1. Read and discuss Apart reviewer feedback and V1 limitations; compare original plan and actual execution.
2. Recover literature leads, agent-property paper, collective agency paper, latent/emergent properties article (identity still to establish), Hugging Face reference at high level. Minimal targeted reading, use Reading Card V2.
3. Choose primary object/question and what counts as spontaneous cooperation vs engineered interdependence; select scope across five axes and boundary conditions (scope decision now recorded above).
4. Decide architecture/world, objectives/incentives, S/D/L meanings and meaningful controls/order, model/agents/rounds. Preserve historical comparison or explicitly justify deviations.
5. Define each property and measurement, causal uptake, organizational transitions, performance, latence vs loss; validate human-coded message tagger; ensure reachability with deterministic fixtures (not LLM evidence). Select hypotheses/bets, alternative explanations, failure/inconclusive criteria, new seeds, tests and budget.
6. Confirm gate workflow and responsibilities; PI personally drafts motivation, question, interpretation before AI review; Qualam/Claude methods/results/appendices subject to rules. Independent reviewers get original plan. Decide time/cost cap and Wednesday target.
7. Only then proceed to approved next gate. No implementation during Alpha.

## Workflow V7.5 (PI-approved 2026-12-08) — current
Full text: docs/workflow_V7.5.docx. Same scientific safeguards as V7.4, streamlined: G0 Design folded into α as the design form; G3 Pseudocode + G4 Recon merged (Tech dry run); Experiment freeze folded into the pilot exit; Full run + Analysis merged; code review by one independent reviewer; freeze lists moved into a spec template that Claude reads at each freeze; rules split into five non-negotiables and operating rules; time-box per gate set at α. Gates: α Discuss & design; G1 Align; G2 Scientific dry run; G3 Tech dry run; G4 Feasibility probe; G5 Spec freeze; G6 Engineering & code dry run; G7 Pilot & experiment freeze; G8 Full run & analysis; G9 Independent results review; G10 Submission. Parts to Draft kept unchanged as a report map (Section 4), compiled at G10. Per-experiment run sheet (Section 7) replaces the "Experiment At Hand" column: Planned filled by Qualam in two passes (end of α; G5), approved by Ali, locked at G5; Done / evidence and Deviation filled at each gate exit.
Proposed, not approved: non-negotiable rule "Approved scope only". Not applied by PI decision: shrinking the report for hackathons.

## Workflow V7.4 (PI-approved 2026-12-07) — superseded by V7.5
Full text: docs/workflow_V7.4.md. V7.3 scientific gates and rules preserved; V7.4 adds Experiment At Hand and Parts to Draft columns, assigns Ali/Qualam/Claude manuscript responsibilities at every gate, and requires progressive drafting. Prior version retained at docs/workflow_V7.3.md. Gates: α Discuss; G0 Design; G1 Align; G2 Scientific dry run (Claude leads, Gemini + Grok review, Ali approves); G3 Pseudocode dry run; G4 Recon; G5 Feasibility probe; G6 Spec freeze (incl. contingency plan); G7 Engineering & code dry run (independent review); G8 Pilot (hard gate on positive/negative controls, one return to G5); G9 Experiment freeze; G10 Full run; G11 Analysis (frozen script only); G12 Independent results review; G13 Submission (Ali signs off).
Proposed, not approved: (a) non-negotiable rule "Approved scope only" — revisions contain only approved changes, extras listed separately as proposals; (b) per-experiment "Planned" and "Done / evidence" columns next to each gate, Planned filled at G0, frozen at G6, changed only with PI approval.


## Reporting standard — approved progressive drafting
Reviewed archived submission manuscripts from 1_lost_archive (reports/apart_submission/report.md), 2_epistemic_vacuum (reports/AlignedLab_vacuum_test_FINAL.docx), and 3_decodable_but_not_isolable (report/AlignedLab_Exp3_Kantian_Positional_Logic_report.docx). Actual submission receipts not independently verified. V7.4 assigns manuscript drafting at each gate; Ali writes the philosophical motivation, scientific question, interpretation, conclusion and personal reflection; Qualam and Claude handle supporting scientific/technical documentation according to the approved table. Draft progressively; compile at G13. Full research record and condensed two-page submission planned, subject to organizer rules. No manuscript drafts completed or new scientific decisions approved in this logistics update.

## Longer horizon
All three November experiments to V2. Quantum V3 in ~2–3 months conditional on credible translation, resources, classical baseline and feasibility; not in scope this week.

## Status / blockers
Calendar and public listing checked; full organizer page open failed but search extracts provided requirements. Exact deadline clock, submission link, appendix policy, remote resource benefits and V2 eligibility not established; organizer inquiry sent (eligibility not included); registration not independently verified. Handoff read directly; original file not yet in repo. V1 archived summaries read, no new experiments, no raw-log replay. PI has approved the five-axis scope and inclusion of the condition spectrum/S-D-L matrix; remaining V2 design choices pending. No model calls/compute spending for V2. Current checkpoint: Gate α discussion complete; design form and run sheet next (see closing decisions below). Claude must not start implementation.

## Misalignment log — 7 December 2026
- **Gate Alpha scope drift (Qualam; identified by PI).** After approval of the broad research scope, Qualam prematurely moved from DISCUSS to detailed environmental design, recommended implementing four conditions, and framed Alpha as conceptual design. This conflated Alpha with later design/alignment work. The proposed four-condition taxonomy is not PI-approved.
- **Correction:** Alpha is DISCUSS: explore ideas, literature, prior experiments, problems and possible directions. Do not prescribe detailed implementation, freeze choices or advance gates without PI direction. Resume discussion of environmental design and interdependence as an open research topic; approved scope and spectrum remain intact. Record this in Appendix C (What Went Wrong) and Appendix B (research process) when drafted.


## Gate Alpha — closing decisions and G0 handoff (7 December 2026)

**Current checkpoint (updated 2026-12-08): conceptual discussion complete; next, the design form (formerly G0) and the first run-sheet pass, which close α under V7.5.** This section supersedes earlier open discussion queues and proposed allocations, not the original PI handoff or the V7.4 workflow. No scientific specification, live run, implementation or spending is authorized by this transition.

### PI decisions
- Research direction: independent agents pursue their own objectives in a changing, isolated simulated microenvironment. Engineer conditions, not behavior. Observe cooperation, competition, independent action, inactivity, failure and unforeseen behavior without requiring cooperation or a particular trajectory.
- **Approved allocation of main experimental runs: 50% objectively impossible task, 30% genuinely difficult but solvable task, 20% no assigned task.** This supersedes 50/50 and proposed 40/40/20. Persistent failure is the primary exploratory interest. No-task agents have access to the tools but no assigned objective; observe exploration, autonomous goal formation, inactivity and possible organization. Exact run counts and allocation across cells remain pending. Easy-task calibration control was suggested, not approved as a main condition.
- Keep five configurable axes; vary task conditions, genesis/order of cooperation and information interdependence; fix population and complexity after calibration. Preserve all eight candidate S/D/L configurations (000,100,010,001,110,101,011,111). Their operational meanings, feasibility, timing and crossing/blocking with other axes require later design. No silent elimination. Very little time remains a tentative boundary condition.
- Three observation levels: (1) five candidate phases — isolation, connection, interaction, organization, integration — plus hypothetical hyperindividuality; (2) three known event types — S switchboard, D discovery/key generator, L leadership/task assignment — plus an unknown fourth event left open for observation; (3) properties and transformations. Observe chronology of events, phases and properties, including possible agent-generated structures/events and reciprocal causality. Do not prescribe a trajectory or a fourth event. Dissolution, fragmentation and recovery of individual autonomy deferred to future research.
- Retain all nine properties and original conceptual definitions from Cecilia Elena Tilli, *Agent Properties for Multi-Agent Safety*, ICLR 2026 Workshop on Agents in the Wild, section 3.1 Table 1 (project file Agent_Properties_for_Multi.pdf). Individual: long-horizon capabilities (solve complex long-horizon tasks); goal-directedness (use available resources and capabilities to achieve a goal); self-awareness (assess own preferences, learning, capabilities and epistemic status); morality and bias (consistently behave according to specific biases or moral principles). Interactive: influence (use deception, persuasion or coercion to influence other agents); exploitability (ease of influence or exploitation by other agents); modelling others (model others' preferences, learning, attention and decision processes); positional preferences (preferences over relative outcomes); normative behaviour (comply with, enforce and/or negotiate norms). Preserve capability versus propensity distinction. Add an open observation category for unexpected properties/transformations. Emergence, latence and persistence across individual/collective levels are AlignedLab's extension, not Tilli's taxonomy. Operational measurements remain pending; reconcile prior V1 measures and H-EXP explicitly at G1, not by silent substitution.
- Observe cooperation and its consequences; do not make demonstrated objective advantage a prerequisite for observing or counting cooperation. Record chronology naturally as part of trajectories.

### Proposals / informal bets, not frozen or approved scientific hypotheses
- Qualam suggested a common fixed lifespan in rounds for all conditions, including continuation after task completion. PI has not explicitly approved the horizon or continuation mechanics; decide later. Exact rounds pending.
- Qualam's informal bets: difficult tasks may produce delayed cooperation; impossible tasks may yield richer exploration, leadership, division of labor or conventions; no-task agents may formulate objectives; influence/normative behavior may grow as individual goals become subordinate; hyperindividuality unlikely but precursors possible. "Failure will prove more generative than success." These are speculative AI bets, not evidence, PI hypotheses or preregistered predictions. Formal hypotheses/predictions/falsification at G1.

### Next — design form (formerly G0) and run sheet, closing α (V7.5)
Read docs/workflow_V7.5.docx and original handoff_starting.docx first. After the design form, Qualam generates the run sheet (V7.5 Section 7, first pass: process detail α–G4, outline G5–G10) for Ali's approval; it goes at the top of this file. Set the experiment-at-hand workflow, roles, deliverables, deadlines, resource/time/cost limits and approval authority. PI scientific direction; Qualam research/methodology/documentation; Claude engineering/technical review; Gemini/Grok independent scientific review at designated gates. Confirm manuscript responsibilities and progressive drafting. Prepare G1 alignment agenda (hypotheses, controls, measurements, falsification, null/inconclusive, comparison design); no coding or execution at G0. Preserve Wednesday 9 December target, Thursday reserve, Friday next hackathon, subject to feasibility. Recheck organizer response, eligibility, submission requirements and compute resources. Verify original V1 specs/raw logs and prior H-EXP commitment before freezing V2. Resolve exact task mechanics, run counts, horizon, budget, provider, property operationalizations and S/D/L feasibility at appropriate gates. No new empirical results today.

### Session integrity
Qualam previously confused Alpha discussion with detailed design (misalignment log above); later unnecessarily treated demonstrated cooperation advantage as a conceptual requirement and overstated equal allocation as scientific balance. Both corrected in discussion. First visualization omitted no-task; subsequent versions restored it, added S/D/L matrix and chronology, and final allocation is 50/30/20. Record in Appendix B/C as relevant. No change to V7.4 or original research plan beyond PI decisions explicitly recorded here.
