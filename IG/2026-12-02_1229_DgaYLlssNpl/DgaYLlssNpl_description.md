---
shortcode: "DgaYLlssNpl"
url: "https://instagram.com/reel/DgaYLlssNpl/"
type: "Reel"
author: "laanlabs"
shared: "Dec 02, 2026, 12:29 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-27"
---

# USB-C LiDAR sensor turns Android phone into scanner

A creator plugs an ST VL53L9CX depth sensor on a USB-C board into a used Galaxy S23 FE, and an app builds a live textured 3D mesh of a room during a walk-through, with ARCore tracking the phone and all processing on-device. The post ends by asking viewers whether to make more of the boards.

Written by claude-haiku-5-5.

## Source

* Link: https://labs.laan.com/projects/usb-c-lidar

## Caption

Android phones don't have LiDAR… so I added one (VL53L9CX) #3dscanning
Want one when it's ready? 

https://labs.laan.com/projects/usb-c-lidar

ST's new VL53L9CX depth sensor (~$55) on a USB-C board, plugged into a used Galaxy S23 FE. It streams raw depth maps at 15 fps, and my app turns them into a live 3D mesh while ARCore tracks the phone. Capture and processing all run on the phone. No cloud, no PC.

Result: a 522k-vertex textured mesh from a quick walk-through.

Should I make more of these boards? lmk in the comments.

Board based on RemiFM's open-source USB-LiDAR-VL53L9 design.
https://github.com/RemiFM/USB-LiDAR-VL53L9 

#LiDAR #3DScanning #Android

## Research

* Verdict: Valid. Laan Labs' project page and blog match the reel, including the VL53L9CX board, the Galaxy S23 FE, 15 fps and on-device meshing. It is a prototype, so neither the board nor the app can be bought or downloaded, and the sensor price of about $50–65 is not the price of a finished board.
* Checked: 2026-12-27 by claude-sonnet-5-6

### Resources

* [USB-C LiDAR for Your Phone (Laan Labs project page) (labs.laan.com)](https://labs.laan.com/projects/usb-c-lidar): page, in the post, verified, high confidence. Same sensor, S23 FE demo, 522k-vertex mesh and RemiFM credit; it has an email sign-up and says nothing is for sale.
* [How we built it: a LiDAR sensor on USB-C (Laan Labs blog) (labs.laan.com)](https://labs.laan.com/blogs/usb-c-lidar-sensor-iphone-android-3d-scanning): guide, in the post, verified, high confidence. Linked from the project page; it describes the board, phone tracking, frame rate and limits, but gives no build procedure.
* [RemiFM/USB-LiDAR-VL53L9 (github.com)](https://github.com/RemiFM/USB-LiDAR-VL53L9): repo, in the post, verified, high confidence. The open-source board the caption credits: VL53L9CX, IMU and STM32 over USB, with firmware and a browser point-cloud app, and MIT-licensed project code. It does not contain Laan Labs' Android app.
* [Laan Labs USB-C LiDAR sign-up form (tally.so)](https://tally.so/r/Nqokel): page, in the post, not opened, high confidence. Listed on the project page as the fallback sign-up form; not opened.

### Already in IG saves

* Same: Web: [Open-source USB-C LiDAR board with VL53L9 (instagram.com)](https://instagram.com/p/Dgo-D7iBv6A/) (`Dgo-D7iBv6A`). Same link: RemiFM/USB-LiDAR-VL53L9.
* Similar: Web: [DIY 3D LiDAR Scanner Point Cloud Showcase (instagram.com)](https://instagram.com/p/DdimT_nOGp5/) (`DdimT_nOGp5`). A DIY LiDAR scanner (NW-L1 V2) that produces 3D point clouds as a build-it-yourself alternative.

### Key steps

1. Laan's board and Android app aren't available; sign up on the project page if you want news of a batch.
2. To build the open board instead: git clone --recursive https://github.com/RemiFM/USB-LiDAR-VL53L9
3. Have the PCB made from the files in pcb/production/ (BOM, Gerbers, pick-and-place). Laan used JLCPCB for assembly.
4. Build and flash the firmware with an ST-Link, following firmware/README.md.
5. Plug the board in over USB-C and check that the LED blinks.
6. Run the browser viewer: cd application && npm install && npm run dev, then open http://localhost:5173 in Chrome or Edge and click Connect.
7. For room meshing on a phone you would have to write your own app: track the phone with ARCore or ARKit, place each depth frame in the room and fuse the frames into a mesh.

### Not found

No public download or source code for Laan Labs' Android or iPhone app, and no board price or release date. The DigiKey page returned 403; search snapshots showed the bare sensor at about $61 for one and $50 at 100, out of stock until about January 2027.
