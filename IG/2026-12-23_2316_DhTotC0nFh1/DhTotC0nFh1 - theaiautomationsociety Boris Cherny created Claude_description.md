---
shortcode: "DhTotC0nFh1"
url: "https://instagram.com/p/DhTotC0nFh1/"
type: "Carousel"
author: "theaiautomationsociety"
shared: "Dec 23, 2026, 11:16 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-24"
---

# Boris Cherny's Claude Code usage tips

A carousel summarizing how Boris Cherny, creator of Claude Code, uses it now, with slides on handing off big jobs, short prompts, self-testing, and asking for hard tasks. The full list of tips is only available by comment request.

Written by claude-haiku-5-5.

## What it teaches

1. Hand Claude a big job and step away; it will flag when it needs you (the slide shows a task marked "Waiting on you").
2. Write short, outcome-focused prompts instead of long step-by-step instructions. Example: "fix the root causes for all our flakies. use the data from ci to find flakes. be exhaustive. do it weekly."
3. Have Claude try to break its own changes: save a "verify" skill that builds the project, runs the CLI on edge cases (odd or huge input, escaping halfway, the same input twice, --resume, -p, flag off), and reports what it ran or the build error.
4. When lost in a project, ask Claude to make a video explaining how the pieces fit together (the slide shows a pipeline of stages such as parser and generator).
5. Rely on other systems to check code for bugs and security problems rather than reading every line; he says he has not opened his IDE in about a month (podcast clip).
6. Ask for something too hard on purpose; if Claude can't do it, try again in a month or two.

## Source

* How to get it: Comment BORIS on the post to receive the 12 tips by DM

## Caption

theaiautomationsociety Boris Cherny created Claude Code, and he just shared 12 tips for how he uses it today.

Comment BORIS and we'll DM you all 12 tips in plain English, with prompts to paste.

Source: Posted Dec 23 on X. The podcast clip is from the Lex Fridman Podcast.
Photos: @bcherny, @lexfridman, @alexmichael, @MTSmkts on X

#ai #ainews #claudecode #claude #aitips

## Research

* Verdict: Valid. Boris Cherny did post a 12-part thread on Dec 23, 2026, and it is public, so there is no need to comment BORIS. The Lex Fridman transcript also has both the "IDE in about a month" line and "I stopped reading the code maybe six months ago."
* Checked: 2026-12-24 by claude-sonnet-5-6

### Resources

* [Boris Cherny's 12-tip thread on X (Dec 23, 2026) (x.com)](https://x.com/bcherny/status/2135821781680509089): guide, found by search, verified, high confidence. X itself refused the fetch, but the api.fxtwitter.com mirror showed Cherny's opening post dated Dec 23, 2026, plus tips 4 (verify skill) and 6 (flaky-test prompt) matching the slides.
* [How Boris Cherny uses Claude Code, with worked examples (Sulat) (news.sulat.com)](https://news.sulat.com/2026/12/24/boris-cherny-claude-code-workflow/): guide, found by search, verified, medium confidence. Third-party write-up listing all 12 habits with example prompts and a link to each tweet.
* [How Boris Cherny Uses Claude Code: 12 Tips (explainx.ai) (explainx.ai)](https://explainx.ai/blog/boris-cherny-how-i-use-claude-code-12-tips-december-2026): guide, found by search, verified, medium confidence. A second third-party summary of the same 12 tips, which agrees with the Sulat list.
* [Lex Fridman Podcast transcript: Boris Cherny and Katelyn Lesse (#507) (lexfridman.com)](https://lexfridman.com/boris-cherny-katelyn-lesse-transcript): video, found by search, verified, high confidence. Has the IDE line at 00:06:09 and the stopped-reading-code line at 01:10:55, the source of the post's clip.
* [Claude Code skills docs (bundled /verify) (code.claude.com)](https://code.claude.com/docs/en/skills): page, found by search, verified, high confidence. Official docs say Claude Code ships a /verify skill that builds and runs the app, and can save its recipe to .claude/skills/verify/SKILL.md.

### Already in the vault

* Vault: `ZAIHub/Vault knowledge library/Focus topics - coding agents and agent skills by claude.md`: Advises reading the official Claude Code best practices once, since many saved Boris Cherny tip posts repeat it. It does not have the Dec 23 thread.
* Vault: `ZAIHub/Vault knowledge library/Search - Self learning AI system for Instagram saves by claude.md`: Lists two earlier Boris Cherny CLAUDE.md saves (DVHiGM5DJRn, DV8qasfDWXx), not this thread.

### Already in IG saves

* Same: Web: [One agent with skill folders, not many agents (instagram.com)](https://instagram.com/p/DYAGJr9Rf-X/) (`DYAGJr9Rf-X`). Same link: Claude Code skills docs (bundled /verify).
* Similar: Web: [Boris Cherny's CLAUDE.md File Rules (instagram.com)](https://instagram.com/p/DV8qasfDWXx/) (`DV8qasfDWXx`). A CLAUDE.md rules file attributed to Cherny, a third-party reconstruction.
* Similar: Web: [Boris Cherny's CLAUDE.md workflow template (instagram.com)](https://instagram.com/p/DVHiGM5DJRn/) (`DVHiGM5DJRn`). A CLAUDE.md workflow template attributed to Cherny, though the attribution looks secondhand.
* Similar: Web: [Boris Cherny's 8 tips for mastering Claude Code (instagram.com)](https://instagram.com/p/DX9TVLojYTa/) (`DX9TVLojYTa`). Eight Claude Code tips from an earlier Boris Cherny talk.
* Similar: Web: [Claude Code setup and workflow tips carousel (instagram.com)](https://instagram.com/p/DbwmInXHFgH/) (`DbwmInXHFgH`). Claude Code setup and workflow tips tied to Cherny's "Mastering Claude Code in 30 minutes" talk.
* Similar: Web: [Eight Claude Code tips from its creator's talk (instagram.com)](https://instagram.com/p/Dcwk8hBGDvv/) (`Dcwk8hBGDvv`). Another eight-tip recap of Cherny's Claude Code advice, including verification.

### Key steps

1. Check work: run the built-in /verify, or keep your own recipe in .claude/skills/verify/SKILL.md. Have it start the app, use the changed feature with bad or edge-case input, and report what it saw or the startup error. For apps with a database or a multi-step build, run /run-skill-generator.
2. Prompt with the goal, the evidence source, the standard and how often, not the steps. Example from the slide: "fix the root causes for all our flakies. use the data from ci to find flakes. be exhaustive. do it weekly."
3. Schedule chores with /schedule or at claude.ai/code/routines (flaky tests, dead code, outdated docs). Run each once before leaving it alone.
4. Use auto mode. Allow legitimate blocked actions with /permissions, and add an "ask" rule for production deploys.
5. Keep docs/PRODUCT.md, docs/DESIGN.md and docs/SECURITY.md in the repo, and connect tools through MCP, starting with read-only access.
6. Review with /code-review medium, and give measurable targets (for example, CI p90 under 5 minutes) while requiring tests to keep passing.
7. When lost in code, ask for an explainer: a short video, an interactive page or a diagram of how a request flows.
8. The other tips: hand big jobs to Projects, run sessions in the cloud (claude --cloud, claude --teleport), and ask for things that seem too hard, retrying failures with newer models.

### Not found

X refused direct fetches (HTTP 402). Through a mirror I checked only the opening post and tips 4 and 6, and got summaries rather than exact wording. The other tips and the commands in them come from two third-party write-ups. The DM version with "prompts to paste" is comment-gated and was not seen.
