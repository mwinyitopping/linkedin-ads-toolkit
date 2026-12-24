---
name: linkedin-campaign-naming
description: "Name LinkedIn campaigns, ad sets and ads so reports can read them and they line up with Google and Meta, and build a rename list for an existing account. Handles LinkedIn's change from campaign group and campaign to campaign and ad set. Use for LinkedIn naming conventions, UTM names, or messy account names."
---

# LinkedIn Campaign Naming

Give the finished names, not only the rules. This is a house format. LinkedIn requires none.

Scripts need Python 3.9 or newer and nothing else. `SKILL` means the folder this file is in. Run them from the folder with the user's files. If Python is not available, say so and do not guess the statistics.

If `about-business.md` is in the folder, the attachments or the project, read it first and do not ask for what it answers. What the user says or exports now wins over it: point out differences. Flag any figure you use from it that is undated, over 90 days old or for a past month. No file is fine.

## The format

```
Ad set:    Type | Mode | Segment | Market
Campaign:  Mode | Segment | Market
Ad:        Angle | Version
Test:      Type | Mode | Segment | Market | TEST | Variable | YYYYMM
```

The ad set carries the full name because audience, place and spend are set there. **Segment** and **Market** use the same values as Google and Meta, so results can be compared across platforms.

If the same idea runs in several channels, give it one ID and put it last in the ad name: `SlowReports | v1 | idea014`. The other names stay as they are. `references/campaign-id.md` has the link, form and CRM steps. Offer it when they ask which idea brings customers, not every time.

| Part | Values |
|-|-|
| Type, the ad format | `Image`, `Video`, `Carousel`, `Document`, `Event`, `ThoughtLeader`, `Conversation`, `Message`, `Text`, `Spotlight`, `Follower`, `Job`, `CTV`, `Flexible` |
| Mode, the objective | `Awareness`, `Visits`, `Engagement`, `Views`, `LeadForm`, `Conversions`, `Applicants` |
| Segment | `Prospecting`, `Retargeting`, `ABM`, `Customers`, or a product. Add detail with a hyphen: `Prospecting-ITDirectors` |
| Market | `US`, `GB`, `Toronto`, `DACH`, `MultiMarket`. Country codes are ISO, so `GB` |

Check them, one name per line:

```
python3 SKILL/scripts/names.py names.txt
```

## Think it through

- **Find out which level their names are from.** What LinkedIn used to call a campaign is now an ad set, and a campaign group is now a campaign. Files and tools still mix them. State your reading before you rename anything.
- One name describes one thing. If an old ad set mixes two markets or formats, say it needs splitting. A name cannot fix it.
- Work the new name out from the settings, not from the old name. Old names lie. Mark what you could not tell from the information given.
- Leave out budgets, bids, dates, owners and agency names. They go stale.
- Before renaming, list what reads the names: UTM tags, dashboards, CRM rules, spreadsheets. If a UTM tag inserts the name, analytics will split at the rename date.
- Export the old names with their IDs first. Match on ID, never on name.
- If they already have a format people follow, extend it. Do not replace it.

## Shape of a good answer

One table: old name, new name, anything uncertain. Then the short list of what to update, and the few rules for new names.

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
