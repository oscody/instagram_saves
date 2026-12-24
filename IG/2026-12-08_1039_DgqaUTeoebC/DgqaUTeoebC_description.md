---
shortcode: "DgqaUTeoebC"
url: "https://instagram.com/reel/DgqaUTeoebC/"
type: "Reel"
author: "jaketheaioptimist"
shared: "Dec 08, 2026, 10:39 AM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-24"
---

# Turning a GitHub repo into an iPhone app

The post demos an open source Bluetooth scanner repo (MIT licensed, shown with 2.6k stars) being turned into a working iPhone app by texting its GitHub URL to the Kloh iMessage agent. The on-screen app shows a Scanner view listing nearby Bluetooth devices sorted by signal strength.

Written by claude-haiku-5-5.

## What it teaches

1. Find an open source GitHub repo you want as an app (the example is a cross-platform Bluetooth scanner for Python).
2. Copy the repo's GitHub URL.
3. Text that URL to the Kloh iMessage assistant, using the 'Text Kloh' button on kloh.ai.
4. Wait a few minutes for Kloh to build the app, which the post says is ready on your phone.

## Source

* Link: kloh.ai

## Caption

You can turn almost any GitHub repo into an app on your phone… #claude #aiagent #github

## Research

* Verdict: Partly valid. Kloh is a real iMessage app builder, but it's paid with no free trial, and "almost any GitHub repo" is unproven. The likely demo repo, Bleak, is a Python library with no listed iOS support, so the app would be a new iOS build based on the repo's idea, not the repo running on your phone.
* Checked: 2026-12-24 by claude-sonnet-5-6

### Resources

* [Kloh (Endev LLC) (kloh.ai)](https://kloh.ai): tool, in the post, verified, high confidence. The site describes a coding assistant in iMessage that builds iOS apps from a text and connects to GitHub, matching the post. It does not describe the paste-a-repo-URL flow.
* [Kloh terms (pricing and requirements) (kloh.ai)](https://kloh.ai/terms): page, found by search, verified, high confidence. Lists the subscription prices, usage allowance and the Apple developer account needed to publish to the App Store.
* [hbldh/bleak (github.com)](https://github.com/hbldh/bleak): repo, found by search, verified, medium confidence. A cross-platform Python Bluetooth LE library with a scanner, MIT licence and 2.6k stars, which matches the post's figures, though the post's text I have never names it.

### Key steps

1. Budget first. The terms list Kloh at $99/month or $990/year and 'Kloh by text' at $29/month or $290/year, plus tax, with no free trial.
2. Start from kloh.ai with 'Text Kloh' (the site lists +1 518 953-6424).
3. Send the GitHub repo URL and say what the iPhone app should do. The site also says you can connect your GitHub account.
4. Text follow-up changes. The site says they appear in the app within seconds.
5. To publish on the App Store, get an Apple developer account ($99/year) and authorize Kloh to sign in to it. Apple still has to approve the app.
6. Each plan has a monthly AI allowance. Pay-as-you-go is off by default; if you turn it on, extra use costs AI cost plus 50%, with a default $25 monthly cap.
7. Check the source repo's licence before publishing an app based on it.

### Not found

No public source shows how Kloh converts a repo URL, how long it takes, or how a build gets onto your phone before App Store release. I found no independent reviews of Kloh. Bleak as the demo repo is inferred from the matching stars, licence and description. No vault note or other saved post on the same tool turned up.
