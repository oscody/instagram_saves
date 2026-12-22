---
shortcode: "DgrBC7zEaLp"
url: "https://instagram.com/p/DgrBC7zEaLp/"
type: "Carousel"
author: "alex_prompter"
shared: "Dec 21, 2026, 03:10 PM"
described_by: "claude-haiku-5-5"
described_at: "2026-12-21"
---

# Prompt for building cinematic 3D scenes with Claude

A seven-slide carousel presenting a prompt that asks Claude to build a cinematic 3D shot entirely in code, with simulated physics, rigged characters, and stage-by-stage review against reference images. The prompt's sections are shown as on-screen code.

Written by claude-haiku-5-5.

## What it teaches

1. Describe the scene and the one moment the shot builds to, then answer Claude's 5 questions about length, resolution, look (time of day, weather, mood, camera angle), reference frames or films, and what must look completely real.
2. For anything that moves on its own, write a simulation instead of faking motion with keyframes: a shallow-water sheet for large calm surfaces, FLIP particles where things splash, break or scatter, a grid solver for smoke and fire, and springs for cloth.
3. Run the detailed simulation only where the camera sees it, at the finest resolution the shot needs (the post's example is 6 cm for a breaking wave), connect the methods where they meet, and save every simulation step to disk so renders never re-simulate.
4. Start each character from a free, open-license static 3D model and build its rig yourself with correct joints and limits.
5. Animate characters from real motion reference such as chronophotography, slow-motion video or motion studies, match the key poses frame by frame, and vary timing so nothing moves in sync.
6. If a material replaces the body (water, fire, smoke, sand), make the simulation follow the rig.
7. Use physically based materials and a sun angle, sky, fog and lighting that all match; add depth of field, motion blur and a slight camera shake on impacts, then grade the result like a film still.
8. After each stage, render a still and a low-res preview from the final camera, compare them side by side with your references, score them out of 10, list the 3 biggest differences, and fix the worst first.
9. Never move the camera or simplify the shot to hide a problem.
10. Ask for the output as the final video, the full source code, and a table of part, method used, resolution, render time per frame and what is still weak.
11. Plan the build in 5 stages (blockout, simulation, characters, look, final render) and wait for approval at each stage.

## Caption

alex_prompter Comment “AI” to get your weekly AI superpowers.

Claude Fable 5.2 can now build film-quality 3D scenes from scratch. The river in this video, with waves breaking into galloping horses, came from a model writing its own physics engine.

This prompt applies the same approach to any scene you describe. Claude asks 5 questions, then writes a real simulation for anything that moves: water, smoke, fire, cloth or sand. No faked keyframes and no AI video generator.

Animals and characters start as free 3D models. Claude builds the rig and animates them from real motion reference, frame by frame.

Every stage gets scored against your references before moving on. Expect a few days of fixes and render time for a shot like this.

Follow @alex_prompter for more.

## Research

* Verdict: Partly valid. The prompt is shown on the slides, so you can reuse it, and the method is plausible. The caption's "Claude Fable 5.2" model and the horse-and-wave river video couldn't be checked. No public copy of the full prompt turned up, and the post pushes a "comment AI" newsletter signup.
* Checked: 2026-12-21 by claude-sonnet-5-5

### Already in the vault

* Vault: `2. Areas/Botstack/openclaw - research.md`: Only two unrelated alex_prompter X links from newsletters (one of them about healthcare). It doesn't hold this prompt.

### Key steps

1. Describe the scene and the one moment the shot builds to, then answer Claude's 5 questions: length, resolution, look, reference frames or films, and what must look completely real.
2. Have Claude write simulations instead of keyframes: shallow-water sheet for large calm surfaces, FLIP particles for splashes, a grid solver for smoke and fire, springs for cloth.
3. Run the detailed simulation only where the camera sees it, and save every simulation step to disk so renders never re-simulate.
4. Start each character from a free open-license 3D model, then build the rig and animate from real motion reference.
5. Add physically based materials, depth of field, motion blur and a film grade.
6. After each stage, render a still and a low-res preview. Compare them to your references, score them out of 10, list the 3 biggest differences and fix the worst first.
7. Ask for three outputs: the final video, the full source code, and a table of part, method, resolution, render time per frame and what is still weak.
8. Work in 5 stages (blockout, simulation, characters, look, final render) and approve each before the next.

### Not found

The full prompt text isn't public. The slide text is partly garbled by OCR, and one web search found no copy. I didn't verify the "Claude Fable 5.2" model or the horse-wave video.
