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

* Verdict: Unresolved. The post is a claim with no linked resource. I found no public write-up of the rec_* scores, the "25 models" or the emergency-batch and live-video behavior. Only the general idea of on-device ML in TikTok is supported.
* Checked: 2026-11-14 by claude-sonnet-5-5

### Resources

* [Developer Claims TikTok Secretly Rates How Attractive You Are (Bro Bible) (brobible.com)](https://brobible.com/culture/article/developer-claims-tiktok-rates-users-attractiveness/): page, found by search, not opened, low confidence. The search snippet names Ayoships (Ayo Omolewa) as having extracted TikTok's on-device models. That was about face, age and mood analysis, not the rec_* scores. I did not open the page.
* [TikTok on-device model analysis (arXiv 2403.19717) (arxiv.org)](https://arxiv.org/html/2403.19717v1): paper, found by search, not opened, low confidence. The search summary says TikTok runs local face, age and gender models on camera frames. It is independent support for on-device models but says nothing on recommendation scores. I did not open it.

### Not found

The creator's own write-up or code for the rec_skip, rec_finish and rec_like_model_score fields could not be found. The claims about 25+ models, emergency batches, live-video insertion and unsent-message collection are unchecked. The vault has no note on this post. The two search hits I opened (PromptZone, Zeli) cover a different TikTok reverse-engineering project, a signing-library scraper, and don't mention these fields.
