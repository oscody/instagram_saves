---
shortcode: "DfqoqEYCWVk"
url: "https://instagram.com/reel/DfqoqEYCWVk/"
type: "Reel"
author: "githubsignals"
shared: "Nov 13, 2026, 02:16 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-11-13"
---

# Estella: open-source game engine for AI agents

A showcase of Estella, an open-source 2D/3D game engine whose visual editor an AI coding assistant can drive, with a C++ core compiled to WebAssembly. The post walks through the GitHub README, showing its feature list and sample scenes.

Written by claude-haiku-5-5.

## Source

* Link: esengine/estella

## Caption

Estella: The Game Engine That Hires Your AI

Estella is the game engine that lets your AI agent build the game for you. Most engines force you to click through menus to set up scenes, but this one turns its visual editor into a tool that AI can drive directly. You can connect a coding assistant and have it spawn objects, tweak settings, and even export a finished game while you watch. It runs on a fast C++ core compiled to WebAssembly, so it is quick everywhere, from web browsers to native mobile apps. The best part is that because the AI uses the same commands as you, every change is fully undoable if things go wrong.

Open source: esengine/estella

Follow for more open source project drops.

#AIGameDev #GameEngine #IndieGameDev #CodingAgents #ClaudeCode

## Research

* Verdict: Partly valid. The repo exists and matches: the editor works as an MCP server for AI agents, with undoable actions and a C++/WebAssembly core. But the editor is free, not open source, and the README gives two different tool counts (130+ and 65).
* Checked: 2026-11-13 by claude-sonnet-5-5

### Resources

* [esengine/estella (github.com)](https://github.com/esengine/estella): repo, in the post, verified, high confidence. The README matches the post: Apache-2.0, a C++ core compiled to WebAssembly, an MCP-driven editor, and undoable agent actions.

### Key steps

1. Download the editor (Windows or macOS) from estellaengine.com or the GitHub releases page.
2. Open the editor and click New Project. Enter a name and location. It starts with a default scene containing a Camera.
3. Connect an MCP-capable agent such as Claude Code or Cursor to the editor's MCP server. Check the README for the exact setup.
4. Ask the agent to create entities, edit component fields, enter play mode, take screenshots and export. Agent edits go through the same commands as the UI, so you can undo them.
5. Write systems in TypeScript (defineSystem, defineComponent, Query) and press F5 to preview.
6. Check licensing before you ship. Spine needs a separate license from Esoteric Software, and the editor is not open source.

### Not found

I did not open the MCP setup docs. I also did not check which of the two tool counts (130+ or 65) is right.
