---
shortcode: "DgbpL3VBZyC"
url: "https://instagram.com/reel/DgbpL3VBZyC/"
type: "Reel"
author: "benkimball.ai"
shared: "Dec 03, 2026, 11:25 AM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-27"
---

# Free Claude skills to clone apps

The speaker describes a set of free Claude Code skills, called the Replica Skill, that work together to recreate an existing app and improve on it. The reel names QuickBooks and Canva as examples of tools a combined version could cover.

Written by claude-haiku-5-5.

## What it teaches

1. Use a skill to analyze the entire app you want to recreate.
2. Use another skill to plan and build that app from scratch.
3. Use another skill to test the new version for bugs and problems.
4. Repeat this cycle for each piece of software you want to replicate.
5. Use a skill that analyzes the bad reviews of the original software, then apply those findings to improve your version with more features.

## Source

* How to get it: Comment the word "free" on the post to receive the link

## Caption

11 FREE Claude skills that can help you clone almost any app, fix the problems users complain about, and launch your own version. This is how you turn existing app ideas into your own products with AI. Wait until the end to see what’s possible! #ClaudeAI #ClaudeCode #ClaudeSkills #AITools #AppDevelopment

## Research

* Verdict: Partly valid. The free, MIT-licensed pack of eleven skills exists and matches the reel, including review mining and testing. "Stop paying for software" is overstated: it rebuilds features and flows only, promises no perfect clone, and you still pay for Claude and whatever your app runs on.
* Checked: 2026-12-27 by claude-sonnet-5-6

### Resources

* [Jakeschincariol/replica-skill (github.com)](https://github.com/Jakeschincariol/replica-skill): repo, found by search, verified, high confidence. Opened the repo: it has eleven free Claude skills matching the name and caption count, covering recon, build, test and bad-review mining (by Jake Schincariol, not the reel's creator; about 13k stars per the GitHub API).

### Already in the vault

* Vault: `1. Projects/RohnSecondBrain/Task On my Plate.md`: An open to-do to try website cloning with JCodesMore/ai-website-cloner-template, a related tool; Replica Skill itself is not in the vault.

### Already in IG saves

* Similar: Web: [Running REA via Pi harness on OpenRouter (instagram.com)](https://instagram.com/p/De-BmHeKTMd/) (`De-BmHeKTMd`). It uses the REA engine with a coding agent to reverse-engineer a paid PDF app.
* Similar: Web: [Craft Anything: AI tool to clone and rebuild apps (instagram.com)](https://instagram.com/p/DfQFQX3sPjY/) (`DfQFQX3sPjY`). Craft Anything is an open-source tool that inspects an existing app or site and has a coding agent rebuild it.

### Key steps

1. In Claude Code, run `/plugin marketplace add Jakeschincariol/replica-skill`, then `/plugin install replica-skill@replica-skill`. Commands are then namespaced, e.g. `/replica-skill:replica-recon`.
2. For plain command names instead: `git clone https://github.com/Jakeschincariol/replica-skill.git`, then `cp -r replica-skill/replica-* ~/.claude/skills/`. The helper tools need Python 3.8+.
3. Optional first check: run `/replica-entrepreneur` on the target app to see its recurring complaints and whether it is worth cloning.
4. Start with `/replica-recon` and the target app's URL. It maps screens, flows and data from public pages and your own account.
5. Then run `/replica-architect`, `/replica-design`, `/replica-build` and `/replica-backend`. Each reads the earlier output in the `replica/` folder.
6. Run `/replica-test` to log bugs by severity and `/replica-diff` to score parity with the original.
7. Run `/replica-entrepreneur` to plan improvements, then `/replica-brand` to rename and remove references to the original.
8. Finish with `/replica-launch` and `/replica-deploy`. Don't copy the original's code, assets, trademarks or content, and check its terms before launching.

### Not found

The creator's DM link (sent after commenting "free") was not seen, so the match to replica-skill rests on the name, skill count and features. I did not install or test the skills.
