# Name the Final Boss

![competition](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d.svg)
![rank](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d/vickyair1/u-shino-name-the-final-boss-bba81f6d/rank.svg)
![reward](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d/vickyair1/u-shino-name-the-final-boss-bba81f6d/reward.svg)

Entry for the [make.fun bounty "Name the Final Boss"](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d).

## The name

> The Omnicide

Two words, 12 characters. Omnicide is the killing of all life —
the maximum stake a last encounter can carry, strictly containing
god-killing in scale. Spoken aloud it lands with weight
(OM-ni-side: an open-vowel hammer into a hard close, with no
"decide" homophone blur), it is short enough to repeat days later
("omni-" is everyday vocabulary), and it hints at scale and menace
without explaining itself: whatever waits at the end of the game
ends everything, or demands that you stop it. It is a single rare
English word, not a blend of familiar fantasy or sci-fi name
parts, and no entry in the field uses it.

## How it works

`main.py` (Python 3, stdlib only, deterministic) assembles the
name from its title and deed, validates it against the bounty
gate (UTF-8, 1–60 characters, not only whitespace) and the judge
brief (one to three words, no sentence punctuation), and writes
it byte-exactly to `/output/entry.txt` with no trailing newline.
Set `MAKEFUN_OUTPUT_DIR` to redirect the output directory for
local tests.
