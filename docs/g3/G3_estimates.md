# The Lost Archive II — G3 resources, cost and time (side by side)

10 Dec 2026. Owner: Claude. **Estimates, not measurements.** Confidence per line. Nothing spent; no model called. G4 replaces the LOW lines with measured values.

## 1. Verified facts

| Fact | Source | Conf. |
|---|---|---|
| Adaption balance 1,899.8 credits, 1 credit = USD 1, no expiry, Builder plan | PI screenshot 10 Dec 08:19 | HIGH |
| Modal balance USD 130.00, workspace aliadifenza/main | PI screenshot 10 Dec 08:19 | HIGH |
| Modal plan credits cannot be used for Model APIs (per-token); usable for own GPU compute | modal.com/docs/guide/model-api-pricing | HIGH |
| Modal H100 USD 0.001192/s (≈ 4.29/h); A100-80GB 0.000747/s (≈ 2.69/h) | modal.com/pricing | HIGH (page per-hour column inconsistent) |
| Adaption gemma-4-31b-it (V1 model): 0.09 in / 0.05 cached / 0.34 out credits per M tokens; deepseek-v4-flash 0.045 / 0.0015 / 0.14 | docs.adaptionlabs.ai/inference-stacks/models | HIGH |
| Adaption and Modal model-API pages state no rate or concurrency limits | same pages | HIGH (absence ≠ no limit) |
| V1 ran calls one after another (no concurrency in code): ~3.4 s per call average, 517 input / 74 output tokens per call | 1_lost_archive ledger + runtime | MED |
| Perfect-knowledge solo agent needs 47–73 rounds to open the Archive, 53–83 to escape (50 seeds) | G3 fixture F3 | HIGH (lower bound; LLM agents will be slower) |

## 2. Assumptions

Horizon H = 200 rounds [LOW; the fixture lower bound makes H < ~100 unsafe], 21 agents → at most 4,200 calls per run. Input ≈ 2,000 tokens/call (longer than V1's 517: 210-room world, 200-round memory) [LOW], output ≈ 100 [MED].

## 3. Cost per run (H = 200)

| Route | Per run | 100 runs | 200 runs | 500 runs | Budget covers | Conf. |
|---|---|---|---|---|---|---|
| Adaption gemma-4-31b-it (same model as V1) | ≈ USD 0.80–0.90 | ≈ 90 | ≈ 180 | ≈ 450 | ~2,000 runs | MED (token size LOW) |
| Adaption deepseek-v4-flash (cheaper, different model from V1) | ≈ USD 0.33–0.44 | ≈ 44 | ≈ 87 | ≈ 218 | ~4,000+ runs | MED |
| Modal self-hosted (vLLM, 1×H100, open weights) | ≈ USD 0.70–1.40 GPU time | ≈ 70–140 | over budget | over budget | ~90–180 runs | LOW |

Money is not the binding constraint on Adaption. Modal's USD 130 covers roughly one modest experiment and needs ~2–3 h extra engineering (serving setup); its advantage is control: pinned weights, our own concurrency, no unknown rate limit.

## 4. Time and parallelisation

Parallelism is valid at two levels: (a) **within a round**, the 21 agents decide from the same pre-round state and their effects are applied afterwards in a seeded order, so the 21 calls run at once without changing the science (same as V1's semantics, which ran them one by one); (b) **across runs**, runs are independent. Effective concurrency = 21 × runs in parallel.

| Setting | Round latency | One run (200 rounds) | Runs / hour | Conf. |
|---|---|---|---|---|
| V1 style, sequential | ~70 s | ~4 h | 0.25 | MED |
| 21 calls in parallel, 1 run at a time | ~4–6 s | ~15–20 min | 3–4 | LOW |
| 21 × 10 runs in parallel (210 concurrent calls) | ~4–6 s | ~15–20 min | 30–40 | LOW, depends on Adaption's limit |
| Modal, 1 GPU (continuous batching) | — | ~10–14 GPU-min | ~4–6 per GPU | LOW |

The unknown that decides the schedule is **how many concurrent calls Adaption accepts**. G4 measures it in the first minutes (ramp 21 → 42 → 105 → 210 concurrent calls, watching errors and latency).

## 5. Engine cost

Scripted engine: one 200-round, 21-agent run takes < 0.5 s CPU; the full fixture suite (≈ 320 runs) took 66 s on 2 cores. Negligible next to model calls.

## 6. Calendar risk

Submission Saturday 12 Dec morning. At 30–40 runs/hour, 200 runs ≈ 5–7 h; at 3–4 runs/hour, ≈ 50–65 h (not feasible). Run count must therefore be sized at G4/G5 from measured throughput, prioritising replication of the core contrasts (Decision 11: M ≈ 20 eligible pairs for H1) before breadth. [MED]

## 7. Recommendation: CONDITIONAL GO

Conditions: (1) G4 measures Adaption concurrency, latency and real token counts before any run count is fixed; (2) horizon fixed from G4 behaviour, not below ~150 [LOW]; (3) Qualam's fidelity check of the ENG choices in the pseudocode; (4) G3-D2 decided (A, delivery anywhere). Recommended route: Adaption gemma-4-31b-it (V1 continuity, budget ample); Modal self-hosting as fallback only if Adaption's concurrency is too low.
