# YouTube Short: prompt like a pro using this 1 tool

## Source

- Shared URL: https://youtube.com/shorts/M8-BnxMNBog?is=_9XUnIz897f-nvZL
- Canonical URL: https://www.youtube.com/watch?v=M8-BnxMNBog
- Stable ID: `M8-BnxMNBog`
- Creator/channel: Grace
- Published: 2026-12-20
- Duration: 50 seconds
- Saved: 2026-12-20
- Transcript source: YouTube automatic captions (`en-orig`), machine generated

## Summary

The Short recommends a four-part prompting workflow:

1. Describe the desired finished output, including its structure and decision criteria.
2. Ask the model to determine or research the best way to complete the task.
3. Ask the model to interview you one question at a time until it understands what you need.
4. Provide two or three examples so the model can match your preferred style.

The creator calls this the “prompt pyramid” and says it comes from Anthropic. The video ends with a comment-gated offer for a longer guide.

## Example from the Short

Instead of asking Claude to “research Nvidia,” specify that the result should be a one-page, two-minute comparison of Nvidia, AMD and Broadcom on growth and valuation, with the conclusion at the top.

## Claim review

**Overall verdict: Useful prompting advice, but the Anthropic attribution is overstated.**

- **Clear output requirements:** Supported. Anthropic’s official prompting documentation recommends clear, direct and detailed instructions, including the desired format and constraints.
- **Examples:** Supported. Anthropic documents multishot prompting as an effective way to guide format, tone and structure, and recommends relevant, diverse examples.
- **Ask the model to research or plan first:** Reasonable workflow advice, especially for complex tasks, but not presented in the reviewed Anthropic documentation as a step in a named “prompt pyramid.”
- **Interview the user one question at a time:** Potentially useful when requirements are unclear, but it is a workflow choice rather than a universal Anthropic requirement.
- **“Anthropic calls it the prompt pyramid”: Unsupported.** No official Anthropic documentation located during this review used that term. Treat the four steps as the creator’s framework assembled from a mix of documented prompting practices and personal advice.
- **Investment example:** The Nvidia comparison is only an illustration of output specificity. An AI-generated valuation conclusion should not be treated as current financial advice without checking live market data and primary financial filings.

## Official references checked

- Anthropic prompt engineering overview: https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview
- Anthropic guidance on clear and direct instructions: https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/be-clear-and-direct
- Anthropic multishot prompting guidance: https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/multishot-prompting
- Anthropic interactive prompt engineering tutorial: https://github.com/anthropics/prompt-eng-interactive-tutorial

## Companion files

- `transcript.txt` — timestamped automatic-caption transcript

This external YouTube record is separate from the Instagram pipeline and does not affect `output/iambogle.json` or Instagram totals.
