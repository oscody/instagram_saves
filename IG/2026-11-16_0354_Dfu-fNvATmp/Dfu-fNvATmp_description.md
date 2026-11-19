---
shortcode: "Dfu-fNvATmp"
url: "https://instagram.com/reel/Dfu-fNvATmp/"
type: "Reel"
author: "ask.arsenii"
shared: "Nov 16, 2026, 03:54 AM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-11-16"
---

# Using Claude's built-in advisor feature to cut costs

A short video showing how to set up the built-in /advisor command in Claude so Fable plans complex tasks while a cheaper model like Sonnet carries them out. The speaker cites an Anthropic claim of 95% of Fable's performance at 60% of the cost.

Written by claude-haiku-5-5.

## What it teaches

1. Open the Claude app or Claude Code and type /advisor.
2. Press Enter and choose Fable from the suggested models (Fable, Opus, Sonnet, Off).
3. Set the main chat model to a different model, such as Sonnet.
4. For complex tasks, Claude calls the advisor (Fable) first, which makes a plan.
5. The executor model (Sonnet) follows that plan and completes the task.

## Caption

You can use Fable even if you’re on a $20 Claud plan – just use advisor (a built-in Claude tool) and you’ll be able to reduce 40%+ cost (Anthropic recommends this, no kidding)

#anthropic #claude #fable

## Research

* Verdict: Partly valid. The /advisor command is real and works as shown, and Sonnet main with Fable advisor is a listed pairing. I did not verify the "95% of Fable at 60% cost" figure. The "use Fable on a $20 plan" framing is shaky because a Fable advisor may bill to usage credits.
* Checked: 2026-11-16 by claude-sonnet-5-5

### Resources

* [Claude Code docs: Escalate hard decisions with the advisor tool (code.claude.com)](https://code.claude.com/docs/en/advisor): guide, found by search, verified, high confidence. Documents the /advisor picker, the Sonnet main + Fable advisor pairing, and the advisor's planning role the post describes.
* [The advisor strategy (Anthropic blog) (claude.com)](https://claude.com/blog/the-advisor-strategy): page, found by search, not opened, low confidence. Linked from the official docs as the rationale. I did not open it, so the 95%/60% figure is unchecked.

### Key steps

1. Run /advisor with no argument to open the picker, or /advisor fable (or opus, sonnet) to set it directly. The choice is saved as advisorModel.
2. Alternatives: set "advisorModel" in your settings file, or launch with claude --advisor <model> for one session.
3. Set the main model to something else with /model, such as Sonnet. The advisor must rank at or above the main model, or it won't attach.
4. If your plan needs a one-time consent for Fable usage-credit billing, run /model fable first and accept it. Then select Fable as the advisor.
5. Work as normal. Claude decides when to consult the advisor: usually before choosing an approach, when an error keeps recurring, and before declaring the task done. You can ask for a consult in your prompt. Press Ctrl+O on the Advising line to read the guidance.
6. Turn it off with /advisor off. Setting CLAUDE_CODE_DISABLE_ADVISOR_TOOL=1 disables the feature entirely.

### Not found

Anthropic's "95% of Fable performance at 60% of the cost" figure. The advisor strategy blog post probably holds it, but I did not open it. The docs also say the advisor needs the Anthropic API (or the AWS or Google Cloud partner platforms listed there), not Bedrock, Vertex or Foundry.
