**Role rule:** nobody verifies their own work alone.

**Principles:** Scientific honesty · Reproducibility · Experimental
control · Efficiency.

# 1. Gates

| **Gate** | **Name**                   | **Required outcome**                                                                               | **Owner / Review**                                                                           | **Exit criterion**                                       | **Time-box (set at α)** |
|----------|----------------------------|----------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------|----------------------------------------------------------|-------------------------|
| α        | DISCUSS & DESIGN           | What the hell are we doing here? Explore directions, then fill the design form.                    | Ali + The boys; design form: Ali + Qualam                                                    | Design form complete                                     |                         |
| G1       | ALIGN                      | Philosophical question → hypothesis, predictions, falsification, null and inconclusive conditions. | Ali + Qualam                                                                                 | Hypotheses and criteria written                          |                         |
| G2       | SCIENTIFIC DRY RUN         | Verify the translation into measurements and controls; challenge validity.                         | Claude leads (independent of G1 authors); Qualam answers; Gemini + Grok review; Ali approves | Controls specified; Ali approves                         |                         |
| G3       | TECH DRY RUN               | Pseudocode, deterministic hand tests, infrastructure check, refined cost and time.                 | Claude; Qualam checks fidelity to G1                                                         | GO / CONDITIONAL GO / NO-GO                              |                         |
| G4       | FEASIBILITY PROBE          | Time-boxed real-model test. Exploratory data only.                                                 | Claude executes; Qualam interprets; Ali decides and approves changes                         | Ali decides: proceed, adjust or reopen G1                |                         |
| G5       | SPEC FREEZE                | Freeze protocol and contingency plan (spec template, Part A).                                      | Qualam drafts; Claude confirms every item is implementable; Ali freezes                      | Part A complete and committed                            |                         |
| G6       | ENGINEERING & CODE DRY RUN | Implement the frozen spec and the analysis script; verify.                                         | Claude implements; Gemini or Grok independently reviews                                      | Every requirement mapped to code and test; review passed |                         |
| G7       | PILOT & EXPERIMENT FREEZE  | Small real-model run; controls must pass; then freeze (Part B).                                    | Claude + Qualam                                                                              | Controls pass; Part B committed with hashes              |                         |
| G8       | FULL RUN & ANALYSIS        | Run the frozen experiment, then the frozen analysis script unchanged.                              | Claude                                                                                       | Raw evidence, logs, costs and analysis outputs preserved |                         |
| G9       | INDEPENDENT RESULTS REVIEW | Interpret results; challenge them against the frozen protocol and raw data.                        | Qualam interprets; Gemini + Grok review; Ali resolves                                        | Disagreements recorded; Ali resolves                     |                         |
| G10      | SUBMISSION                 | Final package, verified submission.                                                                | Team; Ali signs off                                                                          | Submission verified                                      |                         |

# 2. Gate details

## α — DISCUSS & DESIGN

- Explore ideas, literature, previous experiments, problems and possible
  directions.

- **Design form** (formerly G0): agree on deadlines, time-box for each
  gate, resources, budget limits, stopping rules, authority boundaries
  and independent reviewers. Workflow and roles follow this base
  document; any deviation is recorded.

## G1 — ALIGN

- Philosophical question → scientific hypothesis → measurable
  objectives, scope and predictions.

- Define falsification, corroboration, null and inconclusive conditions.

## G2 — SCIENTIFIC DRY RUN

- Verify question → scientific problem → operational variables →
  measurements → controls → falsification.

- Challenge measurement validity, confounding variables and alternative
  explanations.

- Specify a positive control (known effect the measurement must detect)
  and a negative control (no effect expected).

- Estimate costs and time.

## G3 — TECH DRY RUN (formerly G3 Pseudocode + G4 Recon)

- Translate the scientific design into pseudocode. Manually simulate
  deterministic test cases and compare outcomes against expected
  results.

- Verify repositories, model files, Modal, Adaption, previous
  infrastructure and technical feasibility.

- Refine time and cost estimates. Issue GO / CONDITIONAL GO / NO-GO.

## G4 — FEASIBILITY PROBE

- Time-boxed real-model test: validate measurement sensitivity,
  constructibility of controls and variability for sample-size planning.

- Exploratory data only. Genuine null results are acceptable.

- If a probe finding changes the hypothesis, reopen G1 with a possible
  solution, not just G5.

## G5 — SPEC FREEZE

- Complete every item of the spec template, Part A. Claude reads the
  template and confirms it item by item.

- Commit the versioned specification.

## G6 — ENGINEERING & CODE DRY RUN

- Implement the frozen specification.

- Verify fixtures, shapes, intervention isolation, metrics, seeds,
  reproducibility and protocol fidelity.

- Implement the full analysis script and test it on synthetic data with
  known answers.

- Map every scientific requirement to its implementation and
  corresponding test.

- One independent reviewer (Gemini or Grok).

## G7 — PILOT & EXPERIMENT FREEZE (formerly G8 + G9)

- Small real-model experiment using the completed implementation. Verify
  controls, measurements and reliability against predefined pass/fail
  criteria. Positive scientific results are not required.

- **Hard gate:** the positive control must detect its effect and the
  negative control must show none. A null result counts only if the
  positive control passed. If either control fails, apply the loop limit
  (operating rules).

- **Experiment freeze:** complete every item of the spec template,
  Part B. Claude reads the template and confirms it item by item. Verify
  consistency with G5.

## G8 — FULL RUN & ANALYSIS (formerly G10 + G11)

- Execute the approved experiment. Preserve raw evidence, every run,
  failure, retry, deviation, execution log and actual expense. Apply
  predefined stopping rules.

- Execute the frozen analysis script unchanged for predefined
  comparisons, effect sizes, uncertainty and visualizations.

- Any additional analysis is labelled exploratory. Report limitations.

## G9 — INDEPENDENT RESULTS REVIEW

- Qualam interprets the results.

- Gemini and Grok independently challenge evidence, reproducibility,
  interpretations and claims against the original frozen protocol and
  raw data.

- Preserve disagreements. Ali resolves.

## G10 — SUBMISSION

- Final README, report, reproducible repository, visual demonstration,
  limitations, AI contributions and verified submission.

# 3. Spec template

Claude reads this template at G5 and G7 and confirms each item before
the freeze is committed.

## Part A — Spec freeze (G5)

- Scientific protocol

- Hypotheses and predictions

- Model

- Data

- Interventions

- Controls (positive and negative)

- Sample size

- Analysis plan

- Acceptance criteria

- Exploratory/confirmatory separation: prompts, items and seeds used in
  G4 or G7 are excluded from the G8 confirmatory run

- Contingency plan with predefined responses to: control failure, run
  crash or budget overrun, near-zero or ambiguous effect, and spec gaps
  found during implementation

## Part B — Experiment freeze (G7)

- Tested code

- Analysis script

- Model revision

- Datasets

- Seeds

- Configurations

- Dependencies

- Execution commands

- Raw-data format

- Hashes

- Git commit

# 4. Report map

<table>
<colgroup>
<col style="width: 8%" />
<col style="width: 91%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Gate</strong></th>
<th><strong>Parts to draft</strong></th>
</tr>
<tr class="odd">
<th>α</th>
<th><p>Ali: Introduction; Appendix A — From Philosophy to
Measurement.</p>
<p>Qualam: Cover; Related Work (initial literature); Appendix B —
Research Process &amp; Human–AI Collaboration (workflow, roles,
responsibilities).</p>
<p>Qualam + Claude: Appendix E — Resources &amp; Costs
(planned).</p></th>
</tr>
<tr class="header">
<th>G1</th>
<th><p>Ali: Introduction (scientific question and relevance).</p>
<p>Ali + Qualam: Hypotheses, predictions and falsification criteria;
Appendix A (operational definitions).</p></th>
</tr>
<tr class="odd">
<th>G2</th>
<th><p>Qualam: Related Work (research gap); Appendix B (scientific
review); Appendix G — Ethics &amp; Dual-Use Considerations.</p>
<p>Qualam + Claude: Methods (variables, measurements,
controls).</p></th>
</tr>
<tr class="header">
<th>G3</th>
<th><p>Claude: Methods (models and infrastructure); Appendix D —
Technical Specifications &amp; Reproducibility (pseudocode,
deterministic tests and expected outcomes; technical requirements).</p>
<p>Claude + Qualam: Appendix E (refined estimates).</p></th>
</tr>
<tr class="odd">
<th>G4</th>
<th><p>Qualam + Claude: Methods (feasibility assessment); Appendix C —
What Went Wrong.</p>
<p>Claude: Appendix F — Supplementary Results (exploratory
findings).</p></th>
</tr>
<tr class="header">
<th>G5</th>
<th><p>Ali + Qualam: Finalize Hypotheses.</p>
<p>Qualam + Claude: Finalize scientific Methods; Appendix D (frozen
protocol and contingency plan).</p>
<p>Ali: Approves freeze.</p></th>
</tr>
<tr class="odd">
<th>G6</th>
<th><p>Claude: Methods (implementation); Appendix D (code, analysis
script, verification tests).</p>
<p>Qualam: Appendix B (independent review).</p></th>
</tr>
<tr class="header">
<th>G7</th>
<th><p>Claude + Qualam: Methods (pilot validation); Appendix C (failures
and corrections); Finalize technical Methods.</p>
<p>Claude: Appendix F (control and pilot results); Appendix D (frozen
configuration, hashes, seeds, dependencies and reproduction
commands).</p></th>
</tr>
<tr class="odd">
<th>G8</th>
<th><p>Claude: Results (execution record).</p>
<p>Claude + Qualam: Results (statistics, figures, hypothesis verdicts);
Appendix E (actual costs and time); Appendix C (failures and
deviations).</p>
<p>Claude: Appendix F (supplementary analyses).</p>
<p>Ali: Human research time; Discussion (initial interpretation and
limitations).</p></th>
</tr>
<tr class="header">
<th>G9</th>
<th><p>Ali: Finalize Discussion; Conclusion.</p>
<p>Ali + Qualam: Future Work.</p>
<p>Qualam: Appendix B (independent reviews).</p>
<p>Qualam + Claude: Appendix C (disagreements and corrections).</p></th>
</tr>
<tr class="odd">
<th>G10</th>
<th><p>Qualam: Abstract; Author Contributions; References. Independent
learning assessment.</p>
<p>Claude: Code and Data.</p>
<p>Ali: Appendix H — Moving Forward: What I Understood.</p>
<p>Team: Consolidate, revise, verify and submit the complete
document.</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

## Writing rules

- Appendices B, C and E, References and Author Contributions are
  maintained throughout the experiment, not reconstructed
  retrospectively.

- Where Ali is the primary writer, he produces the first draft before
  receiving AI interpretations. Appendix H requires Ali's personal
  reflection.

- Qualam verifies Claude's scientific documentation; Claude verifies
  technical feasibility; Gemini and Grok provide independent criticism.

- AI contributions to writing, analysis, engineering and review are
  explicitly disclosed.

# 5. Non-negotiable rules

| **Principle**       | **Rule**                                                                                                        |
|---------------------|-----------------------------------------------------------------------------------------------------------------|
| Honesty             | Never conceal negative results, failures, disagreements or deviations.                                          |
| Reproducibility     | Preserve everything necessary to reconstruct the experiment.                                                    |
| Scientific fidelity | Substantive scientific changes require PI approval and reopening the affected gate. Preserve previous versions. |
| Data separation     | Exploratory data (G4, G7) never enters the confirmatory analysis (G8).                                          |
| Independence        | Reviewers receive original specifications and relevant evidence, not merely our interpretations.                |

# 6. Operating rules

| **Rule**             | **How it works**                                                                                                                                                    |
|----------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Control              | No gate passes without satisfying its exit criterion.                                                                                                               |
| Efficiency           | Minimum adequate models, compute, expenditure and bureaucracy.                                                                                                      |
| Time-boxes           | Set for each gate at α, as part of the design form.                                                                                                                 |
| Freeze check         | At G5 and G7, Claude reads the spec template and confirms every item before committing.                                                                             |
| Engineering autonomy | After G5, anything that does not change the science (memory, batch size, retries, bugs, refactors) is Claude's decision and never reaches Ali. Logged in status.md. |
| Decision batching    | After G5, scientific questions not covered by the contingency plan are collected and brought to Ali in one decision round per day.                                  |
| Loop limit           | If the G7 controls fail, return to G4 once. A second control failure ends the experiment and is reported as a measurement failure (a legitimate negative result).   |
| Continuity           | Maintain status.md as the living record of decisions, progress, deviations, blockers and next actions.                                                              |

# 7. Run sheet

Each experiment gets its own run sheet, generated from this template at
the end of α and kept at the top of status.md in the experiment
repository. It shows where we are, and that what we decided is what we
do.

| **Gate** | **Planned (this experiment)** | **Owner** | **Time-box** | **Status**  | **Done / evidence** | **Deviation** |
|----------|-------------------------------|-----------|--------------|-------------|---------------------|---------------|
| α        |                               |           |              | not started |                     |               |
| G1       |                               |           |              | not started |                     |               |
| G2       |                               |           |              | not started |                     |               |
| G3       |                               |           |              | not started |                     |               |
| G4       |                               |           |              | not started |                     |               |
| G5       |                               |           |              | not started |                     |               |
| G6       |                               |           |              | not started |                     |               |
| G7       |                               |           |              | not started |                     |               |
| G8       |                               |           |              | not started |                     |               |
| G9       |                               |           |              | not started |                     |               |
| G10      |                               |           |              | not started |                     |               |

## Run sheet rules

- **Planned — two passes, each approved by Ali:** (1) end of α: full
  process detail for α–G4 (what, who, deliverable, time-box; not
  scientific content those gates decide), one-line outline for
  G5–G10; (2) at G5: G5–G10 completed from the frozen spec, then Planned
  locks.

- **Changes to Planned:** only with Ali's approval. The old text stays
  visible (struck through) and the change is logged in Deviation.

- **Status:** not started / in progress / passed / reopened. The current
  gate is always marked.

- **Done / evidence:** filled by whoever closes the gate, with a link to
  the commit or file; checked by the other (Claude or Qualam).

- **Deviation:** empty unless Done differs from Planned. Every
  difference must appear here with Ali's approval.

## Instruction for Qualam

Paste at the end of α:

“Qualam: using Workfuckingflow V7.5 as the template, generate the run
sheet for \[experiment\]. One row per gate (α, G1–G10). For each gate,
fill Planned with the concrete specifics agreed for this experiment:
what is done, with which model, data, sizes, tools and deliverables.
Fill Owner as in the template and Time-box from the design form. Set
Status to ‘not started’ and leave Done / evidence and Deviation empty.
Do not add, remove, merge or reorder gates, and put nothing in Planned
that was not agreed in α. List gaps or open questions under the table as
‘Open questions’. Output a Markdown table for the top of status.md. For
α–G4, give full process detail (what is done, by whom, deliverable,
time-box), not scientific content those gates will decide; give a
one-line outline for G5–G10.”

Paste at G5:

“Qualam: complete the Planned column for G5–G10 of the run sheet for
\[experiment\] from the frozen spec (spec template, Part A). Change
nothing in α–G4. Put nothing in Planned that is not in the frozen spec.
List gaps under the table as ‘Open questions’.”

# 8. Changes from V7.4 (Ali/Qualam version)

1.  Main table reduced to outcome, owner, exit criterion and time-box;
    full gate text moved to Section 2.

2.  “Parts to Draft” moved out of the gate table into the report map
    (Section 4), re-mapped to the new gate numbers; content unchanged.

3.  G0 Design folded into α as the design form.

4.  G3 Pseudocode and G4 Recon merged into G3 Tech dry run.

5.  G9 Experiment freeze folded into the exit of the pilot (now G7).

6.  G10 Full run and G11 Analysis merged into G8. Interpretation moved
    to the start of G9 (Qualam interprets).

7.  Code review (now G6): one independent reviewer instead of two.

8.  Freeze lists moved into a spec template (Section 3); Claude reads it
    at each freeze.

9.  Repeated text removed: loop limit now only in the operating rules;
    “null counts only if the positive control passed” now only in G7.

10. Rules split into five non-negotiables and operating rules; standing
    rules on writing moved to the report map.

11. Time-box column added; time-boxes are set at α.

12. Gates renumbered: α, G1–G10 (was α, G0–G13).

13. Run sheet and instruction for Qualam added (Section 7; PI-approved 8
    Dec 2026), with Planned filled in two passes (end of α; G5).

14. Not applied: shrinking the report for hackathons (PI: not yet).

**Status:** V7.5, PI-approved 8 Dec 2026.
