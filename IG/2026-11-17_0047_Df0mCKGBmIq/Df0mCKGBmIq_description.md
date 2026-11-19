---
shortcode: "Df0mCKGBmIq"
url: "https://instagram.com/reel/Df0mCKGBmIq/"
type: "Reel"
author: "benkimball.ai"
shared: "Nov 17, 2026, 12:47 AM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-11-17"
---

# CLI-Anything: Connecting Apps to Claude Code

The creator presents the CLI-Anything GitHub repo as a way for Claude Code to control software without an MCP integration, and shows a demo where Claude built a CLI tool to pair with smart glasses. The on-screen text shows the repo at github.com/HKUDS/CLI-Anything.

Written by claude-haiku-5-5.

## What it teaches

1. Ask Claude Code to build a CLI tool for the device or app you want to control, instead of setting up an MCP integration or connector.
2. Use the generated CLI tool to connect Claude to that software (the demo used it to pair smart glasses).

## Source

* Link: github.com/HKUDS/CLI-Anything
* How to get it: The repo link is sent by comment: comment the word "free" on the post.

## Caption

Wait Until The End! This ONE Claude AI Skill Connects Almost ANY App to Claude 🤯 Automate Your Workflow With AI! #ClaudeAI #ClaudeSkills #AITools #AIAutomation #ClaudeCode AppIntegrations AutomationTools AIProductivity TechTips ContentCreator ArtificialIntelligence AITutorial

## Research

* Verdict: Partly valid. The repo HKUDS/CLI-Anything is real and does generate CLIs so agents can drive software. "Killed MCPs" is hype, and the creator admits MCPs aren't dead. The smart-glasses demo wasn't checked.
* Checked: 2026-11-17 by claude-sonnet-5-5

### Resources

* [CLI-Anything (HKUDS) (github.com)](https://github.com/HKUDS/CLI-Anything): repo, in the post, verified, high confidence. Opened the repo. It is 'Making ALL Software Agent-Native', with a 7-phase CLI generator, a Claude Code plugin and CLI-Hub, Apache-2.0, about 59k stars.

### Key steps

1. Needs Python 3.10+.
2. Claude Code: run /plugin marketplace add HKUDS/CLI-Anything
3. Then run /plugin install cli-anything
4. Generate a CLI for an app with /cli-anything ./gimp (a path or repo of the target software).
5. Install the result: cd gimp/agent-harness && pip install -e .
6. Check it with: cli-anything-gimp --help (add --json for agent-friendly output).
7. Or use ready-made CLIs: pip install cli-anything-hub, then cli-hub search <name> and cli-hub install <name>.
8. Optional skill for other agents: npx skills add HKUDS/CLI-Anything --skill cli-hub-meta-skill -g -y

### Not found

The smart-glasses demo wasn't verified. Nothing in the repo was checked for glasses support. No comment-gated content is needed because the repo is public.
