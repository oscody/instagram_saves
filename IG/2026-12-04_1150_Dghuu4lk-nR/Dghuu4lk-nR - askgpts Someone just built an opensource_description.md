---
shortcode: "Dghuu4lk-nR"
url: "https://instagram.com/p/Dghuu4lk-nR/"
type: "Carousel"
author: "askgpts"
shared: "Dec 04, 2026, 11:50 AM"
described_by: "claude-haiku-5-5"
described_at: "2026-12-26"
---

# Forma: open-source Rust 3D engine for AI agents

The carousel announces Forma, an open-source 3D modelling engine written in Rust and built for AI agents, and lists its claimed speed, size, RAM and token gains over headless Blender. It also lists supported exports (GLB, STL, OBJ, STEP), MCP/CLI access and a GPL-3.0 license.

Written by claude-haiku-5-5.

## Source

* How to get it: Comment 'Forma' to get the GitHub repository link in DM

## Caption

askgpts Someone just built an open-source alternative to Blender's modelling engine that's 77x faster.

And it was built specifically for AI agents.

Meet Forma, a lightweight 3D modelling engine written entirely in Rust that allows AI agents to create complex 3D models without relying on heavy software or lengthy Blender Python scripts.

According to the project's own benchmarks, Forma delivers impressive performance improvements over headless Blender.

Here's what makes Forma special:

•Up to 77x faster 3D modelling workflows in reported tests. •Hundreds of times smaller than Blender. •Significantly lower RAM consumption. •Up to 15.5x fewer AI completion tokens. •Up to 100% benchmark pass rate. •Built-in MCP server for AI agents. •Supports GLB, STL, OBJ and STEP exports. •Completely free and open-source.

Unlike traditional 3D modelling software, Forma is designed around the needs of AI agents, making procedural modelling faster, more reliable and token-efficient.

It's not a complete replacement for Blender, but a specialised alternative to its headless modelling workflows.

We're entering an era where developers are building software not just for humans, but for AI agents themselves.

And Forma is a fascinating example of what that future could look like.

Comment 'Forma' to get the GitHub repository link directly in your DM.

#opensource #artificialintelligence #blender #aiagents #3dmodeling

{forma, blender, open source, github, github repository, artificial intelligence, ai agents, rust programming, 3d modelling, 3d modeling, ai tools, developer tools, open source software, blender alternative, headless blender, procedural modelling, mcp server, model context protocol, agentic ai, 3d design, software engineering, coding, programming, ai automation, generative ai, 3d engine, trending github repos, latest ai news, technology, askgpts}

## Research

* Verdict: Partly valid. The engine is real, free and GPL-3.0, now renamed from Forma to Sculta. The speed, size and token figures are the developer's own benchmarks, and the headline 77x and 15.5x are best cases (the README averages about 3.5x fewer completion tokens).
* Checked: 2026-12-26 by claude-sonnet-5-6

### Resources

* [Sculta (formerly Forma), wrong-nebula/sculta (github.com)](https://github.com/wrong-nebula/sculta): repo, found by search, verified, high confidence. The old wrong-nebula/forma address now resolves to this repo: a pure-Rust 3D modelling engine for AI agents with CLI and MCP, GLB/STL/OBJ/STEP export, GPL-3.0, created 2026-12-02.
* [Hands-on check of Forma's claims (Magica) (magica.com)](https://magica.com/news/forma-rust-headless-modeling-ai-agents): page, found by search, verified, medium confidence. Its test on one part found about 7x faster and about 6.5x less peak memory than Blender via the npm route, and it calls the 77x and 15.5x figures company-reported.

### Already in IG saves

* Similar: Web: [Procedura: open-source text-to-editable-3D model tool (instagram.com)](https://instagram.com/p/DdhgEIeAqzY/) (`DdhgEIeAqzY`). Procedura also lets an AI agent build editable 3D models from code (OpenSCAD), with an MCP install route.
* Similar: Web: [Claude builds 3D game worlds inside Blender (instagram.com)](https://instagram.com/p/DeqBxOIkfq0/) (`DeqBxOIkfq0`). MCP for Blender is the Blender-based way for an agent to model in 3D, which Sculta aims to replace for headless work.
* Similar: Web: [Crucible: 3D engine driven by AI agents (instagram.com)](https://instagram.com/p/Df4tZ_rAGo_/) (`Df4tZ_rAGo_`). Crucible is a 3D engine driven by AI agents over MCP, aimed at scenes and rendering more than modelling.
* Similar: Web: [Blender 3D product videos with Claude (instagram.com)](https://instagram.com/p/DfaV3s0DuSq/) (`DfaV3s0DuSq`). Covers Claude driving Blender through the Blender connector to make 3D product models and videos.

### Key steps

1. Try it without installing (needs Node): npx -y sculta-3d eval --strict --out part.glb script.sculta
2. Or install the native binary on Linux/macOS: curl -fsSL https://raw.githubusercontent.com/wrong-nebula/sculta/main/scripts/install.sh | sh (read the script first). Windows has a PowerShell script in scripts/; Cargo builds need Rust 1.82+.
3. Add it to an MCP client with command npx and args ["-y","-p","sculta-3d","sculta-mcp","--root","/path/to/project"]. --root limits file access to that folder.
4. The MCP server has four tools: eval, inspect, tx and export. See docs/agent-setup.md for agent setup.
5. Use --strict: an approximate boolean result then rolls back and exits with code 3.
6. For CAD work, check STEP output first: the Magica review says it uses flat faces, with no true cylinders or NURBS.

### Not found

I did not run Sculta or reproduce the benchmarks. I found no announcement explaining the rename, only the GitHub redirect and the Sculta-named releases. The DM link was not needed.
