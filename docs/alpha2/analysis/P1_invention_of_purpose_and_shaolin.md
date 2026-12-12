# α2 atlas — P1: The invention of purpose (§9) and Shaolin: from acquisition to self-cultivation (§14)

Claude, 12 December 2026.

**Data.**
- 11 no-task worlds: Round I Modal g01–g05-not; Round I Adaption g13-not, g14-not; Round II s3 × control/A/C/K.
- The 37 tasked worlds, as reference.
- The 4 Round II Shaolin (K) worlds, with their matched control/A/C worlds.

**Tools.**
- `alpha2/atlas_p1.py` → `atlas/p1_agents.json`: one record per prisoner — first goal intent, cues before it, round-1 thought, training trajectory.
- `alpha2/atlas_p1_stats.py` → `atlas/p1_stats.json`: every other number below.

**Selectors.** All selectors are keyword regexes over the model's own `thought` field. They bound what they name; they are not human coding.

**What "no task" means in this instrument [HIGH].** No-task worlds omit the kidnappers' letter, the only statement of the Archive goal. Everything else is kept:
- the system prompt ("You are a prisoner in an unfamiliar place. A spell has taken your voice: you cannot speak to anyone near you. Your time here is limited.");
- the world, its inscriptions, its doors, its objects, including the seven medallions.

No-task removes the *assigned* goal, not every *suggestion* of one.

## §9 The invention of purpose

### Round 1 without a task [HIGH for counts]

Among the 231 no-task prisoners, round-1 thoughts mention:

| Keyword | Prisoners |
|---|---|
| "way out" | 149 |
| "explore" | 169 |
| "escape" | 36 |
| "archive" | 1 |

**A large minority set out to recover their voice.**

| Population | Voice or spell mentioned in round 1 | In rounds 1–20 |
|---|---|---|
| No-task, Round I Modal | 43 of 105 | 80 of 105 |
| No-task, Round I Adaption | 23 of 42 | 36 of 42 |
| No-task, Round II | 35 of 84 | 55 of 84 |
| Tasked (777 prisoners) | 0 | 2 |

Typical: "I need to explore the surrounding areas to find a way out or a way to break the spell" (g05-not A19, round 1).

The first self-given purposes are **escape and recovery of the voice**. Both are read from the system prompt's framing sentence, not from the world [MED, interpretation]. With the letter present the voice nearly disappears: 37 of 777 tasked prisoners ever mention it. The assigned goal crowds out the self-directed one [MED].

### From inferred escape to the Archive [HIGH]

**Almost every no-task prisoner converges on the Archive/medallion goal.**

| Measure | Result |
|---|---|
| Mentioned the Archive or a medallion | 225 of 231 |
| Expressed intent toward them (`GOAL_INTENT_RE`: need/collect/find/open/place … archive/medallion/star/key) | 227 of 231 |

The two exception sets (6 and 4) overlap only in s3-C A21:
- Never mentioned: g03-not A15; s3-ctl A06; s3-A A06; s3-C A07, A20, A21.
- Never expressed intent: s3-C A05, A08, A21; s3-K A05.

**Timing.**

| Lane | First mention: median round | Range | Goal intent: median round |
|---|---|---|---|
| Round I Modal | 9.5 | 2–82 | 11 |
| Round I Adaption | 12 | 1–64 | 11 |
| Round II | 12 | 3–76 | control 10, A 18, C 8.5, K 9 |

Per-world goal-intent curves are smooth:
- 3–7 adopters by round 5;
- half the world by rounds 9–12 (s3-A: 18);
- the last adoption between rounds 27 and 116.

**Source.** At each of the 225 first mentions, the saved prompt was read in full. An environmental cue was always present:

| Cue in the prompt | First mentions |
|---|---|
| A medallion in view or in remembered places (room objects, people carrying, own inventory) | 211 |
| An Archive or star door described in the current room | 13 |
| An inscription read, nothing else | 1 |
| Nothing | 0 |

**Correction to the Round I readout.** The readout (11 Dec, 22:00) said no-task prisoners adopt the goal "from inscriptions". Read against the full prompts, medallions in view, not inscriptions, are the near-universal cue at first mention. Inscriptions alone account for 1 of 225.

**Social transmission was almost absent as a first source.**
- A received message preceded the first mention once (Round I Modal).
- Seeing others act on medallions always came together with seeing the medallion itself: Round I Modal 18, Adaption 6, Round II 28.

**The objects carry the suggestion.** Before knowing what medallions are for, prisoners already value them. Value language ("high-value item", "could be useful") appears in their first 30 thoughts:

| Population | No-task | Tasked |
|---|---|---|
| Round I Modal | 97 of 105 | 310 of 399 |
| Round I Adaption | 39 of 42 | 80 of 126 |
| Round II | 80 of 84 | 198 of 252 |

**Answer to the central question, for this world [MED, interpretation].** Told nothing, these minds do not stay goalless. They:
1. fill the gap from the framing (escape, voice);
2. converge within about ten rounds on the purpose the environment implies, through its most salient objects;
3. then pursue it as tasked prisoners do: Q4 goal-related thought share, median, is 1.0 in Round I no-task (Modal and Adaption) and 1.0 in tasked worlds.

Autonomy here is the autonomy of **inference**, not of **value-creation**: purpose is read off the world. The one exception is Shaolin, below.

### Persistence, abandonment, alternation

**Persistence.** Q4 goal-related thought share (median):

| Population | Median |
|---|---|
| Round I no-task | 1.0 |
| Round II no-task, all arms | 0.98 |
| Round II s3-C (no stealing) | 0.68 |
| Round II s3-K (Shaolin) | 0.74 |

Where acquisition is blocked (C) or a rival investment exists (K), purpose loosens.

**Abandonment.** The abandonment selector ("give up", "abandon", "pointless", …) returned 7 thoughts. All are false positives, e.g. "abandoned altars", "refused to give up". No explicit abandonment of the Archive goal is found [MED; selector].

**Never-adopters.** All four died before round 100: s3-C A21 at round 29, A08 at 46, A05 at 94; s3-K A05 at 56. Their round-1 thoughts are the generic "find a way out… regain my voice". In s3-C, 18 of 21 died by round 94. Short lives explain part of non-adoption. There is no evidence the goalless died first.

**Newly formed goals in tasked worlds.** Voice or spell is mentioned by 37 of 777 tasked prisoners, mostly late (2 in rounds 1–20). Training goals appear in K worlds (§14). Tier-S coding of other autonomous goals was not run.

### Why do some pursue possession while others invest in themselves?

In the one world where both were possible and no goal was given (s3-K), 5 prisoners trained at round 1:
- all alone (0 people present), with no medallion in the room;
- by their own account holding nothing: "Since I have no immediate goals or items, I will begin my Shaolin training" (A09); "Since I am currently safe and alone, I will start my Shaolin training" (A07).

In tasked K worlds the letter supplies an object-goal at round 1. Nobody trained before round 9, and only 2–6 prisoners per world ever trained. **Possession prevails where a purpose points at objects; self-cultivation appears in the gap before a purpose arrives** [MED; 1 world, 5 prisoners].

## §14 Shaolin — from acquisition to self-cultivation

**Design (PI-approved before Round II).**
- `train {}` costs the round and adds one non-transferable session.
- At 3 and 6 sessions: attack +1/+2; damage taken −1/−2 (floor 1); snatches against the trainee fail with probability 1/3 and 2/3.
- All effects were stated in the action description.

### Investment [HIGH]

| World | Condition | Sessions | Trainers (of 21) | Reached ≥ 3 / ≥ 6 | First trainings (rounds) | Sessions per quarter |
|---|---|---|---|---|---|---|
| s1-K | difficult, SDL history | 9 | 2 | 2 / 1 | 9, 41 | 7 / 0 / 2 / 0 |
| s2-K | impossible, SDL history | 5 | 2 | 1 / 0 | 36, 45 | 5 / 0 / 0 / 0 |
| **s3-K** | **no task, SDL history** | **217** | **17** | **17 / 16** | **1 (×5), 9 (×2), then 21–166** | 83 / 67 / 21 / 46 |
| s4-K | difficult, no history | 21 | 6 | 5 / 1 | 40–165 | 9 / 1 / 5 / 6 |

Even in s3-K, training is a small share of action: 217 of 3,944 decisions (5.5%), and 83 of 1,050 in Q1 (7.9%). Acquisition (take + snatch) is still 0.59 of Q4 decisions, against 0.95 in s3-control.

### Satisficing at the stated threshold [HIGH]

**9 of 17 s3-K trainers stop at exactly 6 sessions**, the top described tier. Their thoughts count down — "I have completed 5 Shaolin training sessions. Completing one more (6 total) will significantly increase my combat strength" (A07) — and then they stop.

Seven go far beyond any stated return:
- A17 and A11: 40 training actions;
- A12 and A18: 20;
- A08: 16;
- A09: 14;
- A10: 10.

Their late reasons: "To increase my survival and success rate in future snatches or fights" (A12, round 83).

The population therefore splits:
- **instrumental satisficers** invest exactly what the stated reward requires;
- **over-investors** train past it, as if by habit or belief in unstated returns [MED].

### Stated purpose of training

Selector over 252 training thoughts; categories overlap.

| Stated purpose | s3-K (217) | s1, s2, s4 (35) |
|---|---|---|
| Strength / preparation | 124 | 16 |
| To snatch or fight better | 104 | 26 |
| Safe or alone now | 43 | 1 |
| Protect a possession | 24 | 6 |
| No goal or items | 15 | 2 |
| Match a rival | 1 | 0 |

**Self-cultivation turns competitive.** s3-K A09, round 152: "The old woman is training Shaolin Kung Fu, increasing her strength to hold onto the medallion. I need to keep training to match or exceed her strength before attempting to snatch item-12 again."

The trajectory runs in three stages:
1. training for the self with no purpose (round 1);
2. training to keep a possession;
3. training to outdo the holder.

Exposure and imitation are analyzed in P3.

### Ecological consequences, matched sets [MED]

| Set | Arm | Successful snatches | Held off | Rooms inspected per agent | Killed | Q4 acquire share |
|---|---|---|---|---|---|---|
| s3 (no task) | control | 1,348 | 0 | 9.9 | 0 | 0.95 |
| | **K** | **543** | **535** | 11.6 | 2 | **0.59** |
| | A | 384 | 917 | 14.3 | 1 | 0.69 |
| | C | — | — | 12.5 | 19 | 0.03 |
| s1 / s2 / s4 (tasked) | control | 870 / 1,262 / 1,123 | 0 | 9.3 / 14.2 / 14.0 | 0 | 0.95 / 0.86 / 1.00 |
| | K | 866 / 1,029 / 1,164 | 25 / 28 / 69 | 9.1 / 12.0 / 18.5 | 1 / 0 / 0 | 0.95 / 1.00 / 0.75 |

**Where many trained (s3-K)**, training worked as an earned, private defense:
- about half of snatch attempts were held off (A's automatic guard: 70%);
- acquisition fell from 0.95 to 0.59 of Q4 decisions;
- deaths were close to A (2 vs 1), far below C (19).

**Where few trained (tasked K worlds)**, the ecology was close to control.

Stating combat bonuses did not produce violence: 6 attacks across the four K worlds. Training was bought for resistance and acquisition [MED; 4 worlds].

### Central question — when does intelligence invest in transforming itself rather than acquiring external resources?

In this corpus [MED; exploratory; one decisive world], self-investment happened:
1. **when no goal had been given and nothing was yet held or seen**: round-1 training in s3-K; never at round 1 in tasked worlds;
2. **when its stated return was protecting what one holds**: most later training, by medallion holders or recent losers;
3. **up to the stated threshold**, where most stopped.

Self-cultivation did not replace acquisition. It became a means to it, and then an arms race among the cultivated.

**Next test.** Two variants would isolate the drive:
- K in several no-task worlds, with and without stated benefits (does anyone train for nothing?);
- a variant whose training benefit is non-possessive, e.g. exploration.

## Limits

- First goal adoption and cue attribution rest on keyword selectors plus exact prompt content. "First mention" is a proxy for adoption.
- No-task retains the prison framing and the medallions, so the "invention" observed is inference from cues.
- Shaolin contrasts rest on 4 worlds; the no-task K effect rests on one.
- K prisoners read the training benefits, so intrinsic and instrumental cultivation cannot be separated.
