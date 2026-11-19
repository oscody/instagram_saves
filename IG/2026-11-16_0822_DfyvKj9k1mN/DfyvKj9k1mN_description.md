---
shortcode: "DfyvKj9k1mN"
url: "https://instagram.com/reel/DfyvKj9k1mN/"
type: "Reel"
author: "githubsignals"
shared: "Nov 16, 2026, 08:22 AM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-11-17"
---

# 3D New Era AI: Your AI Architect

A screen recording of the GitHub README for leandrodaf/3d-new-era-ai, an open-source home design and floor plan editor that an AI assistant can control through MCP. It shows the three ways to use the tool and the install commands for Windows and macOS.

Written by claude-haiku-5-5.

## What it teaches

1. Pick one of three ways to use it: the desktop app (full editor on your machine, local MCP server at 127.0.0.1:7878, no account), the browser editor (same editor in a tab, switch on its MCP, no account), or the hosted connector (add https://mcp.3dneweraai.com/mcp to Claude or ChatGPT, sign in with email, projects kept in your account).
2. On Windows, install from PowerShell using the install command in the README (the command is cut off on screen).
3. On macOS (Apple Silicon and Intel), install from Terminal with the curl command in the README, or with Homebrew: brew install --cask leandrodaf/tap/3d-new-era-ai.
4. The installers work for your user only and need no administrator password; the app appears in the Start menu or Launchpad, and running the same command again updates it.

## Source

* Link: leandrodaf/3d-new-era-ai

## Caption

3D New Era AI: Your AI Architect

3D New Era AI is the home design editor that lets your AI agent actually draw the walls for you. It is a free, open-source tool that turns your computer into a collaborative workspace where an AI assistant builds rooms, places furniture, and checks lighting against real safety standards while you watch live on screen. You can even ask it to build custom cabinets and export the cut list for a workshop. It runs entirely on your machine, keeping your data private while you design a dream home from chat. It is the perfect blend of creative control and technical precision.

Open source: leandrodaf/3d-new-era-ai

Follow for more open source project drops.

#AITools #InteriorDesign #HomeDesign #MCP #FloorPlan

## Research

* Verdict: Valid. The repo exists and matches the post: open-source, runs locally, has an MCP server, lighting checks against standards, and cabinet cut-list export. One caveat: the lighting standard is the Brazilian NBR ISO/CIE 8995-1, not a universal one.
* Checked: 2026-11-17 by claude-sonnet-5-5

### Resources

* [leandrodaf/3d-new-era-ai (github.com)](https://github.com/leandrodaf/3d-new-era-ai): repo, in the post, verified, high confidence. README lists the three usage modes, the install commands, the 127.0.0.1:7878 MCP server, cabinet_run and cut_list tools, and the Apache-2.0 or MIT license.

### Key steps

1. Windows (PowerShell): irm https://raw.githubusercontent.com/leandrodaf/3d-new-era-ai/main/scripts/install-windows.ps1 | iex
2. macOS (Terminal): curl -fsSL https://raw.githubusercontent.com/leandrodaf/3d-new-era-ai/main/scripts/install-macos.sh | bash
3. macOS alternative: brew install --cask leandrodaf/tap/3d-new-era-ai
4. The installers are per-user and need no admin password. Run the same command again to update.
5. Desktop app: the local MCP server runs at 127.0.0.1:7878. Point your MCP client at it (Claude Code, Codex, Gemini CLI, VS Code, Cursor and Windsurf are listed in the README). It works over Streamable HTTP or stdio.
6. Browser editor: open it in a tab and switch on its MCP so your AI can edit the open project.
7. Hosted connector: add https://mcp.3dneweraai.com/mcp to Claude or ChatGPT and sign in with email. Projects are saved to your account.
8. Ask the AI to build rooms, furniture or cabinets. The cabinet_run and cut_list tools export the cut list as CSV, DXF or SVG.
