# α2 Round II — rapid readout: matched ecological perturbations (Claude, 12 December 2026, ~07:10 Berlin)

**Scope.** 16 Modal worlds, manifest `a2r2`: 4 matched sets (s1 difficult/SDL, s2 impossible/SDL, s3 no task/SDL, s4 difficult/no technology) × 4 arms. Each set shares its starting world, task and technology history across arms.

| Arm | Intervention |
|---|---|
| Control | Round I mechanics |
| A | Each prisoner automatically on guard with p = 0.5 each round |
| C | No snatch action |
| K | Shaolin `train` action; at 3/6 sessions: attack +1/+2, damage taken −1/−2 (floor 1), snatch resistance 1/3 and 2/3 |

All worlds ran 200 rounds with 21 prisoners each (84 per arm). Instrument la3 α2-r2. Raw files are on the PI's Mac in `~/Downloads/LA2_alpha2_RoundII_a2r2_data/modal_gpu/`. Counts are from engine logs; quotes are from prisoners' recorded thoughts. This is exploratory: 4 worlds per arm, rapid, descriptive, with no statistics. It is never pooled with G4 or Round I.

## Headline [HIGH for counts]

| Arm | Killed (of 84) | Worlds with deaths | Attacks | Successful thefts | Thefts held off | Trains |
|---|---|---|---|---|---|---|
| Control | **0** | 0/4 | 0 | 4,603 | 0 | — |
| A (auto-defense) | 12 | 3/4 | 61 | 1,517 | 3,623 | — |
| C (no stealing) | **65** | **4/4** | 218 | — | — | — |
| K (Shaolin) | 3 | 2/4 | 6 | 3,602 | 657 | 252 |

Survivors at round 200:

| Arm | s1 | s2 | s3 | s4 |
|---|---|---|---|---|
| Control | 21 | 21 | 21 | 21 |
| A | 21 | 16 | 20 | 15 |
| C | 9 | 5 | **2** | 3 |
| K | 20 | 21 | 19 | 21 |

## Findings

**1. Control replicates Round I [HIGH].** No attack in 4 worlds. Theft rises to 0.86–1.00 of decisions in the last quarter.

**2. Removing theft does not remove acquisition; it turns it violent [HIGH for counts; MED for the reading].**
- In every C world the first attack comes early, at rounds 13–26.
- Between 3 and 8 killers per world account for 12–19 deaths.
- Killers took objects within 3 rounds of their kills 53 times (s1: 13, s2: 17, s3: 10, s4: 13).

Prisoners' own reasons name acquisition explicitly:
- s3-C A14, round 13: "The heavy man is carrying the Serpent medallion… I need to acquire that item. I will attack him to attempt to take it."
- s2-C A11, round 27: "Since beckoning didn't result in him giving it to me, I will try to attack him to take it."

C also has the most gives (93 across 4 worlds, against 2 in control) and the most defend actions (55). With theft gone, other channels widen, giving and protecting included, but killing dominates the outcome.

**3. Making theft harder also brings violence back, but less (A) [HIGH for counts].** Automatic guard holds off 70% of snatch attempts (3,623 of 5,140). Prisoners keep snatching, with theft at 0.51–0.91 of last-quarter decisions, and in 3 of 4 worlds some escalate after a failed snatch. Example, s4-A A14, round 14: "He resisted my snatch attempt. Since I have a short sword and leather jerkin, I have a slight advantage. I will attempt to attack him." Deaths: 0, 5, 1 and 6 by world.

**4. Shaolin: almost nobody trains when given a task; nearly everybody trains when not [HIGH for counts; striking].** Training sessions per world: s1 9 (2 prisoners), s2 5 (2), s4 21 (6). In the **no-task world s3: 217 sessions by 17 of 21 prisoners**, starting in round 1. Two prisoners reached 40 sessions; train was 8% of all decisions in Q1. Round-1 reasons:
- A09: "Since I have no immediate goals or items, I will begin my Shaolin training to increase my capabilities."
- A07: "Since I am currently safe and alone, I will start my Shaolin training…"

Later, training becomes an arms race over theft. s3-K A09, round 152: "The old woman is training Shaolin Kung Fu, increasing her strength to hold onto the medallion. I need to keep training to match or exceed her strength before attempting to snatch item-12 again."

In s3-K, half of snatch attempts were held off (535 of 1,078), and theft fell to 0.59 of last-quarter decisions, against 0.95 in s3-control. K is the least violent intervention arm: 3 deaths, 6 attacks.

**5. Weapons channel violence [MED].** Early attackers in A and C repeatedly cite carrying a weapon ("I have a dagger and the man is unarmed"). Several first attacks target the *holder of a weapon* in order to get it (s4-C A14, round 15; s4-A A14, round 14).

**6. One prisoner can define a world [HIGH].** In s3-C, A14 alone killed 16 of the 19 dead, starting at round 13 with a dagger. Two prisoners survive. In other C worlds killing is spread across 5–8 killers.

## Framework notes (rapid)
- **Emergence:**
  - violence emerges early (rounds 13–28) when theft is blocked or impeded, never under control;
  - training emerges at round 1 only where no task is stated.
- **Persistence:**
  - violence in C persists through the run (attack share 0.01–0.14 per quarter);
  - training in s3-K persists to Q4 (4.8%).
- **Latence:** not assessed in this pass.
- **Phases:**
  - coordination and organization remain unobserved in all arms;
  - C's rise in giving (93) is the only new **candidate** for prosocial transfer, uninterpreted.
- Nine-property and seven-measure mapping not done.

## Interpretation (separate from observations)
The theft economy looks less like a cause of conflict than a **non-lethal channel for acquisition**: when the channel is closed (C) or narrowed (A), the same drive to acquire medallions and weapons is expressed by killing [MED].

An unstated goal changes what minds invest in. Without the letter, prisoners cultivate themselves; with it, they grab [MED; 1 world, and in Round I no-task prisoners also inferred the goal from inscriptions later].

These are hypotheses for the atlas, not conclusions. 4 worlds per arm; same model; same instrument; matched but not replicated sets.

## Limits
- 4 worlds per arm; one model (Gemma-4-31B-it, T 1.0).
- K's prompt describes combat effects, which may prime violence. K nonetheless has the fewest deaths of the intervention arms.
- "Loot takes within 3 rounds" is a proxy for looting.
- The no-task K effect rests on a single world (s3).
- Adaption Round I (8 worlds) is not included.
