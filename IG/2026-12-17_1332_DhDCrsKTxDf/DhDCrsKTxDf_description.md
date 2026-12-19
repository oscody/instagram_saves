---
shortcode: "DhDCrsKTxDf"
url: "https://instagram.com/reel/DhDCrsKTxDf/"
type: "Reel"
author: "heystevetan"
shared: "Dec 17, 2026, 01:32 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-18"
---

# Fewer AI rules, better results: FreeHand study

Describes a Microsoft Research tool called FreeHand, which used minimal instructions, one tool, and a visible spending meter, and reportedly matched or beat heavier agents like Claude Code and Codex at about half the cost. It also argues that long prompt rules get re-read on every step and add cost.

Written by claude-haiku-5-5.

## What it teaches

1. Write the goal instead of a longer brief when setting up a custom GPT or Claude Project.
2. Provide the tools or files the AI needs.
3. State only the one or two limits that actually matter.
4. Let the AI work on its own, then correct its output afterward instead of predicting every step up front.
5. Keep this approach for top models like Opus; on cheaper models, heavier setup with more rules performed better.

## Source

* Link: microsoft.github.io/freehand

## Caption

You keep adding rules to your AI prompts. That's probably why they keep getting worse.

Microsoft Research tested this with a tool called FreeHand. Instead of the long instruction sets that tools like Claude Code wrap around the model, they gave the AI almost nothing: a short note, one tool, and a live meter of what it was spending. Then they let it decide how to work. It won all 11 tests at about half the cost. On one task it pulled the same answer from a financial report for $2.66 that a normal agent spent $13 getting.

Why does less win? Every rule you add is something the AI has to re-read and obey on every step, even when it doesn't apply. Past a point you're not guiding it, you're talking over it, and paying for the extra words each time.

Here's how to use that, even if you never touch code. Next time you set up a custom GPT or a Claude Project, don't write a longer brief. Write the goal, hand it the tools or files it needs, and tell it the one or two limits that actually matter. Then let it work and correct it after, instead of trying to predict every step up front.

One caveat worth knowing: this only paid off on top models like Opus. On cheaper ones, the heavy setup still did better.

Save this before you write your next AI prompt, and follow me to keep your AI bill down.
.
.
.
.
[FreeHand, Microsoft Research, Claude Code, Codex, AI agents, agent design, AI costs, token usage, Claude, Opus, Sonnet, AI efficiency, prompt engineering, context management, coding agents, AI tools, developer tools, AI for business, founders, practical AI]

## Research

* Verdict: Valid. FreeHand is a real Microsoft open-source harness with a paper. The paper reports wins in all 11 settings, 5.1 points higher on average and about 45% lower cost, and says first-party harnesses do better on weaker models. The "about half the cost" claim is a slight round-up. The extension to custom GPT prompts is the creator's own inference, not something the paper tested.
* Checked: 2026-12-18 by claude-sonnet-5-5

### Resources

* [microsoft/FreeHand (GitHub) (github.com)](https://github.com/microsoft/FreeHand): repo, found by search, verified, high confidence. README describes a ~200-word runtime description, one bash tool, self-managed context and a cost/context meter, and states it beats Codex, Claude Code and Gemini CLI in 11 settings.
* [Freehand: The Bitter Lesson Comes to Agent Harnesses (arXiv 2612.02442) (arxiv.org)](https://arxiv.org/abs/2612.02442): paper, found by search, verified, high confidence. The abstract matches the post: the 11-setting win, about 45% lower cost, and better first-party results on lower-tier models.

### Key steps

1. Install it with `pip install freehand-ai` or `uv tool install freehand-ai` (Python 3.10+; macOS, Linux or WSL2). The repo also has a shell install script.
2. Sign in with `freehand login` (ChatGPT plan or API key) or `freehand login anthropic`.
3. Run `freehand` in a project folder for an interactive session.
4. Run `freehand -p "<task>"` for a headless run, or `freehand web` for a browser UI.
5. It has no sandbox and no approval prompts, so run it in a container or VM for untrusted code.
6. Use it with frontier models like Opus. On weaker models such as Sonnet, the first-party harnesses scored higher.

### Not found

The URL microsoft.github.io/freehand returned 404 when I fetched it. The GitHub repo and arXiv paper are the working sources. I didn't check the post's $2.66 vs $13 example or the "a fifth of the cost" figure against the paper. The post's "Claude Sonnet" caveat matches the paper's lower-tier finding in general, but I didn't confirm the specific model.
