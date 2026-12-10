# The Lost Archive II — Handoff 05: G3 TECH DRY RUN complete → G4 FEASIBILITY PROBE

10 December 2026, Berlin. PI: Dr. Ali Antonio Di Fenza. Research partner: Qualam. G4: Claude executes, Qualam interprets, Ali decides.

## 1. Authority
G3 passed by explicit PI approval, 10 Dec 09:00 CET. Design approved, not frozen; G5 freezes. **Only authorized spend: one concurrency trial, capped at USD 2, run by Ali in his own Terminal.** Any other G4 spend (probe budget) needs Ali's explicit authorization first.

## 2. What G3 produced
- Run-sheet G3 row in status.md (Done / evidence, Deviation).
- `g3/la2/` scripted world and engine; `g3/run_fixtures.py` (21/21 pass, 50 G3-only seeds — never reuse `g3-*` seeds).
- docs/g3/: G3_pseudocode.md, G3_fixture_record.md, G3_estimates.md (cost/time side by side), G3_decision_log.md (G3-D1 wrong tries cost time; G3-D2 messages arrive wherever the recipient is).
- Qualam fidelity checkpoint and PI calibration decision on the time penalty: status.md, section "G3 TECH DRY RUN — Qualam fidelity checkpoint".

## 3. Carried into G4
- Concurrency, rate limits, latency and real token use on Adaption: unknown (public docs silent). Measured first.
- Horizon: a perfect-knowledge agent needs 53–83 rounds; horizon not below ~150 [LOW]; fixed at G5 from G4 behaviour.
- Time penalty J and residual lucky-opening risk (≤1.94% at H=200, J=10): calibrate against the horizon, freeze at G5.
- Clue count varies by world (5–11): calibration item for G5.
- LLM prompt/observation renderer and model client do not exist yet; build on V1 `lostarchive/llm.py` (Adaption Responses API) and the G3 engine.

## 4. Start of the next conversation (Claude → Claude)
1. Add and clone aliadifenza/4_lost_archive_v2. Read status.md top line and **the G4 row of the run sheet (Planned column) — that is the plan**; then this handoff, docs/g3/G3_estimates.md, docs/g2/G2_decision_log.md (Decisions 8, 10, 11, 14 are G4 tasks), docs/workflow_V7.6.docx.
2. Read the AlignedLab Adaption and Modal capability catalogs in the project context before asking Ali anything about providers.
3. First action: give Ali a ready-to-run concurrency trial script (ramp 21 → 42 → 105 → 210 simultaneous short calls, hard stop at USD 2, gemma-4-31b-it) and the single command to paste in his Terminal. He runs it; he pastes the output back.
4. Then size the probe and ask Ali for its budget, as one decision.

## 5. How to work with Ali — please, this is hard
- **Stay in the gate.** Do only what the current run-sheet row says. No live calls, spend or next-gate work before the gate is closed and authorized. Do not jump ahead.
- **One decision at a time**, in plain words: the problem in 2–3 sentences, options if useful, a recommendation, one yes/no question.
- **Investigate before asking.** Use status.md, the handoffs, the project documents and public docs first. Escalate only what remains a real decision.
- **Say exactly what Ali must do**, once, and why. If you need a reply from Qualam, say so plainly.
- Never present an estimate as a fact; label HIGH / MED / LOW; "I don't know yet" when true.
- Routine engineering is Claude's and never reaches Ali.
- Language: match Ali's message (he switched this session to English).
- Update the status.md run sheet and commit/push at each decision and gate change.
