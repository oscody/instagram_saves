---
shortcode: "DgPtkymiLQQ"
url: "https://instagram.com/p/DgPtkymiLQQ/"
type: "Carousel"
author: null
shared: "Nov 27, 2026, 10:04 AM"
described_by: "claude-haiku-5-5"
described_at: "2026-11-30"
---

# Four-phase Claude prompt for building desktop apps

A carousel showing a Claude prompt that turns a recurring annoyance into a small desktop app, built as a Claude artifact. Slide 2 lays out the four phases: interview, pick and spec, build, and test and hand off.

Written by claude-haiku-5-5.

## What it teaches

1. Phase 1 (Interview): ask the user numbered questions in one message, then stop and wait. Cover the repetitive weekly tasks, the paid apps or subscriptions used for only one or two features, which tools are already connected to Claude, and whether the user is on Mac or Windows.
2. Phase 2 (Pick and spec): propose the 3 best app ideas from the answers. For each, state what it replaces, the one job it does, and the time or money it saves, using only the user's numbers or 'unknown'. Recommend one. After confirmation, write a one-page spec covering the single main screen, the data stored and where, the connectors used, the permissions (starting from Default, with notifications, menu bar, global shortcuts, or always-on-top windows only if the core job needs them, and never full computer access), and what is out of scope for v1.
3. Phase 3 (Build): build v1 as one self-contained artifact. It should open with sample data that can be cleared in one click, be fast and keyboard friendly, readable at a glance, and support light and dark mode. Keep data between sessions, or if persistent storage is unavailable, add Export and Import buttons. Use no external scripts, fonts, or embeds that could change without the user knowing. Include clear empty, error, and offline states.
4. Phase 4 (Test and hand off): walk through 5 real tasks the user would do and confirm each works, fixing anything that fails. List every permission the app will request and why. Give install steps: open the artifact, use the Share menu, then 'Install as app'. Remind the user that every edit creates a new version, so the app will ask for permissions again. Then ask what to improve for v2.

## Source

* How to get it: Comment "APP" to get the text version of the prompt sent by DM

## Caption

⬅️Swipe to steal the exact 4-phase Claude prompt that interviews you, specs out your idea, builds a clean desktop app, and tests it before handing it over. No coding required.

👉Save this for later and comment ”APP” if you want me to DM you the text version so you can copy-paste it directly!

## Research

* Verdict: Partly valid. The "Install as app" feature the prompt relies on is real (beta, Mac and Windows) and the slides' permission and re-approval points match Anthropic's help article. The exact prompt text is sent only by DM, and the result is an artifact in its own window that needs you online and signed in to Claude Desktop, not a standalone program.
* Checked: 2026-11-30 by claude-sonnet-5-5

### Resources

* [Install an artifact as an app (Claude Help Center) (support.claude.com)](https://support.claude.com/en/articles/18516354-install-an-artifact-as-an-app): guide, found by search, verified, high confidence. Opened it: it confirms Share > Install as app, the Default, app-permission and full-access levels, and that permissions are asked again after every edit, as phase 4 says.
* [Turn artifacts into Mac and Windows apps (claude.com) (claude.com)](https://claude.com/resources/articles/install-as-app): page, found by search, verified, high confidence. Anthropic's page on the same feature; it says no packaging or signing is needed, but it has no example prompt.

### Already in the vault

* Vault: `ZAIHub/search - Make Claude interview you - instagram saves.md`: Related only: collects the "have the AI interview you first" prompts from other saved posts. It does not include this post, the desktop app prompt or Install as app.

### Already in IG saves

* Similar: Web: [Spec Kit spec-driven workflow for AI coding (instagram.com)](https://instagram.com/p/DYijb3ighQ5/) (`DYijb3ighQ5`). GitHub Spec Kit also writes and clarifies a spec before building and then checks the result against it, though it is for coding agents and not installable Claude artifacts.

### Key steps

1. Use Claude for Mac or Windows, version 6.28899.0 or later. The feature is in beta on Free, Pro, Max, Ultra, Team and Enterprise; Enterprise owners must enable it first.
2. Paste the four phases from the post into a new chat (rebuilt from the slides, as the DM text isn't public). Phase 1: numbered questions in one message, then wait. Ask about weekly repetitive tasks, paid apps used for one or two features, connected tools, and Mac or Windows.
3. Phase 2: get 3 app ideas with what each replaces and saves, using only your numbers or 'unknown'. Pick one and approve a one-page spec: one screen, stored data, connectors, minimal permissions and what is out of v1.
4. Phase 3: build one self-contained artifact with clearable sample data, keyboard use, light and dark mode, saved data (or Export and Import), no external scripts or fonts, and empty, error and offline states.
5. Phase 4: have Claude walk through 5 real tasks, fix failures and list each permission with the reason. Test the tasks yourself too.
6. Install: open the artifact in the main Claude Desktop window, then choose "Install as app" from the title menu, right-click menu or Share, and confirm.
7. Allow only the permissions the app needs and leave full computer access off. Expect to be asked again after every edit.
8. Manage or remove the app under File > Apps. Requests the app makes to Claude count toward your plan's usage limits.

### Not found

The exact prompt text (sent by DM after commenting "APP") and the post's author; one web search for a public copy of the prompt did not find it. The help article doesn't say where app data is stored, and the prompt itself was not tested.
