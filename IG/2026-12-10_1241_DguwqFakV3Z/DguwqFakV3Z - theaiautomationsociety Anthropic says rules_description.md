---
shortcode: "DguwqFakV3Z"
url: "https://instagram.com/p/DguwqFakV3Z/"
type: "Carousel"
author: "theaiautomationsociety"
shared: "Dec 10, 2026, 12:41 PM"
described_by: "claude-haiku-5-5"
described_at: "2026-12-24"
---

# Rules to drop for newer Claude models

A nine-slide carousel listing prompting habits Anthropic says to drop for newer Claude models, with cost and accuracy figures from its own test. Each slide pairs a rule with a chart or quote.

Written by claude-haiku-5-5.

## What it teaches

1. Don't tell Claude to "double-check your work"; newer models check their own work, and the ritual added 23% cost with no accuracy gain.
2. Delete the words IMPORTANT, MUST, and CRITICAL from prompts; a "be extra careful on every ticket" booster raised cost 11%, so use the effort setting instead.
3. Don't force subagent use; requiring a specialist for fact-finding raised cost 55%. Offer a subagent and let Claude decide.
4. Give Claude the goal and the reason, not every step; Claude Code removed over 80% of its system prompt, including many fixed rules, with no measurable loss on coding evaluations.
5. Give enough token budget; with a 6,000-token budget Claude finished 41% of late-shift tickets, while 40,000 tokens finished all of them.
6. To audit Claude Code instructions such as CLAUDE.md and skills, update Claude, start a session, and run /doctor prompt-audit. For your own agents, the post names /claude-api prompt-audit and /claude-api harness-audit.
7. Asking Opus 5.5 to write out its reasoning can now get a request declined.

## Source

* Link: claude.dev

## Caption

theaiautomationsociety Anthropic says rules written for older Claude models, like "double-check your work" and IMPORTANT, now make it cost more and work no better.

Source: Anthropic's claude.dev post "Unhobbling agent harnesses" (Dec 8). Numbers from its own test. Meme: @p_wilfried_ on X.

#ai #ainews #claudecode #claude #anthropic

## Research

* Verdict: Valid. The source is Lance Martin's Dec 8 post on claude.dev, and the carousel's figures and commands match it. The cost and accuracy numbers come from Anthropic's own support-desk benchmark, so treat them as illustrative, not as what you will save.
* Checked: 2026-12-24 by claude-sonnet-5-6

### Resources

* [Unhobbling Agent Harnesses (Lance Martin, claude.dev, Dec 8, 2026) (claude.dev)](https://claude.dev/blog/unhobbling-agent-harnesses/): guide, found by search, verified, high confidence. Opened it: it has the same figures (23%, 11%, 55%, 80%, 41% vs 100%), the same audit commands and the Opus 5.5 note about writing out reasoning.
* [anthropics/skills claude-api skill (prompt-audit and harness-audit) (github.com)](https://github.com/anthropics/skills/tree/main/skills/claude-api): repo, found by search, verified, high confidence. The blog links it as the source of the commands, and its SKILL.md lists both prompt-audit and harness-audit subcommands.
* [Refusals and fallback (Claude docs) (platform.claude.com)](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback): page, found by search, verified, medium confidence. Supports the last slide: asking Claude to write out its reasoning can be refused (category reasoning_extraction). I reached it by its docs address rather than from a search result.

### Already in the vault

* Vault: `ZAIHub/claude-api prompt-audit 2026-10-24.md`: Your own run of /claude-api prompt-audit on the vault instruction files, with fixes and open decisions.
* Vault: `ZAIHub/Claude Code doctor cleanup 2026-10-24.md`: A /doctor cleanup of your Claude Code setup, linked to the prompt-audit note.
* Vault: `ZAIHub/Vault knowledge library/Focus topics - coding agents and agent skills by claude.md`: Item F2 describes /claude-api prompt-audit, how to install the skill and the repo link.
* Vault: `ZAIHub/Vault knowledge library/IG review queue by claude.md`: Marks F2 (prompt-audit) done on Nov 11, and shows the related playbook item P9 parked on Dec 21.

### Already in IG saves

* Same: Web: [Five Claude Code repos to install (instagram.com)](https://instagram.com/p/DVRu6GlDNHO/) (`DVRu6GlDNHO`). Same link: anthropics/skills claude-api skill (prompt-audit and harness-audit).
* Same: Web: [Clean up CLAUDE.md for Opus 5.5 (instagram.com)](https://instagram.com/p/Dd15NcHvlNl/) (`Dd15NcHvlNl`). Same link: anthropics/skills claude-api skill (prompt-audit and harness-audit).
* Same: Web: [Trim outdated CLAUDE.md rules with /doctor (instagram.com)](https://instagram.com/p/DefIicBgCiv/) (`DefIicBgCiv`). Uses /doctor to trim CLAUDE.md, including the /doctor prompt-audit subcommand.
* Same: Web: [8 Claude Code Skills for Design Workflows (instagram.com)](https://instagram.com/p/Dg22EtwmD9x/) (`Dg22EtwmD9x`). Same link: anthropics/skills claude-api skill (prompt-audit and harness-audit).
* Same: Web: [Anthropic engineers swap agents for skills (instagram.com)](https://instagram.com/p/DgNz0W3ExGF/) (`DgNz0W3ExGF`). Same link: anthropics/skills claude-api skill (prompt-audit and harness-audit).
* Similar: Web: [Five Claude Code refactor tips with Fable (instagram.com)](https://instagram.com/p/DfkyVD2MWT4/) (`DfkyVD2MWT4`). Cleans up a Claude Code setup by loosening hard rules and resolving conflicting instructions.
* Similar: Web: [Ten prompting changes for Fable 5.2 agents (instagram.com)](https://instagram.com/p/DfnNdhBj5yA/) (`DfnNdhBj5yA`). Prompting changes for newer models (Fable 5.2) from Anthropic's guide, including effort level and removing outdated 'never' rules.
* Similar: Web: [The Great Detox: Trimming Your AI Agent Files (instagram.com)](https://instagram.com/p/DhMinfEAp49/) (`DhMinfEAp49`). Advises pruning CLAUDE.md or agents.md rules written for weaker models.

### Key steps

1. Claude Code instructions (CLAUDE.md, skills): run `claude update`, start `claude`, then `/doctor prompt-audit`.
2. Your own agents' prompts, tool descriptions or skills: run `/claude-api prompt-audit` in the agent's working directory.
3. Harness code (loop limits, tools, context, sub-agents): run `/claude-api harness-audit`. You ran prompt-audit before, but I saw no harness-audit run in the vault.
4. Run your evals before and after applying the suggested diffs, and compare score and cost.
5. Replace boosters (IMPORTANT, MUST) and scripted reasoning with the effort setting. If work looks shallow, raise effort before adding instructions.
6. Give the goal, the reasons and the completion criteria. Prescribe steps only when order or completeness matters.
7. Show Claude the real time and token limits, keeping hard limits as backstops.
8. In unattended runs, give Claude a tool to report problems such as a missing file or a failing credential.

### Not found

The benchmark figures are Anthropic's own and I could not reproduce them. In the post's audit test, the anti-patterns were planted on purpose (cost down about 23%, accuracy up 0.8 points).
