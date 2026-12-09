# Friday 5 PM Hotfix: the sharpest one-line commit message

[![make.fun](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![rank](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/fouroneadoa/hotfix-20261209/rank.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![reward](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/fouroneadoa/hotfix-20261209/reward.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)

`main.py` (stdlib only) writes exactly one line to `entry.txt`:

> fix(checkout): revert the 17:02 deploy; 1,847 double-charges refunded by Monday

79 characters, one line, UTF-8. A conventional-commit subject for a Friday
5 PM production hotfix: it names what broke (the 17:02 deploy double-charging
customers) and that it is fixed (revert, refunds before Monday — the weekend
is the deadline, and the wit comes from the hour itself, not a bolted-on pun).

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py   # or OUT_DIR=/output
```

`validate()` enforces every gate in the kit's `RULES.txt` (1–100 chars, one
line, not whitespace-only) plus the judge brief's bars: a genuine commit
subject, the break and the fix both named, no exclamation marks, no ticket
noise. It fails loudly on any violation.

## Entry

- Bounty: [Friday 5 PM Hotfix: the sharpest one-line commit message](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
- Field at build time: 2,956 submissions; blind round 2 closes 23:01 BKK 09/12
- Output sha256: `e62fe3962aff227b6c0b86f6eb22242c8b25bcd108ed9a7fd42eeaae0e0a8bc6`
