# The Lost Archive II — G4 Feasibility adjustment 01

**PI approval: 10 December 2026 (10:31 CET, verbatim from the PI):**
* Reduce world size from 210 to 105 rooms.
* Retain 21 agents, H=200, model, puzzle mechanics, medallion rivalry, and S/D/L discovery mechanisms.
* Preserve all G1 hypotheses, G2 decisions, measurements, and controls.
* Verify mechanical solvability and clue privacy after resizing.
* Assess Archive access, medallion collection, intervention discovery, and communication in the next exploratory probe.

Rationale: Reduce environmental sparsity while isolating one experimental variable.
Status: Scientific adjustment approved. Further compute expenditure requires separate authorization. G4 remains open; G5 remains blocked.

## Implementation (Claude, engineering)
- G4 world copy: `g4/probe/la2/world.py` (G3 copy `g3/la2/` unchanged, keeps the G3 record reproducible). 7 districts × 15 rooms.
- Room roles **(ENG, for Qualam's fidelity check)**: 105 = 21 chambers + 44 empty + 28 clue + 8 decoy + 3 S/D/L + 1 Archive. Fixed: chambers (21 agents), S/D/L, Archive. Clue rooms 4 per district = 28 (one object per room; needs ≥ 25: 7 medallions, 3 map pieces, compass, 3 drawings, up to 11 public clues). Decoys 17 → 8 (≈ half). Empty = remainder. Loops per district 6 → 3; chamber candidates 12 → 8 leaf-ish rooms. Original 210-room proportions cannot all be halved because the object count does not halve.
- Probe run 1 (seeds g4-p1..p4) used the 210-room world (commit f2ce2ae).

## Verification: G3 fixtures re-run on 105 rooms — 21/21 PASS
`g4/run_fixtures_105.py`, seeds g4f-000..049 (fixture-only), record `docs/g4/G4_fixture_record_105.md`.
- Solvability: perfect-knowledge solo agent opens the Archive at rounds 31–61 (median 45.5), escapes at 36–70 (210 rooms: 47–73 / 53–83).
- Impossible world unescapable; solo and 21 naive walkers never escape; every clue necessary (5–12 clues/world).
- Clue privacy: foreign clue text seen 0 times (20 worlds × 21 walkers × 300 rounds); others' chambers cannot be entered.
- Negative control: 0/50 openings by clue-limited agents without S/L. Positive control: 20/20 with uptake. Inert S: 0/20.
- Residual lucky opening (G3-D1, J = 10, H = 200, upper bound): worst agent per world median 2.08%, max 2.22% (210 rooms: max 1.94%). Slightly higher because the Archive is reached sooner; still to be accounted for in the negative-control interpretation and frozen at G5.
