---
shortcode: "DfdBBafjmj2"
url: "https://instagram.com/reel/DfdBBafjmj2/"
type: "Reel"
author: "githubsignals"
shared: "Nov 16, 2026, 07:43 AM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-11-16"
---

# 3Dviz Pro Max: agent skill for 3D scenes

The post introduces 3Dviz Pro Max, an open-source agent skill that turns a one-sentence request into an interactive 3D scene with a coding assistant. It lists the skill's ten-step workflow and shows how to install it as a Claude Code plugin or a Codex skill folder.

Written by claude-haiku-5-5.

## What it teaches

1. Claude Code: run /plugin install 3dviz-pro-max@3dviz-pro-max
2. Codex: copy the whole skills/3dviz-pro-max folder into your skills directory
3. The skill's workflow runs in ten steps: 1 Intent, 2 Object reasoning, 3 Grounding, 4 Construction routing, 5 Quality targets, 6 First view, 7 Meaningful behavior, 8 Run and inspect, 9 Refine, 10 Honest report of what was built
4. Before finishing, the agent renders screenshots or frames of its scene and inspects them rather than assuming it worked

## Source

* Link: viettranx/3dviz-pro-max

## Caption

3Dviz Pro Max

Three D Viz Pro Max is the agent skill that turns a single sentence into an interactive three D scene. It works by giving your coding assistant a massive library of proven recipes and templates for Three.js and Blender, so it doesn't have to guess how to light or move things. The most surprising part is that it forces the AI to take actual screenshots of its own work before finishing, meaning it checks what is really on your screen instead of just claiming it worked. It handles everything from fantasy villages to complex physics simulations.

Open source: viettranx/3dviz-pro-max

Follow for more open source project drops.

#TextTo3D #Interactive3D #CreativeCoding  #Agents #ClaudeCode

## Research

* Verdict: Valid. The repo exists, is MIT-licensed, and matches the post's counts (223 recipes, 440 records, 22 kits, 37 studies) and its 10-step workflow. The install command shown in the post is only partly right.
* Checked: 2026-11-16 by claude-sonnet-5-5

### Resources

* [viettranx/3dviz-pro-max (github.com)](https://github.com/viettranx/3dviz-pro-max): repo, in the post, verified, high confidence. The README matches the post: 10-step workflow, 223 recipes, 22 kits, 440 records, 37 studies, a capture helper, and Claude Code and Codex install.

### Key steps

1. Claude Code: copy or symlink the whole skills/3dviz-pro-max/ folder into ~/.claude/skills/. Copying only SKILL.md won't work.
2. Claude Code alternative: run `claude --plugin-dir /path/to/3dviz-pro-max`. The `/plugin marketplace add viettranx/3dviz-pro-max` route is listed, but the author hasn't tested it.
3. Codex: put the same folder in a skill location your Codex version recognizes. Check that it shows in the session's skills, then name it in your first prompt.
4. Optional, for screen capture: `pip install playwright`, then `playwright install chromium`.
5. Optional: install Blender 4.2 LTS or newer.
6. Ask for a scene in one sentence. The agent follows the 10-step workflow and inspects its rendered frames before reporting.

### Not found

The post's exact command `/plugin install 3dviz-pro-max@3dviz-pro-max` isn't in the README summary I fetched. I didn't open the repo's plugin files to check it.
