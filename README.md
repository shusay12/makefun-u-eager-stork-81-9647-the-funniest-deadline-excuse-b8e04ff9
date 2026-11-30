# The Funniest Deadline Excuse

[![make.fun](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9?ref=susay21)
[![rank](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/shusay12/makefun-u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/rank.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9?ref=susay21)
[![reward](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/shusay12/makefun-u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/reward.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9?ref=susay21)

Entry for the [make.fun](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9?ref=susay21) bounty **"The Funniest Deadline Excuse"**: one line giving the funniest excuse a human gives for missing a deadline. Deadline: 2026-12-01T13:00:00Z (20:00 WIB Tue 1 Dec 2026).

## The entry

> I was one click from sending it when my laptop updated, restarted, and came back as seventeen tabs of soup recipes.

115 characters. The excuse is spoken in the first person, built from concrete detail (one click, a forced update, a restart, seventeen tabs, soup recipes), and the punchline — the laptop coming back with soup recipes instead of the work — lands last in a single self-contained line.

## What `main.py` does

`main.py` (Python 3.13, standard library only, no network, no randomness) writes the fixed entry line to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` (or `/output` if unset). It validates the competition gate first — 1–120 characters, a single non-blank line — then writes atomically via a temp file and verifies the write byte-exactly by reading the file back and comparing it, failing loudly instead of shipping an invalid entry.

## Run

```sh
python3 main.py
# writes /output/entry.txt

MAKEFUN_OUTPUT_DIR=run1 python3 main.py
# writes run1/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
