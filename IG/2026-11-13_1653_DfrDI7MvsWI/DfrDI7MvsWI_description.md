---
shortcode: "DfrDI7MvsWI"
url: "https://instagram.com/reel/DfrDI7MvsWI/"
type: "Reel"
author: null
shared: "Nov 13, 2026, 04:53 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-11-13"
---

# Isometric pixel art games drawn with plain JavaScript

The post shows isometric pixel-art scenes, including World 01 (Stari Most bridge) and World 04 (clay court vs a bot), which it says are drawn entirely with plain JavaScript. Viewers are asked to comment PIXEL so the repo and setup details can be sent by DM.

Written by claude-haiku-5-5.

## Source

* How to get it: comment PIXEL, sent by DM

## Caption

💬 Comment PIXEL and I'll DM you the repo + full setup guide 👾

Free to play. Zero image files.
5 isometric pixel art games that run in your browser, and every pixel (the storm, the splash, those long shadows) is drawn with plain JavaScript. No sprites, no game engine install, no assets.

If you're a UI/UX designer, web developer or into creative coding and game dev, this open source project is a goldmine for your next side project or portfolio 🔖

Open source by AmirMushich

#pixelart #creativecoding #javascript #gamedev #uxdesign webdevelopment opensource isometric

## Research

* Verdict: Valid. The public repo exists and matches the post: isometric pixel-art browser games with no dependencies, including Stari Most and a clay-court Tie-Break against a bot. You don't need to comment for the DM.
* Checked: 2026-11-13 by claude-sonnet-5-5

### Resources

* [pixel-plays (amirmushichge) (github.com)](https://github.com/amirmushichge/pixel-plays): repo, found by search, verified, high confidence. README describes isometric pixel dioramas with no build step or dependencies, and lists Stari Most and a clay-court tie-break against a bot. The owner's GitHub name matches AmirMushich.

### Key steps

1. Install Node.js.
2. Clone or download github.com/amirmushichge/pixel-plays.
3. In the project folder, run: node serve.mjs
4. Open http://127.0.0.1:5300/ in your browser.
5. Any static file server also works, because the site is plain static files.
6. To add a game: create <id>/index.html, load ../shell.js, call PixelPlays.mount({ id, rules }), set window.PP_SCENE, then load ../engine.js.
7. Add the game to GAMES in shell.js, include a #mute button, and put the music at <id>/<id>.mp3.
8. Code is MIT-licensed. The music is not, so check MUSIC.md.

### Not found

The post says five games, but I only confirmed Stari Most and Tie-Break from the README summary. I didn't check the other three. I also didn't see the DM's setup guide, but the README covers setup.
