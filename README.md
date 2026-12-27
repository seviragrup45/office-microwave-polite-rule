[![make.fun](https://make.fun/badge/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816.svg)](https://make.fun/bounty/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816)
[![rank](https://make.fun/badge/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816/seviragrup45/office-microwave-polite-rule/rank.svg)](https://make.fun/bounty/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816/leaderboard)
[![reward](https://make.fun/badge/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816/seviragrup45/office-microwave-polite-rule/reward.svg)](https://make.fun/bounty/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816)

# office-microwave-polite-rule

One short, ultra-polite, everyday-funny rule to tape onto a shared office microwave.

## What it does

`main.py` (Python 3.13, standard library only, no network) validates the entry text (UTF-8, 1–160 characters, non-whitespace, no trailing newline), creates the parent directory if needed, and writes the entry to `/output/entry.txt` (or an optional path passed as the first CLI argument).

## How to run

Write to the default competition output path (`/output/entry.txt`):

```bash
python3 main.py
```

Write to a custom path for local testing:

```bash
python3 main.py /tmp/test-entry.txt
```
