---
name: linkedin-ads-audit
description: "Audit a LinkedIn Ads account from exports: tracking, wasted spend, ad sets over their cost limit, lead quality from the CRM, audience, Audience Network, structure and creative, with fixes in order. Use to review or diagnose a LinkedIn Ads account, rising cost per lead, or poor results."
---

# LinkedIn Ads Audit

Find the few things that cost the most, prove them with the account's own numbers, and put the fixes in order. A list of 30 small faults is not an audit.

Scripts need Python 3.9 or newer and nothing else. `SKILL` means the folder this file is in. Run them from the folder with the user's files. If Python is not available, say so and do not guess the statistics.

If `about-business.md` is in the folder, the attachments or the project, read it first and do not ask for what it answers. What the user says or exports now wins over it: point out differences. Flag any figure you use from it that is undated, over 90 days old or for a past month. No file is fine.

## Get the numbers

```
python3 SKILL/scripts/export.py export.csv --columns
python3 SKILL/scripts/audit.py export.csv --max-cost 250
python3 SKILL/scripts/audit.py export.csv --max-cost 900 --crm crm.csv
```

`--max-cost` is what a result is worth. If they have no limit, work it out:

```
python3 SKILL/scripts/budget.py limit --deal 12000 --margin 0.75 --close-rate 0.06 --keep 0.5
```

`crm.csv` has `ad_set,leads,qualified`. With it, judge on qualified leads. Build it from their CRM file if it has a source or UTM column.

## Look in this order

1. **Can the numbers be trusted?** A jump on one date, views counted as conversions, the same lead counted in several ad sets, or leads and conversions added together. If tracking is broken, stop there and say what cannot be known.
2. **Does money become customers?** Cheap leads that sales rejects are the usual hidden loss. The cheapest ad set by lead is often the most expensive by qualified lead.
3. **Where does the money go?** Spend over the limit even at the best reading. Then spend that cannot be judged: many small ad sets.
4. **Who saw it?** Function, seniority and company size by spend. Audience Network share. Expansion on. Customers not excluded.
5. **What did they see?** Offer against stage. Ads whose own results have fallen for weeks.
6. **Settings**: objective against goal, bid strategy, budgets, names.

## Think it through

- **Compare like with like.** Retargeting always looks better than prospecting. That does not make it the place for more money: it runs out, and many of those people were coming anyway.
- **When an average moves, check the mix.** Cost per lead can rise because money moved to a dearer ad set while every ad set stayed the same.
- **Few results prove little.** Say "cannot tell yet" and what it would take to know. Do not pause an ad set for bad luck.
- **Count waste once.** Money lost to a bad audience and to its bad ad is the same money.
- **Money saved is not money earned.** Say where it goes, and whether that place has room.
- Awareness ad sets are not failed lead ad sets. Judge them on reach in the right audience and cost for it.

## Shape of a good answer

Open with the verdict and the amount at stake. Then at most five findings: what, proof, what to do, what it is worth. Then a decision for each ad set: keep, fix, stop or wait. Then this week, this month, and what you could not check.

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
