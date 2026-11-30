# How to Actually Code with AI

- Platform: YouTube
- Stable ID: `mU8WKII1gpk`
- Creator: NetworkChuck
- Guest: Matt Pocock
- Shared URL: https://youtu.be/mU8WKII1gpk?is=3p8-pVB-jJPS5Zon
- Canonical URL: https://www.youtube.com/watch?v=mU8WKII1gpk
- Publication date: 2026-11-20
- Duration: 2 hours 2 minutes 36 seconds
- Saved: 2026-11-26
- Transcript: YouTube automatic captions, cleaned into timestamped text

## Summary

Matt Pocock argues that AI has largely absorbed tactical programming: implementing the task directly in front of it. Humans must continue to own strategic programming: shaping the architecture, domain language, constraints and feedback systems that keep software safe and maintainable.

His workflow treats an AI agent like a capable developer with no memory. Establish shared terminology, clarify the objective before coding, write specifications for larger work, divide it into bounded tickets, use fresh agents and worktrees, review adversarially and feed lessons back into tests, standards and documentation.

## AI coding workflow

### Domain language and architectural history – 13:18

Maintain a domain glossary so the database, interface, documentation, people and agents use the same terms. Record difficult-to-reverse historical decisions in short architectural decision records because code shows the current result but not why previous choices were made.

### Grill before building – 14:31

Use Grill with Docs to explore the repository, read the glossary and architectural records, then ask questions the code cannot answer. This reduces invented requirements and misunderstood scope.

### Small and large work – 25:21

- Small work that fits one session can move directly to implementation.
- Large work should become a written specification.
- Divide the specification into tickets that each fit a fresh agent session.

### Protect the smart context zone – 25:51

Pocock becomes cautious around approximately 150,000 context tokens. Large contexts increase latency, cost and attention degradation. Use subagents for exploration and keep implementation sessions focused.

### Parallel implementation – 34:38

Implement Spec converts tickets into parallel subagent jobs in Git worktrees, merges the results and produces a larger pull request. Tickets can be tracked as GitHub sub-issues beneath the specification.

### Adversarial review – 37:28

Review from two perspectives:

1. Spec review: Did it build the requested feature without doing too much or too little?
2. Standards review: Does it follow repository rules and engineering standards?

The pull-request workflow includes visual evidence and merge danger based on reversibility and blast radius. Humans should focus attention on changes that are difficult to reverse or could cause widespread damage.

### Retrospective and improvement – 42:10

Run a retrospective over the agent session, pull request and human feedback. Convert repeated corrections into stronger tests, lint rules, documentation or repository standards.

## Strategic foundations

### Tactical versus strategic programming – 05:04

AI optimizes for the immediate task. It does not naturally pay the long-term cost of architectural choices that may fail months later. Vibe coding without reviewing the resulting system allows the agent's environment to decay.

### Trust ladder – 45:00

Increase agent autonomy only as evidence and constraints improve. Strong types, runtime and unit tests, linters, fast continuous integration, performance traces and real application interaction allow agents to grade their work.

Personal software can tolerate more experimentation. Medical, financial, security-sensitive and difficult-to-reverse changes require stronger human review.

### Starter stack – 52:37

- Git and GitHub
- VS Code
- Claude Code or another agent harness supporting Skills and subagents

Pocock argues that the environment and process matter more than constantly changing models.

### Deep modules – 54:57

Test a substantial module through a narrow interface rather than mirroring individual implementation details. This allows internal code to change without rewriting every test.

## Architecture improvement – 1:01:23

Improve Codebase Architecture examines recent commits and hotspots and creates an HTML before-and-after report. The demonstration identifies approximately 150 lines duplicated across two workflows and proposes replacing several shallow modules with one testable deep module.

Pocock runs this process regularly through cron and GitHub Actions. Reversible improvements may be handled automatically, while humans sample and review the results.

## What developers should learn

Developers should learn architecture and domain vocabulary well enough to recognize good strategy:

- Module boundaries
- Locality
- Testing and feedback loops
- Deployment
- Performance
- Security
- Product judgment

Beginners do not necessarily need mastery of one programming language, but they should read code, understand boundaries and build polished, deployed projects that demonstrate care.

## Deployment – 1:14:16

Start with managed services and normal Git-triggered CI/CD. Examples include hosted PostgreSQL through Supabase or PlanetScale and deployment through Vercel, Netlify or GitHub Pages. Do not let an agent improvise production deployments without controls.

## Open-source AI contributions – 1:28:18

Cheap AI-generated pull requests create large amounts of low-quality maintenance work. A precise issue with a reproducible example and strong evidence may now be more valuable than an unsolicited AI-generated pull request.

## Software factories – 1:43:15

A software factory can allow issues or monitoring alerts to trigger agents and let reversible work progress through review automatically. It still needs brakes, sampling, standards and retrospectives or it becomes a slop generator.

## Life agents – 1:52:36

Pocock collects messages, email, Slack, Discord and social mentions into a private LLM wiki. He uses agent standups, voice dictation and task triage, but still plans complicated course structures with physical cards and paper because knowledge-work quality is harder to verify than code.

## Books and resources

- Domain-Driven Design by Eric Evans
- A Philosophy of Software Design by John Ousterhout
- Working Effectively with Legacy Code by Michael Feathers
- The Pragmatic Programmer by Andrew Hunt and David Thomas
- Refactoring by Martin Fowler
- Extreme Programming Explained by Kent Beck
- Matt Pocock's AI Hero Skills and AI Coding Dictionary
- Claude Code, GitHub Actions, Effect and Cloudflare

## Caveats and promotions

Agent skill quality is difficult and expensive to evaluate. Security and other high-stakes work require specialist review. Some product and model names may be imperfectly captured by automatic captions.

The episode contains sponsorships for ThreatLocker, Coveron and Bitdefender RealCheck, plus promotions for NetworkChuck Academy and Matt Pocock's courses and Skills.

## Companion files

- `transcript.txt`: Timestamped automatic-caption transcript

## Persistence

This external YouTube record is separate from Instagram records. It is not included in `ig_automation/output/iambogle.json` and does not affect Instagram pipeline totals.
