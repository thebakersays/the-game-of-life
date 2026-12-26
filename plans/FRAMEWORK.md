# Plan Alignment Framework

Every business plan runs through this before it is committed to and while it is being carried out. Its job is to make sure no plan breaks any of the sixteen laws in `laws/codified-laws.md`, and that every plan carries a defined set of actions that keep it inside them.

Source order still holds: Shinn's words in `book/` win, then the codified laws. Quotes below are verbatim from `book/`, with the chapter. Where a rule here goes beyond what she says, it is marked **(applied)** — it is the nearest law reasoned out to a business case, not her teaching.

---

## The shape of it

A plan has two layers, and both are written down in the plan file:

1. **The functional plan** — objective, offer and price, money in, money out, people, competitors, messaging, timeline, risks, assets.
2. **The law overlay** — for each functional part, the laws that govern it, the action that keeps it lawful, and where that action is recorded.

Every plan moves through five stages. A plan cannot move to the next stage until the current one is complete.

| Stage | What happens | Output |
| --- | --- | --- |
| **1. Ask aright** | State what the plan is for, in *right* terms, by divine right | Plan statement |
| **2. The Gate** | Sixteen pass/fail questions, one per law. Any fail stops the plan until it is worked | Gate table, all pass |
| **3. Build** | Write the functional parts, each with its law overlay | Functional plan + overlay |
| **4. Execute** | Run the standing actions on their cadence; log income, tithe, leads | Ledger, leads log, review notes |
| **5. Complete** | Finish, give thanks, release, record the outcome | Outcome section, status `complete` or `released` |

Plans live in `plans/YYYY-MM-DD-short-slug.md`, built from `plans/TEMPLATE.md`. Run `/plan-check` to take a plan through stages 1–3, `/review` for the weekly and monthly reviews, and `python3 plans/status.py` to see every plan at once. Money is tracked in `ledger/` with `/tithe`.

## The four levels

The laws are kept at four levels. Each level inherits everything above it.

| Level | What it holds | Where it lives | Who keeps it | Reviewed |
| --- | --- | --- | --- | --- |
| **Business** | Standing commitments every plan inherits: the tithe, how we speak, how we treat competitors, what we will never do | `business/CHARTER.md` | C.J. | Quarterly |
| **Plan** | One aim, its Gate, its functional parts and their law overlay | `plans/<plan>.md` | The plan owner | Weekly and monthly, via `/review` |
| **Workstream** | Each functional part of a plan (money in, people, messaging…) with one named owner who carries out that part's law action | The overlay table in the plan file, *Owner* column | The workstream owner | Weekly, inside the plan review |
| **Daily** | The morning statement, leads noted and obeyed, every payment blessed, and the short form before any decision of consequence | No file; leads go in the plan's leads log | Everyone working on the plan | Daily |

The short form, for any decision taken inside a plan that is too small for `/decide` (from the decision protocol):

1. Fear or faith?
2. Am I choosing this, or escaping something?
3. Is it the named thing, or the right thing?
4. Infinite Spirit, give me a definite lead.
5. Wait. Obey. Give thanks. Prepare.

A plan cannot pass its Gate if it breaks a charter line. A workstream action cannot override its plan's statement. When a level below finds that a level above is wrong, it is raised with `/decide`, not worked around.

---

## Stage 1 — Ask aright

> In demonstrating, the most important step is the first step, to “ask aright.” — Ch 5

> Man should always demand only that which is his by divine right. — Ch 5

Write the plan statement as a completed demand, in this form:

> *Infinite Spirit, open the way for* **the right** *[outcome]* — *[sum, if money is involved] by [date]* — *or its equivalent, by divine right. I give thanks it now manifests under grace in a perfect way.*

Rules for the statement:

- **The right thing, not the named thing** (Law 14). Not "win the X contract" but "the right contracts, equal to or better than X." Not "hire this person" but "the right person for this role."
- **Include the qualifiers** (Law 8). Without *under grace, in a perfect way*, the money can arrive through a channel nobody would choose — Ch 10's woman who demanded a thousand dollars and received it as injury compensation for her daughter.
- **Do not name the channel** (Law 8). Say what and when, not through whom.
- **Enlarge it** (Law 8). "It is impossible for man to release more than he thinks is possible" — Ch 10. If the number in the plan is the number that feels safe, test whether it is the number fear chose.
- **Make it complete** (Law 3). If the plan is for work, it says *pay*. “I give wonderful service, for wonderful pay!” (Ch 4) has *pay* in it for a reason — Ch 4's woman demanded work and was never paid.

---

## Stage 2 — The Gate

Sixteen questions. Each is pass or fail, answered honestly in the plan file in one or two lines. **Any fail stops the plan.** Work the law named (its *Full rite* or *At the decision* ceremony in `laws/codified-laws.md`), then answer again. The Gate is run once before commitment and again whenever the plan changes materially.

| # | Law | Gate question | A fail looks like |
| --- | --- | --- | --- |
| 1 | Imaging Faculty | Can we picture the plan finished — and are we not also rehearsing how it fails? | Most of the planning time spent on the downside story |
| 2 | Spoken Word | Do the words we use about this plan, inside and outside, describe what we want? | "This'll probably flop but…", jokes about going broke |
| 3 | Denial & Affirmation | Is the plan statement present tense, complete, with *pay* and the qualifiers? | "We hope to…", future tense, no *perfect way* |
| 4 | Karma | If everything this plan sends out — to customers, staff, partners, competitors — came back to us exactly, would we accept it? | Any tactic we would resent if used on us |
| 5 | Forgiveness & Grace | Is any part of this plan a way of collecting a debt, proving someone wrong, or getting even? | "This will show them" |
| 6 | Giving & Receiving | Does the plan give before it gets — and is it ready to receive what comes, including help? | No tithe line; refusing help out of pride |
| 7 | Use | Does the plan put idle money, stock, talent or assets into use, rather than park them? | Cash held against catastrophe while the plan starves |
| 8 | Divine Supply | Is the plan built on "there is a supply for every demand", or on scarcity? | The plan only works if a named client or investor says yes |
| 9 | Nonresistance | Are we choosing this, or running from something — a rival, a client, a situation? | The plan exists mainly to get away from X |
| 10 | Active Faith | Is there a ditch — one physical preparation made before the evidence? | Waiting for proof before committing anything |
| 11 | Casting the Burden | Can we see the plan clearly, or are we deciding in a fog of pressure? | Deciding under strain, re-arguing it nightly |
| 12 | Praise & Thanksgiving | Have we given thanks for the outcome, and for the obstacles, before any of it shows? | Gratitude reserved for when it works |
| 13 | Intuition | Did we ask for a definite lead, and does this plan follow one — not only the spreadsheet? | Asked five people until one agreed |
| 14 | Divine Selection | Is the plan demanding a named outcome by force of will? | Fixed on one client, one property, one person |
| 15 | Perfect Self-Expression | Does this plan use the talent we are for — and do we love the work? | It pays but buries the thing we are good at |
| 16 | Love | Is anyone being punished, used or treated with contempt by this plan — including money itself? | Contempt for customers, a partner or "people with money" |

Motive comes first. Before the Gate, write the honest reason this plan is wanted. Shinn's test:

> Man should watch himself hourly to detect if his motive for action is fear or faith. — Ch 6

If the reason contains *avoid*, *before it's too late*, *in case*, *they'll think* or *I can't risk*, it is fear (decision protocol, step 2). Gate questions 9 and 11 will fail with it. Work it first.

The commit decision itself — go or no-go once the Gate passes — runs through `/decide`. The Gate tells us the plan is lawful; the lead tells us it is ours.

---

## Stage 3 — Build: the functional parts and their law overlay

Every plan covers these parts. For each part the plan file records the action and where it is tracked. A part that does not apply is marked *n/a* with one line of why.

| Functional part | Governing laws | Required action | Tracked in |
| --- | --- | --- | --- |
| **Objective** | 14, 15, 1 | Stage 1 statement. Divine Design check: does this use our talent? Hold one picture of it finished. | Plan file |
| **Offer & price** | 4, 3, 16 | Price that is "perfect service for perfect pay": nothing we would resent paying ourselves (applied). We love what we sell. | Plan file |
| **Money in** (revenue, funding) | 8, 6 | Sum, date and qualifiers stated; channel not specified. **Every receipt has its share set apart for the tithe the moment it lands** (Mercury auto-transfer). | `ledger/income.csv` (Mercury sync) |
| **Money out** (costs, spend) | 7, 6 | Every bill paid with a blessing. Spend the plan needs is spent fearlessly, with wisdom — not trimmed by fear. | Plan file budget; weekly review |
| **The tithe** | 6 | One-tenth of net profit, set apart from gross as it lands, given out within 7 days, with love, to recipients chosen by lead. | `ledger/` (sweeps, allocations, months) |
| **People** (team, partners, customers) | 16, 4, 9 | Salute the divinity in each. No condemnation, in speech or in private. Difficult people blessed by name, not managed around. | Weekly review |
| **Competitors** | 9, 4 | Bless them by name. Be willing not to win a deal if it is not the divine idea. No disparagement. | Weekly review |
| **Messaging & marketing** | 2, 4 | Words used only to heal, bless or prosper. No fear-selling — urgency built on the buyer's fear sends fear out, and fear comes back (applied, Law 4). | Plan file; copy reviewed against it |
| **Timeline & deadlines** | 10, 12 | Dates set as demands, not dreads. "God is never too late." One ditch per milestone. | Plan file milestones |
| **Risks** | 1, 10, 7 | Prepare for success, not failure. Name each risk once, then deny and affirm it; do not rehearse it. Prudent provisions are held in confidence, not clutched in fear. | Plan file risk lines |
| **Disputes & debts owed to us** | 5, 9 | Forgive first, then act. Any recovery action is taken without resentment, as in Ch 5's counterfeit bill: go back "fearlessly". | Plan file; `/decide` entry |
| **Assets, stock, idle capacity** | 7 | Use it or release it. Nothing parked "for later". | Monthly review |
| **Unfinished work** | 15 | Finish what is begun before starting the next thing. | Monthly review |
| **Decisions during execution** | 13, 11 | Ask for a lead; act on it at once. If unclear, cast the burden and wait. | Leads log in plan file |

Her words behind the overlay:

> If one asks for success and prepares for failure, he will get the situation he has prepared for. — Ch 2

> Bills should be paid cheerfully; all money should be sent forth fearlessly and with a blessing. — Ch 8

> The law always stands back of the man who spends fearlessly, with wisdom. — Ch 5

> There is an old saying that man only dares use his words for three purposes, to “heal, bless or prosper.” What man says of others will be said of him — Ch 3

> “Don’t hold one critical thought towards that man. Bless him all day, and be willing not to sell your machine, if it isn’t the divine idea.” — Ch 3

> What man condemns in others, he attracts to himself. — Ch 8

> No man is a success in business unless he loves his work. — Ch 7

> Love and good-will are invaluable in business. — Ch 7

> Money is God in manifestation, as freedom from want and limitation, but it must be always kept in circulation and put to right uses. — Ch 7

> All men with great wealth are orderly—and order is heaven’s first law. — Ch 5

---

## Stage 4 — Execute: the standing actions

These run for the life of every active plan. They are what "following the laws" means day to day.

### On every action — all sixteen laws

The Gate tests the plan once. This tests each action in it, so the laws hold while the work is being done. It is for every line of the plan's action list; routine tasks need only the *Before* questions, which take a minute. The three moments are ours (applied); the laws are hers.

| Moment | Ask or do | Laws |
| --- | --- | --- |
| **Before** | Fear or faith? Am I choosing this, or escaping something? | 9 |
| | Is it the right outcome I am asking for, or a named one? Am I leaning on one channel? | 8, 14 |
| | Would I accept this back exactly as I am sending it? Is it collecting a debt, or punishing anyone? | 4, 5, 16 |
| | Do I have a lead? If I cannot see clearly, cast the burden and wait. | 11, 13 |
| | See it finished. Speak the plan statement. Give thanks that it is done. | 1, 3, 12 |
| **During** | Dig the ditch: one physical preparation made before the evidence. | 10 |
| | Speak of it only to heal, bless or prosper. | 2 |
| | Bless what goes out, receive what is offered, and use what we already have. | 6, 7 |
| **After** | Finish it fully before starting the next. | 15 |

A *Before* question that fails stops that action, not the whole plan: work the law's *At the decision* line, then ask again. If the same law stops three actions, re-run the Gate (applied).

> The vision and action must go hand in hand — Ch 8

### On every receipt of money — Laws 6, 8, 12

1. Nothing to do by hand: Mercury's auto-transfer rule moves the set-aside share into the Tithe account as the money lands, and the weekly sync records the receipt in `ledger/income.csv`. (Money received outside Mercury: `/tithe in`.)
2. Say once: *“I now thank God the Giver for God the Gift.”* (Shinn, Ch 6)
3. Gifts, discounts and help offered to the business are received and logged too — refusing them blocks the channel.

> Some people are cheerful givers, but bad receivers. — Ch 9

> The Lord loveth a cheerful receiver, as well as a cheerful giver. — Ch 9

### On every payment out — Laws 6, 7

Bless it as it goes: *“Go out with my blessing and return multiplied.”* (not Shinn's wording — from the codified laws)

### Daily — Laws 2, 13

- On waking, before any account or inbox: *“Thy will be done this day! Today is a day of completion; I give thanks for this perfect day, miracle shall follow miracle and wonders shall never cease.”* (Shinn, Ch 4)
- *“Infinite Spirit, don’t let me miss a trick.”* (Shinn, Ch 4) Note any lead in the plan's leads log the same day, and act on it.

### Weekly — the plan review (15 minutes per active plan)

| Check | Law | Pass when |
| --- | --- | --- |
| Mercury synced; Tithe account given out; every gift has its lead recorded | 6, 7, 13 | `/tithe report` shows nothing sitting past 7 days and no gift without a lead |
| Every bill this week paid with a blessing, none resented | 6, 7 | Yes, honestly |
| Words: anything said about this plan in lack, fear or complaint? | 2 | Revoked and replaced |
| Anyone condemned this week — staff, client, competitor? | 4, 16 | Blessed by name |
| Still picturing it finished, and speaking the statement as written — not rehearsing how it fails? | 1, 3 | Yes, or the picture and statement are restored |
| Every ditch due this week dug? | 10 | Marked done in the plan file |
| Has the plan narrowed to one named client, person or channel? | 8, 14 | Restated as the right one, "or its equivalent" |
| Still work we love, using our talent? | 15, 16 | Yes, honestly |
| Leads received, and were they obeyed at once? | 13 | Every lead acted on or consciously declined |
| Anything being resisted or fled? | 9 | Named and blessed |
| Things looking worst? | 11, 12 | Praise increased, not effort. Burden cast. |

Write the review as three lines in the plan file: what was sent out, what came back, what was corrected.

### Monthly — Laws 5, 6, 7, 15

- **Close the month on net profit.** Take net profit from the books, run `/tithe close-month`, and move any top-up into the Tithe account the same day. Check the sweep rate against what the report says would have matched.
- **Clear congestion.** One drawer, file, stock line or idle asset per active plan: used, sold or released.
- **Finish one thing.** One unfinished item per plan, completed.
- **Forgiveness list.** Anyone this plan has given grievance — name them, release them, release yourself.

---

## Stage 5 — Complete

When the plan delivers, or is let go:

1. Give thanks — for the outcome and for the obstacles (Law 12).
2. Finish every loose end. A plan left 90% done teaches the subconscious incompletion (Law 15, Ch 9).
3. If anyone was wronged along the way and it cannot be righted, do a kindness to someone now (Law 5, Ch 7).
4. Fill in **Outcome** in the plan file and set `status` to `complete` or `released`. Do not rewrite the earlier sections; the record is the evidence.

> He gives thanks he has already received on the invisible, and makes active preparation for receiving on the visible. — Ch 9

---

## The tithe — how it works

Shinn's own words on it are short, and the rules below stay inside them:

> Giving opens the way for receiving. In order to create activity in finances, one should give. Tithing or giving one-tenth of one’s income, is an old Jewish custom, and is sure to bring increase. — Ch 8

> But the gift or tithe must be given with love and cheerfulness, for “God loveth a cheerful giver.” — Ch 8

> Money is God in manifestation, as freedom from want and limitation, but it must be always kept in circulation and put to right uses. Hoarding and saving react with grim vengeance. — Ch 7

### The three movements

1. **Set apart as it lands (gross).** A dedicated **Tithe** account sits beside the operating account in Mercury. An auto-transfer rule moves a fixed percentage of every incoming transaction into it, in real time. The percentage — the *sweep rate* — is set so that it comes out close to 10% of net profit: **sweep rate = 10% × expected net margin**. At a 50% margin that is 5% of gross. Nobody decides, deposit by deposit, whether we can afford it (Law 6).
2. **Settle on net profit (monthly).** At month end, net profit comes from the books. Tithe due = 10% of net profit; nothing on a month that made a loss. If less was set apart than is due, the difference is moved in as a **top-up** that day. If more was set apart, it stays given: the excess is carried as credit and **nothing set apart is ever taken back**. The report shows what sweep rate would have matched the last three months, so the rate can be corrected.
3. **Give it out promptly.** The Tithe account is a channel, not a store. Money that sits there is not in use (Law 7). Everything that lands in it is given within **7 days**. The report flags anything older as *not in use*.

The true-up is what makes the automation safe. Mercury's rule sweeps every incoming transaction — including loan draws, tax refunds and transfers in from our own savings. Those over-sweeps are not errors to chase; they become credit against the month's tithe on net profit.

### Rules

| Rule | Setting | Source |
| --- | --- | --- |
| **Rate** | 10% | "one-tenth of one's income" — Ch 8 |
| **Basis** | Net profit, settled monthly. C.J.'s decision, 2026-12-10 | Ch 8 does not define "income" for a business |
| **Set-aside** | Sweep rate of every gross receipt, moved the moment it lands | (applied) Law 6: a fixed proportion, not decided each time |
| **Over-set-aside** | Stays given; carried as credit | (applied) Law 6: what has gone out is not withheld back |
| **Timing** | Given out within 7 days of landing in the Tithe account | C.J.: it "must be 'in use'" — Law 7 |
| **To whom** | By definite lead, not by habit. Ask: *“Infinite Spirit, reveal to me the way, let me know if there is anything for me to do.”* (Ch 8) Record the lead with the gift | Ch 8: her example gave a hundred dollars to "a certain friend (who had helped her spiritually)" on a lead she then confirmed |
| **A standing lead** | If a lead names a recipient to give to regularly, it can become a scheduled payment from the Tithe account — and is asked about again each quarter | (applied) |
| **How** | With love and cheerfulness, no strings, not to buy an outcome | Ch 8; Law 6 |
| **Never** | Given resentfully, given to be seen, left in the account "until we know where it should go" | Law 6, Law 7 |

### What is automated and what is not

| Step | Who does it |
| --- | --- |
| Set apart the sweep rate of each deposit | Mercury auto-transfer rule — automatic |
| Record receipts, set-asides and gifts in the ledger | `ledger/mercury_sync.py`, read-only — run weekly, or on a schedule |
| Work out tithe due on net profit, top-up or credit | `/tithe close-month` — monthly, with net profit from the books |
| Move a top-up into the Tithe account | C.J., in Mercury |
| Choose each recipient | C.J., by lead. This is not automated: a lead cannot be |
| Send each gift | C.J., in Mercury. Can later be queued by API for approval in the app |
| Record the lead on each gift | `/tithe lead` |

### What needs a professional

Tithing from a company is a financial and tax decision as well as a spiritual one. Before this goes live, an accountant should confirm: whether gifts are made by the company or by C.J. personally from drawings; how they are treated for tax (in most places only gifts to registered charities attract relief; gifts to individuals do not); and which net profit figure to use each month (cash or accrual, before or after tax). The laws say *give*; they do not say how to book it.

---

## What "aligned" means, in one line

A plan is aligned when its Gate is all pass, every functional part has its law action written beside it, no top-up is owed, nothing sits in the Tithe account past its window, and the weekly review is being kept.
