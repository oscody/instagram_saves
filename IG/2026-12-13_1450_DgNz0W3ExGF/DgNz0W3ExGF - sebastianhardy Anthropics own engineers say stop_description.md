---
shortcode: "DgNz0W3ExGF"
url: "https://instagram.com/p/DgNz0W3ExGF/"
type: "Carousel"
author: "sebastianhardy_"
shared: "Dec 13, 2026, 02:50 PM"
described_by: "claude-haiku-5-5"
described_at: "2026-12-17"
---

# Anthropic engineers swap agents for skills

A seven-slide carousel claiming Anthropic's engineers stopped building a new AI agent for every task and now keep one Claude with a skill folder per job. It shows the folder layout and a claude.ai flow for building a skill.

Written by claude-haiku-5-5.

## What it teaches

1. Keep one Claude instead of building a separate agent for each job (coding, research, finance, marketing).
2. A skill is a folder: a SKILL.md file plus supporting files such as docs, slide decks, and a script like apply_template.py.
3. Pick one job and ask Claude to build a skill for it; let it interview you about how you really do the work.
4. Give Claude your best past examples so the skill is based on concrete work.
5. Define what 'done' means by listing checks a stranger could grade the work with; Claude runs each draft against them and shows the one that passes.
6. When Claude gets something wrong, change one line in the skill instead of arguing in the chat, so later runs already include the fix.

## Source

* Link: github.com/anthropics/skills

## Caption

sebastianhardy_ Anthropic’s own engineers say stop building AI agents. Here’s what they use instead.

Comment «PROMPTS» and I’ll send you the 3 prompts that build your first skill.

Follow @sebastianhardy_ for the AI systems I use to run the business.

#claude #anthropic #aiagents #claudeskills #aitools

## Research

* Verdict: Partly valid. The repo exists and skills are folders with a SKILL.md, as the post shows. "Anthropic's engineers say stop building agents" is a loose paraphrase, and the "3 prompts" guide is only sent by comment.
* Checked: 2026-12-17 by claude-sonnet-5-5

### Resources

* [anthropics/skills (github.com)](https://github.com/anthropics/skills): repo, in the post, verified, high confidence. Opened it. It is Anthropic's official Agent Skills repo: skill folders with SKILL.md, a template, a spec and document skills (docx, pdf, pptx, xlsx).

### Already in the vault

* Vault: `ZAIHub/Vault knowledge library/Curriculum - coding agents and agent skills by claude.md`: Curriculum on coding agents and agent skills, mentions SKILL.md
* Vault: `ZAIHub/Vault knowledge library/Focus topics - coding agents and agent skills by claude.md`: Focus topic page on agent skills

### Already in IG saves

* Same: Web: [Five Claude Code repos to install (instagram.com)](https://instagram.com/p/DVRu6GlDNHO/) (`DVRu6GlDNHO`). Same link: anthropics/skills.
* Same: Web: [Clean up CLAUDE.md for Opus 5.5 (instagram.com)](https://instagram.com/p/Dd15NcHvlNl/) (`Dd15NcHvlNl`). Same link: anthropics/skills.
* Similar: Web: [Claude Skills repo overview on GitHub (instagram.com)](https://instagram.com/p/DdZnbGqMfqO/) (`DdZnbGqMfqO`). Claude skills links post (comment 'skills').

### Key steps

1. Claude Code: run /plugin marketplace add anthropics/skills, then /plugin install example-skills@anthropic-agent-skills (or document-skills@anthropic-agent-skills).
2. Claude.ai (paid plans): upload a custom skill, or ask Claude to build one.
3. Make a folder named for the job, with SKILL.md inside. Start it with YAML frontmatter holding name (lowercase, hyphens) and description (what it does and when to use it).
4. Add instructions, examples and guidelines in the body. Put supporting docs and scripts, such as apply_template.py, in the same folder.
5. Ask Claude to interview you about how you do the job, and give it your best past examples.
6. List 'done' checks a stranger could grade the work with.
7. When Claude gets something wrong, edit one line in SKILL.md instead of correcting it in chat.

### Not found

The creator's '3 prompts that build your first skill' are only sent after a comment. I found no public copy.
