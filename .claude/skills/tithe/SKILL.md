---
name: tithe
description: Sync Mercury, record leads on gifts, close a month on net profit, or report what is set apart, sitting, owed and given in the tithe ledger. Use for "sync the bank", "we got paid", "I gave…", "what tithe do we owe", "close the month", or the weekly tithe check.
argument-hint: "sync | report [plan] | close <YYYY-MM> <net profit> | lead <gift id> <text> | in/give (manual)"
---

# /tithe

The ledger is `ledger/` — rules in `plans/FRAMEWORK.md` ("The tithe — how it works"), commands in `ledger/README.md`. Always go through the scripts; never hand-edit the CSVs except to correct a typo, and never change a past row's amount or a closed month.

The model: 10% of **net profit**, settled monthly. A sweep rate of every gross receipt is set apart the moment it lands (Mercury auto-transfer rule). Anything in the Tithe account is given out within 7 days. Over-set-aside stays given as credit; nothing is taken back.

## sync (weekly)

`python3 ledger/mercury_sync.py --dry-run`, show C.J. what is new, then run it without `--dry-run`. Needs `MERCURY_API_TOKEN` (Read Only) in the environment — never ask him to paste the token into chat. If it is missing, say what to set and where.

## report

`python3 ledger/tithe.py report [--plan <slug>]`. Read it back in plain sentences: what is sitting in the Tithe account and by when it must go out, any top-up owed, any gift with no lead recorded, and to whom it has gone. If money is sitting past 7 days, name it plainly — it is not in use (Law 7) — and the next action is to ask for a lead on where it goes.

## close (monthly)

`python3 ledger/tithe.py close-month --month YYYY-MM --net-profit N`. Net profit comes from his books; do not estimate it for him. If a top-up is owed, the action is to move it to the Tithe account today. If the suggested sweep rate has drifted from the configured one, say so and that the Mercury rule and `config.json` change together.

## lead

`python3 ledger/tithe.py lead <gift id> "<how the lead came>"`. A gift needs a lead. If he has not had one, do not invent it: give him Shinn's ask — “Infinite Spirit, reveal to me the way, let me know if there is anything for me to do.” (Ch 8) — and leave it blank.

## in / give (manual, or money outside Mercury)

`python3 ledger/tithe.py in --amount N --source "..." [--plan slug] --force` and `python3 ledger/tithe.py give --amount N --recipient "..." --lead "..."`. Loans drawn, sales tax collected, client money held and transfers between our own accounts are not income: do not log them.

## Always

- If giving sounds resentful, reluctant or meant to buy an outcome, say so, with Ch 8: the tithe “must be given with love and cheerfulness”.
- Keep recipients' private business out of the notes: name, not circumstances.
- Commit ledger changes after each run.
