---
shortcode: "DgqII0BBqzl"
url: "https://instagram.com/reel/DgqII0BBqzl/"
type: "Reel"
author: "sourcetms"
shared: "Dec 08, 2026, 02:23 AM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-24"
---

# AI habits of sharp builders right now

The creator lists habits they see among skilled builders using AI coding tools, from remote-coding setups to teams of bots. On screen are the T3 Code site and the Agent Trace spec page.

Written by claude-haiku-5-5.

## What it teaches

1. Connect old devices into a small network with Tailscale so you can push commits from your phone, using tools such as T3 Code.
2. Have the AI report results back as screenshots and videos you can open on your phone, instead of needing to reach localhost in your local environment.
3. Back up all traces: prompts, the harness and environment used, and what you were trying to do, so you keep a history.
4. Run maintenance prompts as overnight or weekly automations, for example updating old dependencies, keeping accessibility standards across repos and sites, and keeping things stable and crash-free.
5. Move from single prompts to bots that work together as a team on your behalf, such as a group of Grok bots or a group of Devin bots.

## Source

* How to get it: comment 'guide' (the creator says an automation will send the full list)

## Caption

The AI habits I keep seeing from the sharpest builders right now.

Old devices on a Tailscale network so they can ship from their phone with tools like T3 Code. AI that reports back with screenshots and videos instead of localhost. Every trace backed up. Maintenance prompts running overnight. And bots that work together as a team.

Comment "guide" and I'll have an automation send you the full list.

## Research

* Verdict: Partly valid. The tools on screen are real and support the phone, Tailscale and agent-team habits. That these are what the sharpest builders do is the creator's opinion with no evidence, and the full list is only sent after commenting "guide".
* Checked: 2026-12-24 by claude-sonnet-5-6

### Resources

* [T3 Code (pingdotgg/t3code) (github.com)](https://github.com/pingdotgg/t3code): repo, found by search, verified, high confidence. Its README calls it an open-source control plane for coding agents, matching the on-screen headline, and lists phone apps and Tailscale access.
* [T3 Code remote access guide (raw.githubusercontent.com)](https://raw.githubusercontent.com/pingdotgg/t3code/main/docs/user/remote-access.md): guide, found by search, verified, high confidence. Gives the steps for pairing a phone to a host over Tailscale, which is the post's first habit.
* [Agent Trace spec (v0.1.0 RFC, January 2026) (agent-trace.dev)](https://agent-trace.dev): page, found by search, verified, high confidence. Title and January 2026 date match the on-screen page; it records which code was AI-written and does not define where traces are stored.
* [Claude Code docs: Orchestrate teams of Claude Code sessions (code.claude.com)](https://code.claude.com/docs/en/agent-teams): guide, found by search, verified, high confidence. The page title and subtitle match the on-screen text about orchestrating and coordinating teams of Claude Code sessions.

### Already in the vault

* Vault: `ZAIHub/claude - Telegram and Remote Control access on the Pi 2026-11-17.md`: Ways to reach Claude Code on the Pi from a phone (Remote Control and Telegram), marked as not yet set up; it does not cover T3 Code.

### Already in IG saves

* Similar: Web: [Nine Claude Code tips for agent teams (instagram.com)](https://instagram.com/p/DejwNU7sKwd/) (`DejwNU7sKwd`). Tips for running a Claude Code agent team, including overnight runs with decisions logged for review.
* Similar: Web: [Cross-machine semantic search over coding agent transcripts (instagram.com)](https://instagram.com/p/Df5IvwcDzjb/) (`Df5IvwcDzjb`). Uses cass to index coding agent session logs across machines over Tailscale, which does the trace-backup habit.
* Similar: Web: [Meet the Grok Bot software team (instagram.com)](https://instagram.com/p/DfFsY3aA91z/) (`DfFsY3aA91z`). Shows a team of Grok Bots building an app in the cloud, the post's bots-as-a-team habit.
* Similar: Web: [Claude Code Projects update: multi-agent workflows (instagram.com)](https://instagram.com/p/Dg9IlKuh1BK/) (`Dg9IlKuh1BK`). Claude Code Projects splits one objective across coordinated agents with shared memory.

### Key steps

1. Install T3 Code on the host: `curl -fsSL https://t3.codes/install.sh | sh` (or `npx t3@latest`), with at least one agent signed in, such as `claude auth login` or `codex login`.
2. Put the host and phone on the same tailnet and enable MagicDNS and HTTPS certificates. On Linux, also grant the Tailscale operator permission.
3. On the host run `t3 serve --tailscale-serve`, then `t3 pair --tailscale` in a second terminal.
4. Scan the QR code with the T3 Code phone app. Keep the host awake, and treat pairing codes like passwords.
5. For Claude Code agent teams (experimental), set `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` in settings.json or the environment.
6. Ask for the team in plain language, for example "Spawn three teammates to review PR #142" with one each on security, performance and tests.
7. Start with 3 to 5 teammates and give each separate files. Token use rises with each one.

### Not found

The creator's "guide" list is sent only after commenting, and two searches found no public copy. I found or checked no specific resource for the screenshot and video reporting, trace backup or overnight maintenance prompt habits.
