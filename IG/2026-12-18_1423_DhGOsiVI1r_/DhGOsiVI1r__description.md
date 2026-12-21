---
shortcode: "DhGOsiVI1r_"
url: "https://instagram.com/reel/DhGOsiVI1r_/"
type: "Reel"
author: "justinmendez.ai"
shared: "Dec 18, 2026, 02:23 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-21"
---

# Ontology for AI agents and Unity Catalog

A short talk on ontology as the next step in context engineering for AI agents, using Databricks' open-source Unity Catalog repo and an on-screen benchmark (Genie + Ontology at 91% accuracy versus 45% and 58% for two frontier agents, with fewer average tokens) as the example.

Written by claude-haiku-5-5.

## What it teaches

1. Give agents the structured relationships between your data, not just access to the data, so they don't have to reason out how pieces connect each time.
2. Define business concepts once, such as customer lifetime value, including which data to pull and where to get it.
3. Expect that a defined ontology saves the agent's internal thinking tokens and makes its answers more repeatable across runs.

## Source

* Link: Unity Catalog

## Caption

Ontology is going to become a term that you hear a lot more often when it comes to AI agents and I think it’s really just the next level in context engineering. It makes a lot of sense that if you want repeatable behavior from your agents that you start to not just give it your data, but you start to give it the structured relationship between those pieces of data so that it doesn’t have the opportunity to use more thinking time potentially making up a new way to represent that relationship between that data and that’s why I think data bricks here is really showing such a high token savings because the agent didn’t have to sit there and reason why one piece of data might connect with another or why a different piece of data doesn’t connect. I’ve listened to volunteers for deployed, engineers, talking about ontology and shout out to a couple the OG’s who are working on building agents of agents years ago that were really teaching me about ontology and how important that would become. They were so far ahead of the wave. #ai #agents #opensourcesoftware #contextengineering #databricks

## Research

* Verdict: Partly valid. The Unity Catalog repo exists and its README describes Unity Ontology, a prototype on the `ontology` branch. The README has no Genie benchmark, so the 91% vs 45%/58% figures come from the video, not the repo. The "1.6x accuracy, under half the tokens" claim is roughly consistent with the on-screen numbers, but the benchmark isn't confirmed in the repo.
* Checked: 2026-12-21 by claude-sonnet-5-5

### Resources

* [Unity Catalog (with Unity Ontology prototype) (github.com)](https://github.com/unitycatalog/unitycatalog): repo, found by search, verified, high confidence. The README describes Unity Ontology as an open, governed context layer for AI agents, and links to a guide and a demo on the `ontology` branch.

### Key steps

1. Open the unitycatalog/unitycatalog repo and switch to the `ontology` branch for the Unity Ontology prototype.
2. Read the Unity Ontology guide linked in the README. It covers concepts, MCP setup and the API.
3. Try the interactive demo on the `ontology` branch.
4. For plain Unity Catalog, start the server with `bin/start-uc-server`, then explore it with the CLI, DuckDB or the UI.
5. Define business concepts such as customer lifetime value once, including which data to use and where it lives, so agents reuse them.

### Not found

I couldn't find the Genie + Ontology benchmark (91% vs 45%/58%, token counts) in the repo README. It is probably in a Databricks announcement, which I didn't search for. Ontology is still a prototype, planned for Unity Catalog 1.0.
