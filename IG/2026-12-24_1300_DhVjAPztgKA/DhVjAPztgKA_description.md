---
shortcode: "DhVjAPztgKA"
url: "https://instagram.com/reel/DhVjAPztgKA/"
type: "Reel"
author: "asharasjad"
shared: "Dec 24, 2026, 01:00 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-25"
---

# Film a room, get a to-scale Blender scene

Promotes blender-anything, a free Claude Code skill that turns a phone video of a room into an editable, to-scale Blender scene and labels each object as measured, estimated or guessed. The frames show the project's GitHub README and repo page.

Written by claude-haiku-5-5.

## What it teaches

1. Film the room on your phone to create the video input.
2. Give the tool one real-world size you know, such as a 60cm floor tile.
3. The tool works out where the phone was for each shot, matches the lighting, and rebuilds the room in metres, scaling the rest from that known size.
4. Check the label on each object: measured, estimated or guessed. Fabric and floor clutter are only approximate.

## Source

* Link: github.com/TiElixir/blender-anything
* How to get it: Comment "ROOM" (caption) or "Blender" (spoken in the reel) to have the repo sent in DMs

## Caption

Film your room and get a 3d copy of it. blender-anything turns a phone video into a Blender scene with real sizes, and says which objects it measured or guessed. It works with coding agents such as Claude Code. Accuracy figures come from its creator. Comment "ROOM" and I'll send you the repo.

## Research

* Verdict: Valid. The MIT-licensed repo exists and does what the reel says, including the measured, estimated and guessed labels. "Very accurate" needs a caveat: the roughly 5% figure is the creator's own, from one real clip and compared with a hand-tuned solve, and building a room takes agent iteration, sometimes an hour or more.
* Checked: 2026-12-25 by claude-sonnet-5-6

### Resources

* [TiElixir/blender-anything (github.com)](https://github.com/TiElixir/blender-anything): repo, in the post, verified, high confidence. The README matches the reel: phone video to a to-scale Blender scene, one known size, measured/estimated/guessed labels and about 5% accuracy on a real clip.

### Already in the vault

* Vault: `ZAIHub/claude - Quest 3 room scan and photo capture 2026-11-14.md`: A related room-capture project (Quest 3 export app, compared with Wes Bos's 3d-model-anything); it does not mention blender-anything.
* Vault: `ZAIHub/repos - 3d.md`: A list of 3D repos and posts, including wesbos/3d-model-anything and phone-video-to-point-cloud; blender-anything did not turn up in a vault search.

### Already in IG saves

* Similar: Web: [Aha 3D: indoor video to Blender scene (instagram.com)](https://instagram.com/p/Dd18lXRDfrY/) (`Dd18lXRDfrY`). Aha 3D also turns an indoor video into an editable Blender scene, adds people's motion, and needs Linux with an NVIDIA GPU.
* Similar: Web: [Turn iPhone LiDAR room scans into Three.js rooms (instagram.com)](https://instagram.com/p/De1_l4EsOSO/) (`De1_l4EsOSO`). 3D Model Anything uses an agent skill to rebuild a room as an editable Three.js scene from an iPhone LiDAR capture.
* Similar: Web: [Scan a room into editable 3D with AI (instagram.com)](https://instagram.com/p/DfJtUg1EZGt/) (`DfJtUg1EZGt`). Wes Bos's workflow has a coding agent turn a LiDAR room scan into an editable 3D room in the browser.

### Key steps

1. Install Blender 5, ffmpeg and Python 3.10 or newer.
2. In Claude Code run: /plugin marketplace add TiElixir/blender-anything
3. Then run: /plugin install blender-anything@blender-anything (the agent puts its Python packages in a .venv in your project).
4. Film slowly with the lights on. Walk around rather than only turning, keep each area in view for a few seconds, include the floor and an object of known size, and finish where you started.
5. Prompt: "Rebuild this room in Blender from living-room.mp4. The floor tiles are 60 cm."
6. Optionally give a floor plan, a LiDAR or 3D scan, or both, as checks.
7. To test it first, clone the repo and ask the agent to rebuild examples/courtyard/clip.mp4 (paving slabs are 80 by 50 cm).
8. Expect weak results with mirrors, glass, trees, water and crowds. Your AI provider sees the frames the agent processes.

### Not found

The accuracy figures were not independently checked, and the tool was not run. The README says only Claude Code has been tried, and iPhone exports are untested.
