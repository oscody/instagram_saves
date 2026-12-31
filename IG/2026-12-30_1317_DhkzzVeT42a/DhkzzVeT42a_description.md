---
shortcode: "DhkzzVeT42a"
url: "https://instagram.com/reel/DhkzzVeT42a/"
type: "Reel"
author: "itisjiwan"
shared: "Dec 30, 2026, 01:17 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-31"
---

# Removing tautological tests from coding agents

Lauren Tan, live with Matt Pocock, describes useless tests that agents write, such as "it exists", "mock is mock", "true is true", and "expect(true)", which only restate what is already known. She shares a tip from Matt Pocock about ruling them out in CLAUDE.md.

Written by claude-haiku-5-5.

## What it teaches

1. Add this line to your CLAUDE.md: "No tautological tests. Every test must be able to fail."
2. Treat a test that only says the same thing twice (a tautology) as useless and do not keep it.
3. Check that every test could fail if the code broke; a test that cannot fail is not a real test.

## Source

* Link: https://www.youtube.com/watch?v=MN9dGgmLyso&t=564s

## Caption

Useless tests? Say one word.

Lauren Tan on a tip Matt Pocock shared: ask your agent for no "tautological tests" (tests that just say the same thing twice).

Try this in your CLAUDE.md:
"No tautological tests. Every test must be able to fail."

Clip: Lauren Tan, live with Matt Pocock
https://www.youtube.com/watch?v=MN9dGgmLyso&t=564s

What is the most useless test your agent wrote? Follow @itisjiwan

#ClaudeCode #AIcoding #CodingAgents #testing

## Research

* Verdict: Valid. Banning tautological tests is sound, and Matt Pocock's public tdd skill names them as an anti-pattern. The one-line CLAUDE.md rule is only a partial guard, because a test that recomputes the answer the way the code does can still fail sometimes and yet prove very little.
* Checked: 2026-12-31 by claude-sonnet-5-6

### Resources

* [Matt Pocock's tdd skill (SKILL.md, mattpocock/skills) (raw.githubusercontent.com)](https://raw.githubusercontent.com/mattpocock/skills/main/skills/engineering/tdd/SKILL.md): prompt, found by search, verified, high confidence. Opened it: it has a 'Tautological tests' anti-pattern by Matt Pocock, the person the clip credits with the tip, though the post's exact one-line wording did not appear in what I retrieved.
* [AI Hero: tdd skill page (aihero.dev)](https://www.aihero.dev/skills-tdd.md): guide, found by search, verified, high confidence. Opened it: it defines tautological tests and suggests writing rules the skill doesn't enforce into CLAUDE.md.
* [LIVE: Poteto (creator of pstack) on shipping 1,000's of PR's a month at SpaceX (youtube.com)](https://www.youtube.com/watch?v=MN9dGgmLyso&t=564s): video, in the post, not opened, medium confidence. The caption links it as the clip's source and the page title fits, but I could not watch it or read a transcript to confirm the timestamp.

### Already in the vault

* Vault: `3. Resources/0. note idea draft/repo - mattpocock - skills.md`: Has the link to github.com/mattpocock/skills and notes on grill-me; the search found no mention of tautological tests.
* Vault: `3. Resources/0. note idea draft/study - Lauren Tan, SpaceXSI.md`: Lauren Tan's talk 'All Code Is Slop (Except Mine)'; the search found no mention of tautological tests.

### Already in IG saves

* Same: Web: [AI engineer roadmap in eight sections (instagram.com)](https://instagram.com/p/DRyb55XDe_a/) (`DRyb55XDe_a`). Same link: LIVE: Poteto (creator of pstack) on shipping 1,000's of PR's a month at SpaceX.
* Same: Web: [Google's guide to building a financial analyst assistant (instagram.com)](https://instagram.com/p/DSawWiYEwNN/) (`DSawWiYEwNN`). Same link: LIVE: Poteto (creator of pstack) on shipping 1,000's of PR's a month at SpaceX.
* Same: Web: [Breaking news: free 4-hour business funding course (instagram.com)](https://instagram.com/p/DVe-JoniaEz/) (`DVe-JoniaEz`). Same link: LIVE: Poteto (creator of pstack) on shipping 1,000's of PR's a month at SpaceX.
* Same: Web: [Matt Pocock's Claude Skills repo, by comment (instagram.com)](https://instagram.com/p/DYQCEK5OMrh/) (`DYQCEK5OMrh`). Covers Matt Pocock's skills repo, including /tdd, which holds the tautological-test rule.
* Same: Web: [12 Videos to Master Character Arcs Faster (instagram.com)](https://instagram.com/p/DYuoAY-MVZZ/) (`DYuoAY-MVZZ`). Same link: LIVE: Poteto (creator of pstack) on shipping 1,000's of PR's a month at SpaceX.
* Same: Web: [Diagram for learning any skill (instagram.com)](https://instagram.com/p/DZ36x_YA2op/) (`DZ36x_YA2op`). Same link: LIVE: Poteto (creator of pstack) on shipping 1,000's of PR's a month at SpaceX.
* Same: Web: [Coding is logic building, not syntax (instagram.com)](https://instagram.com/p/DZalExDujId/) (`DZalExDujId`). Same link: LIVE: Poteto (creator of pstack) on shipping 1,000's of PR's a month at SpaceX.
* Same: Web: [Storytelling resources to study in two hours (instagram.com)](https://instagram.com/p/DZpLH93RBgo/) (`DZpLH93RBgo`). Same link: LIVE: Poteto (creator of pstack) on shipping 1,000's of PR's a month at SpaceX.

### Key steps

1. Add to CLAUDE.md: "No tautological tests. Every test must be able to fail."
2. Also require that expected values come from an independent source: a known-good literal, a worked example or the spec.
3. Reject tests that recompute the answer as the code does, such as expect(add(a, b)).toBe(a + b), or that assert a constant equals itself.
4. For mocks, take their behaviour from a real source (recorded response, docs or types, contract test), not a guess.
5. Have the agent work one test, then one implementation, and repeat, rather than writing all tests first.
6. To get the full skill, run npx skills@latest add mattpocock/skills and select tdd and codebase-design, which tdd depends on.

### Not found

I could not watch the YouTube video or read its transcript, so the clip at 9:24 (t=564s) is unconfirmed. I found no public post by Matt Pocock with the exact line "No tautological tests. Every test must be able to fail."
