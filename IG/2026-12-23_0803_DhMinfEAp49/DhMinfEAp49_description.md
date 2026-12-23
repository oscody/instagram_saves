---
shortcode: "DhMinfEAp49"
url: "https://instagram.com/reel/DhMinfEAp49/"
type: "Reel"
author: "themarketinginterns"
shared: "Dec 23, 2026, 08:03 AM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-23"
---

# The Great Detox: Trimming Your AI Agent Files

A talking-head reel arguing that the instruction files people keep for Claude Code and Codex (agents.md, CLAUDE.md) can become technical debt as models improve. The speaker says these hard-coded rules may now hurt performance rather than help.

Written by claude-haiku-5-5.

## What it teaches

1. Find your agents.md or CLAUDE.md file, the local file that coding agents read for your preferences, workflow rules, deploy steps and approval limits.
2. Ask Claude or Codex to show what your agents.md or CLAUDE.md file contains.
3. Ask whether each instruction is actually necessary.
4. Delete as much as possible of anything that isn't necessary.
5. Keep in mind that frontier models are capable, so hard-coded rules may hurt performance more than they help.

## Caption

Listen for some ai ball knowledge

#claude #prompt #tech #code #startup

## Research

* Verdict: Partly valid. Pruning bloated CLAUDE.md or agents.md files is sound, widely repeated advice. The claim that labs are telling people to delete everything is overstated, and the "no file beats a file" comparison has no evidence behind it.
* Checked: 2026-12-23 by claude-sonnet-5-5

### Resources

* [The new rules of context engineering for Claude 5 generation models (Claude blog) (claude.com)](https://claude.com/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models): page, found by search, not opened, low confidence. It appeared in search results as a Claude-published post about dropping old rules-heavy prompting. The URL redirects to claude.dev, a different host, which I did not open, so I couldn't check it against the post.
* [CLAUDE.md instruction audit (Better Stack) (betterstack.com)](https://betterstack.com/community/guides/ai/claude-md-instruction-audit/): guide, found by search, not opened, low confidence. The search result is a guide to auditing CLAUDE.md instructions. It matches the post's advice to check whether each instruction is needed, but I did not open it.

### Already in IG saves

* Similar: Web: [Anthropic engineers swap agents for skills (instagram.com)](https://instagram.com/p/DgNz0W3ExGF/) (`DgNz0W3ExGF`). The note's title says Anthropic's own engineers say to stop something. It mentions CLAUDE.md or agents.md, but I didn't read the note to confirm it is about trimming.

### Key steps

1. Open your CLAUDE.md or agents.md. It can be global or in the project.
2. Ask the agent: "Show me what my CLAUDE.md contains. Is each instruction still necessary for the current model?"
3. Delete rules that only fix old model mistakes, are obvious, or duplicate what the code already shows.
4. Keep project-specific facts such as build and deploy commands. Use hooks for hard safety limits.
5. Aim for well under about 200 lines.
6. Test with and without the file on a real task, and keep only the rules that change the result.

### Not found

The post names no specific resource or link. I did not open any Anthropic or OpenAI page to confirm that the labs told people to delete their instruction files. The "Opus 5.6" and "Aster 6.3" model names in the transcript were not checked. Several of the other saved posts that mention CLAUDE.md were not read.
