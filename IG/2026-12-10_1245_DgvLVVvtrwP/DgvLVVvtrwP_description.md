---
shortcode: "DgvLVVvtrwP"
url: "https://instagram.com/reel/DgvLVVvtrwP/"
type: "Reel"
author: "agentic.james"
shared: "Dec 10, 2026, 12:45 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-24"
---

# Claude Code's new code mode explained

Claude Code's experimental code mode lets Claude write a short JavaScript script that makes several tool calls, which Claude Code runs in the session. The post lists uses such as parallel edits, filtering results, and running checks at once.

Written by claude-haiku-5-5.

## What it teaches

1. Turn on code mode by setting the environment variable CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1 (the voiceover says to set it in settings.json). The feature is still experimental.
2. In code mode, Claude writes a short JavaScript script that makes tool calls, instead of calling one tool, waiting, and then deciding the next step.
3. Every call inside the script still goes through your permission rules and hooks.
4. Edit many files in parallel by having the script find the files and lines to change and run the edits at the same time.
5. Filter search results inside the script before they reach the context window, so only the needed results are kept.
6. Run a lint, a type check, and tests at the same time.
7. Feed the output of one tool call into the input of the next automatically.
8. Run tests and inject only the failing files back into the context.
9. Treat failing commands as data, since the script can see the failed output instead of just a failure.
10. Call agent teammates from the script, similar to a JavaScript workflow that calls several subagents.

## Source

* How to get it: comment CODE MODE for the full list of use cases

## Caption

Comment CODE MODE for the full breakdown 👇

Claude Code has a new code mode. Normally it calls one tool, waits, reads the result, then decides the next step. With code mode Claude writes a short piece of JavaScript that makes the tool calls and Claude Code runs it right in your session. Every call inside still goes through your permission rules and hooks. Turn it on with CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1, it's still experimental.

## Research

* Verdict: Valid. Anthropic's official docs confirm Code Mode, the environment variable, JavaScript tool calls, and that deny and ask rules and PreToolUse hooks still apply. "Completely changed" is overstated, since it is experimental and off by default, and in auto mode the classifier reviews the script rather than each call.
* Checked: 2026-12-24 by claude-sonnet-5-6

### Resources

* [Claude Code docs: Run tool calls from code with Code Mode (code.claude.com)](https://code.claude.com/docs/en/code-mode): guide, found by search, verified, high confidence. Official page with the same variable, JavaScript execution, permission rules and hooks, and listed uses such as repeated edits, filtering search results and parallel commands.
* [InfoQ: Claude Code Adds Experimental Code Mode (infoq.com)](https://www.infoq.com/news/2026/11/claude-code-mode/): page, found by search, verified, medium confidence. Covers the same feature and cites a user's small test (20–25% smaller context, not faster); some of its requirements are narrower than the current docs.

### Already in the vault

* Vault: `ZAIHub/Interest digest/claude - interest digest 2026-11-16.md`: One line saying Claude Code v2.1.323 adds opt-in Code Mode, with the GitHub release link; no setup steps.

### Already in IG saves

* Similar: Web: [MCP Problems and Code Mode Explained (instagram.com)](https://instagram.com/p/De6pmMnBu2x/) (`De6pmMnBu2x`). Explains the same idea, the model writing one script instead of calling tools one by one, but for Cloudflare's MCP server rather than Claude Code.

### Key steps

1. Run `claude --version`. You need v2.1.323 or later on the native build (v2.1.331 or later on Bedrock, Google Cloud or Foundry); run `claude update` if older.
2. Use Opus 5.5, Sonnet 5.5, Haiku 5.5, Fable 5.2 or later in an interactive terminal session. It doesn't work in the VS Code panel, Desktop app, cloud sessions or through a gateway.
3. Try it once with `CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1 claude`, or add `{"env":{"CLAUDE_CODE_EXPERIMENTAL_CODE_MODE":"1"}}` to `~/.claude/settings.json`. Project settings files are ignored for this variable.
4. Choose "Yes, turn on Code Mode" and check for the line "Code Mode (experimental) is on". Press Ctrl+O to read the JavaScript Claude wrote.
5. Test prompt from the docs: "Read every Markdown file in this project and list the links that point to local files that don't exist."
6. For subagents with a `tools` list, add `REPL`, for example `tools: Read, Bash, REPL`.
7. To approve each script before it runs, add `"permissions": {"ask": ["REPL"]}`. In auto mode, keep rules or hooks on calls you must control, including Grep and Glob if you restrict file searches.
8. Resume a Code Mode session only with the variable still set. To turn it off, remove the variable or set it to 0.

### Not found

The creator's full use-case list is offered only after commenting CODE MODE; one web search found no public copy.
