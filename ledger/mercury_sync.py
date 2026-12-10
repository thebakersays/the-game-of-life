#!/usr/bin/env python3
"""Pull Mercury transactions into the tithe ledger. Read-only: it never moves money.

Needs a Mercury *Read Only* API token in the environment as MERCURY_API_TOKEN
(Mercury: Settings > Tokens). Never put the token in a file in this repo.

  python3 ledger/mercury_sync.py --list-accounts      find the two account ids for config.json
  python3 ledger/mercury_sync.py --dry-run            show what would be recorded
  python3 ledger/mercury_sync.py                      record it

What it records (each Mercury transaction once, keyed by its id):
  Operating account, money in, not a transfer between our own accounts and not an excluded
  counterparty  -> income.csv (no sweep row: the bank's auto-transfer rule does the sweep)
  Tithe account, money in                     -> sweeps.csv (kind sweep)
  Tithe account, money out to another account of ours -> sweeps.csv (kind return, negative)
  Tithe account, money out to anyone else     -> allocations.csv, lead left blank to record
Only settled ("sent") transactions are recorded. Mercury amounts: positive = in, negative = out.
"""
import argparse
import json
import os
import sys
import urllib.parse
import urllib.request
from datetime import date, timedelta
from decimal import Decimal

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tithe  # noqa: E402

API = "https://api.mercury.com/api/v1"
OWN_TRANSFER_KINDS = {"internalTransfer", "treasuryTransfer"}


def get(path, token, **params):
    url = f"{API}{path}" + (("?" + urllib.parse.urlencode(params)) if params else "")
    req = urllib.request.Request(url, headers={"Authorization": f"Bearer {token}", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def transactions(account_id, token, start):
    out, offset = [], 0
    while True:
        page = get(f"/account/{account_id}/transactions", token, start=start, limit=500, offset=offset,
                   order="asc", status="sent")
        txns = page.get("transactions", [])
        out += txns
        if len(txns) < 500:
            return out
        offset += 500


def day_of(t):
    return (t.get("postedAt") or t["createdAt"])[:10]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--list-accounts", action="store_true")
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("--start", help="YYYY-MM-DD; default config sync_start, else 30 days ago")
    a = p.parse_args()

    token = os.environ.get("MERCURY_API_TOKEN")
    if not token:
        sys.exit("Set MERCURY_API_TOKEN (a Mercury Read Only token) in the environment.")
    cfg = tithe.load_config()
    m = cfg["mercury"]

    if a.list_accounts:
        for acct in get("/accounts", token).get("accounts", []):
            print(f"{acct['id']}  {acct.get('name', '')}  {acct.get('kind', '')}  balance {acct.get('availableBalance')}")
        return
    if not (m["operating_account_id"] and m["tithe_account_id"]):
        sys.exit("Set mercury.operating_account_id and mercury.tithe_account_id in ledger/config.json "
                 "(run with --list-accounts to find them).")

    start = a.start or m.get("sync_start") or (date.today() - timedelta(days=30)).isoformat()
    excluded = {s.lower() for s in m.get("exclude_counterparties", [])}
    own = {m["operating_account_id"], m["tithe_account_id"]}
    plan = []

    for t in transactions(m["operating_account_id"], token, start):
        amt = Decimal(str(t["amount"]))
        if amt <= 0 or t["kind"] in OWN_TRANSFER_KINDS:
            continue
        name = t.get("counterpartyName") or t.get("bankDescription") or "unknown"
        if name.lower() in excluded:
            plan.append(("skip", f"{day_of(t)} {amt} from {name} (excluded counterparty)"))
            continue
        plan.append(("income", dict(amount=amt, source=name, day=day_of(t), ref=t["id"], sweep=False)))

    for t in transactions(m["tithe_account_id"], token, start):
        amt = Decimal(str(t["amount"]))
        name = t.get("counterpartyName") or t.get("bankDescription") or "unknown"
        if amt > 0:
            plan.append(("sweep", dict(amount=amt, day=day_of(t), kind="sweep", ref=t["id"], notes=name)))
        elif t["kind"] in OWN_TRANSFER_KINDS:
            plan.append(("sweep", dict(amount=-amt, day=day_of(t), kind="return", ref=t["id"],
                                       notes=f"returned to {name}")))
        else:
            plan.append(("gift", dict(amount=-amt, recipient=name, day=day_of(t), ref=t["id"])))

    known = {r["ref"] for f in ("income", "sweeps", "gifts") for r in tithe.read(f) if r.get("ref")}
    new = [(k, v) for k, v in plan if k == "skip" or v["ref"] not in known]
    for kind, v in new:
        if kind == "skip":
            print("  skip  ", v)
            continue
        if kind == "income":
            label = f"income  {v['amount']} from {v['source']}"
        elif kind == "sweep":
            label = f"{v['kind']:<7} {v['amount']}"
        else:
            label = f"gift    {v['amount']} to {v['recipient']}  (record the lead)"
        print(f"  {v['day']}  {label}")
        if a.dry_run:
            continue
        if kind == "income":
            tithe.record_income(cfg, **v)
        elif kind == "sweep":
            tithe.record_sweep(cfg, **v)
        else:
            tithe.record_gift(cfg, **v)
    print(("Would record" if a.dry_run else "Recorded") + f" {sum(1 for k, _ in new if k != 'skip')} new transaction(s).")


if __name__ == "__main__":
    main()
