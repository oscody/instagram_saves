---
shortcode: "DgUC7izuF85"
url: "https://instagram.com/reel/DgUC7izuF85/"
type: "Reel"
author: "elytrasystems"
shared: "Nov 30, 2026, 09:11 AM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-11-30"
---

# Tiny drone builds 3D apartment map with one camera

A reel showing a small single-camera drone mapping an apartment in 3D, using a depth model to estimate distances, an object-labeling model for doors and tables, and classic robotics for position tracking. It also shows a Roam mode where the drone stops itself when its position estimate drifts or the path becomes unsafe.

Written by claude-haiku-5-5.

## Caption

This 3D map was built by a tiny drone with one camera without LiDAR or depth sensor.

Comment what new features you would like to see or test.

## Research

* Verdict: Promo. The reel is a demo of the creator's own drone system that ends with "Comment NRI for waitlist info", and I found no public code, product page or independent test. The approach is technically plausible, but its performance claims rest only on the video.
* Checked: 2026-11-30 by claude-sonnet-5-5

### Resources

* [Elytra Systems website (elytra.systems)](https://elytra.systems/): page, found by search, not opened, low confidence. The name matches the handle elytrasystems, but the page I opened describes balloon-launched counter-drone interceptors (plus video-based 3D mapping software, EnderEye), with no tiny whoop, indoor mapping or NRI waitlist, so it may be a different company.
* [Depth Anything V2 (github.com)](https://github.com/DepthAnything/Depth-Anything-V2): repo, found by search, not opened, medium confidence. The reel names "Depth Anything" as its depth model but gives no version; this is the open depth model component, not the drone system.

### Already in the vault

* Vault: `ZAIHub/Vault knowledge library/IG playbook review sheet by claude.md`: Lists Depth Anything items for room reconstruction from phone photos and local video point clouds; nothing on this drone or its creator.

### Already in IG saves

* Same: Web: [Reconstructing a room from phone images (pt. 5/7) (instagram.com)](https://instagram.com/p/Dc2PyGNu9in/) (`Dc2PyGNu9in`). Same link: Depth Anything V2.
* Similar: Web: [DiMOS: open-source OS for AI agent robots (instagram.com)](https://instagram.com/p/DXJ_FBjDs5w/) (`DXJ_FBjDs5w`). DimOS is an open-source robot software stack that controls drones and robots using cameras and mapping, though its drone support is alpha.
* Similar: Web: [Phone videos to 3D worlds with depth-anything.cpp (instagram.com)](https://instagram.com/p/Da6tDoqDeve/) (`Da6tDoqDeve`). depth-anything.cpp turns ordinary phone video into a voxel-style 3D point cloud using Depth Anything 3 and SLAM techniques, with no drone control.
* Similar: Web: [LingBot-Map: 3D reconstruction from video (instagram.com)](https://instagram.com/p/DeR1_SMgX3i/) (`DeR1_SMgX3i`). LingBot-Map is an open-source streaming 3D reconstruction tool that maps from video without a depth sensor.
* Similar: Web: [SpatialLM1.1: open-source 3D scene understanding model (instagram.com)](https://instagram.com/p/DeULCAPk8SW/) (`DeULCAPk8SW`). SpatialLM labels doors, walls and furniture in point clouds, including ones made from single-camera video, much like the reel's labelling step.
* Similar: Web: [DA3 Studio: phone video to walkable 3D world (instagram.com)](https://instagram.com/p/Df2pmnUKkLQ/) (`Df2pmnUKkLQ`). DA3 Studio, built on depth-anything.cpp, makes a 3D point cloud from a single-camera walkthrough video.

### Not found

No public repo, write-up or product page for this drone system turned up in web searches or a few GitHub repository searches. Waitlist details appear to be sent only after commenting "NRI". I did not check the creator's Instagram profile or bio. The object-labelling model, drone hardware and Depth Anything version are not named, and the 16 ms depth time and point counts are unchecked.
