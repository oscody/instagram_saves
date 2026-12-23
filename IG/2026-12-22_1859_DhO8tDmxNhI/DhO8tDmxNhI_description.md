---
shortcode: "DhO8tDmxNhI"
url: "https://instagram.com/reel/DhO8tDmxNhI/"
type: "Reel"
author: "nateherkai"
shared: "Dec 22, 2026, 06:59 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-23"
---

# Four words that improve Claude's visual output

The post compares six Claude prompts run with and without the line "make visuals look better," with five results noticeably better and one about a tie. It also shows the extra output-token cost, about 59% in the creator's tests versus 15 to 40% in Anthropic's.

Written by claude-haiku-5-5.

## What it teaches

1. When building something visual with Claude, such as web pages, artifacts, or 3D scenes, add the words "make visuals look better" to the prompt.
2. Expect more output tokens and longer wait times: Anthropic reported about 15 to 40% more output tokens, and the creator's tests used 59% more.
3. Use the phrase for work people will actually see, since it costs more.
4. The guide that contains the phrase is Anthropic's prompting guide for Claude Opus 5.6, written for API users; the creator tested it through the API.
5. Claude Code does not need these patterns added, according to Anthropic.

## Caption

"Make visuals look better." Add those four words to your prompt the next time you build something visual with Claude.

Anthropic put that line in its prompting guide for Opus 5.6. By default the model keeps web pages, artifacts, and 3D scenes pretty simple unless you ask for more.

We ran six prompts with and without it, one run each. Five came back noticeably better and one was about a tie.

It does cost more. Anthropic saw about 15 to 40% more output tokens and longer waits, and ours used 59% more. I'd save it for the stuff people are actually going to see.

The guide is written for people using the API, which is how we tested it. Anthropic says Claude Code doesn't need its patterns added.

Save this for your next build.

#claude #anthropic #opus #webdesign #ai

## Research

* Verdict: Valid. Anthropic's Opus 5.6 prompting guide has the exact line "Make visuals look better." and gives the same 15–40% extra output tokens. The creator's own results (five of six better, 59% more tokens) come from one run each and were not independently tested.
* Checked: 2026-12-23 by claude-sonnet-5-6

### Resources

* [Prompting Claude Opus 5.6 (Anthropic docs), section "Ask for more polished visual work" (platform.claude.com)](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6#visual-quality): guide, found by search, verified, high confidence. I opened the page: it has the four-word prompt, names artifacts, webpages and 3D scenes, reports about 15–40% more output tokens, and says Claude Code doesn't need the page's prompts added.

### Already in IG saves

* Similar: Web: [8 Claude Code Skills for Design Workflows (instagram.com)](https://instagram.com/p/Dg22EtwmD9x/) (`Dg22EtwmD9x`). Lists Claude Code skills including Anthropic's frontend-design, another way to get more polished web visuals.
* Similar: Web: [Open-source skill turns images into three.js cinematic scenes (instagram.com)](https://instagram.com/p/Dg9sZJkjK7l/) (`Dg9sZJkjK7l`). An open-source agent skill for making three.js scenes look more cinematic.
* Similar: Web: [Prompt for building cinematic 3D scenes with Claude (instagram.com)](https://instagram.com/p/DgrBC7zEaLp/) (`DgrBC7zEaLp`). A detailed prompt for more realistic code-built 3D scenes with Claude.
* Similar: Web: [Pairing graphics keywords with specific places in prompts (instagram.com)](https://instagram.com/p/DhIxDTipAzn/) (`DhIxDTipAzn`). Also improves AI-built 3D visuals by prompting, but pairs specific graphics terms with specific objects instead of one general line.

### Key steps

1. Add this to the user message that asks for the visual work (not the system prompt): Make visuals look better.
2. Use it for artifacts, webpages, 3D scenes and illustrations. Anthropic says it improved most visuals, especially illustrations and graphics.
3. Expect about 15–40% more output tokens and considerably longer requests, so save it for work people will see.
4. The guide is for direct API use on Claude Opus 5.6. It says you don't need to add its prompts to Claude Code itself.

### Not found

The creator's six test prompts and outputs were not looked for, so the 59% figure and the before/after comparison are unchecked. The vault has no note on this tip that a name search turned up.
