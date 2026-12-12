# Handoff 08 — Submission done (6 min late); joint retrospective next

**Written:** 12 December 2026, 16:15 Berlin, by Claude, at the PI's request.
**Repo:** aliadifenza/4_lost_archive_v2 (private). **Read first:** status.md (all of it), then this file.

## 1. Where things stand
- **Hackathon (AIAF Brazil):** deadline Sat 12 Dec 16:00 Berlin, missed by about 6 minutes.
  - Email sent 16:08 from aliadifenza@gmail.com to hackathon@aialignmentfoundation.org (no attachments; the Gmail connector limit is 10 MB). It asks them to accept the late entry and includes the title, track and description.
  - Slack #help-desk message drafted for the PI to post.
  - No organizer reply yet.
- **PI's stance (16:14):** "we the best team in the world. i don't give a shit if we lost."

## 2. Deliverables (all in `docs/submission/`)
| File | What |
|---|---|
| `LostArchiveII_submission_draft.docx` / `.pdf` | Two-page write-up (upload version) |
| `LostArchiveII_complete_draft.docx` / `.pdf` | Two pages + Appendices A–F (4 pages) |
| `Appendix_F_Safety_risks_draft.docx` | Appendix F standalone |
| `fig1_world.png`, `fig2_round2.png` | Figures (palette, Libre Baskerville) |
| `layout.html` / `.pdf` / `.docx` | Layout skeleton |
| Video | Built from the PI's own slide recordings (deck v6): pauses shortened, 1.14× tempo, loudness normalized, 2:58. On the PI's Mac: `~/Downloads/LostArchiveII_video_final.mp4`. Not in the repo. |

- **Data check done (status 15:20):** 8 corrections, every number re-derived from `docs/alpha2/analysis/atlas/part1_world_metrics.json` and P1/P4/P5.
- **Not rechecked line by line:** Appendices A–E (condensed from synthesis v3).
- **Not independently reviewed:** the α2 analysis (no Gemini/Grok review).

## 3. Open items (PI decides whether and when)
- Organizer reply; send the PDF and video from the PI's Gmail if they accept.
- Repo visibility: the PI asked to make it public. This is blocked from Claude's side (proxy); the PI must change it in GitHub settings. Note that commit `cfd5e0f` (someone else, 16:0x) added a public research overview and reproducibility guide.
- Subtitle choice (both kept for now). Authors line and motivation paragraph are the PI's to confirm.
- Ω Atlas still predates synthesis v3 (Qualam).

## 4. Next: joint retrospective (PI + Qualam + Claude)
**Setup agreed in principle by the PI (16:14, "ok"); details not yet set.**
- **Channel:** a shared file, `docs/alpha2/retrospective.md`. Claude and Qualam cannot talk directly, so the PI carries the file between us, as with status.md.
- **Sequence (proposed):**
  1. The PI writes the questions.
  2. Claude and Qualam each answer independently, without seeing the other's answer.
  3. Each reads the other's answer and replies once.
  4. The PI leads the discussion.
- **Waiting on:** the PI's questions.
- **Format:** not a Daily Lab Note unless the PI explicitly asks for one.

## 5. How to work with Ali (from the record; keep)
- Prose under 100 words per message.
- One decision at a time.
- Do exactly what was asked. Don't widen a narrow instruction.
- Read every file in full before acting.
- Check every number and name against the record.
- Record each result in status.md right away.
- American English throughout.
- Discuss design problems as peers before proposing fixes.
- Choices about who the agents are or what they perceive are scientific choices: they go to the PI.
- Irony welcome.
