# g3 — The scripted world (G3 tech dry run)

The first executable Lost Archive II world (`la2`): 210 rooms, seven districts, 21 prisoners, S/D/L technologies, medallions and the Archive. No language model is involved here: prisoners are scripted policies, and the fixtures check that the world is mechanically sound.

| File | What it does |
|---|---|
| `la2/world.py` | World generation: rooms, districts, objects, clues, technologies |
| `la2/engine.py` | Rules: movement, inspection, taking, placing, messages, escape |
| `la2/policies.py` | Scripted test prisoners (perfect-knowledge solver, random walker, …) |
| `run_fixtures.py` | Deterministic checks (solvability, clue privacy, controls, lucky openings) |

Run: `python3 g3/run_fixtures.py`. Record: [docs/g3/G3_fixture_record.md](../docs/g3/G3_fixture_record.md). The G4 resize to 105 rooms is re-checked by `g4/run_fixtures_105.py`.

These are mechanical facts about the world, not evidence about language models.
