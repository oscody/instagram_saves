---
shortcode: "DhQPeQJiXGI"
url: "https://instagram.com/p/DhQPeQJiXGI/"
type: "Carousel"
author: "donalleniii"
shared: "Dec 22, 2026, 12:30 PM"
described_by: "claude-haiku-5-5"
described_at: "2026-12-23"
---

# Field guide: filming and exporting with lingbot-desktop-mac

A six-slide carousel explaining how to film footage for the author's open-source Mac app built on Lingbot-Map, what the app exports, and where it runs. It corrects an earlier claim: the app exports point clouds, not Gaussian splats.

Written by claude-haiku-5-5.

## What it teaches

1. Film with the camera moving through 3D space: translate it through the scene and walk around and past objects.
2. Avoid pure rotations or panning in place, because they give the model almost nothing to triangulate.
3. Use steady, deliberate motion; it works better than fast, shaky motion.
4. Any video works as input, but 360 footage gave poor results in the author's tests (no LiDAR was used in those tests).
5. The app saves a point cloud (Save Point Cloud) or a splat (Save Splat), which also converts a second PLY for splat viewers.
6. The app does not train Gaussian splats.
7. Everything runs locally on Apple Silicon (MPS) with no cloud or remote GPU. Drop in a clip and wait a few minutes; one bundled scene (237 frames) took 242 s on an M5 Max with 128 GB.
8. The model weights are downloaded separately and may have their own terms, so review them before use.

## Source

* Link: github.com/donalleniii/lingbot-desktop-mac

## Caption

donalleniii ⚠️ Correction: my Lingbot app for Mac exports Point Cloud data, NOT Gaussian Splats. I made a mistake when I recorded that video.

So here's the field guide. How to film it, what footage works, what comes out and where it runs.

Open sourced it: github.com/donalleniii/lingbot-desktop-mac
Built on Lingbot-Map by the Robbyant Team. The model weights are downloaded separately and may carry their own terms, so review them before use.

Want your own version? Have Fable from Claude look at the research from Lingbot and then ask it to build something for you. My prompt was not one shot. It was like a 3 1/2 hour back-and-forth conversation with a ton of screenshots in between. It's more context engineering versus prompt engineering.

All I ask in return is attribution.

I'm experimenting with different formats for my educational content. What do you think of guides like this? Are they interesting to you?
