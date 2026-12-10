# The Lost Archive II — Handoff 04: G2 SCIENTIFIC DRY RUN complete → G3 TECH DRY RUN

10 December 2026, Berlin. PI: Dr. Ali Antonio Di Fenza. Research partner: Qualam. G3 owner: Claude; Qualam checks fidelity to G1.

## 1. Authority
G2 passed by explicit PI approval, 10 Dec 08:08 CET. Design remains approved, not frozen; G5 freezes. No implementation of the experiment, live model calls or paid expenditure authorized by this handoff. G3 is deterministic (pseudocode, hand/scripted fixtures, infrastructure and cost recon); G4 is the first real-model probe and needs PI authorization of spend.

## 2. What G2 decided
Full record: [docs/g2/G2_decision_log.md](../g2/G2_decision_log.md) (Decisions 1–14, two fidelity corrections, one recorded deviation). Reviews: docs/g2/reviews/ (Gemini, Grok, Qualam). Sources read directly: handoff_starting.docx, Tilli (2026) §3.1 Table 1, V1 repository, handoff 03, Workflow V7.5.

## 3. G3 requirements arising from G2 (in addition to the run-sheet Planned row)
- Puzzle as approved in G1 (Decision 1); scripted solo walker/reader must not escape (V1 lesson); report Archive-reach feasibility for Decision 11.
- Rates per active agent-round plus raw counts and active-agent counts (Decision 2).
- Private medallion-arrangement clues readable only by their agent; no copying/writing/carrying of clue text; objects incl. medallions portable; verify arrangement cannot be brute-forced within horizon (Decisions 3, 12).
- C0 = no S, no L; list every trace agents can leave in the world (Decisions 4, 9).
- Inert Switchboard identical to working S except button effect (Decision 5).
- Explicit INSPECT action distinct from entering a room; log S availability round (Decisions 6, 13).
- Positive control (instructed sharing, must show uptake) and negative control (silent world, zero direct messages, no medallion opening) constructible (Decisions 9, 12).
- Message export and blind labelling sheets for Gemini/Grok/Ali (Decisions 10, 14).
- Verify model, provider, free credits, rate limits; present cost/time estimates before any spend.

## 4. Deferred to G5 (before freeze)
Effect/null margins (Decision 8); tagger agreement thresholds; exposure threshold values N and M (Decision 11); Holm families, ties, missingness, eligibility.

## 5. Outstanding, not blocking
Qualam drafts: research gap, Appendix B (review), Appendix G; Methods (variables, measurements, controls) with Claude. Ali's Introduction/Appendix A drafts. Preliminary cost/time figures in the G2 v0 draft packet are unverified assumptions.

## 6. Start of the next conversation (Claude → Claude)
1. Add and clone aliadifenza/4_lost_archive_v2; read status.md (top line and run sheet), this handoff, docs/g2/G2_decision_log.md, docs/workflow_V7.5.md. V1 code for reuse: github.com/aliadifenza/1_lost_archive (public; lostarchive/engine.py, world.py, policies.py, metrics.py).
2. We are at **G3 TECH DRY RUN, owner Claude, not yet started**. Do not ask Ali to restate the plan. Start the work.
3. First action needing Ali: remaining credits on Adaption and Modal (screenshots, or open the dashboards in the built-in browser with his permission). Everything else in G3 is Claude's: pseudocode of the world and agent loop, scripted deterministic fixtures (solvability, solo walker must not escape, Archive reach, clue privacy, no brute force, controls constructible, trace inventory, inert S), infrastructure check, refined time/cost estimates, GO / CONDITIONAL GO / NO-GO. Qualam checks fidelity to G1.
4. No real-model calls and no spend in G3. G4 probe needs Ali's explicit authorization of budget.

## 7. How Ali wants to work (lessons from G2)
- Italian input → Italian output.
- Escalate only real scientific decisions, **one at a time**: the problem in 2–3 plain sentences, options if useful, a recommendation, one yes/no question. Never multi-decision packets or long reports in chat.
- Never present an estimate as a fact; label HIGH/MED/LOW; say "I don't know yet" when true.
- Routine engineering is Claude's and never reaches Ali.
- Update status.md run sheet (Done / evidence, Deviation in the G1 row format) and commit/push at each decision and gate change.
