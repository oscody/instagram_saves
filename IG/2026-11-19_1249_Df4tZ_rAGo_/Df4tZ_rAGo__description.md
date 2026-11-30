---
shortcode: "Df4tZ_rAGo_"
url: "https://instagram.com/reel/Df4tZ_rAGo_/"
type: "Reel"
author: "githubsignals"
shared: "Nov 19, 2026, 12:49 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-11-22"
---

# Crucible: 3D engine driven by AI agents

Introduces Crucible, a JavaScript 3D engine built to be controlled by AI agents through a standard interface, where the agent sets up cameras, lighting, shadows and rendering while the user gives creative direction. The screens show the GitHub README and example renders and gallery scenes.

Written by claude-haiku-5-5.

## Source

* Link: codepawl/crucible

## Caption

Crucible: The 3D Engine for AI Agents

Your AI agent can now build, light, and render full 3D scenes in the browser, and it does the heavy lifting so you can just focus on the creative look. Crucible is a JavaScript 3D engine designed specifically to be driven by AI agents through a standard interface. Instead of you writing complex code to set up every camera and shadow, you tell the agent what you want, and it handles the technical details, showing you previews along the way. This is interesting because it removes the massive barrier between a text prompt and a working 3D environment.

Open source: codepawl/crucible

Follow for more open source project drops.

#AITools #AIAgents #3DModeling #3DRendering

## Research

* Verdict: Valid. The repo exists and matches the post. It is an MIT-licensed web 3D engine with an MCP server and Claude Code plugin that let agents build scenes and return previews.
* Checked: 2026-11-22 by claude-sonnet-5-5

### Resources

* [codepawl/crucible (github.com)](https://github.com/codepawl/crucible): repo, in the post, verified, high confidence. README describes a '3D engine that AI agents drive', with an MCP server, preview PNGs, MIT license, matching the post.

### Key steps

1. Requirements: Node.js 20.19 or later and a WebGL2 browser. The MCP server also needs a local Chrome.
2. Use it as a library: npm install @codepawlhq/crucible.
3. In code, build a list of parts (geometry, matrix, material), create a CrucibleRenderer on a canvas, and call render() with a camera eye and target.
4. For agents, start the MCP server with: npx crucible-mcp.
5. For Claude Code, run /plugin marketplace add codepawl/crucible, then /plugin install crucible@crucible.
6. Describe the scene you want. The agent writes a JSON scene recipe with lights, fog and GLB assets, then returns PNG previews and a four-view review grid.
7. Ask for stills or MP4 video renders when you are happy with the look.
