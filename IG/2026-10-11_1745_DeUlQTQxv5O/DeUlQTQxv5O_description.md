---
shortcode: "DeUlQTQxv5O"
url: "https://instagram.com/reel/DeUlQTQxv5O/"
type: "Reel"
author: "ayoships"
shared: "Oct 11, 2026, 05:45 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-10-14"
---

# Duolingo's churn and notification tracking, per code

The narrator says they reverse engineered Duolingo and shows code snippets they claim come from its app: a daily "tomorrow probability" churn calculation, Wi-Fi network tracking to time reminders, silent-mode checks, and notification types such as friend streak, streak freeze, streak extended, and leaderboard.

Written by claude-haiku-5-5.

## Caption

Like and follow if you enjoyed the content!

## Research

* Verdict: Partly valid. A separate teardown of Duolingo Android 6.106.5 reports the churn folder, the daily return probability, hashed Wi-Fi network tracking and silent-mode logging. It does not show that Wi-Fi is used to tell you are at home, I did not confirm that the re-enable pitch is personalised as described, and nothing was tested on a live device.
* Checked: 2026-12-03 by claude-sonnet-5-5

### Resources

* [I decompiled Duolingo. It knew I'd come back. (Anika Beri, Substack, 28 Nov 2026) (berispills.substack.com)](https://berispills.substack.com/p/i-decompiled-duolingo-it-knew-id): page, found by search, verified, high confidence. Reports the same `churn` folder, today's and yesterday's return-tomorrow probability, hashed Wi-Fi history and silent-mode logging; it is by a different author and is not the reel's own source.
* [edubizh/notification-rea (github.com)](https://github.com/edubizh/notification-rea): repo, found by search, verified, medium confidence. Evidence-labelled reverse engineering of Duolingo's notifications (Android 6.106.7), whose catalog cites a predicted probability of returning tomorrow and streak freeze notifications; its notification catalog does not mention Wi-Fi.
* [A Sleeping, Recovering Bandit Algorithm for Optimizing Recurring Notifications (Yancey & Settles, KDD 2020) (research.duolingo.com)](https://research.duolingo.com/papers/yancey.kdd20.pdf): paper, found by search, not opened, medium confidence. Duolingo's own paper on choosing reminder notifications; the PDF text could not be read, and it is background rather than proof of the reel's code claims.

### Already in the vault

* Vault: `ZAIHub/repo - rea Reverse engineer anything.md`: Setup for REA, a reverse-engineering tool; it notes that Android APK analysis needs a JADX provider. Nothing on Duolingo's churn or notification code came from this note.

### Already in IG saves

* Similar: Web: [Claimed TikTok on-device models and recommendation scores (instagram.com)](https://instagram.com/p/DfSPrkdxygK/) (`DfSPrkdxygK`). Same creator (ayoships) doing the same kind of app teardown, on TikTok's recommendation scores and device signals.

### Key steps

1. Read Beri's teardown first. It labels findings as [Code], [Not yet tested] or [My read], and many features are A/B experiments that not every user sees.
2. For per-notification triggers and timing, open findings/catalog/notifications.yaml in edubizh/notification-rea.
3. To run that repo's checks and simulator: `make setup`, `make check`, then `uv run nrea sim run lapsed`.

### Not found

I found no code or write-up published by ayoships. Neither source I read confirms the reel's list of inputs to the probability (open source, lessons done, crashes), though the teardown mentions logging wrong answers. I did not inspect the APK, check the 50 million figure, or read the 2020 paper's text.
