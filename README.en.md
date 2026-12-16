<div align="center">

<img src="docs/banner-christmas.webp" alt="MUVIXA — Your TV. Your content. Your rules. Live · Movies · Series · Everywhere">

**The IPTV player designed like a set-top box: clear on your phone, comfortable on your TV.**

[🇫🇷 Français](README.md) · **🇬🇧 English**

[![Version](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FJulhid%2Fmuvixa-releases%2Fmain%2Flatest.json&query=%24.versionName&label=version&color=8B5CF6)](#download)
[![Android 7.0+](https://img.shields.io/badge/Android-7.0%2B-3DDC84?logo=android&logoColor=white)](#installation)
[![Android TV](https://img.shields.io/badge/Android%20TV-compatible-22D3EE?logo=android&logoColor=white)](#on-an-android-tv)
[![Kotlin](https://img.shields.io/badge/Kotlin-Jetpack%20Compose-7F52FF?logo=kotlin&logoColor=white)](#under-the-hood)
[![Official website](https://img.shields.io/badge/website-muvixa.app-8B5CF6?logo=googlechrome&logoColor=white)](https://muvixa.app/go/github-site-en)
[![Support on Ko-fi](https://img.shields.io/badge/Ko--fi-Buy%20me%20a%20coffee-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/muvixa)

[**Download**](#download) · [🌐 Official website](https://muvixa.app/go/github-site-en) · [Changelog (French)](CHANGELOG.md) · [Report an issue](https://github.com/Julhid/muvixa-releases/issues/new/choose)

<img src="docs/screenshots/tv-films.jpg" width="820" alt="MUVIXA on Android TV: movies">

</div>

> [!IMPORTANT]
> MUVIXA is **only a player**. It does not provide, host or sell **any channel or content**.
> You use it with your own subscriptions (M3U link, Xtream Codes access or Stalker portal), in compliance with broadcasting rights.

> [!NOTE]
> The interface is available in **8 languages**: French, English, Spanish, German, Italian, Portuguese, Dutch and Polish (it follows your device language, and can be changed in the settings). Content from every language of your sources can be shown; French-only mode is available in the settings.

## Contents

- [Download](#download)
- [Screenshots](#screenshots)
- [Features](#features)
- [Installation](#installation)
- [Getting started](#getting-started)
- [Privacy](#privacy)
- [FAQ](#faq)
- [Thanks](#thanks)
- [Support the project](#support-the-project)
- [Under the hood](#under-the-hood)
- [What's in this repository](#whats-in-this-repository)

## Download

<div align="center">

[![Download for phones and tablets](https://img.shields.io/badge/Phone%20%26%20tablet-arm64--v8a-8B5CF6?style=for-the-badge&logo=android&logoColor=white)](https://github.com/Julhid/muvixa-releases/raw/main/apk/MUVIXA-4.20.1-arm64-v8a.apk)
[![Download for TVs and boxes](https://img.shields.io/badge/TV%2C%20box%20%26%20older%20devices-armeabi--v7a-0891B2?style=for-the-badge&logo=android&logoColor=white)](https://github.com/Julhid/muvixa-releases/raw/main/apk/MUVIXA-4.20.1-armeabi-v7a.apk)

<sub>Version 4.20.1 · Android 7.0 or later · [which file should I pick?](#installation)</sub>

</div>

## Screenshots

<table>
  <tr>
    <td align="center"><img src="docs/screenshots/telephone-accueil.jpg" width="200" alt="Home"><br><sub>Home</sub></td>
    <td align="center"><img src="docs/screenshots/telephone-films.jpg" width="200" alt="Movies"><br><sub>Movies</sub></td>
    <td align="center"><img src="docs/screenshots/telephone-direct.jpg" width="200" alt="Live TV"><br><sub>Live TV</sub></td>
    <td align="center"><img src="docs/screenshots/telephone-bienvenue.jpg" width="200" alt="First launch"><br><sub>First launch</sub></td>
  </tr>
</table>

<table>
  <tr>
    <td align="center"><img src="docs/screenshots/tv-direct.jpg" width="400" alt="Live TV on a television"><br><sub>Live TV on a television</sub></td>
    <td align="center"><img src="docs/screenshots/tv-guide.jpg" width="400" alt="TV guide"><br><sub>Programme guide</sub></td>
  </tr>
  <tr>
    <td align="center"><img src="docs/screenshots/tv-series.jpg" width="400" alt="Series on a television"><br><sub>Series</sub></td>
    <td align="center"><img src="docs/screenshots/tv-accueil.jpg" width="400" alt="Home on a television"><br><sub>Home</sub></td>
  </tr>
</table>

<sub>Screenshots taken with an entirely fictional catalogue.</sub>

## Features

### 📱 Coming in MUVIXA 4.22: 22 home screen widgets

<table>
  <tr>
    <td align="center"><img src="docs/widgets/widgets-programmes.webp" width="400" alt="Now on, Sport live, Back from the ads, Source weather and Starting soon widgets"><br><sub>What's on</sub></td>
    <td align="center"><img src="docs/widgets/widgets-pilotage.webp" width="400" alt="Remote, Zapper, Sleep timer, Tell your TV, Continue on TV and Start over widgets"><br><sub>The TV controlled from your phone</sub></td>
  </tr>
</table>

- **What's on, at a glance**: Now on (your favourites and their progress), Tonight on TV, Starting soon (countdown), Sport live, Series to follow, Start over, Recordings, The right film for tonight (over before bedtime), the TV clock and My TV week.
- **The TV controlled without opening the app**: the **remote** from My space, identical, a zapper, a **sleep timer** (15, 30, 60 min or end of programme, the sound fades out gently), Continue on TV, **Tell your TV** (voice commands, in French for now) and the **TV alarm**.
- **For the family**: **tonight's duel** (each phone votes, the TV starts the winner on time), screen time for child profiles, the Watch together session, and **Back from the ads**, the ad break countdown while you zap elsewhere.
- Widgets that control the TV use the encrypted “On the TV” link: same sync code on the phone and the TV.

<sub>Mock-ups with made-up channels and programmes.</sub>

### 📺 Live TV, organised like a set-top box
- **French national channels (TNT) first**, with their official numbering: type `1` on the remote for the first channel, `6` for the sixth…
- **One entry per channel**: SD, HD, FHD, 4K and HEVC variants are merged. Pick your **preferred quality** (Automatic, 4K, Full HD, HD, SD or HEVC, handy on slow DSL), the others are kept as fallbacks; a stuttering channel switches to a lighter version by itself.
- **Several subscriptions**: at the top of Live TV, Movies and Series, choose the **source** shown (all or just one) and the **country** (France, Spain, Italy…).
- Themes (news, sport, movies, kids, documentaries, music), operator bundles and grouping by streaming platform.
- Your provider's original categories stay available, tucked away separately.
- Channel list and info banner without leaving the picture, zapping with the arrow keys, previous channel.
- **Pause live TV** and resume later, jump back or forward 30 seconds, **catch-up** when your provider offers it: replay the last 24 hours of programmes from the TV guide (⏪ Catch-up filter), or restart the current show from the beginning.
- **Programme guide** (XMLTV, detected automatically for Xtream), alerts for your matches.
- **Recordings**, including to a USB stick or external drive.

### 🎬 Movies and series, streaming-platform style
- Rotating hero banner and simple rows: Box office, New, Top rated, genres.
- **One card per movie or series**, even when several sources have it; if one source doesn't respond, MUVIXA moves to the next one on its own.
- **Next episode played automatically** during the end credits (discreet, without cutting the ending), seasons chained, "Skip credits".
- **Watched episodes** marked with a green badge, toggled with a long press; a series page suggests the first episode you haven't seen.
- **Clearable history** (movies, series, channels): it disappears from the home screen too.
- Running time, end time, resume where you left off, even from another device.
- **Offline**: download a movie, an episode or a whole season to watch without a connection.
- Similar suggestions at the end of a movie, series follow-up with new-episode notifications.

### ⚡ Playback that holds up
- Two engines: **ExoPlayer** (Media3) and **VLC**, with automatic fallback if one fails.
- AC3, E-AC3 and DTS audio decoded directly thanks to FFmpeg.
- Silent reconnection when the provider drops the stream, **with no repeated footage**: the stream is realigned on its internal clock.
- **Automatic live format** (MPEG-TS or HLS): MUVIXA measures smoothness and keeps the best one, source by source.
- Buffer that adapts to each channel, and support for subscriptions limited to one connection.
- **Fast-forward with the remote** on the progress bar, faster and faster as you hold the key (like operator boxes' catch-up).
- **Compatible sound for VLC**: an option for boxes that show a movie's picture without sound.
- **Light on memory**: large M3U lists are read as they stream in and stored on disk, and the playback buffer is capped on low-memory TVs.
- **Per-source diagnostics**: one button tests the connection, subscription, TV guide and a few channels, and tells you clearly where the problem is.

### 🏠 For the whole household
- **Profiles** with avatar (emoji or a **photo** from your phone), PIN and parental control; kids profiles with **screen time**.
- **Only your language**: French by default, or English, Spanish, German, Italian, Portuguese, Dutch, Polish. The rest isn't loaded, which makes the app much lighter on TVs. Movies and series can be turned off source by source.
- **Simplified big-screen mode**: a home screen reduced to favourite channels (or free-to-air TV) in very large tiles, without movies or series. Ideal for older people.
- **Text size** adjustable across the whole app, TV guide included.
- **Your phone becomes a remote and a keyboard** (QR code): arrows, OK, back, and you type your search or logins on the phone while the text appears on the TV. The "On the TV" button starts a movie from the phone on the television. You can also add your links **from a computer**, by opening the address shown under the QR code.
- **Watch the box's recordings on your phone** (More › Recordings › On my other devices), at home, while the box is on; you can also delete them from the phone.
- **Pick up on another device**: a movie started on the phone, the TV offers "Resume here at 42 min".
- **Secure DNS** (Cloudflare, Google, Quad9, or automatic with fallback) when your ISP's DNS blocks or fails.
- **Share your list** of favourites with a code or a link: the other person finds the same channels, movies and series at their own provider (only names are shared).
- **Chromecast**, picture-in-picture, second-channel overlay, **multiview** up to 4 channels, Google Assistant.
- Favourites, profiles and playback positions synced across your devices.
- MUVIXA rows on the Android TV home screen (favourites, French TV, new releases, continue watching).
- Interface in **8 languages**: French, English, Spanish, German, Italian, Portuguese, Dutch and Polish.
- **Subscription validity** clearly shown (end date and days left), with a reminder before it expires, and a **broken source flagged** when it hasn't responded for 3 days.
- **Trailers** (with your TMDB key, which you can check in the settings): a “Trailer” button on detail pages and in the home carousel, plus a muted trailer behind the featured poster.
- **Trakt**: link your account with a code (Sources & settings › Trakt); what you watch is recorded on Trakt and your Trakt history shows as watched.
- **VPN indicator** in More, and an **app shortcut** (your VPN, for example) to open it without leaving MUVIXA.
- **My plan** (More › My plan): licence key bought or gifted on [muvixa.app](https://muvixa.app/go/github-site-en), lifetime licence for msieurlolo forum members.
- **Encrypted backup** to a file, protected by your password (sources, profiles, favourites, resume points, settings).
- Starts with the TV, Quit button, colour themes, viewing statistics.
- **Send the report to MUVIXA** in one tap (even on TV): the app shows a code to share on the forum or with support.

### 💻 Control your screens from your account
On [muvixa.app](https://muvixa.app/go/github-site-en), My account › My devices’ settings (with sync):
- **Remote settings**, per device or all at once: video engine, quality, buffer, languages, subtitles, text size, loaded countries, simplified mode. Applied the next time the device opens, even if it was off.
- **Categories** to hide or pin, by country and language, for each profile.
- **Live channels**: free-to-air first, favourites, drag-and-drop order, names, hidden channels.
- **Profiles**: name, avatar or photo, kids limits (profile code required).
- **Record or get a reminder remotely** from your favourite channels’ guide, with a **search** (a series, a team…), and view, cancel or delete the box's recordings.
- **Whole series**: “every airing” of a programme, recorded or as a **reminder** each time, the box schedules each new airing it finds in the guide (also from the app, on a programme's card).
- **Recording conflicts** flagged (two recordings at once on the same subscription), and a **notification on your phone** when the box has finished recording.
- Everything is **encrypted with your sync code**: the server can read neither your sources nor your channels.

### ✨ New in 4.20
- **Faster zapping**: the player is kept from one channel to the next, and a channel that won't start is dropped sooner.
- **Far fewer live freezes**: playback adapts by itself, then gets back close to live; a server that keeps cutting out is avoided and the channel switches to another source.
- **Frozen picture or black screen**: a new attempt, then an automatic switch, including when the picture freezes with VLC.
- **Audio out of sync** fixed on channel change, and adjustable in the Audio menu (for one channel or all of them).
- **Small boxes** (Freebox Pop, Fire TV): no more hangs during playback.
- **Very large lists**: faster start-up, no more frozen app.
- **Provider refusals** reported right away; a blocked or expired subscription is never used as a fallback.
- **Full device**: recordings and downloads stop cleanly; offline downloads resume on their own after a network cut.
- "Off" subtitles respected, and "Quit" really closes MUVIXA.
- **Diagnostic reports** much more complete.

### ✨ New in 4.16
- **Single-purpose modes**: Sport, national channels, News, Kids, Music, Movies or Series only, kept per profile, also set from the website; “Today’s matches” in Sport mode.
- **Redesigned TV guide**, 7-day catch-up, instant zapping, multiview up to 9 channels (depending on the device: 4 on small boxes).
- **“Access” button** on each source: address, username, password (behind an eye icon), M3U link to copy, and login details fixed without deleting the source.
- **Connections in use** on an Xtream account, with a clear message when it is already used on another device.
- **Dolby and DTS audio** decoded by the app on Fire TV (no more silent channels).
- **Google TV** home screen: recent channels and next episode in “Up next”.
- **Remote control**: customisable buttons (long press OK, colour, Menu, Info), Search button for **voice search**, and your channels, movies and series in Android TV search.
- **HDHomeRun tuners** found on the network and added as a source.
- **No more repeated passages** when the provider's server keeps cutting out, in live TV, paused live TV and with VLC.
- **Channel name read aloud** when you change channel (accessibility).
- **“Your year with MUVIXA”**: in December, your recap worked out on the device, as an image to share.
- **7-day Premium trial**, no card, no account.
- **Watch together**: the same film at the same time at two friends' homes, each with their own subscription (a 6-character code; pause and jumps followed by everyone).
- **My channel**: the films from My list and “Watch later” played back to back like a real channel, with a new line-up every week.
- **Ad-break zapping**: zap during the ads and MUVIXA takes you back to your channel after 4 minutes (as a thumbnail if your subscription allows 2 connections).
- **Tonight on TV**: around 5:30 pm, the evening shows on your favourite channels.
- **Reliability of each subscription** (freezes per hour, channels that start) and **sources chosen device by device**, also from muvixa.app; if a source degrades, MUVIXA warns you and switches the channel to a reliable source.
- **Watch together and My channel with series** (next episode played automatically), invite by a simple link.
- **Remote settings** on muvixa.app: a drawn remote to pick each button's action, and renaming of each TV or phone.
- **Storage cleaned automatically** every day (temporary files, old updates, compacted database), and a TV guide that copes with many sources.
- **Reorganised “More” screen** (one colour per tile, a “Send a report” tile) and a clearly visible guide cell.
- **Sports hub** (More › Sport): every match and race in the guide, live and over 36 h, filtered by sport, with your followed teams and a one-tap reminder.
- **Filters in one place**: one line says what is filtered (source, country, mode, bundles); one tap opens everything, with “Reset everything”.
- **Remote-friendly guide**: up/down stay at the same time, the grid no longer drifts sideways, the selection is clearly visible.
- **Back from a detail page**: every list stays where you were (movies, series, categories, live, favourites, search).
- **Much less storage**: compressed catalogues (4 to 6 times smaller), automatic clean-up, “Free up space” button.
- **Give feedback** from the app (More › About), with an email reply if you wish.
- **Real audio language** of movies and series on their page (a title filed as "MULTI" that is only in Spanish shows at once), with a filter to hide those without your language.
- **Emoji reactions** during "Watch together": they show for a few seconds on everyone's screen.
- **Languages and categories in 3 steps** (my language, extra, categories to hide, by country); hidden countries stay hidden when you add a source.
- **Recordings** to a USB drive even on boxes without a folder picker, and to a network share (NAS, Windows PC with a Microsoft account), password can be shown.
- **Frozen picture with sound** or undecoded picture: retried, then switched to VLC automatically.
- **Catch-up**: fast-forward no longer stops playback; "Catch up" and "Recent" Home rows can be hidden (also from the website).

## Installation

| Your device | File to download |
| --- | --- |
| Recent phone or tablet | `MUVIXA-x.y-arm64-v8a.apk` |
| Android TV (Xiaomi, TCL, Philips…), TV box (including operator boxes), TV stick, older device | `MUVIXA-x.y-armeabi-v7a.apk` |

> [!TIP]
> On a TV or a box, **always pick armeabi-v7a**: many boxes have a 64-bit processor but a 32-bit Android, and refuse the arm64 build. This build also runs on most phones.

### On a phone or tablet
1. Download the APK from the [Download](#download) section.
2. Open the file and allow installs from your browser if Android asks.

### On an Android TV
1. Install a downloader app from the TV's Play Store (for example *Downloader*), or copy the APK to a USB stick.
2. Open this link and launch the downloaded file: `https://github.com/Julhid/muvixa-releases/raw/main/apk/MUVIXA-4.20.1-armeabi-v7a.apk`
3. Allow installing unknown apps for that app when the TV asks.

### Updates
MUVIXA checks for new versions on its own and lets you know. The file opens in your browser; on a box without a browser, open the **Downloader** app and type `muvixa.app/maj`. The new version installs over the old one without losing your settings. Since 4.20, MUVIXA no longer installs updates itself, so Play Protect no longer blocks it.

Two channels to choose from (More › Updates):
- **Stable** (default): tested versions, recommended for everyday use.
- **Dev (preview)**: new features first, for testers. They may have bugs: please report them! Right now: 4.20.1, the same as the stable version (the next candidate will come later).

For the curious: **MUVIXA Test 4.21**, a preview of the next version as a separate app that installs next to MUVIXA without touching it ([4.21-dev.14](apk/dev/4.21-dev.14/README.md)).

Installed from the **Google Play Store**, MUVIXA is updated by Google: there is no channel choice (Google Play testers get some preview versions, not all of them). To see which version you have: More › About & support. For preview versions, use the APK from this page (uninstall the Play Store version first: sync keeps your sources and favourites).

## Getting started

Three screens on first launch:

1. **Language**: French content only (recommended) or every language.
2. **Subscription**: paste the link or the message from your provider as is. MUVIXA finds the server address, username and password. On a TV, you can type everything from your phone with the QR code.
3. **Devices** (optional): one code links your phone and your TV.

Supported formats: `get.php` and `player_api.php` links (Xtream Codes), **Stalker / MAG portals** (portal address + MAC address, "MAC portal" tab), M3U / M3U8 playlists (even compressed, even several hundred MB), M3U files on the device or a USB stick.

## Privacy

- Your IPTV credentials stay **on your device**.
- Syncing between devices is **encrypted on the device** (AES-256-GCM, key derived from your code). The server only receives an unreadable blob.
- The phone remote uses an end-to-end encrypted channel.
- No ads, no trackers, no account to create. Once a day, an anonymous signal sends the version, device type and model, language and operating measurements (startup and channel-switch times, memory, storage used, minutes watched, picture interruptions, crashes). No logins, no addresses, no watched titles.
- Diagnostic reports hide usernames and passwords. You send them yourself; after a crash, a frozen app or a black screen, an anonymous report may also be sent automatically (can be turned off in Settings › Diagnostics).
- Details: [privacy policy](https://muvixa.app/confidentialite?lang=en).

## FAQ

<details>
<summary><b>Live TV stutters or cuts out</b></summary>

Leave the live format on "Automatique" (source settings): within a few minutes MUVIXA learns the most stable format for your provider. If it persists, send the diagnostic report (Plus › Sources & réglages › Envoyer le rapport).
</details>

<details>
<summary><b>No sound on some channels on Fire TV</b></summary>

These channels often carry Dolby Digital Plus audio, which the Fire TV passes to the TV as is, and not every TV can play it. On the Fire TV: Settings › Display & Sounds › Audio › Surround Sound → “Stereo”. From 4.16, audio is decoded by the app on Fire TV (“Dolby and DTS audio” setting).
</details>

<details>
<summary><b>Find a source's address, username or password</b></summary>

On [muvixa.app](https://muvixa.app/go/github-site), My account › My devices' settings › My sources › Edit: the address and username are there; the password is never shown again (it is encrypted), leave the field empty to keep it. From 4.16: “Access” button on the source, in the app.
</details>

<details>
<summary><b>"Access refused by the provider" (HTTP 401 or 403)</b></summary>

The provider refuses playback: expired subscription, or the account is already in use on another device (another player, PC, box). Stop playback elsewhere and try again. The source Diagnostics (4.16) shows the connections in use.
</details>

<details>
<summary><b>"Too many simultaneous connections" (HTTP 509)</b></summary>

Your subscription only allows one device at a time. Stop playback on the other device or the Chromecast: MUVIXA retries on its own as soon as the provider frees the slot.
</details>

<details>
<summary><b>Some channels or movies are missing</b></summary>

By default, only French and multi-language content is shown. To see everything: Plus › Catégories › "Français de France uniquement".
</details>

<details>
<summary><b>I have several subscriptions: how do I switch between them?</b></summary>

At the top of Live TV, Movies and Series, the "Source" row lets you see everything together or a single subscription. The choice is per device: handy to keep one subscription per TV and avoid "session already open" errors.
</details>

<details>
<summary><b>A series has picture but no sound</b></summary>

Turn on More › Sources & settings › Playback › "Compatible sound for VLC", then restart the episode. If needed, try the other tracks in "Audio tracks". With Chromecast, the TV's receiver plays the video: some formats (MKV, AC3/DTS sound) won't play there, so install MUVIXA on the TV or box instead.
</details>

<details>
<summary><b>The app closed unexpectedly</b></summary>

On the next launch, a screen shows what went wrong. On a TV, scan the QR code with your phone (on the same Wi-Fi as the TV): the full report opens on the phone, with a button to copy or share it. Then paste it into an [issue](https://github.com/Julhid/muvixa-releases/issues/new/choose) or on the forum. The report never goes through the internet: the TV serves it directly on your home network, for 15 minutes.
</details>

<details>
<summary><b>My provider gave me a MAC address (Stalker portal)</b></summary>

In Sources, choose "MAC portal", then enter the portal address (often like `http://server:8080/c/`) and the MAC address from your provider. You can also paste their whole message into the portal field: MUVIXA finds both. These portals don't provide a TV guide: add an XMLTV address in the source settings if you have one.
</details>

<details>
<summary><b>Something doesn't work with a source</b></summary>

In Sources, press "Diagnostics" under the source: MUVIXA tests the connection, subscription, TV guide and three channels, and tells you whether the problem comes from the provider, the network or the app.
</details>

<details>
<summary><b>Server address blocked</b></summary>

If MUVIXA says the address "points to 127.0.0.1", a private DNS or an ad blocker is filtering it on your device. Turn it off while adding the source, or ask your provider for another address.
</details>

## Thanks

A big thank-you to the testers whose feedback shaped MUVIXA, release after release:

**cacou13** · **cmoi_joe** · **Enzo** · **jaja0131** · **LastofTheName** · **pataboat** · **pepere 02** · **rico** · **strato80** · **tootoon60** · **visiteur57** · **Zéphyr**

<sub>Testing MUVIXA too? [Report a problem or suggest an idea](https://github.com/Julhid/muvixa-releases/issues/new/choose).</sub>

## Support the project

MUVIXA has no ads. The **Free** plan (1 source, 1 profile, 1 device) stays free forever. **Premium** unlocks unlimited sources, up to 5 devices, sync, multiple profiles and beta versions: get it at [muvixa.app/tarifs](https://muvixa.app/go/github-tarifs-en), then enter the key in More › My plan. Members of the msieurlolo forum get lifetime Premium with the code posted on the forum.

You can also buy me a coffee to support development; it's entirely optional.

<a href="https://ko-fi.com/muvixa"><img src="https://img.shields.io/badge/Ko--fi-Buy%20me%20a%20coffee-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Buy me a coffee on Ko-fi"></a>

<sub>A donation supports the app's development, not any content: MUVIXA provides no channels.</sub>

**💜 Thanks to our supporters**: every coffee helps keep the servers, website and sync running. Supporters who agree are also listed in the app (More › About).

## Under the hood

- Kotlin, Jetpack Compose and Material 3: a single app for phone, tablet and Android TV (full remote-control navigation).
- Playback: AndroidX Media3 (ExoPlayer, HLS, FFmpeg extension) and LibVLC.
- Networking: OkHttp; images: Coil; Chromecast: Google Cast SDK.
- Android 7.0 (API 24) minimum, 64-bit and 32-bit ARM builds.

## What's in this repository

This repository is used to **publish** MUVIXA. The source code is not included.

| Item | Purpose |
| --- | --- |
| [`apk/`](apk) | APKs of the latest version |
| [`latest.json`](latest.json) | Manifest the app reads to offer updates |
| [`CHANGELOG.md`](CHANGELOG.md) | Version history (French) |

## Third-party services

- **Trakt** (optional watch tracking): MUVIXA uses Trakt but is not endorsed or certified by Trakt.
- **TMDB** (posters, details, trailers): this product uses the TMDB API but is not endorsed or certified by TMDB.

---

<div align="center">
<sub>© 2025-2026 Julien Hidalgo. All rights reserved. MUVIXA is not affiliated with any content provider, channel or platform.</sub>
</div>
