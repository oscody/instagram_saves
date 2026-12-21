---
shortcode: "Dg_JzKgBM_5"
url: "https://instagram.com/reel/Dg_JzKgBM_5/"
type: "Reel"
author: "pulseaisolutions"
shared: "Dec 18, 2026, 02:09 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-21"
---

# Why this team banned useEffect for AI agents

A reel quoting Lauren Tan (poteto) on why her team banned useEffect in product code, since code that needs nuance to use well tends to turn into slop when AI coding agents write it. It points to her full talk, "All Code Is Slop (Except Mine)," on the AI Engineer channel.

Written by claude-haiku-5-5.

## What it teaches

1. Identify tools or patterns that need nuance to use well, such as React's useEffect, which agents tend to misuse.
2. Ban that pattern in product code so agents cannot produce it there.
3. Allow it only in a few specific places inside the API layer.
4. Because the pattern is removed from product code, reviewers no longer need to check for that mistake in code review.
5. Instead of relying on agents to handle nuance, design better APIs so the nuanced parts are hidden behind them.

## Caption

Why this team banned useEffect for its AI coding agents

Lauren Tan (poteto): anything that needs nuance to use well turns into slop when agents write it. Her team's fix was to ban useEffect in product code. Full talk: "All Code Is Slop (Except Mine)" on the AI Engineer channel. #AIcoding #codingagents #softwareengineering #AIEngineer #PulseAISolutions

## Research

* Verdict: Valid. The talk is real, and Lauren Tan's useEffect ban matches the reel's account. The vault already has a detailed study note on it.
* Checked: 2026-12-21 by claude-sonnet-5-5

### Resources

* [All Code Is Slop (Except Mine) — Lauren Tan (AI Engineer talk page) (ai.engineer)](https://ai.engineer/code/2026/talks/lauren-tan): video, in the vault, not opened, medium confidence. The link is in the user's vault study note. I did not open it.
* [AI Engineer Guide: All Code Is Slop (Except Mine) by Lauren Tan (aiengineerguide.com)](https://aiengineerguide.com/til/all-code-is-slop-except-mine-by-lauren-tan/): page, found by search, verified, high confidence. I opened it. It says useEffect was banned because it caused confusion in their Dune framework, and it gives the same core points as the reel.
* [Trust First, Then Parallel (redreamality summary) (redreamality.com)](https://redreamality.com/blog/lauren-tan-poteto-trust-before-parallel/): page, found by search, not opened, low confidence. It appeared in search results as a write-up of the talk. I did not open it.

### Already in the vault

* Vault: `3. Resources/0. note idea draft/study - Lauren Tan, SpaceXSI.md`: Talk links and a full summary. It includes the useEffect ban (allowed only in framework internals), the trust pyramid, turning corrections into lint checks, and the revert rate of about 0.5%.

### Already in IG saves

* Similar: Web: [Lauren Tan's "in your own words" agent skill (instagram.com)](https://instagram.com/p/Df-rrGbOiaa/) (`Df-rrGbOiaa`). Lauren Tan on her pstack agent skill.
* Similar: Web: [Three approaches to building with coding agents (instagram.com)](https://instagram.com/p/DfTRO1qHAQy/) (`DfTRO1qHAQy`). Covers Lauren Tan's pstack and her approach of hardening the codebase with constraints first.
* Similar: Web: [Grok's Lauren Tan livestream AI manager recap (instagram.com)](https://instagram.com/p/DhCWDDzEayu/) (`DhCWDDzEayu`). Another recap of Lauren Tan (poteto) and her work on Grok Bot.

### Key steps

1. Find patterns that need nuance to use well, and that agents get subtly wrong (useEffect is her example).
2. Ban them in product code with a lint rule that fails the build, not a line in AGENTS.md.
3. Allow them only in a few places, such as inside the API or framework layer.
4. Put the nuanced logic behind better APIs so product code never touches it.
5. Each time you correct an agent, ask whether the fix can become a deterministic check.

### Not found

I did not open the full talk video or the ai.engineer talk page. The summary comes from the AI Engineer Guide write-up and the vault note. Sources disagree on her employer (SpaceXSI, xAI or SpaceX) and on the talk's date.
