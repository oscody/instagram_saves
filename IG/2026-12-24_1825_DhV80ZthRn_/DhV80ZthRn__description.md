---
shortcode: "DhV80ZthRn_"
url: "https://instagram.com/reel/DhV80ZthRn_/"
type: "Reel"
author: "letazancode"
shared: "Dec 24, 2026, 06:25 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-25"
---

# Default AI vs Opus 5.6 with Lexicon MCP

The creator compares a Three.js underwater and forest scene built by default AI with one built by Opus 5.6 using his Lexicon MCP tool, and points viewers to side-by-side case studies on his site. The setup link is offered only by comment.

Written by claude-haiku-5-5.

## Source

* Link: letazancode.com/case-studies
* How to get it: Case studies are on the site listed in the post. The free Lexicon MCP setup link is sent only if you comment MCP.

## Caption

Same idea. Default AI vs Opus 5.6 with my MCP

Comment MCP and I'll send you the free setup link.

#ai #mcp #threejs

## Research

* Verdict: Partly valid. Lexicon MCP is real, free and publicly set up, so no comment is needed. The before/after is not a fair test: the site shows the Lexicon build had a different brief, about 8 hours instead of 18 minutes, extra review passes and a different engine (Babylon.js vs Three.js).
* Checked: 2026-12-25 by claude-sonnet-5-6

### Resources

* [Lexicon MCP setup page (letazancode.com)](https://letazancode.com/mcp): tool, found by search, verified, high confidence. Reached from the case-studies page's 'Set up Lexicon MCP' link; it gives free one-command setup for Claude Code, Codex and other agents. The server itself was not connected or tested.
* [Case study: Wildbound without and with Lexicon MCP (letazancode.com)](https://letazancode.com/case-studies): page, in the post, verified, high confidence. The page named in the post compares both builds, with play links, about 18 minutes against about 8 hours.

### Already in IG saves

* Similar: Web: [Open-sourced Three.js game dev skills for isometric RPGs (instagram.com)](https://instagram.com/p/DbORY7-OLjT/) (`DbORY7-OLjT`). Open-source game-development skills (MengTo/Skills) that guide an agent building Three.js games, including camera, VFX and combat.
* Similar: Web: [3Dviz Pro Max: agent skill for 3D scenes (instagram.com)](https://instagram.com/p/DfdBBafjmj2/) (`DfdBBafjmj2`). 3Dviz Pro Max is an open-source agent skill for 3D scenes that also makes the agent screenshot and check its own work.
* Similar: Web: [Open-source skill turns images into three.js cinematic scenes (instagram.com)](https://instagram.com/p/Dg9sZJkjK7l/) (`Dg9sZJkjK7l`). An open-source agent skill that supplies lighting, post-processing and look-dev technique for better Three.js scenes.

### Key steps

1. Claude Code: run `claude mcp add --transport http --scope user lexicon https://letazancode.com/api/mcp`
2. Codex: run `codex mcp add lexicon --url https://letazancode.com/api/mcp`
3. Other agents: add https://letazancode.com/api/mcp as a Streamable HTTP server named `lexicon`, with authentication off. No account or download is needed.
4. Check the connection with the prompt: `Get the web-design pack from Lexicon.`
5. To get closer to the demo, describe the feeling you want (the site's example: "I want to feel the weight of every wingbeat"), then have the agent run several review passes, including a blind visual review.
6. It is a third-party remote server whose text goes into your agent's context, so review what it returns before letting the agent act on it.

### Not found

The '240 design techniques' figure is not stated on the pages opened. No GitHub repo or source code is linked. The server was not connected and the two builds were not played.
