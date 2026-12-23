---
name: linkedin-messaging-ads
description: "Plan and write LinkedIn conversation ads and message ads: when an inbox ad makes sense, sender, message, button paths, offers, EU consent limits, and reading sends, opens and clicks. Use for LinkedIn conversation ads, message ads, sponsored InMail or sponsored messaging."
---

# LinkedIn Messaging Ads

A message in someone's inbox is an interruption. It works when the offer is worth it and the sender makes sense. You pay for the send, not the reply, so the list has to be right.

Scripts need Python 3.9 or newer and nothing else. `SKILL` means the folder this file is in. Run them from the folder with the user's files. If Python is not available, say so and do not guess the statistics.

If `about-business.md` is in the folder, the attachments or the project, read it first and do not ask for what it answers. What the user says or exports now wins over it: point out differences. Flag any figure you use from it that is undated, over 90 days old or for a past month. No file is fine.

## Decide if it fits

- **Good**: a personal invitation, an event with few seats, an offer to a warm list or named accounts.
- **Poor**: a cold demo request to a broad audience, or a download anyone could get in the feed.
- **Cost check**: cost of one send / share who become qualified. If they have no numbers, run a small batch before the full list. Compare it with their feed ads on cost per qualified lead.
- In the EU only members who agreed to inbox ads can get them. Expect a smaller audience, and do not plan a EU launch on this format alone.
- Plan conversation ads. LinkedIn's own pages disagree on whether message ads are still offered.
- LinkedIn limits how often one person gets these ads. The number is not confirmed in the facts file, so do not state one.

## Write

- **Sender**: a real person whose job makes sense to the reader, with a complete profile. They have to approve it, and people will look at their page.
- **First line** says why them. Not "I hope you are well", and no pretending to have read their profile.
- **Short.** Under about 500 characters before the buttons. One reason, one offer.
- **Buttons are answers a person would give.** Two or three. One yes, one "tell me more" that gives something useful straight away, and one honest way out. LinkedIn adds its own "Not Interested" button.
- **Each path ends somewhere**: a form, a page, or a useful answer. Two steps at most.
- Do not make it look like a private note. It is an ad, and trust goes when they notice.
- No fake scarcity, and no reward for a meeting without checking the rules of the reader's employer. Public sector and health staff often cannot accept gifts.

Check lengths:

```
python3 SKILL/scripts/check_ads.py messages.csv
```

## Read the results

Opens are weak evidence, because opening is how people clear an inbox. LinkedIn reports no CPM or CPC for these ads, so do not ask for them. Read clicks for each button, then qualified leads for each send. Many clicks and no leads means the offer after the click is wrong. Compare against the same offer in the feed.

## Shape of a good answer

The full message tree, ready to paste: sender, opening message, each button, and what follows. Then the audience, the batch size for a first test, and the number that decides whether to send more.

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
