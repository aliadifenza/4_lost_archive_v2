# G4 — Independent review of Qualam's matrix reduction (Claude, 11 Dec 2026, ~09:45 Berlin)

Requested by PI (status, 11 Dec, "Claude — requested independent challenge"). Offline only: no model calls, no spend, no scope chosen. Sources re-read: status.md (all), G2 decision log (Decisions 1–14 and corrections), handoff 04, Qualam's entry. Arithmetic: `g4/analysis/matrix_power_check.py` (reproducible, `python3 matrix_power_check.py`). Point (4) of the request waits for the T=1.0 feasibility run results.

## 1. Arithmetic check — Qualam's numbers reproduce [HIGH]
- 80-world balanced example: 40 impossible / 24 difficult / 16 no-task (50/30/20 holds); 6 pairs for each of BA, BC, DB, DE, FG, HI; 10 nominal H1 pairs. Matches Qualam's table.
- Sign-test power (p_win .85, ties .10, α .0125): n=8 .2400, 10 .3507, 12 .4626, 14 .5859, 16 .6530, 20 .7786, 24 .8615 — identical to Qualam. Zero-tie values .27249/.49219/.64791 also identical; the reviewer figures Qualam rejected are indeed wrong.

## 2. What the numbers mean — the critical finding [HIGH for the arithmetic, MED for its use]
- **With 6 pairs, a test at α .0125 can never pass**: the best possible p (6 of 6 wins) is .0156. The smallest n with any possible rejection is 7. H-EXP's Holm family has 4 tests (two primary contrasts, Decision 13, plus two opposite-direction tests, Decision 7), so its first Holm threshold is .0125. **The balanced 80-world design cannot corroborate H-EXP whatever the data.** The same applies to any other contrast with 6 pairs at that threshold.
- **Decision 13 needs BOTH H-EXP contrasts to pass.** Joint power (simulation, contrasts sharing the working-S arm, Holm over 4, no ties):
  - assumed p_win .85: n=6 → 0; 8 → .11; 11 → .29; 15 → .42; 20 → .71
  - assumed p_win .75: n=8 → .02; 11 → .07; 15 → .09; 20 → .22
- p_win (how often the S world beats its matched partner) is an **assumption, not data** [LOW]. Nothing so far measures it; the T=1.0 feasibility run uses one seed per world, so it shows spread between worlds but not paired differences.
- Implication: at ~75–85 Modal worlds, spreading worlds over seven contrasts leaves every contrast untestable. Concentrating on one family gives roughly 11–20 pairs, i.e. modest power even under the optimistic assumption. Whether to concentrate, and on what, is the PI's decision.

## 3. Fidelity flags on configurations A–I and the selective crossing
1. **H1 eligibility is ill-defined in the built world.** Decision 11 requires "at least N agents open the Archive" in each world, but in la3 the Archive door opens once for everyone (one opener per world). N needs an operational definition (e.g. agents who enter the open Archive) — a PI decision at G5, flagged by Qualam too.
2. **Exposure for H1, H4 and DE.** In every real-model world so far: no Archive opening, no medallion placement; L found once in ~12 worlds; D found once. H1 (openings), H4 S→L vs L→S (orders and compliance need L found and used) and DE (if its measure is opening or uptake of clues) may be "not tested" or all ties. H4 has no pre-written exposure rule comparable to Decision 11 — a gap to close at G5. The running T=1.0 feasibility run tests S only: it will inform openings and messaging, **not** D or L discovery.
3. **Exploration and information contrasts sit almost entirely in impossible worlds** (A–E inside the I stratum). Legitimate under 50/30/20, but results would hold for impossible worlds only; the report must say so.
4. **No-task worlds (20%) carry no confirmatory test** in the proposal (A/B exploratory). Option for the PI, not a recommendation: H-EXP compares S vs silent vs inert; if run in no-task worlds too and pre-specified as one pooled sign test across strata, those 16 worlds could add pairs. Fidelity question: the V1 H-EXP commitment was made in tasked worlds.
5. **Omitted comparisons** (as Qualam lists): three-technology histories, DL/LD, D-only and L-only, history × information, most task interactions. Agreed; the report must list them as not tested.
6. Matched blocks share arms (B appears in BA, BC, DB): marginal tests are valid, results are correlated; the joint numbers above account for this for H-EXP only.

## 4. Can a smaller confirmatory design, or a feasibility-only outcome, be justified? (not chosen here)
- Evidence so far supports Qualam's and the reviewers' view that, if anything is confirmatory, the measurable families are exploration (H-EXP) and information exchange (H5 DB), because they do not depend on Archive openings or L. H5 still depends on tagger validation (Decisions 10/14), not yet done.
- Even a single-family design is weak unless the true effect is large. A documented feasibility-only outcome (exploratory demonstration, confirmatory study pre-registered for later) is a legitimate alternative; the PI chose it once (10 Dec 15:52) and later superseded it (16:10). Re-opening that choice is the PI's call.

## 5. Pending
- Point 4 of the request: actual cost per world, throughput, Archive exposure, S discovery and use, uptake, measurement feasibility — when the T=1.0 feasibility run is collected (`run_g8.py --manifest pilot --collect`, PI).
- G4 exit items still open: tag validation (Decisions 10/14), provisional decisions 1–5, G3-D1 calibration, full-run budget, G7 reserve.
