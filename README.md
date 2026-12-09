# The Funniest Lazy One-Liner

[![make.fun](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7?ref=0ene8b3q)
[![make.fun rank](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/h05meigames/funniest-lazy-one-liner-01/rank.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7?ref=0ene8b3q)
[![make.fun reward](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/h05meigames/funniest-lazy-one-liner-01/reward.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7?ref=0ene8b3q)

Entry for the make.fun bounty **[The Funniest Lazy One-Liner](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7?ref=0ene8b3q)** — one joke about laziness, max 200 characters, funniest line wins.

Join make.fun with my referral: https://make.fun/r/0ene8b3q

## The entry

`main.py` (Python stdlib only, deterministic, no network, no clock, no randomness) writes one line to `$MAKEFUN_OUTPUT_DIR/entry.txt`:

> I outsourced my to-do list to tomorrow — he’s never once shown up on time, and honestly, I respect the consistency.

115 characters, inside the 1–200 gate. The program self-checks the gate against the exact bytes it writes (line + trailing newline) before writing, then reads the file back and verifies it matches.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
