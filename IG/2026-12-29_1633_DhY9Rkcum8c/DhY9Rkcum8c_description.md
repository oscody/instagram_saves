---
shortcode: "DhY9Rkcum8c"
url: "https://instagram.com/reel/DhY9Rkcum8c/"
type: "Reel"
author: "itisjiwan"
shared: "Dec 29, 2026, 04:33 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-29"
---

# Recalling past chats with transcript prompts

Lauren Tan explains that each new chat starts from zero, so she has the agent read past Claude Code transcripts to recover context, and wraps this in a skill called recall. The post shares two prompts: one to start a new chat, and one to run weekly to turn repeated corrections into lint rules or skills.

Written by claude-haiku-5-5.

## What it teaches

1. At the start of a new chat, paste a prompt asking the agent to read your past chat transcripts for the project from the last 7 days in ~/.claude/projects.
2. Ask for a 5-bullet report: where the work stands, what was decided, what was tried and failed, and what comes next.
3. Wait for the agent's summary before continuing the work.
4. Once a week, ask the agent to go through past transcripts and find the times you had to step in and correct it.
5. Group those corrections and, for each one that keeps coming back, suggest a lint rule or a new skill.
6. Optionally, package this transcript-reading workflow as a reusable skill (recall, in pstack) so you don't have to write the long prompt each time.

## Source

* Link: github.com/cursor/plugins

## Caption

Your new chat forgot everything. Your old one didn't.

Every new chat starts from zero, and all the good context stays behind in the last one. Lauren Tan's fix: have the agent read the past transcripts. They show the real process, not an abstract idea in your head. Lauren turned that into a skill called recall.

Copy this into a new chat:
"Read my past chat transcripts for this project from the last 7 days (Claude Code keeps them in ~/.claude/projects). Tell me in 5 bullets: where the work stands, what we decided, what we tried that failed, and what comes next. Then wait."

And once a week:
"Go through my past transcripts and find the times I had to step in and correct you. Group them, and suggest a lint rule or a new skill for each one that keeps coming back."

(Both prompts are ours.) The recall skill is in pstack: github.com/cursor/plugins

What do you explain again in every new chat?

Follow @itisjiwan for more AI coding tricks.

🎙 Lauren Tan, live with Matt Pocock (clip edited for length and order)
Full talk: youtube.com/watch?v=MN9dGgmLyso

#aicoding #claudecode #codingagents #agentskills #softwareengineering

## Research

* Verdict: Valid. pstack in cursor/plugins has a real /recall skill that rebuilds recent context from past chats, and Claude Code saves transcripts in ~/.claude/projects. By default they are deleted after 30 days, and CLAUDE.md and auto memory do carry some context into new chats, so "starts from zero" is a simplification.
* Checked: 2026-12-29 by claude-sonnet-5-6

### Resources

* [pstack /recall skill (cursor/plugins) (raw.githubusercontent.com)](https://raw.githubusercontent.com/cursor/plugins/main/pstack/skills/recall/SKILL.md): repo, in the post, verified, high confidence. The post points to cursor/plugins; the skill file mines the last 7 days of chat history, checks git and GitHub, and writes a status brief.
* [pstack plugin README and install (github.com)](https://github.com/cursor/plugins/tree/main/pstack): repo, in the post, verified, high confidence. Opened it: it is by poteto (Lauren Tan), lists /recall, /correct, /reflect and /automate-me, and gives install steps.
* [pstack /correct skill (raw.githubusercontent.com)](https://raw.githubusercontent.com/cursor/plugins/main/pstack/skills/correct/SKILL.md): repo, found by search, verified, high confidence. Does the job of the weekly prompt by turning repeated mistakes into architecture, lint, test or doc fixes, though it looks at commits, reverts and reviews rather than chat transcripts.
* [LIVE: Poteto (creator of pstack) on shipping 1,000's of PR's a month at SpaceX (youtube.com)](https://www.youtube.com/watch?v=MN9dGgmLyso): video, in the post, not opened, medium confidence. The caption links it as the full talk; the page title matches, but I could not read the description or transcript to find the clip.
* [Claude Code docs: the .claude directory (code.claude.com)](https://code.claude.com/docs/en/claude-directory): guide, found by search, verified, high confidence. Confirms transcripts are stored under ~/.claude/projects and cleaned up after 30 days by default.

### Already in the vault

* Vault: `3. Resources/0. note idea draft/study - Lauren Tan, SpaceXSI.md`: Lauren Tan's talk, including turning every correction into a lint rule, type or test. It does not cover recall or transcript mining.
* Vault: `3. Resources/0. note idea draft/claude local files debug.md`: Where Claude Code sessions are stored (~/.claude/projects/) and how to open that folder on a Mac.

### Already in IG saves

* Same: Web: [AI engineer roadmap in eight sections (instagram.com)](https://instagram.com/p/DRyb55XDe_a/) (`DRyb55XDe_a`). Same link: LIVE: Poteto (creator of pstack) on shipping 1,000's of PR's a month at SpaceX.
* Same: Web: [Google's guide to building a financial analyst assistant (instagram.com)](https://instagram.com/p/DSawWiYEwNN/) (`DSawWiYEwNN`). Same link: LIVE: Poteto (creator of pstack) on shipping 1,000's of PR's a month at SpaceX.
* Same: Web: [Breaking news: free 4-hour business funding course (instagram.com)](https://instagram.com/p/DVe-JoniaEz/) (`DVe-JoniaEz`). Same link: LIVE: Poteto (creator of pstack) on shipping 1,000's of PR's a month at SpaceX.
* Same: Web: [12 Videos to Master Character Arcs Faster (instagram.com)](https://instagram.com/p/DYuoAY-MVZZ/) (`DYuoAY-MVZZ`). Same link: LIVE: Poteto (creator of pstack) on shipping 1,000's of PR's a month at SpaceX.
* Same: Web: [Diagram for learning any skill (instagram.com)](https://instagram.com/p/DZ36x_YA2op/) (`DZ36x_YA2op`). Same link: LIVE: Poteto (creator of pstack) on shipping 1,000's of PR's a month at SpaceX.
* Same: Web: [Coding is logic building, not syntax (instagram.com)](https://instagram.com/p/DZalExDujId/) (`DZalExDujId`). Same link: LIVE: Poteto (creator of pstack) on shipping 1,000's of PR's a month at SpaceX.
* Same: Web: [Storytelling resources to study in two hours (instagram.com)](https://instagram.com/p/DZpLH93RBgo/) (`DZpLH93RBgo`). Same link: LIVE: Poteto (creator of pstack) on shipping 1,000's of PR's a month at SpaceX.
* Same: Web: [Free six-hour Claude certification course pitch (instagram.com)](https://instagram.com/p/DbRpu01gzLI/) (`DbRpu01gzLI`). Same link: LIVE: Poteto (creator of pstack) on shipping 1,000's of PR's a month at SpaceX.

### Key steps

1. In Claude Code, run `/plugin marketplace add cursor/plugins`, then `/plugin install pstack@cursor-plugins`. In Cursor, run `/add-plugin pstack`.
2. Run `/pstack:setup-pstack` once to choose models.
3. When starting or resuming work, run `/pstack:recall` with the topic. It covers the last 7 days of the current workspace by default.
4. Read the brief (summary, threads, recurring problems, next move) before continuing.
5. For repeated mistakes, run `/pstack:correct`. It fixes them in the repo through design, types or lints, tests, and only then written rules.
6. To keep transcripts longer than 30 days, raise `cleanupPeriodDays` in ~/.claude/settings.json.
7. Transcripts are stored in plaintext and can contain secrets that tools printed, so keep that in mind before keeping them longer.

### Not found

I did not find the clip's exact passage in the full YouTube video, because only the page title loaded. I read the skill files as summaries, not word for word, and did not run them.
