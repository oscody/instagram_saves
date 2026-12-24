---
shortcode: "DgqGqpBk37R"
url: "https://instagram.com/p/DgqGqpBk37R/"
type: "Carousel"
author: "askgpts"
shared: "Dec 08, 2026, 10:38 AM"
described_by: "claude-haiku-5-5"
described_at: "2026-12-24"
---

# Game-Anything: AI turns learning topics into games

Presents Game-Anything, an open-source AI project from Chao Huang's Data Intelligence Lab at the University of Hong Kong that builds custom playable games around a learning topic. It names example games for algorithms (Big-O Warehouse), music theory (Street Band), and law (Objection!), and the AGX platform and GameHub community for sharing.

Written by claude-haiku-5-5.

## Source

* Link: agx.cool

## Caption

askgpts Someone just built an AI that turns almost any learning topic into a playable video game, making education more interactive, engaging, and fun

Meet Game-Anything, an open-source AI project created by Chao Huang from the University of Hong Kong's Data Intelligence Lab.

Instead of learning through textbooks, memorizing definitions, or watching endless tutorials, you can explore concepts by playing custom games designed around what you want to learn.

Here's what makes Game-Anything interesting:

• Turn any topic into a game: Transform learning subjects into custom interactive experiences.
• Learn through gameplay: Knowledge is built directly into game mechanics, rules, and challenges.
• Understand by doing: Master concepts through active decisions and trial-and-error.
• Get instant feedback: Learn from your choices and improve with every attempt.
• Explore coding: Play Big-O Warehouse to understand algorithms and Big-O complexity.
• Learn music theory: Explore musical concepts through the Street Band game.
• Understand law: Try Objection! to learn legal concepts through interactive gameplay.
• Create and share: Use the AGX platform to build games and discover experiences from the community.

The project is built around a powerful idea: learning becomes more engaging when you actively use knowledge instead of simply reading about it.

You can explore the games, create your own learning experiences, and share them with others through AGX and its GameHub community.

Explore Game-Anything: https://agx.cool

Save this post and follow @askgpts for more exciting AI tools, open-source projects, creative applications, and the latest AI breakthroughs.

Source: Chao Huang | University of Hong Kong, Data Intelligence Lab

#aitools #edtech #opensource #aigames #artificialintelligence

{game anything, ai learning games, ai education tools, interactive learning, ai game generator, open source ai, educational games, game based learning, university of hong kong, chao huang, agx platform, gamehub, ai powered education, learn through games, interactive education, big o algorithms, music theory games, law learning games, ai tools, future of education}

## Research

* Verdict: Valid. Game-Anything is a real MIT-licensed HKUDS repo with the three named games, AGX and GameHub. It is not a standalone AI, though: it is a toolkit your own coding assistant (such as Claude Code or Codex) uses to build browser games, and I did not test how well it handles "any topic".
* Checked: 2026-12-24 by claude-sonnet-5-6

### Resources

* [HKUDS/Game-Anything (github.com)](https://github.com/HKUDS/Game-Anything): repo, found by search, verified, high confidence. The README lists Big-O Warehouse, Street Band, Objection!, AGX and GameHub; the GitHub API shows MIT, about 9.3k stars, created 2026-12-06, homepage agx.cool.
* [AGX (Agent-native Gaming Platform for Learning) (agx.cool)](https://agx.cool): tool, in the post, not opened, high confidence. It is the repo's listed homepage, but the fetched page showed only the title and a privacy link, so its features could not be checked on the site.

### Already in IG saves

* Similar: Web: [Browser games for learning Python, neural nets, AI safety (instagram.com)](https://instagram.com/p/DdxhFHTR8cm/) (`DdxhFHTR8cm`). A list of websites that teach Python, SQL and AI topics through games, so it serves learning by playing with ready-made games.
* Similar: Web: [Free open-source AI game studio on GitHub (instagram.com)](https://instagram.com/p/Dgng-ZIyQNA/) (`Dgng-ZIyQNA`). A free Claude Code template with AI agents that builds games from a prompt, though it is aimed at game development rather than learning.

### Key steps

1. Install Node.js 20.10 or later (Python 3.10+ only for the Python agent API). On Windows, use Git Bash or WSL.
2. In a new folder, run: npx --yes game-anything@latest init (this also downloads Chromium; if that fails, run npx --no-install playwright install chromium).
3. Check the setup in that workspace: npx --no-install ga doctor --require-browser
4. Open the workspace in a supported coding assistant (Claude Code, Codex, Gemini CLI, Cursor, OpenCode, Copilot and others).
5. Describe what you want to learn and the game you want; the assistant builds it as a browser game.
6. To try games without installing, or to share one, use GameHub; community games are published by pull request to the repo.
7. Optional: external asset generation needs your own provider key, for example Meshy for ga assets gen --provider meshy.

### Not found

The README does not name Chao Huang, so the personal attribution was not checked against it. agx.cool's content did not load in the fetch. No games were played or generated. The "comment Game for the link" offer is unnecessary, as the repo is public.
