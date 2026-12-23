---
name: linkedin-audience-builder
description: "Build LinkedIn Ads audiences: job function and seniority or job titles, skills, company size and industry, website and engagement retargeting, contact and company lists, predictive audiences, exclusions, and why an audience is too small, too broad or bringing the wrong people. Use for LinkedIn targeting, audience size, demographics reports, or lookalikes on LinkedIn."
---

# LinkedIn Audience Builder

Targeting is what LinkedIn charges for. Get the exact include and exclude settings right, with the logic written out.

Scripts need Python 3.9 or newer and nothing else. `SKILL` means the folder this file is in. Run them from the folder with the user's files. If Python is not available, say so and do not guess the statistics.

If `about-business.md` is in the folder, the attachments or the project, read it first and do not ask for what it answers. What the user says or exports now wins over it: point out differences. Flag any figure you use from it that is undated, over 90 days old or for a past month. No file is fine.

## Get the numbers

Check the audience against the budget. Ask for the size shown in Campaign Manager:

```
python3 SKILL/scripts/budget.py plan --monthly 6000 --cost-per-result 180 --ad-sets 1 --cpm 45 --audience 60000
```

Check a list before upload:

```
python3 SKILL/scripts/check_list.py contacts.csv --customers customers.csv --out clean.csv
```

## Think it through

- **Two routes to the same person.** Function plus seniority is broad and misses few. Job titles are narrow and miss everyone with an unusual title. Start with function plus seniority, and use titles when the role is specific. Do not require both.
- **Write the logic.** Values inside one facet are OR. Facets joined together are AND, and every AND shrinks the audience. Exclusions beat inclusions.
- **Every AND needs a reason.** Location, one way to describe the job, one way to describe the company. LinkedIn also suggests two to three facets at most.
- **Exclude on purpose, from day one**: current customers, competitors, your own staff, students, and sales or business development when vendors reply. Look for the industry whose people share the job title but never buy, such as banks and accounting firms when you sell to finance teams. Check that no exclusion removes buyers: small firm owners are often listed under business development.
- **Seniority is not authority.** In a small company a manager decides. In a large one a director may only advise. Set it by company size.
- **Skills and groups are signals of interest.** Good for a niche that job titles cannot describe.
- **Size**: 300 matched members is the hard floor. The 50,000 figure is LinkedIn's suggestion for reach. A named list of 8,000 people can be right with a small budget and a large deal. Say which one you mean.
- **Retargeting needs traffic.** Name the pages, the time window and who to leave out, such as customers logging in. Then work out whether enough of the right people are left.
- **Predictive audiences** copy the seed. Seed with customers or qualified leads, not with all leads.
- **No lookalikes.** If they ask, say that LinkedIn has discontinued them, and offers predictive audiences.
- **Diagnose before you change.** If the wrong people come in, read the demographics report by function, seniority and company size, for spend and for leads. It is approximate. Then change one thing.
- Audience expansion lets LinkedIn go beyond your settings. Leave it off while you are learning who responds.
- Never target or exclude by age or gender for jobs, housing or credit. For anything else, ask why it is needed.

## Shape of a good answer

If they have results, open with the share of good leads by group. Show impressions a month for each person at this budget, for retargeting too. Then one block per ad set: include, AND, exclude, expected size, and why. Separate audiences only when the message or the bid would differ. Say what overlaps, and who is excluded from what. If a boss or an agency made the suggestion you are turning down, add the short reply to send them.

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
