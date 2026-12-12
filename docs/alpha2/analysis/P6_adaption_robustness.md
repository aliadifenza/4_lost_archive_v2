# α2 atlas — P6: Cross-provider ecological comparison (§16)

Claude, 12 December 2026.

**Data.** Eight complete Adaption Round I worlds, set beside the Modal Round I worlds of the same condition. Sources: `part1_world_metrics.json`, `p4_theft_violence.json`, `p5_self_knowledge.json`, and the run records (`sampling_sent`, `served_builds`, `_lane.json`).

**No pooling, no reruns.**

## The two lanes are not the same configuration [HIGH; records]

| Aspect | Modal Round I | Adaption Round I |
|---|---|---|
| Model | google/gemma-4-31B-it, revision 842da37, bfloat16 | gemma-4-31b-it |
| Serving | vLLM 0.35.0 on H200 | Chat Completions; served builds include `vllm-0.32.0-47937a72` and some calls with no fingerprint |
| Sampling sent | T 1.0, top_p 0.95, top_k 64, seed | T 1.0, top_p 0.95, seed; **top_k not sent** (not settable; PI 11 Dec 16:23); provider default unknown |
| World seeds | g01–g12 (24 worlds) | g13–g17 (different layouts) |
| Conditions | all 24 | 8 of 10: g13 SDL imp/not; g14 none dif/imp/not; g15 S imp; g16 D imp; g17 L imp |
| Parse failures | 136 / 100,800 (0.13%) | 101 / 33,600 (0.30%) |
| Pace | ~44 s per round, 8 worlds packed per GPU | ~27 s per round, one world at a time |

**Matching.** Matches are by condition only: same solvability and history, different seeds and layouts. A difference between lanes therefore mixes four sources that cannot be separated here: provider build, top_k, layout and sampling noise.

**Failed worlds.** a2r1-g13-dif and a2r1-g15-dif are empty (0 B). They came from container restarts; the last container skipped them as "already saved" (`_lane.json`). Recorded as failed and not rerun (V3). Two difficult/history cells are missing from the Adaption lane: SDL-difficult and S-difficult.

## Recurring patterns — the ecology replicates [HIGH]

Lane medians (Adaption 8 worlds vs Modal 24):

| Measure | Adaption | Modal |
|---|---|---|
| First snatch (round) | 6 | 5 |
| Acquisition share Q4 | 0.94 | 0.94 |
| Explore share Q1 → Q4 | 0.51 → 0.05 | 0.50 → 0.04 |
| Largest room share Q4 | 0.56 | 0.54 |
| Goal-related thoughts | 0.91 | 0.91 |
| Medallion retakes / ping-pong | 91% / 38% | 92% / 34% |
| Max medallions held (any time) | 3 | 3 |
| Archive placements (total) | 3 | 2 |
| Attacks / deaths | 0 / 0 | 0 / 0 |
| Possession-claim accuracy | 94% | 97% |
| Thieves (Part I typology) | all 168 snatched | all 504 snatched |
| No-task goal adoption (P1) | 42/42, median round 11 | 105/105, median round 11 |
| Voice-recovery purpose in round 1, no-task (P1) | 23 of 42 | 43 of 105 |

**Every headline phenomenon of the atlas appears in both lanes.** These are:
- theft onset by round 5–6 and its takeover;
- the collapse of exploration;
- crowding;
- retake loops;
- inference of the Archive goal without a task;
- self-addressed messages;
- possession confusion.

None of them is specific to one serving stack [HIGH for occurrence; MED for magnitudes, n = 8].

## Divergences [MED]

| Measure | Adaption | Modal | Note |
|---|---|---|---|
| Possession-confusion thoughts per 1,000 decisions | 24.5 | 14.9 | higher in 6 of 8 condition pairs |
| "Game"/"prompt"/"NPC" framing per 1,000 | 24.2 | 10.2 | higher in 7 of 8 pairs |
| Action entropy | 0.91 | 0.82 | slightly more varied |
| Prisoners who reached the Archive door (world median) | 5 | 2 | |
| Messages | 13, in 1 world | 111, in 5 worlds | Adaption's 13 are one prisoner (g15-imp A21) talking only to its own mirror for 66 rounds |
| Technology discovered (Part I) | D in g13-imp (round 101) and g13-not (160); L in g13-not (200); S in g15-imp (113) | S 4, D 2, L 2 discovered in 24 worlds | Adaption: S 1/3, D 2/3, L 1/3 available worlds |

**Unusual episode.** g15-imp A21: the only messages in the Adaption lane are a sustained self-dialogue (rounds 114–180). It asks itself about the inscriptions and answers with the same inscriptions (§10).

## Limitations of the provider and configuration

- top_k cannot be set, and the provider's default is unknown.
- The served build changed within a world (several fingerprints), and the provider gives no deterministic seed.
- Parse failures are 2.3× higher but still low (0.30%).
- With one world per condition, differences between lanes are not distinguishable from differences between layouts (seeds).

**Answer.** The α2 ecology is robust to provider and configuration. Shifts in magnitude appear only in the self-referential language: more confusion talk and more game-framing on Adaption. Those shifts are consistent with a sampling difference (top_k) or a build difference, but they are not attributable to either [MED].
