# The Lost Archive II — feasibility of the full experiment by the Brazil deadline (Claude, 10 Dec 2026, 16:15 CET)

Requested by the PI (status.md, "PI decision — full experiment by Brazil hackathon deadline"). No spend.

## Deadline (verified)
AIAF email of 7 Dec 2026 (14:35 UTC), "slides, recording and links": submissions due **Saturday 12 Dec, 12:00 Brasília time (UTC−3) = 15:00 UTC = 16:00 Berlin** [HIGH]. Deliverables: 3-minute video narrated in the PI's own voice + 2-page PDF write-up. Time left at 16:15 Thu: ~48 h, of which ~6 h must go to write-up and video.

## Throughput and budget
- One world-generation (21 prisoners, 200 rounds) on one H100: ~25–30 min, ~USD 1.8–2.2 [MED: earlier probes; redesigned prompts similar length offline]. Parallel worlds run on separate GPUs; 4 at once worked; Modal's concurrency limit for this workspace beyond 4 is unverified [LOW].
- Modal credits: USD 130 − ~15 spent − ~8 test run ≈ **USD 105 left ≈ 50 world-generations** [MED].
- Adaption (same model, 1,899.8 credits) is capped at 50 requests/min (~84 min per world); rate-limit increase requested 09:30, no reply. Usable as a second lane only if matched pairs stay within one provider [MED].
- Time is not the binding constraint once code is frozen: 60 worlds on 10 GPUs ≈ 3 h. **Budget and gates are.**

## What a confirmatory test needs (approved G1/G2 rules)
| Hypothesis | Matched comparison | Worlds needed (gen 1, H = 200) | Est. USD |
|---|---|---|---|
| H-EXP (V1 commitment; Decision 13: two primary contrasts) | working S vs silent, working S vs inert S; ~20 non-tied pairs each | 20 seeds × 3 conditions = 60 | ~120 |
| H1 (Decision 11) | impossible vs difficult; eligible only if ≥ 5 of 21 open the Archive in both; ≥ 20 eligible pairs | ≥ 40, more if many pairs ineligible | ≥ 80 |
| H4 (S-before-L vs L-before-S; S-before-D vs D-before-S) | 2 contrasts × ~20 pairs | ~80 | ~160 |
| H5 (private vs open, with S, no D) | ~20 pairs | 40 | ~80 |
The full approved matrix (all hypotheses) needs ~220+ worlds ≈ USD 440+: **not feasible by Saturday with current credits** [MED]. One confirmatory hypothesis is feasible only with more budget: H-EXP needs ~USD 120 vs ~USD 105 left.

## Critical path (if the PI chooses one confirmatory hypothesis)
1. Thu 16:15–17:00: test run (authorized) → analysis; fix what breaks.
2. Thu evening: G4 exit — tag validation (Decisions 10/14: Gemini + Grok labels, PI adjudicates disagreements + 10 spot checks, ~30 min of PI time), PI decision proceed/adjust, **full-run budget agreed**.
3. Thu night: G5 spec freeze — Qualam drafts; PI freezes decisions 1–5, Decision 8 margins, Decision 11 N/M, the confirmatory hypothesis and run count.
4. Fri morning: G6 — code dry run + one independent review (Gemini or Grok).
5. Fri midday: G7 pilot; positive and negative controls must pass (one return to G4 allowed). ~USD 10.
6. Fri afternoon: G8 full run (~3 h on 10 GPUs if allowed; ~6 h on 4).
7. Fri night: G9 analysis. Sat morning: G10 write-up and video; submit before 16:00 Berlin.

## Genuine blockers (PI decisions)
1. **Scope:** the full matrix cannot be run by Saturday. Which hypothesis (or hypotheses) is confirmatory? Recommendation: H-EXP (pre-committed since V1, one measure, simplest controls); everything else exploratory from the same runs.
2. **Budget:** H-EXP needs ~USD 120 on Modal, ~USD 105 left. Options: Modal top-up by the PI, or run part on Adaption within-provider pairs (slow), or fewer pairs (lower power, must be frozen at G5, not decided after data).
3. **Gate approvals in time:** G4 exit, G5 freeze, G6 review, G7 controls each need PI/Qualam/reviewer action within hours.
4. **Unverified:** Modal parallel-GPU limit; whether prisoners open the Archive at all in the redesigned world (H1 eligibility) — the test run answers part of this.
