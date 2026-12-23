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

## Research

* Verdict: Valid. The repo exists, and its README supports the point-cloud export (the splat PLY is only a conversion), the local Apple Silicon processing, the filming tips and the 237 frames in 242 s on an M5 Max. The 360-footage result is the author's own test and isn't in the README; I did not run the app.
* Checked: 2026-12-23 by claude-sonnet-5-6

### Resources

* [lingbot-desktop-mac (github.com)](https://github.com/donalleniii/lingbot-desktop-mac): repo, in the post, verified, high confidence. The README matches the post: Mac app on Lingbot-Map, point cloud and splat-format PLY, filming tips, and the 237-frame, 242 s benchmark.
* [LingBot-Map (upstream model, Robbyant) (github.com)](https://github.com/Robbyant/lingbot-map): repo, in the vault, verified, high confidence. This is the streaming 3D reconstruction model the post says the app is built on; the repo is Apache-2.0.
* [LingBot-Map model weights (Hugging Face) (huggingface.co)](https://huggingface.co/robbyant/lingbot-map): other, found by search, verified, high confidence. The model card lists Apache-2.0, though the app's README warns the checkpoint terms may be more restrictive because its lineage includes the non-commercial VGGT.

### Already in the vault

* Vault: `ZAIHub/ig repo to review.md`: Upstream robbyant/lingbot-map link, a one-line summary and a 'not ready for mac yet' remark; not the Mac app.
* Vault: `ZAIHub/repos - 3d.md`: Upstream lingbot-map link only.
* Vault: `ZAIHub/Vault knowledge library/IG playbook review sheet by claude.md`: Unchecked items for LingBot-Map on an NVIDIA GPU and 'Lingbot Studio local app on Apple Silicon'.

### Already in IG saves

* Same: Web: [Correction: Lingbot Studio exports point clouds, not splats (instagram.com)](https://instagram.com/p/DaRFxFuBnLi/) (`DaRFxFuBnLi`). Same link: lingbot-desktop-mac.
* Same: Web: [LingBot-Map: open-source video to 3D scene tool (instagram.com)](https://instagram.com/p/Dbp9VytG9-A/) (`Dbp9VytG9-A`). Same link: LingBot-Map (upstream model, Robbyant).
* Same: Web: [LingBot-Map: 3D reconstruction from video (instagram.com)](https://instagram.com/p/DeR1_SMgX3i/) (`DeR1_SMgX3i`). Same link: LingBot-Map (upstream model, Robbyant).
* Same: Web: [lingbot-map: open-source 3D scene reconstruction from video (instagram.com)](https://instagram.com/p/DeTXC43OIpB/) (`DeTXC43OIpB`). Same link: LingBot-Map (upstream model, Robbyant).
* Similar: Web: [Phone videos to 3D worlds with depth-anything.cpp (instagram.com)](https://instagram.com/p/Da6tDoqDeve/) (`Da6tDoqDeve`). depth-anything.cpp makes a 3D point cloud from phone video on a home GPU.
* Similar: Web: [DA3 Studio: phone video to walkable 3D world (instagram.com)](https://instagram.com/p/Df2pmnUKkLQ/) (`Df2pmnUKkLQ`). DA3 Studio turns a phone walkthrough video into a browsable point cloud.
* Similar: Web: [FeedForward for LichtFeld Studio demo reel (instagram.com)](https://instagram.com/p/DhEMWWaILvK/) (`DhEMWWaILvK`). A LichtFeld Studio plugin runs LingBot-Map on video to build a dataset for training real Gaussian splats, which this app does not do.

### Key steps

1. You need an Apple Silicon Mac, Homebrew ffmpeg (brew install ffmpeg), Python 3.10 (uv) and about 4.6 GB for the checkpoint. No minimum memory is stated; the only benchmarks are from an M5 Max with 128 GB.
2. Read install.sh first, then run: curl -fsSL https://raw.githubusercontent.com/donalleniii/lingbot-desktop-mac/main/install.sh | bash (it asks before installing). The README also gives manual steps.
3. The checkpoint is lingbot-map-long.pt from huggingface.co/robbyant/lingbot-map. The installer checks its sha256; review its terms before commercial use.
4. Start it with launch.command, which serves the app at http://localhost:8000.
5. Film by moving through the scene and around objects, steadily. Don't just pan in place.
6. Drop in the video and create the scene. Expect about 0.3 to 1 frame per second, slower for portrait footage.
7. Save the point cloud as PLY. The splat-format PLY is converted from the same points and is not a trained Gaussian splat.

### Not found

The 360-footage result could not be checked, as it isn't in the README. I did not install or run the app.
