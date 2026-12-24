---
shortcode: "DgrnhEgBft4"
url: "https://instagram.com/reel/DgrnhEgBft4/"
type: "Reel"
author: "thebotfather.ai"
shared: "Dec 10, 2026, 12:45 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-24"
---

# Turn Phone Room Scans Into 3D Models

A short reel introducing the free 3D Model Anything repo: a phone app scans a room while you film it, and a coding agent rebuilds that scan into a 3D model viewable in a browser. It also suggests who might pay for this and how to build a per-room service on top of it.

Written by claude-haiku-5-5.

## What it teaches

1. Film the room slowly with the scanning app on your phone; it maps walls, doors, windows and furniture and takes photos as you go.
2. Give the scan to your coding agent and ask it to rebuild the room in 3D (the on-screen prompt is "Rebuild this room in 3D").
3. Open the resulting model in your browser to walk through it, spin it, or look down from above.
4. To sell this, build your own app from the repo with a back end where people upload their scan, the agent builds the model, and you charge per room.
5. Pick one niche, such as realtors in your city, and reach them first.

## Source

* Link: wesbos/3d-model-anything
* How to get it: Full setup is sent after commenting ROOM

## Caption

Before you sell 3D room scans, check your phone has LiDAR.

The scanner needs an iPhone or iPad Pro.
Older or non-Pro models can't map the room.

What to know before day one:

• It's not on the App Store yet. You build the scanner app from the repo with Xcode.

• The 3D model isn't one click. Your agent rebuilds the room, checks it against the photos, and fixes it in rounds.

• Scan slowly and cover every corner. Gaps in the scan become holes in the model.

What to charge:

• 3D home tours usually go for $150 to $500 a listing
• The pro camera most agents use costs about $4,000
• Your cost is a phone you might already own

Start with one realtor. Scan one listing free, then quote the next five.

Comment ROOM and I'll send you the full setup.

#claudecode #solopreneur

## Research

* Verdict: Partly valid. The repo is real and does what the reel describes: a LiDAR capture app plus an agent skill that rebuilds a room in Three.js. The money claims are overstated, since it is an iterative reconstruction and not a photo-real Matterport-style tour, and the caption's "not on the App Store" is out of date.
* Checked: 2026-12-24 by claude-sonnet-5-6

### Resources

* [wesbos/3d-model-anything (github.com)](https://github.com/wesbos/3d-model-anything): repo, in the post, verified, high confidence. The README matches: iPhone LiDAR capture app, scan-to-threejs agent skill and browser viewer, with MIT code (office assets have separate terms). The link is also in the vault.
* [3D Model Anything (free iPhone app, by Wes Bos) (apps.apple.com)](https://apps.apple.com/app/3d-model-anything/id6825843398): tool, found by search, verified, high confidence. Linked from the repo README; the listing names Wes Bos, is free and needs a LiDAR iPhone Pro or iPad Pro to scan.

### Already in the vault

* Vault: `ZAIHub/repos - 3d.md`: Has the wesbos/3d-model-anything link and a pointer to the Quest 3 scan note, with no setup steps. Also links related 3D scan posts and repos.
* Vault: `ZAIHub/claude - Quest 3 room scan and photo capture 2026-11-14.md`: Your own Quest 3 room export app and a plan to save photos with camera positions so an agent can rebuild the room's appearance. It is a related project, not this repo.

### Already in IG saves

* Same: Web: [Turn iPhone LiDAR room scans into Three.js rooms (instagram.com)](https://instagram.com/p/De1_l4EsOSO/) (`De1_l4EsOSO`). Same link: wesbos/3d-model-anything.
* Same: Web: [Scan a room into editable 3D with AI (instagram.com)](https://instagram.com/p/DfJtUg1EZGt/) (`DfJtUg1EZGt`). Same link: wesbos/3d-model-anything.
* Similar: Web: [Open-source model turns house photos into floor plans (instagram.com)](https://instagram.com/p/DeAIlHrClCu/) (`DeAIlHrClCu`). PolyLayout turns posed photos of a house into a 3D floor-plan layout, pitched as a Matterport alternative.
* Similar: Web: [DA3 Studio: phone video to walkable 3D world (instagram.com)](https://instagram.com/p/Df2pmnUKkLQ/) (`Df2pmnUKkLQ`). DA3 Studio turns phone video into a walkable 3D scene without LiDAR.

### Key steps

1. Use a LiDAR iPhone Pro or iPad Pro (iOS/iPadOS 17+) and install the free 3D Model Anything app from the App Store. Building it in Xcode is optional.
2. In the app, tap Scan a room, name it, and move around until coverage is good. Photos are taken automatically; use the shutter for close-ups, then tap Finish room.
3. Check 'Review saved room in 3D' for gaps in photo coverage.
4. Clone the repo, then run `npm ci` and `npm run dev` (Node 22.12+) and open http://localhost:5188.
5. In the app, tap Share room (.zip) and extract it into `data/captures-in/<room>/`. Keep captures private.
6. Install the helpers you need: Python 3, Pillow for photo comparisons, the agent-browser CLI for captures, and optionally NumPy and Open3D for depth reconstruction.
7. Prompt your agent: "Use scan-to-threejs to rebuild the room in data/captures-in/my-room." Have it compare renders with the photos and fix differences over several rounds.
8. Register new rooms in `demos/index.ts` (each goes in `demos/<id>/`).

### Not found

The "full setup" sent after commenting ROOM is DM-only and I saw no public copy; the repo README covers setup. The "$400 average" per tour is not confirmed: search results ranged from about $224 to $800+. The Matterport Pro3 price also conflicts between sources ($3,995 vs $5,995). I found no evidence that anyone has earned money with this repo.
