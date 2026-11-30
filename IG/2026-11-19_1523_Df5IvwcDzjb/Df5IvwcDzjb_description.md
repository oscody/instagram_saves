---
shortcode: "Df5IvwcDzjb"
url: "https://instagram.com/reel/Df5IvwcDzjb/"
type: "Reel"
author: "agentic.james"
shared: "Nov 19, 2026, 03:23 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-11-22"
---

# Cross-machine semantic search over coding agent transcripts

The post describes cass, an open source tool that indexes session logs from 30+ coding agents into one local SQLite database, with optional local-model semantic search. It explains how to share one searchable archive across several computers.

Written by claude-haiku-5-5.

## What it teaches

1. Install cass, which collects conversation logs from coding agent harnesses into one local SQLite database.
2. Enable cass's bundled local model so agents can run semantic search over past transcripts.
3. Choose one computer as the home machine that holds the central database.
4. Connect the local databases on every other computer to the home machine over Tailscale.
5. Install cass on each of those computers.
6. Point the home cass CLI at the remote databases so searches cover all machines.

## Source

* How to get it: Comment CASS on the post; the repo and customized setup are sent by the account

## Caption

Comment CASS for full system 👇

I can search through every conversation my agents have ever had. cass is an open source tool by Jeffrey Emanuel that indexes the session logs of 30+ coding agents into one local SQLite database, with optional semantic search.

## Research

* Verdict: Valid. cass is a real open-source Rust tool by Jeffrey Emanuel (Dicklesworthstone) that indexes 30+ coding agents' session histories and offers hybrid search. The creator's customized multi-machine setup is only sent by DM or comment, and I found no public copy.
* Checked: 2026-11-22 by claude-sonnet-5-5

### Resources

* [coding_agent_session_search (cass) (github.com)](https://github.com/Dicklesworthstone/coding_agent_session_search): repo, found by search, verified, high confidence. The repo describes a Rust TUI/CLI that indexes local coding agent session history from 30+ providers, with hybrid search and JSON output for agents.

### Key steps

1. Install cass with the repo's install.sh (Linux/macOS) or install.ps1 (Windows).
2. Run cass to index your agent session logs into the local database.
3. Enable the local semantic model so agents can search past transcripts.
4. Pick one home machine and join all your machines over Tailscale.
5. Install cass on each other machine.
6. Point the home machine's cass CLI at the remote databases. Check the README for the exact remote or sources command, because I couldn't confirm it.

### Not found

The creator's customized cross-machine setup and the repo he sends by comment. I found no public copy. I also did not confirm that cass has a built-in remote-sources feature, because the repo page I fetched did not mention one. The ADE "Cortex" product was not looked up.
