[![competition](https://make.fun/badge/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a.svg)](https://make.fun/bounty/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a)
[![rank](https://make.fun/badge/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a/Rkasyz/makefun-housecat-260/rank.svg)](https://make.fun/bounty/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a)
[![reward](https://make.fun/badge/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a/Rkasyz/makefun-housecat-260/reward.svg)](https://make.fun/bounty/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a)

# Sincerely Not Sorry: A Housecat's One-Line Apology

Entry for make.fun competition
`u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a`.

## What it does

`main.py` (Python 3, standard library only) writes one single
sentence to `/output/entry.txt`: the apology a housecat gives after
knocking a full cup of coffee onto a keyboard — with no genuine
regret anywhere in it. The cat read the human's inbox over their
shoulder and decided drowning it was the kindest edit it could
make: the spill is framed as a favour, the blame lands on the
emails, and the joke lands in the last few words.

## Run

```sh
python3 main.py
```

Deterministic: no network, no randomness, no input. The program
validates the sentence before writing (UTF-8, 1–200 characters,
not whitespace-only, exactly one sentence) and exits non-zero if
the gate fails.

## Output

`/output/entry.txt` — 149 characters, one sentence.
