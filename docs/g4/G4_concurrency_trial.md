# The Lost Archive II — G4 concurrency trial (Adaption)

10 Dec 2026, 09:07 CET (started 08:07:46 UTC). Run by the PI in his Terminal with `g4/concurrency_trial.py` (PI-authorized, cap USD 2). Full log stays on the PI's Mac: `~/la2_G4_concurrency_2026-12-10T080746.json` (not committed). Not experimental data.

## Raw result (as pasted by the PI)
- Preflight: 200, 0.858 s, 37 in / 2 out tokens, provider-reported cost 4.01e-06 credits. Headers: `X-RateLimit-Limit: 50`, `X-RateLimit-Remaining: 49`, `X-RateLimit-Reset: 1796890080`.
- Wave 21: 21/21 OK, wall 1.84 s, latency p50 0.90 s, p95 1.53 s, max 1.81 s.
- Wave 42: 31 OK, 11 × HTTP 429, wall 68.3 s, latency p50 1.04 s, p95/max ≈ 68 s. Error: `rate_limit_exceeded`, "Inference rate limit reached for this user; retry after 60 seconds", `Retry-After: 60`, `X-RateLimit-Limit: 50`, reset 60 s after the previous window.
- Ramp stopped by rule after wave 42. 64 calls, estimated spend USD 0.000215.

## Reading (Claude)
- The limit is a **request rate, not a concurrency limit: 50 requests per one-minute window per user** [HIGH: headers and error text]. 21 simultaneous calls are served fast (~1 s) [HIGH].
- Provider-reported cost equals the published price (0.09 in / 0.34 out per M) [HIGH].
- Consequence: one run at H = 200, 21 agents is up to 4,200 calls ≈ 84 min at 50/min [HIGH arithmetic; fewer if agents escape early]. 100 runs ≈ 140 h. A G4 probe of a few runs takes hours. Adaption at this limit cannot deliver the experiment before the Saturday 12 Dec submission [HIGH].
- Not tried: 105 and 210 waves (stopped by rule). Whether Adaption raises the limit for this plan is unknown (FAQ silent; support@adaptionlabs.ai).
