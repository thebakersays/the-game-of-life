# The Game of Life

A decision-making project built on Florence Scovel Shinn's *The Game of Life and How to Play It* (1925, public domain).

Open this repo in Claude Code and the project instructions, the codified method and the full book load automatically.

## Use it

- **Just ask** — describe a situation; get Shinn's reading and a next step.
- **`/decide <decision>`** — run the full decision protocol, one step at a time, and log it. Add `quick` for the short form.
- **`/plan-check <plan>`** — take a business plan through the sixteen-law Gate and build it with an action for each law. See `plans/FRAMEWORK.md`.
- **`/review [weekly|monthly|quarterly]`** — the law review across every active plan. `python3 plans/status.py` shows them all at once.
- **`/tithe`** — sync Mercury, close the month on net profit, record leads, see what is sitting and to whom it has gone.
- **`/passage <topic>`** — what she actually says, quoted, with the chapter.

## Layout

```
CLAUDE.md                     Project instructions — loads the method and the full book
book/                         The full text, one file per chapter
laws/codified-laws.md         The plain-English codification and decision protocol
decisions/                    The decision journal
business/CHARTER.md           Standing commitments every plan inherits
plans/                        Plan alignment framework, template, and one file per plan
ledger/                       Tithe ledger (Mercury sync, sweeps, gifts, monthly close)
.claude/skills/decide/        /decide
.claude/skills/passage/       /passage
.claude/skills/plan-check/    /plan-check
.claude/skills/review/        /review
.claude/skills/tithe/         /tithe
.claude/rules/                Journal format rules
```
