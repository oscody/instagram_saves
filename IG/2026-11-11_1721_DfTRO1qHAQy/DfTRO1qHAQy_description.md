---
shortcode: "DfTRO1qHAQy"
url: "https://instagram.com/reel/DfTRO1qHAQy/"
type: "Reel"
author: "snackoverflowgeorge"
shared: "Nov 11, 2026, 05:21 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-11-12"
---

# Three approaches to building with coding agents

A creator compares three coding-agent skill repos by philosophy: process (Addy Osmani), constraints (Lauren Tan's pstack), and product (Matt Pocock). He presents them as the three parts of his own George Coding Agent.

Written by claude-haiku-5-5.

## What it teaches

1. Process approach (Addy Osmani's AgentSkills): use a linear 0-to-1 structure with a master index tree. If you don't know what you want yet, start with InterviewMe; when implementing, follow the series of steps, such as front-end UI engineering.
2. Constraints approach (Lauren Tan's pstack): build from the top down by hardening the codebase first. Put CI/CD, lint rules and other codebase-level constraints in the repo so you don't need a bottom-up structure. The creator says this works especially well for brownfield projects.
3. Product approach (Matt Pocock's skills): use the grill skill to set the general direction of the project, then work through PRDs and the edge cases of the idea. This focuses on the product itself.
4. Guiding principle (Bitter Lesson): set the rules of the game so the agent performs well, but don't over-instruct it. As models improve, some skills may become obsolete.
5. Combine the three into one agent by keeping process, constraints and product, and rank which rules will get removed first as models get better.

## Source

* Link: AgentSkills; pstack
* How to get it: comment PLUGIN (the creator says he will send the repos and his George Coding Agent to commenters)

## Caption

Week 2, Day 2 of becoming a 10x AI-native builder. Comment PLUGIN for the repos from this video and my George Coding Agent. Three approaches to building with coding agents.

## Research

* Verdict: Valid. All three repos exist and match the creator's descriptions. The only gated item is his own "George Coding Agent", which is sent by comment and has no public copy that I found. pstack's official home is Cursor's plugins repo, not a repo under Lauren Tan's name.
* Checked: 2026-11-12 by claude-sonnet-5-5

### Resources

* [addyosmani/agent-skills (github.com)](https://github.com/addyosmani/agent-skills): repo, found by search, verified, high confidence. Opened it. It has the using-agent-skills master index, interview-me and frontend-ui-engineering, as the creator describes.
* [pstack (backnotprop mirror of cursor/plugins/pstack) (github.com)](https://github.com/backnotprop/pstack): repo, found by search, verified, medium confidence. Opened it. It mirrors Poteto's (Lauren Tan's) pstack: rigorous-engineering skills centred on /poteto-mode. The upstream is cursor/plugins/pstack, which I did not open.
* [cursor/plugins pstack (upstream) (github.com)](https://github.com/cursor/plugins/tree/main/pstack): repo, found by search, not opened, medium confidence. The mirror's README names this as upstream. I did not open it.
* [mattpocock/skills (github.com)](https://github.com/mattpocock/skills): repo, found by search, verified, high confidence. Opened it. It has /grill-me and /grill-with-docs, plus /to-spec and /to-tickets as the closest to PRD.

### Already in IG saves

* Same: Web: [19 agent skills for AI coding agents (instagram.com)](https://instagram.com/p/DWz_6NTD6qc/) (`DWz_6NTD6qc`). Same link: addyosmani/agent-skills.
* Same: Web: [Matt Pocock's Claude Skills repo, by comment (instagram.com)](https://instagram.com/p/DYQCEK5OMrh/) (`DYQCEK5OMrh`). Same link: mattpocock/skills.
* Similar: Web: [Top five most-installed Claude skills ranking (instagram.com)](https://instagram.com/p/DcgvcNGsEa1/) (`DcgvcNGsEa1`). Mentions the grill-me skill on the skills.sh leaderboard.

### Key steps

1. Addy Osmani's skills: run `npx skills add addyosmani/agent-skills`, or in Claude Code `/plugin marketplace add addyosmani/agent-skills` then `/plugin install agent-skills@addy-agent-skills`.
2. Start with the using-agent-skills master index. For a vague request, use interview-me. For UI work, use frontend-ui-engineering.
3. pstack: run `npx skills add backnotprop/pstack`, or in Claude Code `/plugin marketplace add cursor/plugins` then `/plugin install pstack@cursor-plugins`. Start with /poteto-mode, which picks a playbook.
4. Matt Pocock's skills: run `npx skills@latest add mattpocock/skills -a <agent>`, or `claude plugin install mattpocock-skills@claude-plugins-official`.
5. In each repo, run /setup-matt-pocock-skills once. Then use /grill-me or /grill-with-docs to set direction, and /to-spec and /to-tickets for specs and tickets.

### Not found

The creator's George Coding Agent is sent only to people who comment PLUGIN. I found no public copy. I did not open cursor/plugins directly.
