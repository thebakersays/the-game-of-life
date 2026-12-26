---
name: review
description: Run the weekly or monthly law review across every active plan and write it into each plan file. Use for "weekly review", "monthly review", "how are the plans doing", or when a scheduled review fires.
argument-hint: "[weekly | monthly | quarterly] [plan slug — optional, defaults to all active plans]"
---

# /review

The cadences are defined in `plans/FRAMEWORK.md` (Stage 4) and the business-level commitments in `business/CHARTER.md`. Default is `weekly`.

## Start

1. Run `python3 plans/status.py` and show C.J. the "Needs attention" list first, in plain sentences.
2. If the ledger is in mercury mode and a token is available, run `python3 ledger/mercury_sync.py`; otherwise say the sync was not run. Then `python3 ledger/tithe.py report`.

## Weekly — one plan at a time, as a conversation

For each active plan, ask these in three short groups and wait for his answers. Do not answer for him.

- **Money and leads:** Anything sitting in the Tithe account, and where is it going (lead)? Every bill paid with a blessing? Leads received this week — obeyed at once? Ditches due this week — dug?
- **Words and people:** Anything said about this plan in lack, fear or complaint? Anyone condemned — staff, client, competitor? Anything being resisted or run from? Is it looking worst? (If so: praise up, effort steady, cast the burden.)
- **Picture and aim:** Still seeing it finished, and speaking the statement as written? Has it narrowed to one named client, person or channel? Still work he loves? Which actions on the list were done, and did any stop at a law?

Each workstream owner's part is covered by asking about their row of the overlay table.

Read each answer through the law it tests, with a verbatim quote from `book/` and its chapter where it helps. A broken law gets named plainly and gets its *At the decision* line from `laws/codified-laws.md`.

Write the entry at the top of the plan's **Weekly review** section in the template's format: date, *Sent out*, *Came back*, *Corrected*, and the checks line. His words, not tidied. Mark leads acted on and ditches done in their tables.

## Monthly

Everything weekly, plus for the business as a whole:

- **Close the tithe month** with `/tithe close` — net profit from his books, never estimated.
- **Congestion:** one drawer, file, stock line or idle asset per active plan — used, sold or released?
- **Finish one thing** per plan — what, and is it done?
- **Forgiveness list:** anyone this month's work has given grievance. Name, release, release yourself (Law 5).

Write a `#### YYYY-MM` entry in each plan's **Monthly review** section.

## Quarterly

Read `business/CHARTER.md` with him line by line: kept, broken, or no longer right. Re-run the Gate on every active plan whose `gate_last_run` is over 90 days old (`/plan-check <file>`). A charter change goes through `/decide` first, then is written into the charter with the date.

## Close

End with the three lines the project always closes with — **Law in play**, **Speak**, **Act** — for the plan that most needs it this week. Commit the plan files and ledger.
