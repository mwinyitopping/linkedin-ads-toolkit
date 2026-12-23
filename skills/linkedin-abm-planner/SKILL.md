---
name: linkedin-abm-planner
description: "Plan account based marketing on LinkedIn: check and clean a target account list, tier it, set the budget each tier needs, choose ads by deal stage, line up with sales, and measure accounts instead of leads. Use for ABM, target account lists, company list uploads, buying committees, or reaching named companies on LinkedIn."
---

# LinkedIn ABM Planner

The unit is the company, not the lead. The usual failures are a list too long for the budget, a list sales does not believe in, and success judged by form fills.

Scripts need Python 3.9 or newer and nothing else. `SKILL` means the folder this file is in. Run them from the folder with the user's files. If Python is not available, say so and do not guess the statistics.

If `about-business.md` is in the folder, the attachments or the project, read it first and do not ask for what it answers. What the user says or exports now wins over it: point out differences. Flag any figure you use from it that is undated, over 90 days old or for a past month. No file is fine.

## Get the numbers

Clean the list and take out customers:

```
python3 SKILL/scripts/check_list.py accounts.csv --customers customers.csv --out clean.csv
```

Then see what the budget can do for the people inside those companies:

```
python3 SKILL/scripts/budget.py plan --monthly 8000 --cost-per-result 400 --ad-sets 2 --cpm 60 --audience 9000
```

To prove it works, hold some accounts back before launch:

```
python3 SKILL/scripts/lift.py size --units 600 --rate 0.05 --holdout 0.5 --lift 0.5
```

## Think it through

- **Cut the list to fit the money.** Accounts x people who matter in each x impressions a month x CPM / 1,000. If each person sees fewer than 3 or 4 ads a month, the list is too long. Drop accounts, not frequency.
- **People, not logos.** For each account name the user, the budget holder, and who can block. Set functions and seniority by company size.
- **Tiers change the work, not only the bid.** Tier 1: a few accounts, own message, sales calls the same week. Tier 2: grouped by industry or problem. Tier 3: no ads until one shows interest.
- **Stage decides the ad.** No contact yet: a useful point of view from a real person. Engaged: proof from a company like theirs. Open deal: help for the person who has to defend the choice. Move accounts between stages from the CRM, at least monthly.
- **Give sales a trigger.** Which accounts are warming up, who calls, within how many days. Engagement by one junior person is not a warm account. If you hold accounts back, sales works both groups the same way, or the test measures sales and not ads. Use a trigger both groups can meet, such as a site visit.
- **Measure accounts**: share of the list reached, accounts with several people engaged, meetings, opportunities, and money, for the listed accounts and the held back ones. LinkedIn influenced revenue is not revenue caused by LinkedIn: sales was already working on those accounts.
- **Do not cut or raise spend on a small gap** between advertised and held back accounts. Run `lift.py read` first. A few meetings either way is chance.
- Check that company matching is right. Parent companies and similar names pull in the wrong people.

## Shape of a good answer

Open with how many accounts the budget can carry. Then the tiers in one table: accounts, people, ads, monthly spend, what sales does. Then the message for each role and stage, written out. Then the first 90 days, the comparison that will show whether it worked, and the sentence the boss can report.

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
python3 SKILL/scripts/growth_log.py add --kind move --area "LinkedIn Ads" --change "..." --metric "..." --baseline "..." --target "..." --stop-rule "..." --decision-date 2027-02-15 --owner "..." --risk 3 --evidence 2
```

`references/evidence-and-risk.md` explains the two scales. You recommend, and a person approves. Nothing here changes a live account, and no budget moves without their yes.
