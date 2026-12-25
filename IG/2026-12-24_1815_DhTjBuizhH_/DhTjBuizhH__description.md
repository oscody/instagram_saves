---
shortcode: "DhTjBuizhH_"
url: "https://instagram.com/reel/DhTjBuizhH_/"
type: "Reel"
author: "jens.heitmann"
shared: "Dec 24, 2026, 06:15 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-25"
---

# Claude Code: 3D cinematic AI video workflow

A three-system workflow for making cinematic AI videos: Higgsfield creates character and environment images, which are turned into textured 3D models, then Claude Code builds, lights and renders the scene in Blender. The rendered key frames serve as reference for video models like Kling 4.5 or Seedance 2.6. The reel's fight scene started as a plain grey Blender animation.

Written by claude-haiku-5-5.

## What it teaches

1. Connect Claude Code to Higgsfield.
2. Describe the main character and the story's location, then have Claude Code create both images.
3. Turn those images into textured 3D models.
4. Install mromidev/claude-blender-skills so Claude Code can build, light and film the set in Blender.
5. Ask Claude Code to block out the scene and render a few key frames.
6. Use those frames as reference in Higgsfield with a video model such as Kling 4.5 or Seedance 2.6.

## Source

* Link: mromidev/claude-blender-skills

## Caption

You can teach Claude Code to build 3D cinematic AI videos, or an AI video game, with this three-system setup.

Connect @higgsfield.ai to Claude Code. Describe your main character and where the story takes place, have it create both images, then turn them into textured 3D models. Install mromidev/claude-blender-skills so Claude Code can build, light and film the set in Blender. Ask it to block out your scene and render a few key frames. Use those frames as reference in Higgsfield with a video model like Kling 4.5 or Seedance 2.6. The fight in this reel started as a basic grey Blender animation.

If you’re the human: share this reel to Claude Code and watch it build.

Comment “OPUS” for my full step-by-step guide.

#higgsfieldcreator #claudecode #claude #aivideo #aitools

## Research

* Verdict: Partly valid. The repo is real, free and MIT licensed, and Higgsfield can generate images, textured 3D models and video from Claude Code. But the repo holds three specific film workflows (city drone shot, forest with a car, snowy car story), not a general modeling and cinematography kit, and Higgsfield generations cost credits.
* Checked: 2026-12-25 by claude-sonnet-5-6

### Resources

* [mromidev/claude-blender-skills (github.com)](https://github.com/mromidev/claude-blender-skills): repo, in the post, verified, high confidence. Same owner and name as in the caption; the README describes Claude skills for Blender animation (blender-film, blender-forest, blender-car-film).
* [Higgsfield MCP & CLI (higgsfield.ai)](https://higgsfield.ai/mcp): tool, found by search, verified, high confidence. Official page for connecting Higgsfield to Claude Code, which is the post's first system.
* [higgsfield-generate skill (higgsfield-ai/skills) (raw.githubusercontent.com)](https://raw.githubusercontent.com/higgsfield-ai/skills/main/higgsfield-generate/SKILL.md): guide, found by search, verified, high confidence. Documents multi_image_to_3d with texturing and video models that take reference video and images; it does not list Kling 4.5 or Seedance 2.6.
* [Higgsfield Blender plugin and Bridge (higgsfield.ai)](https://higgsfield.ai/blog/higgsfield-blender-plugin): guide, found by search, verified, medium confidence. An official alternative that lets Claude work in an open Blender scene and makes 3D models from a reference image; the reel does not mention it.

### Already in the vault

* Vault: `2. Areas/VR Work/z-xr/higgsfield x chatgpt.md`: Only two links (Higgsfield ChatGPT plugin and its blog post); nothing on Claude Code or Blender.
* Vault: `2. Areas/VR Work/blender/codex blender.md`: A link on coding agents driving Blender and a Codex launch command; nothing on this repo or Higgsfield.

### Already in IG saves

* Same: Web: [AI road-trip film built from grey Blender blocking (instagram.com)](https://instagram.com/p/DcwBKAtIkcp/) (`DcwBKAtIkcp`). Same link: Higgsfield Blender plugin and Bridge.
* Similar: Web: [Claude builds 3D game worlds inside Blender (instagram.com)](https://instagram.com/p/DeqBxOIkfq0/) (`DeqBxOIkfq0`). A different free tool (MCP for Blender) that lets Claude build and light 3D scenes inside Blender.
* Similar: Web: [Claude knight sketch to playable game workflow (instagram.com)](https://instagram.com/p/DgvKeWmxESR/) (`DgvKeWmxESR`). Claude builds a scene in Blender and finishes the shot with a video model on Higgsfield.

### Key steps

1. Connect Higgsfield in Claude Code: `npm i -g @higgsfield/cli`, then `higgsfield auth login`, then `npx skills add higgsfield-ai/skills`.
2. Generate character and environment images, then make a textured model from 1–4 views: `higgsfield generate create multi_image_to_3d --image ./front.png --image ./side.png --should_texture true --wait`.
3. Check the repo's requirements: Blender 4.4+, a GPU for Cycles, Python 3 and ffmpeg on PATH, plus numpy and scipy for blender-film.
4. Clone https://github.com/mromidev/claude-blender-skills, copy the contents of `skills/` into `~/.claude/skills`, and restart Claude Code.
5. Review the scripts, then run `tools/bridge.py` inside Blender so Claude can send scripts through `tools/send.py` (local port 9876).
6. Import the models and ask Claude to block out the scene, set cameras and lights, and render key frames.
7. Use the frames or render as a reference in a Higgsfield video model, for example `seedance_2_5` with `--image-references` or `--video-references`. Every generation costs credits.

### Not found

The creator's step-by-step guide is only sent after commenting "OPUS", and I found no public copy. Kling 4.5 and Seedance 2.6 appear in a search summary of Higgsfield's API catalog, but I did not confirm either can be used from Claude Code. I did not check the OpenAI comparison or how the reel's fight scene was made.
