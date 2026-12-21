---
shortcode: "Dg-_O-mCUu8"
url: "https://instagram.com/reel/Dg-_O-mCUu8/"
type: "Reel"
author: "tiarnan.ai"
shared: "Dec 19, 2026, 04:03 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-19"
---

# Five free plugins for Claude 3D animation

A reel that lists five plugins the poster says let Claude build and animate 3D scenes in Blender, running from photo-based world building through character rigging to textures and lighting. On-screen slides show MapAnything, Hunyuan 3D, and Poly Haven.

Written by claude-haiku-5-5.

## What it teaches

1. Use MapAnything (Meta's) by dropping a few photos into it to build a full 3D world.
2. Use Blender MCP so Claude can take over Blender and build scenes, props, and animation.
3. Use Hunyuan 3D (Tencent) to turn one photo into a detailed 3D character.
4. Use UniRig to give the character a skeleton so Claude can pose and animate it.
5. Use Poly Haven to add the textures and lighting that pro artists use to the world.

## Source

* How to get it: Comment 'ANIMATE' on the post; the poster says the five plugins are sent by comment

## Caption

Comment "ANIMATE" and I'll send all 5 over.🔥

#blender #claude #claudecode #3danimation #b3d #aitools

## Research

* Verdict: Partly valid. All five tools are real and free, and they are public. They are not "plugins" that Claude runs as a set, though. Only Blender MCP connects Claude to Blender, and "Claude just killed 3D animation" is hype. The link list is only sent by comment.
* Checked: 2026-12-20 by claude-sonnet-5-5

### Resources

* [MapAnything (facebookresearch/map-anything) (github.com)](https://github.com/facebookresearch/map-anything): repo, found by search, not opened, high confidence. Search results name this as Meta's official repo for the multi-photo 3D reconstruction model. The research checkpoint is CC-BY-NC, and an Apache checkpoint also exists. I did not open the page.
* [Blender MCP (ahujasid/blender-mcp) (github.com)](https://github.com/ahujasid/blender-mcp): repo, in the vault, not opened, high confidence. A vault note (Ddp8_uQGW5-) lists it, and search confirms it lets Claude control Blender. The project may be renamed mcp-for-blender, so check the README for current install steps.
* [UniRig (VAST-AI-Research/UniRig) (github.com)](https://github.com/VAST-AI-Research/UniRig): repo, in the vault, not opened, high confidence. Search shows an auto-rigging framework for skeletons and skinning. Its README says full checkpoints are still pending and points to the successor SkinTokens.
* [Hunyuan3D-2 (Tencent-Hunyuan) (github.com)](https://github.com/Tencent-Hunyuan/Hunyuan3D-2): repo, in the vault, not opened, medium confidence. A vault note lists it as Tencent's image-to-3D model. Blender MCP also has Hunyuan3D support.
* [Poly Haven (polyhaven.com)](https://polyhaven.com): page, in the post, not opened, medium confidence. The post's on-screen text shows Poly Haven and '100% free'. I did not open the site.

### Already in IG saves

* Same: Web: [Blender robot model built with Opus 5.5 (instagram.com)](https://instagram.com/p/Ddp8_uQGW5-/) (`Ddp8_uQGW5-`). Same link: Blender MCP (ahujasid/blender-mcp).
* Same: Web: [Claude builds 3D game worlds inside Blender (instagram.com)](https://instagram.com/p/DeqBxOIkfq0/) (`DeqBxOIkfq0`). Same link: Blender MCP (ahujasid/blender-mcp).
* Same: Web: [10 open-source GitHub repos replacing Blender (instagram.com)](https://instagram.com/p/Dg4uV5KkpE3/) (`Dg4uV5KkpE3`). Same link: UniRig (VAST-AI-Research/UniRig).
* Same: Web: [Five free AI plugins for building 3D worlds (instagram.com)](https://instagram.com/p/Dg9Xu1vv-ni/) (`Dg9Xu1vv-ni`). Same link: MapAnything (facebookresearch/map-anything).
* Same: Web: [20 free GitHub repos for building 3D games with Codex (instagram.com)](https://instagram.com/p/DhH8MMeoh3G/) (`DhH8MMeoh3G`). Same link: Blender MCP (ahujasid/blender-mcp).
* Similar: Web: [Blender 3D product videos with Claude (instagram.com)](https://instagram.com/p/DfaV3s0DuSq/) (`DfaV3s0DuSq`). Covers Anthropic's Blender MCP connector for Claude.

### Key steps

1. MapAnything: clone facebookresearch/map-anything, install it, and load the model with MapAnything.from_pretrained. Run it on a few photos to get a 3D reconstruction.
2. Blender MCP: install the Blender add-on and the MCP server (uv), then add the server to Claude. Check the README for the current name.
3. Hunyuan3D: run image-to-3D on one photo and export a mesh. Blender MCP can also call Hunyuan3D.
4. UniRig: run generate_skeleton.sh, then generate_skin.sh, then merge.sh to get a rigged GLB. This needs a CUDA GPU with more than 8GB VRAM.
5. Poly Haven: download free HDRIs and textures, and import them into Blender.

### Not found

The creator's comment-only link list was not found. I did not open any of the pages, so none is marked verified. UniRig's full checkpoints may not all be released.
