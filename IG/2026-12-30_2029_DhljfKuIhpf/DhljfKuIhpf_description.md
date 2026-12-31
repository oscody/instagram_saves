---
shortcode: "DhljfKuIhpf"
url: "https://instagram.com/reel/DhljfKuIhpf/"
type: "Reel"
author: "allenvert"
shared: "Dec 30, 2026, 08:29 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-30"
---

# Socratic Tutor AI skill for learning

A creator presents an AI "Socratic Tutor" skill, a text file based on questioning-based teaching, that makes the AI ask what you know and guide you toward answers instead of giving them outright. The skill is offered by comment.

Written by claude-haiku-5-5.

## What it teaches

1. Copy the skill's text file and paste it into an AI tool such as ChatGPT, Claude, or Gemini.
2. Ask the AI to teach a concept, for example binary search.
3. Answer the AI's question about what you already know, since it starts there instead of explaining.
4. Respond to the follow-up questions it asks, repeating until you reach the answer yourself.
5. Use the personal skill map the AI builds, which ranks your understanding of each concept from 0 to 5 and revisits concepts you have already learned.

## Source

* How to get it: Comment "jane" on the post to receive the skill (sent by the creator)

## Caption

Jane street knows whats up; comment “jane” and I’ll send you the skill

#softwareengineer #quant #aiskill

## Research

* Verdict: Valid. Jane Street's public, MIT-licensed agent_skills repo has a socratic-tutor SKILL.md with the diagnostic questions, 0 to 5 skill map and unprompted review the post describes. It is free on GitHub, so no comment or follow is needed.
* Checked: 2026-12-30 by claude-sonnet-5-6

### Resources

* [janestreet/agent_skills (socratic-tutor) (github.com)](https://github.com/janestreet/agent_skills): repo, found by search, verified, high confidence. Opened the repo: it is under Jane Street's GitHub organization, is MIT licensed and lists the socratic-tutor skill.
* [socratic-tutor SKILL.md (raw.githubusercontent.com)](https://raw.githubusercontent.com/janestreet/agent_skills/master/socratic-tutor/SKILL.md): prompt, found by search, verified, high confidence. Opened the file: it has a short diagnostic, one question at a time, a 0 to 5 skill map and re-testing of earlier material.

### Already in the vault

* Vault: `3. Resources/0. note idea draft/repo - mattpocock - skills.md`: Does not have the Jane Street skill. It records an installed `teach` skill (`/teach the topic`) that teaches over several sessions and saves lessons, notes and progress, which does a similar job.

### Already in IG saves

* Similar: Web: [7 Claude prompts for learning anything free (instagram.com)](https://instagram.com/p/DWwLNehlmoy/) (`DWwLNehlmoy`). Includes a Socratic tutor prompt that asks what you already know, guides with questions and re-tests you.
* Similar: Web: [Claude Infinite Personal Tutor Prompts (instagram.com)](https://instagram.com/p/Db6SuH6jDiq/) (`Db6SuH6jDiq`). Copy-ready Claude prompts that make it a step-by-step personal tutor.
* Similar: Web: [Six Claude prompts for learning any skill fast (instagram.com)](https://instagram.com/p/DeNDgrXEkw3/) (`DeNDgrXEkw3`). Named prompts for using Claude as a private tutor.
* Similar: Web: [Six Prompts to Turn Claude into a Tutor (instagram.com)](https://instagram.com/p/DeQCdSgEtc9/) (`DeQCdSgEtc9`). Six prompts that turn Claude into a tutor using Socratic questioning.
* Similar: Web: [LearnHarness: open-source AI tutor that remembers progress (instagram.com)](https://instagram.com/p/DgX8Vc-B_pj/) (`DgX8Vc-B_pj`). LearnHarness is an open-source AI tutor that tests you, teaches one concept at a time and remembers progress.

### Key steps

1. Coding agents (Claude Code): clone https://github.com/janestreet/agent_skills, then `mkdir -p ~/.claude/skills && cp -R agent_skills/socratic-tutor ~/.claude/skills/`.
2. Chatbots: paste the body of socratic-tutor/SKILL.md into the chat or a custom or system prompt, then say what you want to learn.
3. Start with "teach me X", "quiz me" or "drill me". A one-off "what is X" question gets a normal answer.
4. Answer the 3 to 5 diagnostic questions, which set your starting level on 4 to 10 subskills.
5. Answer one question at a time. It explains only after two or three failed attempts.
6. Use the commands "show progress", "harder", "easier" or "just tell me" as needed.
7. Use "save state" at the end of a session and "resume from:" to continue later.
8. The default target is 4/5 on every subskill. Ask for 5/5 if you want full mastery.
