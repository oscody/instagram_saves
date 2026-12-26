---
shortcode: "DgWL69AIjpY"
url: "https://instagram.com/reel/DgWL69AIjpY/"
type: "Reel"
author: "cybertalktv"
shared: "Dec 04, 2026, 06:56 AM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-26"
---

# Jason Haddix on hackbots and AI refusals

A clip from a DEF CON 34 Bug Bounty Village talk by Jason Haddix about building offensive security bots. It describes Anthropic's trusted access and CVP sign-up programs and claims of workarounds for model refusals, which the caption frames as a "fake PDF" trick.

Written by claude-haiku-5-5.

## Source

* Link: https://youtu.be/cRKToFkZMvkSp

## Caption

The Fake PDF Trick to Bypass AI Refusals

Can’t get approved for Anthropic’s trusted program? Just drop a fake permission PDF in your file system and watch it work.

Hackbots | DEF CON 34 | BBV Masterclass 
Speaker: Jason Haddix 
Creator: Bug Bounty Village (Bug Bounty DEFCON)
Source: https://youtu.be/cRKToFkZMvkSp 

#llmhacks #promptengineering #bugbountyhunting #aiagents #TechTips

## Research

* Verdict: Partly valid. The talk and Anthropic's Cyber Verification Program (CVP) are real, but the caption overstates the fake-PDF trick: the speaker limits it to less-than-frontier models. Faking a permission document grants no legal authorization to test anything and risks breaking Anthropic's usage policy and losing access.
* Checked: 2026-12-26 by claude-sonnet-5-6

### Resources

* [Hackbots | DEF CON 34 | BBV Masterclass with Jason Haddix (Bug Bounty Village) (youtube.com)](https://www.youtube.com/watch?v=cRKToFkZMvk): video, found by search, verified, high confidence. YouTube returns this title and the channel Bug Bounty DEFCON; the post's link has a stray "Sp" on the end of the same video ID.
* [Anthropic Cyber Verification Program (help article) (support.claude.com)](https://support.claude.com/en/articles/14604842-cyber-verification-program): guide, found by search, verified, high confidence. This is the official sign-up program the speaker names, with its tiers, eligibility and review times.
* [Anthropic verification portal (portal.anthropic.com)](https://portal.anthropic.com/programs): page, found by search, not opened, high confidence. The official help article gives this as the place to apply; I did not open it.
* [js-analyze-skill (zalakamal08) (github.com)](https://github.com/zalakamal08/js-analyze-skill): repo, found by search, verified, medium confidence. An independent Claude Code skill for authorized JavaScript recon whose README says it adapts the worked example from this talk; it is not Haddix's own code, and I did not review the code.

### Already in IG saves

* Same: Web: [AI engineer roadmap in eight sections (instagram.com)](https://instagram.com/p/DRyb55XDe_a/) (`DRyb55XDe_a`). Same link: Hackbots | DEF CON 34 | BBV Masterclass with Jason Haddix (Bug Bounty Village).
* Same: Web: [Google's guide to building a financial analyst assistant (instagram.com)](https://instagram.com/p/DSawWiYEwNN/) (`DSawWiYEwNN`). Same link: Hackbots | DEF CON 34 | BBV Masterclass with Jason Haddix (Bug Bounty Village).
* Same: Web: [Breaking news: free 4-hour business funding course (instagram.com)](https://instagram.com/p/DVe-JoniaEz/) (`DVe-JoniaEz`). Same link: Hackbots | DEF CON 34 | BBV Masterclass with Jason Haddix (Bug Bounty Village).
* Same: Web: [12 Videos to Master Character Arcs Faster (instagram.com)](https://instagram.com/p/DYuoAY-MVZZ/) (`DYuoAY-MVZZ`). Same link: Hackbots | DEF CON 34 | BBV Masterclass with Jason Haddix (Bug Bounty Village).
* Same: Web: [Diagram for learning any skill (instagram.com)](https://instagram.com/p/DZ36x_YA2op/) (`DZ36x_YA2op`). Same link: Hackbots | DEF CON 34 | BBV Masterclass with Jason Haddix (Bug Bounty Village).
* Same: Web: [Coding is logic building, not syntax (instagram.com)](https://instagram.com/p/DZalExDujId/) (`DZalExDujId`). Same link: Hackbots | DEF CON 34 | BBV Masterclass with Jason Haddix (Bug Bounty Village).
* Same: Web: [Storytelling resources to study in two hours (instagram.com)](https://instagram.com/p/DZpLH93RBgo/) (`DZpLH93RBgo`). Same link: Hackbots | DEF CON 34 | BBV Masterclass with Jason Haddix (Bug Bounty Village).
* Same: Web: [Free six-hour Claude certification course pitch (instagram.com)](https://instagram.com/p/DbRpu01gzLI/) (`DbRpu01gzLI`). Same link: Hackbots | DEF CON 34 | BBV Masterclass with Jason Haddix (Bug Bounty Village).

### Key steps

1. Watch the full talk at youtube.com/watch?v=cRKToFkZMvk (the link in the caption is broken).
2. Pick a CVP tier. Individuals, including bug bounty hunters, can get Defense Access (triage, incident response, malware analysis, detection) on Pro, Max, Team, Enterprise or API plans.
3. Penetration testing and exploit development fall under Red Team Access, which is for organizations only (Enterprise or API) and needs evidence such as certifications or a security program record.
4. Apply at portal.anthropic.com/programs. Expect about 2 days for Defense Access and 2 weeks or more for Red Team Access; you can reapply 7 days after a rejection.
5. Accept the conditions: data retention is required, and Defense Access also needs MFA and API keys rotated at least every 7 days.
6. After approval, check that access is switched on; on most products an admin has to assign the program to roles or workspaces.
7. Only test targets you are actually authorized to test, and give the agent the real program scope, not an invented one.

### Not found

No official slide deck turned up. I did not watch or transcribe the full video, and did not test the refusal workarounds or confirm the speaker's /btw story against an official source (only secondary blogs report it).
