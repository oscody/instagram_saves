---
shortcode: "DgKZEwcgZy2"
url: "https://instagram.com/reel/DgKZEwcgZy2/"
type: "Reel"
author: "colton.ai.dean"
shared: "Dec 30, 2026, 01:17 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-31"
---

# 3D robot agents for dashboards with Claude

The creator shows a dashboard with small 3D robot agents and compares a raw Tripo model with a textured version. The post also promotes Tripo with a sign-up code.

Written by claude-haiku-5-5.

## What it teaches

1. Let Claude write the code for the dashboard and leave the 3D modeling to a tool, since Claude handles code but is not a 3D artist.
2. Have Claude call Tripo to generate the 3D agent models.
3. Start with a raw generated model, then generate a version with textures for clean proportions and realistic surfaces.
4. Have Claude drop the finished textured model into the dashboard.

## Source

* How to get it: Comment "Tripo" on the post to receive the link (sent by comment)

## Research

* Verdict: Promo. The reel mainly sells Tripo with an invite code and a discount. The core workflow is real, since Tripo has an official connector that lets Claude Code generate and texture models, but the creator's dashboard and link aren't public.
* Checked: 2026-12-31 by claude-sonnet-5-6

### Resources

* [Tripo Studio MCP (official MCP server and skill) (github.com)](https://github.com/Tripo-Developer/Tripo-Studio-MCP): repo, found by search, verified, medium confidence. The README shows Claude Code can generate, texture, rig and export (including GLB) models through Tripo, which is the workflow described; the creator's own link is not public, so it may differ.
* [tripo-mcp (Blender-based MCP server) (github.com)](https://github.com/VAST-AI-Research/tripo-mcp): repo, found by search, not opened, low confidence. Search results describe an older alpha server that imports Tripo models through a Blender add-on; I did not open it.
* [Tripo Studio pricing and credits (tripo3d.ai)](https://www.tripo3d.ai/product-doc/studio/getting-started/pricing-credits): page, found by search, not opened, medium confidence. The search summary of this page lists a free plan with 200 credits a month and paid Pro, Max and Team tiers; I did not open it.

### Already in the vault

* Vault: `3. Resources/0. note idea draft/IG saves - AI game development posts.md`: Lists another reel (coding.stella) that uses Tripo for 3D characters; no connector or setup steps in the matching line.
* Vault: `ZAIHub/Vault knowledge library/IG playbook review sheet by claude.md`: Has unchecked items for Tripo game characters and props with Blender cleanup, and for a 3D asset generator plus coding agent.
* Vault: `ZAIHub/search - competition ideas by claude.md`: Names Tripo as an AI 3D generator for props and characters in an asset plan.
* Vault: `ZAIHub/chat gpt - animate four legs.md`: Notes Tripo's auto-rigging for four-legged models, with a Tripo blog link.

### Already in IG saves

* Same: Web: [Five AI tools: Denovo, Yapper, Shipper Max, Tripo, Pickle (instagram.com)](https://instagram.com/p/DYXIrpRSUJu/) (`DYXIrpRSUJu`). Lists Tripo as a text-to-3D tool in a five-tool roundup.
* Same: Web: [Combining Tripo and Astra for a 3D game (instagram.com)](https://instagram.com/p/Dd6PzfBs21L/) (`Dd6PzfBs21L`). Also generates characters in Tripo and leaves the code to an AI model, with an invite code and discount.
* Same: Web: [GPT-6 Astra builds full 3D fantasy game (instagram.com)](https://instagram.com/p/DdJ3WtSORK9/) (`DdJ3WtSORK9`). Tripo makes the 3D assets while an AI model writes the code, again as a Tripo promo.
* Similar: Web: [Hermes Agora: 3D command center for AI agents (instagram.com)](https://instagram.com/p/DaGJH0vO-Xt/) (`DaGJH0vO-Xt`). Shows AI agents as 3D characters in a command center (Hermes Agora, not yet released).
* Similar: Web: [AnyCreature: text-to-3D creature generator from a JSON spec (instagram.com)](https://instagram.com/p/DcOYjLqtQAv/) (`DcOYjLqtQAv`). Turns a text prompt into an animated, game-ready 3D model, another route to agent characters.

### Key steps

1. In Claude Code, run `/plugin marketplace add Tripo-Developer/Tripo-Studio-MCP`, then `/plugin install tripo-studio-mcp@tripo-studio`. The alternative is `npx skills add Tripo-Developer/Tripo-Studio-MCP --skill tripo-studio-mcp` (Node.js 22.20+). Use only one.
2. Add the server: `claude mcp add --transport http --scope user tripo https://msapi.tripo3d.ai/mcp` (from a search summary of Tripo's docs).
3. Run `claude mcp login tripo` and sign in to Tripo Studio in the browser. No API key is needed.
4. Test with a read-only request: list up to two of your model assets and two recent model tasks. Empty lists are fine on a new account.
5. Ask Claude to generate each agent from text or an image, then texture it (PBR maps are available).
6. Have Claude export as GLB and load it into the dashboard code. Rigging and retargeting are available if the robots need to move.
7. Watch credits: cost and texture resolution depend on your plan.

### Not found

The creator's link (sent only after commenting "Tripo") and dashboard code were not found. I couldn't verify the invite code (on screen as EESTV), the 500 free credits or the 60% off first month; my search turned up no source for them. Tripo's own help page returned 403.
