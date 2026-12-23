---
name: linkedin-ad-copy
description: "Write LinkedIn ads: single image, video, carousel, document, text, spotlight and follower ads, with angles, intro text, headlines, creative briefs and length checks. Also rewrites weak ads and plans creative tests the budget can support. Use for LinkedIn ad copy, sponsored content, creative ideas or ad fatigue."
---

# LinkedIn Ad Copy

Write ads someone would stop for at work. The reader did not ask for this, and sees the first line, the image, and little else.

Scripts need Python 3.9 or newer and nothing else. `SKILL` means the folder this file is in. Run them from the folder with the user's files. If Python is not available, say so and do not guess the statistics.

If `about-business.md` is in the folder, the attachments or the project, read it first and do not ask for what it answers. What the user says or exports now wins over it: point out differences. Flag any figure you use from it that is undated, over 90 days old or for a past month. No file is fine.

## Before writing

Find the one thing this reader is stuck on, what the offer does about it, and the proof. If you have no proof, write without a number. Never invent a customer, a quote or a result.

## Write

- **First line does the work.** It has to make sense alone, before "see more". Name the problem or the fact. Not the company, not a question anyone could say no to.
- **Say who it is for** in words that job uses. Do not write "Attention CFOs".
- **One idea in each ad.** Give different reasons to care, not three wordings of one reason. Good starting angles: what it costs to do nothing, how the work gets done, proof from a similar company, a mistake to avoid, what the thing looks like.
- **The offer must match how well they know you.** A cold reader gives a minute, not a demo. Say what they get and how long it takes, in the intro or headline. The description is only needed on the Audience Network, so nothing important goes there.
- **The image carries a point.** A real screen, a number, a page of the report, a face with a name. Describe it so a designer can make it. No stock handshakes.
- **Read it aloud.** Cut "unlock", "empower", "seamless", "in today's world", rows of emoji, and one line paragraphs for effect.
- **Claims keep their limits.** One customer's result is that customer's result.
- Video: the point in the first two seconds, with captions, and brand early. Document: a useful first page, and the ask on the last. Carousel: each card stands alone.

## Check lengths

Put the copy in a file with the columns `format,field,text`, then:

```
python3 SKILL/scripts/check_ads.py ads.csv --words
```

`references/ad-specs.md` has every size and limit. Fix what is too long before you show it.

## Testing

Ads can only be told apart by results, and small budgets buy few. With under about 50 leads a month, test two very different angles, not five headlines. Judge on cost per qualified lead when there are enough, and on click rate only as an early hint: a joke can win clicks and lose buyers. Replace an ad when its own results fade over several weeks, not on a calendar.

## Shape of a good answer

The ads first, each with its angle, intro, headline, button and image idea. Then which one to start with and why, what needs proof or sign-off, and one line on how to judge them.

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
