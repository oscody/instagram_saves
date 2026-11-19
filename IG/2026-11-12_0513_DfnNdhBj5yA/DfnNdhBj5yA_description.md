---
shortcode: "DfnNdhBj5yA"
url: "https://instagram.com/reel/DfnNdhBj5yA/"
type: "Reel"
author: "agentic.james"
shared: "Nov 12, 2026, 05:13 AM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-11-12"
---

# Ten prompting changes for Fable 5.2 agents

The creator presents changes to make when prompting the new Fable 5.2 model instead of older-model prompts, citing Anthropic's prompting guide. The reel covers five of the ten points; the rest are offered in the comment-gated list.

Written by claude-haiku-5-5.

## What it teaches

1. Tell the model the codebase is yours. The post says this led the model to merge duplicate code and refactor it for efficiency.
2. Add a line about finishing work to your rules file, so the agent is less likely to stop while it still has things it could do.
3. Don't rely on saying 'don't think' to stop the model from thinking. Lower the effort level instead.
4. Tell the model to be usage-limit aware. The post cites Anthropic testing on short tasks, where the model delegated about a third less often with a description that mostly listed reasons to delegate, with task success the same.
5. Audit rules and guardrails for 'never do this' lines, since they make the model timid and less likely to do autonomous work. State approval rules very precisely, because the model follows rules closely and may become overly cautious about things you still want it to do.

## Source

* How to get it: Comment "FABLE PROMPT" on the post to receive the full list

## Caption

Comment "FABLE PROMPT" and I'll send you the full breakdown to give to your agent.

Fable 5.2 doesn't want the prompts you wrote for older models. Here are 10 changes straight from Anthropic's prompting guide.

## Research

* Verdict: Valid. Anthropic's public "Prompting Claude Fable 5.2" guide covers all five points, so you don't need to comment for the list. The guide differs from the reel on two details: how much delegation drops, and "usage-limit aware" isn't its wording.
* Checked: 2026-11-12 by claude-sonnet-5-5

### Resources

* [Prompting Claude Fable 5.2 (Anthropic docs) (platform.claude.com)](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2): guide, found by search, verified, high confidence. I opened it. It has sections on code ownership, finishing the whole task, calibrating effort, setting expectations for subagents, approvals and keeping caution from piling up, matching the reel's five points.
* [Prompting best practices (Anthropic docs, model index) (platform.claude.com)](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices): guide, found by search, verified, high confidence. I opened it. It links to the Fable 5.2 guide and says to lower the effort level instead of telling the model not to think.

### Already in IG saves

* Similar: Web: [Fable 5 orchestrates GPT-5.6 with a /route loop (instagram.com)](https://instagram.com/p/DaojVuSNKno/) (`DaojVuSNKno`). Fable 5 used as orchestrator and delegating to another model, which relates to the subagent delegation point.
* Similar: Web: [Claude Fable 5.2 system prompt leak on GitHub (instagram.com)](https://instagram.com/p/DfoRhzMFVGb/) (`DfoRhzMFVGb`). Also about Claude Fable 5.2, covering the leaked system prompt on GitHub.

### Key steps

1. Ownership: add 'You are the owner and long-term maintainer of this codebase, and its design is up to you.' to your system prompt or rules file. Anthropic's tests saw duplicate code consolidated in about 75% of runs with it, against under 10% without it. Output tokens rose 70–80%, and the model made unrequested changes. Leave it out if you want minimal edits.
2. Finishing: add a '# Finishing work' block to the system prompt. It says not to stop while work is still owed, to work through ordinary errors and timeouts, and to leave deliberate blockers alone. In Anthropic's replay of recorded sessions at medium effort, about half as many sessions ended with unfinished work, and output tokens rose about 30%.
3. Thinking: don't write 'answer directly without deliberating'. It doesn't stop thinking at medium effort and above. Lower the effort level instead (low or medium).
4. Subagents: change the subagent tool description only if the model starts too many. State what a subagent adds to session cost, when delegation is worth it and when it isn't, and how to brief one. Anthropic reports a longer cost-focused description roughly halved subagent counts at high effort.
5. Caution: remove outdated 'never' lines and notes such as 'never retry'. List the routine steps the model may take without approval. Write 'ask for approval before deleting files' instead of 'never delete files'.
6. Approvals: name exactly which actions need a double-check. In Anthropic's test, listing 'sending messages to people outside this conversation' made the model hold back about half of its routine requests to colleagues.
7. Make these changes in new conversations only, because editing earlier turns can cause a 400 error on Fable 5.2.

### Not found

The other five of the reel's ten points are not in the transcript. The public guide has sections that may match them (progress updates, final reports, safeguard refusals, reviewing old prompts), but I can't tell which five the creator meant. The reel's "about a third less often" delegation figure isn't in the guide. The guide says a longer description roughly halved subagents at high effort. The guide says nothing about "usage limits" as a framing; it talks about cost.
