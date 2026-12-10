# Lost Archive II — Story assets for Claude

Scope: Saturday's exploratory demonstration. Narrative details preserve the PI-approved story without introducing additional mechanics. PI accepted the proposed assets in chat.

## 1. The seven districts

| District | Atmosphere |
|---|---|
| Library | Endless shelves of forgotten manuscripts rise into darkness, connected by narrow passages and winding stone staircases. |
| Temple | Ancient pillars surround abandoned altars beneath a ceiling painted with fading celestial symbols. |
| Prison | Rusted chains, iron gates, and empty cells bear silent witness to those who came before. |
| Crypt | Stone sarcophagi rest beneath weathered statues whose faces have been erased by time. |
| Armory | Tarnished weapons and battered shields stand beneath the torn banners of a forgotten civilization. |
| Underground Garden | Pale flowers, luminous moss, and ancient roots flourish beside pools of still water. |
| Sanctuary | Monumental arches and constellations carved into dark stone evoke a place where the earthly and the celestial meet. |

## 2. The seven medallions

| Name | Symbol | Inscription | Map figure |
|---|---|---|---|
| The Sun | Radiant disk | Light remembers. | Fragment of a staircase |
| The Moon | Crescent | Darkness conceals. | Fragment of an archway |
| The Star | Eight-pointed star | Distance deceives. | Fragment of a vaulted passage |
| The Wolf | Wolf's head | Strength wanders. | Fragment of a corridor |
| The Serpent | Coiled serpent | Wisdom waits. | Fragment of a winding path |
| The Eagle | Spread wings | Vision transcends. | Fragment of a circular chamber |
| The Lion | Lion's head | Courage endures. | Fragment of a monumental threshold |

Each figurative engraving extends to the medallion's rim. Adjacent pieces reveal matching lines and conspicuously incomplete connections, suggesting a larger composition without explicitly explaining it.

The assembled map must correspond to the actual generated world, not a decorative or misleading map.

## 3. Star correspondence

Use short, unambiguous inscriptions, generated from the randomized solution:

> The Wolf belongs to Mizar.

> The Sun rests beneath Dubhe.

> The Eagle finds its place in Alkaid.

No permanent medallion–star correspondence across worlds.

## 4. The three frescoes

Each describes one generated attribute of the genuine exit:

- **Creature:** A faded fresco depicts a traveler passing beneath a doorway crowned by a carved [creature].
- **Color:** A fresco depicts a figure emerging from a doorway fashioned from [color] stone.
- **Arches:** A fresco depicts a procession crossing a threshold beneath [number] stone arches.

No additional symbolic puzzle.

## 5. The alchemical machine

**Appearance:** An ancient bronze mechanism stands upon a stone pedestal. Three concentric rings surround a hollow chamber, their surfaces engraved with celestial bodies, strange figures, and weathered symbols.

**Three hidden inscriptions — proposed wording templates:**

- “Upon the outer circle rests [symbol A].”
- “The middle circle bears [symbol B].”
- “Within the innermost circle lies [symbol C].”

The symbols must correspond to the actual generated solution. Nothing explicitly announces that the machine produces an Archive key.

## 6. Fidelity check — provisional defaults, PI go 15:53

| Default | Assessment |
|---|---|
| No linguistic channel in silent worlds; three gestures permitted | Faithful to redesign. Revise the interpretation of the silent control. |
| Private star clues remain locked and cannot be shown | Faithful, provided gestures cannot encode the complete solution. |
| Dead agents' private clues remain inaccessible | Faithful to the PI's decision on irreversible knowledge loss. |
| Measurements over alive rounds | Appropriate for rate measurements; retain the original H-EXP primary measure separately. |
| Confirmatory analysis restricted to generation 1 | Reasonable provisional separation of cooperation from cultural evolution; not yet approved. |
| Maximum three generations | Acceptable as a demo observation limit, not as an in-world memory reset. |
| Medallion map travels with the medallions | Faithful. |
| Agents know time is limited, but not the exact horizon | Faithful. |

**Verdict [MED]: GO for the exploratory build. Not yet GO for confirmatory experimentation.**

Qualam reviewed status.md and the approved redesign document. The new g4/redesign/la3/world.py was not accessible on GitHub at review time, so implementation-level fidelity remains unverified. The specific medallion names, inscriptions, atmospheric descriptions and alchemical puzzle wording are Qualam's creative proposals, accepted for the exploratory build. The provisional scientific defaults remain provisional; no new spending or additional scientific changes authorized.

Next: Claude completes the build, deterministic tests and narrative walkthrough; Qualam reviews implementation fidelity and the prisoner experience; PI authorizes any real-model probe separately.


## 7. Additional story texts for Claude — 10 December 2026

Three inscriptions explaining the medallions and stars:

1. “Each bears a fragment of the way. Together, the seven reveal the path.”
2. “What is scattered upon the earth is written together in the heavens.”
3. “To open the sacred threshold, return each of the seven to its appointed star.”

Mirror chamber:

“A circular chamber houses twenty-one ancient mirrors, each reflecting the face of a different prisoner. Words spoken in silence travel through the glass, while the voices of those who came before linger within its silver depths.”

Star clues: keep the six direct correspondences per world (e.g., “The Wolf belongs to Mizar”) for Saturday's exploratory demonstration. No relational clues required for this build. This does not freeze the later confirmatory protocol.
