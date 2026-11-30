---
shortcode: "DgGqstiNhfq"
url: "https://instagram.com/reel/DgGqstiNhfq/"
type: "Reel"
author: "radiancefields"
shared: "Nov 24, 2026, 07:49 AM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-11-24"
---

# Open4DGS: open-source 4D capture with consumer cameras

The post announces Open4DGS, an open-source 4D Gaussian splatting pipeline from Arizona State University's Narrative and Emerging Media program with Contrast Media Labs, that works with consumer cameras and software timing instead of hardware genlock. It also notes that Arrival Space released Animated SOG for playing these splats in the browser, and shows example 4D captures.

Written by claude-haiku-5-5.

## Caption

Open4DGS is out: an open-source pipeline for 4D Gaussian splatting from Arizona State University's Narrative and Emerging Media program, with Contrast Media Labs writing the code.

It drops the hardware genlock that volumetric stages rely on and handles the timing in software, so a ring of GoPros or Sony action cameras can be the capture stage. It was tested on an RTX 3090.

People are already building on it. Arrival Space released Animated SOG, an open format that plays these 4D splats in the browser, and the demo scene is a capture of me.

What would you capture in 4D first?

#gaussiansplatting #4dgs #volumetricvideo #open4dgs #3dgs #dellproprecision

## Research

* Verdict: Valid. Open4DGS and Animated SOG are both public, and their pages match the main claims: no hardware genlock, tested on an RTX 3090, and browser playback. It is an initial research release, extraction still aligns frames by timecode, and I did not test the project's 60 fps or any-length figures.
* Checked: 2026-11-24 by claude-sonnet-5-5

### Resources

* [Open4DGS-Core (ASU-NEM-Labs) (github.com)](https://github.com/ASU-NEM-Labs/open4dgs-core): repo, found by search, verified, high confidence. The README covers multi-camera preparation, the sub-frame timing solver and export, was tested on an RTX 3090, and is MIT licensed.
* [Open4DGS-Trigs (trainer) (github.com)](https://github.com/ASU-NEM-Labs/open4dgs-trigs): repo, found by search, verified, high confidence. Companion trainer linked from Core; it lists temporal chunking and an RTX 3090 test setup, and is AGPL-3.0.
* [Open4DGS project page (open4dgs.asunemlabs.com)](https://open4dgs.asunemlabs.com/): page, found by search, verified, high confidence. Names ASU's NEM Program and Contrast Media Labs, GoPro and Sony cameras, no genlock and 60 fps playback.
* [Animated SOG (.asog), Arrival.Space (github.com)](https://github.com/arrival-space/animated-sog): repo, found by search, verified, high confidence. Encodes Open4DGS .trigsbin files, has PlayCanvas and three.js browser players, and its demo is a capture of Michael Rubloff.
* [Radiance Fields article on Open4DGS (radiancefields.com)](https://radiancefields.com/asu-open-sources-open4dgs-for-genlock-free-4d-gaussian-splatting): page, found by search, verified, high confidence. Write-up of the same release, with pipeline stages, hardware and limitations.
* [Open4DGS example datasets (Hugging Face) (huggingface.co)](https://huggingface.co/datasets/asu-nem-labs/open4dgs-datasets): other, found by search, not opened, medium confidence. Linked from the Core README but not opened; the article described the datasets as still planned.

### Already in the vault

* Vault: `ZAIHub/Vault knowledge library/IG playbook review sheet by claude.md`: Does not cover Open4DGS; it has related unchecked items on COLMAP Gaussian splatting, 4DGaussians and 4DAnyone (around lines 959-975).

### Already in IG saves

* Similar: Web: [4DAnyone: one phone video to 4D character (instagram.com)](https://instagram.com/p/DcVSOAejZUN/) (`DcVSOAejZUN`). 4DAnyone takes another route to 4D capture, turning one phone video into multi-view videos for 4DGS reconstruction.
* Similar: Web: [Space and time reconstructed in 4D (instagram.com)](https://instagram.com/p/Ddl4fGEzDS0/) (`Ddl4fGEzDS0`). A comment-gated reel about making 4D Gaussian splats from video, with no tool named.
* Similar: Web: [4D Gaussian Splatting open source research overview (instagram.com)](https://instagram.com/p/DdwsRh5v750/) (`DdwsRh5v750`). Open-source 4D Gaussian Splatting (hustvl/4DGaussians) for reconstructing moving scenes from calibrated multi-view video.

### Key steps

1. Set up Linux (tested: Ubuntu 24.04, Python 3.11, CUDA 12.8, RTX 3090) with Conda, uv, ffmpeg and standalone COLMAP. Clone open4dgs-core and open4dgs-trigs, then follow prep/SETUP.md and the trainer's SETUP.md (`uv sync --locked --preview-features extra-build-dependencies`).
2. Extract frames aligned by timecode: `prep/extract/extract_synced_sequence.py --input-dir ... --output-dir images --start-timecode HH:MM:SS:FF --num-frames N`.
3. Calibrate with `prep/align/build-colmap-ref-trigs.py`, aiming for mean reprojection error under 1 pixel.
4. Make foreground masks with Background Matting V2 (needs clean plates) or SAM 2 (no clean plates).
5. For cameras without genlock, run `prep/sync/calculate-sync.py` and then `prep/sync/make_timing_candidate.py`.
6. Initialize points (RoMa v2 and MEMFOF): `prep/init/prep-roma-trigs-memory.py --reference-json reference_export.json --images-root images --frame-start F --frame-end F --output-path keyframes.npz`.
7. Train: `trigs-train-colmap --data-dir . --output-dir runs/example --npz-path keyframes.npz --config.n-steps 30000`. Export with `trigs-export-plys` (PLY per frame) or `deliver/make-trigs-timeline.py` (.trigsbin).
8. For web playback: `pip install animated-sog[palette]`, then `asog encode clip.trigsbin clip.asog --audio sound.mp3`, and view it with the repo's examples/playcanvas or examples/three served from a static server.

### Not found

Nothing was run, so the 60 fps playback, any-length chunked training and sync accuracy are the project's own claims. The trainer docs give no chunking walkthrough. The post says the demo comes from 1800 PLY files and about 300,000 images, but the Animated SOG README describes a 6-second clip built from 180 PLY frames, captured by Infinite Realities. I found no formal Animated SOG release announcement, did not open the example datasets (their terms are noncommercial per the Core README) and did not watch the YouTube episode.
