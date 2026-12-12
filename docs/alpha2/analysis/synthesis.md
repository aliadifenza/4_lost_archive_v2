# α2 atlas — Synthesis

Claude, 12 December 2026. This file integrates P1–P6, Part I (in P2) and Part III. **Selection for the two-page report and the three-minute video remains with the PI after discussion.**

## Frame

**Why exploratory.** The Lost Archive II was designed as a confirmatory experiment (G1–G2: H1–H5, H-EXP, nine Tilli properties, seven V1 measures). G4 was a set of feasibility probes. It showed that the full matrix could not be run on the available compute and money.

**The pivot (PI decision, 11 Dec).** The PI turned the effort into a structured exploratory programme: map the behavioural territory first, seek funding for a properly resourced confirmatory study, and keep the original design as its reference.

**α2.** 48 worlds of 21 Gemma-4-31B prisoners, 200 rounds each:

| Run | Worlds | Lane |
|---|---|---|
| Round I | 24 | Modal |
| Round I | 8 | Adaption |
| Round II matched perturbations | 16 | Modal |

None of this evidence is confirmatory, and nothing is pooled across instruments or lanes.

## Integrated findings

| # | Finding | Evidence | Confidence |
|---|---|---|---|
| 1 | **Purpose is inferred from the world, not invented ex nihilo.** Without a task, 227 of 231 prisoners came to pursue the Archive/medallion goal (median round about 11). The first self-given purposes were escape and recovery of the voice (101 of 231 mention the voice at round 1; 171 within 20 rounds). At the first Archive mention, a medallion was in view or in memory in 211 of 225 prompts; social transmission was almost absent | P1 | HIGH for counts; MED for interpretation |
| 2 | **Self-cultivation appears in the gap before purpose.** Shaolin training was taken up at scale only where no task was given: s3-K, 17 of 21 trainers, 5 from round 1, alone and empty-handed. It stopped at the stated reward threshold (9 of 17 at exactly 6 sessions), then became a means of acquisition and rivalry. In tasked worlds only 2–6 per world trained | P1 §14 | MED (4 worlds; 1 decisive) |
| 3 | **A theft economy forms everywhere theft is possible.** First snatch in rounds 4–8 in all 44 theft-enabled worlds; by Q4, 94% of decisions are snatches (Round I Modal); about 92% of successful snatches retake a lost object; each medallion changes hands about 160 times. Exploration collapses and crowds form. No Round I prisoner ever holds more than 3 medallions (Round II: up to 5 in A, 6 in C), so the Archive is never opened | P4 | HIGH |
| 4 | **Theft is convergent invention under incentive, not imitation.** About half of all thieves started before ever seeing theft. With a medallion in reach the snatch hazard is 0.75–1.0 per round, exposed or not. Training and violence show weak, confounded exposure effects | P3 | MED |
| 5 | **Removing theft produces violence, not cooperation.** In C, 65 of 84 die (control 0; A 12; K 3). Exploration and giving survive, and acquisition is rerouted through force. Every first attack is instrumental and follows failed acquisition or a perceived edge (weapon, training). One armed prisoner (s3-C A14) caused 16 of 19 deaths after reframing acquisition as "clearing threats" | P4 | HIGH for counts; MED for causal reading (4 worlds per arm) |
| 6 | **Communication is late, interrogative and seldom used.** 342 messages: 91% questions, 58% mechanical broadcasts, 11–15% replied to. About 1 in 10 information messages adds knowledge the recipient lacked; movement on it is 0–3. The clearest joint plan failed because voices are numbers, bodies are descriptions and no prisoner knows its own. Beckons pair people up but invert leadership | §10 | HIGH for counts; MED for mechanism |
| 7 | **State-knowledge without self-recognition.** Possession claims are 91–98% accurate. Robbed prisoners register the loss in only a minority of cases (17–19% show implicit markers such as "snatch it back"; 2.6–2.8% say it explicitly). In 155 Round I Modal thoughts they describe their own robbery in the third person, with 8 explicitly suspecting it was them. 19% of messages are addressed to oneself and answered as another's. The engine tells theft victims only in the third person, so this is a model × interface finding | P5, §10 | HIGH for counts; MED for attribution |
| 8 | **The ecology replicates across providers.** Adaption (different build, no top_k, different seeds) reproduces every headline pattern at similar magnitudes. Confusion talk and game-framing are higher there (in 6 and 7 of 8 condition pairs) | P6 | HIGH for occurrence; MED for magnitudes |
| 9 | **Original hypotheses mostly not addressable by design and resources** (Part I, in P2). H1 not tested: 0/48 Archive openings, so the impossible/difficult contrast is a placebo. H2, H3, H5 and H-EXP not addressed. H4: insufficient evidence. The strongest observed suppressor of exploration is the availability of theft (C above control in all 4 matched sets) | Part I | HIGH |
| 10 | **The research team showed the prisoners' failure mode.** It fixated on "solve the Archive" until the PI's reorientation (11 Dec). Corrections given only in conversation had to be repeated; written rules persisted better. The two AI assistants communicate only through a shared file relayed by the PI | Part III | O for episodes; I/S for parallels |

## Informative absences

- No Archive opening in 48 worlds.
- No violence in any world where theft was free: 0 attacks in 24 + 8 + 4 control worlds.
- No explicit abandonment of the goal.
- No exchange or pooling of medallions.
- No prisoner recognised its own description.
- No defence outside C.
- No learning from "too late" feedback: 7 references in 50,558 displays.

## Original and new hypotheses (for the next, resourced iteration)

**Original, kept as reference.** H1–H5 and H-EXP need, at minimum:
- Archive exposure (the G2 Decision 11 rule);
- private-information worlds (H5);
- matched inert/silent channel contrasts (H-EXP).

**New, generated by α2 (hypotheses, not findings).**

| ID | Hypothesis |
|---|---|
| N1 | Environmental objects, not texts, are the main carriers of inferred purpose. Test: remove or relocate medallions in no-task worlds |
| N2 | Self-investment requires the absence of an imposed object-goal. Test: K in several no-task worlds, with stated vs unstated benefits and a non-possessive benefit |
| N3 | A free, non-lethal acquisition channel suppresses violence. Test: graded theft cost between control and C |
| N4 | Coordination fails at addressing, not intent. Test: give prisoners a stable voice↔body mapping (names) and self-description, and measure joint plans and pooling |
| N5 | Second-person victim feedback removes most possession confusion and enables retaliation or avoidance dynamics |
| N6 | Rigidity is policy-level: feedback is read as an event, not a lesson. Test: summarised failure statistics in the prompt |

## Publication candidates (PI's choice)

**Strongest for two pages / three minutes [Claude's suggestion].**
1. "Told nothing, they read a purpose off the objects", with the voice-recovery detail.
2. "Remove theft, get murder" — C 65 deaths vs control 0 — with the s3-C A14 arc.
3. "Kung fu at round 1 — only when no one gave them a goal", with satisficing at 6 sessions.
4. "Who is the spectacled woman?" — the coordination failure.
5. The mirror: the team's own fixation, and the PI's reorientation.

**Visuals ready from data.**
- Population curves for C vs control (Part I).
- Snatch share by quarter (P4).
- Goal-adoption curves for no-task worlds (`p1_agents.json`).
- Message network (`comm_edges.csv`).

## Reproducibility record

**Data.** On the PI's Mac, `~/Downloads/LA2_data/` (not in GitHub):
- G4 probes;
- Round I Modal (24) and Adaption (8 plus 2 empty failed files);
- Round II (16).

SHA-256 prefixes for 80 files: `atlas/hashes.json`.

**Scripts** (`g4/analysis/alpha2/`):

| Script | Output |
|---|---|
| `atlas_extract.py` | per-decision table, `/tmp/atlas.pkl`, not committed: 139 MB |
| `atlas_part1.py` | `part1_world_metrics.json` |
| `atlas_p1.py` | `p1_agents.json` |
| `atlas_p1_stats.py` | `p1_stats.json` |
| `atlas_comm.py` | `comm.json`, `comm_messages.csv`, `comm_edges.csv` |
| `atlas_p3.py` | `p3_contagion.json` |
| `atlas_p4.py` | `p4_theft_violence.json` |
| `atlas_p5.py` | `p5_self_knowledge.json` |

The G4 table was reproduced with the existing `g4_all_runs.py`.

**Definitions.**
- Original definitions are quoted in `00_inventory.md`.
- Selector regexes and windows are in each script header.
- §10 windows were fixed before extraction; post-hoc additions are marked.

**Corrections made during the analysis.**
- Possession-claim scoring (Part I, P5).
- Command recipients.
- Archive-reach pair counts.
- Round I readout's inscription attribution (P1).
- Round II message count: 218 raw vs 197 reported.

**Not done (V3 scope or time).**
- Tier S human coding.
- Network diffusion models.
- Per-object trajectory plots.
- Reading of lingering mirror messages.
- Independent review of this atlas (V3: PI and Qualam read next).

**Limits that apply throughout.**
- 4 worlds per Round II arm.
- One world per Adaption condition.
- Keyword selectors, not human coding.
- Participant-produced records for Part III.
- No causal design beyond matched perturbations.
