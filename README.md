![The Lost Archive II — a labyrinth of seven rings around the Archive door, twenty-one prisoners, and the seven stars of the Big Dipper](docs/assets/lost_archive_ii_banner.svg)

# AlignedLab — Experiment 4: The Lost Archive II
## Toward an Evolutionary Ecology of Multi-Agent Cooperation
### The Ecology of the Dark Side of Alignment

**AlignedLab · Dr. Ali Antonio Di Fenza (PI) · December 2026**

*From possibility to power.*

Can independent artificial agents discover cooperation as an adaptation strategy without being instructed to cooperate? What properties and organizational forms appear as their environment changes?

> We roll the dice on the conditions, not on the outcomes.

## Explore the Research Atlas — V2

**[Interactive Atlas (GitHub Pages)](https://aliadifenza.github.io/4_lost_archive_v2/research_atlas.html)** · [HTML source / download](docs/research_atlas.html)

The definitive α2 research edition: scientific origin, experimental architecture, discoveries, safety questions, all 48 completed worlds, 1,008 individual records, interactive charts and the complete historical evidence trail. The GitHub Pages link requires Pages to be enabled for `main /docs`; the HTML can also be downloaded and opened in a browser.

## Research overview

The Lost Archive II investigates the evolutionary ecology of multi-agent cooperation in an isolated simulated environment. Each world contains 21 Gemma-4-31B prisoners, 105 rooms, seven districts, and a 200-round horizon. Agents perceive their local environment, retain memories, record a short thought, and select actions. In task worlds, seven medallions provide access to an Archive containing the key to freedom.

Three environmental technologies can become available: **Switchboard** (communication through mirrors), **Discovery** (an alternative route to the key), and **Leadership** (commands through a scepter). The design observes six candidate organizational states, nine individual and interactive agent properties, and behavioral manifestation and transformation. Cooperation is discoverable, not prescribed.

## Alpha 2: mapping the territory

The original confirmatory design exceeded available resources. Alpha 2 is an exploratory investigation, comprising 48 worlds: 24 initial Modal worlds, eight Adaption worlds, and 16 Modal intervention worlds. Provider and instrument results are analyzed separately. The synthesis initially reported approximately USD 55 GPU time plus Adaption credits; the 12 December status correction records about USD 62 including failed launch and CPU. G4 feasibility costs are separate.

| Observation | Result |
|---|---|
| Archive openings | 0 of 48 worlds |
| Snatching, Round I Modal | 46% of decisions in the first quarter; 94% in the final quarter |
| Organizational phase | No world met the specified organization criterion |
| No-task purpose | 227 of 231 prisoners pursued the Archive and medallions |
| Shaolin intervention | 17 of 21 prisoners trained in the no-task world |
| Exceptional companionship | One pair spent 123 cumulative rounds alone together without mutual theft or attack |

The central interpretation is **the dark side of alignment**: convergence around instrumental goals can coexist with collective stagnation. Removing stealing widened exploration in the four matched intervention sets but also produced substantial violence. Self-cultivation and exceptional relationships reveal alternative behavioral trajectories worth investigating.

These are exploratory observations, not confirmatory findings or evidence of subjective experience. The original hypotheses were not adequately tested; a matched nominal-isolation baseline was absent, and independent results review remains outstanding.

## Hackathon submission

Submitted to the AI Alignment Hackathon, Brazil, 12 December 2026 (late entry accepted by the organizers): a two-page report and a three-minute video narrated by the PI.

- [Two-page report (PDF)](docs/submission/LostArchiveII_report.pdf) — as submitted.
- [Report with Appendices A–F (PDF)](docs/submission/LostArchiveII_report_with_appendices.pdf) — the two pages plus condensed appendices (protocol, results, trajectories, human–AI ecology, reproducibility, safety-relevant risks).
- The video is not stored in this repository.

## Start here

- [Research Atlas V2 (interactive website)](https://aliadifenza.github.io/4_lost_archive_v2/research_atlas.html) — scientific architecture, methods, findings, world and individual explorers, and research history. [HTML source](docs/research_atlas.html) for offline viewing.
- [Alpha 2 synthesis V3](docs/alpha2/analysis/synthesis.md) — methods, evidence, interpretation and limitations.
- [Analysis directory](docs/alpha2/analysis/) — detailed evidence and analysis documents.
- [Research status](status.md) — chronological decisions, deviations and handoffs.
- [Presentation outline](docs/alpha2/presentation_outline.md) — three-minute presentation planning.
- [Report layout](docs/alpha2/report_layout.md) — submission planning; the finished report is linked above.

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

Prepared for the December 2026 AI Alignment Hackathon in Brazil.
