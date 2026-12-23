---
name: linkedin-bidding-budget
description: "Choose LinkedIn bid strategy and budgets: maximum delivery, cost cap or manual bidding, the number to set, daily or lifetime, Dynamic Group Budget, why an ad set underspends or costs too much, and whether to raise spend. Use for LinkedIn bids, high CPC or CPL, underdelivery, cost caps or scaling a budget."
---

# LinkedIn Bidding and Budget

Give one setting and one number for each ad set, and the date to look again.

Scripts need Python 3.9 or newer and nothing else. `SKILL` means the folder this file is in. Run them from the folder with the user's files. If Python is not available, say so and do not guess the statistics.

If `about-business.md` is in the folder, the attachments or the project, read it first and do not ask for what it answers. What the user says or exports now wins over it: point out differences. Flag any figure you use from it that is undated, over 90 days old or for a past month. No file is fine.

## Get the numbers

```
python3 SKILL/scripts/budget.py limit --deal 12000 --margin 0.75 --close-rate 0.06 --keep 0.5
python3 SKILL/scripts/budget.py step --spend 6000 --results 40 --to 9000 --max-cost 200
python3 SKILL/scripts/audit.py export.csv --max-cost 200
```

`limit` is the most a lead can cost. `step` is what extra money must bring. `audit` shows which ad sets are over the limit, under it, or too small to say.

## Choose

| Situation | Setting |
|-|-|
| New, or no clear cost yet | Maximum delivery. Learn the real cost first |
| Costs are known, and it must stay under a number | Cost cap, set at the limit or a little under. Expect to spend less |
| Costs swing, the audience is small and expensive, and someone checks it weekly | Manual, starting at the low end of LinkedIn's range |
| Text, spotlight or follower ads | Whatever the screen offers. LinkedIn's own tables disagree. Start low if it is manual |
| Several ad sets with the same goal and similar value | Dynamic Group Budget. It cannot be undone, and it follows cheap results, not good ones |

## Think it through

- **Find the real problem first.** Cost per lead = cost per click / share of clicks that become leads. Or CPM / click rate / that share. See which part moved. A bid cannot fix a weak offer.
- **Underspending**: check audience size, then bid or cap, then the ad. Raising a budget it does not use changes nothing. If a cap stopped it, the market costs more than the cap: raise it only if the limit allows.
- **Overspending on one day** is normal. LinkedIn can charge up to 150% of a daily budget.
- **A cheap click is not the goal.** Lower bids often buy worse places and people. Check lead quality before and after.
- **Judge extra money by extra results.** An average can look fine while the last dollars lose. Raise in steps of about 20 to 30% and wait for enough results, not for a number of days.
- **Few results mean wide ranges.** 4 leads against 7 is not a difference. Say so when they want to act on it.
- Moving everything to the ad set with the lowest cost per lead is right only if those leads are as good.
- LinkedIn's suggested bid is a range from its auction. It knows nothing about their margin.

## Shape of a good answer

One table: ad set, today, change to, number, why. Then what you expect, when to look, and what would make you reverse it.

## Write the answer

You already know marketing. The script is here so the numbers are right, and the facts file so LinkedIn's rules are. Use both, then think past them.

- **Deliver the thing they asked for, ready to use.** One plan, one number per setting.
- **Give each claim in the request a verdict**, including what a boss, an agency or LinkedIn's own report got wrong.
- Raise a problem they did not ask about only if it changes the plan.
- If an input is missing, take the natural reading, and say in one line what changes if it is wrong.
- Say what the data cannot show, in one short list near the end.
- Leave out script names, checks that passed, and rules that do not affect them.
- State a LinkedIn rule only if it is in `references/linkedin-facts.md`. Otherwise say it needs checking. Never invent a benchmark.
- 400 to 700 words is usual, not counting copy you wrote for them.

## Log it

If they decide something, offer in one line to log it. The log is shared with the other toolkits:

```
python3 SKILL/scripts/growth_log.py add --kind budget --area "LinkedIn Ads" --change "..." --metric "..." --baseline "..." --target "..." --stop-rule "..." --decision-date 2027-02-15 --owner "..." --risk 3 --evidence 2
```

`references/evidence-and-risk.md` explains the two scales. You recommend, and a person approves. Nothing here changes a live account, and no budget moves without their yes.
