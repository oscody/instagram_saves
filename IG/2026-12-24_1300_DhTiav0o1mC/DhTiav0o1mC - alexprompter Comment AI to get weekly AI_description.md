---
shortcode: "DhTiav0o1mC"
url: "https://instagram.com/p/DhTiav0o1mC/"
type: "Carousel"
author: "alex_prompter"
shared: "Dec 24, 2026, 01:00 PM"
described_by: "claude-haiku-5-5"
described_at: "2026-12-25"
---

# Five-part prompt for a Blender desert scene

The carousel shows the final prompt used to make a cinematic desert scene in Blender with Claude Opus 5.6 through MCP, compared with a blocky first attempt. The prompt is split into five parts meant to be pasted one after another.

Written by claude-haiku-5-5.

## What it teaches

1. Part 1, scene and traveler: name the scene type and tools first (a photorealistic third-person desert exploration scene in Blender using Python and Cycles, inspired by the cinematic atmosphere of Dune), then describe the traveler and outfit in detail (a survival suit, mechanical backpack, weathered flowing cape struggling against strong winds while crossing enormous dunes).
2. Part 2, movement and cloth: spell out how the traveler moves (realistic human motion capture, inverse kinematics, natural weight transfer, physically simulated cloth, dynamic footprints and wind-driven sand particles).
3. Part 3, desert terrain: fill the scene with terrain detail (highly detailed terrain with procedural displacement, microscopic sand ripples, scattered rocks, buried machinery, a massive crashed spacecraft and monumental ancient architecture emerging through atmospheric dust).
4. Part 4, light and camera: set the golden-hour light and haze (golden-hour backlighting, long shadows, volumetric scattering, heat distortion, realistic PBR materials), then ask for a smooth over-the-shoulder gameplay camera with subtle inertia and natural movement.
5. Part 5, render and self-review: give render settings (Cycles, 2560×1440, 60 FPS, AgX, adaptive sampling, high-resolution textures, denoising), ask for no HUD, no text and no overlays, prioritize cinematic realism and believable physics, then tell the model to inspect test renders and iteratively improve every detail.

## Caption

alex_prompter Comment “AI” to get weekly AI superpowers

Claude Opus 5.6, connected to Blender through MCP (a plug that lets the AI control the 3D software directly), built a cinematic desert scene with a caped traveler crossing huge dunes.

The 15-second video puts the result of a first prompt next to the result of the final prompt, with the first version showing a blocky traveler and plain dunes.

The final prompt names specific techniques instead of asking for a nice scene: sand shaped by code, light passing through dust, a cape moved by cloth simulation and a camera that follows behind the traveler.

It asks for a render in Cycles, Blender’s realistic renderer, at 2560×1440 and 60 frames per second, with no game interface, text or overlays.

The prompt was shared in a reply under the post, and in a later reply the author said it was the final prompt after the changes made to reach the result.

The prompt in this carousel keeps the original wording, split into five parts you can paste one after another.

This carousel breaks down the final prompt behind the desert scene.

Follow @alex_prompter for more.

## Research

* Verdict: Partly valid. The prompt and the first-versus-final video are real, but two public galleries credit them to Semichenko (@semichenkko on X), not alex_prompter. The author reportedly called it the final prompt after changes, so pasting it once may not reproduce the result, and I did not test it.
* Checked: 2026-12-25 by claude-sonnet-5-6

### Resources

* [Semichenko's desert traveler prompt (AgentPlugins, with copy button) (agentplugins.pro)](https://agentplugins.pro/ai-videos/claude-opus-5-6/desert-traveler-two-prompts/): prompt, found by search, verified, high confidence. Opened: same Dune-inspired traveler, cape, crashed spacecraft, 2560×1440 at 60 FPS, AgX and first-versus-final 15-second video.
* [EvalCases: Dune-Inspired Desert Traveler Blender Scene (evalcases.com)](https://www.evalcases.com/cases/dune-desert-traveler-blender-scene-opus-5-6): prompt, found by search, verified, high confidence. Opened: the opening words and details match the carousel, it credits @semichenkko and it shows a 1,173-character prompt.
* [Semichenko's original video post on X (x.com)](https://x.com/semichenkko/status/2135450436022817118): video, found by search, not opened, high confidence. Both galleries give it as the source of the comparison video; I did not open it.
* [Semichenko's prompt reply on X (x.com)](https://x.com/semichenkko/status/2135451390851846419): prompt, found by search, not opened, medium confidence. AgentPlugins gives this as the post the prompt came from; I did not open it.
* [MCP for Blender (ahujasid/blender-mcp) (github.com)](https://github.com/ahujasid/blender-mcp): repo, in the vault, verified, medium confidence. Found in your saved-post notes and opened; it connects Claude to Blender, though the post does not say which connector was used.

### Already in the vault

* Vault: `2. Areas/Botstack/openclaw - research.md`: Only two alex_prompter X links from newsletters; nothing on this prompt.
* Vault: `3. Resources/0. note idea draft/IG saves - AI game development posts.md`: Links a saved post on Claude building 3D worlds in Blender (DeqBxOIkfq0); not this prompt.

### Already in IG saves

* Same: Web: [Blender robot model built with Opus 5.5 (instagram.com)](https://instagram.com/p/Ddp8_uQGW5-/) (`Ddp8_uQGW5-`). Same link: MCP for Blender (ahujasid/blender-mcp).
* Same: Web: [Claude builds 3D game worlds inside Blender (instagram.com)](https://instagram.com/p/DeqBxOIkfq0/) (`DeqBxOIkfq0`). Same link: MCP for Blender (ahujasid/blender-mcp).
* Same: Web: [Five free plugins for Claude 3D animation (instagram.com)](https://instagram.com/p/Dg-_O-mCUu8/) (`Dg-_O-mCUu8`). Same link: MCP for Blender (ahujasid/blender-mcp).
* Same: Web: [Five free AI plugins for building 3D worlds (instagram.com)](https://instagram.com/p/Dg9Xu1vv-ni/) (`Dg9Xu1vv-ni`). Same link: MCP for Blender (ahujasid/blender-mcp).
* Same: Web: [20 free GitHub repos for building 3D games with Codex (instagram.com)](https://instagram.com/p/DhH8MMeoh3G/) (`DhH8MMeoh3G`). Same link: MCP for Blender (ahujasid/blender-mcp).
* Similar: Web: [Prompt for building cinematic 3D scenes with Claude (instagram.com)](https://instagram.com/p/DgrBC7zEaLp/) (`DgrBC7zEaLp`). Another alex_prompter prompt for more realistic code-built 3D scenes, using named techniques and staged review.
* Similar: Web: [Twelve Rendering Terms Replace 'Make It Realistic' (instagram.com)](https://instagram.com/p/DhVKMwOzeMP/) (`DhVKMwOzeMP`). Uses named rendering terms to make an Opus 5.6 and Blender desert race look realistic.

### Key steps

1. Install Blender 3.0+, Python 3.10+ and uv, then run `uvx mcp-for-blender setup`. For Claude Code by hand: `claude mcp add blender uvx mcp-for-blender`, then `uvx mcp-for-blender install-addon`.
2. In Blender, enable 'Interface: MCP for Blender' under Edit → Preferences → Add-ons. Press N in the 3D viewport, open the MCP for Blender tab and click Start MCP Server. Restart your AI app.
3. Save your work first: the connector runs any Python code inside Blender. `BLENDER_MCP_SAFE_MODE=1` screens risky scripts.
4. Copy the full prompt from the AgentPlugins page, or paste the carousel's five parts in order: scene and traveler, movement and cloth, terrain, light and camera, render and self-review.
5. Keep the closing instruction to inspect test renders and improve them, and expect several rounds of changes.
6. Check low-resolution stills before the full Cycles render at 2560×1440 and 60 FPS, which is likely to be slow (about 900 frames for 15 seconds).

### Not found

I did not open the X posts, so the author's replies and any follow-up changes are unchecked. I found no .blend file or code from the creator, and nothing showing how long the run took or what it cost.
