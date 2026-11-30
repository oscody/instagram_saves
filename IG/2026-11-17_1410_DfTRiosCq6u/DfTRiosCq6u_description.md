---
shortcode: "DfTRiosCq6u"
url: "https://instagram.com/reel/DfTRiosCq6u/"
type: "Reel"
author: "aiwithbibek"
shared: "Nov 17, 2026, 02:10 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-11-22"
---

# Claude Obsidian: linked second brain from saved reads

A free Claude Code plugin that turns articles, papers and transcripts dropped into an inbox folder into linked Markdown notes in an Obsidian vault, which can be browsed in Graph view and queried with cited answers. It runs on plain files on your computer, with no cloud database.

Written by claude-haiku-5-5.

## What it teaches

1. Check the requirements: Claude Code, Python 3.11 or newer, and Obsidian for the visual side (Windows users should run it in WSL).
2. Install the plugin with two commands: `claude plugin marketplace add AgriciDaniel/claude-obsidian`, then `claude plugin install claude-obsidian@agricidaniel-claude-obsidian`.
3. Restart Claude Code after installing.
4. Open the folder you want as your vault and start Claude Code there with `claude`.
5. Run `/claude-obsidian:wiki` to set up the vault.
6. Drop papers, articles, transcripts or your own notes into the `inbox/` folder. The originals are kept untouched.
7. Run `/claude-obsidian:wiki-ingest` to turn what is in `inbox/` into linked notes, indexes and maps of content.
8. Run `/claude-obsidian:wiki-query` to ask a question and get an answer drawn from your vault, with citations, without changing any files.
9. Save the answers worth keeping as notes, one at a time, when you ask.
10. Run a health check to find dead links, orphan pages and gaps.

## Source

* Link: github.com/AgriciDaniel/claude-obsidian

## Caption

Claude Obsidian is a free Claude Code plugin that turns what you read into a linked second brain in Obsidian.

It's based on Andrej Karpathy's LLM Wiki pattern.

Drop a paper, an article, a transcript or your own notes into inbox/. Claude writes linked notes with sources, indexes and maps of content, and files them into one knowledge graph you can browse in Obsidian's Graph view.

Ask a question and it answers from what your vault already knows, with citations. A health check finds dead links, orphan pages and gaps. Everything stays as plain Markdown files on your computer, with no cloud database. No lock-in, no telemetry.

The catch: you need Claude Code and Python 3.11 or newer, and Windows users should run it in WSL.

Repo: https://github.com/AgriciDaniel/claude-obsidian

Save this if your notes are a mess.

#obsidian #claudecode #secondbrain

## Research

* Verdict: Valid. The repo exists and matches the post's install commands, slash commands, requirements and claims (MIT, plain Markdown, no telemetry). The post is accurate.
* Checked: 2026-11-22 by claude-sonnet-5-5

### Resources

* [AgriciDaniel/claude-obsidian (github.com)](https://github.com/AgriciDaniel/claude-obsidian): repo, in the post, verified, high confidence. README lists the same install commands, Python 3.11+, /wiki, /wiki-ingest, /wiki-query, inbox/ and the Karpathy LLM Wiki basis.

### Already in IG saves

* Similar: Web: [Compass: a free Obsidian life-journaling vault (instagram.com)](https://instagram.com/p/DeRM7RVjZLw/) (`DeRM7RVjZLw`). Same creator (AgriciDaniel). Compass is an Obsidian second-brain setup with plugins, a different repo.

### Key steps

1. claude plugin marketplace add AgriciDaniel/claude-obsidian
2. claude plugin install claude-obsidian@agricidaniel-claude-obsidian, then restart Claude Code
3. Open your vault folder and run `claude` there
4. Run /claude-obsidian:wiki to set up the vault (it shows a preview first, and can adopt an existing vault)
5. Put sources in inbox/ and run /claude-obsidian:wiki-ingest
6. Ask questions with /claude-obsidian:wiki-query (read-only, with citations)
7. Keep good answers with /claude-obsidian:save
8. Run /claude-obsidian:wiki-lint for dead links, orphan pages and missing metadata
