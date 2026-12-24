---
shortcode: "DgufPrqItsj"
url: "https://instagram.com/reel/DgufPrqItsj/"
type: "Reel"
author: "meghana.ai"
shared: "Dec 10, 2026, 12:40 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-24"
---

# Autoresearch loop prompt for self-checking AI work

The post presents a loop prompt built on Karpathy's open-source autoresearch repo, which makes the model edit its own work, score each change, and keep only the improvements. The full prompt is not shown; it is offered by comment.

Written by claude-haiku-5-5.

## What it teaches

1. Give the loop prompt four inputs: the goal, what the model is allowed to edit, how to score the result, and how many rounds to run.
2. Each pass, the model makes one change to the target and scores it against the fixed metric.
3. Keep the change if it scores better; if it scores worse, revert it (the on-screen goal text names git reset --hard).
4. Repeat for the set number of rounds so the work improves with each pass.
5. The on-screen example prompt is structured in sections such as <goal> and <inputs>, with the post saying the full prompt has 13 sections.

## Source

* Link: github.com/karpathy/autoresearch
* How to get it: Full loop prompt is sent by comment: comment AI

## Caption

This loop prompt turns Gemini 4 Neon into an AI employee that checks its own work.

It's built on Andrej Karpathy's open-source autoresearch project. 

Instead of telling the model what to do step by step, you give it four things:

→ The goal
→ What it's allowed to edit
→ How to score the result
→ How many rounds to run

Then it loops on its own: 
it makes one change, scores it, keeps it if it's better, and resets if it's worse. 

Every pass, the work gets a little better.

13 sections, one prompt. 

Once you see how it works, a normal prompt feels like guessing.

Share this reel with me OR comment "AI" and I'll send you the full loop prompt.

Save this for your next project.

#AIEngineering #PromptEngineering #AIAgents #Gemini #LearnAI

## Research

* Verdict: Partly valid. Karpathy's autoresearch and its keep-or-revert loop are real, but it is an LLM training repo from March 2026 that needs an NVIDIA GPU, not a new prompt for Gemini 4 Neon. The 13-section prompt appears to be the creator's own adaptation, is sent only after commenting "AI", and I found no public copy.
* Checked: 2026-12-24 by claude-sonnet-5-6

### Resources

* [karpathy/autoresearch (github.com)](https://github.com/karpathy/autoresearch): repo, in the post, verified, high confidence. Opened it: an agent edits train.py, runs a 5-minute training, and keeps or discards the change by val_bpb; MIT license, needs an NVIDIA GPU, and the page has no Gemini or 13-section prompt.
* [supratikpm/gemini-autoresearch (skill for Gemini CLI and Antigravity) (github.com)](https://github.com/supratikpm/gemini-autoresearch): repo, found by search, verified, medium confidence. A public alternative for Gemini with goal, scope, metric, verify and revert-on-worse; it is not the creator's prompt and names no Gemini 4 model.
* [uditgoenka/autoresearch (skill for Claude Code, Codex, OpenCode and others) (github.com)](https://github.com/uditgoenka/autoresearch): repo, found by search, verified, medium confidence. Takes the same four inputs as the reel (goal, scope, metric, iterations) and reverts worse changes; it is not the creator's prompt.

### Already in the vault

* Vault: `ZAIHub/Karpathy’s autoresearch project.md`: Repo link, how the loop works, how to apply it beyond model training, and an outer-loop script design for tuning agent prompts.
* Vault: `2. Areas/Botstack/Pi/pi todo/research - autoresearch on the pi.md`: Why the original repo can't run on the Pi, and a plan to copy the loop to tune Hailo prompts against hand-labeled vault notes, with a small test run.

### Already in IG saves

* Same: Web: [Diagnosing and improving Claude prompts with scoring loops (instagram.com)](https://instagram.com/p/DWTw4T4EtjV/) (`DWTw4T4EtjV`). Same link: karpathy/autoresearch.
* Similar: Web: [AI loops: goal-driven plan, execute, verify, repeat (instagram.com)](https://instagram.com/p/DaAbZf9lYh2/) (`DaAbZf9lYh2`). Has a copy-paste self-checking loop prompt (plan, do, score, iterate) with a stop condition.
* Similar: Web: [Four ways to keep Claude Code working (instagram.com)](https://instagram.com/p/Dffx-ftNj0Q/) (`Dffx-ftNj0Q`). Covers Claude Code loops, including /goal runs that stop at a target score or try limit.
* Similar: Web: [Harness Squared: recursive agent harness repo (instagram.com)](https://instagram.com/p/DhQlB5uoT57/) (`DhQlB5uoT57`). Harness² is a repo that loops through proposing, testing and keeping improvements to an agent's harness.

### Key steps

1. You don't need the gated prompt. For Gemini, clone https://github.com/supratikpm/gemini-autoresearch and copy skills/autoresearch to ~/.gemini/skills/.
2. In Gemini CLI, turn on Agent Skills under /settings, then check that /skills lists autoresearch.
3. For Claude Code instead, run `npx skills add uditgoenka/autoresearch` and start a new session.
4. Work in a git repo, then run /autoresearch with Goal, Scope (files it may edit), Metric (and whether higher or lower is better) and Verify (a command that prints the number).
5. Add a Guard command for things that must keep passing, such as tests.
6. Set a round limit. The Claude Code skill takes `Iterations: N` (default 25). The Gemini skill's page gives no fixed count and runs until you stop it or the goal is met.
7. Each round makes one change, commits it, scores it and reverts it if it is worse. The Gemini skill logs to autoresearch-results.tsv.
8. Avoid `gemini --yolo` unless the run is isolated, because it skips all confirmation prompts.

### Not found

The creator's 13-section prompt is sent only after commenting "AI", and two web searches found no public copy. I did not install or run either skill. Gemini 4 Neon appears in search results as released on November 18, 2026, but I did not open those pages or test any loop with it.
