---
shortcode: "Dg-IFAHT8XT"
url: "https://instagram.com/reel/Dg-IFAHT8XT/"
type: "Reel"
author: "artem.novitckii"
shared: "Dec 19, 2026, 01:15 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-19"
---

# Claude Code game-dev repos for AAA-style games

Numbered slides show free GitHub repos for building AAA-style games with Claude Code, including Wicked Engine, Voxel Tools and ozz-animation, with demo visuals. The speaker names the repos in an order to add them to a project.

Written by claude-haiku-5-5.

## What it teaches

1. Start with Wicked Engine as the base engine for real-time ray tracing and studio lighting.
2. Add Jolt Physics so objects collide and break more like real life.
3. Add FX for explosions, magic spells and comet particles in fights.
4. Add Terrain 3D in Godot for large mountains, grass and trees.
5. Add Voxel Tools so players can blow up caves and tunnels in real time.
6. Add Material Maker for realistic materials, rock and surfaces.
7. Add Recast Navigation so NPCs find their own path around the map without getting stuck.
8. Add ozz-animation for blending and controlling character animations.

## Source

* How to get it: Comment "GAME" to receive the full list of 10 repos and the prompt for Claude Code (sent by comment)

## Caption

comment “GAME” and i’ll send you all 10 free github repos + the prompt to hand them to claude code

claude code can already build real aaa style games, it just needs the right tools: the physics from horizon forbidden west, maps your players can blow up and npcs that find their own way around

#claude #claudecode #gamedev #github #aitools

## Research

* Verdict: Partly valid. The three repos shown on screen are real, free, MIT-licensed and match the post. The full list of 10 and the Claude Code prompt are only sent by comment, and "AAA-style games" is an overstatement.
* Checked: 2026-12-20 by claude-sonnet-5-5

### Resources

* [Wicked Engine (github.com)](https://github.com/turanszkij/WickedEngine): repo, in the post, verified, high confidence. Opened it. MIT 3D engine with ray tracing and GI topics, Jolt physics and Lua scripting. The on-screen name has a typo (turanskiWickedEngine).
* [Voxel Tools for Godot (godot_voxel) (github.com)](https://github.com/Zylann/godot_voxel): repo, in the post, verified, high confidence. Opened it. Godot 4 volumetric terrain module with real-time creation and destruction, tunnels and overhangs, MIT.
* [ozz-animation (github.com)](https://github.com/guillaumeblanc/ozz-animation): repo, found by search, verified, high confidence. Opened it. C++ skeletal animation runtime that loads, samples and blends animations, MIT. The on-screen text misspells the author as 'oulaumeblanc'.
* [Jolt Physics (github.com)](https://github.com/jrouwe/JoltPhysics): repo, in the vault, not opened, high confidence. Another saved post's note verified this repo. I did not open it. It is the Jolt named in the reel.

### Already in IG saves

* Same: Web: [Free GitHub repos for AAA-style Claude Code games (instagram.com)](https://instagram.com/p/DgtnfX_i0nd/) (`DgtnfX_i0nd`). Same link: Jolt Physics.
* Same: Web: [10 open-source GitHub repos for 3D game dev (instagram.com)](https://instagram.com/p/DhIEZmkPY1J/) (`DhIEZmkPY1J`). Same link: Jolt Physics.

### Key steps

1. Wicked Engine is a standalone C++ engine (DX12/Vulkan), so it is an alternative to Godot. Pick one base engine, not both.
2. Add Jolt Physics, which Wicked Engine already supports.
3. For Godot, add Voxel Tools (godot_voxel) and Terrain3D as Godot 4 add-ons or modules.
4. Add Recast Navigation for NPC pathfinding.
5. Use ozz-animation for runtime blending of skeletal animations. It converts glTF and FBX into its own runtime format.
6. Give Claude Code the repo list as context.

### Not found

The full list of 10 repos and the Claude Code prompt are only sent after commenting "GAME", and no public copy was found. I did not open FX, Terrain3D, Material Maker or Recast Navigation. The post's "FX" is probably Effekseer, going by a related saved post.
