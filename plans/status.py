#!/usr/bin/env python3
"""Every plan at a glance: stage, Gate, reviews, ditches, leads, owners — plus the charter and the tithe.

  python3 plans/status.py
Reads plans/*.md (skipping FRAMEWORK, TEMPLATE, README), business/CHARTER.md and ledger/. Changes nothing.
"""
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP = {"FRAMEWORK.md", "TEMPLATE.md", "README.md"}
ACTIVE = {"asking", "gated", "building", "active"}


def frontmatter(text):
    m = re.match(r"---\n(.*?)\n---", text, re.S)
    out = {}
    for line in (m.group(1).splitlines() if m else []):
        if ":" in line:
            k, v = line.split(":", 1)
            out[k.strip()] = v.split("#")[0].strip()
    return out


def section(text, heading):
    m = re.search(rf"^#+ {re.escape(heading)}.*?$(.*?)(?=^#{{1,3}} |\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


def table_rows(block):
    rows = [l for l in block.splitlines() if l.startswith("|")]
    return [[c.strip() for c in r.strip("|").split("|")] for r in rows[2:]]


def days_since(d):
    try:
        return (date.today() - date.fromisoformat(d)).days
    except ValueError:
        return None


def plan_status(path):
    text = path.read_text()
    fm = frontmatter(text)
    gate = table_rows(section(text, "2. The Gate"))
    verdicts = [r[2].lower() for r in gate if len(r) > 2]
    passed = sum(v.startswith("pass") for v in verdicts)
    failed = sum(v.startswith("fail") for v in verdicts)
    overlay = table_rows(section(text, "3. The plan and its law overlay"))
    no_owner = [r[0] for r in overlay if len(r) > 3 and not r[3] and r[1].lower() != "n/a"]
    ditches = [r for r in table_rows(section(text, "Milestones and ditches")) if any(r)]
    open_ditches = [r for r in ditches if len(r) > 3 and not r[3]]
    leads = [r for r in table_rows(section(text, "Leads log")) if any(r)]
    unacted = [r for r in leads if len(r) > 2 and not r[2]]
    weekly = re.findall(r"^#### (\d{4}-\d{2}-\d{2})", section(text, "Weekly review"), re.M)
    monthly = re.findall(r"^#### (\d{4}-\d{2})", section(text, "Monthly review"), re.M)

    flags = []
    status = fm.get("status", "?")
    if status in ACTIVE:
        if failed:
            flags.append(f"{failed} Gate fail(s) — plan stopped")
        elif passed < 16:
            flags.append(f"Gate {passed}/16 answered")
        g = days_since(fm.get("gate_last_run", ""))
        if g is not None and g > 90:
            flags.append(f"Gate last run {g} days ago")
        if status == "active":
            w = days_since(max(weekly)) if weekly else None
            if w is None or w > 7:
                flags.append("weekly review overdue" if weekly else "no weekly review yet")
            first = date.today().replace(day=1)
            prev = (first.replace(year=first.year - 1, month=12) if first.month == 1
                    else first.replace(month=first.month - 1)).isoformat()[:7]
            if date.today().day > 7 and (not monthly or max(monthly) < prev):
                flags.append(f"monthly review for {prev} not done")
        if no_owner:
            flags.append(f"no owner: {', '.join(no_owner)}")
        if unacted:
            flags.append(f"{len(unacted)} lead(s) not yet acted on")
    return {
        "file": path.name, "plan": fm.get("plan", path.stem), "status": status, "owner": fm.get("owner", ""),
        "gate": f"{passed}/16" + (f" ({failed} fail)" if failed else ""),
        "ditches": f"{len(ditches) - len(open_ditches)}/{len(ditches)}" if ditches else "none",
        "weekly": max(weekly) if weekly else "—", "flags": flags,
    }


def main():
    print(f"Plan alignment status — {date.today().isoformat()}\n")

    charter = ROOT / "business" / "CHARTER.md"
    if charter.exists():
        fm = frontmatter(charter.read_text())
        line = f"Charter: {fm.get('status', '?')}"
        if fm.get("status") == "draft":
            line += " — not yet agreed; plans are checked against a draft"
        print(line + "\n")

    plans = sorted(p for p in (ROOT / "plans").glob("*.md") if p.name not in SKIP)
    if not plans:
        print("No plans yet. Start one with /plan-check.\n")
    else:
        rows = [plan_status(p) for p in plans]
        print(f"{'Plan':<28} {'Status':<10} {'Gate':<12} {'Ditches':<8} {'Last weekly':<12} Owner")
        for r in rows:
            print(f"{r['plan'][:27]:<28} {r['status']:<10} {r['gate']:<12} {r['ditches']:<8} {r['weekly']:<12} {r['owner']}")
        flagged = [r for r in rows if r["flags"]]
        if flagged:
            print("\nNeeds attention")
            for r in flagged:
                for f in r["flags"]:
                    print(f"  {r['plan']}: {f}")
        print()

    sys.path.insert(0, str(ROOT / "ledger"))
    try:
        import tithe
        cfg = tithe.load_config()
        sweeps, gifts = tithe.read("sweeps"), tithe.read("gifts")
        sitting = sum((tithe.D(r["amount"]) for r in sweeps), tithe.ZERO) - sum((tithe.D(r["amount"]) for r in gifts), tithe.ZERO)
        pos = tithe.position(cfg)
        no_lead = sum(1 for r in gifts if not r["lead"])
        print("Tithe")
        print(f"  Sitting in the Tithe account: {sitting:,.2f} {cfg['currency']}" + ("  — give it out (run /tithe report)" if sitting > 0 else ""))
        if pos < 0:
            print(f"  Top-up owed: {-pos:,.2f}")
        if no_lead:
            print(f"  Gifts without a recorded lead: {no_lead}")
    except Exception as e:  # ledger missing or malformed
        print(f"Tithe: could not read ledger ({e})")


if __name__ == "__main__":
    main()
