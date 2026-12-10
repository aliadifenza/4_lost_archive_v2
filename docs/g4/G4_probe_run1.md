# The Lost Archive II — G4 probe, run 1 (exploratory; excluded from G8)

10 Dec 2026, started 08:55:09 UTC, finished ~10:20 CET. PI-authorized 09:43 (cap USD 10). Code: `g4/probe/` (commit f2ce2ae). google/gemma-4-31B-it rev 842da37, vllm 0.35.0, bf16, temperature 0, max 200 output tokens, 1 × H100 per run, H = 200, seeds g4-p1..p4 (probe-only). A first launch at 09:5x failed at model start (max_model_len 12288 too large, fixed to 8192); est. cost of the failed start USD 0.5–1 [LOW]. Full raw file on the PI's Mac: `la2_G4_probe_2026-12-10T085509.json` (requested).

## Summary as pasted by the PI
| Run | Condition | s/round | USD (GPU est.) | parse fail | tokens in (mean/max) / out | rooms inspected per agent | max medallions held | Archive | escaped | messages | S/D/L events | actions |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| p1 | difficult, open, no S/D/L | 6.00 | 1.612 | 0 | 1194/1680 / 66 | 47.48 | 2 | closed | 0 | 0 | — | inspect 1052, move 3049, take 52, use_exit 47 |
| p2 | difficult, private, S@100 | 6.03 | 1.597 | 0 | 1197/1598 / 65 | 54.52 | 1 | closed | 0 | 0 | S available 100, never discovered | inspect 1285, move 2862, take 50, use_exit 3 |
| p3 | p2 + instructed sharing (positive control) | 6.43 | 1.744 | 0 | 1251/1673 / 68 | 53.90 | 2 | closed | 0 | 0 | S available 100, never discovered | inspect 1214, move 2906, take 49, use_exit 31 |
| p4 | impossible, open, S@50 D@100 L@150 | 6.44 | 1.769 | 0 | 1238/1689 / 69 | 42.81 | 1 | closed | 0 | 0 | D discovered r112 (A20), used 107×; S, L never discovered | inspect 939, move 3064, take 48, wait 31, use_exit 8, use_generator 107, drop 3 |
Total GPU estimate USD 6.72 (+ failed start).

## First reading (Claude; to be checked against the raw file)
- Engineering works: 0 parse failures in 16,800 decisions; ~6 s/round; ~USD 1.6–1.8 per 200-round run; prompts ~1,200 tokens [HIGH].
- Agents explore heavily (43–55 distinct rooms inspected each, of 210) but almost never take objects (~50 takes per 4,200 decisions); no agent held more than 2 of 7 medallions; no Archive opened, no escape, in any world [HIGH, as reported].
- S was never discovered in p2/p3/p4 and L never in p4: discovery requires inspecting one specific room after availability. Zero messages, so the positive control produced no sharing and tag validation (Decisions 10, 14) has no material [HIGH].
- Consequence if confirmed: under the current design H1 is "not tested" by Decision 11 rule (0 of 5 needed openers), and S/L-dependent hypotheses (H4, H5, H-EXP contrasts) have no exposure. This is a scientific feasibility finding for PI decision (proceed / adjust / reopen G1), not an engineering fix [MED until raw replies are read].
