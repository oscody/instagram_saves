---
shortcode: "Dg9Xu1vv-ni"
url: "https://instagram.com/reel/Dg9Xu1vv-ni/"
type: "Reel"
author: "nick_saraev"
shared: "Dec 15, 2026, 05:48 AM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-17"
---

# Five free AI plugins for building 3D worlds

The post introduces five tools for building 3D worlds with Claude Code: MapAnything, Blender MCP, Hunyuan 3D, UniRig and Poly Haven, each with a short description. Screenshots show the MapAnything GitHub page, the Hunyuan3D interface and the Poly Haven textures page.

Written by claude-haiku-5-5.

## Source

* Link: github.com/facebookresearch/map-anything
* How to get it: Comment "3D" on the post to receive the five plugins; the GitHub URL shown is only for MapAnything.

## Caption

Comment "3D" to get these 5 AI plugins to build Full 3D Worlds with Claude Code.

Claude can now build entire 3D worlds for you, and all it takes are these five free plugins.

First is Meta's MapAnything, which builds your world.

You give it a few photos or a video, and it turns them into a full 3D scene.

Then Blender MCP lets Claude take control of Blender, so you can build your scenes, add characters, props and animations, and change anything in them.

It works with Claude Code, and it has over 37K stars.

Next is Tencent's Hunyuan 3D, which turns a single photo into a fully detailed 3D model, so you can fill your world with characters and props.

It builds the shape first and the textures second, and it needs about 16 GB of video memory for both.

But those characters can't move yet, so UniRig adds a skeleton to every model, and Claude can pose and animate them however you want.

It predicts the skeleton and the skinning weights for you, and it was published at SIGGRAPH.

And finally, Poly Haven gives your world its final look, with a huge library of textures, materials and lighting that professional 3D artists use.

Blender MCP can import them straight into your scene.

#blenderai #hunyuan3d #claudecode #aiplugin #polyhaven

## Research

* Verdict: Partly valid. All five tools are real, free and public, and their descriptions match the post. They are separate tools, not Claude plugins. Only Blender MCP connects to Claude directly. MapAnything is a reconstruction model, not a world generator, and Hunyuan3D and UniRig need a CUDA GPU.
* Checked: 2026-12-17 by claude-sonnet-5-5

### Resources

* [MapAnything (facebookresearch/map-anything) (github.com)](https://github.com/facebookresearch/map-anything): repo, in the post, verified, high confidence. The README describes a transformer that predicts metric 3D geometry from images, with COLMAP export. It does reconstruction, not world generation.
* [Blender MCP (ahujasid/blender-mcp) (github.com)](https://github.com/ahujasid/blender-mcp): repo, in the vault, verified, high confidence. The README describes a Blender addon plus an MCP server. It has about 39.6k stars (post says over 37K), and built-in Poly Haven and Hunyuan3D support.
* [Hunyuan3D-2 (Tencent-Hunyuan) (github.com)](https://github.com/Tencent-Hunyuan/Hunyuan3D-2): repo, found by search, verified, high confidence. The README describes shape first, then texture, and says it needs 6 GB VRAM for shape and 16 GB for shape plus texture. That matches the post.
* [UniRig (VAST-AI-Research/UniRig) (github.com)](https://github.com/VAST-AI-Research/UniRig): repo, found by search, verified, high confidence. The README says it predicts a skeleton and skinning weights. It is the official code for the SIGGRAPH '25 (TOG) paper.
* [Poly Haven (polyhaven.com)](https://polyhaven.com): page, found by search, not opened, medium confidence. I did not open the site. The Blender MCP README says Poly Haven HDRIs, textures and models are CC0 and need no API key.

### Already in the vault

* Vault: `ZAIHub/ig repo to review.md`: Only a link to Hunyuan3D-WorldClaw, a different Tencent repo. It does not cover these five tools.

### Already in IG saves

* Same: Web: [Blender robot model built with Opus 5.5 (instagram.com)](https://instagram.com/p/Ddp8_uQGW5-/) (`Ddp8_uQGW5-`). Same link: Blender MCP (ahujasid/blender-mcp).
* Same: Web: [Claude builds 3D game worlds inside Blender (instagram.com)](https://instagram.com/p/DeqBxOIkfq0/) (`DeqBxOIkfq0`). Same link: Blender MCP (ahujasid/blender-mcp).
* Similar: Web: [Tencent WorldClaw: AI generates editable 3D worlds (instagram.com)](https://instagram.com/p/DcZpxwhR7zG/) (`DcZpxwhR7zG`). Covers Tencent Hunyuan3D-WorldClaw, a related Hunyuan 3D world-generation project.

### Key steps

1. Blender MCP: install uv, then run `uvx mcp-for-blender setup`. This configures detected MCP clients and installs the addon. Needs Blender 3.0+ and Python 3.10+.
2. In Blender, press N, open the MCP for Blender tab, and click Start MCP Server. Run only one MCP server instance at a time.
3. Tick Poly Haven in the sidebar. No API key is needed. Claude can then search and import assets.
4. MapAnything: git clone the repo, create a conda env with Python 3.12, and run `pip install -e .`. Run `python scripts/demo_images_only_inference.py --image_folder DIR --viz` on your photos.
5. Hunyuan3D-2: run `pip install -r requirements.txt` and `pip install -e .`. Build custom_rasterizer and differentiable_renderer for textures. Run `gradio_app.py` with `--low_vram_mode` if memory is tight.
6. UniRig: create a Python 3.11 env and install the requirements. Run `launch/inference/generate_skeleton.sh`, then `generate_skin.sh`, then `merge.sh` to get a rigged GLB.
7. Import the rigged model into Blender and have Claude pose or animate it through Blender MCP.

### Not found

The creator's DM list was not available, and it is not needed because every tool is public. I did not open polyhaven.com.
