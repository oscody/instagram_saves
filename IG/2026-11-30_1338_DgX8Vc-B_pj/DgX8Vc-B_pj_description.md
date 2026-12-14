---
shortcode: "DgX8Vc-B_pj"
url: "https://instagram.com/reel/DgX8Vc-B_pj/"
type: "Reel"
author: "benkimball.ai"
shared: "Nov 30, 2026, 01:38 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-11-30"
---

# LearnHarness: open-source AI tutor that remembers progress

The post showcases LearnHarness, a free open-source AI learning tool, and describes how it asks about your level, builds a learning plan, teaches one concept at a time with checks, and stores what you've learned in a knowledge graph. It also says the link is available by commenting "free".

Written by claude-haiku-5-5.

## Source

* Link: learnharness.ai
* How to get it: comment the word "free" (the post says the link will be sent directly); the site address also appears on screen

## Caption

Wait until the end to see this FREE AI tutor that actually remembers what you learn 🤯 It tests your knowledge, teaches one concept at a time & builds your knowledge graph! #AITutor #AI #AITools #OpenSource #Learning Education StudyTok KnowledgeGraph TechTok FreeAITools ArtificialIntelligence Student

## Research

* Verdict: Partly valid. LearnHarness is real, open source (AGPL-3.0), and its site and README describe the probe, plan, teach and knowledge-graph features in the reel. "Completely free" is overstated: the app costs nothing, but you pay for the AI model through an API key or subscription, or point it at your own endpoint.
* Checked: 2026-11-30 by claude-sonnet-5-5

### Resources

* [amosblomqvist/learnharness (github.com)](https://github.com/amosblomqvist/learnharness): repo, found by search, verified, high confidence. Linked from learnharness.ai; the README matches the reel's flow (measure what you know, plan, teach step by step, persistent knowledge graph) and showed about 13.9k stars.
* [LearnHarness website and download (learnharness.ai)](https://learnharness.ai): tool, in the post, verified, high confidence. The address is given in the post, and the page describes the same free open-source desktop tutor.

### Already in the vault

* Vault: `3. Resources/0. note idea draft/repo - mattpocock - skills.md`: Not LearnHarness. It records an installed `teach` skill (`/teach the topic`) that teaches over several sessions and saves lessons, notes and progress in a folder.
* Vault: `3. Resources/0. note idea draft/Mollick - AI Updated tutoring prompt v2.md`: Not LearnHarness. A tutoring prompt that asks your level and prior knowledge, then guides you one question at a time.

### Already in IG saves

* Similar: Web: [7 Claude prompts for learning anything free (instagram.com)](https://instagram.com/p/DWwLNehlmoy/) (`DWwLNehlmoy`). Includes a Socratic tutor prompt for Claude that asks what you already know, guides you step by step and re-tests you.
* Similar: Web: [Claude Infinite Personal Tutor Prompts (instagram.com)](https://instagram.com/p/Db6SuH6jDiq/) (`Db6SuH6jDiq`). Copy-ready Claude prompts that act as a step-by-step personal tutor.
* Similar: Web: [Turn saved videos into an AI-built curriculum (instagram.com)](https://instagram.com/p/DfpeHL1NMHT/) (`DfpeHL1NMHT`). Builds an AI curriculum with NotebookLM modules where you must pass quizzes before moving on.

### Key steps

1. Download the app from learnharness.ai or GitHub Releases: macOS (Apple Silicon), Windows x64, or Linux x64 (AppImage or .deb). The README lists no ARM Linux build, so don't expect it to run on a Raspberry Pi.
2. On Windows, expect an "unknown publisher" or SmartScreen warning, because the installer is unsigned.
3. Connect a model: a provider API key, a ChatGPT, GitHub Copilot or Grok subscription, an installed Claude Code CLI, or a custom OpenAI-compatible endpoint (including a local server).
4. Pick your models and start a session with your learning goal. You can attach PDFs, photos or other files.
5. Answer the probing questions so it can find where your understanding ends, then follow the lesson map it builds.
6. At each step, predict or explain your reasoning in your own words before reading its explanation, then do the practice.
7. Come back later to build on the local knowledge graph, which can also be filled by importing your notes.
8. Watch costs: the built-in meter only estimates known API charges, not subscription, CLI or custom-endpoint use. Dictation and web search need separate keys.

### Not found

No need to comment "free": the link is public. I did not install or test the app, so how well it teaches or remembers is unchecked.
