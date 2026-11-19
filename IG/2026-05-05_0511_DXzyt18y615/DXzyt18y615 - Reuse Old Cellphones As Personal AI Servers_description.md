---
shortcode: "DXzyt18y615"
url: "https://instagram.com/reel/DXzyt18y615/"
type: "Reel"
author: "cjtrowbridge"
shared: "May 05, 2026, 05:11 AM"
transcribed_by: "faster-whisper base"
described_by: "claude-haiku-5-5"
described_at: "2026-10-08"
---

# Old Cellphones as Personal AI Servers

A creator shows a purple 3D-printed case with a fan that holds an old Pixel phone running a small AI model as a personal server. He shows a chat screen where the model picks a random one-sentence quote, and says several old phones could split a large job between them.

Written by claude-haiku-5-5.

## What it teaches

1. Run a small, current-generation AI model on an old Android phone, such as a Pixel 4A.
2. Split a large batch of tasks evenly across several old phones.
3. Have the phones take turns working through the tasks over a long period.
4. Give the models strict guidelines and tests for multi-step processes.

## Caption

Reuse Old Cellphones As Personal AI Servers

## Research

* Verdict: Valid. The "subset" in the reel is the creator's Substack. It has the full write-up, and it matches the reel: same four phones, Qwen model, Ollama setup, and work split across phones. Speeds are slow, about 2–5 tokens per second, which suits background batch jobs.
* Checked: 2026-11-14 by claude-sonnet-5-5

### Resources

* [Reuse Old Cell Phones As Personal AI Servers (CJ Trowbridge, Substack) (cjtrowbridge.substack.com)](https://cjtrowbridge.substack.com/p/reuse-old-cell-phones-as-personal): guide, found by search, verified, high confidence. Opened it. It covers the same phones (LG V20, Pixel 2, 4A, 7 Pro), printed towers with fans, Qwen3.5 on Ollama via Termux, and splitting meme summaries across phones.
* [cjtrowbridge/agents (system-prompt framework) (github.com)](https://github.com/cjtrowbridge/agents): repo, found by search, not opened, medium confidence. Linked from the Substack article as the framework for strict guidelines. I did not open the repo.
* [cjtrowbridge/vibe-modeling (tower and baseplate print files) (github.com)](https://github.com/cjtrowbridge/vibe-modeling/): repo, found by search, not opened, medium confidence. Linked from the Substack article as holding the 3D-print files for the phone towers. I did not open the repo.

### Key steps

1. Install Termux on the Android phone (F-Droid build recommended; works back to Android 7).
2. Run: pkg update, then pkg upgrade, then pkg install ollama.
3. Edit .bashrc (nano .bashrc) and add OLLAMA_HOST=0.0.0.0 followed by ollama serve.
4. Force-close and reopen Termux, then check total and available RAM to pick a model size.
5. Pull a small Qwen3.5 model (the article uses Qwen3.5-2B, about 2GB RAM; benchmarks used qwen3.5:0.8b-q8_0).
6. Run ifconfig to find the phone's IP address, then set a static IP on your router.
7. Optionally enable the Termux wakelock and Android battery settings so the server keeps running with the screen off.
8. Point your tools (Aider, OpenClaw, or scripts) at each phone's Ollama endpoint and split batch jobs across the phones. Bind to the static Wi-Fi IP instead of 0.0.0.0 if the phone has cell service.

### Not found

I did not open the two GitHub repos. Nothing in the vault or the saved posts mentions this resource.
