---
name: plan-check
description: Take a business plan through the plan alignment framework — ask aright, the sixteen-law Gate, and the functional plan with its law overlay — and write it to plans/. Use for any new business plan, a plan that has changed, or "check this plan against the laws".
argument-hint: "[the plan, in a sentence, or the path of an existing plan file]"
---

# /plan-check

Run the plan in `$ARGUMENTS` through `plans/FRAMEWORK.md`.

## Before you start

- No plan given: ask for it in one sentence. Nothing else yet.
- A path to an existing plan file: re-run the Gate on it (stage 2) and update `gate_last_run`. Do not rewrite earlier answers; add new notes beside them.
- Scan `plans/` for a plan on the same subject and say so if one exists.

## Running it

Work it **as a conversation, one stage at a time**.

1. **Ask aright.** Get the honest motive in C.J.'s words. Test it for fear (decision protocol step 2). If it is fear, name it as fear, give the law to work and its *At the decision* line, and stop until it is worked. Then help him write the plan statement in the Stage 1 form: the right thing, sum and date, the qualifiers, no channel named, complete (with pay).
2. **The Gate.** Put the sixteen questions to him in four groups of four (Laws 1–4, 5–8, 9–12, 13–16). For each answer, say pass or fail and why, citing the law by number and name and a verbatim quote from `book/` with its chapter. A fail stops the Gate: give the law's ceremony and come back to it. A plan that breaks a line of `business/CHARTER.md` fails the Gate on that law. Do not mark a pass he has not earned.
3. **Go / no-go.** Once all sixteen pass, the commit decision runs through `/decide`. Link that entry in the plan file.
4. **Build.** Walk the functional parts in the framework's Stage 3 table. For each: what the plan does, the law action beside it, its one named owner, and where it is tracked. A part that does not apply is *n/a* with one line why. Set at least one ditch per milestone.
5. **Action list.** Break the milestones into actions with him: owner, due date, and the one law each most leans on. Leave *Before* blank; he answers it when he takes the action.

## Writing it

Write `plans/YYYY-MM-DD-short-slug.md` from `plans/TEMPLATE.md`, in his words. Set `status` to the stage reached. The `plan:` slug is the id he will use with `/tithe`. Commit it.

## Closing

End with three lines:

- **Law in play** — the one law this plan most depends on, number and name, plus the chapter
- **Speak** — the plan statement
- **Act** — the first ditch

Then one line on anything that needs a professional (legal, tax, financial, health). Tithing from a business always does the first time — see the framework's tithe section.
