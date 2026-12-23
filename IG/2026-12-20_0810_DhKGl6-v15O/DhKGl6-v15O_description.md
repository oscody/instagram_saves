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

* Verdict: Unresolved. The method is plausible, but I couldn't find the @BlendiByl thread or the rig code. The creator only offers the code in their Discord. The 63.7% to 90.2% figure comes only from the post's screenshot.
* Checked: 2026-12-23 by claude-sonnet-5-5

### Not found

The original X thread by @BlendiByl couldn't be opened (x.com returned HTTP 402). Web searches found no public copy of the thread, the solver code or a repo. The creator says the exact rig code is only posted in their Discord, linked in their bio. The 63.7% to 90.2% overlap result is unconfirmed beyond the post's screenshot. The Kling 4.5, Seedance 2.6 and Meshy 7.5 version numbers weren't checked. I didn't check the vault hits for "Meshy" or "BlendiByl" (an IG dead-ends note and an Openclaw hub skills note).
