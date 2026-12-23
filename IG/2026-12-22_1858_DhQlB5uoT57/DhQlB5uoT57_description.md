---
shortcode: "DhQlB5uoT57"
url: "https://instagram.com/reel/DhQlB5uoT57/"
type: "Reel"
author: "justinmendez.ai"
shared: "Dec 22, 2026, 06:58 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-23"
---

# Harness Squared: recursive agent harness repo

The creator presents Harness Squared, a GitHub repo for recursive agent harnessing, and claims Google Research used it to get GLM-5 to outperform Gemini. The screenshots show the repo's README and its two-level recursion diagram.

Written by claude-haiku-5-5.

## What it teaches

1. Task-level recursion: for the current task, propose edits to the execution harness, probe their effects on the same task, then compose a refined harness from the results, looping back to propose again.
2. Harness-level recursion: keep evidence and reusable changes from task-level runs in an improvement library.
3. Keep the model's weights fixed while the harness is improved.

## Source

* Link: harness2.github.io

## Caption

Google research dropped a banger with their GitHub repo called harness squared. A recursive harness improvement repository focus both of the task level and the agent level they found that GLM5 scored better than Gemini did when able to build its own harness for the work buddy bench. It’s interesting how these big companies and frontier model providers are investing in models to build models and harnesses to build harnesses. They just wanna throw as much inference as they can at these to hopefully find a golden ticket. #ai #agents #opensourcesoftware #contextengineering #googlegemini

## Research

* Verdict: Partly valid. Harness² is a real Google Cloud AI Research and Northwestern repo, but GLM-5 with it only beats Gemini 3.5 Flash's unimproved harness on WorkBuddy-Bench (75.7 vs 72.4 on OpenCode). When Gemini also uses Harness² it stays ahead (77.5 vs 75.7), and at k=5 it is 80.8 vs 79.6.
* Checked: 2026-12-23 by claude-sonnet-5-6

### Resources

* [google-research/harness2 (github.com)](https://github.com/google-research/harness2): repo, found by search, verified, high confidence. Opened it: Apache 2.0, harness2-setup command, task-level Propose-Probe-Compose and harness-level recursion with frozen weights, matching the screenshots.
* [Harness² project page (harness2.github.io)](https://harness2.github.io): page, in the post, verified, high confidence. The post's source link; it names the authors and links to the repo and paper.
* [Harness²: Recursive Agent Harnessing for an Open World (arXiv 2610.14224) (arxiv.org)](https://arxiv.org/abs/2610.14224): paper, found by search, verified, high confidence. Read the first 100,000 characters of the HTML version (arxiv.org/html/2610.14224v1), including the GLM-5 and Gemini result figures.

### Already in the vault

* Vault: `3. Resources/0. note idea draft/Recursive Harness Memory 10x Better.md`: A different Google and Penn State paper (arXiv 2611.18856) on self-improving harnesses with a memory of why each edit was made, with build steps. It does not cover Harness².
* Vault: `1. Projects/Projects/Projects.md`: Lists the Recursive Harness Memory note as a #todo. No Harness² link.

### Already in IG saves

* Similar: Web: [Diagnosing and improving Claude prompts with scoring loops (instagram.com)](https://instagram.com/p/DWTw4T4EtjV/) (`DWTw4T4EtjV`). Uses Karpathy's autoresearch keep-or-revert loop to improve prompts by testing each change, a simpler form of the same idea.
* Similar: Web: [Favorite Claude Code GitHub repos: PAI, OpenSpace, GSD (instagram.com)](https://instagram.com/p/DYRPGf0ujs4/) (`DYRPGf0ujs4`). Covers PAI and OpenSpace, which have self-improving loop designs for agent setups.

### Key steps

1. Clone https://github.com/google-research/harness2, then run `uv venv --python 3.12 .venv`, `source .venv/bin/activate` and `uv pip install -e '.[render]'`.
2. Try the demo, which needs no credentials: `harness2-demo --output runs/demo --k 2`.
3. For real runs, install Node.js 20+ and the Google Cloud CLI (Docker for WorkBuddy-Bench, pandoc and poppler for LAB). Copy `.env.example` to `.env`, set your Vertex AI project and model IDs, and run `gcloud auth application-default login`.
4. Set up a benchmark: `harness2-setup lab` (or `jb`, `wb`), then `harness2-check --bench lab`.
5. Start small to limit API cost: `harness2 --bench lab --k 1 --mode parallel --only-domains antitrust-competition --max-tasks 1`. Add `--dry-run` to preview without model calls.
6. Score it with `harness2-judge` and `harness2-report`, using the same `--bench`, `--k` and `--mode`.
7. The default executor is OpenCode; use `--substrate cx` for Codex (see docs/SETUP.md for the bridge).
8. Restrict network access first: executor network access is unrestricted and Codex runs with its sandbox disabled.

### Not found

The end of the paper's HTML (last 68,866 characters) was not read, and I did not install or run the repo. No dollar cost per run was found in the part read. The docs don't say whether the main models can run outside Vertex AI. I did not check the "trending" claim. The repo says it is not an officially supported Google product, and its documented commands run on three benchmarks, so using it on your own tasks may take extra work.
