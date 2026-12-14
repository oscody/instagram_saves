---
shortcode: "DeUegPrBLP8"
url: "https://instagram.com/reel/DeUegPrBLP8/"
type: "Reel"
author: "aprotohype"
shared: "Oct 11, 2026, 05:34 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-10-14"
---

# Hoverboard rotor: 12 magnets cut loading 40%

The creator shows a hoverboard prototype that lifts using eddy currents from spinning magnet rotors, and compares a 16-magnet rotor (R28 mm) with a 12-magnet rotor (R22.5 mm). A chart gives calculated summed magnet loads at 8,000 RPM of about 271 lb and 164 lb, roughly 40% less.

Written by claude-haiku-5-5.

## What it teaches

1. Reduce the rotor from 16 to 12 magnets and place them closer to the center to lower the calculated combined outward loading.
2. At 8,000 RPM, the calculated summed load drops from about 271 lb (16 magnets, R28 mm) to about 164 lb (12 magnets, R22.5 mm), about 40% less.
3. Build sequence shown: print the carrier, fit the magnets, close it up, bolt it on, then repeat for the second rotor.

## Caption

My hoverboard prototype now uses 12 magnets per rotor instead of 16. Smaller rotors, with about 40% less calculated outward loading at the same RPM.

#Hoverboard #Magnets #DIYEngineering

Music: “Resonance” by Scott Buckley, CC BY 4.0. Edited excerpt. Www.scottbuckley.com.au

## Research

* Verdict: Partly valid. The 40% figure fits the stated geometry: (12 × 22.5) / (16 × 28) = 0.60 at the same RPM and magnet mass. It is a calculated sum of per-magnet forces, not a net or measured load; each magnet's load falls only about 20%, and the post shows no effect on lift. The creator's site is now found, but its build files are not released.
* Checked: 2026-12-03 by claude-sonnet-5-5

### Resources

* [Aprotohype: Jake Rogers' hoverboard project site (aprotohype.com)](https://aprotohype.com/): page, found by search, verified, high confidence. The site name matches the handle and documents Jake Rogers' conductive-surface hoverboard with N52 cube magnets; it lists a planned $49 DIY build pack whose files are still in preparation.
* [Part One video (Jake Rogers hoverboard) (youtube.com)](https://www.youtube.com/watch?v=LDp9qqaX-sU): video, found by search, not opened, medium confidence. Linked from the creator's site and from the CircuitDigest article about the build; the video itself was not opened.
* [Part Two video: Can a Tech Deck Actually Hover? (youtube.com)](https://www.youtube.com/watch?v=AlNOkjLD1tc): video, found by search, not opened, medium confidence. Linked from the creator's site; only the title loaded, so its content is unchecked.
* [Circuit.rocks write-up: DIY magnet hoverboard (blog.circuit.rocks)](https://blog.circuit.rocks/diy-magnet-hoverboard-esp32-rotors-float-over-a-copper-plate): guide, found by search, verified, medium confidence. Third-party summary of Rogers' build with 12 N52 magnets per rotor in a Halbach ring and a parts list; it has no design files.

### Already in the vault

* Vault: `ZAIHub/Vault knowledge library/deadends/IG dead ends - other.md`: Lists this post as 'Not found yet' (STL files, calculations, write-up), with a retry due 2026-12-03. The creator site aprotohype.com is new information for it.
* Vault: `ZAIHub/Vault knowledge library/IG playbook review sheet by claude.md`: Has only a one-line checklist title for the 12-magnet rotor post.

### Already in IG saves

* Same: Web: [AI engineer roadmap in eight sections (instagram.com)](https://instagram.com/p/DRyb55XDe_a/) (`DRyb55XDe_a`). Same link: Part Two video: Can a Tech Deck Actually Hover?.
* Same: Web: [Google's guide to building a financial analyst assistant (instagram.com)](https://instagram.com/p/DSawWiYEwNN/) (`DSawWiYEwNN`). Same link: Part Two video: Can a Tech Deck Actually Hover?.
* Same: Web: [Breaking news: free 4-hour business funding course (instagram.com)](https://instagram.com/p/DVe-JoniaEz/) (`DVe-JoniaEz`). Same link: Part Two video: Can a Tech Deck Actually Hover?.
* Same: Web: [12 Videos to Master Character Arcs Faster (instagram.com)](https://instagram.com/p/DYuoAY-MVZZ/) (`DYuoAY-MVZZ`). Same link: Part Two video: Can a Tech Deck Actually Hover?.
* Same: Web: [Diagram for learning any skill (instagram.com)](https://instagram.com/p/DZ36x_YA2op/) (`DZ36x_YA2op`). Same link: Part Two video: Can a Tech Deck Actually Hover?.
* Same: Web: [Coding is logic building, not syntax (instagram.com)](https://instagram.com/p/DZalExDujId/) (`DZalExDujId`). Same link: Part Two video: Can a Tech Deck Actually Hover?.
* Same: Web: [Storytelling resources to study in two hours (instagram.com)](https://instagram.com/p/DZpLH93RBgo/) (`DZpLH93RBgo`). Same link: Part Two video: Can a Tech Deck Actually Hover?.
* Same: Web: [Free six-hour Claude certification course pitch (instagram.com)](https://instagram.com/p/DbRpu01gzLI/) (`DbRpu01gzLI`). Same link: Part Two video: Can a Tech Deck Actually Hover?.

### Key steps

1. Files: the DIY build pack on aprotohype.com is planned at $49 (hardware not included) and has no download yet. Join the free waitlist if you want it.
2. Parts per the Circuit.rocks summary: two brushless outrunner motors with ESCs, 24 N52 magnets (12 per rotor, Halbach arrangement), an ESP32, an MPU-6050-type IMU, a 22 V to 5 V buck converter and two 3S LiPo packs. Magnet size is not given.
3. Use a copper plate at least 6 mm thick (Rogers used 6.35 mm). It will not hover over an ordinary floor.
4. Spin the two rotors in opposite directions to cancel reaction torque; swap any two of a motor's three phase wires to reverse it.
5. Reference figure reported for the build: about 4.3 N of lift at 4,000 RPM with an 8 mm gap.
6. Before copying the rotor, treat high RPM as a burst hazard (my advice, not from the source): check magnet retention per magnet and spin-test behind a shield. The post's 8,000 RPM loads are calculated only.

### Not found

No public STL or CAD files, firmware, load calculations or magnet dimensions. GitHub repo search for "hoverboard halbach" returned nothing. Ko-fi returned a 403, and the Instagram profile was not checked.
