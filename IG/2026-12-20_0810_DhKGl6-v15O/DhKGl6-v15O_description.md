---
shortcode: "DhKGl6-v15O"
url: "https://instagram.com/reel/DhKGl6-v15O/"
type: "Reel"
author: "wutronicai"
shared: "Dec 20, 2026, 08:10 AM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-20"
---

# AI-generated 3D game animation pipeline with verification loop

A reel walking through a thread by @BlendiByl on making 3D game character animations: AI-generated videos are recreated as motion on 3D rigs, then checked against the original footage. It shows a side-view versus two-view overlap comparison (63.7% to 90.2% mean overlap across 121 frames).

Written by claude-haiku-5-5.

## What it teaches

1. Generate character images and turn them into 3D models (the speaker names Meshy 7.5).
2. Render the 3D model from two orthogonal camera angles and place both views side by side in one image.
3. Feed that image into Kling 4.5 or Seedance 2.6 and ask it to animate both views simultaneously.
4. Have an agent write a solver that tracks 2D joints in the generated video and poses a 3D rig to match.
5. Render the posed rig from the same camera angles and compare it against the original video.
6. Refine the pose iteratively by minimizing differences in projected joints and silhouette, while constraining bone lengths, joint limits and smoothness across frames.
7. Use two camera angles instead of one: in the thread's test, mean side overlap rose from 63.7% to 90.2% across 121 frames.
8. For non-humanoid characters without a pre-trained skeleton, build a custom skeleton, such as making dragon wings act like hands.
9. Repeat the verification loop on the new rig, then bring the animation into three.js.

## Caption

Create perfect animations in 3D for your video games

## Research

* Verdict: Unresolved. The method comes from an X thread by @BlendiByl, and I couldn't find that thread or any public code for it. The reel says the exact rig code is only shared in the creator's Discord.
* Checked: 2026-12-20 by claude-sonnet-5-5

### Already in IG saves

* Similar: Web: [Film Space: iPhone camera moves as AI video reference (instagram.com)](https://instagram.com/p/Da05QgdBcTh/) (`Da05QgdBcTh`). Also feeds a rough 3D reference (a camera-path video) into Seedance to control AI video output.
* Similar: Web: [AI road-trip film built from grey Blender blocking (instagram.com)](https://instagram.com/p/DcwBKAtIkcp/) (`DcwBKAtIkcp`). Uses Blender grey-box renders as a motion reference for Seedance 2.5, the same reference-then-generate idea.

### Key steps

1. Generate character images and convert them to 3D models (the post names Meshy).
2. Render the model from two orthogonal cameras and place the views side by side in one image.
3. Give that image to Kling or Seedance and ask it to animate both views at once.
4. Have an agent write a solver that tracks 2D joints in the video and poses a 3D rig to match.
5. Render the posed rig from the same two cameras and compare it with the video. Refine by minimizing joint and silhouette error, with limits on bone length, joint angles and frame-to-frame smoothness.
6. For non-humanoid characters such as a dragon, build a custom skeleton, then repeat the check.
7. Import the verified animation into three.js.

### Not found

The original @BlendiByl X thread and the rig code. Two web searches found nothing. I couldn't open X directly. The claim about the overlap rising from 63.7% to 90.2% comes only from the on-screen text, and I couldn't check it. The vault has no mention of the post or its creator.
