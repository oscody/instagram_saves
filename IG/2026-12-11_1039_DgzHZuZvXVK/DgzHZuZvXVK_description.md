---
shortcode: "DgzHZuZvXVK"
url: "https://instagram.com/reel/DgzHZuZvXVK/"
type: "Reel"
author: "octane_for_blender"
shared: "Dec 11, 2026, 10:39 AM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-21"
---

# From Phone Footage to Gaussian Splat in Blender

A four-step breakdown of turning phone footage of a tree into a 3D Gaussian splat rendered in Blender with Octane. Screenshots show the Spirula Studio training view and a relit splat scene in Blender.

Written by claude-haiku-5-5.

## What it teaches

1. Capture: shoot with a phone and a third-party camera app that gives shutter-speed control, using a faster shutter to reduce motion blur.
2. Train: load the footage into Spirula Studio, with each video as a separate pass, extract the sharpest frames, build the point cloud, and start training the splat.
3. Clean up: open the trained splat in SuperSplat, trim the oversized splat in its editor, and export it as a PLY file.
4. Render: import the PLY into Blender, use Octane Render, turn on the relight option (power to color), light the scene with an HDRI, and adjust the light until the render looks right.

## Caption

From cell phone footage to a 3D Gaussian splat—all inside my Blender workflow. 📱➡️🌳
Here are the four steps:

1️⃣ Capture: Use your phone with a third-party camera app that gives you shutter-speed control. A faster shutter helps reduce motion blur.

2️⃣ Train: Bring your footage into Spirula Studio to extract frames, build the point cloud, and train the splat.

3️⃣ Clean up: Use SuperSplat to edit the splat and export it as a PLY file.

4️⃣ Render: Bring it into Blender with Octane Render to light the scene and render the result.
Want to follow the full process? Tap the link in my bio and head to 1 Polygon With Me on YouTube. I’ve got three Gaussian splatting videos to walk you through it.
.
.

#GaussianSplatting #Blender3D #OctaneRender #SpirulaStudio #SuperSplat 3DScanning

## Research

* Verdict: Valid. The workflow uses real tools: Spirula Studio is free and open source (GPL-3.0), and SuperSplat and Octane for Blender exist. The creator's full videos are on YouTube, linked from the Instagram bio. I couldn't find the channel by search.
* Checked: 2026-12-21 by claude-sonnet-5-5

### Resources

* [Spirula Studio (harry7557558/spirula-studio) (github.com)](https://github.com/harry7557558/spirula-studio): tool, found by search, verified, high confidence. The Radiance Fields platform page, which I opened, describes it as a free video/photos-to-splat trainer (GPL-3.0) with SfM, frame extraction and training in one app. This matches the post's step 2. I did not open the GitHub page itself.
* [Spirula Studio on Radiance Fields (radiancefields.com)](https://radiancefields.com/platforms/spirula-studio): page, found by search, verified, high confidence. Opened it. It lists the GitHub link, license, Vulkan/CUDA backends and usage.

### Key steps

1. Shoot several video passes around the subject with a phone camera app that lets you set shutter speed. Use a fast shutter to avoid motion blur.
2. Download Spirula Studio from the GitHub releases page, for Windows, Linux or macOS. Use the Vulkan backend.
3. Import each video as a separate pass. The app extracts the sharpest frames and builds the point cloud (structure from motion).
4. Start training the splat in the app.
5. Open the result in SuperSplat, trim stray or oversized splats, and export a PLY.
6. Import the PLY into Blender with Octane as the render engine.
7. Switch on the relight option (power to color) and light the scene with an HDRI.
8. Adjust the HDRI until the render looks right.

### Not found

I couldn't find the creator's "1 Polygon With Me" YouTube channel or the three splatting videos. The link is only in the Instagram bio. I didn't open SuperSplat or Octane pages. No other saved post covers Spirula Studio.
