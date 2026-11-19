---
shortcode: "DfoCqQehwG3"
url: "https://instagram.com/reel/DfoCqQehwG3/"
type: "Reel"
author: null
shared: "Nov 18, 2026, 12:04 AM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-11-18"
---

# Three ways to use Claude mods

A short reel presenting three uses for Claude's new "mods" feature: running several Claude sessions that work together, a mod that picks the most cost-effective AI model for each task, and a custom Claude dashboard showing your to-dos, emails and meetings. The post ends by offering a full rundown to anyone who comments "free".

Written by claude-haiku-5-5.

## What it teaches

1. Run several Claude sessions that work together, with one finding potential clients, one writing cold emails to them, and one checking that the work is done right
2. Set up a mod that automatically picks the most cost-effective AI model for each task so higher-cost models aren't used where lower models would do
3. Build a custom Claude dashboard that shows your to-do list, emails to answer and content you're working on when you open Claude

## Source

* How to get it: Comment the word "free" to get the full rundown of mod features

## Caption

Claude JUST Got a HUGE Upgrade! 🤯 Wait until the end to see what this new Claude AI update can do! #Claude #ClaudeAI #ClaudeUpdate #ClaudeUpgrade #AITools ArtificialIntelligence AIUpdates TechNews AIProductivity FutureOfAI TechTok LearnAI

## Research

* Verdict: Partly valid. Claude Code mods are real and official. Mods can message other sessions, draw panes and send a request to a different model. "Biggest update ever" is hype. The model-picker and dashboard mods are ideas, not named mods, and the creator's "full rundown" is only sent by comment.
* Checked: 2026-11-18 by claude-sonnet-5-5

### Resources

* [Mods overview (Claude Code docs) (code.claude.com)](https://code.claude.com/docs/en/plugins/mods/overview): guide, in the vault, verified, high confidence. Opened it. Mods are plugins with JS/TS handlers that can draw panes, redirect a request to another model, and message other sessions.
* [Anthropic sample mods (claude-code-playground) (github.com)](https://github.com/anthropics/claude-code-playground/tree/main/claude-code/mods): repo, found by search, not opened, medium confidence. Linked from the official docs page I opened (token-weather, blast-radius, replay-theater). I did not open the repo.
* [Session Chats mod (aitmpl) (aitmpl.com)](https://www.aitmpl.com/component/mods/productivity/session-chats): tool, found by search, verified, medium confidence. Opened it. A community mod that shows messages between sessions as a tree pane. It loosely matches idea 1, not the clients and cold-email demo.
* [Claude Code cross-session messaging (9to5Mac) (9to5mac.com)](https://9to5mac.com/2026/08/07/claude-code-now-lets-sessions-talk-to-each-other-on-macos/): page, found by search, not opened, medium confidence. Search result describing sessions messaging each other. I did not open it.

### Already in IG saves

* Same: Web: [Claude Code mods for cutting token costs (instagram.com)](https://instagram.com/p/DfLO6vHsmHq/) (`DfLO6vHsmHq`). Same link: Mods overview (Claude Code docs).
* Similar: Web: [Two Claude Code mods to stop losing work (instagram.com)](https://instagram.com/p/Deo8i2rEQi5/) (`Deo8i2rEQi5`). Two Claude Code mods for auto-handoff before context compaction.

### Key steps

1. Update Claude Code to v2.1.287 or later (`claude update`). Mods are on by default.
2. Install a mod with `/plugin install name@marketplace`, or `claude plugin install name@marketplace` in your shell.
3. Or ask Claude in a session to write a mod, for example one that shows to-dos, emails and meetings in a pane.
4. Before installing a mod, run `claude plugin validate ./mod-dir` to see its hooks and calls. Mods run with your permissions.
5. For session messaging, try the Session Chats mod: `npx claude-code-templates@latest --mod productivity/session-chats`, then `cp -r .claude/skills/session-chats ~/.claude/skills/`.
6. Run `/reload-plugins` or start a new session, then check `/plugin` to confirm the mod loaded.

### Not found

The creator's \"free\" link is sent by comment, and no public copy was found. I found no named mod for cost-based model routing or for the to-do/email/meeting dashboard. I did not open the sample-mods repo or the 9to5Mac article. The post says "Claw", which is a transcription error for Claude.
