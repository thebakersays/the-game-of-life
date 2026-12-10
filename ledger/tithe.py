#!/usr/bin/env python3
"""Tithe ledger: log income, log gifts, report what is due and to whom.

Usage:
  python3 ledger/tithe.py in   --amount 5000 --source "Client A invoice 12" [--plan slug] [--date YYYY-MM-DD] [--currency GBP] [--notes ...]
  python3 ledger/tithe.py give --amount 500 --recipient "Name" --lead "how the lead came" [--plan slug] [--income-ref I0001] [--date ...] [--currency ...] [--notes ...]
  python3 ledger/tithe.py report [--plan slug] [--since YYYY-MM-DD]

Rules (see plans/FRAMEWORK.md, "The tithe"):
  - tithe_due = amount x tithe_rate, fixed on the row when the income is logged,
    so a later change to the rate never rewrites history.
  - Gifts form one pool per currency and are applied to the oldest unpaid tithe first.
  - Tithe unpaid for longer than window_days is reported as overdue.
Standard library only.
"""
import argparse
import csv
import json
import sys
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

HERE = Path(__file__).resolve().parent
INCOME = HERE / "income.csv"
GIVEN = HERE / "allocations.csv"
CONFIG = HERE / "config.json"
INCOME_COLS = ["id", "date", "plan", "source", "amount", "currency", "tithe_rate", "tithe_due", "notes"]
GIVEN_COLS = ["id", "date", "recipient", "amount", "currency", "plan", "lead", "income_ref", "notes"]
CENT = Decimal("0.01")


def money(x):
    return Decimal(str(x)).quantize(CENT, rounding=ROUND_HALF_UP)


def load_config():
    return json.loads(CONFIG.read_text())


def read(path):
    with path.open(newline="") as f:
        return list(csv.DictReader(f))


def append(path, cols, row):
    with path.open("a", newline="") as f:
        csv.DictWriter(f, fieldnames=cols).writerow(row)


def next_id(rows, prefix):
    n = max((int(r["id"][1:]) for r in rows if r["id"][1:].isdigit()), default=0)
    return f"{prefix}{n + 1:04d}"


def currency_or_die(args, cfg):
    cur = (args.currency or cfg.get("currency") or "").upper()
    if not cur:
        sys.exit("No currency: pass --currency, or set \"currency\" in ledger/config.json.")
    return cur


def cmd_in(args, cfg):
    rows = read(INCOME)
    amount = money(args.amount)
    if amount <= 0:
        sys.exit("Amount must be positive.")
    rate = Decimal(cfg["tithe_rate"])
    row = {
        "id": next_id(rows, "I"),
        "date": args.date or date.today().isoformat(),
        "plan": args.plan or "",
        "source": args.source,
        "amount": str(amount),
        "currency": currency_or_die(args, cfg),
        "tithe_rate": str(rate),
        "tithe_due": str(money(amount * rate)),
        "notes": args.notes or "",
    }
    append(INCOME, INCOME_COLS, row)
    print(f"{row['id']}  {row['currency']} {row['amount']} from {row['source']}  ->  tithe due {row['tithe_due']}")
    print("Speak: “I now thank God the Giver for God the Gift.”")


def cmd_give(args, cfg):
    rows = read(GIVEN)
    amount = money(args.amount)
    if amount <= 0:
        sys.exit("Amount must be positive.")
    row = {
        "id": next_id(rows, "G"),
        "date": args.date or date.today().isoformat(),
        "recipient": args.recipient,
        "amount": str(amount),
        "currency": currency_or_die(args, cfg),
        "plan": args.plan or "",
        "lead": args.lead,
        "income_ref": args.income_ref or "",
        "notes": args.notes or "",
    }
    append(GIVEN, GIVEN_COLS, row)
    print(f"{row['id']}  {row['currency']} {row['amount']} to {row['recipient']}  (lead: {row['lead']})")
    print("Given with love and cheerfulness, no strings.")


def cmd_report(args, cfg):
    income = read(INCOME)
    given = read(GIVEN)
    if args.plan:
        income = [r for r in income if r["plan"] == args.plan]
        given = [r for r in given if r["plan"] == args.plan]
    if args.since:
        income = [r for r in income if r["date"] >= args.since]
        given = [r for r in given if r["date"] >= args.since]
    window = timedelta(days=int(cfg.get("window_days", 30)))
    today = date.today()

    scope = []
    if args.plan:
        scope.append(f"plan {args.plan}")
    if args.since:
        scope.append(f"since {args.since}")
    print("Tithe report" + (f" ({', '.join(scope)})" if scope else ""))
    print(f"Rate {Decimal(cfg['tithe_rate']) * 100:.0f}% of {cfg.get('basis', 'gross')} income, window {window.days} days\n")

    currencies = sorted({r["currency"] for r in income} | {r["currency"] for r in given})
    if not currencies:
        print("No income or gifts logged yet.")
        return
    for cur in currencies:
        inc = sorted((r for r in income if r["currency"] == cur), key=lambda r: (r["date"], r["id"]))
        giv = [r for r in given if r["currency"] == cur]
        total_in = sum((Decimal(r["amount"]) for r in inc), Decimal(0))
        due = sum((Decimal(r["tithe_due"]) for r in inc), Decimal(0))
        paid = sum((Decimal(r["amount"]) for r in giv), Decimal(0))

        # Apply gifts to the oldest tithe first, to find what is overdue.
        pool = paid
        overdue = Decimal(0)
        oldest_unpaid = None
        for r in inc:
            d = Decimal(r["tithe_due"])
            covered = min(pool, d)
            pool -= covered
            left = d - covered
            if left > 0:
                oldest_unpaid = oldest_unpaid or r
                if date.fromisoformat(r["date"]) + window < today:
                    overdue += left

        print(f"== {cur} ==")
        print(f"  Income received   {total_in:>12,.2f}   ({len(inc)} receipts)")
        print(f"  Tithe due         {due:>12,.2f}")
        print(f"  Tithe given       {paid:>12,.2f}   ({len(giv)} gifts)")
        balance = due - paid
        if balance > 0:
            print(f"  Outstanding       {balance:>12,.2f}")
            if overdue > 0:
                print(f"  OVERDUE           {overdue:>12,.2f}   (unpaid past {window.days} days)")
            if oldest_unpaid:
                by = date.fromisoformat(oldest_unpaid["date"]) + window
                print(f"  Oldest due by     {by.isoformat():>12}   ({oldest_unpaid['id']}, {oldest_unpaid['source']})")
        elif balance < 0:
            print(f"  Given beyond due  {-balance:>12,.2f}")
        else:
            print("  Outstanding              0.00   — the channel is open")

        if giv:
            print("\n  To whom:")
            by_recipient = {}
            for r in giv:
                by_recipient.setdefault(r["recipient"], []).append(r)
            for name, rs in sorted(by_recipient.items(), key=lambda kv: -sum(Decimal(r["amount"]) for r in kv[1])):
                tot = sum((Decimal(r["amount"]) for r in rs), Decimal(0))
                last = max(r["date"] for r in rs)
                print(f"    {name:<30} {tot:>12,.2f}   {len(rs)} gift(s), last {last}")
        print()


def main():
    p = argparse.ArgumentParser(description="Tithe ledger")
    sub = p.add_subparsers(dest="cmd", required=True)

    a = sub.add_parser("in", help="log income received")
    a.add_argument("--amount", required=True)
    a.add_argument("--source", required=True)
    a.add_argument("--plan")
    a.add_argument("--date")
    a.add_argument("--currency")
    a.add_argument("--notes")

    g = sub.add_parser("give", help="log a tithe given")
    g.add_argument("--amount", required=True)
    g.add_argument("--recipient", required=True)
    g.add_argument("--lead", required=True, help="how the lead to give here came")
    g.add_argument("--plan")
    g.add_argument("--income-ref", dest="income_ref")
    g.add_argument("--date")
    g.add_argument("--currency")
    g.add_argument("--notes")

    r = sub.add_parser("report", help="what is due, given, outstanding, and to whom")
    r.add_argument("--plan")
    r.add_argument("--since")

    args = p.parse_args()
    cfg = load_config()
    {"in": cmd_in, "give": cmd_give, "report": cmd_report}[args.cmd](args, cfg)


if __name__ == "__main__":
    main()
