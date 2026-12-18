---
shortcode: "Dg4uV5KkpE3"
url: "https://instagram.com/p/Dg4uV5KkpE3/"
type: "Carousel"
author: "simplifyinai"
shared: "Dec 13, 2026, 09:31 AM"
described_by: "claude-haiku-5-5"
described_at: "2026-12-17"
---

# 10 open-source GitHub repos replacing Blender

A carousel listing 10 free, open-source GitHub AI tools for making 3D assets: image-to-3D models, part-based objects, auto-rigging, text-to-animation, world generation, and a local desktop app. The full links are sent by DM after commenting "AI".

Written by claude-haiku-5-5.

## Source

* Link: TRELLIS.2, Hunyuan3D 2.1, SAM 3D Objects, Pixal3D, PartPacker, UniRig, Puppeteer, HY-Motion 1.0, HunyuanWorld 1.0, Modly
* How to get it: Comment "AI" and the links to all 10 repos are sent by DM

## Caption

simplifyinai Comment “AI” and we’ll DM you the links to all 10 repos, from one photo to a rigged, animated 3D model.

These 10 GitHub repos just killed Blender forever.

1. TRELLIS.2
2. Hunyuan3D 2.1
3. SAM 3D Objects
4. Pixal3D
5. PartPacker
6. UniRig
7. Puppeteer
8. HY-Motion 1.0
9. HunyuanWorld 1.0
10. Modly

100% free & open-source.

## Research

* Verdict: Partly valid. The repos are real, free and open source, but I only found three through search and haven't opened any of them. "Killed Blender forever" is hype. These tools generate, rig and animate assets, and they don't replace Blender's modeling, editing and rendering. Most need a strong NVIDIA GPU.
* Checked: 2026-12-17 by claude-sonnet-5-5

### Resources

* [TRELLIS.2 (microsoft) (github.com)](https://github.com/microsoft/TRELLIS.2): repo, found by search, not opened, high confidence. Search results name it as the official repo. The model card says 4B parameters, image to 3D with PBR meshes, MIT license and 24GB+ NVIDIA GPU.
* [Pixal3D (TencentARC) (github.com)](https://github.com/TencentARC/Pixal3D): repo, found by search, not opened, high confidence. Search results describe it as the official repo, built on Trellis.2, with inference.py and a Gradio app. The license is unclear: sources say MIT or a custom license.
* [Modly (lightningpixel) (github.com)](https://github.com/lightningpixel/modly): repo, found by search, not opened, medium confidence. Several sources describe it as a local desktop image-to-3D app that runs on your GPU. The URL is inferred from the maintainer name in search results.
* [UniRig (VAST-AI-Research) (github.com)](https://github.com/VAST-AI-Research/UniRig): repo, in the vault, not opened, high confidence. Another saved post's note (Dg9Xu1vv-ni) lists it as verified: it predicts a skeleton and skinning weights.
* [Hunyuan3D-2 (Tencent-Hunyuan) (github.com)](https://github.com/Tencent-Hunyuan/Hunyuan3D-2): repo, in the vault, not opened, medium confidence. Another saved post's note verified this repo. The post names Hunyuan3D 2.1, a newer release from the same group.

### Already in the vault

* Vault: `3. Resources/0. note idea draft/3d vides to watch.md`: A YouTube link on TRELLIS.2: https://www.youtube.com/watch?v=OX2P23W7TAA

### Already in IG saves

* Same: Web: [Five free AI plugins for building 3D worlds (instagram.com)](https://instagram.com/p/Dg9Xu1vv-ni/) (`Dg9Xu1vv-ni`). Same link: Hunyuan3D-2 (Tencent-Hunyuan).
* Similar: Web: [WorldSculpt: turning video into editable 3D scenes (instagram.com)](https://instagram.com/p/DdiMrm3kYoL/) (`DdiMrm3kYoL`). A 3D tool built on the TRELLIS.2 base environment.
* Similar: Web: [StableGen: free AI Blender add-on for characters (instagram.com)](https://instagram.com/p/DfRyL3-Gd8N/) (`DfRyL3-Gd8N`). StableGen Blender add-on that uses TRELLIS.2 for mesh generation and rigging.

### Key steps

1. The post's links are sent by DM after you comment "AI". The repos can be found publicly by name.
2. Pixal3D: install the utils3d wheel and the requirements, then run `python inference.py --image <img> --output out.glb`. `python app.py` starts a Gradio demo.
3. UniRig: run generate_skeleton.sh, then generate_skin.sh, then merge.sh to get a rigged GLB (from the Dg9Xu1vv-ni note).
4. Modly: install the desktop app from the repo's releases page, add a model extension such as Hunyuan3D 2 Mini, then generate from a photo and export GLB, OBJ, STL or PLY.

### Not found

I did not search for or open Hunyuan3D 2.1, SAM 3D Objects, PartPacker, Puppeteer, HY-Motion 1.0 or HunyuanWorld 1.0. No repo page was opened, so none is marked verified. The post's star counts were not checked.
