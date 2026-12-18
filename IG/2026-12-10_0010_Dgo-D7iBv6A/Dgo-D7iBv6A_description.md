---
shortcode: "Dgo-D7iBv6A"
url: "https://instagram.com/p/Dgo-D7iBv6A/"
type: "Post"
author: null
shared: "Dec 10, 2026, 12:10 AM"
described_by: "claude-haiku-5-5"
described_at: "2026-12-16"
---

# Open-source USB-C LiDAR board with VL53L9

A news post about an open-source USB-C LiDAR board by Remi De Coster, built around ST's VL53L9 time-of-flight sensor. It describes a 54 x 42 zone sensor (about 2,300 points, 5 cm to 8.8 m) with an IMU, an STM32 microcontroller, and a browser app that shows a live 3D point cloud.

Written by claude-haiku-5-5.

## Source

* Link: https://circuitdigest.com/news/open-source-usb-c-lidar-board-streams-3d-point-clouds-to-your-browser-with-sts-vl53l9

## Caption

Remi De Coster designed an open-source USB-C LiDAR board around ST’s VL53L9 time-of-flight sensor, which measures up to 54 x 42 zones (about 2,300 points) from 5 cm to 8.8 m with no moving parts. An IMU and an STM32 microcontroller sit alongside, and a browser app shows the live 3D point cloud. It is built for small robots, micro drones and SLAM experiments.

#CircuitDigest #LiDAR #Robotics #STM32 #OpenSourceHardware

Link in bio.

Read the full story:
https://circuitdigest.com/news/open-source-usb-c-lidar-board-streams-3d-point-clouds-to-your-browser-with-sts-vl53l9

## Research

* Verdict: Valid. Remi De Coster's repo exists and matches the post: VL53L9 sensor at up to 54×42 zones and 5 cm to 8.8 m, an IMU, an STM32 and a browser 3D point cloud app. No assembled boards are sold yet, so you have to make one yourself, and ST's depth-processing library is under ST's own licence (for ST sensors only), not MIT.
* Checked: 2026-12-16 by claude-sonnet-5-5

### Resources

* [RemiFM/USB-LiDAR-VL53L9 (github.com)](https://github.com/RemiFM/USB-LiDAR-VL53L9): repo, in the post, verified, high confidence. Linked from the post's article; the README matches the sensor, resolution, range, IMU, STM32 and browser app, and has KiCad files, firmware and MIT-licensed project code.
* [CircuitDigest article on the USB-C LiDAR board (circuitdigest.com)](https://circuitdigest.com/news/open-source-usb-c-lidar-board-streams-3d-point-clouds-to-your-browser-with-sts-vl53l9): page, in the post, verified, high confidence. The story the caption links to; it names Remi De Coster and links the repo.
* [Demo video (youtube.com)](https://www.youtube.com/watch?v=Zx0ubOiT874): video, found by search, not opened, medium confidence. Listed as the demo video in the CircuitDigest article; I did not open it.

### Already in the vault

* Vault: `ZAIHub/claude - Quest 3 room scan and photo capture 2026-11-14.md`: Has this post's Instagram link and a ChatGPT share link at the top, but the note is about Quest 3 room export and photo capture. It has nothing on this board, its repo or setup.

### Already in IG saves

* Same: Web: [AI engineer roadmap in eight sections (instagram.com)](https://instagram.com/p/DRyb55XDe_a/) (`DRyb55XDe_a`). Same link: Demo video.
* Same: Web: [Google's guide to building a financial analyst assistant (instagram.com)](https://instagram.com/p/DSawWiYEwNN/) (`DSawWiYEwNN`). Same link: Demo video.
* Same: Web: [Breaking news: free 4-hour business funding course (instagram.com)](https://instagram.com/p/DVe-JoniaEz/) (`DVe-JoniaEz`). Same link: Demo video.
* Same: Web: [12 Videos to Master Character Arcs Faster (instagram.com)](https://instagram.com/p/DYuoAY-MVZZ/) (`DYuoAY-MVZZ`). Same link: Demo video.
* Same: Web: [Diagram for learning any skill (instagram.com)](https://instagram.com/p/DZ36x_YA2op/) (`DZ36x_YA2op`). Same link: Demo video.
* Same: Web: [Coding is logic building, not syntax (instagram.com)](https://instagram.com/p/DZalExDujId/) (`DZalExDujId`). Same link: Demo video.
* Same: Web: [Storytelling resources to study in two hours (instagram.com)](https://instagram.com/p/DZpLH93RBgo/) (`DZpLH93RBgo`). Same link: Demo video.
* Same: Web: [Free six-hour Claude certification course pitch (instagram.com)](https://instagram.com/p/DbRpu01gzLI/) (`DbRpu01gzLI`). Same link: Demo video.

### Key steps

1. Get a board: assembled units aren't sold yet, so order it using the Gerbers, BOM and pick-and-place files in pcb/production/ (KiCad 10 project).
2. Clone with submodules: git clone --recursive https://github.com/RemiFM/USB-LiDAR-VL53L9.git
3. Install VS Code with the STM32Cube extension (or the same tools on the command line) and STM32CubeProgrammer.
4. Connect an ST-Link V2 or V3 to header J3 (1 VTref, 2 SWDIO, 3 SWCLK, 5 NRST, 6 GND) and power the board from its own USB-C port.
5. Build in firmware/: cube cmake --preset debug_GCC_STM32C552KEU6, then cube cmake --build --preset debug_GCC_STM32C552KEU6
6. Flash: STM32_Programmer_CLI -c port=SWD freq=4000 -w build/debug_GCC_STM32C552KEU6/USB-LiDAR-VL53L9-STM32C552KEU6.elf -v -rst
7. Disconnect the programmer, replug USB, then check with lsusb | grep cafe:4010 and python3 tools/stream_check.py --seconds 10 (needs pyserial).
8. View: in application/, run npm install and npm run dev, open localhost:5173 in Chrome or Edge and click Connect.

### Not found

No price or sales page for assembled boards (the README says they are coming soon). I did not open the demo video or the ChatGPT link in the vault note, and did not check the 8.8 m range against ST's datasheet or the cost of building a board.
