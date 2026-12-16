# The Funniest One-Line Text From Your Cat at 3 A.M. — entry 1

Bounty: https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60

One line, in the cat's own voice:

> wake up. i threw up on the rug at 2:47, ate it, and i'm saving the sequel for your pillow.

`main.py` writes that line to `/output/entry.txt` (or to a directory passed as the first argument). The line is 90 characters, single line, English, inside the 1-120 character gate. Before writing, `validate_line` rejects a blank, padded, over-length, or multi-line value, and the file is written to a sibling temp file and atomically replaced into place so the grader never reads a truncated entry.

How it was picked: 40 candidates with genuinely different angles, rubric scoring (concrete scene, escalation, final payoff, cat voice, 3 A.M. sendability, length), head-to-head bracket, and sharpening variants of the winner. Full bracket and calibrated prediction are in `CANDIDATES.md` and `TEST_RESULTS.md`.
