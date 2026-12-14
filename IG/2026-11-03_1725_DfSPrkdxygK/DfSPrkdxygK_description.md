---
shortcode: "DfSPrkdxygK"
url: "https://instagram.com/reel/DfSPrkdxygK/"
type: "Reel"
author: "ayoships"
shared: "Nov 03, 2026, 05:25 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-11-04"
---

# Claimed TikTok on-device models and recommendation scores

The creator describes what they say they found by reverse-engineering TikTok: per-video recommendation scores (skip, finish, like, comment, follow, stay time) and on-device models that read device state such as motion, battery, and charging to pick each batch of videos. The on-screen code and variable lists illustrate these claimed signals.

Written by claude-haiku-5-5.

## Caption

Follow and like if you enjoyed the content

## Research

* Verdict: Unresolved. The source is ayoships' own teardown (Ayo Omolewa), but he has published no code or full write-up that I could find, so the rec_* scores, motion and battery signals, emergency batches and sleep model are unconfirmed. Independent research supports only that TikTok runs some on-device models (face age and sex), not these feed behaviours.
* Checked: 2026-12-04 by claude-sonnet-5-5

### Resources

* [ayoships: TikTok runs 25+ AI models right on your phone (ayoships.com)](https://ayoships.com/work/tiktok): page, found by search, verified, high confidence. The creator's own page, dated Nov 3, 2026, for this video; it is only a teaser and says full breakdowns with code go to his email list first.
* [What TikTok sees (ayoships browser face tool) (ayoships.com)](https://ayoships.com/tools/tiktok-face): tool, found by search, verified, medium confidence. Same creator's follow-up tool estimating attractiveness, age, gender and mood from a photo; it does not cover the feed scores in this reel.
* [TikTok Runs 25+ AI Models Just to Pick Your Next Video (MayhemCode) (mayhemcode.com)](https://www.mayhemcode.com/2026/11/tiktok-runs-25-ai-models-just-to-pick.html): page, found by search, verified, medium confidence. Summarises the same claims and says there is no full technical write-up or TikTok confirmation, and that the unsent-message claim has no traceable source.
* [arXiv 2403.19717: on-device model analysis including TikTok (arxiv.org)](https://arxiv.org/html/2403.19717v1): paper, in the post, not opened, medium confidence. Independently reports a TikTok on-device camera model estimating age and sex (first 100,000 characters read); it was already listed in this post's earlier research notes and does not cover feed signals.
* [How TikTok recommends videos #ForYou (TikTok newsroom, 2020) (newsroom.tiktok.com)](https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you/): page, found by search, verified, medium confidence. Official list of interactions, video information and device or account settings (lower weight); it does not mention motion, battery or sleep detection.

### Already in the vault

* Vault: `ZAIHub/Vault knowledge library/deadends/IG dead ends - other.md`: Lists this post as an open dead end; no resource or steps seen in the matching line.

### Already in IG saves

* Similar: Web: [Duolingo's churn and notification tracking, per code (instagram.com)](https://instagram.com/p/DeUlQTQxv5O/) (`DeUlQTQxv5O`). Same creator doing the same kind of app teardown, on Duolingo's churn and notification code.

### Key steps

1. Read ayoships.com/work/tiktok; to get the code he describes, join the email list there (not tested, and no public copy found).
2. Optionally try ayoships.com/tools/tiktok-face with the sample photo or your own; the page says the photo stays on your device.
3. Treat the feed claims as one developer's unverified findings: collecting a signal does not show it is used for ranking.

### Not found

No public code or full write-up for the rec_* fields, the 25+ models, the emergency batches, live-video insertion, sleep or next-open prediction, or unsent-message collection. I found no TikTok confirmation or denial. The X post could not be opened (HTTP 402).
