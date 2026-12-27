---
shortcode: "DgXn8WiSMi1"
url: "https://instagram.com/reel/DgXn8WiSMi1/"
type: "Reel"
author: "khalidxah"
shared: "Nov 30, 2026, 02:36 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-27"
---

# Google's new rules for AI agents on Gmail

A short explainer on Google's change, effective February 1, 2027, that requires AI agents to reach Gmail, Drive and Calendar through Google's MCP servers or CLI rather than the REST API. It shows a Gmail MCP server with 30 tools and a diagram of an agent using the API directly versus the MCP server.

Written by claude-haiku-5-5.

## What it teaches

1. Normal apps that are not agents can keep using the Gmail REST API.
2. Agents that call the Gmail API directly are held to free-tier limits, whatever tier you pick.
3. To migrate an agent, mark its sign-in as an AI agent and point it at Gmail's MCP server (gmailmcp.googleapis.com/mcp/v1), which has 30 tools, including search_threads, reply and send_message.
4. The MCP server gives 5,000 free requests a day per project; from April 1 the paid tier bills from the first request at $0.10 to $0.50 per 1,000.
5. An agent cannot keep the memory and profiles it builds from your Google data for more than 30 days.
6. An agent cannot train a model on your emails.
7. If Google believes an agent broke these rules, it can cut the agent off immediately.

## Caption

Google just told every AI agent to stop calling Gmail’s API.

From Feb 1, 2027, agents reach Gmail, Drive and Calendar through Google’s MCP servers or its CLI. Normal apps keep the API.
Agents still calling the API directly are held to the free tier’s limits, whatever tier you pick.
Gmail’s MCP server has 30 tools, send and reply included, and 5,000 free requests a day per project. From Apr 1, the paid tier bills from the first request, $0.10 to $0.50 per 1,000.

Runs an agent on Gmail? Send this to whoever built it. Follow for more.

## Research

* Verdict: Valid. Google's own pages confirm the Feb 1, 2027 MCP/CLI rule, the 30-tool Gmail server, the quotas and the $0.10 to $0.50 pricing. The reel leaves out the exception for admin-certified internal tools, and the 30-day limit covers derived data such as embeddings, memory indexes and profiles, not all your Google data.
* Checked: 2026-12-27 by claude-sonnet-5-6

### Resources

* [Google Workspace AI Tools Addendum (workspace.google.com)](https://workspace.google.com/terms/ai-tools/): page, found by search, verified, high confidence. The official terms (last modified Dec 21, 2026) require a Google MCP for AI-driven tools, set the 30-day and no-training limits, allow immediate cut-off and exempt admin-certified tools.
* [Workspace Updates announcement: MCP servers, CLI and usage tiers (workspaceupdates.googleblog.com)](https://workspaceupdates.googleblog.com/2026/11/mcp-servers-cli-standardized-usage-tiers-now-available.html): page, found by search, verified, high confidence. Google's Nov 24, 2026 post says AI agents must use Workspace MCP servers or the CLI, with enforcement from Feb 1 and billing from Apr 1, 2027.
* [Set up the Gmail MCP server (developers.google.com)](https://developers.google.com/workspace/gmail/api/guides/configure-mcp-server): guide, found by search, verified, high confidence. It gives the server URL shown in the reel, lists 30 tools and describes the 'AI-powered agent' OAuth setting.
* [Usage tiers and quotas (developers.google.com)](https://developers.google.com/workspace/guides/quota-usage-tiers): page, found by search, verified, high confidence. Confirms 5,000 requests a day per project per product, and that direct REST calls by external agents are held to Standard limits.
* [Workspace API and MCP pricing (developers.google.com)](https://developers.google.com/workspace/guides/quota-pricing): page, found by search, verified, high confidence. Lists $0.10, $0.20, $0.25 and $0.50 per 1,000 requests, with Scaled MCP billed from the first request from Apr 1, 2027.
* [Google Workspace CLI (gwscli) (developers.google.com)](https://developers.google.com/workspace/guides/workspace-cli): tool, found by search, verified, high confidence. This is the official command-line route the reel mentions; it is separate from the community `gws` tool on GitHub.

### Already in the vault

* Vault: `ZAIHub/2026-09-10 CLADE - mcp servers and scope.md`: Notes that Gmail, Calendar and Drive are account-level claude.ai connectors in your setup. It says nothing about this rule.
* Vault: `2. Areas/Botstack/matthew_berman - openclaw setup.md`: An agent setup that lists the Gmail API or IMAP plus Google Calendar as data sources on a daily cron. If built on the Gmail API, this rule would apply to it.

### Already in IG saves

* Similar: Web: [Five Claude connectors to add before using Claude (instagram.com)](https://instagram.com/p/DfSKSKUNroJ/) (`DfSKSKUNroJ`). It uses the Composio connector to link an agent to Gmail, a third-party route to the same job; I did not check how the new terms apply to Composio.

### Key steps

1. Check whether your agent calls the Gmail, Drive or Calendar REST APIs directly; move it before Feb 1, 2027. Tools certified by a Workspace admin under the internal-use exception are exempt.
2. In a Google Cloud project, run `gcloud services enable gmail.googleapis.com gmailmcp.googleapis.com --project=PROJECT_ID`. For a single account, the console's Personal mode setup does this and creates the OAuth client.
3. Create an OAuth client with 'Use this client for an AI-powered agent' selected; without it, requests can fail with 'invalid token'.
4. Add only the scopes you need: gmail.readonly, gmail.compose, gmail.modify, and gmail.settings.basic for filters.
5. Connect the agent to https://gmailmcp.googleapis.com/mcp/v1 (Streamable HTTP, OAuth 2.0).
6. For terminal agents, use gwscli instead: `npm install -g @googleworkspace/gwscli`, then `gwscli auth setup` and `gwscli auth login --bundle=readonly`.
7. Watch quota: on the paid Scaled tier, MCP has no free allowance, and each `search_threads` or `list_drafts` call counts as 10 billing units.
8. Delete stored embeddings, memory indexes and profiles within 30 days, delete data when access is revoked, and don't train on it. Screen incoming email for prompt injection.
