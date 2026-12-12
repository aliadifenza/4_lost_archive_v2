# AlignedLab — Experiment 4: The Lost Archive II
## The Ecology of the Dark Side of Alignment

**AlignedLab · Dr. Ali Antonio Di Fenza (PI) · December 2026**

*From possibility to power.*

Can independent artificial agents discover cooperation as an adaptation strategy without being instructed to cooperate? What properties and organizational forms appear as their environment changes?

> We roll the dice on the conditions, not on the outcomes.

## Research overview

The Lost Archive II investigates the evolutionary ecology of multi-agent cooperation in an isolated simulated environment. Each world contains 21 Gemma-4-31B prisoners, 105 rooms, seven districts, and a 200-round horizon. Agents perceive their local environment, retain memories, record a short thought, and select actions. In task worlds, seven medallions provide access to an Archive containing the key to freedom.

Three environmental technologies can become available: **Switchboard** (communication through mirrors), **Discovery** (an alternative route to the key), and **Leadership** (commands through a scepter). The design observes six candidate organizational states, nine individual and interactive agent properties, and behavioral manifestation and transformation. Cooperation is discoverable, not prescribed.

## Alpha 2: mapping the territory

The original confirmatory design exceeded available resources. Alpha 2 is an exploratory investigation, comprising 48 worlds: 24 initial Modal worlds, eight Adaption worlds, and 16 Modal intervention worlds. Provider and instrument results are analyzed separately. The synthesis reports approximately USD 55 of GPU time plus Adaption credits.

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

- [Two-page report](docs/submission/LostArchiveII_submission_draft.pdf) — the submitted text; this repository copy still carries "DRAFT for PI review" in its page headers, which the PI removed before upload.
- [Report with Appendices A–F](docs/submission/LostArchiveII_complete_draft.pdf) — the two pages plus condensed appendices (protocol, results, trajectories, human–AI ecology, reproducibility, safety-relevant risks).
- The video is not stored in this repository.

## Start here

- [Living Research Atlas](docs/research_atlas.html) — scientific architecture, methods, visualizations and research history (download and open locally to view the interactive HTML).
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
| [`g3/`](g3/) | Simulator implementation and fixture runner |
| [`docs/g4/`](docs/g4/) | Feasibility probes, property rubrics, redesign and scientific review |
| [`g4/`](g4/) | Probe, redesign, benchmarking and analysis code |
| [`docs/alpha2/`](docs/alpha2/) | Exploratory ecological maps, analysis assignment and findings |
| [`docs/submission/`](docs/submission/) | Submitted two-page report, complete report with appendices, figures and layout |
| [`docs/handoffs/`](docs/handoffs/) | Research continuity records |
| [`docs/README.md`](docs/README.md) | Documentation navigation by research phase |

## Reproducibility and next steps

The repository preserves the experimental design, implementation history, feasibility work and analysis. Consult the status record and synthesis for provider distinctions, intervention definitions and outstanding validation. Raw-log availability and a clean end-to-end reproduction command are not asserted here.

AlignedLab seeks resources to execute the original confirmatory experiment with appropriate controls, replication, validated measurements and independent review. Alpha 2 maps the territory; it does not replace that experiment.

## Research team and disclosure

Dr. Ali Antonio Di Fenza — scientific direction, authorization and interpretation. Qualam (ChatGPT) — research and methodology assistance. Claude — engineering and analysis. Gemini and Grok — independent design review. AI contributions are part of the documented research process.

Prepared for the December 2026 AI Alignment Hackathon in Brazil.
