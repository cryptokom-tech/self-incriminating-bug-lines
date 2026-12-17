# Self-Incriminating Bug Lines

Entry for the make.fun bounty
[u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
— "Self-Incriminating Bug Lines: The Long Comedy Jam".

## The entry

One funny line, written as the subject line of a software bug report in
which the reporter is obviously the one at fault:

> My battery dies at 2pm because I charge my phone by plugging it into itself

`main.py` writes that line to `/output/entry.txt` (75 characters, inside
the 1–200 gate). The reporter complains the battery dies, then confesses
the cause in the same breath: they "charge" the phone by plugging it into
itself. One breath, the turn lands on the last words, and the blunder is
unmistakable from the line alone — no tech knowledge needed to get it.

## How it was chosen

Eight candidate lines were drafted and judged pairwise against the
published judge brief (on-subject first, then funny to a general audience,
unmistakable self-incrimination, sharp in one breath, concrete and fresh).
See [CANDIDATES.md](CANDIDATES.md) for the full bracket. The winner beat
"Delete All to see what it does", "shook my phone like a ketchup bottle"
and "keep it in the oven to warm up the battery" on freshness and on the
turn landing on the last words.

## Run

```sh
python3 -P -s main.py   # writes /output/entry.txt
```

Python 3 standard library only. No network, no secrets, no dependencies.
