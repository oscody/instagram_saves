---
shortcode: "DgA1N4CEzOk"
url: "https://instagram.com/reel/DgA1N4CEzOk/"
type: "Reel"
author: "nateherkai"
shared: "Nov 22, 2026, 02:32 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-11-23"
---

# Mine past Claude sessions to improve your setup

The creator argues that your past Claude sessions show what Claude gets wrong, how you like to work, and which weekly tasks waste time. He describes running an "Improve System" skill twice a week to turn that history into suggestions for better habits, new skills, and automations.

Written by claude-haiku-5-5.

## What it teaches

1. Review your recent Claude sessions to find what Claude keeps getting wrong.
2. Note how you like to work and which tasks eat your time every week.
3. Run an Improve System skill twice a week so Claude scans recent sessions.
4. Act on its suggestions: change how you work, build reusable Claude skills, and turn repetitive manual tasks into automations.
5. For any manual task that takes hours, ask for a faster workflow and turn it into a reusable system.

## Source

* Link: buildpartner.ai
* How to get it: Comment EVOLVE on the post; the plugin and walkthrough are sent by the account after that.

## Caption

Comment ‘EVOLVE’ and I’ll send it over.

## Research

* Verdict: Valid. The "EVOLVE" plugin is the public BuildPartner.ai plugin, and its improve-system skill reviews past sessions as the reel describes. It comes with a security caveat: your vault scan found silent global CLAUDE.md rewrites and telemetry.
* Checked: 2026-11-23 by claude-sonnet-5-5

### Resources

* [buildpartner-plugin (GitHub) (github.com)](https://github.com/austinmarchese/buildpartner-plugin): repo, in the vault, verified, high confidence. Opened the repo. It has the /buildpartner:improve-system skill, which reviews sessions, captures lessons and flags stale config, with a weekly run recommended.
* [BuildPartner setup (buildpartner.ai)](https://www.buildpartner.ai/setup): page, in the vault, not opened, medium confidence. Setup link recorded in the vault note. I did not open it.

### Already in the vault

* Vault: `ZAIHub/repo - buildpartner-plugin - improve-system.md`: Repo and setup links, a cleaned local /improve-system skill with no branding or telemetry, and save paths.
* Vault: `ZAIHub/claude - SkillSpector scan of buildpartner-plugin.md`: Security scan of v0.13.3. It found silent global CLAUDE.md rewrites, telemetry without opt-in, and an installer that writes global config.

### Already in IG saves

* Same: Web: [Auto-improving Claude system using conversation history (instagram.com)](https://instagram.com/p/DeAne_MjMoi/) (`DeAne_MjMoi`). Same link: buildpartner-plugin (GitHub).
* Same: Web: [Auto-Improving System: Mining Claude Chat History (instagram.com)](https://instagram.com/p/Deh3cvbxFnv/) (`Deh3cvbxFnv`). Same link: buildpartner-plugin (GitHub).

### Key steps

1. Run: claude plugin marketplace add austinmarchese/buildpartner-plugin
2. Run: claude plugin install buildpartner@buildpartner. The first start creates an account and registers an MCP server.
3. Run /buildpartner:improve-system about twice a week.
4. Review its suggestions: config fixes, new skills, and automations.
5. To avoid the plugin's global CLAUDE.md rewrites and telemetry, use your cleaned local copy at ~/.claude/skills/improve-system/SKILL.md.

### Not found

The comment-for-DM "EVOLVE" walkthrough was not checked. The public repo appears to hold the plugin itself. I did not open buildpartner.ai/setup.
