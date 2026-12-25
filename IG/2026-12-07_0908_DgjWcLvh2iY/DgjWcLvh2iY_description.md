---
shortcode: "DgjWcLvh2iY"
url: "https://instagram.com/reel/DgjWcLvh2iY/"
type: "Reel"
author: "nick_saraev"
shared: "Dec 07, 2026, 09:08 AM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-25"
---

# 10 GitHub repos for AAA-style games

Introduces game-development tools for Claude Code, including Jolt Physics, Terrain3D, Effekseer, Voxel Tools for Godot and Recast Navigation, with a short description of what each does. The full list of ten is tied to a comment keyword.

Written by claude-haiku-5-5.

## Source

* How to get it: Comment "GAME" on the post

## Caption

Comment "GAME" and I'll send these 10 GitHub repos for AAA-style games to you directly.

Claude Code can now build AAA-style games if you give it these 10 GitHub repos.

The first is Jolt Physics.

It's the same physics engine used in Horizon Forbidden West, and Death Stranding 2, so everything in your game will collide and move like it would in real life.

The second is Terrain3D, which builds massive landscapes in Godot, so you can sculpt mountains, paint the terrain, and add trees and grass however you like.

The third is Effekseer for particle effects.

This will give you guys explosions, magic spells, and even combat effects right inside of your engine.

The fourth is Voxel Tools for Godot.

It lets you build worlds that players can now dig through and destroy with caves, tunnels, and terrain that loads as they explore.

And finally, there's Recast Navigation, which helps your enemies and NPCs find their way around your levels.

It can even simulate whole crowds that avoid bumping into each other.

The other five will cover textures, character animation, faster 3D models, procedural terrain, and even building a custom engine.

So if you want all 10 for yourselves, just comment GAME below, and I'll send them to you.

#claudecode #githubrepo #gamedev #godotengine #joltphysics

## Research

* Verdict: Partly valid. The five named repos are real and open source, and Jolt's README confirms both games. "AAA-style games" from Claude Code plus these libraries is overstated, and the other five repos are only sent after commenting "GAME".
* Checked: 2026-12-25 by claude-sonnet-5-6

### Resources

* [Jolt Physics (github.com)](https://github.com/jrouwe/JoltPhysics): repo, in the vault, verified, high confidence. Opened it: MIT license, and the README names Horizon Forbidden West and Death Stranding 2.
* [Terrain3D (github.com)](https://github.com/TokisanGames/Terrain3D): repo, in the vault, verified, high confidence. Opened it: a Godot 4 terrain add-on with sculpting, texture painting and foliage instancing.
* [Effekseer (github.com)](https://github.com/effekseer/Effekseer): repo, in the vault, verified, high confidence. Opened it: a particle effect editor and runtime for games, with Godot support.
* [Effekseer for Godot 4 (github.com)](https://github.com/effekseer/EffekseerForGodot4): repo, found by search, verified, high confidence. Opened it: the official plugin for playing Effekseer effects in Godot 4.x (the main repo's link appears to point to the Godot 3 plugin).
* [Voxel Tools for Godot (godot_voxel) (github.com)](https://github.com/Zylann/godot_voxel): repo, in the vault, verified, high confidence. Opened it: editable voxel terrain for Godot 4 with tunnels and chunks that page in and out.
* [Recast Navigation (github.com)](https://github.com/recastnavigation/recastnavigation): repo, in the vault, verified, high confidence. Opened it: navmesh generation, with DetourCrowd for collision avoidance and crowds.

### Already in the vault

* Vault: `3. Resources/0. note idea draft/IG saves - AI game development posts.md`: Lists the related ricky_sigmaflowai post (DgtnfX_i0nd) on free repos for AAA-style Claude Code games. It does not name the repos or include this post.

### Already in IG saves

* Same: Web: [Claude Code game-dev repos for AAA-style games (instagram.com)](https://instagram.com/p/Dg-IFAHT8XT/) (`Dg-IFAHT8XT`). Same link: Voxel Tools for Godot (godot_voxel).
* Same: Web: [10 free GitHub repos for AAA-looking AI games (instagram.com)](https://instagram.com/p/Dg-adBzuD8X/) (`Dg-adBzuD8X`). Same link: Jolt Physics.
* Same: Web: [Free GitHub repos for AAA-style Claude Code games (instagram.com)](https://instagram.com/p/DgtnfX_i0nd/) (`DgtnfX_i0nd`). Same link: Jolt Physics.
* Same: Web: [10 open-source GitHub repos for 3D game dev (instagram.com)](https://instagram.com/p/DhIEZmkPY1J/) (`DhIEZmkPY1J`). Same link: Jolt Physics.
* Similar: Web: [74 game-dev agent skills with one install (instagram.com)](https://instagram.com/p/De8q9xDETx-/) (`De8q9xDETx-`). Gives coding agents game development ability through installable skills, including a Godot bundle.

### Key steps

1. Use Godot 4 as the base engine for Terrain3D, Voxel Tools and the Effekseer plugin.
2. Terrain3D: follow the Installation & Upgrade guide linked from its README.
3. Voxel Tools: follow the install guide at voxel-tools.readthedocs.io. It is a C++ module/extension, and the roadmap still lists GDExtension support as a goal.
4. Effekseer: make effects in the Effekseer editor, then play them with EffekseerForGodot4.
5. Jolt: Godot integration is linked from the Jolt README. For standalone C++ use, start with the HelloWorld example.
6. Recast: generate a navmesh from level geometry and use DetourCrowd for crowd avoidance. It is a C++ library, and its README says it already powers navigation in Godot.
7. Read each repo's license files before shipping a game. Effekseer has separate files for some runtimes and its tool.

### Not found

The other five repos (textures, character animation, faster 3D models, procedural terrain, custom engine) are only sent after commenting "GAME", and I found no public copy. The related post Dg-IFAHT8XT names Material Maker, ozz-animation and Wicked Engine, but it is by a different creator, so these may not be on this list.
