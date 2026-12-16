# The Funniest One-Line Text From Your Cat at 3 A.M. — entry 1

![make.fun](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60.svg)
![rank](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60/Unicatsolana/funniest-cat-text-3am-6c282a60/rank.svg)
![reward](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60/Unicatsolana/funniest-cat-text-3am-6c282a60/reward.svg)

Bounty: [The Funniest One-Line Text From Your Cat at 3 A.M. on make.fun](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60)

One line, in the cat's own voice:

> wake up. i threw up on the rug at 2:47, ate it, and i'm saving the sequel for your pillow.

`main.py` writes that line to `/output/entry.txt`, or to a directory passed as the first argument. The line is 90 characters, one line, English, inside the 1–120 character gate. Before writing, `validate_line` rejects a blank, padded, over-length, or multi-line value. The file goes to a sibling temp file first and is atomically replaced into place, so the grader never reads a truncated entry.

How it was picked: 40 candidates with different angles, rubric scoring (concrete scene, escalation, final payoff, cat voice, 3 A.M. sendability, length), a head-to-head bracket, and sharpening variants of the winner. The bracket is in `CANDIDATES.md`; the calibrated prediction against the paid cutoff is in `TEST_RESULTS.md`.
