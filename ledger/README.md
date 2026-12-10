# Tithe ledger

Every sum the business receives is logged here, the tithe on it is calculated, and every gift is recorded with who received it and the lead that sent it there. Rules: `plans/FRAMEWORK.md`, section "The tithe".

| File | What it holds |
| --- | --- |
| `income.csv` | One row per receipt. `tithe_due` is fixed when the row is written, so changing the rate later never rewrites history. |
| `allocations.csv` | One row per gift: recipient, amount, the lead, and optionally the plan and the income it came from. |
| `config.json` | `tithe_rate` (default 0.10), `basis` (gross), `currency` (set this once), `window_days` (30 — tithe unpaid longer than this shows as overdue). |
| `tithe.py` | The tool. Standard-library Python, no install. |

```
python3 ledger/tithe.py in     --amount 5000 --source "Client A, invoice 12" --plan spring-launch
python3 ledger/tithe.py give   --amount 500 --recipient "Name" --lead "came while treating on Sunday"
python3 ledger/tithe.py report [--plan spring-launch] [--since 2027-01-01]
```

Or use `/tithe` in Claude Code.

Gifts form one pool per currency and are applied against the oldest unpaid tithe first. A gift logged with `--plan` counts toward that plan's report; one without a plan counts only in the overall report.

The CSVs open in any spreadsheet. Before this goes live, have an accountant confirm the basis and how gifts are booked — see "What needs a professional" in the framework.
