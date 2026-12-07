# AlignedLab — Workfuckingflow V7.4

**Role rule:** nobody verifies their own work alone.

**Principles:** Scientific honesty · Reproducibility · Experimental control · Efficiency.

| Gate | Name | Required outcome | Owner / Review | Experiment At Hand | Parts to Draft |
|---|---|---|---|---|---|
| α | DISCUSS | What the hell are we doing here? Explore ideas, literature, previous experiments, problems and possible directions. | Ali + The boys | | | **Ali:** Introduction (philosophical genesis and motivation). **Qualam:** Cover; Related Work (initial literature). **Ali + Qualam:** Appendix A — From Philosophy to Measurement. |
| G0 | DESIGN | Agree on workflow, roles, deadlines, resources, budget limits, stopping rules, authority boundaries and independent reviews. | Ali + Qualam | | | **Qualam:** Appendix B — Research Process & Human–AI Collaboration (workflow, roles, responsibilities). **Qualam + Claude:** Appendix E — Resources & Costs (planned). |
| G1 | ALIGN | Philosophical question → scientific hypothesis → measurable objectives, scope and predictions → define falsification, corroboration, null and inconclusive conditions. | Ali + Qualam | | | **Ali:** Introduction (scientific question and relevance). **Ali + Qualam:** Hypotheses, predictions and falsification criteria; Appendix A (operational definitions). |
| G2 | SCIENTIFIC DRY RUN | Verify question → scientific problem → operational variables → measurements → controls → falsification. Challenge measurement validity, confounding variables and alternative explanations. **Specify a positive control (known effect the measurement must detect) and a negative control (no effect expected).** Estimate costs and time. | **Claude leads (independent of G1 authors); Qualam answers;** Gemini + Grok review; Ali approves | | | **Qualam:** Related Work (research gap); Appendix B (scientific review); Appendix G — Ethics & Dual-Use Considerations. **Qualam + Claude:** Methods (variables, measurements, controls). |
| G3 | PSEUDOCODE DRY RUN | Translate the scientific design into pseudocode. Manually simulate deterministic test cases and compare outcomes against expected results. | **Claude writes; Qualam checks fidelity to G1** | | | **Claude:** Appendix D — Technical Specifications & Reproducibility (pseudocode, deterministic tests and expected outcomes). |
| G4 | RECON | Verify repositories, model files, Modal, Adaption, previous infrastructure and technical feasibility. Refine time and cost estimates. GO / CONDITIONAL GO / NO-GO. | Claude | | | **Claude:** Methods (models and infrastructure); Appendix D (technical requirements). **Claude + Qualam:** Appendix E (refined estimates). |
| G5 | FEASIBILITY PROBE | Time-boxed real-model test: validate measurement sensitivity, constructibility of controls and variability for sample-size planning. Exploratory data only. Genuine null results are acceptable. **If a probe finding changes the hypothesis, reopen G1, not just G6.** | Claude executes; **Qualam interprets;** Ali decides and approves changes | | | **Qualam + Claude:** Methods (feasibility assessment); Appendix C — What Went Wrong. **Claude:** Appendix F — Supplementary Results (exploratory findings). |
| G6 | SPEC FREEZE | Freeze scientific protocol, hypotheses, predictions, model, data, interventions, controls, sample size, analysis plan and acceptance criteria. Separate exploratory from confirmatory data: **prompts, items and seeds used in G5 or G8 are excluded from the G10 confirmatory run.** **Freeze a contingency plan with predefined responses to: control failure, run crash or budget overrun, near-zero or ambiguous effect, and spec gaps found during implementation.** Commit the versioned specification. | **Qualam drafts; Claude confirms every item is implementable;** Ali freezes | | | **Ali + Qualam:** Finalize Hypotheses. **Qualam + Claude:** Finalize scientific Methods. **Claude:** Appendix D (frozen protocol and contingency plan). **Ali:** Approves freeze. |
| G7 | ENGINEERING & CODE DRY RUN | Implement frozen specification. Verify fixtures, shapes, intervention isolation, metrics, seeds, reproducibility and protocol fidelity. **Implement the full analysis script and test it on synthetic data with known answers.** Map every scientific requirement to its implementation and corresponding test. | Claude implements; Gemini + Grok independently review | | | **Claude:** Methods (implementation); Appendix D (code, analysis script, verification tests). **Qualam:** Appendix B (independent review). |
| G8 | PILOT | Small real-model experiment using the completed implementation. Verify controls, measurements and reliability against predefined pass/fail criteria. Positive scientific results are not required. **Hard gate: the positive control must detect its effect and the negative control must show none. If either fails, return to G5 once. A second failure stops the experiment, which is reported as a measurement failure (a legitimate negative result).** | Claude + Qualam | | | **Claude + Qualam:** Methods (pilot validation); Appendix C (failures and corrections). **Claude:** Appendix F (control and pilot results). |
| G9 | EXPERIMENT FREEZE | Freeze tested code, **analysis script**, model revision, datasets, seeds, configurations, dependencies, execution commands, raw-data format, hashes and Git commit. Verify consistency with G6. | Claude + Qualam | | | **Claude + Qualam:** Finalize technical Methods. **Claude:** Appendix D (frozen configuration, hashes, seeds, dependencies and reproduction commands). |
| G10 | FULL RUN | Execute approved experiment. Preserve raw evidence, every run, failure, retry, deviation, execution log and actual expense. Apply predefined stopping rules. | Claude | | | **Claude:** Results (execution record). **Claude + Qualam:** Appendix E (actual costs and time); Appendix C (failures and deviations). **Ali:** Human research time. |
| G11 | ANALYSIS | **Execute the frozen analysis script unchanged** for predefined comparisons, effect sizes, uncertainty and visualizations. Any additional analysis is labelled exploratory. Report limitations. | **Claude runs the frozen script; Qualam interprets** | | | **Claude + Qualam:** Results (statistics, figures, hypothesis verdicts). **Ali:** Discussion (initial interpretation and limitations). **Claude:** Appendix F (supplementary analyses). |
| G12 | INDEPENDENT RESULTS REVIEW | Independently challenge evidence, reproducibility, interpretations and claims against the original frozen protocol and raw data. Preserve disagreements. | Gemini + Grok; Ali resolves | | | **Ali:** Finalize Discussion; Conclusion. **Ali + Qualam:** Future Work. **Qualam:** Appendix B (independent reviews). **Qualam + Claude:** Appendix C (disagreements and corrections). |
| G13 | SUBMISSION | Final README, report, reproducible repository, visual demonstration, limitations, AI contributions and verified submission. | Team; Ali signs off | | | **Qualam:** Abstract; Author Contributions; References. **Claude:** Code and Data. **Ali:** Appendix H — Moving Forward: What I Understood. **Qualam:** Independent learning assessment. **Team:** Consolidate, revise, verify and submit the complete document. |

## Non-negotiable rules

| Principle | Operational rule |
|---|---|
| Honesty | Never conceal negative results, failures, disagreements or deviations. |
| Reproducibility | Preserve everything necessary to reconstruct the experiment. |
| Control | No gate passes without satisfying its acceptance criteria. A null result counts only if the positive control passed. |
| Scientific fidelity | Substantive scientific changes require PI approval and reopening the affected gate. Preserve previous versions. |
| Data separation | Exploratory data (G5, G8) never enters the confirmatory analysis (G10–G11). |
| Independence | Reviewers receive original specifications and relevant evidence, not merely our interpretations. |
| Efficiency | Minimum adequate models, compute, expenditure and bureaucracy. |
| Engineering autonomy | After G6, anything that does not change the science (memory, batch size, retries, bugs, refactors) is Claude's decision and never reaches Ali. Logged in status.md. |
| Decision batching | After G6, scientific questions not covered by the contingency plan are collected and brought to Ali in one decision round per day. |
| Loop limit | If the G8 controls fail, return to G5 once. A second control failure ends the experiment and is reported as a measurement failure (a legitimate negative result). |
| Continuity | Maintain status.md as the living record of decisions, progress, deviations, blockers and next actions. |

## Changes from V7

1. **G2 / G8 — controls:** positive and negative controls specified at G2 and made a hard pass condition at G8. Reason: a null result is uninterpretable if the measurement cannot detect a known effect (lesson from Experiments 2 and 3).
2. **G5 / G6 — data separation:** probe and pilot data are excluded from the confirmatory run, and a probe finding that changes the hypothesis reopens G1. Reason: prevents forking paths.
3. **G7 / G9 / G11 — analysis code:** the analysis script is written and tested on synthetic data at G7, frozen at G9, and run unchanged at G11. Reason: no analysis choices after seeing the data.
4. **G13:** Ali signs off the submission.

## Changes from V7.1 — roles

1. **G2:** Claude leads the scientific dry run instead of Qualam, so the G1 authors do not verify their own translation. Claude also checks what is measurable in the model. Gemini + Grok review guards against bias toward easy-to-code measurements.
2. **G3:** Claude writes pseudocode; Qualam checks fidelity to G1.
3. **G5:** Qualam interprets probe data; Ali decides.
4. **G6:** Qualam drafts the spec; Claude confirms implementability; Ali freezes.
5. **G11:** split made explicit — Claude runs the frozen script, Qualam interprets.

## Changes from V7.2 — decision control after freeze

1. **G6:** contingency plan frozen with the spec, so foreseeable problems have pre-agreed responses.
2. **G8:** loop limit — one return to G5; a second control failure ends the experiment. Applies to G8 only.
3. **New rules:** engineering autonomy, decision batching (one PI decision round per day), loop limit.

Goal: after G6, Ali faces about one scheduled decision round per day plus genuinely unforeseen surprises.

## Changes from V7.3 — progressive drafting

The Experiment At Hand column is left blank for project-specific entries. Parts to Draft assigns the approved manuscript sections and writing responsibilities to each gate. All scientific gate requirements, owners and existing rules are retained.

## Standing drafting rules

- Appendices B, C and E, References and Author Contributions are maintained throughout the experiment, not reconstructed retrospectively.
- Where Ali is the primary writer, he produces the first draft before receiving AI interpretations. Appendix H requires Ali's personal reflection.
- Qualam verifies Claude's scientific documentation; Claude verifies technical feasibility; Gemini and Grok provide independent criticism.
- AI contributions to writing, analysis, engineering and review are explicitly disclosed.

**Status:** V7.4 — PI approved 2026-12-07.
