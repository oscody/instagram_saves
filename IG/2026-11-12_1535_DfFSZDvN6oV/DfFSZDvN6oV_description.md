---
shortcode: "DfFSZDvN6oV"
url: "https://instagram.com/reel/DfFSZDvN6oV/"
type: "Reel"
author: "kem_glitch"
shared: "Nov 12, 2026, 03:35 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-11-12"
---

# LLM wikis aren't worth it: plain files win

The post argues that LLM wiki setups inspired by Karpathy's idea don't beat plain Claude Code, citing a blind comparison where the native setup matched the wiki tools at lower cost. It recommends organizing context in plain folders and adding a citation hook instead.

Written by claude-haiku-5-5.

## What it teaches

1. Keep using plain Claude Code for querying your files instead of an LLM wiki setup.
2. Organize your context with an ICM-style structure (Jake Van Cleef's interpretable context methodology), which is essentially well-organized folders.
3. Add a hook to Claude Code that makes the agent cite its sources.
4. Keep the setup simple.

## Caption

So can we stop talking about LLM wikis now and just accept karpathy wasn’t right. 🤣 he moved on - why haven’t you? 
#ai #artificialintelligence #openai

## Research

* Verdict: Partly valid. All the named tools and ICM are real and public. The creator's blind benchmark (scores, costs) isn't published, so the "plain files match them at half the cost" claim can't be checked. It also rests on one person's test.
* Checked: 2026-11-12 by claude-sonnet-5-5

### Resources

* [Interpretable Context Methodology (RinDig) (github.com)](https://github.com/RinDig/Interpretable-Context-Methodology): repo, found by search, not opened, high confidence. Search results show it as Jake Van Clief's ICM repo (folder structure as agent architecture). A saved post note says it was opened earlier and matched, but I did not open it this time.
* [ICM paper: Folder Structure as Agentic Architecture (arxiv.org)](https://arxiv.org/pdf/2603.16021): paper, found by search, not opened, high confidence. Search result by Van Clief and McDermott describing ICM; not opened.
* [nashsu/llm_wiki (github.com)](https://github.com/nashsu/llm_wiki): repo, found by search, not opened, medium confidence. Search describes it as a desktop app (Tauri) with a knowledge graph, matching the reel's 'desktop app by Nashu'. I built the URL from the owner/repo name in the search text and didn't open it.
* [nvk/llm-wiki (github.com)](https://github.com/nvk/llm-wiki): repo, found by search, not opened, medium confidence. Search describes it as a Claude Code plugin by nvk for an LLM-maintained wiki, matching 'plugin by NVK'. I built the URL from the name in the search text and didn't open it.
* [lucasastorian/llmwiki (github.com)](https://github.com/lucasastorian/llmwiki): repo, found by search, not opened, medium confidence. Search describes it as an open-source LLM Wiki that connects to Claude through MCP, matching 'Luke Historian'. I built the URL from the name in the search text and didn't open it.
* [Karpathy – LLM Wiki gist (gist.github.com)](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f): guide, in the vault, not opened, medium confidence. Listed in a saved post's note (DWwq0ZxFWvI) and the vault has a note on it; I did not open it.

### Already in the vault

* Vault: `ZAIHub/Karpathy’s - LLM Wiki.md`: Vault note on Karpathy's LLM Wiki idea; no mention of this reel or the compared repos.
* Vault: `ZAIHub/Vault knowledge library/Focus topics - coding agents and agent skills by claude.md`: Index of coding-agent topics; mentions Karpathy or LLM wiki.

### Already in IG saves

* Same: Web: [LLM knowledge base method from Andrej Karpathy (instagram.com)](https://instagram.com/p/DWwq0ZxFWvI/) (`DWwq0ZxFWvI`). Same link: Karpathy – LLM Wiki gist.
* Same: Web: [ICM method: structuring context for AI agents (instagram.com)](https://instagram.com/p/DcmuyLFJtCp/) (`DcmuyLFJtCp`). Same link: Interpretable Context Methodology (RinDig).
* Same: Web: [Auditing what AI remembers about you (instagram.com)](https://instagram.com/p/DfhS6NYsfPS/) (`DfhS6NYsfPS`). Same link: Karpathy – LLM Wiki gist.

### Key steps

1. Keep using plain Claude Code on your folders instead of an LLM wiki tool.
2. Structure the folders the ICM way: numbered stage folders, a small CLAUDE.md router, and a CONTEXT.md per stage listing inputs, process and outputs.
3. Load only the context each stage needs.
4. Add a Claude Code hook that requires the agent to cite the source file for each claim. The reel gives no hook code, so you'd write it yourself.

### Not found

The creator's blind test data and the exact citation hook aren't public as far as I could find. I didn't open the three wiki repos' pages, so the URLs are inferred from search results. No vault note mentions this reel.
