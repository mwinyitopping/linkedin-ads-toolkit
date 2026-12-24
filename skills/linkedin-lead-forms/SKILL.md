---
name: linkedin-lead-forms
description: "Build or fix LinkedIn Lead Gen Forms: which fields to ask, qualifying questions, offer text, thank you message, privacy link, follow up, and whether to use a form or a landing page. Diagnoses cheap leads that sales rejects. Use for LinkedIn lead gen forms, low quality leads, form completion or lead follow up."
---

# LinkedIn Lead Forms

A form that fills itself in brings more leads and less intent. The number that matters is the cost of a lead sales accepts.

Scripts need Python 3.9 or newer and nothing else. `SKILL` means the folder this file is in. Run them from the folder with the user's files. If Python is not available, say so and do not guess the statistics.

If `about-business.md` is in the folder, the attachments or the project, read it first and do not ask for what it answers. What the user says or exports now wins over it: point out differences. Flag any figure you use from it that is undated, over 90 days old or for a past month. No file is fine.

## Get the numbers

Compare form and page, or two forms, on qualified leads:

```
python3 SKILL/scripts/audit.py export.csv --max-cost 600 --crm crm.csv
```

`crm.csv` has `ad_set,leads,qualified`. `--max-cost` is what one qualified lead is worth.

## Think it through

- **Find where leads are lost.** Wrong people: fix the audience. Right people, no interest: fix the offer. Interest, never reached: fix follow up. The form is only one of these. Ask sales for the reasons they rejected the last 20.
- **Every field must change what happens next.** If two answers get the same treatment, drop the field. LinkedIn suggests 3 to 4 fields.
- **Profile fields are easy to give and tell you who they are.** Job title, company and company size usually say more than a question would.
- **One question typed or picked by hand** filters people who tapped by accident. Ask about the need or the timing, with answers sales can act on. "What is your budget?" mostly loses people.
- **Work email**: LinkedIn often holds a personal address. Asking for a work email costs some leads and makes the rest easier to match with the CRM.
- **Match the promise.** The ad, the form headline and the thank you message should name the same thing. Say plainly if a salesperson will call.
- **Form or page?** A form for a simple ask. A page when people need to understand the product first, or when quality matters more than volume. If unsure, split the same ad and audience and compare on qualified leads.
- **Follow up fast.** Send leads to the CRM automatically. A daily download is a day lost. Name who calls, how soon, and what they say first: the thing the person asked for.
- Add hidden fields for the ad set and the offer, so the CRM knows where each lead came from. If they use campaign IDs such as `idea014`, add that ID too, with one form for each idea.
- Link the privacy policy and add a consent box where the law needs one. That part is for their legal team.

## Shape of a good answer

The form as it will be typed in: name, headline, detail, fields in order, question with answers, button, thank you text. Check lengths:

```
python3 SKILL/scripts/check_ads.py form.csv
```

Then the follow up in three lines, and how to tell in 4 weeks whether quality improved.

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
python3 SKILL/scripts/growth_log.py add --kind test --area "LinkedIn Ads" --change "..." --metric "..." --baseline "..." --target "..." --stop-rule "..." --decision-date 2027-02-15 --owner "..." --risk 3 --evidence 2
```

`references/evidence-and-risk.md` explains the two scales. You recommend, and a person approves. Nothing here changes a live account, and no budget moves without their yes.
