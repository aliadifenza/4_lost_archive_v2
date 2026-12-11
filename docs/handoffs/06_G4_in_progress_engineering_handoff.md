# Handoff 06 — G4 FEASIBILITY PROBE, IN PROGRESS (engineering handoff, not a gate closure)

Written 11 Dec 2026 08:15 Berlin by Claude (Lead Engineer) at PI request, for a fresh session. **G4 is NOT closed.** Read `status.md` (living run sheet; dated sections from 10 Dec) after this file.

## 1. Situation in one paragraph
Deadline: **Sat 12 Dec 12:00 Brasília = 16:00 Berlin** (AIAF email 7 Dec): 3-min video in the PI's voice + 2-page PDF. PI decision (10 Dec 16:10): run the full experiment (confirmatory runs, analysis, submission) by then. No new money (PI, 18:00): budget = remaining Modal credits (~USD 94 of 130) + Adaption free credits (rate-limited). Nothing ran overnight. Today must cover: pilot → G4 exit → G5 freeze → G6 review → G7 controls → G8 full run → G9 analysis; Saturday morning = write-up and video.

## 2. Rules that bind every action
- **No spend without explicit PI authorization**, per run, with a cap. All authorizations granted so far are used up.
- Claude cannot run Modal or Adaption: the PI runs one Terminal command per job. Deliver a zip via SendUserFile. The PI's command pattern: `cd ~/Downloads && unzip -o X.zip && cd X && ~/.local/bin/uvx --python 3.12 --from modal==1.7.0 modal run SCRIPT.py` (the Mac's Python 3.9 is too old). The Adaption key is typed by the PI via getpass and never stored. Don't request folder access on the Mac (it was denied once).
- No multiple Adaption accounts to get around the limit. Send email only on the PI's explicit request, from aliadifenza@gmail.com.
- Probe and test seeds (g4-p*, g4-t*, g4-c*, g4-b*, g4f-*, g4r-*) are excluded from G8.
- Communication: ≤100 words per answer, plain words, storytelling before engineering, [HIGH/MED/LOW] labels, a one-line closer. The PI was angry at engineering-speak and at being asked permission for obvious engineering changes: **obvious engineering changes need no permission (PI, 10 Dec 19:13).** Changes to hypotheses, conditions or measures still go to the PI.
- Before pushing, always pull with `--rebase --autostash` (Qualam and the PI push to `status.md` too). Running `fixtures_la3.py` rewrites `docs/g4/G4_la3_fixture_record.md`; `git checkout` it unless intended.

## 3. Decisions recorded (10 Dec)
- **Sampling (PI 17:15):** temperature 1.0, top_p 0.95, top_k 64, recorded seed per request. Implemented in `run_pack_bench.py` (per-request seed = sha256(world seed|gen|round|position)). **Not yet** in a G8 runner.
- **Snatch rule:** kept as built (PI "ok").
- **walk_to:** not adopted (saves ~1%).
- **FP8:** not used (bf16 kept).
- **Memory window (PI-approved obvious change, 19:14):** `RECENT_MODE="chunk"` in `la3/agent.py`. Prisoners see their last 20–39 rounds (append-only, resetting every 20) instead of exactly 20, for GPU cache reuse. Layout stays "table". **Must appear in the G5 freeze and the paper.**

## 4. Compute facts (measured)
- Adaption: 50 requests/min **shared across Responses and Chat Completions** (tested 18:13) → ~0.7 worlds/h, ~USD 0.56 per world. Dataset "adapt" jobs are unusable as batch inference (no model or temperature control). Rate-limit increase emailed 10 Dec 09:30 (thread 1a25f1377c5c3d15); no reply when checked.
- Modal packing benchmark (`g4/redesign/run_pack_bench.py`, cost USD 3.95, T=1.0; output pasted 19:08, summarised in status): H200 × 8 worlds in lockstep ≈ USD 0.71 per 200-round world excluding load; with speculative decoding (google/gemma-4-31B-it-assistant, revision 627c5ec…) ≈ 0.63. Realistic with late-round growth ≈ **USD 0.9 per world** [MED]. H100 × 4 = 1.17; H200 × 4 = 0.79. A packed world produces identical moves to the same world run alone (offline test).
- **Unexplained [open]:** packed batch time grew 6.8 → 28 s over ~31 rounds while prompts grew ~45%. Diagnose it from the per-call data in `la2_G4_pack_bench_2026-12-10T173830.json` (on the PI's Mac; also on Modal Volume `la2-g4-results`, files `pack-P*.json`). Suspects: lockstep tail (longest reply sets batch time, max_tokens 200), prefix-cache misses, attention. The cache-friendly memory window (§3) is expected to give 1.3–1.6× [LOW], unconfirmed.
- Capacity estimate at ~USD 0.9/world: ~95–105 Modal worlds + ~20 Adaption → ~120 worlds. The full matrix of ~220 is not affordable; **the PI must choose the confirmatory scope.**

## 5. Code map (repo aliadifenza/4_lost_archive_v2, main)
- `g4/redesign/la3/` = the world (world.py, engine.py, agent.py). Fixtures: `fixtures_la3.py` (16/16), `fixtures_walk.py` (10/10).
- `g4/redesign/run_pack_bench.py` = the **template for the G8 runner**: `Lockstep` barrier + `run_worlds()` (pure Python, testable with a fake generate) + `_bench()` (vLLM on Modal). To turn it into G8: the full matrix of conditions/seeds, horizon 200, `modal run --detach`, more containers, guards, raw-output saving per world.
- Offline test helpers were in /tmp (lost with the session); rebuild from the pattern of a fake `generate(reqs) -> [(text, tin, tout)]`.
- Earlier runners: `run_retest_modal.py`, `run_retest_adaption.py` (stdlib, 48 req/min limiter, the template for an Adaption lane).

## 6. Prioritized next actions
1. Get the pack-bench JSON from the PI → diagnose the batch-time growth (free) → fix it if it's engineering.
2. PI decisions, grouped in one message: confirmatory scope (~120 worlds; which hypotheses), star-legibility wording (PI/Qualam: prisoners took the stars for places), speculative decoding in or out (+11%).
3. Build the G8 runner (packed H200, sampling, detached) + an Adaption lane; offline tests.
4. Pilot (needs PI authorization, ~USD 10) → G4 exit: tag validation (Decisions 10/14; regenerate CSV and prompt from new-world messages; PI pastes to Gemini/Grok), Qualam interpretation, PI proceed, budget.
5. G5 freeze → G6 independent review → G7 controls → G8 → G9 → G10.
6. At G4 closure only: confirm against the run sheet, issue Done/evidence and Deviation, write handoff 07.

## 7. Spend ledger (actual)
Modal ≈ USD 36 (benchmark 0.6, probe 1 7.4, probe 2 7.25, redesign test 8.33, cost re-test 8.84, pack bench 3.95). Adaption ≈ USD 0.24 in credits. Modal spend limit set to 0 (PI asked to do so; **unverified**).
