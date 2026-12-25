---
shortcode: "DeRzWGRJT5X"
url: "https://instagram.com/reel/DeRzWGRJT5X/"
type: "Reel"
author: "tenekekafalar"
shared: "Dec 25, 2026, 08:02 AM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-25"
---

# Game grass rendering: what players actually see

A game developer's reel compares the lush grass and trees players see on screen with what the engine actually renders. A wireframe view shows the grass generated only around the camera's view and thinning out with distance.

Written by claude-haiku-5-5.

## What it teaches

1. Render grass only in the area the character is looking at, generating it on the fly for that view.
2. Reduce grass density the further it is from the camera, so distant grass gets thinner.
3. Rely on the fact that the human eye cannot see or notice distant details clearly, so the reduced detail goes unnoticed.
4. Combine several techniques like these to keep the game from lagging.

## Caption

What players see in our game vs. what's actually happening 👀
#gamedev #indiegame #game

Don't forget to add Surviwall to your Steam wishlist!💚

## Research

* Verdict: Valid. Drawing only the grass in the camera's view and thinning it with distance are standard techniques (frustum culling and distance-based density), and open-source grass renderers use them. The reel is also a wishlist plug for the creator's game, Surviwall, and shares no code or tutorial.
* Checked: 2026-12-25 by claude-sonnet-5-6

### Resources

* [Surviwall (Steam page) (store.steampowered.com)](https://store.steampowered.com/app/2749880): product, found by search, verified, high confidence. The page lists Teneke Kafalar, matching the author handle, as developer of Surviwall, a survival game that is not yet released.
* [cainrademan/Unity-Grass (github.com)](https://github.com/cainrademan/Unity-Grass): repo, found by search, verified, medium confidence. A Unity grass renderer with frustum culling and fewer blades at distance, the two techniques in the reel; it is not the creator's code.
* [2Retr0/GodotGrass (github.com)](https://github.com/2Retr0/GodotGrass): repo, found by search, verified, medium confidence. A Godot grass project with per-tile culling and density that changes with camera distance; it is not the creator's code.

### Already in IG saves

* Similar: Web: [Claude Code game-dev repos for AAA-style games (instagram.com)](https://instagram.com/p/Dg-IFAHT8XT/) (`Dg-IFAHT8XT`). It suggests Terrain3D in Godot for adding mountains, grass and trees.
* Similar: Web: [10 free GitHub repos for AAA-looking AI games (instagram.com)](https://instagram.com/p/Dg-adBzuD8X/) (`Dg-adBzuD8X`). It also uses Terrain3D in Godot to add mountains, grass and trees.
* Similar: Web: [Free GitHub repos for AAA-style Claude Code games (instagram.com)](https://instagram.com/p/DgtnfX_i0nd/) (`DgtnfX_i0nd`). Its note cites Terrain3D, a Godot 4 terrain add-on with foliage instancing, which is another way to put grass in a game.

### Key steps

1. Draw grass with GPU instancing (Godot's MultiMeshInstance in GodotGrass), or with a compute shader and indirect drawing (Unity-Grass).
2. Frustum culling: skip blades or tiles outside the camera's view.
3. Distance thinning: draw fewer blades farther away, with a smooth transition between near and far.
4. Hide the thinner distant grass by blending the far terrain colour toward the grass tip colour (Unity-Grass).
5. Optionally use a simpler blade mesh for distant tiles (GodotGrass). Its README says the switch is very noticeable, so check for popping.
6. Choose tile size with care: culling whole tiles trades culling precision against the number of draw calls.

### Not found

No code or tutorial from the creator turned up; I did not check their Instagram profile. The reel's footage itself was not checked. Neither repo README gives step-by-step setup instructions on the pages I opened.
