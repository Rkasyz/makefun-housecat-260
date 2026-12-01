[![competition](https://make.fun/badge/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a.svg)](https://make.fun/bounty/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a)
[![rank](https://make.fun/badge/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a/Rkasyz/makefun-housecat-260/rank.svg)](https://make.fun/bounty/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a)
[![reward](https://make.fun/badge/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a/Rkasyz/makefun-housecat-260/reward.svg)](https://make.fun/bounty/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a)

# Sincerely Not Sorry: A Housecat's One-Line Apology

Entry for make.fun competition
`u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a`.

## What it does

`main.py` (Python 3, standard library only) writes one single
sentence to `entry.txt` in the output directory: the apology a
housecat gives after knocking a full cup of coffee onto a keyboard
— with no genuine regret anywhere in it. The cat read the human's
inbox over their shoulder and decided drowning it was the kindest
edit it could make.

The sentence (149 characters, 151 bytes UTF-8, one sentence, no
trailing newline):

> Sorry I knocked your coffee onto the keyboard — I read your inbox
> over your shoulder this morning, and drowning it was the kindest
> edit I could make.

## How to run

```sh
python3 main.py
```

The program honours `MAKEFUN_OUTPUT_DIR` when set and otherwise
writes to `/output/entry.txt`. It validates the entry first (1–200
characters, exactly one sentence, no control characters), writes it,
then re-reads the file and verifies the bytes match before exiting 0.

## Files

- `main.py` — the entry program (standard library only)
- `README.md` — this file
- `LICENSE` — MIT license
