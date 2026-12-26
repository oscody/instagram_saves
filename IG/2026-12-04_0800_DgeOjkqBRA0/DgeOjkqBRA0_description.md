---
shortcode: "DgeOjkqBRA0"
url: "https://instagram.com/reel/DgeOjkqBRA0/"
type: "Reel"
author: "sudo.howell"
shared: "Dec 04, 2026, 08:00 AM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-26"
---

# Remotely wake and control home computer with RustDesk

A cybersecurity student explains how to turn on a home computer from anywhere and control it remotely, using Wake on LAN and the open-source tool RustDesk. A diagram shows a Raspberry Pi on Ethernet to the desktop, with a wireless router.

Written by claude-haiku-5-5.

## What it teaches

1. Enable Wake on LAN in the computer's BIOS and network settings.
2. Install RustDesk on the computer you want to control and on the device you will connect from.
3. While away, use an always-on device on your home network (the diagram shows a Raspberry Pi) and a VPN such as Tailscale to securely send the wake-up packet.
4. Once the computer wakes and connects to the network, open RustDesk, enter the computer's ID, and authenticate.
5. After connecting, you can access files, run programs, and use the computer remotely.

## Caption

Control your computer from anywhere in the world
#tech #software #cybersecurity

## Research

* Verdict: Valid. Wake on LAN plus RustDesk, with an always-on device and Tailscale at home, is a sound and documented setup. The catches are that the PC's hardware must support waking from its powered-off or sleep state, and the always-on device has to stay running.
* Checked: 2026-12-26 by claude-sonnet-5-6

### Resources

* [RustDesk (github.com)](https://github.com/rustdesk/rustdesk): repo, found by search, verified, high confidence. Open-source (AGPL-3.0), self-hostable remote desktop app, which is the tool the post names.
* [Tailscale: Wake-on-LAN with a Raspberry Pi (and UpSnap) (tailscale.com)](https://tailscale.com/blog/wake-on-lan-tailscale-upsnap): guide, found by search, verified, high confidence. Gives the Pi, Tailscale and magic-packet setup that the post's diagram and voiceover describe.
* [Tailscale: Access remote desktops using RustDesk (tailscale.com)](https://tailscale.com/docs/solutions/access-remote-desktops-with-rustdesk): guide, found by search, verified, high confidence. Official steps for using RustDesk over Tailscale.
* [UpSnap (github.com)](https://github.com/seriousm4x/UpSnap): repo, found by search, verified, medium confidence. Not named in the post, but it is a self-hosted web page for sending the wake-up packet from the always-on device.
* [RustDesk built-in WoL (source code) (raw.githubusercontent.com)](https://raw.githubusercontent.com/rustdesk/rustdesk/master/flutter/lib/common/widgets/peer_card.dart): other, found by search, verified, high confidence. The code shows a WOL menu item on peers in the LAN discovery tab; the post does not mention it.

### Key steps

1. On the PC, enable Wake on LAN in BIOS/UEFI and in the network adapter settings, use Ethernet, and note its MAC address. On Windows, turn off Fast Startup if waking fails.
2. Install RustDesk on the PC and on your phone or laptop. For unattended access, make sure it starts with the PC and set a strong permanent password.
3. On an always-on Pi on the same LAN, install Tailscale: `curl -fsSL https://tailscale.com/install.sh | sh`, then `sudo tailscale up`.
4. Install the wake tool on the Pi: `sudo apt install etherwake`.
5. Test at home with the PC asleep or off: `sudo etherwake <PC-MAC>`. Add `-i <interface>` if the Pi's wired port is not eth0.
6. Away from home, join the same tailnet, SSH into the Pi and run that command. UpSnap gives you a web button instead.
7. Connect with the RustDesk ID. Or, with Tailscale on the PC too, enable Direct IP access under RustDesk's Security settings and enter the PC's 100.x.x.x address.
8. At home only: RustDesk also has a WOL option on peers in its LAN discovery tab. It sends the packet from the local network, so it does not wake the PC over the internet by itself.

### Not found

The post links no specific guide from the creator, and I did not search for the creator's profile. I found no vault note on RustDesk or Wake on LAN. The RustDesk WOL detail comes from reading its source code, and I did not test it.
