---
shortcode: "Df-rrGbOiaa"
url: "https://instagram.com/reel/Df-rrGbOiaa/"
type: "Reel"
author: "rayfernando1337"
shared: "Nov 22, 2026, 04:06 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-11-23"
---

# Lauren Tan's "in your own words" agent skill

Lauren Tan, speaking in a conference-floor interview, describes a favorite skill from pstack called "in your own words." She says agents are now very capable and that understanding intent is the current bottleneck.

Written by claude-haiku-5-5.

## What it teaches

1. Give your agent a request and bring down the context for it in a brain dump.
2. Have the agent repeat the request back in its own words.
3. Read the playback and confirm whether the agent actually understood your intent before it proceeds.

## Caption

Lauren Tan has her agent repeat every request back in its own words.

The skill is called in your own words, one of her favorites in pstack. She brain dumps some context, and the agent says it back so she can confirm it actually understood her intent. Agents are very capable now, so intent is the bottleneck.

## Research

* Verdict: Valid. pstack is real and has an /in-your-own-words skill that makes the agent play back your goal and the problem before it starts work. That matches what Lauren Tan says in the post.
* Checked: 2026-11-23 by claude-sonnet-5-5

### Resources

* [pstack (cursor/plugins) (github.com)](https://github.com/cursor/plugins/tree/main/pstack): repo, in the vault, verified, high confidence. Opened it. It lists the /in-your-own-words skill, which has the agent play back the goal and problem, plus install steps for Cursor and Claude Code.
* [A deep dive into pstack (flaviocopes.com)](https://flaviocopes.com/pstack): guide, found by search, not opened, medium confidence. A third-party write-up of pstack that came up in search. I did not open it.

### Already in IG saves

* Same: Web: [Three approaches to building with coding agents (instagram.com)](https://instagram.com/p/DfTRO1qHAQy/) (`DfTRO1qHAQy`). Same link: pstack (cursor/plugins).

### Key steps

1. Install in Cursor: run `/add-plugin pstack`.
2. Install in Claude Code: run `/plugin marketplace add cursor/plugins`, then `/plugin install pstack@cursor-plugins`.
3. Brain dump your request and its context to the agent.
4. Run `/in-your-own-words`. In Claude Code it may be `/pstack:in-your-own-words`, but I couldn't confirm that.
5. Read the agent's restatement of your goal and the problem. Correct it if it got your intent wrong, then let it proceed.

### Not found

I did not open Lauren Tan's own guide or the SKILL.md file for this skill. The "10,000 runs" figure is her own claim.
