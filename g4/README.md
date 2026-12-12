# g4 — Feasibility probes, redesigned world, runners and analysis

Everything that touched a real model lives here: the G4 feasibility probes, the redesigned world (`la3`) used for every later run, the runners for each compute lane, and the analysis scripts.

## World versions

| Path | World | Used by |
|---|---|---|
| `probe/la2/` | First world (copy of G3 `la2`) | Probe runs 1 and 2 (10 Dec, temperature 0) |
| `redesign/la3/` | Storytelling redesign: seven districts, 21 cells, recognizable Archive door, Big Dipper star clues, mirrors (S), alchemical machine (D), scepter (L), perception, gestures, give/snatch, attack/defend, death | Redesign test onward, the T=1.0 feasibility run, α2 Rounds I and II |

`la3/world.py` (`Condition`) holds every experimental setting, including the α2 Round II arms (control, A automatic defense, C no stealing, K Shaolin training). `la3/agent.py` renders the world to each prisoner as a story and parses replies; its prompt text is part of the instrument.

## Runners (`redesign/`)

| File | Lane / purpose |
|---|---|
| `run_g8.py`, `g8core.py` | Main Modal runner: google/gemma-4-31B-it bf16 on vLLM, 8 worlds per H200 in lockstep, T 1.0 / top_p 0.95 / top_k 64, recorded seed per request, spend cap, cloud coordinator, resume |
| `manifests/` | `pilot.json` (G4 T=1.0 feasibility run), `a2r1.json` (α2 Round I), `a2r2.json` (α2 Round II) |
| `run_g8_adaption.py`, `run_adaption_modal.py` | Adaption lane (same model, hosted; no top_k, so a separate configuration, never pooled) |
| `mac_bench.py`, `kaggle_bench_src.py` | Lane benchmarks: Mac (Gemma-4-E4B 4-bit, MLX) and Kaggle (Gemma-4-31B Q4_K_M, llama.cpp) |
| `run_test.py`, `run_retest_*.py`, `run_pack_bench.py`, `adaption_topk_test.py` | One-off G4 tests: redesign test, cost re-test, packing benchmark, top_k check |
| `fixtures_la3.py`, `fixtures_walk.py`, `test_*.py` | Offline deterministic tests (no model) |

Example: `cd g4/redesign && modal run --detach run_g8.py --manifest a2r2 --cap 26` (needs a Modal account; costs money).

Top-level `g4/` scripts are the early G4 measurements: `concurrency_trial.py`, `modal_benchmark.py`, `adaption_limit_test.py`, `probe/probe.py`, `analyze_probe.py`, `diagnose_probe.py`, `run_fixtures_105.py`.

## Analysis (`analysis/`)

| Path | Produces |
|---|---|
| `g4_all_runs.py`, `ecology_t1.py` | G4 comprehensive and T=1.0 ecology assessments |
| `matrix_power_check.py` | Counts and sign-test power for the proposed confirmatory matrix |
| `property_eval_rebuilt/` | **Current** nine-property evaluation (protocol v1.1): deterministic Tier D results; Tier S prepared, not run |
| `property_eval/` | Superseded v0.1/v0.2 property evaluation, kept for the record |
| `alpha2/` | α2 readouts and atlas extraction (`atlas_*.py`, `round1_readout.py`) |

Raw world files (every model call and engine log) are not in this repository; they are kept by the PI. Scripts expect them as input.

## Tests

`python3 g4/redesign/fixtures_la3.py` (16/16), `fixtures_walk.py` (10/10), `test_g8core.py`, `test_arms_r2.py`: all pass offline, no model calls.
