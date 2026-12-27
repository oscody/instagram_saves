---
shortcode: "DgZPZaxtT2Y"
url: "https://instagram.com/reel/DgZPZaxtT2Y/"
type: "Reel"
author: "custom_adventurist"
shared: "Dec 02, 2026, 11:17 AM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-27"
---

# Turning an old Samsung phone into a home server

The reel shows how to turn an old Samsung or Android phone into a personal cloud server using the free open-source HomeDroid app. It covers installing the app, logging into its dashboard from a computer on the same Wi-Fi, and adding apps, external storage and remote access.

Written by claude-haiku-5-5.

## What it teaches

1. Go to the HomeDroid GitHub page, scroll to releases, and download the universal APK to the old Samsung phone.
2. Install the app, open it, and tap start server.
3. Note the IP address and password the app shows.
4. Connect the computer to the same Wi-Fi network as the phone.
5. Type the IP address into the computer's browser and log in with the password.
6. Use the dashboard to monitor the phone's CPU, RAM, storage and temperature.
7. Install apps from the app section, such as Jellyfin for media streaming.
8. Plug an external hard drive into the phone to use it as cloud storage.
9. Install Tailscale to access the server securely from outside the home network.
10. Keep the HomeDroid app from sleeping so the server stays running.

## Caption

You can turn your old phone into a HOME SERVER for completely FREE?! 🤯 Instead of letting your old Samsung or Android phone collect dust, turn it into your own personal cloud server using free open-source software! Wait until the end to see how easy it is to set up!
#HomeServer #Android #Samsung #OldPhone #HomeDroid CloudServer SelfHosting HomeLab OpenSource AndroidTips SamsungTips TechHacks TechTok FreeSoftware CustomAdventurist

## Research

* Verdict: Valid. Homedroid is a real, free GPL-3.0 app, and its README backs the reel's setup flow, universal APK, Jellyfin, external drives and Tailscale. The catches: it needs Android 8 or later, and Jellyfin, Immich (the "Google Photos" option) and Home Assistant need a 64-bit phone, so some old Samsungs can't run them.
* Checked: 2026-12-27 by claude-sonnet-5-6

### Resources

* [Homedroid (sudiptacmd/homedroid) (github.com)](https://github.com/sudiptacmd/homedroid): repo, found by search, verified, high confidence. The README matches the reel: "Start server", a dashboard address and password, a universal APK, Jellyfin, USB drives and Tailscale.

### Already in IG saves

* Similar: Web: [Old Cellphones as Personal AI Servers (instagram.com)](https://instagram.com/p/DXzyt18y615/) (`DXzyt18y615`). It also reuses old Android phones as home servers, but runs small AI models through Termux and Ollama instead of a server app.

### Key steps

1. Check the phone runs Android 8.0 or later. Jellyfin, Immich and Home Assistant also need a 64-bit processor.
2. Download the APK from the GitHub releases page: arm64-v8a for most phones, armeabi-v7a for older 32-bit ones, or universal if unsure. Check it against SHA256SUMS.
3. Tap "Start server", then open the address shown (for example http://192.168.1.20:8800) from the same Wi-Fi. The password is under "Dashboard login".
4. Exempt Homedroid from battery optimisation, and on Samsung add it to "Never sleeping apps".
5. Keep the phone ventilated, set a charge limit if it has one, and don't use a swollen or damaged battery.
6. For storage, connect a USB OTG drive or microSD card; it appears in Files and over SFTP. FAT32 can't hold files over 4 GB.
7. For remote access, enable Tailscale and follow the login link. The local dashboard is plain HTTP, so don't expose it directly to the internet.
8. Treat the dashboard password like an SSH key, since it also opens a web terminal. Run only container images you trust.

### Not found

The app was not installed or tested. The last 6,000 characters of the README were not read. I found no independent review of long-run reliability. The latest release (v2.1.1, 26 Dec 2026) notes that one Samsung phone restarted after the optional chroot mode was enabled; leave chroot off if that happens.
