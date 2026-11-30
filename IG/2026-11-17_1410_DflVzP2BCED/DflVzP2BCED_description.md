---
shortcode: "DflVzP2BCED"
url: "https://instagram.com/reel/DflVzP2BCED/"
type: "Reel"
author: "dank.ai.papers"
shared: "Nov 17, 2026, 02:10 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-11-22"
---

# SplatAnything: photos to 3D scenes in seconds

Explains SplatAnything, a Zhejiang University and Tencent Hunyuan model that turns photos into 3D Gaussian Splatting scenes, from a small object to a whole city. It shows the Gaussian Spacing Normalization fix and a benchmark claim of best image quality on seven test datasets.

Written by claude-haiku-5-5.

## What it teaches

1. Build the scene from tiny colored blobs (Gaussians), one per pixel, each sized to cover the gap to its neighbors.
2. Older methods scale each scene by its average distance from the camera, so the gap between blobs varies up to 4.5x across scene types.
3. Measure the typical gap as depth divided by focal length.
4. Rescale every scene so that typical gap equals one (Gaussian Spacing Normalization, or GS norm).
5. Predict each blob from the same typical spacing, whether the scene is a statue or a city.

## Source

* How to get it: Comment PAPER on the post to get the paper link. The paper is titled "SplatAnything: Gaussian Spacing Normalization for Feed-forward 3DGS".

## Caption

Can one AI turn photos into 3D, from a statue to a whole city? 🏙️
💬 Comment PAPER to get the link to "SplatAnything: Gaussian Spacing Normalization for Feed-forward 3DGS"

Zhejiang University and Tencent Hunyuan built SplatAnything, in plain words:
1️⃣ Every scene is built from tiny colored blobs (Gaussians), one per pixel
2️⃣ Older models leave the gaps between blobs varying up to 4.5x across scene types
3️⃣ The fix rescales every scene so the typical gap is always one: best image quality on all 7 test datasets
Watch the statue dissolve into blobs, then the dot grids snap to the same spacing.

📤 Send this to the friend who keeps scanning rooms with their phone.
Follow Dank AI Papers for 3D and vision research explained in a minute.

#gaussiansplatting #3dreconstruction #computervision #3dscanning #airesearch

## Research

* Verdict: Valid. The paper exists on arXiv and matches the post's title, GSNorm idea and ZJU/Hunyuan authorship. I couldn't check the 4.5x figure or the "7 of 7 datasets" count in the abstract.
* Checked: 2026-11-22 by claude-sonnet-5-5

### Resources

* [SplatAnything: Gaussian Spacing Normalization for Feed-forward 3DGS across Arbitrary Scenes (arXiv 2611.08264) (arxiv.org)](https://arxiv.org/abs/2611.08264): paper, found by search, verified, high confidence. Title and GSNorm method match the post. Authors include Sida Peng, Hujun Bao and Xiaowei Zhou (ZJU) and Chunchao Guo (Tencent Hunyuan).
* [SplatAnything project page (zju3dv.github.io)](https://zju3dv.github.io/SplatAnything): page, found by search, not opened, medium confidence. The arXiv page links to it. I did not open it.

### Not found

The arXiv page links no code repo. One search result claims inference code was released, but I didn't open it. I didn't check the 4.5x spacing variation or the 7 datasets and 5 baselines claims against the full paper.
