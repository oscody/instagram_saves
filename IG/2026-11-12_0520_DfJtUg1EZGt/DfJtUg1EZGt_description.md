---
shortcode: "DfJtUg1EZGt"
url: "https://instagram.com/reel/DfJtUg1EZGt/"
type: "Reel"
author: null
shared: "Nov 12, 2026, 05:20 AM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-11-12"
---

# Scan a room into editable 3D with AI

Wes Bos scanned his office with a LiDAR iPhone and used an AI coding agent and the open-source 3D Model Anything repo to rebuild it as an editable three.js room viewable in the browser. The post shows the GitHub repo page and notes that scanning needs a LiDAR iPhone or iPad and that the app must be built in Xcode.

Written by claude-haiku-5-5.

## What it teaches

1. Scan the room with the LiDAR iPhone or iPad app, which records depth, walls, doors, furniture and photos (the app is not on the App Store, so build it in Xcode).
2. Export the room or session through the system share sheet and extract it into an ignored data/captures-in/<room>/ directory.
3. Open the repo in an agent that supports local skills and ask it to use the scan-to-threejs skill (.agents/skills/scan-to-threejs/SKILL.md) on your export.
4. The agent measures and models the room, then compares rendered views with your original photos.
5. Review the resulting editable three.js room, which has dollhouse, walking and wireframe views.
6. Expect it to take several steps rather than one click; the agent rebuilds the room progressively.

## Source

* Link: github.com/wesbos/3d-model-anything
* How to get it: comment ROOM

## Caption

Wes Bos scanned his office with an iPhone and had an AI coding agent rebuild it as an editable 3D room you can explore in the browser. The code is open source; scanning needs a LiDAR iPhone or iPad.

Comment ROOM and I'll send you the link.

#ai #aitools #opensource #github #threejs

## Research

* Verdict: Valid. The repo exists and matches the post: an iPhone LiDAR capture app, a scan-to-threejs agent skill and a three.js viewer. The README also says the app isn't on the App Store and the workflow isn't one-click.
* Checked: 2026-11-12 by claude-sonnet-5-5

### Resources

* [wesbos/3d-model-anything (github.com)](https://github.com/wesbos/3d-model-anything): repo, in the post, verified, high confidence. README describes the iPhone capture app, the scan-to-threejs skill and the three.js viewer. It lists LiDAR and Xcode requirements and is MIT for code and skill. It shows about 3.0k stars, versus 2.4K in the post.
* [Live office demo (wesbos.github.io)](https://wesbos.github.io/3d-model-anything/): page, in the post, not opened, medium confidence. The README links it as the demo, and the post says the office is live in the browser. I did not open it.

### Already in IG saves

* Same: Web: [Turn iPhone LiDAR room scans into Three.js rooms (instagram.com)](https://instagram.com/p/De1_l4EsOSO/) (`De1_l4EsOSO`). Same link: wesbos/3d-model-anything.

### Key steps

1. Check requirements: a LiDAR iPhone or iPad to scan, Node 22.12+, Xcode, Python 3 and the agent-browser CLI. Pillow is needed for photo comparisons. NumPy and Open3D are optional, for depth reconstruction.
2. Build the iPhone app in Xcode, following apps/house-capture/README.
3. Scan the room, then export the session through the share sheet.
4. Extract the export into data/captures-in/<room>/. This folder is git-ignored.
5. Open the repo in an agent that supports local skills. Alternatively, copy .agents/skills/scan-to-threejs into your agent's skills folder.
6. Ask the agent to use scan-to-threejs on your extracted export. It measures, models and compares its renders with your photos over several iterations.
7. Run npm ci and npm run dev, then open http://localhost:5188 to view and edit the room. Use npm run build and npm run preview for production.
8. Note the licensing: code and skill are MIT. The office images and textures have separate terms in ASSETS-LICENSE.md.

### Not found

The live demo page was not opened. The comment-ROOM link is not needed, because the repo is public.
