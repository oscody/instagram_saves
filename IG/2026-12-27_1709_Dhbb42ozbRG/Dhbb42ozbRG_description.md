---
shortcode: "Dhbb42ozbRG"
url: "https://instagram.com/reel/Dhbb42ozbRG/"
type: "Reel"
author: "marcel_.williams"
shared: "Dec 27, 2026, 05:09 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-27"
---

# Free slashfx repo for anime sword slash effects

Promotes the free open-source slashfx repo, which makes sword slash effects from a few numbers and exports them as flipbooks for Unity and Godot. It shows a red-and-orange fire slash in a gladiator arena and a before-and-after comparison of the same fight.

Written by claude-haiku-5-5.

## What it teaches

1. Open the slashfx slash-lab page in a browser (moonswork.stream/slash-lab); no install is needed.
2. Pick an effect type: fire, water, or lightning.
3. Adjust the sliders until the slash looks right.
4. Push the fire settings to the maximum to get a glass-breaking variant.
5. Save the effect when done so it can be used in Unity, Godot, or a browser game.

## Source

* Link: github.com/KanghyuckMoon/slashfx

## Caption

Comment SLASH and I'll DM you the setup.

The free repo: github.com/KanghyuckMoon/slashfx
Use it in your browser, nothing to install: moonswork.stream/slash-lab

Need a game to put it in? Claude can make you one with the NotesMosAIc plugin:
1. Get the free NotesMosAIc app: notesmosaic.com/welcome
2. Connect it to Claude: notesmosaic.com/connect
3. Paste this: “Make me a sword fighting game in NotesMosAIc with big anime slashes like github.com/KanghyuckMoon/slashfx, then make a Home Screen widget for it”

slashfx is made by Kang Hyuck Moon (@Bx23pikmin on X) and it’s open source (MIT). Go give it a star. I found it through DEXTUNE’s post (@dextune on X). The gladiator game is ours, and I tested the slashes in my own copy of it.

#gamedev #indiedev #vfx #opensource #unity godot claude

## Research

* Verdict: Valid. slashfx is a real MIT-licensed repo that draws sword slash flipbooks in code, with a browser tool and Unity and Godot scripts. The "goes right in" part still needs a short import setup, and the caption also plugs NotesMosAIc, which appears to be the creator's side's app ("the gladiator game is ours").
* Checked: 2026-12-27 by claude-sonnet-5-6

### Resources

* [KanghyuckMoon/slashfx (github.com)](https://github.com/KanghyuckMoon/slashfx): repo, in the post, verified, high confidence. The README matches the post: slash flipbooks from a few numbers, fire, water, lightning and more, Unity and Godot scripts, MIT license.
* [slashfx slash-lab (browser tool) (moonswork.stream)](https://moonswork.stream/slash-lab): tool, in the post, verified, high confidence. The page opens as the slashfx slash generator by moonswork and is linked from the repo README; I did not test the controls or the download.
* [NotesMosAIc (notesmosaic.com)](https://notesmosaic.com/welcome): product, in the post, verified, high confidence. The caption's optional app for making a game with a Home Screen widget; the page offers a free tier with paid plans from $4.99 a month and is not needed to use slashfx.

### Already in IG saves

* Similar: Web: [Open-source elemental VFX playground in Three.js (instagram.com)](https://instagram.com/p/Db5t4WOjF4Q/) (`Db5t4WOjF4Q`). An open-source browser playground for elemental game effects, built with Three.js and rendered in real time instead of as flipbooks.
* Similar: Web: [Unity anime energy beam: AI vs custom skill (instagram.com)](https://instagram.com/p/DhSUrboT79Q/) (`DhSUrboT79Q`). Makes anime-style Unity effects without paid packs, using an AI skill for an energy beam that is only sent by DM.

### Key steps

1. Open moonswork.stream/slash-lab; nothing to install, and it draws on your own machine.
2. Pick an element (fire, water, lightning, crystal, light, poison or shadow) and a path (sweep, spin, rising, falling or overhead).
3. Move the sliders; the 'solidity' trait is the one the README ties to glass, ice and shards. Then save the flipbook zip (flipbook.png and flipbook.json).
4. Unity: copy the two files from engines/unity and your flipbook into Assets. On the PNG set Non-Power of 2 to None, Max Size to at least the sheet size, Compression to High Quality, and leave 'Alpha Is Transparency' off.
5. Unity: add SlashFlipbook to an empty object, set sheet and info, and call Play().
6. Godot 4: copy the two files from engines/godot and your flipbook, turn off Import > Process > Fix Alpha Border and reimport, then add a SlashFlipbook node, set sheet and info, and call play().
7. Other engines: use premultiplied alpha blending, or export with --alpha straight from the command line.
8. Optional command line (Rust 1.87 or newer): clone the repo, run `cargo install --path .`, then `slashfx flipbook --element fire --path spin --out my_slash`.

### Not found

I did not run the browser tool or the engine imports. I did not check the @Bx23pikmin or @dextune X posts. No vault note covers this.
