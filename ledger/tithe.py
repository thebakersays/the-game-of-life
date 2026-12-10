#!/usr/bin/env python3
"""Tithe ledger: 10% of net profit, set apart from gross as it lands, given out promptly.

How the money moves (see plans/FRAMEWORK.md, "The tithe"):
  1. Every receipt: sweep_rate of the gross goes into the Tithe account (Mercury auto-transfer
     rule, or recorded by hand). That is the provisional set-aside.
  2. Month end: tithe due = tithe_rate x net profit (nothing on a loss). Compared with what was
     set apart for that month: a shortfall is a top-up owed; an excess stays given and is carried
     as credit. Nothing set apart is ever taken back.
  3. The Tithe account is not a store. Anything in it longer than distribute_within_days is
     flagged: money sitting there is not in use (Law 7).

Commands:
  in          --amount N --source TEXT [--plan SLUG] [--date D] [--no-sweep] [--notes]
  sweep       --amount N [--kind sweep|topup|return] [--for-month YYYY-MM] [--date D] [--notes]
  give        --amount N --recipient NAME [--lead TEXT] [--plan SLUG] [--date D] [--notes]
  lead        GIFT_ID TEXT                      record the lead on a gift that has none
  close-month --month YYYY-MM --net-profit N [--notes]
  report      [--plan SLUG]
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
FILES = {
    "income": (HERE / "income.csv", ["id", "date", "plan", "source", "amount", "currency", "set_aside", "ref", "notes"]),
    "sweeps": (HERE / "sweeps.csv", ["id", "date", "kind", "for_month", "amount", "currency", "ref", "notes"]),
    "gifts": (HERE / "allocations.csv", ["id", "date", "recipient", "amount", "currency", "plan", "lead", "ref", "notes"]),
    "months": (HERE / "months.csv", ["month", "currency", "gross_income", "net_profit", "tithe_due", "closed_on", "notes"]),
}
PREFIX = {"income": "I", "sweeps": "S", "gifts": "G"}
CONFIG = HERE / "config.json"
CENT = Decimal("0.01")
ZERO = Decimal(0)


def money(x):
    return Decimal(str(x)).quantize(CENT, rounding=ROUND_HALF_UP)


def pct(x):
    return f"{(Decimal(x) * 100).normalize():f}%"


def D(x):
    return Decimal(x) if x not in (None, "") else ZERO


def load_config():
    return json.loads(CONFIG.read_text())


def read(name):
    path, _ = FILES[name]
    with path.open(newline="") as f:
        return list(csv.DictReader(f))


def write_all(name, rows):
    path, cols = FILES[name]
    with path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)


def append(name, row):
    path, cols = FILES[name]
    rows = read(name)
    if "id" in cols and not row.get("id"):
        p = PREFIX[name]
        n = max((int(r["id"][1:]) for r in rows if r["id"][1:].isdigit()), default=0)
        row["id"] = f"{p}{n + 1:04d}"
    if row.get("ref") and any(r.get("ref") == row["ref"] for r in rows):
        return None  # already recorded (bank sync re-run)
    with path.open("a", newline="") as f:
        csv.DictWriter(f, fieldnames=cols).writerow({c: row.get(c, "") for c in cols})
    return row


def positive(x):
    m = money(x)
    if m <= 0:
        sys.exit("Amount must be positive.")
    return m


# ---- recording -------------------------------------------------------------

def record_income(cfg, *, amount, source, day, plan="", ref="", notes="", sweep=True):
    amount = money(amount)
    set_aside = money(amount * Decimal(cfg["sweep_rate"]))
    row = append("income", {"date": day, "plan": plan, "source": source, "amount": str(amount),
                            "currency": cfg["currency"], "set_aside": str(set_aside), "ref": ref, "notes": notes})
    if row and sweep:
        append("sweeps", {"date": day, "kind": "sweep", "for_month": day[:7], "amount": str(set_aside),
                          "currency": cfg["currency"], "ref": "", "notes": f"set aside from {row['id']}"})
    return row


def record_sweep(cfg, *, amount, day, kind="sweep", for_month="", ref="", notes=""):
    amount = money(amount)
    if kind == "return":
        amount = -abs(amount)
    return append("sweeps", {"date": day, "kind": kind, "for_month": for_month or day[:7], "amount": str(amount),
                             "currency": cfg["currency"], "ref": ref, "notes": notes})


def record_gift(cfg, *, amount, recipient, day, lead="", plan="", ref="", notes=""):
    return append("gifts", {"date": day, "recipient": recipient, "amount": str(money(amount)),
                            "currency": cfg["currency"], "plan": plan, "lead": lead, "ref": ref, "notes": notes})


# ---- commands --------------------------------------------------------------

def cmd_in(a, cfg):
    if cfg.get("mode") == "mercury" and not a.force:
        sys.exit("Ledger is in mercury mode: income is recorded by mercury_sync.py. "
                 "Use --force only for money received outside Mercury.")
    row = record_income(cfg, amount=positive(a.amount), source=a.source, day=a.date or date.today().isoformat(),
                        plan=a.plan or "", notes=a.notes or "", sweep=not a.no_sweep)
    print(f"{row['id']}  {cfg['currency']} {row['amount']} from {row['source']}  ->  set aside {row['set_aside']} "
          f"({pct(cfg['sweep_rate'])} of gross)")
    if a.no_sweep:
        print("Not swept: move it to the Tithe account and record it with `sweep`.")
    print("Speak: “I now thank God the Giver for God the Gift.”")


def cmd_sweep(a, cfg):
    if a.kind == "topup" and not a.for_month:
        sys.exit("A top-up needs --for-month YYYY-MM (the month it settles).")
    row = record_sweep(cfg, amount=positive(a.amount), day=a.date or date.today().isoformat(), kind=a.kind,
                       for_month=a.for_month or "", notes=a.notes or "")
    print(f"{row['id']}  {row['kind']} {cfg['currency']} {row['amount']} for {row['for_month']}")


def cmd_give(a, cfg):
    row = record_gift(cfg, amount=positive(a.amount), recipient=a.recipient, day=a.date or date.today().isoformat(),
                      lead=a.lead or "", plan=a.plan or "", notes=a.notes or "")
    print(f"{row['id']}  {cfg['currency']} {row['amount']} to {row['recipient']}")
    print(f"Lead: {row['lead']}" if row["lead"] else "No lead recorded yet: add it with `lead " + row["id"] + " \"...\"`.")


def cmd_lead(a, cfg):
    rows = read("gifts")
    for r in rows:
        if r["id"] == a.gift_id:
            if r["lead"]:
                sys.exit(f"{a.gift_id} already has a lead; past rows are not rewritten.")
            r["lead"] = a.text
            write_all("gifts", rows)
            print(f"{a.gift_id}: lead recorded.")
            return
    sys.exit(f"No gift {a.gift_id}.")


def cmd_close_month(a, cfg):
    months = read("months")
    if any(m["month"] == a.month for m in months):
        sys.exit(f"{a.month} is already closed. Past months are not rewritten.")
    gross = sum((D(r["amount"]) for r in read("income") if r["date"][:7] == a.month), ZERO)
    net = money(a.net_profit)
    due = money(max(net, ZERO) * Decimal(cfg["tithe_rate"]))
    append("months", {"month": a.month, "currency": cfg["currency"], "gross_income": str(money(gross)),
                      "net_profit": str(net), "tithe_due": str(due), "closed_on": date.today().isoformat(),
                      "notes": a.notes or ""})
    print(f"{a.month} closed: net profit {net:,.2f} -> tithe due {due:,.2f}")
    pos = position(cfg)
    if pos < 0:
        print(f"Top-up owed: {-pos:,.2f}. Move it to the Tithe account, then: "
              f"tithe.py sweep --kind topup --for-month {a.month} --amount {-pos}")
    else:
        print(f"Set apart covers it. Credit carried: {pos:,.2f}")


# ---- report ----------------------------------------------------------------

def position(cfg):
    """Set apart minus due, across closed months. Negative = top-up owed."""
    closed = {m["month"] for m in read("months")}
    due = sum((D(m["tithe_due"]) for m in read("months")), ZERO)
    apart = sum((D(s["amount"]) for s in read("sweeps") if s["for_month"] in closed), ZERO)
    return apart - due


def cmd_report(a, cfg):
    today = date.today()
    cur = cfg["currency"]
    income, sweeps, gifts, months = read("income"), read("sweeps"), read("gifts"), read("months")
    if a.plan:
        income = [r for r in income if r["plan"] == a.plan]
        gifts = [r for r in gifts if r["plan"] == a.plan]
    print(f"Tithe report{' (plan ' + a.plan + ')' if a.plan else ''} — {cur}")
    print(f"{pct(cfg['tithe_rate'])} of net profit · {pct(cfg['sweep_rate'])} of gross set apart as it lands · "
          f"give within {cfg['distribute_within_days']} days\n")

    # 1. Due vs set apart
    if months and not a.plan:
        print("Closed months           gross       net profit   tithe due   set apart")
        closed_apart = {}
        for s in sweeps:
            closed_apart[s["for_month"]] = closed_apart.get(s["for_month"], ZERO) + D(s["amount"])
        for m in months:
            print(f"  {m['month']}      {D(m['gross_income']):>12,.2f} {D(m['net_profit']):>12,.2f} "
                  f"{D(m['tithe_due']):>11,.2f} {closed_apart.get(m['month'], ZERO):>11,.2f}")
        pos = position(cfg)
        if pos < 0:
            print(f"  TOP-UP OWED {-pos:,.2f}")
        else:
            print(f"  Settled. Given beyond due (credit): {pos:,.2f}")
        last3 = months[-3:]
        g3 = sum((D(m["gross_income"]) for m in last3), ZERO)
        d3 = sum((D(m["tithe_due"]) for m in last3), ZERO)
        if g3 > 0:
            print(f"  Sweep rate that would have matched the last {len(last3)} month(s): {d3 / g3 * 100:.1f}% "
                  f"(set: {pct(cfg['sweep_rate'])})")
        print()

    if a.plan:
        g = sum((D(r["amount"]) for r in income), ZERO)
        s_ = sum((D(r["set_aside"]) for r in income), ZERO)
        print(f"Income under this plan {g:,.2f} in {len(income)} receipt(s); set apart from it {s_:,.2f}")
        print("(Tithe due is settled on the whole business's net profit, not per plan.)\n")
        open_months = []
    else:
        open_months = sorted({r["date"][:7] for r in income} - {m["month"] for m in months})
    for om in open_months:
        g = sum((D(r["amount"]) for r in income if r["date"][:7] == om), ZERO)
        s = sum((D(r["amount"]) for r in sweeps if r["for_month"] == om), ZERO)
        print(f"Open month {om}: income {g:,.2f}, set apart so far {s:,.2f}")
    if open_months:
        print()

    # 2. Is the Tithe account in use?
    if not a.plan:
        inflows = sorted((r for r in sweeps if D(r["amount"]) > 0), key=lambda r: (r["date"], r["id"]))
        total_in = sum((D(r["amount"]) for r in sweeps), ZERO)
        total_out = sum((D(r["amount"]) for r in gifts), ZERO)
        sitting = total_in - total_out
        print("Tithe account")
        print(f"  Set apart {total_in:>12,.2f}   given {total_out:>12,.2f}   sitting {sitting:>12,.2f}")
        if sitting > 0:
            pool = total_out
            oldest = None
            for r in inflows:
                take = min(pool, D(r["amount"]))
                pool -= take
                if D(r["amount"]) - take > 0:
                    oldest = r
                    break
            if oldest:
                by = date.fromisoformat(oldest["date"]) + timedelta(days=int(cfg["distribute_within_days"]))
                flag = "NOT IN USE — overdue" if by < today else "give by"
                print(f"  {flag} {by.isoformat()} (oldest set-aside {oldest['id']}, {oldest['date']})")
        else:
            print("  Nothing sitting. The channel is open.")
        print()

    # 3. To whom
    if gifts:
        print("Given, by recipient")
        by = {}
        for r in gifts:
            by.setdefault(r["recipient"], []).append(r)
        for name, rs in sorted(by.items(), key=lambda kv: -sum(D(r["amount"]) for r in kv[1])):
            print(f"  {name:<30} {sum(D(r['amount']) for r in rs):>12,.2f}   {len(rs)} gift(s), last {max(r['date'] for r in rs)}")
        missing = [r["id"] for r in gifts if not r["lead"]]
        if missing:
            print(f"  Lead not yet recorded on: {', '.join(missing)}")
    elif not income and not sweeps:
        print("Nothing logged yet.")


def main():
    p = argparse.ArgumentParser(description="Tithe ledger")
    sub = p.add_subparsers(dest="cmd", required=True)
    x = sub.add_parser("in"); x.add_argument("--amount", required=True); x.add_argument("--source", required=True)
    x.add_argument("--plan"); x.add_argument("--date"); x.add_argument("--notes")
    x.add_argument("--no-sweep", action="store_true"); x.add_argument("--force", action="store_true")
    x = sub.add_parser("sweep"); x.add_argument("--amount", required=True)
    x.add_argument("--kind", choices=["sweep", "topup", "return"], default="sweep")
    x.add_argument("--for-month", dest="for_month"); x.add_argument("--date"); x.add_argument("--notes")
    x = sub.add_parser("give"); x.add_argument("--amount", required=True); x.add_argument("--recipient", required=True)
    x.add_argument("--lead"); x.add_argument("--plan"); x.add_argument("--date"); x.add_argument("--notes")
    x = sub.add_parser("lead"); x.add_argument("gift_id"); x.add_argument("text")
    x = sub.add_parser("close-month"); x.add_argument("--month", required=True)
    x.add_argument("--net-profit", dest="net_profit", required=True); x.add_argument("--notes")
    x = sub.add_parser("report"); x.add_argument("--plan")
    a = p.parse_args()
    cfg = load_config()
    {"in": cmd_in, "sweep": cmd_sweep, "give": cmd_give, "lead": cmd_lead,
     "close-month": cmd_close_month, "report": cmd_report}[a.cmd](a, cfg)


if __name__ == "__main__":
    main()
