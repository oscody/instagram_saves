---
shortcode: "DhECBiUM6zg"
url: "https://instagram.com/reel/DhECBiUM6zg/"
type: "Reel"
author: "sheni_icg"
shared: "Dec 18, 2026, 11:09 AM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-18"
---

# Why I'm changing my mind about other models

A creator explains why he is adding other AI agents alongside Claude Code, with Codex handling evals, Skydive, and multimedia, and Grok as an always-on business assistant. The core argument is about keeping eval test cases away from the agent that is being tested.

Written by claude-haiku-5-5.

## What it teaches

1. Treat evals as pass/fail math tests: a new version of a skill replaces the current one only if it scores at least as high on the same test cases (e.g. 16 out of 20 or more).
2. Keep eval test cases away from the agent that runs the skill, because an agent with access to past conversation history can find the answers and overfit to the tests.
3. Manage the creation of evals in a separate agent system so the working agent cannot read or nullify the test cases.
4. Split agent roles: one main agent handles most tasks, a separate agent handles evals and specialised tasks, and an always-on agent acts as the business assistant.

## Caption

Why I’m changing my mind about other models

## Research

* Verdict: Partly valid. This is an opinion post with no downloadable resource. The eval-separation idea is sound, but the creator gives it as his own working hypothesis and shows no evidence. The Skydive claim is real, and another saved post covers it.
* Checked: 2026-12-18 by claude-sonnet-5-5

### Resources

* [OpenAI Skydive: What It Is and How to Use It (Apidog) (apidog.com)](https://apidog.com/blog/openai-skydive/): page, found by search, not opened, medium confidence. The search result describes Skydive as OpenAI's Mac voice and computer-use feature in the Codex/ChatGPT app. I did not open the page.

### Already in IG saves

* Same: Web: [Setting up Skydive, the voice computer-use agent (instagram.com)](https://instagram.com/p/DhFPZ9vgdFA/) (`DhFPZ9vgdFA`). Walkthrough of Skydive, the voice computer-use agent from Codex, with its requirements and setup.

### Not found

The post names no public repo or guide. I didn't check the Grok always-on agent claim or the "Pi" local model setup. I didn't open the Skydive page and relied on the search summary.
