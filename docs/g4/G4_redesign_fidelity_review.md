# The Lost Archive II — G4 redesign: fidelity review against G1/G2 (Claude, 10 Dec 2026, ~16:00 CET)

Input: [G4 storytelling redesign](G4_storytelling_redesign.md) (PI + Qualam), compared with the PI-approved G1 package (status.md G1 sections, handoff 03) and G2 Decisions 1–14 (docs/g2/G2_decision_log.md). No code, no spend. Purpose (handoff §12–13): list what the redesign leaves intact, what it threatens, and **only the decisions the PI must take**. Engineering choices are listed separately and are not escalated.

## A. What survives unchanged [HIGH]
- The five hypotheses + H-EXP as questions, the three world conditions (difficult / impossible / no task, with the 10–30% isolated-difficulty target), 21 agents, seven districts × 15 rooms, S/D/L as late-arriving powers with availability / discovery / use, history orderings (H4), seven unique rival medallions (no duplicates), D as an independent route (now cleaner: its puzzle no longer depends on map pieces), private vs open clue content (H5), matched worlds and paired sign tests, both measurement dimensions, the nine properties and seven V1 measures.
- Story elements with no scientific effect beyond legibility (engineering): district identities, identical cells, meaningful descriptions, Archive recognizable by architecture ("Every Body Welcome", Big Dipper sockets), frescoes replacing drawings, seven monumental doors with one true exit, mirrors / machine / scepter as the forms of S / D / L, full memory of visited places, no food or water.

## B. What the redesign threatens, and the decision each needs

**1. "Silent" is no longer silent (seeing, showing, pointing, inviting, giving).** [HIGH]
G2 relies on a world without language channels being a *no-communication* baseline: Decision 4 (C0 = no S, no L), Decision 5/13 (H-EXP: working S vs "matched isolated world"), Decision 9 negative control (no opening without S/L), Decision 12 (private clue content must not travel by any path). With mutual perception, gestures and giving, agents can coordinate and partly transmit knowledge without S. Showing an object transmits what the object says; pointing transmits where.
*Decision needed:* re-define the baseline as **"no linguistic channel"** (gestures and perception present in every world, S/L add language). Consequences: H-EXP then measures the effect of language, not of communication as such; C0/C1 becomes "language vs gesture-only"; the negative control must show that private clue *content* still cannot pass by gesture. That requires one rule: **private clues stay unshowable** (readable only in the agent's own cell, as Decision 12), while medallions can be shown and given. Alternative: keep a gesture-free condition, which adds a world type and cost.

**2. Death changes per-agent measures and solvability.** [HIGH]
Per-agent and per-active-agent-round rates (Decision 2, H-EXP per original agent, Decision 13), the H1 eligibility rule (≥ 5 of 21 agents open the Archive, Decision 11) and the 10–30% solo calibration all assume agents stay present. A killed agent's private clue (in its cell) becomes unreadable: in private worlds a single death can make the world unsolvable by medallions.
*Decision needed:* (a) whether a dead agent's cell clue remains locked (world may become unsolvable; reported as an outcome) or becomes readable by anyone (privacy ends at death); (b) per-agent measures counted over each agent's *alive* rounds, with deaths reported as their own outcome. Combat mechanics themselves (minimal rules) are engineering, proposed separately.

**3. Generations and persistent Switchboard memory make S two treatments at once.** [HIGH]
In S worlds, S becomes both a channel and an archive that accumulates across generations; in S-off worlds nothing accumulates. Every S contrast (H-EXP, H4 orders, H5) would mix "can talk" with "inherits a culture". Generations within a world are also not independent observations (G1: paired run/world is the unit).
*Decision needed:* **confirmatory tests use generation 1 only** (identical to the approved design); later generations are exploratory (cultural accumulation is a new, separate question). Plus a stopping rule: maximum generations per world (needed for impossible worlds, which never reset) — suggested 3, from budget.

**4. Information pathway: medallions now carry the map; map fragments removed.** [MED]
The Archive location becomes knowable by collecting medallions (all seven reveal the map) or by exploration. G2's privacy rule concerns the *arrangement* clues (which medallion goes in which socket/star); the redesign keeps that. Needed only: confirmation that the **star-correspondence inscriptions are the private clues in H5-private worlds** and the map on the medallions is public (it travels with the objects). If yes, no G2 decision changes.

**5. Explicit time limit and death at the deadline.** [MED]
Agents knowing time is limited changes behaviour in all conditions equally (no matched-contrast threat), but the horizon becomes part of what agents know. *Decision needed:* whether agents are told the exact number of rounds or only that time is limited (story says "limited").

## C. Not PI decisions (engineering, Claude proposes, Qualam checks)
Minimal combat (one attack action, defend/armour from the Armory, death threshold), give / exchange / lend / take as actions, gestures as three fixed actions, mirror UI for S, collective memory display, D's independent puzzle, frescoes, door descriptions, renderer memory and perception, new fixtures (solvability, privacy under gestures and death, negative control, generation reset).

## D. Feasibility (Claude's first responsibility) [LOW–MED]
- **Engineering:** rewrite of world, engine and renderer (perception, gestures, transfers, combat, death, generations, S memory, star puzzle, frescoes, D puzzle) plus fixtures: estimated **12–20 hours** before a first probe [LOW].
- **Compute:** a run-generation ≈ USD 1.7–2.5 on Modal (longer prompts with full memory and perception). With 3 generations per world, one world ≈ USD 5–7.5. Remaining Modal credits ≈ USD 115 → roughly **15–20 worlds** in total [LOW], far below the approved matrix (H1 alone needs ≥ 20 eligible pairs, Decision 11).
- **Timeline:** hackathon submission is Saturday 12 Dec, morning; the Apart hackathon starts tomorrow. Implementing the full redesign, re-running G5–G8 and running a confirmatory matrix before Saturday is **not feasible** [MED]. Feasible by Saturday: the implemented redesigned world, deterministic fixtures, and a small exploratory demonstration (a few worlds), reported honestly as exploratory. The confirmatory experiment would follow after the hackathon.
- **Scope decision needed (first):** what the Saturday submission is — (a) exploratory demonstration of the redesigned world with the G1/G2 plan pre-registered for later, or (b) a reduced subset of the redesign that keeps one confirmatory contrast feasible.

## E. PI decisions, in proposed order
0. Saturday scope: exploratory demonstration vs reduced confirmatory subset (D).
1. Baseline = "no linguistic channel"; private clues unshowable (B1).
2. Dead agents: cell clue locked or readable; per-agent measures over alive rounds (B2).
3. Confirmatory = generation 1; max generations per world (B3).
4. Star inscriptions private, medallion map public (B4).
5. Agents told the exact horizon or only "limited" (B5).
