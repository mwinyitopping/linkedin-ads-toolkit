# LinkedIn Ads facts, checked December 2026

Every line marked [LinkedIn] comes from a page LinkedIn publishes, linked beside it. Collected on 22 December 2026 and every line checked a second time against its page on 23 December 2026. Some pages were stored copies, so a very recent edit can be missing. If a decision depends on a line and today is more than 60 days after that date, open the link and check again.

Labels used in this toolkit:

- **[LinkedIn]**: stated on a LinkedIn page listed here. LinkedIn's developer documentation is hosted on Microsoft Learn.
- **[House]**: a working rule. Never present it as a LinkedIn rule.
- **[Check]**: commonly repeated, or on a help page that could not be read for this file. Say it is unconfirmed, or look it up in Campaign Manager.

**What could not be read.** LinkedIn's Help Center and its Advertising Policies page do not allow automated reading. Section 11 lists what to look up there yourself.

## 1. Names of the levels: read this before any report

| In Campaign Manager now | In the API, and in older screens and exports |
|-|-|
| Campaign | Campaign group |
| Ad set | Campaign |
| Ad | Creative or ad |

- The word "campaign" means two different levels, depending on where the file came from. LinkedIn's own setup guide uses "campaign" with "ad sets" inside, and also still says "campaign group" in one place. [Setup guide](https://business.linkedin.com/advertise/ads/best-practices/create-your-first-campaign), [API hierarchy, updated August 2025](https://learn.microsoft.com/en-us/linkedin/marketing/usecases/foundations/hierarchy)
- This toolkit uses the current words: campaign, ad set, ad.
- One objective per campaign, shared by its ad sets. Formats and bid types are chosen in the ad set. [Setup guide](https://business.linkedin.com/advertise/ads/best-practices/create-your-first-campaign)
- Limits per account: 5,000 ad sets in total and 1,000 active. Per campaign: 2,000 ad sets. Per ad set: 15 active and 85 inactive ads. [API hierarchy](https://learn.microsoft.com/en-us/linkedin/marketing/usecases/foundations/hierarchy)

## 2. Dated changes

| When | Change | What to do |
|-|-|-|
| 15 December 2026 | API calls that create EU-targeted ad sets without a political-ads declaration fail | Update any tool that creates ad sets. [API changes](https://learn.microsoft.com/en-us/linkedin/marketing/integrations/recent-changes) |
| 15 December 2026 | Publisher lists through the API must be marked as Audience Network or Connected TV. The migration period for older lists ended | Rebuild old lists if a tool reports an error. Same page |
| 15 January 2027 | API version 202601 stops working | Applies to scripts and connectors, not to Campaign Manager. Same page |

No other 2027 change to LinkedIn Ads was found on the pages read. Do not predict any.

New in 2025 and 2026, from [Product updates](https://business.linkedin.com/marketing-solutions/product-updates). LinkedIn dates these by quarter, and does not say which accounts have them:

- **By Q3 2025:** qualified leads optimization, conversion value optimization, conversion lift testing, Auto-Targeting from a product URL, appointment booking in lead forms through Calendly.
- **By Q4 2025:** Reserved Ads at the top of the feed, Flexible Ad Creation (up to 64 combinations), company lists from Companies Hub.
- **By Q1 2026:** Event Ads for events held off LinkedIn, lead generation objective for Event Ads, boosting from personal posts and Page posts.
- **By Q2 2026:** conversion lift at campaign level, AI drafts from a URL, Brand Kit, copy personalized by company, industry and job title.
- **By Q3 2026:** Thought Leader Ads can optimize for video views, BrandLink self-serve with no minimum spend, Creator Discovery, company-level reporting to revenue.

If a feature is missing from the account, plan without it.

## 3. Objectives and what each can optimize for

From the [objectives table, updated May 2026](https://learn.microsoft.com/en-us/linkedin/marketing/integrations/ads/account-structure/campaign-objectives) and the [bid type table, updated February 2026](https://learn.microsoft.com/en-us/linkedin/marketing/integrations/ads-reporting/ad-budget-pricing-type-combinations). The API can allow more than the screen shows, so the screen wins.

| Objective | Optimizes for | Formats named in the table |
|-|-|-|
| Brand awareness | Reach, impressions | Image, video, carousel, event, document, text, spotlight, follower, conversation |
| Website visits | Landing page clicks, impressions | Image, video, carousel, event, text, spotlight, message, conversation |
| Engagement | Engagement clicks, impressions, reach | Image, video, carousel, event, document, follower, conversation |
| Video views | Video views, impressions | Video |
| Lead generation | Leads, qualified leads, clicks, impressions | Image, video, carousel, document, message, conversation. Event was added in May 2026 |
| Website conversions | Conversions, landing page clicks, impressions | Image, video, carousel, text, spotlight, message, conversation |
| Job applicants | Clicks, impressions | Job, image, spotlight |

- Message and conversation ads are bought on sends. For text, spotlight and follower ads the tables disagree: one lists manual bids only, another also lists automatic ones. Use what the ad set screen offers. Same tables, and [API campaigns](https://learn.microsoft.com/en-us/linkedin/marketing/integrations/ads/account-structure/create-and-manage-campaigns).
- An ad set that optimizes for conversions needs a conversion attached before it can go live. [Objectives](https://learn.microsoft.com/en-us/linkedin/marketing/integrations/ads/account-structure/campaign-objectives)
- Thought Leader Ads: brand awareness, engagement or video views only. LinkedIn does not list lead generation or website conversions. You can sponsor posts by employees and by 1st or 2nd degree connections. For anyone further away, use Creator Marketplace or Creator Discovery. The author must approve. [Thought Leader Ads](https://business.linkedin.com/advertise/ads/sponsored-content/thought-leader-ads)

## 4. Budget and bidding

- Minimum daily budget: 10 USD for any format. With Dynamic Group Budget, 30 USD for the campaign. Minimum lifetime budget for a new, inactive one: 100 USD. After launch the lifetime minimum is 10 USD x scheduled days. LinkedIn adds that 10 USD a day produces data slowly. [Budget guide](https://business.linkedin.com/advertise/ads/best-practices/maximize-your-budget)
- A daily budget is an average. LinkedIn can charge up to 150% of it on one day. [API campaigns, updated December 2026](https://learn.microsoft.com/en-us/linkedin/marketing/integrations/ads/account-structure/create-and-manage-campaigns)
- A lifetime budget is never exceeded, and needs start and end dates. [Budget guide](https://business.linkedin.com/advertise/ads/best-practices/maximize-your-budget)
- Dynamic Group Budget shares one budget across a campaign's ad sets. Sponsored Content only, one bid strategy for all, and it cannot be turned off after launch. [Budget guide](https://business.linkedin.com/advertise/ads/best-practices/maximize-your-budget)
- Bid strategies: **Maximum delivery** spends the whole budget and sets bids for you. **Cost cap** keeps the average cost per result under your number. **Manual** never bids above your number. LinkedIn suggests starting with maximum delivery. [Bidding](https://business.linkedin.com/advertise/ads/best-practices/ad-bidding-tips)
- The API lists cost caps for impressions, clicks, video views and leads, but its two tables disagree on leads. Trust the screen. [API campaigns](https://learn.microsoft.com/en-us/linkedin/marketing/integrations/ads/account-structure/create-and-manage-campaigns)
- Under cost cap and maximum delivery the charge is per impression, even when the goal is clicks or leads. Same page.
- Ad sets in one account do not bid against each other, and the auction weighs predicted relevance as well as the bid. [Auction FAQ, May 2021, old](https://business.linkedin.com/marketing-solutions/blog/linkedin-b2b-marketing/2021/answering-the-most-frequently-asked-questions-about-linkedin-ads)
- Underspend: LinkedIn points to a narrow audience, low relevance or a low bid. [Budget guide](https://business.linkedin.com/advertise/ads/best-practices/maximize-your-budget)

## 5. Audiences

- Location is the only required targeting field. LinkedIn suggests no more than two to three facets in total. [Targeting tips](https://business.linkedin.com/advertise/ads/targeting/ad-targeting-best-practices)
- LinkedIn's suggested size: above 50,000 for Sponsored Content and text ads, above 15,000 for message ads. A suggestion, not a minimum. Same page.
- The hard minimum is 300 matched members. People who opted out are removed after matching, so a list with just over 300 matches can still be too small. [Audience FAQ, updated August 2026](https://learn.microsoft.com/en-us/linkedin/marketing/matched-audiences/matched-audiences-faq)
- Company lists: LinkedIn suggests at least 1,000 companies per file. [Matched audience tips](https://business.linkedin.com/advertise/ads/best-practices/matched-audiences-tips)
- Contact lists: up to 300,000 hashed emails per file. SHA256 only for files. Lowercase and trim before hashing. [Audience FAQ](https://learn.microsoft.com/en-us/linkedin/marketing/matched-audiences/matched-audiences-faq)
- First matching takes up to 48 hours. Later changes take up to 24. [Audiences overview, updated August 2026](https://learn.microsoft.com/en-us/linkedin/marketing/matched-audiences/matched-audiences)
- A list unused for 30 days is archived. After 90 days unused it expires. Same page.
- Predictive audiences start from a conversion, a contact or company list, or a lead form. Location is the only extra filter. [Predictive audiences, updated October 2026](https://learn.microsoft.com/en-us/linkedin/marketing/matched-audiences/predictive-audiences). The size asked for must be above 300. [Audience FAQ](https://learn.microsoft.com/en-us/linkedin/marketing/matched-audiences/matched-audiences-faq)
- Lookalike audiences: LinkedIn Help has a page titled "[LinkedIn lookalike audiences have been discontinued](https://www.linkedin.com/help/lms/answer/a423698)". LinkedIn's targeting tips still mention them, and are out of date on this. Do not plan on lookalikes.
- Facets include location, company name, size, industry, growth rate, revenue, category, job title, function, seniority, years of experience, skills, degree, field of study, school, interests, behaviors, groups, age range, gender, and buyer groups. [Facets, updated April 2026](https://learn.microsoft.com/en-us/linkedin/marketing/integrations/ads/advertising-targeting/ads-targeting)
- Group targeting is off in the EEA and Switzerland since May 2024. Same page.
- "LinkedIn tools may not be used to discriminate based on personal characteristics like gender, age, race, or ethnicity." Same page.
- Company reports can show companies you did not target: people with two employers, job changes, audience expansion, or parent companies. [Reporting, updated November 2026](https://learn.microsoft.com/en-us/linkedin/marketing/integrations/ads-reporting/ads-reporting)

## 6. LinkedIn Audience Network and Connected TV

- The Audience Network shows ads on other publishers' sites and apps. It is on by default for image, carousel and video. You can exclude publisher categories, and split reports with the On/Off Network breakdown. [Audience Network](https://business.linkedin.com/advertise/ads/linkedin-audience-network)
- It cannot be used with the lead generation objective, or with text, spotlight or follower ads. For message and conversation ads the table disallows it under most objectives. In practice, plan it for image, carousel and video. [API campaigns](https://learn.microsoft.com/en-us/linkedin/marketing/integrations/ads/account-structure/create-and-manage-campaigns)
- Connected TV in Campaign Manager: brand awareness only, people in the US and Canada, English only, no manual bidding, no Dynamic Group Budget. A frequency cap of 3 to 30 impressions per 7 days is available. Same page.
- Connected TV can also be bought through The Trade Desk (March 2026) and Display & Video 360 (October 2026, US targeting only). [March](https://news.linkedin.com/2026/how-linkedin-is-helping-b2b-marketers-reach-audiences-at-scale-w), [October](https://news.linkedin.com/2026/linkedins-ctv-ads-now-available-through-display-and-video-360)

## 7. Tracking and attribution

- A conversion counts by default up to 30 days after a click and 7 days after a view. Allowed: 1, 7, 30 or 90 days. 180 and 365 also work for purchase, add to cart, lead, qualified lead, MQL, SQL and application. [Conversions schema, updated November 2026](https://learn.microsoft.com/en-us/linkedin/marketing/integrations/ads-reporting/conversions-api-schema)
- Default model: last touch for each ad set. One conversion can be counted once in every ad set the person met, so adding ad sets together can double count. The other model counts each conversion once. Same page, and [use cases](https://learn.microsoft.com/en-us/linkedin/marketing/conversions/conversions-usecase)
- View-through conversions are included in the main conversions number. [Metrics, updated November 2026](https://learn.microsoft.com/en-us/linkedin/marketing/integrations/ads-reporting/ads-reporting-schema)
- LinkedIn may use group-level attribution or estimates when it cannot match a person. Same page.
- An event sent through the Conversions API must have happened in the last 90 days. [Conversions schema](https://learn.microsoft.com/en-us/linkedin/marketing/integrations/ads-reporting/conversions-api-schema)
- Allow up to 72 hours for it to show in reports. [Conversions FAQ, updated September 2026](https://learn.microsoft.com/en-us/linkedin/marketing/conversions/conversions-faq)
- If the Insight Tag and the Conversions API both send an event, make one conversion rule for each and send the same event ID. LinkedIn keeps the Insight Tag event and drops the other. [Deduplication](https://learn.microsoft.com/en-us/linkedin/marketing/conversions/deduplication)
- Best matching: hashed email together with the LinkedIn click ID (`li_fat_id`), which needs enhanced conversion tracking turned on. [Conversions FAQ](https://learn.microsoft.com/en-us/linkedin/marketing/conversions/conversions-faq)
- Qualified leads optimization: send leads back within 30 days, at least 5 in two weeks is recommended, and learning takes two weeks. [Use cases, updated August 2026](https://learn.microsoft.com/en-us/linkedin/marketing/conversions/conversions-usecase)
- Conversion types for MQL and SQL exist since August 2026. [API changes](https://learn.microsoft.com/en-us/linkedin/marketing/integrations/recent-changes)
- Only purchase and add to cart count every time. Other types count once per person within the window. [Use cases](https://learn.microsoft.com/en-us/linkedin/marketing/conversions/conversions-usecase)
- Revenue Attribution Report: needs Business Manager and Salesforce, Dynamics 365 or HubSpot. [Report page](https://business.linkedin.com/marketing-solutions/revenue-attribution-report). Data can take 72 hours, and a period is 30 to 366 days. [Reporting](https://learn.microsoft.com/en-us/linkedin/marketing/integrations/ads-reporting/ads-reporting)

## 8. What the numbers mean

From [Metrics](https://learn.microsoft.com/en-us/linkedin/marketing/integrations/ads-reporting/ads-reporting-schema) and [Reporting](https://learn.microsoft.com/en-us/linkedin/marketing/integrations/ads-reporting/ads-reporting), both updated November 2026.

- **Clicks** are chargeable clicks. They can include clicks to the company page. **Landing page clicks** are the ones that reach the site.
- **Message and conversation ads**: since 30 July 2024 LinkedIn reports sends, opens and button clicks for these, and no longer impressions, clicks, CPM or CPC. [API changes, July 2024](https://learn.microsoft.com/en-us/linkedin/marketing/integrations/recent-changes)
- **Video view**: 2 seconds with half the video in view, or a click.
- **Reach** and **audience penetration** only work for periods of up to 92 days.
- Demographic reports (job title, company, seniority) are approximate, arrive 24 to 48 hours late, drop values under 3 events, and are kept for 2 years. Totals will not match the main report.
- Spend split by demographics is not adjusted for over delivery.

## 9. Tests

- **A/B test**: two versions that differ in one thing (format, ad, audience or placement). LinkedIn splits the audience. It can end without a winner. [Testing](https://business.linkedin.com/advertise/ads/testing)
- **Brand lift**: at least 45,000 USD budgeted per question during the test. One passage on the same page says 90,000 USD per test, so confirm with LinkedIn. The whole account is in the test, and up to 50 campaigns. [Brand lift, updated April 2026](https://learn.microsoft.com/en-us/linkedin/marketing/integrations/experimentation/brand-lift-testing/getting-started), [API changes](https://learn.microsoft.com/en-us/linkedin/marketing/integrations/recent-changes)
- **Conversion lift**: compares people who could see the ads with people held back. LinkedIn lists it as launched, and no page read gives its minimum budget or volume. [Product updates](https://business.linkedin.com/marketing-solutions/product-updates)

## 10. Rules by region

- LinkedIn prohibits political advertising. Ads aimed at the EU need a declaration of whether they are political. [API changes, August 2025](https://learn.microsoft.com/en-us/linkedin/marketing/integrations/recent-changes)
- In the EU, message and conversation ads reach only members who agreed to receive them in their inbox. Expect a smaller audience. Same page, October 2024.
- Conversation ads carry an automatic "Not Interested" button. [Conversation Ads, updated June 2026](https://learn.microsoft.com/en-us/linkedin/marketing/usecases/ad-tech/conversation-ads-usecase)
- LinkedIn's pages disagree on message ads. The marketing site still sells them. LinkedIn told developers in 2023 that message ads would be sunset on 31 August 2023, and to switch to conversation ads. [API changes, 2023](https://learn.microsoft.com/en-us/linkedin/marketing/integrations/recent-changes). Plan conversation ads, and use message ads only if the account offers them.

## 11. Look up in Campaign Manager or Help

These come up often and could not be confirmed. Do not state them as fact:

- How often one person can receive a message or conversation ad
- How long leads can be downloaded from lead forms. Export or sync them the same day
- Whether a weekly limit applies to daily budgets besides the 150% rule
- Restricted industries, such as alcohol, gambling, finance, health and crypto: read the [Advertising Policies](https://www.linkedin.com/legal/ads-policy)
- Minimums for conversion lift, Reserved Ads and Connected TV
- Which facets are limited for housing, jobs and credit in your country
