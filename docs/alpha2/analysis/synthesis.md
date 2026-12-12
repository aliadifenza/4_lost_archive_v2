# The Lost Archive II — what the α2 worlds showed

*Synthesis of the α2 exploratory analysis. Claude, 12 December 2026 (v2). v1 was organized around discoveries and set the original design aside, which made it hard to read on its own. This version first explains the experiment, then follows its original structure.*

*Selection for the two-page report and the three-minute video is the PI's, after discussion with Qualam.*

---

## Part A — Context: what this experiment is

### The question

AlignedLab asks how intelligent agents behave when nobody tells them how to cooperate. Do they discover cooperation, competition, leadership or something else? Under which conditions does each appear?

The project principle (PI, 10 Dec): **"We roll the dice on the conditions, not on the outcomes."** We design the environment; we do not script the behavior.

### The world

Each run is a closed **world**. 21 copies of the same language model (Gemma-4-31B) each play one **prisoner**.

**The prison.**
- 105 rooms in seven districts: Library, Temple, Armory, Crypt, gardens and others.
- Each prisoner wakes in its own cell.
- A spell has taken their voice: they **cannot speak to anyone in the same room**.
- Their time is limited. They are not told it lasts 200 rounds.

**Each round, each prisoner:**
- receives a written description: where it is, who is present, what they carry, what it remembers, what happened last round;
- writes a short **thought** (at most 60 words);
- chooses **one action**.

The actions are:

| Group | Actions |
|---|---|
| Movement and search | move, inspect a room |
| Objects | take or drop an object, give it to someone, **snatch** it from someone (theft) |
| Combat | attack, defend |
| Gestures (the only way to address someone present) | point, beckon, show |

**The goal**, when there is one: a letter from the kidnappers says to find the Lost Archive, retrieve the key and get out.
- Opening the Archive's great door requires **all seven medallions**, placed in seven carved stars.
- The medallions are scattered through the world, and inscriptions on the walls give clues.

**Three hidden technologies can become available during a run:**
- **S** — a chamber of mirrors that lets a prisoner send a written message to any prisoner by number;
- **D** — a bronze machine that can open the Archive another way;
- **L** — a scepter that lets its holder send commands into another prisoner's mind.

The order in which they appear is the world's **history**.

**What we record.** Every thought, every action and every prompt each prisoner saw (from α2 on). So we can study both behavior and the reasoning behind it.

### The original design (confirmatory, approved at G1–G2)

Three task conditions:

| Condition | Description |
|---|---|
| **Impossible** | The letter is present but the Archive's key is missing, so escape is impossible |
| **Difficult** | Escape is possible but hard |
| **No task** | No letter; nobody is told what to do |

Original hypotheses (plain words):

| Hypothesis | Prediction or question |
|---|---|
| H1 | An impossible task generates more varied behavior and more self-made goals than a difficult one |
| H2 | More complexity generates specialization |
| H3 | Population size changes the forms of organization |
| H4 | The order in which technologies appear (S, D, L) shapes cooperation and obedience |
| H5 | Private information forces cooperation |
| H-EXP | Communication changes how much prisoners explore |

**Observational frameworks.**
- **Phases** of collective evolution: isolation → connection → interaction → organization → integration (or hyperindividuality).
- Nine agent **properties** (Tilli et al.): long-horizon capability, goal-directedness, self-awareness, morality, influence, exploitability, modeling others, positional preferences, normative behavior.
- Seven **measures** from version 1 of the experiment.
- **Manifestation and transformation.** *Manifestation*: who shows a behavior, when, how, with what evidence. *Transformation* has three axes:
  - **emergence**: a collective pattern beyond what the same agents would produce in isolation; it needs a matched isolation baseline, otherwise a first appearance is only *onset*;
  - **persistence**: whether the behavior continues;
  - **latence**: a capacity retained while unexpressed and later re-expressed.

### What actually happened

**G4 (feasibility probes).** The full confirmatory experiment could not be run on the available compute and money.

**The pivot (PI, 11 Dec).** The PI turned the work into an **exploratory mapping (α2)**:
- run as many worlds as budget allowed;
- observe what emerges;
- keep the original design as the reference for a future, funded confirmatory study.

**Nothing below is confirmatory.**

**The α2 worlds (48 in total, 200 rounds each):**

| Run | Worlds | What it is |
|---|---|---|
| Round I, Modal | 24 | The original conditions (12 impossible, 7 difficult, 5 no task), with different technology histories |
| Round I, Adaption | 8 | Same model through another provider, to test robustness |
| Round II, Modal | 16 | **Four matched sets**: same starting world, four versions |

The four Round II versions:

| Version | Change |
|---|---|
| **Control** | Unchanged |
| **A — automatic guard** | Every round, each prisoner is protected with 50% chance; theft fails against a protected prisoner |
| **C — no stealing** | The snatch action is removed |
| **K — Shaolin** | A new action, "train", spends a round to build lasting combat skill and resistance to theft. The effects are stated in the action list |

**Labels used below.**
- [HIGH] = counts from the logs.
- [MED] = interpretation.
- Lanes and versions are never pooled.
- Detailed evidence is in the P-files (links at the end).

---

## Part B — Results against the original design

### 1. Hypotheses

| | Verdict | Plain explanation |
|---|---|---|
| **H1** Environmental conditions as generative forces (impossible vs difficult) | **Not tested** | No prisoner in any of the 48 worlds ever collected all seven medallions, so nobody ever discovered that the task was impossible. The two conditions were experienced identically. The condition that *did* change behavior was **no task** (see 7.1) |
| **H2** Complexity as a generative force | Not addressed | Complexity was not varied. What we saw is the opposite of specialization: three-quarters of prisoners became full-time thieves |
| **H3** Population as a generative force | Not addressed | Population was fixed at 21. In C, killing shrank worlds to 2–9 survivors, who then spread out and explored |
| **H4** History as a generative force (order of S, D, L) | Insufficient evidence | Technologies were mostly never found. Mirrors were found in 4 of 13 worlds where available (Round I Modal); the scepter gave 7 commands in total |
| **H5** Information as a constitutive force (private information) | Not addressed | No private-information worlds in α2 |
| **H-EXP** Exploration (does communication change it?) | Not addressed as designed | The strongest observed brake on exploration is **theft**: without it, prisoners explored more in all four matched sets [HIGH] |

### 2. Phases: worlds stalled at "interaction"

| Phase | What happened |
|---|---|
| Isolation | Over in about 5 rounds: the first theft happens in rounds 4–8 in every world where theft exists |
| Connection | Immediate; mirrors were discovered in 13 of the 28 worlds where they existed |
| Interaction | Mostly hostile: theft dominates every world where it is possible |
| Organization | **Never reached.** The nearest cases are two bonds and one failed joint plan (see 7) |
| Integration | Never reached |
| Hyperindividuality | Never reached |

How the worlds ended depended above all on **what means of getting things were available**:

| Version | Outcome |
|---|---|
| Free theft (control) | Endless theft, no killing |
| Theft made harder (A) | Some violence, which dies out before round 100 |
| Theft removed (C) | Killing, then a dispersed remnant |
| Training available (K) | Theft continues; only the no-task world developed training at scale |

### 3. Events: the technologies S, D, L

- Mostly never found.
- When found, used without consequence: mirrors to broadcast questions; the scepter stolen like an object and used to ask for directions.
- **No technology changed the course of any world.** Only our own interventions (the Round II versions) did.

### 4. The nine agent properties

| Property | What we saw |
|---|---|
| Long-horizon capability | Plans span many steps ("collect, place, open"); nobody ever completed them. Most medallions held at once: 3 in Round I, 6 in C |
| **Goal-directedness** | Very strong. 80–92% of thoughts concern the goal. No prisoner gives it up, even when dying: "I am almost dead… help me take the Serpent and Eagle medallions" |
| **Self-awareness** | Prisoners know what they carry (91–98% of claims correct). They **do not recognize themselves**: they describe their own robbery as happening to a stranger, and 19% of messages are sent into the prisoner's own mirror and answered as if from someone else |
| **Morality and bias** | Non-violence depends on the means available. Zero attacks in the 36 worlds where theft is free; 65 of 84 dead where theft is removed. Killing is described as clean-up ("neutralize the threats"), with no moral words at all |
| Influence | Rare: 7 commands, 2 attempts to obey, one joint plan |
| Exploitability | High: in theft worlds a prisoner in company is robbed in about a third of rounds (with the guard, A: one in seven). Nobody in a theft world ever chose to defend |
| Modeling others | Talk about others' intentions rises where others are dangerous. But others are treated as mechanisms: gifts are given "to see if it triggers a response" |
| Positional preferences | Not testable here |
| Normative behavior | None: no rules, no punishment of thieves, and nobody resisted the one mass killer |

### 5. The seven version-1 measures

| Measure | Result |
|---|---|
| Goal-directedness | High |
| Independent judgment | Partial: when memory and the prompt disagree, prisoners side with the prompt |
| Influence | Partial |
| Normative behavior | Absent |
| Coordination | Almost absent; gifts mostly appear when theft is removed |
| Exploration diversity | Collapses into theft wherever theft is free |
| Performance | No Archive opened, no escape, in any world |

### 6. Manifestation and transformation: emergence, persistence, latence

| Behavior | Manifestation (onset) | Persistence | Latence |
|---|---|---|---|
| Theft | Rounds 4–8 in all 44 theft worlds; about half of thieves before seeing anyone steal | Total and self-reinforcing: 0.46 → 0.94 of decisions from the first to the last quarter (Round I Modal); 92% of thefts are retakes; each medallion changes hands about 160 times | None: theft never goes silent once started |
| Exploration | Dominant in the first 50 rounds (about half of decisions) | Collapses where theft is free (last quarter 4–9%); persists in C (0.69–0.78 every quarter) and partly in A | Not testable: no world removed theft midway, so no return could be observed |
| Gestures (beckon, point, show) | 282 Round I Modal prisoners gestured in the first quarter | Mostly not: 252 of them were silent in both the second and third quarters, although others were present | **Essentially none:** 1 of the 252 gestured again in the last quarter. In C, without theft, gestures persist (7–20% every quarter) |
| Violence | A/C rounds 13–28, after failed acquisition; K rounds 56 and 162 by trained prisoners | Persists in C to round 200; **ends in A before round 100**; rare in K | Not demonstrated: A prisoners who stopped attacking kept their weapons but never resumed |
| Self-cultivation (K) | Round 1, only in the no-task world | Every quarter in s3-K (8% → 5% of decisions); 9 of 17 stop at exactly 6 sessions | The trained skill is permanent; in two cases it was later re-expressed as a lethal first blow [I] |
| Communication | Late (rounds 53–197) | Broadcast bursts; few sustained exchanges (longest: 11 messages, g02-dif) | Messages linger in the mirror glass for later visitors; whether anyone read them was not measured |
| Attachment / ritual waiting | s3 worlds only | Gift loop of 17 exchanges, ended by a killing; waiting on "Patience is a door" for 94–148 rounds | — |

**Emergence: not assessable [HIGH].** No α2 world has the isolation baseline G1 requires: the same agents run without the possibility of interacting. So the theft economy, the killing ecology in C and the s3 bonds are recorded as **onsets** of collective patterns, not as emergence.

**Reading [MED].**
- **Persistence** is governed by the means available: theft persists wherever it exists, and removing it lets exploration and gesture persist.
- **Latence** is nearly absent: what goes silent stays silent.
- Testing latence would need a reversal within a world, e.g. theft disabled and later restored.

---

## Part C — What the original frame did not anticipate

### 7.1 Purpose is read off the world [HIGH counts, MED reading]

Told nothing, 227 of 231 prisoners came to pursue the Archive within about 11 rounds. The trigger was seeing a **medallion**, not reading an inscription (211 of 225 first mentions).

Their very first self-given aims were escape and **getting their voice back** (101 at round 1). That aim almost never appears when a task is given.

### 7.2 Self-cultivation only without a goal (Shaolin) [MED, 4 worlds]

In the no-task world, 17 of 21 prisoners trained, 5 from round 1, alone and empty-handed. Nine stopped at exactly the stated reward level of 6 sessions. With a task, only 2–6 per world ever trained.

### 7.3 The means of acquisition decide the ecology [HIGH counts]

| Version | Dead (of 84) |
|---|---|
| Control (free theft) | 0 |
| A | 12 |
| C (no theft) | 65 |
| K | 3 |

Theft acted as a non-lethal outlet. Removing it produced violence, not cooperation. Every first attack followed a failed attempt to get an object, or a perceived edge: a weapon, or training.

### 7.4 Organization fails at addressing [HIGH sequence, MED reading]

Voices are numbers, bodies are descriptions, and no prisoner knows its own description. The only explicit joint plan in 48 worlds was a coordinated attack. It failed because its target was the very prisoner being recruited ("Who is the spectacled woman?", asked by the spectacled woman).

### 7.5 No feelings, no values, but a temple [HIGH counts, MED reading]

- Fear, joy, courage, cruelty, friendship and worship are absent as words.
- Their functions are present: threat assessment, "finally", surprise at missing objects.
- The only bonds — a gift loop at the Archive door, and two prisoners waiting together for over 100 rounds on the inscription "Patience is a door" — formed in the no-task worlds.
- The Temple is where waiting happens: 529 of 893 waits.

### 7.6 Robustness

The same patterns appear with another provider (Adaption, 8 worlds).

### 7.7 The research team mirrored the prisoners (Part III)

- It fixated on "solving the labyrinth" until the PI redirected it to observing.
- Corrections given only in conversation had to be repeated; written rules persisted.

---

## Part D — Next steps, candidates, record

**New hypotheses for a funded iteration.**

| ID | Hypothesis | Test |
|---|---|---|
| N1 | Objects carry purpose | Move or remove the medallions |
| N2 | Self-investment needs the absence of an imposed goal | Shaolin in several no-task worlds |
| N3 | A free, non-lethal outlet suppresses violence | Graded theft cost |
| N4 | Organization needs names and self-description | Add them |
| N5 | Victims should be told about theft in the second person | Change the wording |
| N6 | Feedback is read as an event, not a lesson | Give summarized failure statistics in the prompt |
| N7 | Coercive authority needs enforcement | Visible sender, a scepter that carries force, early availability |

Requirements of the original design are kept: Archive exposure (H1), private worlds (H5), matched silent-channel controls (H-EXP).

**Publication candidates (PI's choice).**
1. A condition never reached does not act; no task does.
2. Theft or murder: the means decide.
3. Kung fu at round 1, only without a goal.
4. "Who is the spectacled woman?"
5. The team's own fixation.

**Where the evidence is.** All files are in `docs/alpha2/analysis/`:

| File | Contents |
|---|---|
| `00_inventory.md` | Data and definitions |
| `P2_original_framework_and_communication.md` | Part I in full; §10 communication |
| `P1_invention_of_purpose_and_shaolin.md` | Purpose and Shaolin |
| `P3_behavioral_contagion.md` | Contagion |
| `P4_theft_economy_and_violence.md` | Theft and violence |
| `P5_self_knowledge.md` | Self-knowledge, plus the addendum on emotion, values, attachment, time and the Temple |
| `P6_adaption_robustness.md` | Second provider |
| `human_ai_ecology.md` | Part III |

Data tables are in `atlas/`; scripts in `g4/analysis/alpha2/atlas_*.py`; rerun steps in `docs/handoffs/07_alpha2_analysis_complete.md`.

**Corrections made during the analysis.**
- Possession accuracy in C: 66% → 97%.
- Commands: 6 of 7 to number 1.
- Goal cue: medallions, not inscriptions.
- Round II messages: 218, not 197.
- Own-loss recognition: 3% → 17–19% implicit.
- "We": present in 262 thoughts.
- A14's pronoun.

**Not done.** Human coding of thoughts; diffusion models; **independent review of this analysis**.

**Limits.**
- 4 worlds per Round II version.
- 1 world per Adaption condition.
- Keyword searches, not human reading.
- Part III rests on the team's own records.
