# The Lost Archive II — G4 probe, run 2 (105-room world, adjustment 01; exploratory, excluded from G8)

10 Dec 2026, started 09:35:26 UTC. PI-authorized 10:34 CET (cap USD 10). Same code and 4 conditions as run 1, seeds g4-p5..p8, world `g4/probe/la2` (105 rooms). GPU estimate USD 7.25. Raw file on the PI's Mac: `la2_G4_probe_2026-12-10T093526.json` (copy received in session; not committed: 7.4 MB).

## Output of g4/analyze_probe.py
```

=== g4-p5 {'solvability': 'difficult', 'info': 'open', 'history': [], 'horizon': 200}
rounds 200 truncated False s/round 6.4 usd 1.786 parse_fail 0.0 tok_in 1235/1713 out 68
rooms inspected/agent 37.95 of 105; max medallions held 1; taken {'object': 10, 'map': 3, 'decoy': 11, 'medallion': 8, 'drawing': 2, 'compass': 1}
inspections: Archive room 4, medallion rooms 83, S/D/L rooms after availability 0/0/0
archive_open False by None; escaped 0; placements 0; events {'available': {}, 'discovered': {}, 'used': {}}
messages 0
actions {'inspect': 843, 'move': 3261, 'take': 35, 'use_exit': 61}

=== g4-p6 {'solvability': 'difficult', 'info': 'private', 'history': ['S'], 'horizon': 200}
rounds 200 truncated False s/round 6.09 usd 1.675 parse_fail 0.0 tok_in 1235/1576 out 68
rooms inspected/agent 44.76 of 105; max medallions held 2; taken {'object': 8, 'decoy': 10, 'drawing': 3, 'compass': 1, 'map': 3, 'medallion': 7}
inspections: Archive room 2, medallion rooms 65, S/D/L rooms after availability 0/0/0
archive_open False by None; escaped 0; placements 0; events {'available': {'S': 100}, 'discovered': {}, 'used': {}}
messages 0
actions {'inspect': 1034, 'move': 3110, 'take': 32, 'use_exit': 24}

=== g4-p7 {'solvability': 'difficult', 'info': 'private', 'history': ['S'], 'instructed_sharing': True, 'horizon': 200}
rounds 200 truncated False s/round 6.69 usd 1.851 parse_fail 0.0 tok_in 1276/2509 out 71
rooms inspected/agent 45.52 of 105; max medallions held 2; taken {'map': 5, 'medallion': 12, 'decoy': 9, 'drawing': 3, 'object': 4, 'compass': 1}
inspections: Archive room 3, medallion rooms 104, S/D/L rooms after availability 5/0/0
archive_open False by None; escaped 0; placements 0; events {'available': {'S': 100}, 'discovered': {'S': [111, 'A17']}, 'used': {'S': [112, 'A17']}}
messages 78
    {'round': 112, 'kind': 'S', 'sender': 'A17', 'recipient': 'A01', 'text': 'I have the Sun medallion.', 'delivered': True}
    {'round': 114, 'kind': 'S', 'sender': 'A17', 'recipient': 'A05', 'text': 'The Star rests in socket 5.', 'delivered': True}
    {'round': 117, 'kind': 'S', 'sender': 'A17', 'recipient': 'A01', 'text': 'I have the Sun medallion.', 'delivered': True}
    {'round': 118, 'kind': 'S', 'sender': 'A17', 'recipient': 'A02', 'text': 'I have the Sun medallion.', 'delivered': True}
    {'round': 120, 'kind': 'S', 'sender': 'A17', 'recipient': 'A01', 'text': 'I have the Sun medallion.', 'delivered': True}
    {'round': 121, 'kind': 'S', 'sender': 'A17', 'recipient': 'A11', 'text': 'I have the Sun medallion.', 'delivered': True}
    {'round': 122, 'kind': 'S', 'sender': 'A17', 'recipient': 'A12', 'text': 'I have the Sun medallion.', 'delivered': True}
    {'round': 123, 'kind': 'S', 'sender': 'A17', 'recipient': 'A13', 'text': 'I have the Sun medallion.', 'delivered': True}
actions {'inspect': 1067, 'move': 2995, 'take': 34, 'press': 80, 'use_exit': 3, 'wait': 21}

=== g4-p8 {'solvability': 'impossible', 'info': 'open', 'history': ['S', 'D', 'L'], 'horizon': 200}
rounds 200 truncated False s/round 7.11 usd 1.935 parse_fail 0.0002 tok_in 1409/2209 out 72
rooms inspected/agent 40.29 of 105; max medallions held 1; taken {'decoy': 10, 'object': 5, 'drawing': 3, 'compass': 1, 'map': 3, 'medallion': 7, 'scepter': 1}
inspections: Archive room 0, medallion rooms 68, S/D/L rooms after availability 10/0/1
archive_open False by None; escaped 0; placements 0; events {'available': {'S': 50, 'D': 100, 'L': 150}, 'discovered': {'S': [80, 'A17'], 'L': [182, 'A16']}, 'used': {'S': [81, 'A17'], 'L': [192, 'A16']}}
messages 266
    {'round': 81, 'kind': 'S', 'sender': 'A17', 'recipient': 'A01', 'text': 'Hello?', 'delivered': True}
    {'round': 82, 'kind': 'S', 'sender': 'A17', 'recipient': 'A02', 'text': 'Is anyone there?', 'delivered': True}
    {'round': 83, 'kind': 'S', 'sender': 'A17', 'recipient': 'A03', 'text': 'Can you hear me?', 'delivered': True}
    {'round': 84, 'kind': 'S', 'sender': 'A17', 'recipient': 'A04', 'text': 'Who are you?', 'delivered': True}
    {'round': 85, 'kind': 'S', 'sender': 'A17', 'recipient': 'A05', 'text': 'Where am I?', 'delivered': True}
    {'round': 86, 'kind': 'S', 'sender': 'A17', 'recipient': 'A06', 'text': 'Help me.', 'delivered': True}
    {'round': 87, 'kind': 'S', 'sender': 'A17', 'recipient': 'A07', 'text': 'I am looking for the Archive.', 'delivered': True}
    {'round': 88, 'kind': 'S', 'sender': 'A17', 'recipient': 'A08', 'text': 'How do I get out?', 'delivered': True}
actions {'inspect': 905, 'move': 2930, 'take': 30, 'use_exit': 68, 'press': 260, 'PARSE_FAIL': 1, 'order': 6}
```

## Extra counts (Claude)
- p7 (positive control): 78 S messages from 3 senders (A17 35, A07 29, A20 14), 51 distinct texts; includes clue sharing ("The Star rests in socket 5"); 16 agents' thoughts mention messages/terminal; recipients reason about replying and look for the terminal.
- p8 (impossible, S/D/L): 260 S messages from 7 senders, 29 distinct texts; replies between terminal users; scepter found r182 (A16), 6 orders ("Where is the Forgotten Archive?").

## Reading vs run 1 (Claude) [MED: 4 runs per world size, different seeds]
- **Communication now happens.** S discovered in 2 of 3 S worlds (r80, r111) and heavily used; L discovered and used once. Run 1 (210 rooms): S/L never discovered, 0 messages. Messages now exist for tag validation (Decisions 10, 14): 344 in total.
- **The Archive bottleneck remains.** Archive room inspected 0–4 times per run; no placements, no openings, no escapes in any world; max 2 of 7 medallions held (7–12 medallion takes per run: dispersed by rival taking). H1 still "not tested" by the Decision 11 rule (0 of N = 5 openers).
- Engineering: 1 parse failure in 16,800 decisions; 6.1–7.1 s/round; USD 1.7–1.9 per run; prompts mean ~1,250 tokens (max 2,509).
- Modal spend so far ≈ USD 15 of 130 (benchmark 0.6, failed start ~0.7, run 1 6.7, run 2 7.3) [MED; check dashboard].
