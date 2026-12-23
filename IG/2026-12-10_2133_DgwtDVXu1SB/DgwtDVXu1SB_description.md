---
shortcode: "DgwtDVXu1SB"
url: "https://instagram.com/reel/DgwtDVXu1SB/"
type: "Reel"
author: "philipp.henkel.54"
shared: "Dec 10, 2026, 09:33 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-23"
---

# Realtime depth-to-point-cloud study, Miyashita Park

Side-by-side clips of night street footage filmed at Miyashita Park and Shibuya, Tokyo, with a point cloud generated in realtime from depth estimation (DAv3) and driven by camera tracking. The caption says the tracking data is pre-baked in this example and that more experiments are coming.

Written by claude-haiku-5-5.

## Caption

The last 3 months in Taipei were spent refining techniques and building infrastructure for realtime visual work. This is one result: a point cloud generated in realtime from depth estimation (DAv3), driven by camera tracking. The tracking data is pre-baked in this example. This is of course nothing new but being able to do this realtime, while simultaneously manipulating the pointcloud is definitely convenient.

Footage shot at Miyashita Park, Shibuya, Tokyo. Original on top, point cloud below.

More experiments coming soon.

#realtimegraphics #pointcloud #depthestimation #cameratracking #generativeart creativecoding vvvv newmediaart audiovisual shibuya tokyo taipei

## Research

* Verdict: Partly valid. This is an artist's demo, and the depth model it names (Depth Anything 3) is real and predicts depth and camera pose. I found no public code or write-up of Henkel's realtime pipeline, so the realtime claim can't be checked. The caption also says the camera tracking is pre-baked here.
* Checked: 2026-12-23 by claude-sonnet-5-6

### Resources

* [Depth Anything 3 (ByteDance-Seed) (github.com)](https://github.com/ByteDance-Seed/Depth-Anything-3): repo, found by search, verified, high confidence. The caption names DAv3 as the depth estimator, and the repo covers depth and camera pose prediction with point cloud (PLY/GLB) export; it is the model used, not the creator's project.

### Already in the vault

* Vault: `ZAIHub/repos - 3d.md`: Related links only: the depth-anything.cpp phone-video point cloud post, lingbot-map and SpatialLM. Nothing on this creator or realtime point cloud visuals.
* Vault: `ZAIHub/Vault knowledge library/IG playbook review sheet by claude.md`: Has Depth Anything items for room reconstruction and local video point clouds, not this post.

### Already in IG saves

* Similar: Web: [Phone videos to 3D worlds with depth-anything.cpp (instagram.com)](https://instagram.com/p/Da6tDoqDeve/) (`Da6tDoqDeve`). depth-anything.cpp uses Depth Anything 3 to turn video into a 3D point cloud.
* Similar: Web: [lingbot-map: open-source 3D scene reconstruction from video (instagram.com)](https://instagram.com/p/DeTXC43OIpB/) (`DeTXC43OIpB`). lingbot-map rebuilds a scene from video as a point cloud, a reconstruction tool rather than a live visual effect.
* Similar: Web: [DA3 Studio: phone video to walkable 3D world (instagram.com)](https://instagram.com/p/Df2pmnUKkLQ/) (`Df2pmnUKkLQ`). DA3 Studio, built on depth-anything.cpp, turns a phone walkthrough video into a browsable point cloud.

### Key steps

1. These steps run the Depth Anything 3 model only. They don't reproduce Henkel's realtime, manipulable visual.
2. Clone https://github.com/ByteDance-Seed/Depth-Anything-3, then run: pip install xformers "torch>=2" torchvision
3. In the repo folder, run: pip install -e . (use pip install -e ".[app]" for the Gradio web UI, Python 3.10+)
4. Process a clip with: da3 video <file.mp4> (or da3 auto <folder> for images)
5. In Python, load a model with DepthAnything3.from_pretrained(...) and call model.inference(images) to get depth, confidence, camera extrinsics and intrinsics.
6. For live use, try DA3-SMALL or DA3-BASE first: they are the smallest and are Apache 2.0. The Large and Giant any-view models are CC BY-NC 4.0 (non-commercial).

### Not found

No public code, patch or tutorial from Philipp Henkel turned up in web searches or a GitHub repo search for "vvvv depth anything". I didn't open his Instagram profile or bio. The vvvv hashtag suggests he built it in vvvv, but that isn't confirmed. The on-screen footage and frame rate weren't checked.
