---
shortcode: "Dgu3HbOtOwT"
url: "https://instagram.com/reel/Dgu3HbOtOwT/"
type: "Reel"
author: "jackroberts___"
shared: "Dec 10, 2026, 08:49 AM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-24"
---

# Three Claude Code setup changes to copy today

A reel summarizing Lydia Hallie's "Rethinking Claude Code Best Practices" talk, presenting three setup changes for Claude Code. It shows the mode-switch menu (Shift+Tab to reach auto mode) and a sandbox diagram that blocks access to ~/.ssh and evil.com while allowing my-app.

Written by claude-haiku-5-5.

## What it teaches

1. Keep CLAUDE.md short: include only what Claude cannot work out from your project, and skip anything your files already explain.
2. Turn on auto mode (Shift+Tab cycles to it) so you stop approving every step yourself. A separate reviewer checks each action and stops the ones it won't allow.
3. Set hard limits in settings, not in prompts: use permission rules and a sandbox for shell commands, since a warning in the prompt does not stop Claude from doing something.

## Source

* How to get it: Comment "RULES" to get the setup guide (keyword: RULES)

## Caption

Comment "RULES" and I'll send you the setup guide.

Most Claude Code problems start in the setup.

Not the prompt.

A long CLAUDE.md feels safe.

But Claude already reads your files.

Approving every step feels safe too.

Mostly it just slows you down.

And "never do this" in a prompt is a request.

Real limits live in your settings.

Like a fence versus a "keep out" sign.

Set it up once. Let Claude work.

#claudecode #anthropic #claudemd #automode #aiagents

## Research

* Verdict: Valid. The talk exists and public write-ups confirm all three tips. The "RULES" setup guide is only sent by DM, but the talk and Anthropic docs are public.
* Checked: 2026-12-24 by claude-sonnet-5-5

### Resources

* [Rethinking Claude Code Best Practices – Lydia Hallie (AI Engineer 2026) (youtube.com)](https://www.youtube.com/watch?v=vlfCjWuv4es): video, found by search, not opened, medium confidence. Linked as the talk source in the DevelopersDigest write-up. I did not open the video itself.
* [DevelopersDigest: Lydia Hallie's talk summary (developersdigest.tech)](https://www.developersdigest.tech/blog/lydia-hallie-rethinking-claude-code-best-practices-ai-engineer-2026): guide, found by search, verified, high confidence. I opened it. It covers lean CLAUDE.md, auto mode, deny rules and sandbox, matching the reel's three points.
* [Claude blog: auto mode default in Claude Code (claude.com)](https://claude.com/blog/auto-mode-default-in-claude-code): page, found by search, not opened, medium confidence. Linked by the write-up as Anthropic's auto mode announcement. I did not open it.

### Already in IG saves

* Same: Web: [AI engineer roadmap in eight sections (instagram.com)](https://instagram.com/p/DRyb55XDe_a/) (`DRyb55XDe_a`). Same link: Rethinking Claude Code Best Practices – Lydia Hallie (AI Engineer 2026).
* Same: Web: [Google's guide to building a financial analyst assistant (instagram.com)](https://instagram.com/p/DSawWiYEwNN/) (`DSawWiYEwNN`). Same link: Rethinking Claude Code Best Practices – Lydia Hallie (AI Engineer 2026).
* Same: Web: [Breaking news: free 4-hour business funding course (instagram.com)](https://instagram.com/p/DVe-JoniaEz/) (`DVe-JoniaEz`). Same link: Rethinking Claude Code Best Practices – Lydia Hallie (AI Engineer 2026).
* Same: Web: [12 Videos to Master Character Arcs Faster (instagram.com)](https://instagram.com/p/DYuoAY-MVZZ/) (`DYuoAY-MVZZ`). Same link: Rethinking Claude Code Best Practices – Lydia Hallie (AI Engineer 2026).
* Same: Web: [Diagram for learning any skill (instagram.com)](https://instagram.com/p/DZ36x_YA2op/) (`DZ36x_YA2op`). Same link: Rethinking Claude Code Best Practices – Lydia Hallie (AI Engineer 2026).
* Same: Web: [Coding is logic building, not syntax (instagram.com)](https://instagram.com/p/DZalExDujId/) (`DZalExDujId`). Same link: Rethinking Claude Code Best Practices – Lydia Hallie (AI Engineer 2026).
* Same: Web: [Storytelling resources to study in two hours (instagram.com)](https://instagram.com/p/DZpLH93RBgo/) (`DZpLH93RBgo`). Same link: Rethinking Claude Code Best Practices – Lydia Hallie (AI Engineer 2026).
* Same: Web: [Free six-hour Claude certification course pitch (instagram.com)](https://instagram.com/p/DbRpu01gzLI/) (`DbRpu01gzLI`). Same link: Rethinking Claude Code Best Practices – Lydia Hallie (AI Engineer 2026).

### Key steps

1. Trim CLAUDE.md to what Claude can't learn from the code. Remove emphatic NEVER or IMPORTANT lines written for older models, and run the prompt-audit command to check it.
2. Switch to auto mode with Shift+Tab. Describe your trusted repos, domains and buckets in plain English in settings, because the classifier reads that text.
3. Add deny rules for irreversible actions, such as reading .env or discarding uncommitted changes. They are checked before the classifier, so commit them to the repo.
4. Turn on the sandbox so the limits also apply to child processes. Add explicit rules for sensitive paths like ~/.ssh, and allow only the network domains you need.
5. Use hooks for checks that must run. A failing hook must exit with code 2 to send Claude back to fix it.

### Not found

The "RULES" setup guide is sent by DM and has no public copy. I didn't open the YouTube talk or Anthropic's blog post, and the sources disagree on some dates and model names. Check exact settings syntax in the Claude Code docs.
