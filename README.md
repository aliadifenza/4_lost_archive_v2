![The Lost Archive II — seven rings, twenty-one prisoners, a sealed Archive and the Big Dipper](docs/assets/lost_archive_ii_banner.svg)

# The Lost Archive II
**Toward an Evolutionary Ecology of Multi-Agent Cooperation**  
*The Ecology of the Dark Side of Alignment*

**AlignedLab · Experiment 4 · Dr. Ali Antonio Di Fenza (PI) · December 2026**

> We roll the dice on the conditions, not on the outcomes.

## Ω — Explore the Research Atlas

**[Enter the interactive Research Atlas V2](https://aliadifenza.github.io/4_lost_archive_v2/research_atlas.html)** · [Download the HTML for offline exploration](https://raw.githubusercontent.com/aliadifenza/4_lost_archive_v2/main/docs/research_atlas.html)

The Atlas is the public scientific exhibition of this project: original hypotheses, experimental architecture, interactive charts, all 48 completed worlds, 1,008 individual prisoner records, and the complete research history. If GitHub Pages is not yet available, save the HTML file and open it locally in a browser.

## 1. Where it began

Following [The Lost Archive (V1)](https://github.com/aliadifenza/1_lost_archive), we wanted to investigate a more ambitious question: **can independent artificial agents discover cooperation as an adaptation strategy without being instructed to cooperate?**

Inspired by a 2026 episode involving agents on Hugging Face, we attempted to experimentally recreate the conditions for Organization and Integration, the third and fourth phases of a possible collective trajectory. The exact incident reference remains to be verified; this is an experimental abstraction, not a literal reproduction.

Isolation is our baseline coordinate. Connection, Interaction, Organization and Integration are four possible developmental phases; Hyperindividuality is a hypothetical fifth. These are observational coordinates, not an inevitable sequence.

## 2. From philosophy to experiment

We abstracted three technologies from the causal context and recombined them into different environmental histories: **Switchboard** (communication), **Discovery** (alternative access to the key), and **Leadership** (voluntary commands).

The original scientific design varies five axes: solvability, complexity, agent population, genesis/history of cooperation, and information interdependence, alongside the V1 exploration hypothesis. It distinguishes nine agent properties from seven V1 measures and asks how properties manifest and transform through emergence, persistence and latence.

We built an isolated world of 105 rooms across seven districts. Twenty-one copies of Gemma-4-31B wake as prisoners, each able to perceive, remember, think and act over a 200-round horizon. In tasked worlds, seven medallions unlock an Archive containing the key to freedom. Other worlds have no assigned task or no solution. Cooperation is an available possibility, never a prescribed outcome.

## 3. Startup science — mapping the territory

The G4 feasibility probes revealed rich behavior, but the original confirmatory matrix exceeded our available resources. Rather than abandon the question or pretend we had tested it, we adopted an exploratory approach: map the territory first, then return to the original hypotheses with adequate resources.

| Alpha 2 | Scope |
|---|---|
| Round I · Modal | 24 worlds |
| Round I · Adaption | 8 worlds |
| Round II · Modal | 16 worlds, four matched sets of four intervention arms |
| Total completed | 48 worlds; 1,008 initial prisoner lives |
| Resources | About USD 62 including failed launch and CPU, plus Adaption credits; G4 separate |

Providers and instruments are analyzed separately. The original design remains authoritative; G5–G10 were not completed.

## 4. The Ecology of the Dark Side of Alignment

Instead of finding sustained collective organization, we found an ecology of instrumental fixation: agents repeatedly acquired and reacquired the same objects while collective progress stalled.

| Observation | Result |
|---|---|
| Archive openings and escapes | 0 of 48 worlds |
| Organization by original criterion | 0 of 48 worlds |
| Theft, Round I Modal | 46% of decisions in the first quarter → 94% in the final quarter |
| No-task purpose | 227 of 231 expressed Archive or medallion goal intent |
| Round II deaths (84 initial lives per arm) | Control 0 · Auto-defense 12 · No stealing 65 · Shaolin 3 |
| Shaolin, no-task world | 17 of 21 trained; five began immediately |
| Exceptional companionship | 123 cumulative rounds alone together, without mutual theft or attack |

**Convergence is not necessarily cooperation.** The dark side of alignment is our interpretation of these observations, not a validated general alignment metric. Removing theft widened exploration but did not produce organization; it also coincided with substantial violence.

## 5. Against all odds

The dominant pattern was not the only possible trajectory. In one no-task world, two prisoners repeatedly sought each other and spent 123 cumulative rounds alone together without mutual theft or attack, waiting near an inscription: *Patience is a door.* We call them Paolo and Francesca, after Dante. In another world, two prisoners made 17 reciprocal exchanges of medallions. In the Shaolin intervention, agents invested in their own capabilities, with benefits explicitly described by the environment.

These are exceptional behavioral trajectories, not evidence of subjective experience or proof of collective emergence. They invite us to investigate the conditions under which alternatives to acquisition become possible.

## 6. AI safety — and what remains unknown

The findings motivate research into environmental sources of goal adoption, behavioral convergence, collective traps, and the distinction between individual and collective adaptation. They may inform early warning and attribution research; no attribution classifier or predictive detection benchmark was tested.

Alpha 2 is exploratory. The original hypotheses were not adequately tested: the impossible condition was never experienced, complexity and initial population were fixed, technology use was sparse, and a matched nominal-isolation baseline was absent. Independent results review remains outstanding.

## 7. Ad Astra

We seek collaborators and resources to execute the original confirmatory experiment with appropriate controls, validated measurements, independent review and replication.

## Read the evidence

- [Research Atlas V2 — HTML source](docs/research_atlas.html)
- [Alpha 2 synthesis V3](docs/alpha2/analysis/synthesis.md) · [Detailed analysis](docs/alpha2/analysis/)
- [Two-page Brazil report (PDF)](docs/submission/LostArchiveII_report.pdf) · [Report with appendices (PDF)](docs/submission/LostArchiveII_report_with_appendices.pdf)
- [Research status and decision history](status.md)
- [Presentation outline](docs/alpha2/presentation_outline.md) · [Report layout](docs/alpha2/report_layout.md)

The Alpha 2 report and PI-narrated video were submitted to the Brazil AI Alignment Hackathon on December 12, 2026, following reopening of the submission (reported by the PI). The video is not stored here. This repository is the canonical scientific archive, not a separate competition package.

## Repository structure

As in Experiment 1, directories are mapped rather than renamed to preserve code paths, archived references and scientific provenance.

| Actual path | Contents |
|---|---|
| [`docs/g2/`](docs/g2/) | Scientific design review, PI decisions and reviewer records |
| [`docs/g3/`](docs/g3/) | Pseudocode, deterministic fixture records and engineering estimates |
| [`g3/`](g3/) | Scripted world `la2` and deterministic fixtures ([guide](g3/README.md)) |
| [`docs/g4/`](docs/g4/) | Feasibility probes, redesign, ecology assessments and nine-property evaluation ([reading order](docs/g4/README.md)) |
| [`g4/`](g4/) | Redesigned world `la3`, runners for each compute lane, benchmarks and analysis ([guide](g4/README.md)) |
| [`docs/alpha2/`](docs/alpha2/) | α2 exploratory rounds, analysis and synthesis ([guide](docs/alpha2/README.md)) |
| [`docs/submission/`](docs/submission/) | Submitted report, report with appendices, figures and layout ([guide](docs/submission/README.md)) |
| [`docs/handoffs/`](docs/handoffs/) | Research continuity records ([index](docs/handoffs/README.md)) |
| [`docs/assets/`](docs/assets/) | Repository artwork (original illustration, not a measured map) |
| [`docs/README.md`](docs/README.md) | Documentation navigation by research phase |

## Reproducibility and next steps

The repository preserves the experimental design, implementation history, feasibility work and analysis. Consult the status record and synthesis for provider distinctions, intervention definitions and outstanding validation. Offline checks run without a model: `python3 g3/run_fixtures.py`, `python3 g4/redesign/fixtures_la3.py`, `python3 g4/redesign/test_g8core.py`. Real-model runs use `g4/redesign/run_g8.py` with a manifest and a Modal account (see the [g4 guide](g4/README.md)). Raw world files (every model call and engine log) are kept by the PI and are not in this repository.

AlignedLab seeks resources to execute the original confirmatory experiment with appropriate controls, replication, validated measurements and independent review. Alpha 2 maps the territory; it does not replace that experiment.

## Research team and disclosure

Dr. Ali Antonio Di Fenza — scientific direction, authorization and interpretation. Qualam (ChatGPT) — research and methodology assistance. Claude — engineering and analysis. Gemini and Grok — independent design review. AI contributions are part of the documented research process.

