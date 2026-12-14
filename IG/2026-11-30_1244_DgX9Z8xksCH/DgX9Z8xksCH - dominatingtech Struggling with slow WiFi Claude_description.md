---
shortcode: "DgX9Z8xksCH"
url: "https://instagram.com/p/DgX9Z8xksCH/"
type: "Carousel"
author: "dominatingtech"
shared: "Nov 30, 2026, 12:44 PM"
described_by: "claude-haiku-5-5"
described_at: "2026-11-30"
---

# 7 Claude prompts to diagnose slow Wi-Fi

A carousel presenting seven Claude Desktop prompts for investigating slow Wi-Fi with computer access, from checking speeds and bandwidth hogs to auditing settings and tracking provider performance. Each prompt includes guardrails asking Claude to make no changes without approval.

Written by claude-haiku-5-5.

## What it teaches

1. Diagnose the connection: ask Claude to run a speed test, measure download speed, upload speed and ping, compare them with your subscribed plan, say whether the computer, Wi-Fi signal, router or internet provider is most likely the cause, and recommend what to check first. Change nothing without approval.
2. Find what is using your bandwidth: have Claude list active applications by name with their upload and download usage, active downloads and uploads, cloud sync and background updates, rank them, and suggest which activities to pause. Do not close apps or stop downloads without clear approval.
3. Investigate Wi-Fi dropouts: have Claude examine the past seven days of network connection logs, count disconnections, note the rough time and duration of each, look for recurring patterns (driver issues, router instability, scheduled updates, power-saving settings), and recommend the most likely fix without changing anything yet.
4. Improve the Wi-Fi signal: have Claude analyse nearby networks, check your signal strength, frequency band, channel and networks sharing the same channel, decide whether changing the channel or switching between 2.4 GHz and 5 GHz would help, explain the pros and cons, and give router steps. Apply no changes without permission.
5. Identify unknown devices on your network: have Claude list each connected device's hostname, manufacturer, IP address and MAC address, flag any you don't recognise, and if the router admin page is needed, let you enter the login yourself. Never guess passwords or disconnect a device without explicit approval.
6. Audit your computer's network settings: have Claude review DNS configuration, Wi-Fi adapter and driver version, adapter power-saving settings, VPN connections and proxies, network configuration errors and available driver updates. Ask it to explain each issue, recommend fixes and show the likely impact before any change, and never modify drivers, disable security protections or change system settings without asking first.
7. Automate weekly speed monitoring: have Claude set up a system that runs a speed test every Monday at 9:00 am and records download speed, upload speed, ping, date and time, and your subscribed speed in a spreadsheet to keep a weekly history. If download speed stays below 50% of the promised speed for three weeks running, prepare a professional complaint email to your provider using the recorded results.
8. Optional privacy step from the post: to object to Meta using your information for its AI, fill in an objection form stating you do not consent to the use of your information, found via Settings, then Privacy Center, then Artificial Intelligence at Meta, then Information You Shared in Meta Products.

## Caption

dominatingtech Struggling with slow Wi-Fi? Claude can help diagnose the issue like a network technician.

From identifying what’s slowing down your connection to checking connected devices and monitoring your internet provider’s performance, these 7 prompts let you investigate network problems using Claude Desktop’s computer access.

Swipe through to explore the 7 prompts worth trying.

#ai #claude #wifi #internet #anthropic

## Research

* Verdict: Partly valid. The seven prompts are usable and Claude's computer use is real, but screen control alone is limited: browsers are view-only and Claude can't type in terminals. A speed test over Wi-Fi also doesn't show that your provider is at fault, so test wired before complaining.
* Checked: 2026-11-30 by claude-sonnet-5-5

### Resources

* [Let Claude use your computer (Claude Help Center) (support.claude.com)](https://support.claude.com/en/articles/14128542-let-claude-use-your-computer-in-cowork): guide, found by search, verified, high confidence. Official page for the desktop computer access the post relies on: macOS and Windows, with per-app approval, view-only browsers and no typing in terminals.
* [Schedule recurring tasks in Claude Cowork (support.claude.com)](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork): guide, found by search, verified, high confidence. Covers the weekly Monday automation in prompt 7; tasks run remotely unless a folder is chosen.
* [Fix Slow Wi-Fi with Claude Code (NextWork) (nextwork.ai)](https://nextwork.ai/projects/991c3210-71aa-4e2e-a745-ea9081d0533a): guide, in the vault, verified, medium confidence. A close alternative, not the post's source, found through another saved post: measure speed, change one router setting at a time and keep only what helps (Mac, paid Claude plan, router admin access).

### Already in the vault

* Vault: `3. Resources/0. note idea draft/spectrum 2026.md`: Your own slow-speed check from 2026-11-09 (165 Mbps down on Wi-Fi on a 1 Gig plan, 390 Mbps link), with next steps starting with a wired test before calling Spectrum.
* Vault: `2. Areas/Botstack/Pi/pi todo/plan - homePi wifi fix by claude.md`: Claude's review of 7 days of homePi Wi-Fi drop logs with causes and fixes, the same job as prompt 3.
* Vault: `Scripts/wifi_band_guard_Script.md`: A script that checks router, internet and DNS every 5 minutes on homePi and reconnects a dead Wi-Fi link.

### Already in IG saves

* Same: Web: [Claude Code use cases and free project guides (instagram.com)](https://instagram.com/p/DfgbDr-lO4D/) (`DfgbDr-lO4D`). Same link: Fix Slow Wi-Fi with Claude Code (NextWork).

### Key steps

1. The prompts are already in the note. To use screen access, update Claude Desktop (macOS or Windows; the help page says it isn't on Team or Enterprise by default) and turn on Settings > Capabilities (or System) > Enable computer use.
2. Keep the computer awake with the app open, approve each app when asked, and close sensitive files first, since Claude takes screenshots and there is no sandbox.
3. For speed tests, logs and adapter settings, use Claude Code on your own machine so commands can run there; computer use can't type into a terminal.
4. For router admin pages, use Claude in Chrome (computer use treats browsers as view-only) and type the router password yourself.
5. Before blaming your provider, run the speed test wired as well as on Wi-Fi. Your 2026-11-09 Spectrum note already lists this as the next step.
6. For the weekly monitor (prompt 7), choose a working folder so the task has 'Require this computer' on. Otherwise it may run remotely and not measure your home connection. The computer must be awake at 9:00 on Mondays.
7. Keep each prompt's rule of no changes without approval, and note the old router settings before changing anything.

### Not found

No public page or article from dominatingtech with these prompts turned up in one web search; the carousel appears to be the source. I did not test the prompts, and did not check the post's Meta AI objection-form tip, which is unrelated to Wi-Fi.
