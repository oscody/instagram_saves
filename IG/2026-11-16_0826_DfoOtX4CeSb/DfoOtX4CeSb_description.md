---
shortcode: "DfoOtX4CeSb"
url: "https://instagram.com/reel/DfoOtX4CeSb/"
type: "Reel"
author: "githubsignals"
shared: "Nov 16, 2026, 08:26 AM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-11-16"
---

# SceneMosaic: turning one indoor photo into a 3D scene

The reel introduces SceneMosaic, a project that turns a single indoor photo into a 3D room where each piece of furniture is a separate, editable object. It contrasts this with a baseline (SAM 3D alone) that leaves chairs floating and books clipping into shelves, and cites the authors' figures of about 8 minutes per room and 24x faster than SceneSmith.

Written by claude-haiku-5-5.

## Source

* Link: rxjfighting/scenemosaic

## Caption

SceneMosaic: From Photo to 3D

SceneMosaic takes a single indoor photo and builds a fully editable three-dimensional scene you can actually use in robotics simulations. It doesn't just guess where the sofa goes; it uses AI agents to actively debate the layout, checking for collisions and ensuring chairs face the table correctly. This hybrid approach turns a flat image into a structured digital twin, solving the massive problem of needing manual modeling for every new environment. If you're building autonomous systems, this bridge from real-world photos to simulation-ready assets is a huge time saver. The result is a diverse set of scene variants ready for your next test run.

Open source: rxjfighting/scenemosaic

Follow for more open source project drops.

#ImageTo3D #3DReconstruction #RoboticsSimulation  #AIAgents #explore

## Research

* Verdict: Valid. The repo and paper exist and match the post. The 24x speedup is in the abstract. The "8 minutes per room" figure is unconfirmed, and one secondary source gives about 1.8 minutes per variant.
* Checked: 2026-11-16 by claude-sonnet-5-5

### Resources

* [rxjfighting/SceneMosaic (GitHub) (github.com)](https://github.com/rxjfighting/SceneMosaic): repo, in the post, verified, high confidence. README describes a single indoor image turned into an editable 3D scene, using SAM3, SAM 3D Objects and agent-based layout evolution. It outputs .glb scene variants and is MIT licensed.
* [SceneMosaic: Efficient and Diverse Simulation-Ready Scene Generation via Hybrid Agentic Layout Evolution (arXiv 2609.05594) (arxiv.org)](https://arxiv.org/abs/2609.05594): paper, found by search, verified, high confidence. The abstract matches the post: an image-based prior evolved by VLM agents, fewer physical violations, and a 24x speedup over the strongest agentic baseline.

### Key steps

1. Check you have Linux x86-64, Conda or Mamba, an NVIDIA GPU with at least 32 GB VRAM, EGL system packages, an OpenAI-compatible API key, and access to the gated SAM3 and SAM 3D Objects repos on Hugging Face.
2. Clone with submodules: git clone --recurse-submodules https://github.com/rxjfighting/SceneMosaic.git
3. Create the two environments: scripts/install_scenemosaic.sh and scripts/install_sam3.sh.
4. Download the SAM3, SAM 3D Objects, MoGe and DINOv2 checkpoints into checkpoints/.
5. Optional: download ambientCG PBR materials and compute embeddings for room surface materials.
6. Run scripts/configure_runtime.py, set OPENAI_API_KEY, then run python -m vlm_agent.cli verify.
7. Run the demo: python examples/run_end_to_end.py --example scene_092 --scene-name scene_092_demo. Add --input-image to use your own photo.
8. Collect the results in workspace/runs/<scene-name>/outputs/representative_scenes/scene_01..06.glb.

### Not found

The "8 minutes per room" figure was not found in the README or the arXiv abstract. A secondary write-up gives 0.03 h (about 1.8 min) per variant. The abstract says the 24x speedup is over "the strongest agentic baseline" without naming it. The 3.43 h SceneSmith figure comes only from a search snippet, so I did not confirm it in the paper.
