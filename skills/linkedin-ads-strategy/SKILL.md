---
name: linkedin-ads-strategy
description: "Plan LinkedIn Ads for a business and a budget: whether LinkedIn fits at all, the most a lead can cost, objective, audience, format, offer, and how many ad sets the money can support. For B2B, and for the few B2C cases where it works. Use for a LinkedIn Ads plan, a budget request, choosing an objective, or whether to advertise on LinkedIn."
---

# LinkedIn Ads Strategy

Answer in this order: should they be on LinkedIn, what can they pay, what will the money buy, and only then what to build. Most LinkedIn plans fail because the budget was cut into too many pieces, or because cheap leads were never checked with sales.

Scripts need Python 3.9 or newer and nothing else. `SKILL` means the folder this file is in. Run them from the folder with the user's files. If Python is not available, say so and do not guess the statistics.

If `about-business.md` is in the folder, the attachments or the project, read it first and do not ask for what it answers. What the user says or exports now wins over it: point out differences. Flag any figure you use from it that is undated, over 90 days old or for a past month. No file is fine.

## Get the numbers

```
python3 SKILL/scripts/budget.py limit --deal 12000 --margin 0.75 --close-rate 0.06 --keep 0.5
python3 SKILL/scripts/budget.py plan --monthly 6000 --cost-per-result 180 --ad-sets 2 --cpm 45 --audience 60000
```

- `--deal` is the money they can wait for. If cash is tight, that is the first year or less.
- `--close-rate` is for leads **from ads**. Referrals close better and flatter the number.
- The cost per lead and CPM come from their account or from LinkedIn's forecast in Campaign Manager. With neither, plan a small first month to find out. Do not borrow an average from the web.

## Think it through

- **Fit first.** Read `references/b2b-b2c.md`. If it is a poor fit, say so in the first line and say where the money would do better.
- **Work back from the deal.** Budget, leads, qualified leads, customers, money. If the best case is less than one customer a quarter, the plan needs a bigger deal, a warmer audience, or no ads.
- **Few ad sets.** Each needs enough results to be judged. With a small budget, one audience and one offer beats a full funnel. An awareness layer comes after the lead layer pays, or when the audience is small and the deal large.
- **The objective follows the next step.** A lead form for a quick ask from a phone. Website conversions when the page does the selling and tracking works. Awareness or engagement when the goal is to be known by a small list. An ad set does what it is told: ask for clicks and it finds clickers.
- **Check the audience against the money.** Under one impression a month for each person means nobody will remember the ad.
- **Warm first.** Site visitors, open deals and named accounts come before cold job titles, if they are large enough to run.
- **Sales has to follow up.** Ask who calls, and how fast. A lead nobody calls is worth nothing at any price.
- **Turn off what they did not choose**: the Audience Network and audience expansion, until there is a reason to test them.

## Shape of a good plan

Open with the verdict and the limit. Then one table: ad set, audience, objective, format, offer, daily budget. Use names from the shared format `Type | Mode | Segment | Market`. Then the first 90 days: what must be true by which date to go on, change, or stop. Lead quality can be read in 4 to 8 weeks. Revenue takes a full sales cycle.

## Write the answer

You already know marketing. The script is here so the numbers are right, and the facts file so LinkedIn's rules are. Use both, then think past them.

- **Deliver the thing they asked for, ready to use.** One plan, one number per setting.
- **Give each claim in the request a verdict**, including what a boss, an agency or LinkedIn's own report got wrong.
- Raise a problem they did not ask about only if it changes the plan.
- If an input is missing, take the natural reading, and say in one line what changes if it is wrong.
- Say what the data cannot show, in one short list near the end.
- Leave out script names, checks that passed, and rules that do not affect them.
- State a LinkedIn rule only if it is in `references/linkedin-facts.md` or `references/ad-specs.md`. Otherwise say it needs checking. Never invent a benchmark.
- 400 to 700 words is usual, not counting copy you wrote for them.

## Log it

If they decide something, offer in one line to log it. The log is shared with the other toolkits:

```
python3 SKILL/scripts/growth_log.py add --kind budget --area "LinkedIn Ads" --change "..." --metric "..." --baseline "..." --target "..." --stop-rule "..." --decision-date 2027-02-15 --owner "..." --risk 3 --evidence 2
```

`references/evidence-and-risk.md` explains the two scales. You recommend, and a person approves. Nothing here changes a live account, and no budget moves without their yes.
