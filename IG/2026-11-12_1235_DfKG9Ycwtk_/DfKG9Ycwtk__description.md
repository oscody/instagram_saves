---
shortcode: "DfKG9Ycwtk_"
url: "https://instagram.com/reel/DfKG9Ycwtk_/"
type: "Reel"
author: null
shared: "Nov 12, 2026, 12:35 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-11-12"
---

# 3D OS by Scenario: coding agent 3D studio

Promotes 3D OS by Scenario, described as an open-sourced set of 6 departments and 80 skills that runs inside Claude Code, Codex or Cursor. Shows a terminal session and lists departments such as Animation, Art, Modeling, Look Dev, Worlds and Pipeline.

Written by claude-haiku-5-5.

## Caption

Scenario just open-sourced an entire 3D studio. 

Introducing 3D OS by Scenario. It gives your coding agent 6 departments and 80 skills.

- Animation: rigging, motion from a video
- Art: previs, characters and creatures
- Modeling: image to 3D, weapons and vehicles
- Look Dev and Lighting: PBR materials, rendering
- Worlds: walkable 3D worlds, skyboxes, splat scenes
- Pipeline: retopology, UV baking, game-ready export
- Expert tools: Blender, Maya, ZBrush, Unreal, Unity, Godot and Roblox, right on your machine

From one sketch to a game-ready asset, each department hands off to the next.

Runs on Scenario, inside Claude Code, Codex or Cursor.

Follow @partnerinai for daily AI updates 

#3DOS #Scenario #ClaudeCode #Codex #Cursor #Blender #Unreal #Unity #GameDev #3DModeling #AITools #PartnerinAI

## Research

* Verdict: Partly valid. 3D OS is real and open source (MIT) and lives in scenario-labs/skills. The "6 departments, 80 skills" wording is launch marketing: the repo doesn't name the departments, and it holds about 85 core skills (mostly image, video and audio) plus about 87 expert-tool skills.
* Checked: 2026-11-12 by claude-sonnet-5-5

### Resources

* [scenario-labs/skills (3D OS by Scenario) (github.com)](https://github.com/scenario-labs/skills): repo, found by search, verified, high confidence. README opened: Scenario agent skills plus expert families for ZBrush, Blender, Maya, Unreal, Unity, Godot and Roblox, as in the post. It doesn't use the name '3D OS'; Scenario's launch tweet links this repo under that name.
* [Scenario launch post on X: Meet 3D OS by Scenario (x.com)](https://x.com/Scenario_gg/status/2117273548217524720): page, found by search, not opened, medium confidence. Search snippet matches the caption (6 departments, 80 skills). Not opened.
* [Scenario's 3D OS: counting the 80 skills (ai.thesatyajit.com)](https://ai.thesatyajit.com/articles/scenario-3d-os): page, found by search, not opened, medium confidence. Third-party skill count; search summary says the departments are a marketing grouping. Not opened.

### Key steps

1. Create a Scenario account or get an API key; the generation skills need it.
2. Connect the MCP server: claude mcp add --transport http scenario https://mcp.scenario.com/mcp, then sign in with OAuth or an API key.
3. Run npx skills add scenario-labs/skills to open the grouped picker. Nothing is preselected, so tick items before pressing enter.
4. Or install one skill: npx skills add scenario-labs/skills --skill scenario.
5. For expert tools, install the family (Blender, Maya, ZBrush, Unreal, Unity, Godot, Roblox) from the picker's Expert tools group.
6. Install the target app locally (e.g. Blender 5.2, Unity 6.3 LTS). The Blender skill also needs the Scenario for Blender extension.
7. Update later with npx skills update.

### Not found

The repo README doesn't use the name "3D OS" or the six department names. I didn't open the X post or the third-party skill-count article.
