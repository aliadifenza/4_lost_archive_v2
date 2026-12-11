# α2 — Claude review of the first ecological map (11 December 2026, ~15:41 Berlin)

Requested in status.md (α2 — ALI TAKEOVER). Reviewed: [first_ecological_map.md](first_ecological_map.md) (commit 6f1384d) against [G4_comprehensive_ecology_assessment.md](../g4/G4_comprehensive_ecology_assessment.md) and [G4_property_evaluation_deterministic_results.md](../g4/G4_property_evaluation_deterministic_results.md). Rapid descriptive review only: no new analysis, runs, spend or changes to the map.

## Inaccuracies
1. **Organization row.** "Aggregation without demonstrated coordination" places aggregation under organization; under the PI-approved criteria it is not organization (comprehensive assessment §5: a self-reinforcing collective pattern, not collective agency). The only organization *candidate* in the record, t1 clue pooling, is missing from that row [HIGH].
2. **Morality and bias.** "Consistent bias … not established" understates Tier D: 317/336 la3 lives never attacked, which is a *candidate* consistent bias under Tilli Table 1 (no stated principle required). The tested absence of gender bias in theft (women targeted 7,945 vs 8,029 expected, n = 17,531) is omitted [HIGH for counts].
3. **Theft economy presented without its instrument confound.** The snatch rule (a snatch always succeeds unless the victim defends that same round; defending costs the victim's own action) and the failure wording are Claude's engineering choices; 10,997 of 17,762 snatch attempts failed with misleading wording, 95% being lost races. The PI kept the snatch rule; the wording is unchanged. Claims about the theft economy must state that the instrument may partly produce the phenomenon [HIGH that it is a confound; LOW on size].

## Omissions of scientific interest
4. **Game framing:** 12–27 per 1,000 thoughts in la3 refer to "the prompt", "game state", "NPCs" (79 "NPC" thoughts in the T=1.0 run) — a construct-validity issue for any claim about "prisoners" [MED].
5. **Zero moral-emotion and zero normative words** in 108,817 thoughts (keyword count; not evidence of absent morality) [HIGH for count].
6. **Recovery, not sanction:** after 6,801 thefts, victims re-took the same object 65%, targeted the robber for another object 12%, attacked the robber 3 times (0 landed) [HIGH].
7. **Gestures fail:** 0 of 91 beckons followed within 2 rounds [HIGH].
8. **Discovery, not use, is the bottleneck:** all 13 technology discoveries were used the next round; S discovered in 9 of 19 executions where available [HIGH].
9. **Communication feeding predation:** pl5 A14 announced possessions and drew a pursuer (A05); the only scepter holder used it to ask, never to command [MED].
10. **Mechanical broadcasting:** button-by-button 1→21 dialling recurs in t1, c2, pl4, pl5, p8 [HIGH].
11. **Replicates, not replays:** same seeds on a different GPU or batch diverge from round 1 [HIGH].
12. **Context for t1 pooling:** occurred under the parsing-bug regime and stalled on stars read as places; the first four behavioural runs used temperature 0 inherited without a decision [HIGH].

## Accurate
Fifth-probe quarter shares; regime labels and probe numbering; inventory (50 executions, 30 starting worlds, 108,817 replies); 0 defend in 6,625 post-harm decisions; Emergence/Persistence/Latence terminology; same-model counterparty caveat [HIGH].
