---
name: tithe
description: Log income received, log a tithe given, or report what is due and to whom, in the tithe ledger. Use for "we got paid", "log this income", "I gave…", "what tithe do we owe", or the monthly tithe reconciliation.
argument-hint: "in <amount> <source> [plan] | give <amount> <recipient> | report [plan]"
---

# /tithe

The ledger is `ledger/` — rules in `plans/FRAMEWORK.md` ("The tithe") and `ledger/README.md`. Always go through `python3 ledger/tithe.py`; never hand-edit the CSVs except to correct a typo, and never change a past row's amount, rate or tithe due.

## in — money received

`python3 ledger/tithe.py in --amount <n> --source "<who/what>" [--plan <slug>] [--date YYYY-MM-DD] [--currency XXX]`

- Ask which plan it belongs to if it is not obvious; leave blank if none.
- If it is not ours — a loan drawn, sales tax or VAT collected, client money held, a transfer between our own accounts — do not log it. Say why in one line.
- Gifts and help received are income too: log them. Receiving is half the law.
- After logging, give the tithe due and the line to speak: “I now thank God the Giver for God the Gift.”

## give — a tithe given

`python3 ledger/tithe.py give --amount <n> --recipient "<name>" --lead "<how the lead came>" [--plan <slug>] [--income-ref I0001]`

- A gift needs a lead. If he has not had one, do not log a recipient for him: give him Shinn's ask — “Infinite Spirit, reveal to me the way, let me know if there is anything for me to do.” (Ch 8) — and leave it.
- If the giving sounds resentful, reluctant or meant to buy an outcome, say so plainly, with Ch 8: the tithe “must be given with love and cheerfulness”.
- Keep recipients' private business out of the notes: name, not circumstances.

## report

`python3 ledger/tithe.py report [--plan <slug>] [--since YYYY-MM-DD]`

Read it back in plain sentences: received, due, given, outstanding, anything overdue, and to whom it has gone. If anything is overdue, the next action is a request for a lead on where it goes — not a lecture.

After `in` or `give`, commit the ledger change.
