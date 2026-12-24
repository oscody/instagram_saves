---
shortcode: "DfDicvEzz3n"
url: "https://instagram.com/reel/DfDicvEzz3n/"
type: "Reel"
author: "evielynchapman"
shared: "Dec 07, 2026, 02:07 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-24"
---

# Structuring a second brain so agents can find things

The creator argues that a folder of unstructured markdown files is not a second brain, because agents must search through everything and pull in irrelevant context. She says a light structure of types, folders and properties lets an agent find what it needs.

Written by claude-haiku-5-5.

## What it teaches

1. Work out the types of things in your notes (for example recipes, project notes, ideas), since each note is a different type.
2. Give every type its own folder. Start with a minimum set of six: tasks, projects, people, notes, meetings, and docs.
3. At the top of every markdown file, add a properties schema. Always include a type field (such as project or note).
4. Add more fields as needed, such as status, due date, or who is involved, or area (e.g. Marketing), so the agent can search and filter for exactly what it needs.

## Source

* How to get it: comment SCHEMA to receive the Map Your Second Brain prompt

## Caption

Comment SCHEMA to get your second brain setup the right way for your agent. 

A folder full of markdown files is not a second brain, no matter how many people tell you to dump everything in and let your agent sort it out.

With no structure, your agent wades through EVERYTHING to find one note, drags in context it doesn’t need, and gets worse the bigger the pile grows.

I’ve taught thousands of people to build second brains, and the fix is structure. Just not the overcomplicated kind that you’ve probably tried in the past.

Even Google agrees with me. Their new Open Knowledge Format is the same simple structure I’ve been running my agents on for years. And it’s deceptively simple.

## Research

* Verdict: Partly valid. The creator's free prompt page exists, and Google's Open Knowledge Format (June 12, 2026) does use markdown files with a required type field. "Same structure" is overstated, because OKF requires only that field and does not ask for a folder per type or the six folders.
* Checked: 2026-12-24 by claude-sonnet-5-6

### Resources

* [The Second Brain Schema Mapper (Ev Chapman) (pages.evchapman.com)](https://pages.evchapman.com/schema-mapper): prompt, found by search, verified, high confidence. Opened it: a free Mapping Brief you paste into your agent to draft a schema doc, matching the reel's 'Map Your Second Brain' offer; the prompt text is only sent after a signup form.
* [How to Build a Second Brain That Organises Itself (Ev Chapman blog) (evchapman.com)](https://www.evchapman.com/blog/how-to-build-a-second-brain-that-organises-itself/): guide, found by search, verified, high confidence. Opened it: by the same creator, with a public schema doc prompt covering folders, note types, properties and routing rules.
* [The Second Brain Starter Kit (Ev Chapman) (pages.evchapman.com)](https://pages.evchapman.com/second-brain-prompt): guide, found by search, verified, medium confidence. Opened it: a free emailed setup kit where the agent maps your areas, projects and people; related to the reel but not the prompt it names.
* [Google Cloud: How the Open Knowledge Format can improve data sharing (cloud.google.com)](https://cloud.google.com/blog/products/data-analytics/how-the-open-knowledge-format-can-improve-data-sharing): page, found by search, verified, high confidence. Opened it: dated June 12, 2026; markdown with YAML frontmatter, only 'type' required, no fixed folder layout.
* [Open Knowledge Format, current repo (v0.3) (github.com)](https://github.com/open-knowledge-format/open-knowledge-format): repo, found by search, not opened, medium confidence. The old GoogleCloudPlatform repo, which I opened, says it is deprecated and points here; I did not open this one.

### Already in the vault

* Vault: `AGENTS.md`: Your vault's current agent rules: PARA folders and frontmatter of only name and created, with no type field in the part read.
* Vault: `2. Areas/Second Brain/Second Brain guide/Obsidian Second Brain Principles.md`: Advice to keep folders simple, use links and tags, and track dates in frontmatter; it does not cover a type schema.

### Already in IG saves

* Similar: Web: [LLM knowledge base method from Andrej Karpathy (instagram.com)](https://instagram.com/p/DWwq0ZxFWvI/) (`DWwq0ZxFWvI`). Karpathy's LLM wiki method also organises markdown for an agent, using a schema file that sets the structure.
* Similar: Web: [AI second brain as text files (instagram.com)](https://instagram.com/p/DeKfTg5vIZz/) (`DeKfTg5vIZz`). Lays out a second brain as a set folder of text files with a CLAUDE.md that routes the agent to the right one.
* Similar: Web: [LLM wikis aren't worth it: plain files win (instagram.com)](https://instagram.com/p/DfFSZDvN6oV/) (`DfFSZDvN6oV`). Covers Interpretable Context Methodology, which uses folder structure to tell an agent what to load.
* Similar: Web: [Five free GitHub repos from Obsidian's CEO (instagram.com)](https://instagram.com/p/DgtmbIqhhPO/) (`DgtmbIqhhPO`). Includes kepano's ready-made Obsidian vault template with set folders and templates.

### Key steps

1. Get the official Mapping Brief from pages.evchapman.com/schema-mapper (signup form), or use the public prompt from the blog, given in the next steps.
2. Prompt: "Look through my second brain and build me a SCHEMA.md document that teaches an agent how my workspace is structured. Document:"
3. Continue the prompt: "Every folder or area and what belongs inside it. Every note type I use (tasks, ideas, projects, content, people, tools, etc.) including the exact properties, tags, or frontmatter each type requires and a real example from my notes."
4. Continue the prompt: "How notes link or relate to each other. Clear routing rules so an agent reading a raw note from my inbox knows which note type to create, how to format it, and where to put it."
5. End the prompt: "Ask me clarifying questions about anything that looks inconsistent before you write the final doc."
6. Correct the draft, then file a few test notes and give the agent feedback.
7. Optional: set up an inbox folder and a scheduled router skill that reads it, follows SCHEMA.md and files each note.

### Not found

The exact text of the Map Your Second Brain / Mapping Brief prompt is only sent after signup (the reel says to comment SCHEMA), and I found no public copy. The blog prompt is a shorter version by the same creator, not confirmed to be the same text.
