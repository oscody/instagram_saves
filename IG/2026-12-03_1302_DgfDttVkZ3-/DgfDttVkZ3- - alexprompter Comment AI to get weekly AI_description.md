---
shortcode: "DgfDttVkZ3-"
url: "https://instagram.com/p/DgfDttVkZ3-/"
type: "Carousel"
author: "alex_prompter"
shared: "Dec 03, 2026, 01:02 PM"
described_by: "claude-haiku-5-5"
described_at: "2026-12-26"
---

# Karpathy LLM Wiki prompt for Claude

The carousel presents Andrej Karpathy's LLM Wiki pattern, where Claude builds and maintains linked Markdown pages from your sources so answers build on a growing knowledge base instead of re-reading files for every question.

Written by claude-haiku-5-5.

## What it teaches

1. Keep raw sources (articles, papers, notes, transcripts, images, data) separate and unchanged, as evidence the wiki can cite.
2. Have the agent maintain a directory of Markdown wiki pages: source summaries, people or entity pages, concepts, comparisons, and evolving syntheses, linked to related claims and topics.
3. Keep a persistent schema file (such as CLAUDE.md) that sets the directory structure, page conventions, citation rules, and procedures for adding sources, answering questions, and maintaining the wiki, refined as you learn what works.
4. When a source is added, create a source page, integrate its findings into the relevant existing entity, concept, and synthesis pages, add cross-links, note disagreements with older material, update the index, and record the work in the log.
5. Raise interpretations that need judgment with the user; process sources one at a time or in batches and document the chosen approach in the schema.
6. When answering a question, start with the index, open the relevant pages and underlying sources when needed, and cite the evidence behind each claim.
7. Save useful comparisons, insights, or new syntheses from answers back as wiki pages and connect them to related pages.
8. Maintain index.md as a map with a link and short description for each page, organized by category and updated as knowledge changes.
9. Maintain log.md as an append-only, dated timeline of source ingests, significant queries, and wiki checks.
10. Periodically review the wiki for claims made stale by newer sources, contradictions, broken or missing links, orphan pages, and important subjects lacking their own page; flag unanswerable questions, suggest sources to fill gaps, and update pages when evidence resolves a problem.
11. Start with plain Markdown files and an index; add tools such as Obsidian, local search, or Git only when needed, without making them a prerequisite.
12. Build the system from Karpathy's original gist, using the condensed prompt wherever it leaves out detail, and adapt the details to your own sources and way of working; if the gist or file saving is unavailable, tell the user before proceeding.
13. Paste the prompt into Claude Opus 5.5 and build the system around your own sources.

## Source

* Link: https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f

## Caption

alex_prompter Comment “AI” to get weekly AI superpowers

Every time you ask Claude about your files, it reads and pieces everything together from scratch. Ask the same question next week and it does all that work again.

Andrej Karpathy’s LLM Wiki pattern fixes this. Claude builds and maintains a set of linked Markdown pages from your sources. Each new article, paper or note updates the pages it touches, flags where it disagrees with older material, and gets logged.

When you ask a question, Claude checks the wiki’s index first and cites the evidence. Useful answers get saved back as new pages. It also reviews itself for stale claims, contradictions and broken links.

It works with plain Markdown files, and Obsidian is optional. Paste it into Claude Opus 5.5 and build the system around your own sources.

Follow @AlexPrompter for more.
