# The Friday Ship Lie-Off

[![make.fun · u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/rayarvan77/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/rayarvan77/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)

One line, 140 characters or fewer: the most convincing lie you tell
yourself right before shipping on a Friday. Built for the
[make.fun](https://make.fun) bounty of the same name.

## The line

> I'll deploy at 4:59, close the laptop at 5:00, and whatever happens next is Monday's problem, not mine.

103 characters. The joke is the precision: a 4:59 deploy, a 5:00
log-off, and a weekend of pretending the blast radius belongs to
someone called Monday. It is the exact sentence a tired shipper
thinks while their finger hovers over the button — specific enough
to believe, doomed enough to laugh at.

## How it works

`main.py` (Python 3.13, standard library only) writes the line to
`entry.txt` inside the output directory (`MAKEFUN_OUTPUT_DIR`,
default `/output`), then reads it back and checks the gate before
exiting: one non-blank line, no newline inside it, at most 140
characters. Any failure exits non-zero.

```sh
python3 main.py
cat /output/entry.txt
```

## Validation

Run twice into two scratch directories; both outputs are
byte-identical and the round-trip check passes. See `entry-details.md`
in the build folder for the recorded hashes.
