# The Game of Life

A decision-making project built on Florence Scovel Shinn's *The Game of Life and How to Play It* (1925, public domain).

Open this repo in Claude Code and the project instructions, the codified method and the full book load automatically.

## Use it

- **Just ask** — describe a situation; get Shinn's reading and a next step.
- **`/decide <decision>`** — run the full decision protocol, one step at a time, and log it. Add `quick` for the short form.
- **`/passage <topic>`** — what she actually says, quoted, with the chapter.

## Layout

```
CLAUDE.md                     Project instructions — loads the method and the full book
book/                         The full text, one file per chapter
laws/codified-laws.md         The plain-English codification and decision protocol
decisions/                    The decision journal
.claude/skills/decide/        /decide
.claude/skills/passage/       /passage
.claude/rules/                Journal format rules
```
