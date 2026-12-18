---
shortcode: "Dg9IlKuh1BK"
url: "https://instagram.com/reel/Dg9IlKuh1BK/"
type: "Reel"
author: "benkimball.ai"
shared: "Dec 15, 2026, 05:49 AM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-16"
---

# Claude Code Projects update: multi-agent workflows

Overview of a Claude Code Projects update: each project gets a coordinator that splits one big objective across agents (called Threads) that share memory and can run different models and thinking levels. The post also shows a model-choice guide, with Opus for hard work and Haiku or Sonnet for easy tasks like renaming 200 files.

Written by claude-haiku-5-5.

## What it teaches

1. Give Claude one large objective per project instead of many separate tasks, and the project coordinator will create agents (Threads) to work on the parts at the same time.
2. Agents in a project share memory, so information one agent finds does not need to be re-explained to the others.
3. Assign a model and thinking level to each agent based on the work.
4. Use Haiku (lightest, fastest, cheapest) or Sonnet for easy, mundane tasks.
5. Save Opus (deepest thinking, most tokens) for hard tasks that need a lot of AI reasoning.

## Source

* How to get it: Comment the word 'free' to get the setup link (sent by comment)

## Caption

One big goal. Multiple AI agents. All working at the same time. 🤯 Claude Code Projects can split your task across agents that share memory, use different AI models, and even have their own thinking levels. This could completely change how you build with AI. Wait until the end! #ClaudeCode #AIAgents #AITools #Coding #AIAutomation

## Research

* Verdict: Valid. The feature is real: Anthropic's docs and announcement describe a coordinator that splits work into parallel threads with shared project memory and a choice of model and effort. It is a public beta announced September 17, 2026 (not brand new when shared), and the model setting is a default for new threads that you override per task or per running thread.
* Checked: 2026-12-16 by claude-sonnet-5-5

### Resources

* [Claude Code docs: Let Claude coordinate ongoing work with Projects (code.claude.com)](https://code.claude.com/docs/en/projects): guide, found by search, verified, high confidence. Official setup guide covering the coordinator, parallel threads, project memory and the model and effort settings the reel describes.
* [Projects redesigned: from folder to conversation (Anthropic announcement) (claude.com)](https://claude.com/resources/articles/projects-redesigned): page, found by search, verified, high confidence. Dated September 17, 2026; describes the coordinator, threads, shared memory and model and effort choice.

### Already in IG saves

* Similar: Web: [Fable 5 orchestrates GPT-5.6 with a /route loop (instagram.com)](https://instagram.com/p/DaojVuSNKno/) (`DaojVuSNKno`). Splits work across models in Claude Code, with a stronger orchestrator planning and reviewing while another model builds.
* Similar: Web: [Nine Claude Code tips for agent teams (instagram.com)](https://instagram.com/p/DejwNU7sKwd/) (`DejwNU7sKwd`). Runs a Claude Code agent team where you talk to one lead agent that handles the others, using git worktrees and handoff files instead of Projects.

### Key steps

1. Check access: Projects is a public beta on Pro, Max, Ultra, Team and Enterprise. Look for Projects in the sidebar at claude.ai/code or the desktop app's Code tab (check the More menu). Pro and Max rollout is gradual, with a waitlist at claude.com/form/projects.
2. Select New project, name it, optionally add a goal, repositories and files, and leave the Project coordinator toggle on if it appears.
3. Write project instructions, the brief every thread starts from: target branch, how to check work, and what needs your approval.
4. In Project settings > General, set the coordinator model, and the model and effort level for new threads.
5. For an easy task, say "Do this task with a smaller model", or change a running thread's model picker.
6. Describe the work in the project chat. To stay in control, say "Propose threads and wait for my go-ahead before starting them" and "Run at most two threads at a time".
7. Ask Claude to remember requirements, decisions and pitfalls in project memory. claude.ai memory must be on.
8. Watch usage: parallel threads hit plan limits faster. Send one small task first and review how the thread reports back.

### Not found

The creator's setup link, sent only after commenting "free". I found no public copy from the creator; the official docs cover the setup.
