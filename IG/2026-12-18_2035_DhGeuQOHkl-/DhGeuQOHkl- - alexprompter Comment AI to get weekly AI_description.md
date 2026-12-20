---
shortcode: "DhGeuQOHkl-"
url: "https://instagram.com/p/DhGeuQOHkl-/"
type: "Carousel"
author: "alex_prompter"
shared: "Dec 18, 2026, 08:35 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-19"
---

# Cinematic storm shot prompt for Claude Code

The post says a tornado scene was rendered entirely in three.js code by Claude Code, with no video model or footage, in 99 minutes for $10.98. The slides show the full prompt used, section by section.

Written by claude-haiku-5-5.

## What it teaches

1. Choose a weather event (tornado, sandstorm, blizzard, wildfire or tsunami) and a place, and ask for a 40-second first-person shot rendered in real time with pure three.js (WebGL2), using Claude Code, Python and ffmpeg.
2. Ban video models, image models, footage and texture packs, so every pixel is drawn by the GPU from code, and tell the model to ask before installing anything.
3. Keep the camera planted: a person standing still, a level horizon, under 40 cm of movement and under 1 degree of roll for the whole shot, so motion comes only from the storm, wind and debris.
4. Structure the story in five beats: calm before, the approach, the hit, the eye, and the aftermath, ending on a hopeful image such as a rainbow or sun breaking through.
5. Build the sky and storm in one fragment shader with ray-marched layered clouds, tiling 3D noise volumes made in Python for detail, golden-hour light turning dark with heavy shadow, and lightning that lights the scene for a frame or two.
6. Build the world from code: farmhouse, barn, windpump, power lines, fences and trees with wear and dirt, plus up to 100,000 instanced grass or crop blades that bend with the wind, and rain, hail, dust, leaves and sparks driven by the same wind.
7. Destroy buildings with a rigid-body simulation in Python that pulls boards and panels apart and flies them through the storm's wind field, baking the result to a file and playing it back as meshes, with one small living detail such as a bird.
8. Use one Python timeline as the only clock: each frame is a pure function of its frame number, so any moment can be opened, paused and scrubbed, and URL options allow live play, holding one moment and setting resolution.
9. Add a final look with bloom, water and grit on the lens, a film colour grade, grain, and motion blur from 4 sub-frames per frame.
10. Preview low-resolution stills of 3 key moments in a contact sheet first, then drive headless Chrome with Playwright into ffmpeg to render 1080p at 60 fps in resumable chunks.
11. Check before finishing: frame time and total render time, no more than 3 full-screen flashes per second, nothing popping or clipping through the ground, and the horizon level with the camera planted.
12. Ask for the outputs: full source, a README with the exact rebuild commands, the 1080p60 MP4 and five 4K stills of the best moments.

## Caption

alex_prompter Comment "AI" to get weekly AI superpowers

This storm scene isn't an AI video. Every frame is drawn from code in three.js, with no video model, no footage and no textures.

It took one prompt, 99 minutes and $10.98.

The sky and the tornado are calculated pixel by pixel. 95,000 tufts of wheat bend in the wind, and a house and a barn come apart into 1,275 pieces in a real physics simulation.

This prompt rebuilds the same kind of shot for any storm and any place you choose: a tornado, a sandstorm, a blizzard or a wildfire.

Follow @alex_prompter for more.

## Research

* Verdict: Partly valid. The prompt is shown in full on the slides, so the how-to is usable. I found no public copy and couldn't check the 99-minute, $10.98 or 1,275-piece figures. The "one prompt" claim is plausible, but the post doesn't show the render itself or Claude Code's session.
* Checked: 2026-12-19 by claude-sonnet-5-5

### Already in the vault

* Vault: `2. Areas/Botstack/openclaw - research.md`: Only links two alex_prompter X posts from newsletters. It has nothing on this storm prompt.

### Key steps

1. Pick a weather event (tornado, sandstorm, blizzard, wildfire or tsunami) and a place. Ask for a 40-second first-person shot in pure three.js (WebGL2), using Claude Code, Python and ffmpeg.
2. Ban video models, image models, footage and textures. Tell Claude to ask before installing anything.
3. Keep the camera planted: level horizon, under 40 cm of movement and under 1 degree of roll.
4. Set five beats: calm, approach, hit, eye, aftermath. End on a hopeful image.
5. Build the sky and storm in one fragment shader (ray-marched clouds, Python-made 3D noise, lightning). Build the world from code, with instanced grass and wind-driven particles.
6. Run a Python rigid-body simulation for the destruction. Bake it to a file and play it back as meshes.
7. Use one Python timeline where each frame is a pure function of its frame number. Add bloom, lens grit, a colour grade, grain and 4-sub-frame motion blur.
8. Preview stills of 3 key moments first. Then render 1080p60 with Playwright and headless Chrome into ffmpeg, in resumable chunks. Check frame time, flashes (3 per second at most), popping and horizon. Ask for the source, a README, the MP4 and five 4K stills.

### Not found

The creator's original public copy of the prompt, the rendered video and the cost and time figures were not found. A web search turned up nothing from alex_prompter. The caption's "Comment AI" is a lead-in for his weekly list.
