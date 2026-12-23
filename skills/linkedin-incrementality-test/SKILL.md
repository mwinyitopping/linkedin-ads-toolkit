---
name: linkedin-incrementality-test
description: "Plan and read tests that show whether LinkedIn ads cause extra pipeline: holdouts of target accounts, regional tests, LinkedIn conversion lift, brand lift and A/B tests. Checks whether a test can find an answer before money is spent. Use for LinkedIn incrementality, lift tests, influenced pipeline claims or proving LinkedIn ROI."
---

# LinkedIn Incrementality Test

"Influenced" means someone at the company saw an ad. It does not mean the ad did anything. The way to find out is to keep ads from some of them, chosen at random, and compare.

Scripts need Python 3.9 or newer and nothing else. `SKILL` means the folder this file is in. Run them from the folder with the user's files. If Python is not available, say so and do not guess the statistics.

If `about-business.md` is in the folder, the attachments or the project, read it first and do not ask for what it answers. What the user says or exports now wins over it: point out differences. Flag any figure you use from it that is undated, over 90 days old or for a past month. No file is fine.

## Get the numbers

Before launch, check that the test can answer the question:

```
python3 SKILL/scripts/lift.py size --units 1200 --rate 0.04 --holdout 0.5 --lift 0.4
```

A unit is whatever is assigned at random. For a target account list it is the company. `--rate` is the share that would become an opportunity in the test period without ads.

Afterwards, count every assigned unit, including those that never saw an ad:

```
python3 SKILL/scripts/lift.py read --test 600 41 --held 600 27 --spend 24000 --value 9000
```

## Choose the test

| Question | Test | Needs |
|-|-|-|
| Do ads bring extra pipeline from our target accounts? | Random holdout of accounts, excluded by company list | A list, a CRM, and patience for a sales cycle |
| Do ads bring extra leads or sales overall? | LinkedIn conversion lift, if the account has it | Volume. Ask LinkedIn for the minimum, because it is not published on the pages checked |
| No list and no lift tool? | Regions with and without ads | Several similar regions each side. Weak in small countries |
| Do people know or prefer us more? | Brand lift | At least 45,000 USD for each question |
| Which ad or audience is better? | LinkedIn A/B test | It compares two ads. It does not show whether either adds anything |

## Think it through

- **Comparing accounts that saw ads with those that did not is not a test.** Active companies see more ads and buy more. The same goes for "influenced" deals that are bigger or faster.
- **Random, before launch, in writing.** If sales picks the held back accounts, they will pick the hopeless ones. Shuffle within size or tier.
- **If the test cannot find a likely effect, say so.** Then offer what helps: hold back half, use an earlier stage such as meetings, run longer, or use bigger differences in spend. Never run a test because it looks scientific.
- **Sales treats both groups the same.** Other channels too.
- **Set the end date and the rule first.** Do not stop when it looks good.
- **"Not clear" is not "no effect".** Give the range. If the whole range is below break-even, that is an answer.
- Some leakage is normal: people change jobs, and holding companies have several names. It makes the effect look smaller.
- Before and after is weak on its own. Seasons, prices and sales hires move too.

## Shape of a good answer

If planning: the question, groups, size, length, number to compare, rule for each outcome, and the chance it gives a clear answer. If reading: extra results with the range, cost for each extra result, the decision, and what it does not prove.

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
python3 SKILL/scripts/growth_log.py add --kind test --area "LinkedIn Ads" --change "..." --metric "..." --baseline "..." --target "..." --stop-rule "..." --decision-date 2027-02-15 --owner "..." --risk 3 --evidence 2
```

`references/evidence-and-risk.md` explains the two scales. You recommend, and a person approves. Nothing here changes a live account, and no budget moves without their yes.
