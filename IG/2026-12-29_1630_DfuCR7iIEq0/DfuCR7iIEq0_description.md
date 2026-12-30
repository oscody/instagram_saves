---
shortcode: "DfuCR7iIEq0"
url: "https://instagram.com/reel/DfuCR7iIEq0/"
type: "Reel"
author: "memoryfloater"
shared: "Dec 29, 2026, 04:30 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-30"
---

# Timed dither LOD fades to cut overdraw

The reel compares a distance-based LOD fade band, where both tree LODs are drawn twice, with a timed dither fade triggered by distance. A side-by-side overlay shows 59 trees drawn twice for the old method and 3 for the new one.

Written by claude-haiku-5-5.

## What it teaches

1. Make several LODs of the same tree, each with less detail (the example shows LOD0 at 1,081 triangles and LOD1 at 787).
2. Don't switch LODs at a single distance, because the tree visibly pops.
3. Don't fade LODs with alpha, because alpha overdraw is very expensive. Use dithering instead, which skips pixels so the other LOD shows through.
4. Dither one LOD out while the other dithers in, so only one tree is visible once they are combined.
5. Avoid a distance-based fade band, where both LODs render across the whole band and the tree is drawn twice. With many trees, almost everything is drawn twice.
6. Let distance only trigger the fade. When a tree crosses the trigger, store one timestamp.
7. Let the fade run over time regardless of the distance, with the shader computing elapsed time from that timestamp to get the fade progress.
8. Result: only a few trees are drawn twice, and only briefly. Faster camera movement causes more trees to fade at once.

## Caption

Just add some LODs. Easy FPS boost, right? 👀 #gamedev #performance

## Research

* Verdict: Partly valid. The technique is sound and Unity has a built-in version of the timed fade. "Almost double the performance" and "zero visual loss" are the creator's own unbenchmarked claims: the gain depends on how many trees sit in fade bands and how much frame time they cost.
* Checked: 2026-12-30 by claude-sonnet-5-6

### Resources

* [Unity Manual: LOD transitions with LOD Group (Animate Cross-fading) (docs.unity.com)](https://docs.unity.com/en-us/engine/current/manual/analysis/graphics-performance-profiling/lod/lod-group/lod-transitions-lod-group): guide, found by search, verified, high confidence. It documents a timed cross-fade that starts when an LOD threshold is crossed, the same idea as the reel, though it is not the creator's code and the reel does not name an engine.
* [Unity Scripting API: LODGroup.crossFadeAnimationDuration (docs.unity.com)](https://docs.unity.com/en-us/engine/current/script-reference/unityengine/lodgroup/crossfadeanimationduration): guide, found by search, verified, high confidence. It sets the length of the timed fade in seconds, with a default of 0.5.

### Key steps

1. Unity URP: enable LOD Cross Fade in the URP Asset.
2. On each tree's LOD Group, set Fade Mode to Cross Fade (SpeedTree assets use Speed Tree).
3. Enable Animate Cross-fading, so the fade starts when the screen-size threshold is crossed and then runs on time.
4. Set the length in script with the static LODGroup.crossFadeAnimationDuration (seconds, default 0.5, must be above 0).
5. Custom shaders must respond to the LOD_FADE_CROSSFADE keyword and read the fade value from unity_LODFade; use it as the dither threshold.
6. Trade-off Unity notes: timed transitions can reduce how many LODs are fading at once, but are more noticeable when the camera and object are still.

### Not found

No code, project or public profile from memoryfloater turned up in web search, and the reel does not name its game or engine. The "almost double the performance" figure could not be checked.
