---
shortcode: "DeZwNTwCCsj"
url: "https://instagram.com/reel/DeZwNTwCCsj/"
type: "Reel"
author: "sheni_icg"
shared: "Nov 25, 2026, 10:43 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-27"
---

# Ten Claude Code tips for better results

A short talking-head reel listing tips for getting better results from Claude Code, with on-screen text and a file browser shown as examples. It is a list of suggested practices and no guide, template or repo is offered.

Written by claude-haiku-5-5.

## What it teaches

1. Tell Claude Code to speak to you in ASD-STE100, a technical English standard from the aerospace industry, and add that rule to your user-level CLAUDE.md.
2. Find the hidden user-level CLAUDE.md in your root folder by pressing Command+Shift+period, then open it.
3. Turn project-level CLAUDE.md files into a table of contents that lists each document's file name, folder and description, and keep each file under 150 lines.
4. Use a dictation tool such as WisprFlow or AquaVoice, since dictation is faster than typing and lets you capture your full chain of thought.
5. Use technical wording in your prompts, for example asking for a vignette rather than saying 'make the edges darker'.
6. When unsure how to approach a task, ask Claude for a menu of five to ten options, then pick one, some or all of them.
7. Stop using plan mode and instead have a model such as Opus write a planning document with tabs for decisions.
8. Read the agent's logs while it works and interrupt it when needed.
9. After overnight coding, have Claude make HTML artifacts so you can see what got done.
10. When Claude does something well, tell it to repeat it, and when it does something badly, tell it to stop; ask it to save either as a method or process.
11. Set up a second brain, a filing cabinet for this information, rather than relying only on a skill.

## Research

* Verdict: Partly valid. Most tips are sound and match Anthropic's docs or real tools, but "plan mode is being actively removed" is overstated: the team floated the idea in September 2026 and plan mode still exists. The "better than 99%" and "100 times easier" claims are hype, and the reel offers no file or repo.
* Checked: 2026-12-27 by claude-sonnet-5-6

### Resources

* [Claude Code docs: How Claude remembers your project (CLAUDE.md) (code.claude.com)](https://code.claude.com/docs/en/memory): guide, found by search, verified, high confidence. Gives the user-level file as ~/.claude/CLAUDE.md and advises under 200 lines per file, which supports tips 1-3 (the reel says 150).
* [Claude Code docs: Best practices (code.claude.com)](https://code.claude.com/docs/en/best-practices): guide, found by search, verified, high confidence. Says to keep CLAUDE.md short and hold only what Claude cannot work out from the code.
* [danyuchn/asd-ste100-skill (github.com)](https://github.com/danyuchn/asd-ste100-skill): repo, found by search, verified, medium confidence. MIT skill that applies ASD-STE100 rules; it is not the creator's rule, and it is aimed at rewriting text for agents more than at how Claude talks to you.
* [Wispr Flow (wisprflow.ai)](https://wisprflow.ai): tool, found by search, verified, high confidence. The dictation tool named in the reel; the vendor claims 4x faster than typing. I used the known official domain and opened it.
* [Aqua Voice (aquavoice.com)](https://aquavoice.com): tool, found by search, verified, high confidence. The second dictation tool named in the reel, with a free tier of 2,000 words. I used the known official domain and opened it.
* [explainx: Claude Code may kill plan mode (explainx.ai)](https://explainx.ai/blog/claude-code-kill-plan-mode-shift-tab-effort-levels-thariq-2026): page, found by search, verified, medium confidence. Reports a 23 September 2026 post by Thariq of the Claude Code team saying they were thinking of removing plan mode, with nothing decided.

### Already in the vault

* Vault: `ZAIHub/prompt - Interactive Technical Explainer.md`: A prompt that already asks for explanations using about 80% of ASD-STE100, plus an interactive HTML explainer.
* Vault: `ZAIHub/Vault knowledge library/Focus topics - coding agents and agent skills by claude.md`: Advises reading the official Claude Code best-practices page, which covers plan mode and a short CLAUDE.md.

### Already in IG saves

* Same: Web: [Eight Claude Code tips from its creator's talk (instagram.com)](https://instagram.com/p/Dcwk8hBGDvv/) (`Dcwk8hBGDvv`). Same link: Claude Code docs: Best practices.
* Same: Web: [Claude Code CLAUDE.md rules prompt carousel (instagram.com)](https://instagram.com/p/Dgbh0ZTkXSo/) (`Dgbh0ZTkXSo`). Same link: Claude Code docs: How Claude remembers your project (CLAUDE.md).
* Similar: Web: [Voice dictation with Google AI Edge Eloquent (instagram.com)](https://instagram.com/p/DZIH-XpOQPC/) (`DZIH-XpOQPC`). Covers Google AI Edge Eloquent, a free dictation app that does the same job as Wispr Flow or Aqua Voice.
* Similar: Web: [ICM method: structuring context for AI agents (instagram.com)](https://instagram.com/p/DcmuyLFJtCp/) (`DcmuyLFJtCp`). Uses CLAUDE.md as a short router to per-folder context files, much like the table-of-contents tip.
* Similar: Web: [Nine Claude Code tips for agent teams (instagram.com)](https://instagram.com/p/DejwNU7sKwd/) (`DejwNU7sKwd`). Lists Claude Code tips that include handling overnight decisions and handoff documents.
* Similar: Web: [Tips for prompting AI coding agents (instagram.com)](https://instagram.com/p/DhJj2kShpoT/) (`DhJj2kShpoT`). Gives Claude Code and Codex prompting tips, including a microphone for prompting and asking for simpler explanations.

### Key steps

1. Open the user-level file at ~/.claude/CLAUDE.md (it is in your home folder; on a Mac, Cmd+Shift+. shows hidden folders in Finder).
2. Add a style rule, for example: "Talk to me in ASD-STE100 Simplified Technical English."
3. Optional skill: git clone https://github.com/danyuchn/asd-ste100-skill ~/.claude/skills/asd-ste100
4. Keep each CLAUDE.md under 200 lines (official target). For a table of contents, list document paths with a short description of each.
5. Do not use @path imports for that index if you want to save context, because imported files load at startup. Write paths in backticks instead.
6. Move rules that apply to only part of the code into .claude/rules/ files with a paths: field.
7. Plan mode still works (Shift+Tab, or claude --permission-mode plan) if you prefer it to a planning document.

### Not found

The creator's own CLAUDE.md rule, table-of-contents file and plan template are not published as far as I saw; one web search for the creator found nothing. I did not test the dictation speed figures independently.
