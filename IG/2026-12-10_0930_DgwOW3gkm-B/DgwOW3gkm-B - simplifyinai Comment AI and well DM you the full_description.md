---
shortcode: "DgwOW3gkm-B"
url: "https://instagram.com/p/DgwOW3gkm-B/"
type: "Carousel"
author: "simplifyinai"
shared: "Dec 10, 2026, 09:30 AM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-24"
---

# Gaussian Splat Lite v2.0: open-source Three.js renderer

Announces Gaussian Splat Lite v2.0, an Apache-2.0 open-source Three.js renderer for 3D Gaussian splat scenes, listing its features (portals between scenes, per-splat physics, recoloring or hiding parts, streaming large scenes) and a one-line npm install. The "comment AI" request is an offer for a DM with more details.

Written by claude-haiku-5-5.

## Source

* Link: gaussian-splat-lite

## Caption

simplifyinai Comment “AI” and we’ll DM you the full details on this!

You can now walk through portals between 3D Gaussian splat scenes, live, in a single browser tab.

It’s called Gaussian Splat Lite v2.0, an open-source renderer for Three.js. 

It goes well beyond spinning a frozen 3D scan around:

- Real-time portals into other 3D scenes
- Physics on every single splat
- Recolor or hide parts of a scene without writing code
- Big scenes stream in as the camera moves

It runs on WebGPU and falls back to WebGL2 on older devices, so it works almost anywhere.

Setup is one command:
npm install gaussian-splat-lite three

100% free and open-source (Apache-2.0).

## Research

* Verdict: Partly valid. The renderer is real, free and Apache-2.0, and no DM is needed. Portals are an example demo, recoloring or hiding parts is done in code (not "without writing code"), and I found no documented general per-splat physics feature.
* Checked: 2026-12-24 by claude-sonnet-5-6

### Resources

* [WilliamLiu-1997/Gaussian-Splat-Lite (github.com)](https://github.com/WilliamLiu-1997/Gaussian-Splat-Lite): repo, found by search, verified, high confidence. Same name, Three.js, WebGPU with WebGL2 fallback, streaming, SDF recolor/hide, install command and Apache-2.0; the repo also has a bubble-portals example.
* [gaussian-splat-lite (npm package) (registry.npmjs.org)](https://registry.npmjs.org/gaussian-splat-lite): page, found by search, verified, high confidence. The registry lists latest version 2.0.0, Apache-2.0, pointing to the same GitHub repo.
* [Docs, live viewer and examples (gaussian-splat-lite.vercel.app)](https://gaussian-splat-lite.vercel.app/docs/): guide, found by search, not opened, medium confidence. Linked from the README, next to /examples/, /viewer/ and /converter/; I did not open the docs, and the examples page showed no list without a browser.
* [Three.js forum announcement (version 1.0) (discourse.threejs.org)](https://discourse.threejs.org/t/gaussian-splat-lite-1-0-webgpu-streaming-lod-and-depth-rendering-for-three-js/94234): page, found by search, verified, high confidence. The author's announcement links the repo and lists the WebGPU, streaming and editing features.

### Already in IG saves

* Similar: Web: [Open4DGS: open-source 4D capture with consumer cameras (instagram.com)](https://instagram.com/p/DgGqstiNhfq/) (`DgGqstiNhfq`). It mentions Arrival Space's Animated SOG, which also plays Gaussian splats in the browser, though for 4D captures.

### Key steps

1. Install: npm install gaussian-splat-lite three. Version 2.0 needs Three.js r188 or later and has breaking API changes from 1.x.
2. Create a Three.js WebGPURenderer and await renderer.init(). It falls back to WebGL2 when WebGPU is unavailable.
3. Add a GaussianSplatRenderer to the scene, then add a SplatMesh loaded from a PLY, SPZ, SOG or RAD file.
4. For large scenes, convert PLY or SPZ to streamable RAD or SOG with the converter at gaussian-splat-lite.vercel.app/converter/, then load it with addSource().
5. To recolor or hide parts, use SDF edits (SplatEdit) in code. To move or recolor splats while rendering, use shader modifiers (GLSL, WGSL or TSL).
6. For portals, start from the code in examples/examples/bubble-portals/ in the repo.
7. To try your own capture without coding, open gaussian-splat-lite.vercel.app/viewer/.

### Not found

No documented general physics feature: the interactive-deform example is a shader deformation, and I couldn't confirm whether the water simulation works on individual splats. I did not run the library or open the live demos. The DM content was not seen. v2.0.0 is dated 21 Dec, after the post's recorded share date of 10 Dec, and the on-screen badge shows v1.11.1; I couldn't explain the mismatch.
