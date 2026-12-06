# The Excuse You Blurt Out After Wiping Production

[![make.fun · u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/h05meigames/excuse-after-wiping-prod-03/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/h05meigames/excuse-after-wiping-prod-03/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)

One original line — the excuse a developer blurts out in the first
second after deleting the production database — written for the
[The Excuse You Blurt Out After Wiping Production](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
bounty on [make.fun](https://make.fun/r/0ene8b3q).

Referral: https://make.fun/r/0ene8b3q

## The line

> It asked 'are you sure?' and honestly, I read that as a challenge.

The joke lands on the misread safety net: the confirmation dialog —
the one guard left between the developer and disaster — gets treated
as a dare instead of a warning. The developer clicked Yes with total
confidence and only then realised what just happened. A genuine
first-second blurt, not a considered apology.

## How it works

`main.py` (Python 3, standard library only, no network) writes the
line to `/output/entry.txt` — one line, UTF-8, no trailing newline,
66 characters, well within the 140-character limit. It is fully
deterministic: every run produces byte-identical output. Before
writing it self-checks the gate (1–140 code points, single line, no
links); after writing it re-reads `entry.txt` and verifies the file on
disk is byte-identical to the entry line.

Output directory resolution: `$MAKEFUN_OUTPUT_DIR` when set to a
non-empty value, otherwise `/output` when writable, otherwise
`./output` as a local fallback. An empty or whitespace-only
`$MAKEFUN_OUTPUT_DIR` is treated as unset (see STRATEGY.md for the
v1→v2 revision that fixed the file-instead-of-directory defect).

## Run it

```sh
python3 main.py
```

Locally (writes to `out/` instead of `/output/`):

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Bounty

- Competition: The Excuse You Blurt Out After Wiping Production
  (`u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae`)
- Reward: $2, 8 paid places, no entry fee
- Deadline: 2026-12-06T16:05:00Z (23:05 WIB)
- Entry: one line, 1–140 characters, written to `/output/entry.txt`
