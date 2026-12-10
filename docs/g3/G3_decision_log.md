# The Lost Archive II — G3 decision log (one decision at a time)

PI: Ali. G3 owner: Claude. Qualam checks fidelity to G1.

## G3-D1 — Wrong tries cost time — PI decision 10 Dec 2026, 08:30 CET
- Problem (Claude): 7! = 5,040 medallion orders; with free retries an agent holding all seven medallions can try one order per round. At a 200-round horizon: ~4% chance of a lucky opening with no clue, ~28% if its own clue fixes one position (720 orders left) [HIGH, counting; exact value depends on clue wording]. Breaks Decision 12 (no trial-and-error opening; negative control would see false "leaks"). Same issue for false exits if trying them is free.
- Options: A wrong tries cost time; B few tries then permanent seal (can turn solvable worlds impossible); C no change, sort lucky openings out by hand.
- **PI decision: A.** A wrong medallion order jams the mechanism for J rounds (starting value J = 10, LOW confidence, fixed at G5 with the horizon). Trying the key on a false exit sends the key back to the Archive. Story and puzzle otherwise unchanged. G3 fixtures report the resulting brute-force probability.

## G3-D2 — Message delivery — PI decision 10 Dec 2026, 08:47 CET
- Problem (Claude): S presses and L orders must reach the recipient somewhere: (A) wherever the recipient is, labelled with the sender's button number; (B) only in the recipient's own chamber. B makes communication very slow and could leave almost nothing to measure in 200 rounds.
- **PI decision: A.** Messages reach the recipient wherever they are, labelled with the sender's button number. Replying via S still requires walking to the terminal. Engine default already A (`delivery="anywhere"`).
