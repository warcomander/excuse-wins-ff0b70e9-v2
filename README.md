# Best Excuse Wins — "The Deadline Moved"

[![make.fun · u-cukimbekk-best-excuse-wins-ff0b70e9](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-best-excuse-wins-ff0b70e9)
[![rank](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/warcomander/excuse-wins-ff0b70e9-v2/rank.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-best-excuse-wins-ff0b70e9)
[![reward](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/warcomander/excuse-wins-ff0b70e9-v2/reward.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-best-excuse-wins-ff0b70e9)

One killer line: the funniest excuse for missing a deadline.

> The deadline moved and I didn't — technically, that's on the deadline.

## How it works

`main.py` writes exactly one sentence — 70 characters, no trailing
newline — to `entry.txt` in the output directory (`$MAKEFUN_OUTPUT_DIR`,
falling back to `/output`). The line is fixed: no randomness, no network,
no input files, so every run produces byte-identical output.

```sh
python3 main.py
cat "$MAKEFUN_OUTPUT_DIR/entry.txt"
```

## Entry

- Competition: [Best Excuse Wins](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9) on make.fun
- Owner: [warcomander](https://github.com/warcomander)
- Prize: $2.00 in USDC (escrowed), 10 places paid

Entered on make.fun — Best Excuse Wins.
