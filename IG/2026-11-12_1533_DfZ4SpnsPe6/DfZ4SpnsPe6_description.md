---
shortcode: "DfZ4SpnsPe6"
url: "https://instagram.com/reel/DfZ4SpnsPe6/"
type: "Reel"
author: "tigrisli"
shared: "Nov 12, 2026, 03:33 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-11-12"
---

# Raspberry Pi camera build with Claude Code

A reel introducing the "Curious Machines" series, showing a Raspberry Pi camera with a touchscreen and lipo battery that can do more than take photos, such as a face-to-point-cloud effect, sound visualization, and a Berlin club entry checker. It outlines the hardware stack and the software setup with Claude Code.

Written by claude-haiku-5-5.

## What it teaches

1. Add spacers to the Raspberry Pi so the hats can stack on it.
2. Connect the camera ribbon cable, then attach the lipo battery.
3. Add the touchscreen on top so the layers stack like a sandwich.
4. Mount the camera with a spacer to hold it in place, facing you or away from you.
5. Flash Pi OS onto an SD card, with your Wi-Fi details included.
6. Power on the Pi and connect to it from your computer via the terminal.
7. Run the setup script from GitHub with one command to install the project software.
8. Copy and paste the commands from step 4 of the guide.
9. Install Claude Code, then type claude and sign in with your account.

## Caption

what could a screen, a camera and a tiny computer become in your hands?! just because you have the parts for a camera doesn’t mean it only has to take pictures 

starting Curious Machines as a new series about playing with hardware and giving your ideas physical form~ with a few parts and Claude Code running on a Raspberry Pi, we’ll play, experiment, and see what happens when we ask “what if?”

full guide on my github, link in bio

#ad in partnership with @claudeai

## Research

* Verdict: Valid. The guide exists on the creator's GitHub and matches the reel's hardware stack and setup flow. The post is tagged #ad in partnership with Claude, and Claude Code needs a paid Claude plan.
* Checked: 2026-11-12 by claude-sonnet-5-5

### Resources

* [tigrisli/curious-machines (01-camera guide) (github.com)](https://github.com/tigrisli/curious-machines/tree/main/01-camera): repo, found by search, verified, high confidence. The repo is described as 'Building hardware with Claude Code'. Project 01 is a Pi camera, and the folder holds README.md, setup.sh and prompts.md.

### Key steps

1. Parts: Raspberry Pi 4, Waveshare 2.8" DPI touchscreen, Pi Camera Module 3, optional LiPo battery HAT, 32GB microSD, USB-C 5V/3A power supply. You also need a paid Claude plan (Pro or above).
2. Flash the SD card with Raspberry Pi Imager (Pi 4, 64-bit OS, hostname camera, user pi, SSH and Wi-Fi set).
3. Connect the camera ribbon, then the optional battery HAT, then the touchscreen. Insert the SD card and power on.
4. From your laptop: ssh pi@camera.local
5. git clone https://github.com/tigrisli/curious-machines.git && cd curious-machines/01-camera && bash setup.sh, then sudo reboot
6. Install Claude Code: curl -fsSL https://claude.ai/install.sh | bash, add ~/.local/bin to PATH, then run claude and sign in.
7. Ask Claude to build the camera in ~/camera, run it with python camera.py, and change it with further prompts (see prompts.md).
8. Optional: run it as a service with sudo systemctl enable --now camera.
