---
shortcode: "DhH8MMeoh3G"
url: "https://instagram.com/reel/DhH8MMeoh3G/"
type: "Reel"
author: "nsaraev.hq"
shared: "Dec 19, 2026, 09:38 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-19"
---

# 20 free GitHub repos for building 3D games with Codex

The post presents a set of 20 free GitHub repos that, with about 800,000 combined stars, can be used to have Codex build 3D games. It names five of them and their roles, and shows the mcp-for-blender repo card.

Written by claude-haiku-5-5.

## What it teaches

1. Give Codex the list of 20 free GitHub repos.
2. Codex installs only the repos your game actually needs.
3. Use three.js to make 3D worlds with lighting and reflections in a web page.
4. Use Rapier.js to add real physics so objects crash, fall, and bounce.
5. Use Blender MCP (mcp-for-blender) to have an LLM create your own 3D models in Blender.
6. Use Colyseus to turn the game into a multiplayer game that friends can join in the browser.
7. Use Playwright to play the game in Chrome automatically, find what is broken, and fix it.

## Source

* Link: github.com/ahujasid/mcp-for-blender

## Caption

Codex can build entire 3D games once you give it these 20 free GitHub repos.

Together they have over 800,000 stars on GitHub, and you only need a few of them to start.

three.js makes the 3D worlds, Rapier.js adds real physics, Blender MCP makes your own 3D models, Colyseus turns your game into a multiplayer game, and Playwright plays your game in Chrome to find and fix what is broken.

Give Codex the list and it installs only what your game actually needs.

Follow for more AI news like this.

#codex #gamedev #threejs #github #ai

## Research

* Verdict: Partly valid. The Blender MCP repo is real and matches the on-screen card. The post's list of 20 repos is never shown, and I found no public copy. Five of the repos are named in the post. The "GPT 6.3 Astra" model name in the transcript looks like a transcription error or a made-up name.
* Checked: 2026-12-19 by claude-sonnet-5-5

### Resources

* [MCP for Blender (ahujasid/mcp-for-blender, formerly blender-mcp) (github.com)](https://github.com/ahujasid/blender-mcp): repo, in the post, verified, high confidence. The README description, "Community plugin to control Blender 3D with any LLM of your choice", matches the card on screen. It shows about 40.1k stars and 3.8k forks (the card shows 39.9k and 3.7k). The post's own link github.com/ahujasid/mcp-for-blender is the repo's new name, and the old URL redirects to it.

### Already in IG saves

* Same: Web: [Blender robot model built with Opus 5.5 (instagram.com)](https://instagram.com/p/Ddp8_uQGW5-/) (`Ddp8_uQGW5-`). Same link: MCP for Blender (ahujasid/mcp-for-blender, formerly blender-mcp).
* Same: Web: [Claude builds 3D game worlds inside Blender (instagram.com)](https://instagram.com/p/DeqBxOIkfq0/) (`DeqBxOIkfq0`). Same link: MCP for Blender (ahujasid/mcp-for-blender, formerly blender-mcp).
* Same: Web: [Five free AI plugins for building 3D worlds (instagram.com)](https://instagram.com/p/Dg9Xu1vv-ni/) (`Dg9Xu1vv-ni`). Same link: MCP for Blender (ahujasid/mcp-for-blender, formerly blender-mcp).

### Key steps

1. Run the one-line installer from the README, or run `uvx mcp-for-blender setup` if you already have uv. It needs Blender 3.0+ and Python 3.10+.
2. Manual route: add the server to your MCP client. For Claude Code the command is `claude mcp add blender uvx mcp-for-blender`. Codex and other clients use similar config entries.
3. Install the addon with `uvx mcp-for-blender install-addon`.
4. In Blender, go to Edit → Preferences → Add-ons and enable "Interface: MCP for Blender".
5. In the 3D viewport, press N, open the MCP for Blender tab, and click Start MCP Server.
6. Restart your MCP client and ask it to build a model. Run only one MCP client at a time.

### Not found

The post's full list of 20 repos was not found. Only three.js, Rapier.js, Blender MCP, Colyseus and Playwright are named, and I did not open the other four. I did not check the 800k combined stars claim.
