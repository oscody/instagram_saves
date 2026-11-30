---
shortcode: "Df651WlBQ20"
url: "https://instagram.com/reel/Df651WlBQ20/"
type: "Reel"
author: "morenicksaraev"
shared: "Nov 19, 2026, 11:13 AM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-11-22"
---

# Lead agent and helper agents setup in Claude Code

A short reel describing a multi-agent setup for Claude Code, based on Anthropic's harness engineering paper. It shows a lead agent handing tasks to several helper agents, each working on its own piece.

Written by claude-haiku-5-5.

## What it teaches

1. Set up one lead agent that hands out the work to the others.
2. Have a few helper agents each take their own piece of the work, each in its own git worktree.
3. Keep one file listing every task and its status so all agents stay in sync.
4. Run the parallel pieces of a big task at the same time instead of one step after another.
5. Start the setup in the evening and let it run unattended overnight.

## Caption

Anthropic’s harness paper shows how they finished 11 days of work in under 29 hours, and the same setup shrinks down to Claude Code.

Set up one lead agent that hands out the work. A few helper agents each take their piece in their own git worktree, and one file with every task and its status keeps them all in sync. Your big task runs in parallel instead of one step after another, so you can set it up tonight and let it run while you sleep.

Follow for more AI news like this.

#claudecode #anthropic #aiagents #ai #coding

## Research

* Verdict: Not valid. I found no Anthropic "harness engineering paper" with the "11 days of work in under 29 hours" claim. Anthropic's real harness posts use different setups: planner/generator/evaluator, and parallel agents with no lead agent. The reel's lead-plus-worktrees setup is a generic pattern, not something from a specific paper.
* Checked: 2026-11-22 by claude-sonnet-5-5

### Resources

* [Harness design for long-running application development (Anthropic) (anthropic.com)](https://www.anthropic.com/engineering/harness-design-long-running-apps): guide, found by search, verified, medium confidence. Opened it. It is Anthropic's closest harness post, but it has no 11 days, 29 hours, lead agent or worktrees.
* [Building a C compiler with parallel Claudes (Anthropic) (anthropic.com)](https://www.anthropic.com/engineering/building-c-compiler): guide, found by search, verified, medium confidence. Opened it. It covers parallel agents with task lock files, but it uses no orchestrator and no worktrees, and it has no 29-hour figure.

### Already in IG saves

* Similar: Web: [Harness engineering: why the environment matters more (instagram.com)](https://instagram.com/p/DWC_I1IDURZ/) (`DWC_I1IDURZ`). Reel on harness engineering that cites Anthropic's two-agent long-running harness.
* Similar: Web: [Boris Cherny's 8 tips for mastering Claude Code (instagram.com)](https://instagram.com/p/DX9TVLojYTa/) (`DX9TVLojYTa`). Boris Cherny's tip to run parallel Claude instances in git worktrees.
* Similar: Web: [Fixing lazy AI agents with a task-checklist skill (instagram.com)](https://instagram.com/p/DcVSyBvvthb/) (`DcVSyBvvthb`). Worktree-based agent skill (Leonxlnx/unlazy) with a gates ledger file.

### Key steps

1. This is not from a specific paper, but the general pattern works: have a lead session split the task into independent pieces.
2. Create one git worktree per helper (git worktree add ../task1 -b task1) and run a Claude Code session in each.
3. Keep one shared tasks file (for example TASKS.md) with each task's status and owner, and have every agent update it.
4. Have the lead merge the finished branches and rerun the tests.

### Not found

I found no Anthropic paper or post containing "11 days" and "29 hours". The harness design post reports 6 hours at $200 for one run, and 3 hr 50 min at $124.70 for a later version. The C compiler post reports about 2,000 sessions over two weeks. I did not check the reel creator's profile.
