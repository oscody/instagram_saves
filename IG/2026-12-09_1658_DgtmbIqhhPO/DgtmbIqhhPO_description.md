---
shortcode: "DgtmbIqhhPO"
url: "https://instagram.com/reel/DgtmbIqhhPO/"
type: "Reel"
author: "nick_saraev"
shared: "Dec 09, 2026, 04:58 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-24"
---

# Five free GitHub repos from Obsidian's CEO

The post presents five GitHub repos from Obsidian CEO kepano's "second brain" stack, each with a short description: a personal vault template, a skills pack for Claude Code inside a vault, an AI wiki builder, Zettelkasten templates, and the official plugin and theme list. The full set of seven is offered by comment.

Written by claude-haiku-5-5.

## Source

* Link: kepano-obsidian, obsidian-skills, obsidian-wiki, Obsidian-Templates, obsidian-releases
* How to get it: Comment "OBSIDIAN" to receive all 7 repos

## Caption

Comment "OBSIDIAN" to get all 7 free GitHub repos from the Obsidian CEO's second brain stack.

The CEO of Obsidian just put his entire second brain on GitHub, and it's completely free.

There are seven repos in this stack, and here are the five you actually need.

The first is kepano-obsidian, his personal vault template with 4.7K stars.

It comes with ready made folders for daily notes, clippings, references, and templates.

You just copy his structure, so you're not building from an empty folder for months.

The second is obsidian-skills, with 50K stars.

It teaches Claude Code to work inside your vault, so it can handle your notes, your Bases, and even your canvases.

It also includes a skill that pulls clean text from web pages, which saves tokens.

The third is obsidian-wiki, where your AI agent takes whatever you read and makes linked notes out of it.

It handles docs, PDFs, and web links, and merges new knowledge into your existing pages.

Then it keeps them updated all on its own, and only reprocesses what changed.

The fourth is Obsidian-Templates, which gives you ready made Zettelkasten templates, so every note starts in the right shape.

And finally, there's obsidian-releases, the official list of every community plugin and theme.

So you can find any plugin or theme in one place.

#obsidian #secondbrain #kepano #claudecode #zettelkasten

## Research

* Verdict: Partly valid. The kepano-obsidian and obsidian-skills repos exist and match the post. Obsidian-wiki is by a third party (Ar9av), not the Obsidian CEO, so "his stack" is overstated. Star counts are out of date, now 7.5k and about 60k. I didn't open Obsidian-Templates or obsidian-releases. The "all 7" part is comment-for-DM only.
* Checked: 2026-12-24 by claude-sonnet-5-5

### Resources

* [kepano/kepano-obsidian (github.com)](https://github.com/kepano/kepano-obsidian): repo, found by search, verified, high confidence. Opened it: personal vault template with Daily, Clippings, References and Templates folders, 7.5k stars.
* [obsidianmd/obsidian-skills (github.com)](https://github.com/obsidianmd/obsidian-skills): repo, found by search, verified, high confidence. Fetching kepano/obsidian-skills returned this repo's content: skills for Markdown, Bases, JSON Canvas and defuddle web extraction, about 60k stars.
* [Ar9av/obsidian-wiki (github.com)](https://github.com/Ar9av/obsidian-wiki): repo, found by search, not opened, medium confidence. The search snippet says it ingests docs, PDFs and URLs into a wiki via an AI agent, which matches the post. I didn't open it, and it isn't by kepano.

### Key steps

1. Vault template: download kepano-obsidian as a ZIP, extract it, then open the folder as a new vault in Obsidian.
2. Skills for Claude Code: run `claude plugin marketplace add obsidianmd/obsidian-skills`.
3. Then run `claude plugin install obsidian@obsidian-skills`.
4. For other agents, run `npx skills add https://github.com/obsidianmd/obsidian-skills`, or copy plugins/obsidian/skills/ into the agent's skills folder.
5. Skills included: obsidian-markdown, obsidian-bases, json-canvas, obsidian-cli, obsidian-headless, defuddle (clean web text, fewer tokens), knap.
6. Wiki builder: clone Ar9av/obsidian-wiki and follow its README. Ingestion uses commands like /wiki-ingest.

### Not found

Obsidian-Templates (Zettelkasten) and obsidian-releases were not opened. The post's repo owner for Obsidian-Templates is unknown. The two repos the post leaves out of its "seven" were not identified. The comment-only list can't be checked.
