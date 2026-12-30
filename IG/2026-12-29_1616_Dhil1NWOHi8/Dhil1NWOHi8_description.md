---
shortcode: "Dhil1NWOHi8"
url: "https://instagram.com/reel/Dhil1NWOHi8/"
type: "Reel"
author: "chapter28.kr"
shared: "Dec 29, 2026, 04:16 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-30"
---

# Phone video matchmove and CG composite with Claude

Shows a 6-second phone video of a stone square that was camera-solved and composited with a CG chrome ball and vase, made with the in-house Dokkaebi Engine and Claude Opus 5.6. The post presents the result and lists the libraries and open-source tools used, without explaining how to reproduce it.

Written by claude-haiku-5-5.

## Caption

by 100% Claude. 100% Code.

It starts with only one phone video.
No 3D scan. No tracking markers.

Made with Dokkaebi Engine, our own in-house engine.
From a single prompt.

An engine built only for AI agents.
Unlimited extensibility. High-end work, done fast.

From Camera Tracking to Final Composite

✕ Nuke
✕ After Effects
✕ PFTrack
✕ Blender
✕ Unreal Engine 5
✕ Maya
✕ AI video generation

Built with Claude Opus 5.6 in C++, CUDA and Python.

One phone video. 6 seconds.

✦ Feature tracking
✦ Camera solve
✦ 3D reconstruction of the square
✦ Ground plane and scale
✦ Lighting taken from the footage
✦ Path-traced chrome ball and vase
✦ Shadow catching
✦ Compositing

Only the ball and the vase are CG.
All three views show the same moment.

What Claude used
Libraries: NumPy, SciPy, Numba, Pillow, NVIDIA OptiX
Open source: COLMAP (camera solve), Depth Anything 3 (depth)
Edit: Remotion, FFmpeg
Music: synthesized in Python

🛠 Claude Opus 5.6 + Dokkaebi Engine

#chapter28 #claude #chatgpt #matchmoving #vfx

## Research

* Verdict: Promo. This is a studio showcase for chapter28's own Dokkaebi Engine, and I found no public release, code or prompt for it. "100% Claude" and "from a single prompt" can't be checked, and the post's own list shows the work relies on existing tools such as COLMAP, Depth Anything 3, OptiX, Remotion and FFmpeg.
* Checked: 2026-12-30 by claude-sonnet-5-6

### Resources

* [chapter28 website (chapter28.kr)](https://chapter28.kr): page, found by search, verified, medium confidence. I tried the domain matching the handle; it calls chapter28 an AI creative studio and says only 'coming soon' in Korean, with no engine, download or GitHub link.
* [blender-anything (substitute, not the post's engine) (github.com)](https://github.com/TiElixir/blender-anything): repo, found by search, not opened, medium confidence. MIT Claude Code plugin that solves the camera from a phone video and rebuilds the scene in Blender; its page does not describe compositing CG over the original footage.
* [vork (substitute for the engine, not the post's engine) (github.com)](https://github.com/voyager-so/vork): repo, found by search, not opened, medium confidence. Open-source 3D and VFX engine for AI coding agents with path tracing; its page mentions no camera tracking or matchmove.
* [COLMAP (github.com)](https://github.com/colmap/colmap): repo, in the vault, not opened, high confidence. The caption names it for the camera solve; the link comes from another saved post's note.
* [Depth Anything 3 (github.com)](https://github.com/ByteDance-Seed/Depth-Anything-3): repo, in the vault, not opened, high confidence. The caption names it for depth; the link comes from another saved post's note.

### Already in the vault

* Vault: `ZAIHub/Vault knowledge library/IG playbook review sheet by claude.md`: Unchecked items on COLMAP camera poses and phone-photo reconstruction with Depth Anything V2 (around lines 958-960); nothing on this post, chapter28 or Dokkaebi Engine.

### Already in IG saves

* Same: Web: [How camera feeds become 3D digital models (instagram.com)](https://instagram.com/p/DcU4J_NuQD4/) (`DcU4J_NuQD4`). Same link: COLMAP.
* Same: Web: [COLMAP recovers camera positions and 3D points (instagram.com)](https://instagram.com/p/Deav1B_ANwB/) (`Deav1B_ANwB`). Same link: COLMAP.
* Same: Web: [Realtime depth-to-point-cloud study, Miyashita Park (instagram.com)](https://instagram.com/p/DgwtDVXu1SB/) (`DgwtDVXu1SB`). Same link: Depth Anything 3.
* Same: Web: [Film a room, get a to-scale Blender scene (instagram.com)](https://instagram.com/p/DhVjAPztgKA/) (`DhVjAPztgKA`). Same link: blender-anything (substitute, not the post's engine).

### Key steps

1. The post's engine can't be installed. These steps are for the substitute blender-anything, which needs Blender 5, ffmpeg and Python 3.10+.
2. In Claude Code run: /plugin marketplace add TiElixir/blender-anything
3. Then run: /plugin install blender-anything@blender-anything
4. Film the scene and note one known size in it, such as a floor tile or door.
5. Prompt, with your own path and size: "Rebuild this room in Blender from D:\videos\living-room.mp4. The floor tiles are 60 cm."
6. Compare its renders with the original frames. Adding CG objects over your own footage is an extra step that its page does not describe.

### Not found

No public Dokkaebi Engine, repo, prompt or write-up turned up in web searches, GitHub repo searches or on chapter28.kr. A GitHub account named "chapter28" exists, but I did not open it or link it to this studio. I did not check the Instagram profile or bio, and I did not view the video itself.
