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
