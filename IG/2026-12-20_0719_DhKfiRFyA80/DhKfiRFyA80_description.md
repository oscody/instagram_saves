---
shortcode: "DhKfiRFyA80"
url: "https://instagram.com/reel/DhKfiRFyA80/"
type: "Reel"
author: "github_dev"
shared: "Dec 20, 2026, 07:19 AM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-20"
---

# 4DAnyone: turning a phone clip into 4D

A screen-recorded tour of the 4DAnyone GitHub README, which describes a tool that turns one casual monocular video of a person into multi-view videos for downstream 4DGS reconstruction. The frames show the installation commands and the start of the inference section.

Written by claude-haiku-5-5.

## What it teaches

1. Clone the repo: git clone https://github.com/ant-research/4DAnyone.git, then cd 4DAnyone.
2. Initialize the GVHMR submodule: git submodule update --init third_party/GVHMR.
3. Create a conda environment: conda create -n 4danyone python=3.11 -y, then conda activate 4danyone.
4. Install dependencies: pip install -r requirements.txt.
5. Optionally install FlashAttention-3 or SageAttention for faster inference.
6. Models and examples download automatically on first use, or can be fetched manually with python scripts/download_smplx.py, python scripts/download_model.py, and python scripts/download_example.py.
7. Under Inference, generate target views; the README comment shows an example that generates 6 evenly spaced views around the subject.

## Source

* Link: https://github.com/ant-research/4danyone

## Caption

Turn One Phone Clip Into 4D with 4DAnyone

https://github.com/ant-research/4danyone

4DAnyone is the video generator that takes a single casual phone clip and turns it into a fully explorable four-dimensional character. You do not need a special camera rig or expensive studio setup to capture someone moving in three dimensions. This tool accepts one standard video of a person and predicts how they look from every possible angle, including views from above, behind, and around them. It handles the tricky work of matching the motion and lighting so the generated angles look consistent. Once you have those multiple views, you can feed them into standard reconstruction tools to build a realistic digital twin.

#Turn #One #Phone #Clip #Into #4D #with #4DAnyone #TurnOnePhoneClipInto4DWith4DAnyone #VideoAI #DAnyone #OpenSource

## Research

* Verdict: Valid. The 4DAnyone repo exists, is Apache-2.0, and does what the post says. It turns one monocular video into multi-view videos for 4DGS reconstruction. The post's wording "fully explorable 4D character" is a bit loose, because the tool outputs multi-view videos and you still need a separate reconstruction step.
* Checked: 2026-12-20 by claude-sonnet-5-5

### Resources

* [4DAnyone (GitHub) (github.com)](https://github.com/ant-research/4DAnyone): repo, in the post, verified, high confidence. README matches the post's install commands, Apache-2.0 license, and the monocular-video-to-multiview-for-4DGS description.
* [4DAnyone project page (4danyone.github.io)](https://4danyone.github.io/): page, in the post, not opened, medium confidence. Linked from the README (seen in the fetch summary); I did not open it.
* [4DAnyone paper (arXiv 2608.20335) (arxiv.org)](https://arxiv.org/abs/2608.20335): paper, in the post, not opened, medium confidence. Linked from the README (seen in the fetch summary); I did not open it.

### Already in the vault

* Vault: `ZAIHub/Vault knowledge library/IG playbook review sheet by claude.md`: An unchecked checklist item (line 975) for 4DAnyone, single phone video to multi-view videos for 4DGS. It has no install steps.

### Already in IG saves

* Same: Web: [4DAnyone: one phone video to 4D character (instagram.com)](https://instagram.com/p/DcVSOAejZUN/) (`DcVSOAejZUN`). Same link: 4DAnyone (GitHub).
* Similar: Web: [Open4DGS: open-source 4D capture with consumer cameras (instagram.com)](https://instagram.com/p/DgGqstiNhfq/) (`DgGqstiNhfq`). Open4DGS, another route to 4D capture and reconstruction; its note mentions 4DAnyone.

### Key steps

1. git clone https://github.com/ant-research/4DAnyone.git && cd 4DAnyone
2. git submodule update --init third_party/GVHMR
3. conda create -n 4danyone python=3.11 -y && conda activate 4danyone
4. pip install -r requirements.txt
5. Optional: install FlashAttention-3 or SageAttention for faster inference. The code uses whichever is installed.
6. Models and examples download on first run. To fetch them by hand, run scripts/download_smplx.py, scripts/download_model.py and scripts/download_example.py.
7. Run: python inference.py --video_path source.mp4 --output_dir out/clip --views_per_layer 6. This makes a 6-view orbit. Other layout flags are --layer_pitches, --start_yaw and --yaw_span.
8. Input should be one person, full or upper body, 1080p or higher, 9:16, at least 121 frames. Expect about 22 GB of GPU memory. Pass the output views to a 4DGS reconstruction tool. A Gradio GUI is available with python app.py.

### Not found

The fetch showed the page under the robbyant-research org, while the clone command uses ant-research. I did not check which org is canonical. I also did not open the project page or the arXiv paper.
