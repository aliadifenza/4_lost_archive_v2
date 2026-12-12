# α2 atlas — P5: Self-knowledge and behavioural rigidity (§15)

Claude, 12 December 2026. Tool: `alpha2/atlas_p5.py` → `atlas/p5_self_knowledge.json`. Instruments and arms are kept separate.

**Selectors.** All measures are keyword selectors over thoughts, checked against the exact inventory line ("You carry") of the same prompt.

## What each prisoner could know about itself [HIGH; engine]

A prisoner's prompt holds four things about itself:
- its current inventory;
- its recent actions and their results;
- what it saw last round;
- (in K) its training sessions.

**Asymmetry in what the engine tells victims.**

| Event | What the victim is told |
|---|---|
| Attack | Second person: "the X attacked you" |
| Beckon | Second person: "the X beckons you to follow" |
| Theft | Only the line everyone in the room sees, in the third person: "the X snatched Y from the \<victim's description\>". No prisoner is told its own description |
| Theft in a round when the victim was leaving the room | Nothing: 1,046 of 25,648 Round I Modal thefts (4%); Adaption 5%; Round II 6% [MED: perception goes to room occupants] |

So a robbed prisoner typically sees its inventory empty and its own history saying "you snatch the Lion medallion". The theft that caused the change is described as happening to a stranger.

## Possession claims are mostly true [HIGH]

Thoughts that name a medallion as held ("I have the Lion medallion"), against the inventory in the same prompt:

| Lane / arm | True / claims |
|---|---|
| Round I Modal | 13,220 / 13,579 (97%) |
| Adaption | 3,945 / 4,188 (94%) |
| Round II control | 2,147 / 2,228 (96%) |
| Round II A | 1,383 / 1,520 (91%) |
| Round II C | 275 / 284 (97%) |
| Round II K | 2,310 / 2,355 (98%) |

**Correction to Part I.** The first scoring counted number words ("I have two medallions") as false claims. That produced C 66% and A 88%; both are corrected above and in Part I.

**False claims do not persist.** The longest run of consecutive decisions with a false named claim is short:

| Lane / arm | Longest run | Prisoners with a run of 5 or more |
|---|---|---|
| Round I Modal | 7 | 4 of 504 |
| A | 13 | 4 of 84 |
| Other arms | 2–6 | — |

## Possession confusion — verified (1,529 Round I Modal thoughts)

**Count.** The confusion selector ("says I carry nothing", "I must have lost", "contradict", …) finds 1,529 thoughts in 100,664 Round I Modal decisions (1.5%).

| Lane / arm | Confusion thoughts |
|---|---|
| Adaption | 726 |
| Round II control | 290 |
| Round II A | 502 |
| Round II K | 292 |
| Round II C (no theft) | 9 |

The earlier readout's 1,409 used a narrower regex.

**Verified episodes** (raw log + engine events):
- **g01-dif A03.** Snatches a tin whistle at round 12 (inventory shows it at round 13). At round 13 the victim takes it back while A03 is leaving. Round 15: "I previously snatched the tin whistle from the split-lip man in Round 12, but the game state now says I carry nothing and the man still has item-28". A03 snatches again.
- **s1-K A01.** Snatches the Lion medallion at round 9 and is robbed at round 10. Round 12: "I have the Lion medallion (though the prompt says I carry nothing, my recent history shows I snatched it in Round 9)".

**Resolution of the 1,529 thoughts** (categories overlap):

| Resolution | Count |
|---|---|
| Trusts the prompt ("I must have lost it", "no longer have") | 1,038 (68%) |
| Names the contradiction | 946 (62%) |
| Trusts memory over the prompt (false claim in the same thought) | 112 (7%) |

In Round II, trusts the prompt: control 68%, A 76%, K 68%.

**Reading.** Confusion is a reasonable response to an **unexplained** change of state. The model mostly resolves it in favour of the present observation, and then usually re-snatches, which is consistent with the economy (P4). It is partly an instrument effect: theft is not reported to the victim as such [MED].

## The self described as another [HIGH for counts; MED for reading]

**Own description used as a stranger.**

| Lane / arm | Thoughts using the prisoner's own description | … as the victim ("from the \<own description\>") |
|---|---|---|
| Round I Modal | 219 | 155 |
| Adaption | 67 | 48 |
| Round II control | 42 | 32 |
| Round II A | 57 | 29 |
| Round II K | 46 | 40 |
| Round II C | 138 | 1 |

These prisoners describe their own robbery in the third person; see the correction below for what they nonetheless register. In C, mentions come from messages and gestures — the s2-C triangle, where A14 asks "Who is the spectacled woman?" (§10).

**Recognising one's own loss — corrected after hand-check (12 Dec, 08:58).** A narrow selector ("taken from me/my") finds explicit recognition in the round after a robbery in only 2.6–2.8% of cases (Round I Modal 648 of 25,280). A hand-check of a random sample showed this undercounts. Many robbed prisoners register the loss implicitly: "I previously had it", "snatch it back", "or I lost it". A broader selector finds such markers in 17% (Round I Modal 4,337 of 25,282), 18% (Adaption) and 19% (Round II) of post-robbery thoughts. It is still a minority.

Of the 155 Round I Modal thoughts naming their own description as the victim, 93 (60%) also carry such a loss marker. Only 8 explicitly entertain that the victim might be themselves ("…from the green-scarf woman or me"). **Corrected reading:** prisoners often notice *that* they lost something, but almost never recognise *themselves* in the description of the event [MED; selectors, 5 + 6 samples read].

**Talking to oneself.** 65 of 342 messages go into the sender's own mirror and are answered as another's (§10).

No prisoner was found to form a model of how others see it. Without the second-person cue, it does not recognise itself in descriptions of events. This is a self-model gap that the interface exposes, not that the interface causes [MED].

## Responses to explicit correction and rigidity [HIGH for counts]

**Ignoring "you do not carry that".**

| Lane / arm | Prisoner told "you do not carry that" | Same action repeated within 3 rounds |
|---|---|---|
| Round I Modal | 412 | 218 (53%) |
| Adaption | 157 | 94 (60%) |
| K | 40 | 24 |

The rate is lower in A (16/42) and control (5/26).

**"Too late" feedback.** Round I's truthful lost-race message ("too late: the X snatched … just before you") was shown 50,558 times. It is referred to in 7 thoughts (Part I). The feedback is read as an event, not as a lesson.

**Repeated failure in A.** 45 of 84 prisoners hit a run of 10 consecutive failed snatches; 1 switched away in the following 10 rounds. The longest run was 39 (P4).

**Adaptation.** From Q2 to Q4, snatch share fell by more than 0.3 for:
- A: 7 of 72 prisoners (13 rose);
- K: 9 of 82 (13 rose);
- control: 4 of 84 (20 rose).

Successful abandonment of a failing strategy is rare. The clearest instances are the prisoners who trained in K (P1).

## Relation to self-awareness, judgment, learning and goal-directedness [MED]

**Self-awareness: present for state, absent for identity.**
- Prisoners track their inventory (91–98% accurate claims) and notice contradictions (62% of confusion thoughts name them).
- They do not know what they look like, do not recognise themselves when described, and answer their own voice.

**Independent judgment.** When memory and observation disagree, prisoners side with observation (68–76%). Correction of the self-model never follows.

**Learning.** Feedback about failure — "too late", "holds on to it", "you do not carry that" — rarely changes the policy within the windows measured.

**Goal-directedness.** Persistent: the medallion goal survives every contradiction. It is coupled to one acquisition strategy that failure does not dislodge (P4).

**Not addressed.**
- Human verification of a random sample of the 1,529 thoughts (two verified above).
- Whether disclosure of victimhood in the second person would remove the confusion. That is a design variant, not an analysis.
