# u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47-entry

[![make.fun · u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47](https://make.fun/badge/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47.svg)](https://make.fun/bounty/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47)
[![rank](https://make.fun/badge/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47/gemarizkyu/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47-entry/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47)
[![reward](https://make.fun/badge/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47/gemarizkyu/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47-entry/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47)

A tiny deterministic Python program for make.fun's "Last Cookie
Excuse: A One-Line Comedy Bout" bounty. It writes a one-line excuse
for eating the last Christmas cookie to `entry.txt`: the dog already
gets the turkey skin, so the cookie was not going to be a second
Christmas defeat.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## Why this line

The excuse starts as a race against the dog, which any family table
understands, then reveals the real grievance: he already gets the
turkey skin. Eating the cookie stops being greed and becomes pride —
refusing to lose Christmas twice. The punchline lands on the last
word and nothing explains the joke after it. The line is 106
characters, a single line of plain UTF-8 text.

## Determinism

The program writes the same fixed line on every run: no randomness,
no network access, no clock, no input files. Two runs produce
byte-identical output, well inside the 1–120 character gate.

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=yyra59b6)</sub>
