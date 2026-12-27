---
shortcode: "Dgf8lqEvsYn"
url: "https://instagram.com/reel/Dgf8lqEvsYn/"
type: "Reel"
author: "ariacodez"
shared: "Dec 04, 2026, 06:49 AM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-26"
---

# Harness 2: AI Agent That Learns From Runs

A reel from a creator presenting Google Research's free, open-source Harness 2 as a tool that makes an AI agent improve from its own runs. Viewers are asked to comment "AI" to receive the setup guide.

Written by claude-haiku-5-5.

## What it teaches

1. Give the agent a task to run with Harness 2.
2. Harness 2 runs that same task again with different setups: new instructions, new memory, new tools, and new skills.
3. Compare the results from all the setups.
4. Keep whichever setup works best.
5. Save the lessons from that run so they are reused the next time the same task runs.

## Source

* How to get it: Comment "AI" on the post to receive the setup guide

## Caption

Comment AI and I’ll send you the full Harness 2 setup guide 👇

How to make your AI agent learn from its own runs 🔓

✅ Install Harness 2, free from Google Research
✅ Run the local demo, no API key needed
✅ Watch it test different setups on the same task
✅ Run the same loop in Claude Code with my skill

Save this so you have every step.

#google #aiagents #claudecode #codex #aitools

## Research

* Verdict: Partly valid. Harness² is a real, free, Apache 2.0 repo from Google researchers, but "10 times smarter" has no support and the official repo doesn't support Claude Code. Its documented runs cover three benchmarks with OpenCode or Codex, and real runs need paid model access, so "completely free" holds only for the code and the demo.
* Checked: 2026-12-26 by claude-sonnet-5-6

### Resources

* [google-research/harness2 (github.com)](https://github.com/google-research/harness2): repo, found by search, verified, high confidence. Opened it: it refines prompts, memory, tools and skills per task and keeps lessons, has a no-credential local demo, and showed 33.6k stars (the reel said over 26,000).
* [3ae3ae/harness2-cli (community fork with Claude Code support) (github.com)](https://github.com/3ae3ae/harness2-cli): tool, found by search, verified, medium confidence. Opened it: an independent fork that runs the method on your own tasks with Claude Code or Codex (24 stars); it is not the creator's skill.
* [Harness²: Recursive Agent Harnessing for an Open World (arXiv 2610.14224) (arxiv.org)](https://arxiv.org/pdf/2610.14224): paper, found by search, not opened, high confidence. Appeared in search results, and an earlier saved-post research note records reading it; not opened this time.

### Already in the vault

* Vault: `3. Resources/0. note idea draft/Recursive Harness Memory 10x Better.md`: A different Google and Penn State paper (arXiv 2611.18856) on self-improving harnesses with a memory of why each edit was made, with build steps. It does not cover Harness².

### Already in IG saves

* Same: Web: [Harness Squared: recursive agent harness repo (instagram.com)](https://instagram.com/p/DhQlB5uoT57/) (`DhQlB5uoT57`). Same link: google-research/harness2.
* Similar: Web: [Diagnosing and improving Claude prompts with scoring loops (instagram.com)](https://instagram.com/p/DWTw4T4EtjV/) (`DWTw4T4EtjV`). Uses Karpathy's keep-or-revert loop to improve prompts by testing each change.
* Similar: Web: [Favorite Claude Code GitHub repos: PAI, OpenSpace, GSD (instagram.com)](https://instagram.com/p/DYRPGf0ujs4/) (`DYRPGf0ujs4`). Covers PAI and OpenSpace, which have self-improving loop designs for agent setups.
* Similar: Web: [Autoresearch loop prompt for self-checking AI work (instagram.com)](https://instagram.com/p/DgufPrqItsj/) (`DgufPrqItsj`). Autoresearch loop that edits, scores and keeps only improvements, with Claude Code and Gemini skill alternatives.

### Key steps

1. Try the official demo (Linux, Python 3.12, uv; no model credentials): clone https://github.com/google-research/harness2, then `uv venv --python 3.12 .venv`, `source .venv/bin/activate`, `uv pip install -e '.[render]'`, `harness2-demo --output runs/demo --k 2`.
2. For Claude Code on your own project, use the community fork: `uv tool install git+https://github.com/3ae3ae/harness2-cli`. It needs Python 3.12 or 3.13, git and a logged-in `claude` CLI. Review the code first, since it is not from Google.
3. Inside your project, run `harness2 init`, `harness2 task new <name>`, then `harness2 doctor`.
4. Preview tasks and model call count with `harness2 run --dry-run`. Runs use API money or subscription quota.
5. Run with a cap: `harness2 run --max-calls 200` (or `--budget-usd`), and watch with `harness2 status --watch`.
6. Check the changes with `harness2 diff`, optionally compare with `harness2 eval`, then `harness2 apply`.
7. Official benchmark runs use OpenCode by default (`--substrate cx` for Codex) and a Vertex AI setup. Restrict network access first: executor access is unrestricted and Codex runs with its sandbox disabled.

### Not found

The creator's setup guide and Claude Code skill are sent only after commenting "AI", and I found no public copy. I did not install or run either repo.
