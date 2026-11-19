---
shortcode: "DeP8xfOo0Rr"
url: "https://instagram.com/reel/DeP8xfOo0Rr/"
type: "Reel"
author: "artificial.corner"
shared: "Nov 17, 2026, 02:15 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-11-17"
---

# Claude and Gemini together: three uses

A screen recording of a notebook page titled "Claude + Gemini" lists what each tool does and the combined results, such as a dashboard from notebooks, 4 thumbnails in a 16:9 output folder, and a fix list with timestamps for each video. The caption also gives the prompt wording for the image and video tasks.

Written by claude-haiku-5-5.

## What it teaches

1. Image task (Claude + Nano Banana): Claude writes the image prompt and Gemini's Nano Banana draws it. Prompt wording: in the folder, read the Gemini API key from gemini-key.txt and never show it on screen, ask the Gemini model for 4 images at once in 16:9 from your image prompt, and save them in a folder named output.
2. Video task (Claude + Gemini): Gemini watches the whole video and Claude turns the answers into notes, a step-by-step guide, or a fix list. Prompt wording: send each video in the videos folder to the Gemini model and ask 'Watch this video. [what you want from it]. Give the timestamp for each point.' Save each answer as a text file next to its video.
3. Notebook task: Claude is connected to NotebookLM-style notebooks that answer only from your own sources and cite every claim, which Claude can turn into reports, dashboards and small apps. The caption says the setup is in the guide, so no setup steps are given here.

## Source

* How to get it: Comment GEMINI on the post; the prompts and full guide are sent by DM

## Caption

Comment GEMINI and I’ll DM you the prompts with the full guide 📩
(follow first so my DM reaches you)

Claude does most of my work, but there are things it can’t do. Gemini fills each gap:

1. Claude can’t make an image.
Gemini’s fix: Nano Banana. I connected Claude to Nano Banana to make 4 images at once, in the style I use. Here’s the prompt I use:
“In this folder, read my Gemini API key from gemini-key.txt and never show it on screen. Ask the Gemini model for 4 images at once, in 16:9, from this prompt: [your image prompt]. Save them in a folder named output”

2. Claude can’t watch a video. 
Gemini’s fix: it watches the whole thing. I connected Claude to Gemini to watch my videos and turn them into notes, a step-by-step guide or a list of what to fix. Here’s the prompt I use:
“Send each video in the videos folder to the Gemini model and ask: ‘Watch this video. [What you want from it]. Give the timestamp for each point.’ Save each answer as a text file next to its video.”

3. Claude has nothing like NotebookLM.
Gemini’s fix: notebooks that answer only from your own sources and cite every claim. I connected Claude to my notebooks to turn them into reports, dashboards and small apps. The setup is in the guide.

Save this for the next time Claude tells you it can’t make an image

#claude #ai #chatgpt #aitools #gemini

## Research

* Verdict: Partly valid. The core idea holds: Gemini's API does image generation (Nano Banana) with 16:9 output and can take video input, so Claude can call it with a key. The "full guide" with the NotebookLM setup is only sent by DM, and I found no public copy.
* Checked: 2026-11-17 by claude-sonnet-5-5

### Resources

* [Gemini API image generation (Nano Banana) docs (aistudio.google.com)](https://aistudio.google.com/docs/image-generation): guide, found by search, verified, medium confidence. Opened it. It covers Nano Banana via the API, the 16:9 aspect_ratio option and $GEMINI_API_KEY auth, which match the post's image prompt.

### Already in IG saves

* Similar: Web: [Gemini 2.5 Flash "Nano Banana" prompting guide (instagram.com)](https://instagram.com/p/DORVpt-Ei6s/) (`DORVpt-Ei6s`). Google's official Nano Banana prompting guide, useful for writing the image prompt the post uses.
* Similar: Web: [Ten Nano Banana image prompt use cases (instagram.com)](https://instagram.com/p/DOnn2qEguJV/) (`DOnn2qEguJV`). A list of Nano Banana image prompts.

### Key steps

1. Get a Gemini API key from Google AI Studio and save it in gemini-key.txt in your project folder.
2. Image prompt for Claude: "In this folder, read my Gemini API key from gemini-key.txt and never show it on screen. Ask the Gemini model for 4 images at once, in 16:9, from this prompt: [your image prompt]. Save them in a folder named output"
3. Put your videos in a folder named videos.
4. Video prompt for Claude: "Send each video in the videos folder to the Gemini model and ask: 'Watch this video. [What you want from it]. Give the timestamp for each point.' Save each answer as a text file next to its video."
5. Notebook setup (connecting Claude to NotebookLM-style notebooks) is only in the DM guide, so no steps are available.

### Not found

The full guide and the notebook setup are only sent by DM after a comment of GEMINI, and I found no public copy. I did not check the Gemini video-understanding docs or the exact model names.
