---
shortcode: "Dfp3i-bglg7"
url: "https://instagram.com/reel/Dfp3i-bglg7/"
type: "Reel"
author: "billy.coder"
shared: "Nov 14, 2026, 04:07 AM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-11-14"
---

# MIT's free X-ray AI lines up scans

A reel announcing that MIT's X-ray alignment AI is free, covering its per-patient training time, licenses, model and dataset sizes, and a Nature publication. On-screen visuals show real and AI-aligned X-rays, training charts, and a dataset file listing.

Written by claude-haiku-5-5.

## Source

* How to get it: Comment SCAN

## Caption

MIT's X ray AI is free now, and IBM put $240 million into the lab that built it.

It lines up a live X ray with the 3D CT scan taken before the operation. Instead of one big model for everybody, it trains a small one on ONE patient's scan in about five minutes, then locks the two together in seconds, to under a millimetre. The paper reports accuracy an order of magnitude better than the methods before it.

Python API and a command line tool, pretrained models 3.66 GB, the dataset 4.84 GB, the code and the weights are MIT licensed, the dataset is CC BY NC ND 4.0 so you can read it but not repackage it, published in Nature on 16 September.

Send this to the one person you know in medical imaging who thinks nothing good is ever free.

Comment SCAN and I'll send it.

#medicalimaging #radiology #computervision #opensourceproject #medicalai

## Research

* Verdict: Valid. The resource is xvr, MIT-licensed, published in Nature on 16 Sept 2026, with models (~3.7 GB) and data (~4.8 GB) on Hugging Face. The only claim I couldn't confirm is the IBM $240 million figure; MIT's article names the MIT-IBM Computing Research Lab as a funder but gives no amount.
* Checked: 2026-11-14 by claude-sonnet-5-5

### Resources

* [xvr GitHub repo (github.com)](https://github.com/eigenvivek/xvr): repo, found by search, verified, high confidence. README shows MIT license, CLI with train/restart/register, and Hugging Face links for models (~3.7 GB) and data (~4.8 GB).
* [xvr docs (xvr.csail.mit.edu)](https://xvr.csail.mit.edu): page, found by search, verified, high confidence. Official site with install steps (pip install xvreg), Python API and CLI, and the Nature paper link.
* [xvr-data dataset (Hugging Face) (huggingface.co)](https://huggingface.co/datasets/eigenvivek/xvr-data/tree/main): other, found by search, not opened, medium confidence. The GitHub README links to it. I didn't open it myself. The reel's on-screen file listing shows deepfluoro, femur and ljubljana folders, which would fit.
* [xvr pretrained models (Hugging Face) (huggingface.co)](https://huggingface.co/eigenvivek/xvr/tree/main): other, found by search, not opened, medium confidence. The GitHub README links to it as the pretrained weights.
* [Nature paper: Rapid patient-specific neural networks for X-ray to volume registration (doi.org)](https://doi.org/10.1038/s41586-026-11045-x): paper, found by search, not opened, medium confidence. The xvr site and the MIT News article both link to it. I didn't open the paper itself.
* [MIT News article (news.mit.edu)](https://news.mit.edu/2026/new-ai-technique-could-make-minimally-invasive-surgeries-safer-more-precise-0916): page, found by search, verified, high confidence. Confirms the Nature publication on 16 Sept and sub-millimeter accuracy that beats other AI methods.

### Key steps

1. Install the Python API and CLI: pip install xvreg (or uv add xvreg).
2. For the CLI only: uv tool install xvreg, then run xvr --help.
3. Download the pretrained models and datasets from the Hugging Face repos with uvx hf download, using --repo-type and --local-dir.
4. Train a patient-specific model on a preoperative CT or MR with: xvr train (about 5 minutes per patient).
5. Align a live X-ray to the scan with: xvr register (gradient-based refinement).
6. Resume an interrupted training run with: xvr restart.
7. Dataset licence is CC BY-NC-ND 4.0 (per the post): read it, but don't repackage it.

### Not found

The IBM $240 million figure isn't in MIT's article. I didn't open the Hugging Face pages or the Nature paper directly, so the 3.66 GB / 4.84 GB sizes and the dataset's CC BY-NC-ND licence rest on the post and the README. No comment or DM is needed, since everything is public.
