---
shortcode: "Dgf2j_PgX0E"
url: "https://instagram.com/reel/Dgf2j_PgX0E/"
type: "Reel"
author: "jaketheaioptimist"
shared: "Dec 03, 2026, 10:17 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-26"
---

# Connecting Meta Ray-Bans to Claude Code

The creator claims Meta Ray-Bans can be connected to Claude Code through one open-source bridge, shown on screen as the GitHub repo mrdulasolutions/visionclaude (a Vision Claude MCP server, 76 stars). He lists sci-fi-style uses such as real-world memory, live intelligence, hands-free repair and a personal stylist.

Written by claude-haiku-5-5.

## Source

* Link: mrdulasolutions/visionclaude

## Caption

Claude code plus smart glasses equals superhuman… #claude #aiagent #physicalai

## Research

* Verdict: Partly valid. The repo is real and does connect Meta Ray-Ban glasses (through an iPhone app) to Claude Code. The sci-fi uses such as real-world memory, repair help and personal stylist are not features listed in its README, and setup needs a Mac, Xcode, an iPhone and a Meta developer registration.
* Checked: 2026-12-26 by claude-sonnet-5-6

### Resources

* [mrdulasolutions/visionclaude (VisionClaude) (github.com)](https://github.com/mrdulasolutions/visionclaude): repo, in the post, verified, high confidence. Same repo name as on screen; its README describes an MCP channel linking an iPhone or Meta Ray-Ban glasses to Claude Code (MIT, 456 stars when checked against 76 in the reel; latest commit seen May 25, 2026).
* [VisionClaw (Intent-Lab) (github.com)](https://github.com/Intent-Lab/VisionClaw): repo, found by search, not opened, medium confidence. An alternative not named in the post: a Ray-Ban assistant for iOS and Android using Gemini Live and OpenClaw instead of Claude Code (2.7k stars).
* [Meta Wearables Device Access Toolkit FAQ (developers.meta.com)](https://developers.meta.com/wearables/faq/): page, found by search, not opened, medium confidence. Meta's SDK that the bridge uses for the glasses; the FAQ says version 1.0 began rolling out September 30, 2026 and lists the supported glasses.

### Already in IG saves

* Similar: Web: [CLI-Anything: Connecting Apps to Claude Code (instagram.com)](https://instagram.com/p/Df0mCKGBmIq/) (`Df0mCKGBmIq`). It also links smart glasses to Claude Code, but by having Claude build a CLI tool with CLI-Anything instead of using an MCP channel.

### Key steps

1. Get a Mac (macOS 13+) with Xcode 15+, an iPhone (iOS 17+) on a USB cable, Node 18+, Bun and Claude Code (`npm install -g @anthropic-ai/claude-code`).
2. Run `git clone https://github.com/mrdulasolutions/visionclaude.git`, then `cd visionclaude/ClaudeVision` and `./setup.sh`.
3. Add to your project's `.mcp.json` under `mcpServers`: `"visionclaude": {"command": "bun", "args": ["run", "/path/to/visionclaude/ClaudeVision/channel/server.ts"]}`.
4. Start Claude Code with `claude --dangerously-load-development-channels "server:visionclaude"`. Avoid the README's hands-free `bypassPermissions` option, which skips all approval prompts.
5. Open the dashboard at localhost:18790, copy the token and your Mac's IP, then enter host, port 18790 and token in the iOS app's Settings and tap Connect. You can test with the iPhone camera before adding glasses.
6. For glasses: pair them in the Meta AI app, turn on Developer Mode and restart them.
7. At developers.meta.com, create a Wearables app with your Apple Team ID and bundle ID `com.claudevision.app`, create a version and assign it to a release channel.
8. In the app, tap Settings > Connect Glasses via Meta AI, approve, and switch the camera source to Meta Ray-Ban.

### Not found

I did not run the code or check that it still builds against Meta's toolkit 1.0, released after the latest commit I saw. The reel's fifth use case is cut off in the on-screen text.
