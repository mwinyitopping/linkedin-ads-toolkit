---
name: linkedin-video-ctv
description: "Plan LinkedIn video ads, Connected TV, BrandLink and Audience Network: which one fits, scripts and storyboards, sizes, view metrics that mislead, budgets and brand lift. Use for LinkedIn video ads, CTV or streaming TV for B2B, video scripts, cost per view or brand awareness on LinkedIn."
---

# LinkedIn Video and Connected TV

Settle what the video has to change in the viewer, then buy it in the place where that can happen and be measured.

Scripts need Python 3.9 or newer and nothing else. `SKILL` means the folder this file is in. Run them from the folder with the user's files. If Python is not available, say so and do not guess the statistics.

If `about-business.md` is in the folder, the attachments or the project, read it first and do not ask for what it answers. What the user says or exports now wins over it: point out differences. Flag any figure you use from it that is undated, over 90 days old or for a past month. No file is fine.

## Pick the place

| Place | Use it when | Watch for |
|-|-|-|
| Feed video | The default. The point can be made in under 30 seconds | Most people watch without sound |
| Audience Network | Extra reach once the feed works | Cheap views on other apps. Read On and Off Network apart |
| BrandLink, before publisher and creator videos | The setting adds trust | Available only to some accounts |
| Connected TV | A large US or Canadian audience, awareness goal, and money left after demand is covered | Nobody clicks a television. Awareness objective only, English only |

If the budget is small, or leads are needed this quarter, say no to Connected TV and say what would have to be true.

## Get the numbers

```
python3 SKILL/scripts/budget.py plan --monthly 15000 --cost-per-result 0.12 --ad-sets 1 --cpm 50 --audience 90000
```

## Read video numbers with care

- **A LinkedIn view is 2 seconds** with half the video on screen, or a click. It is not attention. Use completions and average watch time.
- **Cheap views usually mean a cheap place.** Before praising a cost per view, split by On and Off Network and by length.
- Completion rate falls with length, so compare it only between videos of similar length. Skipping to the end also counts.
- Views do not lead to pipeline by themselves. Retarget people who watched most of it, if there are enough of them.
- A brand lift study needs at least 45,000 USD for each question. Below that, use a holdout of target accounts, or watch branded search and say it is only a hint.

## Write the video

- **0 to 2 seconds**: the problem or the claim, on screen in words. No logo animation.
- **By 5 seconds**: who it is from.
- **Middle**: show one thing. The product working, a person who did it, or the number and where it came from.
- **End**: one action.
- Write it as a table: time, picture, words on screen, voice. It must work with the sound off. Not on television, where sound is on and the screen is far away: fewer words, larger, and say the name aloud.
- Shoot once and cut for each place: vertical or 4:5 for phones, 16:9 for television. `references/ad-specs.md` has the sizes.

## Shape of a good answer

The place and why, the script table, the budget with reach and frequency, then the two numbers you will judge by and the date.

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
