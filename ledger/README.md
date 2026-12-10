# Tithe ledger

10% of net profit, set apart from gross the moment money lands, given out within 7 days, every gift recorded with who received it and the lead that sent it there. Rules and reasoning: `plans/FRAMEWORK.md`, "The tithe — how it works".

| File | What it holds |
| --- | --- |
| `income.csv` | One row per receipt, with the share set apart from it at the sweep rate. |
| `sweeps.csv` | Money into the Tithe account: `sweep` (from a receipt), `topup` (month-end shortfall), `return` (money moved back out to our own account — should not happen). |
| `allocations.csv` | One row per gift: recipient, amount, the lead, optional plan. |
| `months.csv` | One row per closed month: gross, net profit, tithe due. |
| `config.json` | `tithe_rate` 0.10 · `basis` net_profit · `sweep_rate` (match it to the Mercury rule) · `distribute_within_days` 7 · `mode` mercury or manual · Mercury account ids. |
| `tithe.py` | The ledger tool. Standard-library Python. |
| `mercury_sync.py` | Pulls Mercury transactions into the ledger. Read-only; never moves money. |

## Setup with Mercury (once)

1. **Open a Tithe account.** In Mercury, add a second checking account named *Tithe*.
2. **Set the sweep rule.** Accounts → Auto transfer rules → Custom rule on the operating account: *percentage of incoming funds* → Tithe. Percentage = 10% × expected net margin (50% margin → 5%). Put the same figure in `config.json` as `sweep_rate`.
3. **Create a Read Only API token.** Settings → Tokens → Create an API Token → *Read Only* (no IP whitelist needed). Keep it out of this repo: set it as the environment variable `MERCURY_API_TOKEN` where the sync runs.
4. **Find the account ids.** `python3 ledger/mercury_sync.py --list-accounts`, then put the operating and Tithe ids in `config.json`, and set `sync_start` to the day the rule went live.
5. **Exclusions.** Add any counterparty whose money is not income (a lender, for example) to `exclude_counterparties`. Transfers between our own accounts are skipped automatically.

## Weekly

```
python3 ledger/mercury_sync.py --dry-run     # see what's new
python3 ledger/mercury_sync.py               # record it
python3 ledger/tithe.py report               # what's sitting, what's overdue, to whom
python3 ledger/tithe.py lead G0007 "how the lead came"
```

Give out whatever is sitting in the Tithe account, by lead, in Mercury. The next sync records the gift.

## Monthly

```
python3 ledger/tithe.py close-month --month 2027-01 --net-profit 18250
```

If it says a top-up is owed, move that amount from operating to Tithe in Mercury the same day. The sync records it as a sweep; mark it as the month's top-up with `tithe.py sweep --kind topup --for-month 2027-01 --amount N` only if you are recording by hand (manual mode). Check the suggested sweep rate in the report and adjust the Mercury rule and `config.json` together if it has drifted.

## Without Mercury

Set `"mode": "manual"`. Then `tithe.py in` records each receipt and its set-aside together, `tithe.py give` records each gift, and `tithe.py sweep` records top-ups.

Or use `/tithe` in Claude Code for all of the above.
