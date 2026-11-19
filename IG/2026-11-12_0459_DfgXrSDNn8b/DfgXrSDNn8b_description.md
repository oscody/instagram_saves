---
shortcode: "DfgXrSDNn8b"
url: "https://instagram.com/reel/DfgXrSDNn8b/"
type: "Reel"
author: "tism.maxxing"
shared: "Nov 12, 2026, 04:59 AM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-11-12"
---

# Three open-source repos to check before shipping

The post recommends three GitHub repos to review before shipping vibe-coded apps: TruffleHog for leaked credentials, BLA (Blind LLM Agents) against AI reverse-engineering agents, and the Cloudflare security-audit skill for AI-driven code auditing. The full set is sent by DM.

Written by claude-haiku-5-5.

## What it teaches

1. Scan your code for leaked API keys and passwords with TruffleHog, then check which ones are still live.
2. Point BLA (Blind LLM Agents) at the app you ship so that AI reverse-engineering agents hit decoys and burn their token budget, while your users still get the same app.
3. Run the Cloudflare security-audit skill to turn your coding agent into a security auditor: isolated agents hunt for bugs in your code, then a fresh agent tries to disprove every finding.
4. Check tools like these before shipping anything you vibe coded, since AI can write code fast without it being safe.

## Source

* Link: trufflehog, bla, cloudflare security-audit skill
* How to get it: DM the word "github repo" to receive all three repos

## Caption

Dm word GitHub if you want these

3 free github repos i’d look at before shipping anything i vibe coded

trufflehog
finds leaked api keys and passwords in your code
then checks which ones are still live

bla (blind llm agents)
if someone points an ai agent at your app to reverse engineer it, this feeds it decoys and burns its tokens
your users still get the same app

cloudflare security-audit skill
turns your coding agent into a security auditor
isolated ai agents hunt for bugs in your code
then a fresh agent tries to disprove every finding

all 3 are open source and hit github trending

ai can write your code fast
that doesn’t mean it’s safe

dm me “github repo” and i’ll send you all 3

## Research

* Verdict: Valid. All three repos exist, are public, and do what the post says. The DM is not needed, since the links are public.
* Checked: 2026-11-12 by claude-sonnet-5-5

### Resources

* [TruffleHog (github.com)](https://github.com/trufflesecurity/trufflehog): repo, found by search, verified, high confidence. README describes finding leaked credentials and checking whether they are live (verified/unverified/unknown).
* [BLA: Blind LLM Agents (github.com)](https://github.com/qybaihe/bla): repo, found by search, verified, high confidence. README describes a defensive tool that hardens your own builds against AI reverse-engineering agents (REA) with decoys and budget exhaustion; the 'make reverse engineering bankrupt again' text matches the on-screen text.
* [Cloudflare security-audit-skill (github.com)](https://github.com/cloudflare/security-audit-skill): repo, found by search, verified, high confidence. README describes isolated agents hunting for bugs and independent verification of findings, matching the post.

### Already in IG saves

* Same: Web: [BLA: shield against AI reverse engineering (instagram.com)](https://instagram.com/p/DfFUd0vMSEi/) (`DfFUd0vMSEi`). Same link: BLA: Blind LLM Agents.

### Key steps

1. TruffleHog: install it, then run `trufflehog git file://. --results=verified,unknown` or `trufflehog filesystem <path>` to scan. `verified` means the key is live. Add `--fail` in CI.
2. BLA: needs Node ^22.23.4 or >=24. Run `npx bla-agents harden .` in your project to audit, protect and verify the build.
3. BLA with a coding agent: run `npx bla-agents setup`, then ask the agent to 'Harden my software against REA'.
4. BLA with a bundler: use `blaVitePlugin` from `bla-agents/bundler` in vite.config. `bla verify` checks the structural gates.
5. Cloudflare skill: run `npx skills add https://github.com/cloudflare/security-audit-skill --skill security-audit`. Add `--global` for a user-level install.
6. Cloudflare skill: start your coding agent in the codebase and ask 'security audit this codebase'. Results go to ~/security-audit-skill/<repo>/run-N unless you pick a folder.
7. The skill needs an agent that supports parallel sub-agents, plus Node and a sandbox if it is to run target code. Repeat runs add to earlier findings.
