# The Lost Archive II — G4 Modal self-hosting benchmark

10 Dec 2026, started 08:21:48 UTC. PI-authorized (09:14 CET, cap USD 3). Run by the PI with `g4/modal_benchmark.py` (as `~/la2_bench.py`, via `uvx --python 3.12 --from modal==1.7.0`). Synthetic prompts of the planned size; not experimental data.

## Setup (verified from output)
google/gemma-4-31B-it, HF revision 842da3794eaa0b77d5f08bae87a17459d91ff475, bf16, vllm==0.35.0, 1 × H100, max_model_len 8192, prefix caching on, temperature 0, max 150 output tokens, thinking off. Weights cached in Modal Volume `la2-gemma4-31b` (download 398 s on CPU). GPU container: load 199 s, total 486 s; benchmark wall 495 s; GPU cost est. USD 0.59 (wall × USD 0.001192/s; CPU/memory/storage not included; check Modal dashboard).

## Measured
| Simultaneous calls | Rounds | s / round (mean, max) | mean in / out tokens |
|---|---|---|---|
| 21 (1 run) | 5 | 7.88, 8.09 | 1,998 / 71 |
| 105 (5 runs) | 3 | 35.51, 35.89 | 2,013 / 72 |
| 210 (10 runs) | 2 | 70.46, 71.01 | 2,025 / 72 |
Sample output: valid-looking JSON with a "thought" field (fenced in ```json — parser must strip fences).

## Reading (Claude)
- Round time grows linearly with calls: the H100 is already saturated at 21 calls (~0.37 s per call; ~6k tokens/s). Packing more runs onto one GPU gives no speed or cost gain [HIGH].
- Upper bound per 200-round run (all 21 agents active every round): ~26 GPU-min, ~USD 1.7–1.9 per run [MED: synthetic prompts; real prompt length unknown until the renderer exists]. Faster only with more GPUs in parallel (cost per run unchanged).
- G3 estimates tested: Modal cost per run was USD 0.70–1.40 → measured ~1.7–1.9 (G3 too low by ~1.5–2×); GPU-min per run 10–14 → ~26; output tokens 100 → 72 (by construction input ~2,000, not a test of the real prompt).
- USD 130 Modal credits ≈ 65–70 full-length runs [MED]. Adaption (same model, ~USD 0.86/run at these token counts, 1,899.8 credits) is cheaper but limited to 50 calls/min (~1 run per 84 min) unless support raises the limit (email sent 09:30 CET).
- Not verified: Modal's limit on simultaneous GPUs for this workspace; numerical equivalence of Adaption-served vs self-hosted model.
