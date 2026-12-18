---
shortcode: "DgRlIXGtD0k"
url: "https://instagram.com/reel/DgRlIXGtD0k/"
type: "Reel"
author: "vladojoinee"
shared: "Dec 13, 2026, 12:03 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-17"
---

# Open-source clones of four major AI agents

The reel reports that ClawDuet and three open-source counterparts recreate major AI agents, support different models, and require human approval before actions like sending email. It also shows a timeline of how quickly the open-source versions appeared after each lab's launch.

Written by claude-haiku-5-5.

## What it teaches

1. Copy the repo and install it.
2. Sign in.
3. Point it at any model you already use, including free and open-source models.
4. Start it.
5. Connect it to an inbox, which sorts messages into needs attention and can wait, then drafts replies.
6. Review each reply: none are sent until you approve them.

## Caption

ClawDuet and three open-source counterparts recreate major AI agents for free. They support different models and keep actions like sending email under human approval.

#AI #OpenSource #AITools #TechNews

## Research

* Verdict: Partly valid. An open-source Claude Duet alternative, CopilotKit's OpenDuet, exists (MIT) and asks for approval before external actions. The reel's "just sign in, any free model" framing is loose, because it needs a CopilotKit Intelligence project and a model key. I found nothing for OpenMuse or OpenDots, and the reel's product names are garbled.
* Checked: 2026-12-17 by claude-sonnet-5-5

### Resources

* [CopilotKit/OpenDuet (github.com)](https://github.com/CopilotKit/OpenDuet): repo, found by search, not opened, medium confidence. The explainx guide describes it as an MIT open-source proactive agent and Claude Duet alternative with approvals. I did not open the repo itself, only the guide that links it.
* [OpenDuet guide (explainx) (explainx.ai)](https://explainx.ai/blog/copilotkit-openduet-open-source-proactive-agent-claude-duet-alternative-mit-docker-github-trending-guide-2026): guide, found by search, verified, high confidence. Opened it. It gives the OpenDuet quick start, requirements and approval behaviour.
* [CopilotKit/OpenBot (github.com)](https://github.com/CopilotKit/OpenBot): repo, found by search, not opened, low confidence. The guide says OpenDuet is built on this platform. That does not match the reel's description of OpenBot as a clone of a different agent.
* [Anil-matcha/open-duet (Suparagent) (github.com)](https://github.com/Anil-matcha/open-duet): repo, found by search, verified, low confidence. Opened it. It is a separate Apache-2.0 self-hosted workspace for AI coworkers with Ask-first approvals, so it is an alternative and not clearly the repo shown in the reel.

### Key steps

1. Install Docker, Bun 1.3 or later, and Node.
2. Clone CopilotKit/OpenDuet and copy .env.example to .env.
3. Run bun install.
4. Log in with the CopilotKit CLI and select a CopilotKit Intelligence project (required).
5. Add a model key to .env. OpenAI is the default. Anthropic and OpenAI-compatible endpoints can be configured.
6. Optional: add a Google OAuth client for Gmail and Calendar. The README has a fake Google server for testing.
7. Run bash scripts/start.sh and open localhost:3010.
8. Approve actions that change something external (allow once, always allow, or refuse). Keep the always-allow list short.

### Not found

I found no public repos for OpenMuse or OpenDots. I could not match the reel's "ClawDuet", "GrokBot" and "Metasmuse" names to real products. The 34-minute and two-week timeline claims were not checked. I did not open the CopilotKit/OpenDuet repo directly.
