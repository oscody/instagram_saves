---
shortcode: "DgL9B6HGPfG"
url: "https://instagram.com/p/DgL9B6HGPfG/"
type: "Carousel"
author: "openaidevs"
shared: "Nov 28, 2026, 06:20 PM"
described_by: "claude-haiku-5-5"
described_at: "2026-11-30"
---

# GPT-6.2 for 3D: community projects showcase

An OpenAI developers carousel showing community examples of GPT-6.2 applied to 3D work, including memories, pose estimation, rigging, modelling, robotics simulations, physics simulations and games. Each example is credited to the X account of the person who built it.

Written by claude-haiku-5-5.

## Caption

openaidevs GPT-6.2 can make sense of the world around us, simulate how things work, and help you build worlds of your own. 

Swipe to see how builders are pushing the limits of what’s possible in 3D.

## Research

* Verdict: Partly valid. GPT-6.2 Astra is real, and OpenAI's launch page describes its 3D, Blender and simulation abilities. The carousel is a curated highlight reel, and I found no original post, code or prompt for most of the seven community demos.
* Checked: 2026-11-30 by claude-sonnet-5-5

### Resources

* [Introducing GPT-6.2 Astra and Sol (OpenAI) (openai.com)](https://openai.com/index/introducing-gpt-6-2-astra-sol/): page, found by search, verified, high confidence. The official launch page covers 3D web builds, a Blender and Python vehicle simulation, availability and API pricing; it does not show these community demos.
* [vibeville-remake (makerjackie), unofficial remake of the Saffron Reach village (github.com)](https://github.com/makerjackie/vibeville-remake): repo, found by search, verified, high confidence. The README credits Danny Postma's VIBEVILLE, was built with Codex gpt-6.2-astra, and includes the remake prompt covering the Saffron Reach scene on the Games slide. It is not Postma's own code.
* [Danny Postma's original VIBEVILLE post on X (x.com)](https://x.com/dannypostma/status/2125521082711244920): video, found by search, not opened, medium confidence. The remake's README links this as the original; I did not open it.
* [Vibeville remake live demo (vibeville.ynot.games)](https://vibeville.ynot.games/en/): page, found by search, not opened, medium confidence. Listed in the remake README as the English demo; I did not open this URL.
* [OpenAI Developers showcase index (developers.openai.com)](https://developers.openai.com/showcase/llms.txt): page, found by search, verified, medium confidence. Lists GPT-6.2, 3D, Three.js and Blender example projects, though none of the creators named in the carousel.
* [Forest Walks (OpenAI showcase, GPT-6.2 Astra) (developers.openai.com)](https://developers.openai.com/showcase/forest-walks): guide, found by search, verified, medium confidence. An official GPT-6.2 Astra 3D example with the first build prompt and a live link; it is a close companion, not one of the carousel demos.
* [SkalskiP basketball AI post (GPT-6 Astra plus local models) (x.com)](https://x.com/skalskip92/status/2098072972011442316): video, found by search, not opened, low confidence. Same creator as the Pose estimation slide, but it describes an earlier GPT-6 Astra pipeline and may not be the demo shown.

### Already in the vault

* Vault: `2. Areas/VR Work/blender/codex blender.md`: Link to Simon Willison's note on using coding agents with Blender on macOS, local Codex blender-terminal skill paths, and a Codex launch command with full access and no approvals. It does not mention GPT-6.2 or these demos.

### Already in IG saves

* Similar: Web: [ChatGPT-6 Astra builds explorable Hidden Leaf Village (instagram.com)](https://instagram.com/p/Dc7etjGTTCY/) (`Dc7etjGTTCY`). An explorable 3D Hidden Leaf Village said to be built by GPT-6 Astra.
* Similar: Web: [Combining Tripo and Astra for a 3D game (instagram.com)](https://instagram.com/p/Dd6PzfBs21L/) (`Dd6PzfBs21L`). A 3D game workflow using Tripo for assets and Astra for scene building and code.
* Similar: Web: [GPT-6 Astra builds full 3D fantasy game (instagram.com)](https://instagram.com/p/DdJ3WtSORK9/) (`DdJ3WtSORK9`). A 3D game built with GPT-6 Astra code and Tripo assets, the earlier model doing the same job as the Games slide.
* Similar: Web: [Rebuilding Zork as a 3D game with Astra (instagram.com)](https://instagram.com/p/DdlrfKiNiVE/) (`DdlrfKiNiVE`). Zork rebuilt as a 3D game with Astra.
* Similar: Web: [AI workflow for making a 3D browser game (instagram.com)](https://instagram.com/p/DfaMh4djNc1/) (`DfaMh4djNc1`). A Blender and Three.js 3D browser game workflow, mainly using Claude Opus 5.5 instead of GPT.

### Key steps

1. Use GPT-6.2 Astra in ChatGPT Work or Codex (Plus, Pro, Enterprise or Edu), or through the API as `gpt-6.2-astra`.
2. API price per million tokens on the launch page: $8 input, $0.40 cached input, $40 output. The cheaper `gpt-6.2-sol` is $2 / $0.10 / $10.
3. To try the village remake: clone github.com/makerjackie/vibeville-remake and install Node.js 22.12+ and pnpm. You also need a WebGL2 browser.
4. In the repo root run `pnpm install --frozen-lockfile`, then `pnpm dev`, and open http://localhost:5288/.
5. To rebuild it yourself, give Codex the prompt in `remake-kit/oneshot.en.md` with reference images. It asks for TypeScript, Vite and Three.js, with all assets generated in code.
6. The same prompt asks the agent to check its work with Playwright screenshot comparisons against the references and with performance tests.
7. For an official starting prompt, Forest Walks asks for a sunset forest trail with thick ferns and a nearby campfire the user finds by sound, then builds on it in later steps.

### Not found

I found no original post, code or prompt for the demos by @xbh_artist, @soya_da_yoot, @AmirMushich (robot hand), @withplayground or @TokenGremlin, and no confirmed original for @skalskip92's pose demo. Danny Postma's own code was not found. I did not open any X posts, and I viewed only one still frame per slide, not the videos. The saved post DfrDI7MvsWI is also by AmirMushich but covers a different project (pixel-art games).
