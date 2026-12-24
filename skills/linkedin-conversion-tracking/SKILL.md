---
name: linkedin-conversion-tracking
description: "Set up or fix LinkedIn conversion tracking: Insight Tag, Conversions API, lead forms, CRM stages, qualified leads optimization, attribution windows, double counting, and why LinkedIn's numbers do not match the CRM or analytics. Use for LinkedIn conversions, MQL or SQL signals, Revenue Attribution Report, tracking audits, or connecting HubSpot, Typeform, Calendly, Contact Form 7, WPForms or Marketo."
---

# LinkedIn Conversion Tracking

Decide what counts, prove it is counted once, then let LinkedIn learn from it. A LinkedIn number that is higher than the CRM is normal. The job is to explain the gap, not to force a match.

If Python cannot run here, say so, and do not make up what the script would print.

If `about-business.md` is in the folder, the attachments or the project, read it first and do not ask for what it answers. What the user says or exports now wins over it: point out differences. Flag any figure you use from it that is undated, over 90 days old or for a past month. No file is fine.

## Read first

`references/linkedin-facts.md`, section 7, has the windows, limits and dates. Do not answer those from memory, because several changed in 2026.

## Think it through

**When numbers disagree**, go through the causes in this order and size each one:

1. **Different things are counted.** Form submits against accepted leads, or every conversion rule added up.
2. **Views.** LinkedIn counts people who saw an ad and converted within 7 days by default, without a click. Compare click conversions alone.
3. **Several ad sets claim the same person.** Last touch for each ad set counts one conversion in each. Compare the account total with the sum.
4. **Counted twice.** The tag and the server both send it, without the same event ID.
5. **Dates.** One report uses the day of the ad, the other the day of the lead. Recent days are incomplete.
6. **The CRM lost it.** Consent, missing tags on links, or a second visit from another device.

If the change happened on one date, look for what changed that day before anything else.

**When setting up:**

- Name one main conversion. It should be the latest stage that happens often enough and soon enough to learn from. Keep later stages for reporting.
- For a long cycle, send qualified leads back with the lead's own ID or hashed email plus the click ID. They must arrive within 30 days of the lead for LinkedIn to optimize on them.
- Do not change the window to make results look better. Set it to how long people take to act, then leave it.
- **Form or booking tool** (HubSpot, Typeform, Calendly, Contact Form 7, WPForms, Marketo Engage or another): give the steps for their tool from `references/form-tools.md`, with the links, one method per form, and the one submission check at the end of that file. Do not write tracking code for a tool that has a built-in connection.
- Lead forms do not fire the website tag. They are a separate count.
- Put UTM tags on every ad, with the ad set name, so analytics and the CRM can tell ads apart. To follow one idea across channels, add a campaign ID as `references/campaign-id.md` describes.
- Consent comes first in the EU and UK. Ask what the consent banner does before the tag loads.
- Test with one real submission: seen by the tag, by LinkedIn, and by the CRM, once each. Allow up to 72 hours.

**Optimizing on qualified leads** needs volume. If they send fewer than about five in two weeks, use all leads and check quality by hand.

## Shape of a good answer

For a mismatch: a table from LinkedIn's number down to the CRM's number, with the size of each cause and how sure you are. A range needs its level, such as 80%. For a setup: event, where it fires, value, window, used for bidding or not, and how to test it.

## Write the answer

You already know marketing. The script is here so the numbers are right, and the facts file so LinkedIn's rules are. Use both, then think past them.

- **Deliver the thing they asked for, ready to use.** One plan, one number per setting.
- **Give each claim in the request a verdict**, including what a boss, an agency or LinkedIn's own report got wrong.
- Raise a problem they did not ask about only if it changes the plan.
- If an input is missing, take the natural reading, and say in one line what changes if it is wrong.
- Say what the data cannot show, in one short list near the end.
- Leave out script names, checks that passed, and rules that do not affect them.
- State a LinkedIn rule only if it is in `references/linkedin-facts.md` or `references/form-tools.md`. Otherwise say it needs checking. Never invent a benchmark.
- 400 to 700 words is usual, not counting copy you wrote for them.

## Log it

If they decide something, offer in one line to log it. The log is shared with the other toolkits:

```
python3 SKILL/scripts/growth_log.py add --kind move --area "LinkedIn Ads" --change "..." --metric "..." --baseline "..." --target "..." --stop-rule "..." --decision-date 2027-02-15 --owner "..." --risk 3 --evidence 2
```

`references/evidence-and-risk.md` explains the two scales. You recommend, and a person approves. Nothing here changes a live account, and no budget moves without their yes.
