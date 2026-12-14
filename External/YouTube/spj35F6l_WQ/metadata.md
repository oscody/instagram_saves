---
platform: YouTube
video_id: spj35F6l_WQ
title: Developers Might Be in a Better Position Than You Think
creator: NovaLabs
published: 2026-11-25
saved: 2026-11-30
duration: 00:06:40
---

# Developers Might Be in a Better Position Than You Think

## Source

* Shared URL: https://youtu.be/spj35F6l_WQ?is=DV1ygFQ9edMyGshJ
* Canonical URL: https://www.youtube.com/watch?v=spj35F6l_WQ
* Creator: NovaLabs
* Published: November 25, 2026
* Duration: 6 minutes, 40 seconds

## Summary

The video argues that AI coding tools may reduce the value of manually producing code, but they do not eliminate the broader value of experienced software developers. As AI enables more non-developers to create applications, it may also produce more broken, insecure, poorly integrated, and difficult-to-maintain systems. Developers who understand architecture, debugging, security, requirements, and how complete systems interact may therefore remain valuable or gain new opportunities.

The speaker recommends using AI as leverage rather than competing with it. The future advantage may belong to developers who can diagnose difficult failures, improve AI-generated systems, understand users' problems, and exercise judgment about what is worth building.

## Main points

1. Developers are experiencing “AI doomerism” as coding agents become capable of generating larger portions of applications.
2. Writing code is only one part of being a developer. Understanding the system, the problem, and how components interact remains important.
3. Non-developers may be able to generate initial applications but can become stuck when databases, payments, security, integrations, or production behavior fail.
4. If AI makes software easier to create, the total number of applications and resulting maintenance problems could increase.
5. The valuable skills may shift toward debugging, architecture, security, integration, maintenance, product judgment, and repairing AI-generated code.
6. Developers should combine their existing knowledge with AI to build more ambitious products instead of treating AI only as a replacement threat.
7. In an environment where many people can generate code, vision and choosing something useful to build become stronger differentiators.

## Research verdict

**Overall: Mostly supported, but the video is more confident than the evidence allows.** There is real evidence that AI-generated work is creating repair, completion, security, and maintenance work for developers. That supports the video's central opportunity argument. It does not prove that developers as a group will become more valuable, because AI is simultaneously increasing output, automating some programming tasks, and changing entry-level hiring.

## Claim-by-claim review

### 1. “Jobs to fix, improve, or finish AI-generated work increased by 70% year over year.”

**Verdict: Accurate.** Upwork reported a 70% year-over-year increase in job posts seeking freelancers to correct AI-generated work between Q2 2024 and Q2 2025.[1]

**Limitation:** This is Upwork marketplace activity, not the entire software labor market. It shows a genuine category of demand but cannot establish how many conventional developer jobs AI creates or removes overall.

### 2. “In software development, AI-related work grew more than eightfold since 2023.”

**Verdict: Accurate with scope clarification.** Upwork reported that AI-related work in its software-development category increased 8.7 times between Q1 2023 and Q2 2025.[1] The video should have made clear that this is an Upwork-platform measure, not an economy-wide employment statistic.

### 3. “Slopfix charges up to $10,000 a week to clean up AI-generated code.”

**Verdict: Substantially accurate but simplified.** Slopfix's official offer is a one-week engagement with three senior engineers. The customer pays $10,000 upfront, but the final fee is performance-based: the company refunds part of it when it misses the agreed code-reduction target.[2] Therefore, “up to $10,000 for a one-week engagement” is more precise than implying that every customer pays a flat weekly rate.

Slopfix is evidence that this service exists, but one small consultancy is not enough to prove a large or durable market.

### 4. “More AI-built software could create more debugging, security, integration, and maintenance work.”

**Verdict: Plausible and supported by early evidence, but not proven at economy-wide scale.** Upwork's repair-work data directly supports the existence of downstream correction work.[1] Veracode's controlled evaluation also found that leading models introduced a known security vulnerability in 45% of tested coding tasks, supporting the warning that generated code still requires security review.[4]

**Limitation:** Veracode tested more than 100 coding tasks rather than complete production applications. The result demonstrates risk, not that 45% of all AI-built applications are insecure.

### 5. “Developers could become much more valuable.”

**Verdict: Possible for some developers, not established for the profession as a whole.** The U.S. Bureau of Labor Statistics projects software-developer employment to grow 17.9% from 2024 through 2034, which supports continued demand for the occupation.[3] However, Anthropic's labor-market analysis identifies software developers and computer programmers among the most AI-exposed occupations. It found no systematic increase in unemployment for highly exposed workers so far, while also finding suggestive evidence that hiring of workers aged 22 to 25 has slowed in exposed occupations.[6]

The strongest conclusion is that developer value is likely to **shift**, not automatically rise. Architecture, debugging, security, production ownership, requirements, integration, and product judgment should become relatively more important than manually generating routine code.

### 6. “Developers should use AI as leverage rather than compete with it.”

**Verdict: Sensible advice, but productivity gains are not automatic.** A randomized METR study found that experienced open-source developers using early-2025 AI tools took 19% longer on their assigned tasks even though they expected AI to make them faster.[5] The result was limited to experienced contributors working in familiar repositories and to the tools available at that time, but it shows why developers must measure results rather than assume that AI always improves productivity. Separately, an Anthropic survey of 1,250 professionals found that more experienced workers reported the greatest productivity gains while also expressing concern about skill atrophy, suggesting that AI works best as leverage for existing judgment rather than a replacement for learning.[7]

## Bottom line

The video is strongest when it says that **writing code and engineering software are not the same job**. Its examples and two headline statistics are real. Its prediction that developers will become more valuable should be treated as a scenario rather than a fact.

For Bogle, the practical takeaway is to strengthen the areas the evidence suggests remain important:

* System design and architecture
* Debugging and root-cause analysis
* Security and authentication
* APIs, data, and integration work
* Testing, observability, and production reliability
* Reviewing and constraining AI-generated changes
* Understanding the business problem and deciding what should be built

## Other caveats

* The final section promotes SEMrush through a referral-style link, so it should be treated as sponsorship or affiliate content rather than neutral tool advice.
* The transcript is machine generated because YouTube subtitle retrieval returned HTTP 429. Names and technical terms may contain errors.

## Relevance to Bogle

This aligns with Bogle’s strengths in debugging, APIs, integrations, SQL, authentication, cloud systems, observability, enterprise modernization, and understanding interactions across complete systems. Those skills are harder to replace than isolated code generation and can be combined with AI-assisted development.

## Companion files

* `transcript.txt` - Timestamped machine-generated transcript

This external record is separate from the Instagram pipeline and does not affect Instagram totals.

## Sources

[1] https://www.upwork.com/research/ai-generated-work-is-creating-more-work-for-humans — AI-generated work is creating more work for humans
[2] https://odra.dev/slopfix — Slopfix — we refactor vibecoded codebases
[3] https://www.bls.gov/opub/mlr/2026/article/industry-and-occupational-employment-projections-overview.htm — Industry and occupational employment projections, 2024–34
[4] https://www.veracode.com/wp-content/uploads/October-2025-GenAI-Code-Security-Report-Update.pdf — 2025 GenAI Code Security Report
[5] https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study — Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity
[6] https://www.anthropic.com/research/labor-market-impacts — Labor market impacts of AI: A new measure and early evidence
[7] https://www.anthropic.com/research/working-with-ai — Working with AI
