---
shortcode: "DhGNFa4AAt3"
url: "https://instagram.com/reel/DhGNFa4AAt3/"
type: "Reel"
author: "asharasjad"
shared: "Dec 18, 2026, 03:16 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-21"
---

# Charbaby: photos to rigged 3D characters locally

Promotes charbaby, an MIT-licensed engine that turns reference photos into rigged, relightable 3D characters for Three.js, Blender and Unreal, running on your own PC. The on-screen GitHub page shows the repo under directed-games.

Written by claude-haiku-5-5.

## Source

* Link: directed-games/charbaby
* How to get it: Comment "CHARACTER" (caption); the voiceover says to comment "Charbaby" to get it by DM

## Caption

Turn photos into a rigged 3D character on your own PC. charbaby is an MIT-licensed engine that turns reference photos into rigged, relightable characters for Three.js, Blender and Unreal. Quality evidence so far is the author's own examples. Comment "CHARACTER" and I'll send you the repo.

## Research

* Verdict: Partly valid. The repo exists, is MIT licensed, and is a local photo-to-rigged-character pipeline. But it is work in progress. Hair, eyelids, and licensing are unresolved, and it hasn't passed independent visual review. "Game ready" and "free to use" are overstated.
* Checked: 2026-12-21 by claude-sonnet-5-5

### Resources

* [directed-games/charbaby (github.com)](https://github.com/directed-games/charbaby): repo, in the post, verified, high confidence. Repo name, owner, MIT license and targets (Three.js, Blender, Unreal) match the post. The README lists open problems and CC0 base meshes.

### Key steps

1. Requirements: Python 3.12+, Blender (built against 5.3, with the MPFB2 extension), and an NVIDIA GPU with CUDA. A --cpu-only path exists.
2. Clone https://github.com/directed-games/charbaby and create a virtualenv.
3. Run: pip install -e ".[dev,gpu]"
4. Run `charbaby doctor` to check the setup.
5. Name the reference photos by view, e.g. front.png and profile_left.png.
6. Run `charbaby init`, then `charbaby build`, then `charbaby deliver`.
7. Export GLB, FBX or USD for Three.js, Blender or Unreal.
8. Check LICENSES.md before commercial use: some third-party models are test-only, and some hair parts are withheld.

### Not found

The repo is public, so the comment/DM isn't needed. I didn't verify the output quality, since the README says nothing has passed independent human visual review.
