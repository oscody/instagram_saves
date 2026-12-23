---
shortcode: "DhPMQi0xO18"
url: "https://instagram.com/reel/DhPMQi0xO18/"
type: "Reel"
author: "shanecodes.mp4"
shared: "Dec 22, 2026, 11:19 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-23"
---

# Free open-source game dev skills for AI agents

A promo reel for an open-source pack of 82 game development skills for AI agents, covering engines like Unity, Unreal, Godot and Roblox. It shows a single terminal install command (the end of it is hidden by a sticker) and says that a router picks the engine and skills for your task.

Written by claude-haiku-5-5.

## What it teaches

1. Install the skill pack with one terminal command (the screen shows an npx skills add gamedev-skills command, cut off on screen).
2. Ask your AI agent for the game you want in plain words; it starts building from that request.
3. You don't pick a skill yourself: the router chooses the engine and the skills that fit your task.

## Source

* How to get it: Comment GAME on the post

## Caption

82 game dev skills for your AI agent

This gives your AI agent 82 specialized game skills.

Unity, Unreal, Godot, Roblox, and more engines.

Just ask for the game you want and it starts building.

The router picks your engine, or the skills that fit your task, so you never name a skill yourself.

One command installs it.

Free and open source, Apache 2.0.

Comment GAME and I will send you the link and setup.
Follow for more AI tools.
#gamedev #AI #ClaudeCode #opensource #indiegamedev

## Research

* Verdict: Partly valid. The repo exists and matches: 82 skills, 12 engines, Apache-2.0, and a router. The reel's hype is overstated. "Beats GTA 6" and "build AAA games" are exaggerations, and the 98.7% figure isn't on the README, which gives 96.85% and 99.21%.
* Checked: 2026-12-23 by claude-sonnet-5-5

### Resources

* [gamedev-skills/awesome-gamedev-agent-skills (github.com)](https://github.com/gamedev-skills/awesome-gamedev-agent-skills): repo, found by search, verified, high confidence. The README lists 82 skills across 12 engines (Godot, Unity, Unreal, Roblox and others), Apache-2.0, a router and the npx skills add command. It shows 17.6k stars.

### Already in IG saves

* Same: Web: [74 game-dev agent skills with one install (instagram.com)](https://instagram.com/p/De8q9xDETx-/) (`De8q9xDETx-`). Same link: gamedev-skills/awesome-gamedev-agent-skills.

### Key steps

1. Check that Node.js 22.20 or later is installed.
2. In your project folder, run: npx skills add gamedev-skills/awesome-gamedev-agent-skills -y (add --list to preview).
3. Add this line to CLAUDE.md, or to AGENTS.md or GEMINI.md: "For any game-development task, load the `router` skill first and follow the skill it points to."
4. Start a new chat. If no skill loads, type /router or /game-loop (Claude Code, Cursor) or $router (Codex).
5. Describe the game you want. The router detects your engine from project.godot or *.uproject and loads only the skills it needs.
6. Alternative for Claude Code: claude plugin marketplace add gamedev-skills/awesome-gamedev-agent-skills, then claude plugin install gamedev@awesome-gamedev-agent-skills.
