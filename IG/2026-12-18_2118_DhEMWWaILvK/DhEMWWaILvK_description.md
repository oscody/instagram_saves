---
shortcode: "DhEMWWaILvK"
url: "https://instagram.com/reel/DhEMWWaILvK/"
type: "Reel"
author: "25jos07"
shared: "Dec 18, 2026, 09:18 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-19"
---

# FeedForward for LichtFeld Studio demo reel

A demo showing a LoopMap camera-path and point-cloud reconstruction of a cobbled public park path, followed by a 3D Gaussian splat of the same street trained in LichtFeld Studio for 30,000 iterations. The caption presents LingBot-Map 1 and 2, VGGT-Omega and LoopMap running inside LichtFeld Studio to turn raw video into a training dataset.

Written by claude-haiku-5-5.

## Source

* Link: https://github.com/Draftmode25/FeedForward-for-LichtFeld-Studio

## Caption

Another demo for FeedForward for LichtFeld Studio. Run LingBot-Map 1 & 2, VGGT-Omega, and LoopMap directly inside LichtFeld Studio to go from raw video to a dataset in minutes to train 3DGS.
GitHub: https://github.com/Draftmode25/FeedForward-for-LichtFeld-Studio
Article from @radiancefields: https://radiancefields.com/joshua-trapanis-feedforward-brings-loopmap-to-lichtfeld
#3DGS #GaussianSplatting #LichtFeldStudio #3DReconstruction #OpenSource

## Research

* Verdict: Valid. The GitHub repo exists and matches the caption. It is a LichtFeld Studio plugin that runs LingBot-Map 1 and 2, VGGT-Omega and LoopMap to turn video into a COLMAP dataset for Gaussian splatting. Two of the four models are gated and noncommercial.
* Checked: 2026-12-19 by claude-sonnet-5-5

### Resources

* [FeedForward for LichtFeld Studio (github.com)](https://github.com/Draftmode25/FeedForward-for-LichtFeld-Studio): repo, in the post, verified, high confidence. The README describes a community plugin that turns video and photos into COLMAP datasets using LingBot-Map 1.0 and 2.0, VGGT-Omega and LoopMap.
* [radiancefields.com article: Joshua Trapanis' FeedForward brings LoopMap to LichtFeld (radiancefields.com)](https://radiancefields.com/joshua-trapanis-feedforward-brings-loopmap-to-lichtfeld): page, in the post, not opened, medium confidence. The caption links this article. I did not open it.

### Key steps

1. You need LichtFeld Studio 0.4.2 or newer on a supported NVIDIA system. The reconstruction models need CUDA with BF16 and at least 8 GiB of VRAM (16 GiB recommended). Plan for about 20 GiB of free disk space.
2. In LichtFeld Studio, open the Plugin Marketplace, paste the repo URL under "GitHub URL or shorthand" and click Install.
3. Load Feed Forward and pick a backend in Reconstruct. Then choose your video or image folder and an output location. Start with the Balanced preset.
4. Open Setup and acknowledge the LingBot 2 restrictions. The LingBot models download their packages and checkpoints automatically.
5. For LoopMap or VGGT-Omega, finish Setup first. That means signing in to Hugging Face and requesting access to each model.
6. For video, choose a frame rate (Low, Medium by default, Dense or Custom). You can also turn on blur filtering (default minimum sharpness 50).
7. Run the reconstruction and inspect the imported COLMAP scene. Then train the 3DGS as a separate step in LichtFeld Studio.
8. Frame limits: LingBot 1 takes 320 frames, LingBot 2 takes 1,200, LoopMap 120 and VGGT-Omega 64. Poses can be wrong and the scale is relative, not metric.

### Not found

I did not open the radiancefields.com article. I did not check whether the other saved posts that mention LingBot are related.
