---
name: linkedin-pacing
description: "Check whether LinkedIn Ads spend will land on the monthly budget, forecast month end by ad set, and set new daily budgets. Turns Campaign Manager exports into the spend file shared with Google and Meta. Use for LinkedIn budget pacing, overspend, underspend, or combining LinkedIn spend with other channels."
---

# LinkedIn Pacing

Will it land, and what should be typed in today? Then ask whether the money belongs there at all.

Scripts need Python 3.9 or newer and nothing else. `SKILL` means the folder this file is in. Run them from the folder with the user's files. If Python is not available, say so and do not guess the statistics.

If `about-business.md` is in the folder, the attachments or the project, read it first and do not ask for what it answers. What the user says or exports now wins over it: point out differences. Flag any figure you use from it that is undated, over 90 days old or for a past month. No file is fine.

## Get the numbers

1. Turn the export into a spend file. See what was recognized first:

```
python3 SKILL/scripts/export.py export.csv --columns
python3 SKILL/scripts/export.py export.csv --count leads --out spend.csv
```

2. Write `plan.csv` from the budgets they gave: `ad_set,budget,daily,locked`. `daily` is the setting now, if known. `locked` is yes for an ad set in a running test.

3. Run it:

```
python3 SKILL/scripts/pace.py spend.csv plan.csv --start 2027-03-01 --end 2027-03-31
```

Add `--partial-today` if the last day in the file was still running when it was exported.

4. If there are results and a limit, see which ad sets deserve the money:

```
python3 SKILL/scripts/audit.py export.csv --max-cost 250
```

## Think it through

- **Which level is it?** Older files say campaign group and campaign, newer ones campaign and ad set. The tool sorts this out, and says so when it cannot. Budgets given for a campaign cover all of its ad sets: add them up before comparing.
- **Weekdays matter.** B2B traffic drops at weekends. A straight line through the month misleads when the weeks do not match.
- **Weekend money that is not spent does not come back.** The tool sets a number high enough on weekdays to make up for it. Give that one number, and do not ask for weekend changes by hand.
- **Under budget is fine** if the next lead would cost more than it is worth. Never spend up to a budget for its own sake. Say how much stays unspent.
- **It cannot spend what it cannot win.** If an ad set uses far less than its daily budget, a higher budget does nothing. Move the money or fix the audience, bid or ad.
- **Catching up in a few days** pushes one audience hard. If the daily figure is more than about double, plan to miss the budget instead.
- **Over budget**: first cut what is over its cost limit. Then lower the rest.
- Leave a running test alone.
- Leads arrive late in the CRM. Do not judge the last week on qualified leads.

## Shape of a good answer

Open with where each ad set lands if nothing changes, next to its budget. Then a line the manager can be sent, and the one change that matters. If a budget cannot be met without a choice, such as breaking a test or accepting an overspend, lay out the options and pick one. Then one table: ad set, spent, forecast, budget, set daily to. Then the spend each should show at the next check, with its date.

To combine with Google or Meta, run their exports through the same file with `--append`. The columns are shared with the other toolkits.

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
