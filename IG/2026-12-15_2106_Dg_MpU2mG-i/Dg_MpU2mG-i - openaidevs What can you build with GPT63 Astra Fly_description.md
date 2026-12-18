---
shortcode: "Dg_MpU2mG-i"
url: "https://instagram.com/p/Dg_MpU2mG-i/"
type: "Carousel"
author: "openaidevs"
shared: "Dec 15, 2026, 09:06 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-16"
---

# GPT-6.3 Astra community games and video showcase

A carousel showing community projects built with GPT-6.3 Astra for games and video, including a browser flight simulator, F1 footage generated frame by frame with code, a sci-fi pursuit, a painting robot film, a 24-hour racer, a Sagrada Família time-lapse, a 4,093-byte orbit-to-street program, and a whale breach ocean simulation. Each slide credits its builder by handle.

Written by claude-haiku-5-5.

## Caption

openaidevs What can you build with GPT-6.3 Astra? Fly around the world, watch an F1 race generated frame by frame with code, or zoom from orbit to street level in just 4,093 bytes.

Check out what builders are making with GPT-6.3 Astra.

## Research

* Verdict: Partly valid. The showcase matches OpenAI Developers' "GPT-6.3 Astra: Community Builds" post, and I opened public code for the flight simulator and the Sagrada Família film. Most other demos turned up only as video posts or not at all, and the build claims are the makers' own.
* Checked: 2026-12-16 by claude-sonnet-5-5

### Resources

* [GPT-6.3 Astra: Community Builds (OpenAI Developers) (x.com)](https://x.com/OpenAIDevs/status/2132644775132020982): page, found by search, not opened, high confidence. The source roundup, cited by several write-ups with the same demos; X returned 402 for the article version, so I did not read it.
* [Tailfin, browser flight simulator (felixpy/tailfin) (github.com)](https://github.com/felixpy/tailfin): repo, found by search, verified, high confidence. README shows a WebGPU/Three.js Earth flight sim by Felix Yang (@gofelixpy), MIT; his X post in search results says it was built with GPT-6.3 Astra, though the README names no model.
* [Sagrada Família: Casa de Llum (krishnerkar/sagrada-familia) (github.com)](https://github.com/krishnerkar/sagrada-familia): repo, found by search, verified, high confidence. Blender scenes, Python scripts and a two-minute film of 144 years of construction by the credited handle; the repo itself does not mention Astra.
* [Sagrada Família project site (sagrada.krish.sh)](https://sagrada.krish.sh/): page, found by search, verified, high confidence. Krish Nerkar's page with the film, Blender files and downloads.
* [OrcaRouter: GPT-6.3 Astra community builds gallery (orcarouter.ai)](https://www.orcarouter.ai/blog/gpt-6-3-astra-community-builds-gallery): page, found by search, verified, medium confidence. Third-party summary naming @kevin_t_ngo, @gofelixpy, @skirano, @krishnerkar, @janekm (4,093 bytes) and @EHuanglu, with no links or prompts.
* [Orbit to street, @janekm video post (x.com)](https://x.com/janekm/status/2131509568417284606): video, found by search, not opened, low confidence. Listed under @janekm in the fengyiqicoder awesome list; not opened, so it may not be the 4,093-byte demo.
* [DemoBench (janekm's 4KiB demo site) (demobench.janekm.com)](https://demobench.janekm.com): tool, found by search, not opened, low confidence. Same author's 4KiB demo project, but the page I opened does not show the orbit-to-street demo.
* [24-hour racer (Linea GT), @skirano video post (x.com)](https://x.com/skirano/status/2131468244158726622): video, found by search, not opened, medium confidence. Two lists link this post; one describes it as Linea GT, one prompt in Persistent mode for 24 hours, with no prompt text or play link.
* [Sci-fi pursuit, @kevin_t_ngo video post (x.com)](https://x.com/kevin_t_ngo/status/2132577679430037902): video, found by search, not opened, low confidence. Listed under @kevin_t_ngo in the fengyiqicoder awesome list; not opened.
* [awesome-gpt-6.3-astra (fengyiqicoder) (github.com)](https://github.com/fengyiqicoder/awesome-gpt-6.3-astra): repo, found by search, not opened, medium confidence. Community list of GPT-6.3 Astra builds that includes several of these creators; I read its raw README only in part summaries.

### Already in the vault

* Vault: `ZAIHub/Interest digest/claude - interest digest 2026-12-14.md`: Only notes that GPT-6.3 Astra is now the default Codex model; none of these demos.

### Already in IG saves

* Similar: Web: [ChatGPT-6 Astra builds explorable Hidden Leaf Village (instagram.com)](https://instagram.com/p/Dc7etjGTTCY/) (`Dc7etjGTTCY`). An explorable 3D village said to be built by GPT-6 Astra.
* Similar: Web: [Combining Tripo and Astra for a 3D game (instagram.com)](https://instagram.com/p/Dd6PzfBs21L/) (`Dd6PzfBs21L`). A game workflow using Tripo for assets and Astra for scene and code.
* Similar: Web: [GPT-6 Astra builds full 3D fantasy game (instagram.com)](https://instagram.com/p/DdJ3WtSORK9/) (`DdJ3WtSORK9`). A 3D game built with GPT-6 Astra code and Tripo assets.
* Similar: Web: [Rebuilding Zork as a 3D game with Astra (instagram.com)](https://instagram.com/p/DdlrfKiNiVE/) (`DdlrfKiNiVE`). Zork rebuilt as a 3D game with Astra, using evaluator agents and follow-up prompts.
* Similar: Web: [GPT-6.2 for 3D: community projects showcase (instagram.com)](https://instagram.com/p/DgL9B6HGPfG/) (`DgL9B6HGPfG`). The earlier openaidevs showcase of community 3D, simulation and game builds, for GPT-6.2 Astra.

### Key steps

1. Flight sim: you need desktop Chrome with WebGPU and hardware acceleration, Node.js 22.22+ or 24, and pnpm 12.21.0.
2. Run `git clone https://github.com/felixpy/tailfin.git`, then `cd tailfin`, `pnpm install --frozen-lockfile` and `pnpm dev`.
3. Open localhost:5173. W/S pitch, A/D roll, Q/E yaw, =/- throttle, P autopilot, 1–7 camera views.
4. Sagrada Família: clone https://github.com/krishnerkar/sagrada-familia and open `blender/The_apse.blend` in Blender (the project uses 4.5 LTS with Cycles).
5. For its full timeline, download the Blender edit package from the v1.0.0 release. A complete rerender needs assets that are not in the public files.

### Not found

No post or code for the F1-in-code demo (@lucentOx). No direct link for the painting robot film (@dhvanil) or the whale breach (@EHuanglu). No download or source for the 4,093-byte program, and no prompts for any of the demos. X posts were not opened.
