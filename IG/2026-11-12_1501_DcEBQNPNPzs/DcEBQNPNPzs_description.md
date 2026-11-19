---
shortcode: "DcEBQNPNPzs"
url: "https://instagram.com/reel/DcEBQNPNPzs/"
type: "Reel"
author: "kem_glitch"
shared: "Nov 12, 2026, 03:01 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-11-12"
---

# Why auto-built knowledge graphs don't count

A talking-head reel, with a caption, that disputes calling Obsidian-style wiki linking or auto-generated YAML a knowledge graph. It names graphify as an example of the approach it criticizes.

Written by claude-haiku-5-5.

## What it teaches

1. Build a knowledge graph by ontologically and logically modelling your domain yourself, since it is hard work.
2. Don't outsource the modelling to auto-generated setups, such as a vibe-coded repo or Obsidian linking files from a glob that produce rough YAML.
3. Give the agent multi-traversal tooling to query the graph; grepping YAML and jumping from file to file is not a knowledge graph.
4. Expect a YAML-only setup that the agent must read through to consume a large share of its context.

## Source

* Link: graphify

## Caption

We like @agentic.james but graph is not obsidian and graphify. That’s a mess! If you’re curious to learn more always happy to help! 
#ai #artificialintelligence #aiagent

## Research

* Verdict: Partly valid. The reel is an opinion piece, not a how-to. Graphify is a real repo, but the claim that it isn't a true knowledge graph is the creator's view, with no evidence or benchmark given.
* Checked: 2026-11-12 by claude-sonnet-5-5

### Resources

* [Graphify (Graphify-Labs/graphify) (github.com)](https://github.com/Graphify-Labs/graphify): repo, found by search, verified, high confidence. README describes a skill that turns a folder of code and docs into a queryable knowledge graph, with edges tagged EXTRACTED or INFERRED. It uses no embeddings. This matches the 'graphify open source repo' in the reel.

### Already in the vault

* Vault: `ZAIHub/Vault knowledge library/Focus topics - coding agents and agent skills by claude.md`: Mentions graphify
* Vault: `ZAIHub/Vault knowledge library/IG playbook review sheet by claude.md`: Mentions graphify

### Already in IG saves

* Same: Web: [Graphify: cutting Claude Code token costs (instagram.com)](https://instagram.com/p/DW9RfOcFhM6/) (`DW9RfOcFhM6`). Same link: Graphify (Graphify-Labs/graphify).
* Similar: Web: [Base: knowledge graph for Claude rules (instagram.com)](https://instagram.com/p/DcT55p0Rnhn/) (`DcT55p0Rnhn`). BASE vs Graphify Claude Code memory comparison.

### Key steps

1. Install the CLI: uv tool install graphifyy (or pipx install graphifyy). Needs Python 3.10+.
2. Run graphify install to register the skill with your assistant.
3. In the assistant, run /graphify . to build the graph. Output goes to graphify-out/ (graph.html, GRAPH_REPORT.md, graph.json).
4. Query it with graphify query "<question>", graphify path "A" "B" or graphify explain "X".
5. Rebuild only changed files with /graphify . --update.

### Not found

The creator's own graph tooling or services are not named in the reel. The "Chemicalish Cat Club" sign-off is a transcription of the handle and wasn't searched. The claims about context use and ontology modelling are opinion, not checked.
