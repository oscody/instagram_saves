---
shortcode: "DgjOSQ3oj-4"
url: "https://instagram.com/reel/DgjOSQ3oj-4/"
type: "Reel"
author: "lostandlucky"
shared: "Dec 10, 2026, 12:46 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-23"
---

# Agents vs. folder structure: Anthropic claim

The speaker says Anthropic's "Agent Skills" talk argues for organized folder structure instead of agents, and he points viewers to a public GitHub repo on folder structure, shown on screen as RinDig/icm-architect. The post is mainly an opinion rant about being called an idiot for criticizing agents.

Written by claude-haiku-5-5.

## Source

* Link: github.com/RinDig/icm-architect

## Caption

How much more evidence do I need to give y'all.

## Research

* Verdict: Partly valid. The repo is real, public and does what the reel says. The Anthropic talk says to stop rebuilding a new agent per domain and to give one general agent skills (folders of instructions and scripts), not that agents are a waste of time or that folders replace them.
* Checked: 2026-12-23 by claude-sonnet-5-6

### Resources

* [RinDig/icm-architect (github.com)](https://github.com/RinDig/icm-architect): repo, in the post, verified, high confidence. Opened the repo and README: an MIT-licensed agent skill that designs or restructures folders into ICM workspaces, matching the repo name shown on screen.
* [Don't Build Agents, Build Skills Instead (Barry Zhang & Mahesh Murag, Anthropic) (ai.engineer)](https://www.ai.engineer/talks/agent-skills): page, found by search, verified, high confidence. The talk page shows the two Anthropic speakers arguing for skill folders on top of a general agent, which is the video the reel refers to.
* [Interpretable Context Methodology (RinDig) (github.com)](https://github.com/RinDig/Interpretable-Context-Methodology): repo, in the vault, not opened, high confidence. The vault's focus-topics note and earlier saved posts link it as the method behind icm-architect; not opened this time.

### Already in the vault

* Vault: `ZAIHub/Interest digest/claude - interest digest 2026-12-07.md`: Lists RinDig/icm-architect with its link and a one-line description; 'Would save' is unticked. No install steps.
* Vault: `ZAIHub/Vault knowledge library/Focus topics - coding agents and agent skills by claude.md`: Recommends reading the ICM method and links the Interpretable-Context-Methodology repo, not icm-architect.
* Vault: `ZAIHub/Vault knowledge library/IG playbook review sheet by claude.md`: Has an unticked item on stage-scoped context folders (ICM).

### Already in IG saves

* Same: Web: [ICM method: structuring context for AI agents (instagram.com)](https://instagram.com/p/DcmuyLFJtCp/) (`DcmuyLFJtCp`). Same link: Interpretable Context Methodology (RinDig).
* Same: Web: [LLM wikis aren't worth it: plain files win (instagram.com)](https://instagram.com/p/DfFSZDvN6oV/) (`DfFSZDvN6oV`). Same link: Interpretable Context Methodology (RinDig).
* Similar: Web: [One agent with skill folders, not many agents (instagram.com)](https://instagram.com/p/DYAGJr9Rf-X/) (`DYAGJr9Rf-X`). An earlier post by the same creator about Claude Agent Skills as folders that one agent loads when needed.
* Similar: Web: [Anthropic engineers swap agents for skills (instagram.com)](https://instagram.com/p/DgNz0W3ExGF/) (`DgNz0W3ExGF`). Makes the same 'Anthropic says stop building agents, use skill folders' claim, linking anthropics/skills.

### Key steps

1. Get the icm-architect folder from github.com/RinDig/icm-architect and keep that folder name, since a skill's name must match its folder.
2. Claude Code: put it in ~/.claude/skills/ (or .claude/skills/ in a project). Codex: ~/.agents/skills/ or .agents/skills/.
3. Claude apps: zip the folder and upload it under Customize → Skills. Other models: give them the folder, or paste SKILL.md and the files it points to.
4. To build a new workspace, ask the agent "build me a workspace for X" or "structure this for agents".
5. To convert an existing folder, repo or vault, say "ICM this". It audits and proposes a migration map for your approval before moving anything.
6. Expect numbered stage folders, plain markdown files for state, and AGENTS.md as the entry file, with a check at the end of each step.
7. Validate with the 'walk test': an agent with no memory should be able to orient itself and report status from the files alone.

### Not found

I did not watch the Anthropic video or read a transcript, so the talk is checked against its AI Engineer talk page. I did not check the creator's claims about view counts, comments, or his earlier video.
