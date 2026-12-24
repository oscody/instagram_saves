---
shortcode: "Dgu3GW8EkoW"
url: "https://instagram.com/p/Dgu3GW8EkoW/"
type: "Carousel"
author: "simplifyinai"
shared: "Dec 10, 2026, 12:45 PM"
described_by: "claude-haiku-5-5"
described_at: "2026-12-24"
---

# book-to-skill: turn any book into a Claude skill

Announces book-to-skill, a free open-source tool that turns a book into a Claude skill. The post lists the files it generates: a SKILL.md with the main concepts and index, one file per chapter, a glossary, and a document of techniques, patterns, and algorithms.

Written by claude-haiku-5-5.

## Source

* Link: book-to-skill
* How to get it: Comment "AI" to get the full details sent by DM

## Caption

simplifyinai Comment “AI” and we’ll DM you the full details on this!

You can now turn any book into a Claude skill.

It’s called book-to-skill.

What it generates:

> A SKILL.md with the main concepts and full index
> A separate file for each chapter
> A glossary of key terms and references
> A document of every technique, pattern, and algorithm in the book

100% Free. Open-source.

## Research

* Verdict: Valid. book-to-skill is a real MIT-licensed public repo that generates the files the post lists. You don't need to comment "AI", and although the tool is free, the model usage for converting a book is not (the project estimates about $0.88 for a 244-page book).
* Checked: 2026-12-24 by claude-sonnet-5-6

### Resources

* [virgiliojr94/book-to-skill (github.com)](https://github.com/virgiliojr94/book-to-skill): repo, in the vault, verified, high confidence. Opened: it is MIT-licensed and generates SKILL.md, per-chapter files, glossary.md, patterns.md and cheatsheet.md, as the post describes.
* [book-to-skill performance notes (raw.githubusercontent.com)](https://raw.githubusercontent.com/virgiliojr94/book-to-skill/master/docs/performance.md): page, found by search, verified, high confidence. Its Think Python 2 row (244 pages, 19 chapters, 119K tokens, about $0.88) matches the table on screen; the cost is an estimate, not a measurement.

### Already in the vault

* Vault: `ZAIHub/Vault knowledge library/Focus topics - coding agents and agent skills by claude.md`: Has the repo link and a to-do to turn one study book into a skill with it.
* Vault: `ZAIHub/Vault knowledge library/Curriculum - coding agents and agent skills by claude.md`: Lists book-to-skill among your saved skill-building ideas.
* Vault: `ZAIHub/Vault knowledge library/IG review queue by claude.md`: F11, the book-to-skill task: sent once on Dec 23, no reply, due back Dec 26.
* Vault: `ZAIHub/Vault knowledge library/IG playbook review sheet by claude.md`: Unchecked item: convert a book into a chapter-by-chapter skill.
* Vault: `ZAIHub/Vault knowledge library/Focus topics - saves map and gaps by claude.md`: Counts book-to-skill under 'Turn content into skills'.

### Already in IG saves

* Same: Web: [Turn any book into a Claude skill (instagram.com)](https://instagram.com/p/DbWSx9QnNzs/) (`DbWSx9QnNzs`). Same link: virgiliojr94/book-to-skill.
* Similar: Web: [Build Claude Code agents from YouTube tutorials (instagram.com)](https://instagram.com/p/Db1USzsMNnZ/) (`Db1USzsMNnZ`). Turns source material into a skill or agent, but from a YouTube tutorial instead of a book.
* Similar: Web: [Turning an AI-fiction research paper into a Claude skill (instagram.com)](https://instagram.com/p/DcqQO4Kp4f9/) (`DcqQO4Kp4f9`). Turns a research paper into a reusable Claude skill.
* Similar: Web: [Let your AI doomscroll your saved reels (instagram.com)](https://instagram.com/p/Dd35zfeq9bR/) (`Dd35zfeq9bR`). Turns saved reels into Claude skills, with a public guide.

### Key steps

1. Install: `npx skills add virgiliojr94/book-to-skill`, or `git clone https://github.com/virgiliojr94/book-to-skill.git ~/.claude/skills/book-to-skill`.
2. From the skill folder, run `python3 scripts/extract.py --check` to see which text extractors you have.
3. OCR scanned PDFs first, for example `ocrmypdf input.pdf output.pdf`. MOBI and AZW files need Calibre.
4. Convert: `/book-to-skill <path|folder|glob> [skill-name]`. It accepts PDF, EPUB, DOCX, HTML, Markdown, TXT and more.
5. Query the new skill with `/<skill-name> <topic>`. Chapters load only when needed.
6. Keep skills made from copyrighted books private; the MIT license covers the converter, not the books.

### Not found

The creator's DM material was not seen; it isn't needed, since the repo is public. Answer accuracy of the generated skills is not measured, according to the README.
