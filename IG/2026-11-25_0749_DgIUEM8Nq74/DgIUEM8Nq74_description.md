---
shortcode: "DgIUEM8Nq74"
url: "https://instagram.com/reel/DgIUEM8Nq74/"
type: "Reel"
author: "decode.dani"
shared: "Nov 25, 2026, 07:49 AM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-27"
---

# Claude Code rabbit hole: 25 commands explained

A tiered walkthrough of 25 Claude Code slash commands, from entrance to bottom, with a one-line description of each. The post closes by picking three to learn first: /rewind, /btw and /autofix-pr.

Written by claude-haiku-5-5.

## What it teaches

1. Entrance: /help shows every command; /init writes your CLAUDE.md; /clear starts a fresh chat; /model switches the model; /compact shrinks a long chat so you can keep going.
2. Tunnel: /resume reopens an old chat; /rewind takes you back to an earlier point; /plan makes a plan before it edits anything; /usage shows what you've spent; /context shows what's filling Claude's memory.
3. Den: /memory edits what Claude remembers about you; /permissions chooses what Claude can do without asking; /hooks runs your own code on Claude's actions; /skills lists your skills; /btw asks a side question without messing up the chat.
4. Pitch black: /loop repeats a job on a timer; /sandbox locks Claude in a safe box; /branch tries another path and keeps the original chat; /remote-control drives the session from claude.ai; /security-review checks your changes for security holes.
5. The bottom: /teleport pulls a cloud session onto your computer; /batch splits one big change into many parts that run at once; /autofix-pr fixes your PR when checks fail; /ultrareview is a deep code review by many agents in the cloud; /heapdump takes a memory snapshot for hunting bugs.
6. Start with three: use /rewind to go back when Claude breaks something; use /btw to ask side questions while Claude keeps the main job; use /autofix-pr to push code and come back to green checks.

## Caption

The Claude Code rabbit hole: 25 commands, entrance to bottom. How far down are you? 🕳️

Most people never get past /clear and /model. Here are all 25, and what each one does 👇

🌱 Entrance
• /help: shows every command
• /init: writes your CLAUDE.md for you
• /clear: starts a fresh chat
• /model: switches the model
• /compact: shrinks a long chat so you can keep going

🪨 Tunnel
• /resume: reopens an old chat
• /rewind: takes you back to an earlier point
• /plan: makes a plan before it edits anything
• /usage: shows what you’ve spent
• /context: shows what‘s filling Claude’s memory

🏚️ Den
• /memory: edit what Claude remembers about you
• /permissions: choose what Claude can do without asking
• /hooks: your own code that runs on Claude‘s actions
• /skills: lists your skills
• /btw: ask a side question without messing up the chat

🌑 Pitch black
• /loop: repeats a job on a timer
• /sandbox: locks Claude in a safe box
• /branch: tries another path and keeps the original chat
• /remote-control: drive the session from claude.ai
• /security-review: checks your changes for security holes

🔥 The bottom
• /teleport: pulls a cloud session onto your computer
• /batch: splits one big change into many parts that run at once
• /autofix-pr: fixes your PR by itself when checks fail
• /ultrareview: a deep code review by many agents in the cloud
• /heapdump: a memory snapshot for hunting bugs

If I had to pick 3 to learn tonight:

1️⃣ /rewind. When Claude breaks something, go back like it never happened.
2️⃣ /btw. Ask anything on the side, and Claude never loses track of the main job.
3️⃣ /autofix-pr. Push your code, walk away, and come back to green checks.

Save this for the next time you open Claude Code.

Comment how far you got 👇

Follow @decode.dani for part two and more from 🦊

#claude #claudecode #aicoding #anthropic

## Research

* Verdict: Valid. All 25 commands are in the official Claude Code command reference and do roughly what the post says. Some lines are simplified: /autofix-pr needs setup and does not guarantee green checks, and /ultrareview is now an alias of /code-review ultra, which is paid after 3 free runs.
* Checked: 2026-12-27 by claude-sonnet-5-6

### Resources

* [Claude Code commands reference (official) (code.claude.com)](https://code.claude.com/docs/en/commands): guide, found by search, verified, high confidence. Opened it; all 25 commands in the post are listed with matching descriptions.
* [Checkpointing docs (/rewind) (code.claude.com)](https://code.claude.com/docs/en/checkpointing): guide, found by search, verified, high confidence. Opened it; it covers /rewind, one of the post's top three, including what it cannot undo.
* [Interactive mode docs (/btw side questions) (code.claude.com)](https://code.claude.com/docs/en/interactive-mode): guide, found by search, verified, high confidence. Opened it; it says /btw runs without interrupting the main turn and has no tool access.
* [Cloud sessions docs: auto-fix pull requests (/autofix-pr, /teleport) (code.claude.com)](https://code.claude.com/docs/en/claude-code-on-the-web#auto-fix-pull-requests): guide, found by search, verified, high confidence. Opened it; it describes /autofix-pr watching a PR for CI failures and review comments, and requires the Claude GitHub App.

### Already in the vault

* Vault: `ZAIHub/Vault knowledge library/Curriculum - coding agents and agent skills by claude.md`: Module M6 teaches checkpoints and /rewind, with a practice task; the plan also covers memory, permissions, hooks and skills.
* Vault: `3. Resources/0. note idea draft/educative - Claude Code Workflows and Tools.md`: Course notes on /init, /compact and /clear, and when to use each.
* Vault: `ZAIHub/claude - Telegram and Remote Control access on the Pi 2026-11-17.md`: Remote Control access to the Pi (matched by search; I did not read it).

### Already in IG saves

* Same: Web: [Trim outdated CLAUDE.md rules with /doctor (instagram.com)](https://instagram.com/p/DefIicBgCiv/) (`DefIicBgCiv`). Same link: Claude Code commands reference (official).
* Same: Web: [Five Claude Code features, countdown from #5 (instagram.com)](https://instagram.com/p/DfS0h0Nqyi4/) (`DfS0h0Nqyi4`). Same link: Claude Code commands reference (official).
* Similar: Web: [Claude Code setup and workflow tips carousel (instagram.com)](https://instagram.com/p/DbwmInXHFgH/) (`DbwmInXHFgH`). A Claude Code setup and workflow tips list with other built-in commands such as /terminal-setup, /theme and /install-github-app.
* Similar: Web: [Eight Claude Code tips from its creator's talk (instagram.com)](https://instagram.com/p/Dcwk8hBGDvv/) (`Dcwk8hBGDvv`). Claude Code tips that use several of the same commands: /init, /context, plan mode and /batch.

### Key steps

1. Type / in Claude Code to see the commands available to you; some depend on plan, platform or version. /heapdump is hidden, so type it in full.
2. /rewind (or Esc twice on an empty prompt): pick a prompt, then restore code, conversation or both.
3. /rewind limits: files changed only by Bash commands and most subagent edits are not restored, so keep using git.
4. /btw <question>: answers only from what is already in the conversation, with no tools. Use a subagent to find out something new.
5. /autofix-pr: first install the Claude GitHub App and gh, and have cloud access. Run it on the PR's branch, optionally with limits such as `/autofix-pr only fix lint and type errors`.
6. Before using auto-fix, check for comment-triggered automation: Claude can reply on PRs as you, which may start deploys or privileged jobs.
7. For deep review, use /code-review ultra. Pro, Max and Ultra plans get 3 free runs, then it needs usage credits.
8. Do not share the .heapsnapshot file from /heapdump: it holds your full conversation and credentials.

### Not found

I did not run the commands; the check is against current official docs only. I did not search for the creator's promised part two.
