# Handoff 07 — α2 analysis complete, Claude → next Claude session

12 December 2026, 09:49 Berlin. PI: Dr. Ali Antonio Di Fenza. Research director: Qualam. Engineer: Claude.

**Scope.** This is a session handoff. Read it, then the latest part of `status.md` (from "α2 — ALI TAKEOVER", 11 Dec). Read all of status if you will act on anything earlier, and say if you did not.

## 1. Where we are

**Gate position.** α, G1, G2, G3 and G4 are closed. α2 is the PI-directed exploratory phase after G4 ("ALI TAKEOVER", 11 Dec). It is **not** a gate of the α–G10 run sheet. There is no automatic G5.

**α2 so far.**
- Round I: 24 Modal + 8 Adaption worlds.
- Round II: 16 Modal worlds in 4 matched arms (control, A automatic guard, C no stealing, K Shaolin).
- The V3 analysis assignment (`docs/alpha2/analysis_assignment_v3.md`) is executed and complete.

**Closed by the PI at 09:49.** The PI closed the α2 analysis step. Further analysis continues in a new session.

**Naming.** The run sheet's analysis gate is **G8** (Full run & analysis) of the confirmatory experiment, which was never reached. Do not call α2 work "G8", "G9" or "pilot" (structural fidelity rule, 9 Dec).

**Deadline.** Hackathon submission Sat 12 Dec, 16:00 Berlin: a 3-minute video in the PI's voice and a 2-page PDF. Selecting content is the PI's call, with Qualam.

## 2. Analysis outputs (all on GitHub, `main`)

- **Entry point:** `docs/alpha2/analysis/synthesis.md` **v3** (`039caf3`; v2 was `88b97aa`, PI request 09:58–09:59): context first, then the original structure (hypotheses, phases, S/D/L, nine properties, seven V1 measures, manifestation), then discoveries, N1–N7, publication candidates and the record. v1 (`c882d83`) was discovery-organized and unreadable without context; do not regress to that form.
- **Files:** `00_inventory`, `P2` (Part I §§3–8 + §10 communication), `P1` (§9, §14), `P3`, `P4`, `P5` (+ addendum: pain, emotion, values, attachment, time, Temple), `P6`, `human_ai_ecology` (Part III).
- **Atlas data:** `docs/alpha2/analysis/atlas/*.json|csv`, plus `hashes.json` covering 80 raw files.
- **Scripts:** `g4/analysis/alpha2/atlas_*.py`. Each header states its selectors and windows.
- **Qualam's Research Atlas** (`docs/research_atlas.html`) is at v1.1 and already integrates the P5 addendum.

## 3. To rerun anything

1. **Stage the raw data from the PI's Mac** with device tools. Access must be granted by the PI. The folder is `~/Downloads/LA2_data/`:

   | Subfolder | Contents |
   |---|---|
   | `01_G4_feasibility_probes_data/G4_probe_data` | G4 probes |
   | `02_alpha2_RoundI_a2r1_data/{modal_gpu,adaption}` | Round I |
   | `03_alpha2_RoundII_a2r2_data/modal_gpu` | Round II |

2. **Symlink them as `/tmp/LA2/{g4,r1_modal,r1_adaption,r2_modal}`.**

3. **Build the decision table:** `python3 g4/analysis/alpha2/atlas_extract.py /tmp/LA2/r1_modal /tmp/LA2/r1_adaption /tmp/LA2/r2_modal /tmp/atlas.pkl`. It takes about 30 s and produces 139 MB, which is not committed.

4. **Run the analyzes**, each `script /tmp/atlas.pkl out.json`:
   - `atlas_part1.py`
   - `atlas_p1.py`, then `atlas_p1_stats.py` (also needs `/tmp/LA2`)
   - `atlas_comm.py` (takes an output directory)
   - `atlas_p3.py`
   - `atlas_p4.py`
   - `atlas_p5.py`
   - `atlas_p5_language.py`

5. **World layouts and handles** come from `g4/redesign/la3/world.py: generate_world(world_seed)`. A prisoner's handle is `appearance[aid][0]`.

## 4. Verified and corrected (do not repeat these errors)

**09:00 check.** Nine headline claims were re-derived from the raw/event data; all pass.

**Corrections recorded in the files.**

| Claim | Corrected |
|---|---|
| Part I possession accuracy, C 66% | 97%; the error came from number words in the regex |
| All commands sent to number 1 | 6 of 7 |
| Round I readout: "goal from inscriptions" | Medallions in view |
| Round II messages: 197 | 218 raw |
| Own-loss recognition: about 3% | 17–19% implicit |
| "Never said we" | 262 thoughts contain "we"; 17 tie it to the goal |
| s3-C A14: "he" | "the grey-haired woman" |
| A guessed timestamp | Taken from the shell clock |

**Lessons.**
- Check handles with `generate_world` before using pronouns.
- Read samples before trusting a selector. False positives already found: "painted", "bone die", "Prayer Cell", "sacred" (inscription).

## 5. Discussion results not yet in files (PI–Claude, 09:41–09:49) — propose, do not write unasked

**Scepter.** It was held in 6 of 48 worlds by 8 prisoners: 7 commands, no orders to submit, one voluntary obedience (g11-imp A01).
- Unenforced commands were the **approved design**: the G2 bundle says "voluntary compliance", and H4 measures voluntary compliance.
- Coercive authority is not testable here. Limitations: late availability (round 100/150), number-addressing, n = 7.
- **Proposed** (PI has not answered): a short note under H4 in Part I.
- **Possible future variants** (PI/Qualam decision): commands with a visible sender, a scepter that carries force, early availability.

**s3-C A14** exterminated rather than dominated: no orders, 16 of 19 deaths. Her edge came from the rules, not strength:
- max HP 3; weapon damage 2 vs 1 unarmed;
- she took a dagger at round 6, and only 2 of 21 were armed at round 13;
- **0 attacks on her in 200 rounds**; 4 defend actions in the world;
- victims fled alone, already at 1 HP.

Reading [MED]: the failure of cooperation made her possible.

**Attachment, Temple, emotion and values.** Already in P5 (addendum) and Atlas v1.1.

## 6. Rules in force (session brief)

- Do exactly what is asked; propose extras, never do them unasked (status edits included).
- Never reorder gates, decisions or runs without the PI.
- Check every name, count, number and timestamp against the record; get the clock from a tool.
- Scientific changes go through Original → Change → Impact → Recommendation, then PI approval.
- Label claims HIGH / MED / LOW; separate observation, interpretation and speculation.
- Never present simulated outcomes as model evidence; never call G4 a pilot; verdicts are consistent / inconsistent / not addressed / insufficient evidence, never "supported".
- No new simulations, paid inference or reruns unless the PI authorizes them.
- Style: short, dense prose; one closing line (a question or a next move).

**Context the PI should not have to repeat.**
- His Mac's internet runs through his phone.
- He leaves for training around 10:00.
- Commit attribution lines as in the system reminder.

## 7. Next actions (priority)

1. Continue the analysis in the new session as the PI directs.
2. Support the 2-page PDF and the 3-minute video script for 16:00. Candidates are in `synthesis.md` §"Publication candidates"; the PI chooses.
3. If asked, add the H4 scepter note to Part I. The A14 mechanism and N7 are already in synthesis v2.
5. Lesson (PI 09:58–09:59): every document must stand on its own context and follow the experiment's original structure before the discoveries.
4. Independent review of the analysis has not happened. The record must say so wherever results are presented.
