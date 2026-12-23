---
name: linkedin-event-ads
description: "Fill webinars and events with LinkedIn Event Ads: registrations that attend, timeline, budget by week, before and after ads, follow up and cost per attendee or opportunity. Use for promoting a webinar, conference, LinkedIn Live or event registrations with LinkedIn ads."
---

# LinkedIn Event Ads

A registration is not an attendee, and an attendee is not a buyer. Plan back from the people sales wants to talk to.

Scripts need Python 3.9 or newer and nothing else. `SKILL` means the folder this file is in. Run them from the folder with the user's files. If Python is not available, say so and do not guess the statistics.

If `about-business.md` is in the folder, the attachments or the project, read it first and do not ask for what it answers. What the user says or exports now wins over it: point out differences. Flag any figure you use from it that is undated, over 90 days old or for a past month. No file is fine.

## Work it backwards

Meetings wanted / share of attendees who take one / share of registrants who show up = registrations needed. Use their own past events. Without any, state your assumption in plain sight and show a low and a high case. If you show what a better audience would bring, remember that it usually costs more for each registration, and that the email list does not change.

```
python3 SKILL/scripts/budget.py plan --monthly 5000 --cost-per-result 60 --ad-sets 2 --cpm 45 --audience 40000
```

`--monthly` is the money for the whole promotion here.

## Think it through

- **The topic decides more than the ads.** If the title could be anyone's, rewrite it first: who it is for and what they will be able to do.
- **Start with free seats.** Customers, the email list, speakers' own posts and sales invitations. Ads fill the rest. Count them apart, or ads get credit for people who were coming anyway.
- **Choose where people register.** A LinkedIn event page is one tap and keeps the audience on LinkedIn. A lead form or your own page gives contact details for follow up. In 2026 LinkedIn added Event Ads for events held elsewhere, and a lead objective for them. If the account does not show these, use image ads to your page.
- **Timing**: about 3 to 4 weeks for a webinar, longer for travel. Spend more in the last 10 days, when people can see their calendar. Those who register early forget, so they need reminders.
- **Ads by phase**: the problem first, then speakers and agenda, then "this Thursday". Exclude people who registered.
- **Afterwards is half the value.** People who registered and did not come get the recording. Attendees get a next step from a named person within a day or two. Cut the talk into short clips for the audience that did not register.
- Registrants also include competitors, students and partners. Judge by registrants who fit.
- Set the stop rule before launch: if cost per fitting registrant is over the limit by a given day, move the money.

## Shape of a good answer

Open with whether the target is reachable for this budget, how many will come on current numbers, and what they are worth against the cost. Give every missing registration a source and a number. Then the calendar: week, audience, ad, spend. Then the ad copy if they asked. Check it:

```
python3 SKILL/scripts/check_ads.py ads.csv
```

Then the invitation for the email list and speakers, follow up by group with the messages written, who does each thing by which date, and a short note for whoever set the target. Report cost per attendee and per meeting.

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
python3 SKILL/scripts/growth_log.py add --kind move --area "LinkedIn Ads" --change "..." --metric "..." --baseline "..." --target "..." --stop-rule "..." --decision-date 2027-02-15 --owner "..." --risk 3 --evidence 2
```

`references/evidence-and-risk.md` explains the two scales. You recommend, and a person approves. Nothing here changes a live account, and no budget moves without their yes.
