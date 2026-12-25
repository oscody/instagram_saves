---
shortcode: "DgbhHpAOuI2"
url: "https://instagram.com/reel/DgbhHpAOuI2/"
type: "Reel"
author: "wasdengine"
shared: "Dec 24, 2026, 01:53 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-25"
---

# Code-written vs ready-made fight animations in WASD Engine

A side-by-side comparison of the same AI-generated medieval sword fight: one version uses poses hand-written in code, the other uses a MakeHuman body that takes about 30 ready-made motion clips (sword swings, shield block, dodge roll, hit reactions). The post promotes MakeHuman as built into the open-source WASD Engine.

Written by claude-haiku-5-5.

## Source

* Link: https://wasdengine.com

## Caption

Ready-made animations to plug into Fable 5.2 (Non AI Slop Game Characters)

Both of these fights came from the same AI and the same prompt, but one of them was written out in code while the other is a MakeHuman body, so Fable 5.2 could easily drop in about 30 ready-made animations.

MakeHuman comes built into WASD Engine, which is open source, so you can try this yourself: https://wasdengine.com

Link is in my bio!

#gamedev #aigamedev #makehuman #gameanimation #indiedev #godot #claude

## Research

* Verdict: Valid. WASD Engine is real, free and GPL-3.0, and it bundles MakeHuman (the MPFB add-on) plus Quaternius animation libraries. The ready-made clips come from those libraries, not from MakeHuman itself, and I found no public copy of the prompt or fight scene to reproduce the comparison.
* Checked: 2026-12-25 by claude-sonnet-5-6

### Resources

* [WASD Engine (website) (wasdengine.com)](https://wasdengine.com): tool, in the post, verified, high confidence. The post's link; the site lists the MPFB (MakeHuman) add-on and two Quaternius animation packs with 87 clips.
* [WASDEngine/WASD-Engine (github.com)](https://github.com/WASDEngine/WASD-Engine): repo, found by search, verified, high confidence. Linked from the site; the repo page describes an AI game harness for Godot 4 and Blender with MakeHuman and the animation libraries, under GPL-3.0.
* [WASD Engine download page (wasdengine.com)](https://wasdengine.com/download/): page, found by search, verified, high confidence. Offers macOS (Apple silicon, macOS 13+) and 64-bit Windows builds.
* [Quaternius Universal Animation Library (quaternius.com)](https://quaternius.com/packs/universalanimationlibrary.html): product, found by search, verified, medium confidence. Named on the WASD site as a bundled clip source; CC0, with only part of the kit free. The post doesn't say which clips the fight uses.
* [Quaternius Universal Animation Library 2 (quaternius.com)](https://quaternius.com/packs/universalanimationlibrary2.html): product, found by search, verified, medium confidence. The second bundled pack, with melee combos; CC0, with only part of the kit free.
* [MPFB (MakeHuman for Blender) (static.makehumancommunity.org)](https://static.makehumancommunity.org/mpfb.html): tool, found by search, not opened, high confidence. The WASD site links it as the MakeHuman add-on; I didn't open it.

### Already in the vault

* Vault: `ZAIHub/chat gpt - animate four legs.md`: Quaternius (CC0 animated animals) and Mesh2Motion as free animation sources; nothing on WASD Engine or MakeHuman.
* Vault: `2. Areas/VR Work/3d assets.md`: Has a Mixamo link, another source of ready-made animations; nothing on WASD Engine.

### Already in IG saves

* Similar: Web: [Top 5 Free Asset Websites for Game Development (instagram.com)](https://instagram.com/p/Dbu2kBzBcf8/) (`Dbu2kBzBcf8`). Lists Mixamo and other free asset sites for ready-made character animations.
* Similar: Web: [Free open-source AI game studio on GitHub (instagram.com)](https://instagram.com/p/Dgng-ZIyQNA/) (`Dgng-ZIyQNA`). An open-source setup for building games with AI agents.
* Similar: Web: [Charbaby: photos to rigged 3D characters locally (instagram.com)](https://instagram.com/p/DhGNFa4AAt3/) (`DhGNFa4AAt3`). charbaby makes rigged game characters and also relies on MPFB2 in Blender.
* Similar: Web: [AI-generated 3D game animation pipeline with verification loop (instagram.com)](https://instagram.com/p/DhKGl6-v15O/) (`DhKGl6-v15O`). Another way to animate AI-made game characters, using motion recreated from generated video.

### Key steps

1. Download WASD Engine from https://wasdengine.com/download/ (Apple silicon Mac with macOS 13+, or 64-bit Windows; Windows Smart App Control may block it). The desktop app sets up Godot, Blender, MakeHuman and the animation libraries.
2. Sign in or create the free account when the app opens your browser.
3. Use the built-in AI (free trial credits, then paid plans from $10/month) or connect your own agent, such as Claude Code or Codex, over MCP.
4. Ask the agent to build the character as a MakeHuman (MPFB) body, not to model or pose it in code.
5. Ask it to retarget the bundled Quaternius Universal Animation Library clips (sword attacks, block, roll, hit reactions) onto that body instead of hand-writing poses.
6. To run from source instead: install Node.js 24.9+ and pnpm, then run pnpm install, pnpm run build and pnpm dsh web.

### Not found

The prompt and project files for the side-by-side fight, and the list of the roughly 30 clips used. The latest GitHub release (1.3.1) showed only Mac files among its visible assets, though the download page offers Windows. The repo page mentions a waitlist for new accounts and the download page doesn't. I didn't install or test the app.
