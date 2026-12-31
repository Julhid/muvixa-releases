# Changelog

Notable changes to MUVIXA, in English. The French version is [CHANGELOG.md](CHANGELOG.md).

## MUVIXA Test 4.22.73 – 2026-12-31 (separate app)

- Live: when a source is slow or freezes, the same channel is prepared on another provider and takes over by itself; the "Slow source" banner is removed. A server refusal switches source at once. An address unreachable for 6 hours is tried after the others. Fix for the square around the player buttons. Includes 4.22.72.

## MUVIXA Test 4.22.72 – 2026-12-31 (separate app)

- Live with no picture: the same channel is looked up on another source after about 8 seconds instead of 16 to 41, with a "Slow source" banner. Fix for holding ▲ or ▼, which froze the app in long lists. A source received through sync follows the hidden countries and categories. Includes 4.22.71.

## MUVIXA Test 4.22.71 – 2026-12-29 (separate app)

- Sport screen on TV: "Use my phone" opens the QR code directly. Home: the background trailer waits until the remote is put down. Fast zapping: a source refused by the server is avoided for 10 minutes instead of 24 hours. A refreshed source keeps its rank, with no re-sort of the whole film library. More precise log for reports. Includes 4.22.70.

## MUVIXA Test 4.22.70 – 2026-12-29 (separate app)

- First launch: choice of the countries found in the list (new installs). Categories: Belgium, Switzerland, Quebec and the other countries one by one. Favourites import: CSV and PLS. Hiding a category or a source no longer restarts the sorting of the whole library. More precise log for reports. Includes 4.22.69.

## MUVIXA Test 4.22.69 – 2026-12-29 (separate app)

- My channels: up to six themed channels per profile, with a schedule, “Join in progress” or “From the start”. Tonight's match: four films, two semi-finals, one final. Film page: a notice when the device may not play it, with the suitable version from another source. Playback positions better protected (send to TV, portals, source change). Includes 4.22.68.

## MUVIXA Test 4.22.68 – 2026-12-29 (separate app)

- Sport Center controlled from the phone remote and My space (app side; the tab and the block come with the website). Import of favourites from another app (M3U, XSPF, Enigma2, Kodi, JSON, text). Free plan: “Use here instead”, reinstall recognised, help code. Premium licence: key kept after a refusal, “Reactivate my licence”. Trakt: resumes without loss after an interruption. Channels: a refresh that changes nothing no longer restarts the sorting. Includes 4.22.66; there was no 4.22.67.

## MUVIXA Test 4.22.66 – 2026-12-28 (separate app)

- Sport Center: competition pages (standings, scorers, results), team and match pages, Formula 1, pick-your-own multiview, Sport panel during playback, followed teams synced across devices. Sync: when a device and the account share no common state yet, favourites are united instead of replaced. Large libraries: a refresh that changes nothing no longer restarts the sorting of movies. Includes 4.22.65. Not yet tried on a device. Files: [apk/dev/4.22.66](apk/dev/4.22.66/README.md).

## MUVIXA Test 4.22.65 – 2026-12-28 (separate app)

- Startup: the home screen no longer waits 0.8 seconds for the other sources when they were late at the previous start (boxes with several large subscriptions); the gain shows from the second start. Upgrade tests from 4.20 added on our side. Includes 4.22.64. Not yet tried on a device. Files: [apk/dev/4.22.65](apk/dev/4.22.65/README.md).

## MUVIXA Test 4.22.64 – 2026-12-28 (separate app)

- Sport Center: a digest of the matches of the teams you follow, every morning or for the weekend, without scores (off by default, set it in Sport › My teams); a reminder now follows a match moved by less than 2 hours. Two display stalls found on a TV box: when the player opens, the screen no longer waits for a settings file while the disk is busy (3.1 s); VLC, which was prepared on the display thread the first time a channel used it (2.1 s), is now prepared ahead of time on devices with at least 1.5 GB. Not yet confirmed on a device. Files: [apk/dev/4.22.64](apk/dev/4.22.64/README.md).

## MUVIXA Test 4.22.63 – 2026-12-28 (separate app)

- Sport Center: matches and races from your TV guide, by day, sport and competition, with the channels of your own sources that announce them and how certain the match is. Followed teams recognised under several names, no-spoiler option, reminders 2, 5, 15 minutes or 1 hour ahead (one per match, exact time left). The previous Sport screen is still available in the settings. Includes 4.22.62. Not yet tried on a device. Files: [apk/dev/4.22.63](apk/dev/4.22.63/README.md).

## MUVIXA Test 4.22.62 – 2026-12-27 (separate app)

- Release focused on the player's error message. The "Can't play" message is now drawn inside the player screen and the remote is read directly: the selection no longer jumps back to "Try again" on every second of the countdown, Back always closes the message, CH+ and CH− change channel. A refused channel is no longer sent automatically to a portal that does not answer (set aside for two minutes), and the reason shown is the one of the channel you were watching. A playback-link request to a portal waits 20 seconds at most and is never duplicated. More complete freeze log. Not yet confirmed on a device. Files: [apk/dev/4.22.62](apk/dev/4.22.62/README.md).

## MUVIXA Test 4.22.61 – 2026-12-27 (separate app)

- Player memory: an emergency protection independent of the three 5-second readings. During the first 30 seconds of a playback, one reading per second; immediate stop if memory has been rising fast for three seconds and the device's free memory is about to run out (automated tests, 1 GB device: stopped at 248 MB after 4 s instead of 15 s). Never on a stable playback. Emoji in names are checked in small batches, outside startup and playback. Not yet tried on a device. Files: [apk/dev/4.22.61](apk/dev/4.22.61/README.md).

## MUVIXA Test 4.22.60 – 2026-12-27 (separate app)

- Review of 4.22.58 and 4.22.59: the player memory watch now acts only while memory is still rising (a stable playback, even a high one, is left alone); free memory sets an attempt aside only on devices with 2 GB or less; what was remembered as too heavy is re-evaluated when the VLC player or the device system changes. Small boxes: emoji in channel names are checked off the display thread (channel screen frozen for several seconds). Not yet tried on a device. Files: [apk/dev/4.22.60](apk/dev/4.22.60/README.md).

## MUVIXA Test 4.22.59 – 2026-12-27 (separate app)

- Picture too large for the device's decoders: before handing it to VLC, which decodes it without their help, MUVIXA checks what it knows. A kind of picture that has already run away on the device is remembered for 30 days and no longer attempted; without proof the attempt always takes place, under closer watch (automated tests: stopped at 535 MB instead of 3,040 MB on a 7.6 GB device). The user's path after a runaway is replayed on the player screen. Not yet tried on a device. Files: [apk/dev/4.22.59](apk/dev/4.22.59/README.md).

## MUVIXA Test 4.22.58 – 2026-12-27 (separate app)

- Memory: a version whose player memory runs away (very high definition decoded without the device's help) is no longer restarted in a loop; another quality is tried if there is one, otherwise a clear message. Threshold adapted to the device's free memory, database memory released when Android asks for memory, costly measurements spaced out under pressure. Automated tests: stopped at 535 MB instead of 1,480 MB and more. Not yet tried on a device. Files: [apk/dev/4.22.58](apk/dev/4.22.58/README.md).

## MUVIXA Test 4.22.57 – 2026-12-27 (separate app)

- Movies and series: the screen no longer freezes when the catalogue changes. The old and new lists were compared title by title, reading the whole database again; they are now compared without reading a single title (automated tests, 20,000 movies: 351 ms, then 0.03 ms). A slow connection when changing channel now logs its steps, with no server name. Not yet tried on a device. Files: [apk/dev/4.22.57](apk/dev/4.22.57/README.md).

## MUVIXA Test 4.22.56 – 2026-12-27 (separate app)

- A refusal from the provider is no longer requested twice when the channel is played with VLC: one request instead of two. A silent local connection is closed after 10 seconds. Not yet tried on a device. Files: [apk/dev/4.22.56](apk/dev/4.22.56/README.md).

## MUVIXA Test 4.22.55 – 2026-12-27 (separate app)

- Sound: where MUVIXA had switched for good to decoding the sound itself after a brief loss of the audio output, sound sent as is (Dolby to the TV or the amplifier) is tried again once, only if the device's log proves it. Not yet tried on a device. Files: [apk/dev/4.22.55](apk/dev/4.22.55/README.md).

## MUVIXA Test 4.22.54 – 2026-12-27 (separate app)

- Open files: the cause is found and capped. Every logo or poster kept in memory opened a file, with no limit on their number; above 600 open files, new images no longer open one.
- Reports: new "Resources" section (open files, connections, threads, memory, their evolution, the last operations before a rise), with no file or provider name.
- Sound without picture: the log records what the decoder did. Not yet tried on a device. Files: [apk/dev/4.22.54](apk/dev/4.22.54/README.md).

## MUVIXA Test 4.22.53 – 2026-12-26 (separate app)

- The app no longer closes the first time VLC starts while it has too many open files: VLC is loaded ahead of time, otherwise playback goes through ExoPlayer or a message is shown.
- Reports: number and kind of files the app keeps open, library names kept after a crash, a stopped built-in browser process no longer logged as an app closure. Not yet tried on a device. Files: [apk/dev/4.22.53](apk/dev/4.22.53/README.md).

## MUVIXA Test 4.22.52 – 2026-12-26 (separate app)

- Trakt: an account that has just been linked is no longer unlinked (a refusal arriving late could unlink it).
- Guide: the app no longer closes when several channels are matched to the guide in a row; the guide is read once at a time.
- Sound: a brief loss of the audio output (AC3, E-AC3 sent as is) no longer reopens the channel or switches for good to sound decoded by the app.
- Reports: an app put to sleep by Android is no longer logged as a frozen display. Not yet tried on a device. Files: [apk/dev/4.22.52](apk/dev/4.22.52/README.md).

## MUVIXA Test 4.22.51 – 2026-12-26 (separate app)

- More reliable remote settings: the device now answers the settings and commands sent from My account, and an outdated version of the settings is refused instead of overwriting the newer one. Not yet tried on a device. Files: [apk/dev/4.22.51](apk/dev/4.22.51/README.md).

## MUVIXA Test 4.22.50 – 2026-12-25 (separate app)

- Small boxes: the saved programmes of favourites, main national channels and recent channels are read as soon as the home screen is shown, without waiting for the catalogue to be sorted or for the provider. Player: on-screen clock during playback, to be turned on in More › Sources & settings › Playback (corner, size, opacity, 12 or 24 h, seconds, date, background, slight shift). Remote: the report notes the signal received for P+ and P−. None of this has run on a device yet. Files: [apk/dev/4.22.50](apk/dev/4.22.50/README.md).

## MUVIXA Test 4.22.49 – 2026-12-24 (separate app)

- Remote: CH+ now goes to the higher channel number and CH− to the lower one (the two keys were swapped), in the player and in the guide. Large portals: the movie and series import is kept category by category and resumes where it stopped, automatically at the next launch; a page the portal fails to return is no longer silently dropped; the import status is shown under the source's counters; a portal outage no longer makes channels disappear. None of this has run on a device yet. Files: [apk/dev/4.22.49](apk/dev/4.22.49/README.md).

## MUVIXA Test 4.22.48 – 2026-12-24 (separate app)

- Home: on large screens the Live, Movies and Series counters each fit on one line instead of three large, nearly empty tiles. Offline: "Delete" is now the first button in a download's dialog and is focused when it opens. Channel refused by the provider while the account reports a free connection: an old refusal no longer prevents a new attempt, no retry fires while you are switching channels, and MUVIXA moves to another source after a single short retry when one has the channel; no extra requests to the provider. Reports describe the refusal as observed. None of this has run on a device yet. Files: [apk/dev/4.22.48](apk/dev/4.22.48/README.md).

## MUVIXA Test 4.22.47 – 2026-12-23 (separate app)

- Small boxes (TVs in light mode): the VLC player is now created off the UI thread, with the previous channel muted and stopped first; tried on a Freebox Pop, no more slow on-screen opening, channel switching slightly slower (334 ms vs 281 ms median). Silent channel while the sound is being decoded: the audio track is re-selected, then the channel is reopened, at most three reopenings per hour. More detailed reports about the player and the sound. To be confirmed on devices, especially Fire TV Stick and Chromecast. Files: [apk/dev/4.22.47](apk/dev/4.22.47/README.md).

## MUVIXA Test 4.22.46 – 2026-12-23 (separate app)

- Trakt rebuilt: favourites, watchlist, personal lists, watched state, resume points and ratings now sync both ways (until now only the history was read, so a favourite added on Trakt never arrived). The account stays linked, the full history comes through including episodes, one account per profile. The first sync never removes anything; a removal coming from Trakt can be undone for 30 days. Actors and directors with photos, a person page, a filmography matched against your sources, search by name (Trakt account linked). Includes 4.22.45, which was never released on its own. To be confirmed with a real account and on a device. Files: [apk/dev/4.22.46](apk/dev/4.22.46/README.md).

## MUVIXA Test 4.22.44 – 2026-12-23 (separate app)

- Favourites and "watch later" are now merged title by title between up-to-date devices instead of one list replacing the other; a favourite removed on purpose no longer comes back, one you add again stays. The backup copy is purged only for a deliberate removal; damaged files set aside are kept 30 days, 20 MB at most. Technical reports are anonymised before any upload: no channel name, no provider address. To be confirmed on a device. Files: [apk/dev/4.22.44](apk/dev/4.22.44/README.md).

## MUVIXA Test 4.22.43 – 2026-12-23 (separate app)

- Sorting the lists after a refresh now gives way to playback: small batches, rests while something is playing, pauses while you change channels. "Remove all" in the Continue row sticks: a sync no longer overwrites a change made while it was in flight, and a title removed from history no longer comes back from another up-to-date device. The backup copy keeps nothing you removed. To be confirmed on a device. Files: [apk/dev/4.22.43](apk/dev/4.22.43/README.md).

## MUVIXA Test 4.22.42 – 2026-12-23 (separate app)

- A damaged data file (settings, sources, profiles, guide mappings) is no longer overwritten: it is set aside and the last valid version is read back. No more crash when storage refuses a save. VLC player: memory released properly. To be confirmed on a device. Files: [apk/dev/4.22.42](apk/dev/4.22.42/README.md).

## MUVIXA Test 4.22.41 – 2026-12-22 (separate app)

- Two internal measurements no longer hold the screen when playback starts (small boxes mostly). To be confirmed on a device. Files: [apk/dev/4.22.41](apk/dev/4.22.41/README.md).

## MUVIXA Test 4.22.40 – 2026-12-22 (separate app)

- Sound lost on live TV with VLC: the audio track is reselected after 12 seconds, then the channel is reopened if needed, once per ten minutes; richer report to find the cause. Memory sampling no longer holds the screen when playback starts. Home no longer stays at 24 Hz after a film; multiview keeps the home refresh rate. All still to be confirmed on a device. Files: [apk/dev/4.22.40](apk/dev/4.22.40/README.md).

## MUVIXA Test 4.22.39 – 2026-12-22 (separate app)

- Sound lost on live TV with VLC while the stream keeps coming: the channel is reopened after 20 seconds, as for a frozen picture. Files: [apk/dev/4.22.39](apk/dev/4.22.39/README.md).

## MUVIXA Test 4.22.38 – 2026-12-22 (separate app)

- New “High contrast” setting: brighter help texts, secondary texts and dividers across the app; off by default. Files: [apk/dev/4.22.38](apk/dev/4.22.38/README.md).

## MUVIXA Test 4.22.37 – 2026-12-22 (separate app)

- Crash when testing a source with rtsp:// or udp:// channels fixed; freeze when opening an episode fixed; recordings: NAS free space, non-HTTP channel refused clearly, progress logged in the report. Files: [apk/dev/4.22.37](apk/dev/4.22.37/README.md).

## MUVIXA Test 4.22.36 – 2026-12-21 (separate app)

- Provider refusals (HTTP 410, 450 to 499): no more pointless VLC attempt, next version at once; the message shows the code. Files: [apk/dev/4.22.36](apk/dev/4.22.36/README.md).

## MUVIXA Test 4.22.35 – 2026-12-21 (separate app)

- Memory reserved when a live channel opens cut from 2 MB to 128 KB (lighter zapping on small boxes); simulated 1,000-zap endurance test. Files: [apk/dev/4.22.35](apk/dev/4.22.35/README.md).

## MUVIXA Test 4.22.34 – 2026-12-21 (separate app)

- Diagnostic assistant after sending a report; richer reports (slowest zaps detailed, 90th percentile, CPU, background tasks). Files: [apk/dev/4.22.34](apk/dev/4.22.34/README.md).

## MUVIXA Test 4.22.33 – 2026-12-21 (separate app)

- NAS write test now matches a real recording, plain file names for old SMB1 servers; main screen and player no longer recreated when the display changes; “Remove all” in Continue; missing space shown in figures for downloads. Files: [apk/dev/4.22.33](apk/dev/4.22.33/README.md).

## MUVIXA Test 4.22.32 – 2026-12-21 (separate app)

- Server that only returns an error page during live TV: another attempt from the second time, instead of about ten seconds of frozen picture; the report no longer mistakes “Quit” or memory freed in the background for a crash. Files: [apk/dev/4.22.32](apk/dev/4.22.32/README.md).

## MUVIXA Test 4.22.31 – 2026-12-21 (separate app)

- No more black screen at each channel start with automatic frame rate; recordings scheduled by hand (channel, day, start, end); sources sortable A to Z; recordings to a network share already added, nothing to retype. Files: [apk/dev/4.22.31](apk/dev/4.22.31/README.md).

## MUVIXA Test 4.22.30 – 2026-12-21 (separate app)

- Saved catalogues read twice as fast at startup; smoother Home (missing history titles no longer looked up every time); warning before deleting a synced source, with “Hide here only”; player crashes better described in the report. Files: [apk/dev/4.22.30](apk/dev/4.22.30/README.md).

## MUVIXA Test 4.22.29 – 2026-12-21 (separate app)

- Turning the phone keeps the chosen category and search; Channels, Films, Series and TV guide filters in search; “Resume” can be removed and hidden on Home; the player's channel list no longer freezes on big catalogues; smart categories and channel versions faster at each refresh. Files: [apk/dev/4.22.29](apk/dev/4.22.29/README.md).

## MUVIXA Test 4.22.28 – 2026-12-21 (separate app)

- Audit: TV guide no longer freezes on big lists, lighter startup (logo shown at once on small boxes), channels the device can't decode no longer counted against the provider, DLNA limited to the home network, next video of a network share found by re-reading the folder. Files: [apk/dev/4.22.28](apk/dev/4.22.28/README.md).

## MUVIXA Test 4.22.27 – 2026-12-20 (separate app)

- Speed: home without waiting for a slow list, remembered stream address adapted to each provider, new player where the kept one is slower, next channel ready sooner, fewer freezes when the picture appears, films not re-sorted for a mere reorder, refresh keeps going after leaving Sources. Files: [apk/dev/4.22.27](apk/dev/4.22.27/README.md).

## MUVIXA Test 4.22.26 – 2026-12-20 (separate app)

- TV guide in My account on muvixa.app, “Watch” on the chosen TV (only that one opens the channel); channel found by its name if the TV doesn't have it under the same id. Files: [apk/dev/4.22.26](apk/dev/4.22.26/README.md).

## MUVIXA Test 4.22.25 – 2026-12-20 (separate app)

- DLNA media servers in network shares; 4K channel too heavy for the device: another quality right away; no picture with ExoPlayer: VLC reopens the channel differently after 10 s. Files: [apk/dev/4.22.25](apk/dev/4.22.25/README.md).

## MUVIXA Test 4.22.24 – 2026-12-20 (separate app)

- Old SMB1 servers only after consent; home screen choice (full or simple) at first launch; opens and crashes counted properly. Files: [apk/dev/4.22.24](apk/dev/4.22.24/README.md).

## MUVIXA Test 4.22.23 – 2026-12-20 (separate app)

- Live programme names shown right at startup, and for every channel on small boxes. Files: [apk/dev/4.22.23](apk/dev/4.22.23/README.md).

## MUVIXA Test 4.22.22 – 2026-12-19 (separate app)

- SMB shares on old boxes: connection accepted when the server doesn't support NTLMv2. Files: [apk/dev/4.22.22](apk/dev/4.22.22/README.md).

## MUVIXA Test 4.22.21 – 2026-12-19 (separate app)

- "Quit" honours "Confirm before quitting"; SMB shares on old servers via port 139; scrollable add-share window. Files: [apk/dev/4.22.21](apk/dev/4.22.21/README.md).

## MUVIXA Test 4.22.20 – 2026-12-19 (separate app)

- Profiles hidden by default on all devices, including new ones, with per-device exceptions. Files: [apk/dev/4.22.20](apk/dev/4.22.20/README.md).

## MUVIXA Test 4.22.19 – 2026-12-19 (separate app)

- Hidden profiles per device, also from your account on muvixa.app. Files: [apk/dev/4.22.19](apk/dev/4.22.19/README.md).

## MUVIXA Test 4.22.18 – 2026-12-19 (separate app)

- Hidden profiles: a code-protected profile can disappear from "Who's watching?"; "Enter a code" to open it. Files: [apk/dev/4.22.18](apk/dev/4.22.18/README.md).

## MUVIXA Test 4.22.17 – 2026-12-19 (separate app)

- NAS media library: "Fix the details" when a poster is wrong (long-press the poster, or a button on a series page). Files: [apk/dev/4.22.17](apk/dev/4.22.17/README.md).

## MUVIXA Test 4.22.16 – 2026-12-19 (separate app)

- MUVIXA Test offers its updates in the app again, as before. Files: [apk/dev/4.22.16](apk/dev/4.22.16/README.md).

## MUVIXA Test 4.22.15 – 2026-12-19 (separate app)

- No more Dev channel: new features are tried only in MUVIXA Test. Automatic problem reports stay on by default in MUVIXA Test (off by default in MUVIXA). Files: [apk/dev/4.22.15](apk/dev/4.22.15/README.md).

## MUVIXA Test 4.22.14 – 2026-12-19 (separate app)

- NAS media library: movies and series on a network share recognised from their names, with posters, synopses and seasons. Files: [apk/dev/4.22.14](apk/dev/4.22.14/README.md).

## MUVIXA Test 4.22.13 – 2026-12-18 (separate app)

- Network shares: when a video ends, the next one in the folder starts ("Auto-play next episode" setting). Files: [apk/dev/4.22.13](apk/dev/4.22.13/README.md).

## MUVIXA Test 4.22.12 – 2026-12-18 (separate app)

- Network shares: search for NAS, boxes and PCs at home; sync codes and MUVX keys: dash added after every 4 characters. Files: [apk/dev/4.22.12](apk/dev/4.22.12/README.md).

## MUVIXA Test 4.22.11 – 2026-12-18 (separate app)

- Leaving a video now returns to the folder (or details page) instead of Home; menu icon options moved to Appearance › Left menu. Files: [apk/dev/4.22.11](apk/dev/4.22.11/README.md).

## MUVIXA Test 4.22.10 – 2026-12-18 (separate app)

- Zapping: a broken channel shows a small banner instead of the big window, and CH+ / CH− keep changing channels. Files: [apk/dev/4.22.10](apk/dev/4.22.10/README.md).

## MUVIXA Test 4.22.9 – 2026-12-18 (separate app)

- Left menu (TV and tablet): Network shares and Favourites icons you can add in the settings, off by default. Files: [apk/dev/4.22.9](apk/dev/4.22.9/README.md).

## MUVIXA Test 4.22.8 – 2026-12-18 (separate app)

- FTP shares: the next video starts after a first one, without restarting MUVIXA (NAS connection released at once). Files: [apk/dev/4.22.8](apk/dev/4.22.8/README.md).

## MUVIXA Test 4.22.7 – 2026-12-18 (separate app)

- SMB shares: old NAS that only speak SMB1 accepted as a fallback, on the home network only, videos read by MUVIXA. Files: [apk/dev/4.22.7](apk/dev/4.22.7/README.md).

## MUVIXA Test 4.22.6 – 2026-12-18 (separate app)

- FTP shares: videos play again (none did in 4.22.4 and 4.22.5), file size read on old servers. Files: [apk/dev/4.22.6](apk/dev/4.22.6/README.md).

## MUVIXA Test 4.22.5 – 2026-12-18 (separate app)

- Guide: Live, New, Premiere and Rerun badges, episode title and genre, tidied titles (ᴸᶦᵛᵉ, "Live:", "Show - S02E05"), "Preview the guide" before saving it. Files: [apk/dev/4.22.5](apk/dev/4.22.5/README.md).

## MUVIXA Test 4.22.4 – 2026-12-18 (separate app)

- Network shares: "Add this folder to shares" from an open folder, which then opens directly (same server, same credentials). Files: [apk/dev/4.22.4](apk/dev/4.22.4/README.md).

## MUVIXA Test 4.22.3 – 2026-12-18 (separate app)

- FTP shares: videos whose folder or name has an accent now play (read by MUVIXA, then passed to the player), seeking works, credentials no longer in the player's address. Files: [apk/dev/4.22.3](apk/dev/4.22.3/README.md).

## MUVIXA Test 4.22.2 – 2026-12-18 (separate app)

- Locked profiles ask for their code whatever the way the app is opened, "Quit MUVIXA?" on touch devices ("Confirm before exiting" setting), foldable "My sources". Files: [apk/dev/4.22.2](apk/dev/4.22.2/README.md).

## MUVIXA Test 4.22.1 – 2026-12-18 (separate app)

- "Who's watching?" works with the remote, locked profiles ask for their code at every launch, hidden countries applied as soon as a source is added, a source hidden on the device also hides its movies and series. Files: [apk/dev/4.22.1](apk/dev/4.22.1/README.md).

## MUVIXA Test 4.22 – 2026-12-16 (separate app)

- 22 home screen widgets, Widgets screen (More › Widgets), channel restarted when the box wakes up, slightly faster opening. Includes all of 4.21. Files: [apk/dev/4.22](apk/dev/4.22/README.md).

## MUVIXA Test 4.21-dev.14 – 2026-12-16 (separate app)

- Connection not yet released by the provider: spaced automatic retries with a countdown (5 minutes at most), “Retry” limited to one attempt every 5 s. Files: [apk/dev/4.21-dev.14](apk/dev/4.21-dev.14/README.md).

## MUVIXA Test 4.21-dev.13 – 2026-12-16 (separate app)

- HLS live channels read as MPEG-TS (small boxes): back to HLS only on a real server refusal or 2 failures less than 10 minutes apart. Files: [apk/dev/4.21-dev.13](apk/dev/4.21-dev.13/README.md).

## MUVIXA Test 4.21-dev.12 – 2026-12-15 (separate app)

- Account refused by the provider: no more looping through the other qualities of the same source. Files: [apk/dev/4.21-dev.12](apk/dev/4.21-dev.12/README.md).

## MUVIXA Test 4.21-dev.11 – 2026-12-15 (separate app)

- Recordings to Google Drive and OneDrive (“Cloud recording” option); audio-description versions are no longer picked by default or as a fallback. Files: [apk/dev/4.21-dev.11](apk/dev/4.21-dev.11/README.md).

## MUVIXA Test 4.21-dev.10 – 2026-12-15 (separate app)

- Xtream HLS live channels played as MPEG-TS by VLC: no more app closures on some servers (back to HLS if the server refuses MPEG-TS). Files: [apk/dev/4.21-dev.10](apk/dev/4.21-dev.10/README.md).

## MUVIXA Test 4.21-dev.9 – 2026-12-15 (separate app)

- Memory guard refined: back to MPEG-TS only after 2 HLS restarts, memory compared on the same channel, recurrence reported separately. Files: [apk/dev/4.21-dev.9](apk/dev/4.21-dev.9/README.md).

## MUVIXA Test 4.21-dev.8 – 2026-12-15 (separate app)

- Memory logged after a restart; two restarts within an hour on HLS: back to MPEG-TS for that source. Files: [apk/dev/4.21-dev.8](apk/dev/4.21-dev.8/README.md).

## MUVIXA Test 4.21-dev.7 – 2026-12-15 (separate app)

- VLC player memory watched: channel restarted instead of the app closing after a long playback (R-CRU6J). Files: [apk/dev/4.21-dev.7](apk/dev/4.21-dev.7/README.md).

## MUVIXA Test 4.21-dev.6 – 2026-12-15 (separate app)

- At equal quality, the channel version that starts fastest comes first. Files: [apk/dev/4.21-dev.6](apk/dev/4.21-dev.6/README.md).

## MUVIXA Test 4.21-dev.5 – 2026-12-15 (separate app)

- New icon (Android TV banner included), each version's start time taken into account, fix to per-version measures. Files: [apk/dev/4.21-dev.5](apk/dev/4.21-dev.5/README.md).

## MUVIXA Test 4.21-dev.4 – 2026-12-15 (separate app)

- Each channel's offered version now takes its measured reliability on the device into account; free guide added in one tap from the diagnostics; new start screen. Files: [apk/dev/4.21-dev.4](apk/dev/4.21-dev.4/README.md).

## MUVIXA Test 4.21-dev.3 – 2026-12-15 (separate app)

- TV guide grid up to 7 days, every channel in the guide on small boxes (listings stored on the device). Files: [apk/dev/4.21-dev.3](apk/dev/4.21-dev.3/README.md).

## MUVIXA Test 4.21-dev.2 – 2026-12-15 (separate app)

- 7-day guide (stored on the device beyond 36 h), free guides by country (open-epg.com) as a complement, “Where to record” chosen from My account. Files: [apk/dev/4.21-dev.2](apk/dev/4.21-dev.2/README.md).

## 4.20.9 – 2026-12-23

- Trakt: the account no longer unlinks by itself (the token was renewed on every call), and watched episodes reach the history again, in full. Sign-in now uses Trakt's new address, ahead of the old one being retired on 1 February 2027. Favourites and lists sync comes with 4.22
- The app no longer freezes when opening an episode on some boxes (the series was looked up while the screen waited)
- Refresh rate: the channel's rate is kept between channels and on the home screen, instead of going back to 60 Hz every time the player closes
- Frozen picture with the VLC player: the watchdog keeps working after 2 GB received on the same channel
- Includes 4.20.8, which was never released on its own

## 4.20.7 – 2026-12-19

- Network shares: when a video ends, the next one in the folder starts on its own ("Auto-play next episode" setting)

## 4.20.6 – 2026-12-18

- Zapping: an unavailable channel shows a small banner instead of the big window, and CH+ / CH− keep changing channels (also from the "Playback failed" window)
- Leaving a video returns to the folder or details page instead of Home, even when Android recreated the screen during playback

## 4.20.5 – 2026-12-18

- FTP network shares: leaving a video now releases the NAS connection at once; the next video no longer fails with "server unreachable" (error 421) until the app is restarted, and a busy NAS is retried a few times

## 4.20.4 – 2026-12-18

- Long playback with VLC: memory is watched, and the player is restarted before Android closes the app for lack of memory (small boxes like the Freebox Pop, after 30 to 80 minutes of live TV); a source that overuses it switches to the lighter MPEG-TS format
- FTP network shares: videos are read by MUVIXA and then passed to the player, so folders and files with accents play, and the NAS login is no longer in the player's address

## 4.20.3 – 2026-12-18

- Profiles: a profile protected by a code asks for it at every launch, even when MUVIXA starts with the box, resumes the last channel, opens from a notification or "Who's watching?" is turned off
- Phone and tablet: on Home, the Back key asks "Quit MUVIXA?" instead of closing the app at once ("Confirm before exiting" setting, on by default)
- Google Play version: Premium features say Premium is available on the website, without a link

## 4.20.2 – 2026-12-18

- Profiles: the "Who's watching?" screen works with the remote (some TVs needed a mouse)
- Profiles: a profile protected by a code asks for it at every launch, even if it was already the current profile
- Hidden countries: they stay hidden in a newly added source, without waiting for its first refresh

## 4.20.1 – 2026-12-14

- Live: a channel whose server keeps sending the same pictures in a loop is dropped after 20 s and reopened
- Live: a subscription that repeatedly refuses with "too many connections" is left alone for 5, then 15 minutes
- Both fixes were in 4.17-rc15 to rc18 on the Dev channel; they are back in the stable version

## 4.20 – 2026-12-14

- **Faster zapping** and **far fewer live freezes**: playback adapts then gets back close to live, a server that keeps cutting out is avoided, switch to another source
- **Frozen picture or black screen** recovered on their own, including with VLC
- **Audio out of sync** fixed on channel change and adjustable in the Audio menu
- **Small boxes** (Freebox Pop, Fire TV): no more hangs during playback; very large lists faster
- **Provider refusals** reported right away; a blocked or expired subscription is never used as a fallback
- Full device handled cleanly, offline downloads resumed after a cut, "Off" subtitles respected
- **Updates**: MUVIXA lets you know, your browser or Downloader (`muvixa.app/maj`) downloads it — no more Play Protect blocking
- Same version as on Google Play

## MUVIXA Test 4.21-dev.1 – 2026-12-14 (separate app)

- First 4.21 preview: frozen VLC picture recovered, refused subscription no longer used as a fallback. Files: [apk/dev/4.21-dev.1](apk/dev/4.21-dev.1/README.md).

## 4.16 – 2026-12-11

- **Sports hub**: every match and race in the guide, live and over 36 h, filtered by sport, one-tap reminders
- **Redesigned guide** for the remote: up and down keep the same time, the selected cell is clearly visible, titles always readable
- **Watch together**: the same film at the same time at a friend's (6-character code or link), with emoji reactions
- **My channel**: your movies and series played back to back like a real channel
- **Modes**: Sport, national TV, News, Kids, Music, Movies or Series only, per profile
- **Languages and categories in 3 steps**: my language, extra, categories to hide; one Filters bar with "Reset everything"
- **Real audio language** of movies and series on their page, with a filter to hide those without your language
- **Ad-break zapping**, **Tonight on TV**, reliability of each subscription and switch to a source that works
- **Built-in demo** to try without a subscription, **Give feedback** from the app
- **Far less storage** on the device, no more repeated bits in live TV, fewer freezes
- Recordings to a USB drive or network share, even on boxes without a folder picker
- Dolby and DTS audio decoded by the app on Fire TV, remappable remote buttons, HDHomeRun tuners

## 4.17-rc18 – 2026-12-14 (Dev channel — stable release candidate)

- Live TV: frozen picture with VLC is detected (channel reopened automatically); a subscription refused by the provider (“Banned”…) is no longer used as a backup. Files: [apk/dev/4.17-rc18](apk/dev/4.17-rc18/README.md).

## 4.17-rc17 – 2026-12-14 (Dev channel — stable release candidate)

- Recording to a NAS works again (recordings no longer started since rc13). Files: [apk/dev/4.17-rc17](apk/dev/4.17-rc17/README.md).

## 4.17-rc16 – 2026-12-14 (Dev channel — stable release candidate)

- Stable VLC live TV again: the setting added on 14/12 to resync sound faster (rc13 to rc15) made VLC drop sound and pictures at the slightest network hiccup; it is removed. Files: [apk/dev/4.17-rc16](apk/dev/4.17-rc16/README.md).

## 4.17-rc15 – 2026-12-14 (Dev channel — stable release candidate)

- Sturdier live TV: a channel whose server keeps resending the same pictures (Gulli) reconnects by itself; a provider that keeps refusing is left alone for 5 then 15 minutes. Files: [apk/dev/4.17-rc15](apk/dev/4.17-rc15/README.md).

## 4.17-rc14 – 2026-12-14 (Dev channel — stable release candidate)

- VLC audio fixed on boxes such as the Freebox Pop: no more lost or out-of-sync sound when MUVIXA decodes the audio. Files: [apk/dev/4.17-rc14](apk/dev/4.17-rc14/README.md).

## 4.17-rc13 – 2026-12-14 (Dev channel — stable release candidate)

- Freebox Pop and small boxes: no more frozen screen during playback, sound back in sync after a channel change (VLC), adjustable audio delay in the Audio menu.
- Full device: recordings stop cleanly, downloads no longer retry in a loop; much more complete reports. Files: [apk/dev/4.17-rc13](apk/dev/4.17-rc13/README.md).

## 4.17-rc12 – 2026-12-13 (Dev channel — stable release candidate)

- Fewer frozen pictures on Fire TV and Freebox Pop: when another channel already froze on the box this week, MUVIXA reacts in 4 s and switches straight to VLC.
- Faster start with very large lists. Files: [apk/dev/4.17-rc12](apk/dev/4.17-rc12/README.md).

## 4.17-rc11 – 2026-12-13 (Dev channel — stable release candidate)

- Channel switching: a provider refusal (HTTP 401, 403, 407) is reported right away, without 6 more tries (up to 21 s of waiting before).
- Boxes without a file picker: no more closing when exporting a backup.
- Favourites kept when a category is excluded from My space. Files: [apk/dev/4.17-rc11](apk/dev/4.17-rc11/README.md).

## 4.17-rc10 – 2026-12-13 (Dev channel — stable release candidate)

- Updates: MUVIXA no longer installs them itself, so Google Play Protect stops blocking it. The button opens the file in the browser; on a box without a browser, type muvixa.app/maj in the Downloader app.
- No more frozen app with very large lists (Categories screen, sorting categories by country).
- Live TV: a "too many connections" refusal (HTTP 407) now sets the source aside for 1 minute only. Files: [apk/dev/4.17-rc10](apk/dev/4.17-rc10/README.md).

## 4.17-rc9 – 2026-12-12 (Dev channel — stable release candidate)

- Live TV: no more back-and-forth between two sources (a freeze every 5 to 9 s when the replacement source could not play the channel).
- Live TV: switches to HLS when the server keeps cutting the stream; otherwise 8 s of picture buffer for the whole source. Files: [apk/dev/4.17-rc9](apk/dev/4.17-rc9/README.md).

## 4.17-rc8 – 2026-12-12 (Dev channel — stable release candidate)

- Subtitles set to "Off" are respected: no more translation forced by the stream on every episode.
- Quit really closes MUVIXA (services stopped, no more background restart). Files: [apk/dev/4.17-rc8](apk/dev/4.17-rc8/README.md).

## 4.17-rc7 – 2026-12-11 (Dev channel — stable release candidate)

- Live TV: a source whose server keeps cutting out is avoided for 24 h, channels open elsewhere right away.
- Offline: Pause, Resume and the bin reachable with the remote; long press OK to delete.
- Storage: files left after a download offered for cleanup, old poster cache removed.
- Stronger parental control, trailers and local servers secured. Files: [apk/dev/4.17-rc7](apk/dev/4.17-rc7/README.md).

## 4.17-rc6 – 2026-12-11 (Dev channel — stable release candidate)

- Live TV: when a source's server keeps cutting out (repeated freezes), MUVIXA switches by itself to the same channel on another source.
- No more back-and-forth between two versions of a channel after freezes.
- Interrupted offline downloads resume by themselves where they stopped.
- Big poster arrows: the selection stays on them; « About » shows Google Play or website version. Files: [apk/dev/4.17-rc6](apk/dev/4.17-rc6/README.md).

## 4.17-rc5 – 2026-12-11 (Dev channel — stable release candidate, not on Google Play)

- Much faster startup with lots of movies and series: sorting them (up to 76 s on a phone with 486,000 titles) is no longer redone at restart when nothing changed. Files: [apk/dev/4.17-rc5](apk/dev/4.17-rc5/README.md).

## 4.17-rc4 – 2026-12-11 (Dev channel — stable release candidate, not on Google Play)

- Large Stalker portals: no more frozen app while refreshing (channel list read as a stream).
- VLC player: no more stuck screen when leaving a channel whose server stopped answering. Files: [apk/dev/4.17-rc4](apk/dev/4.17-rc4/README.md).

## 4.17-rc3 – 2026-12-11 (Dev channel — stable release candidate, not on Google Play)

- Dev versions installed by hand update again, even without the "Dev channel" switch: if yours got stuck (for example on 4.17-dev.1), install this version once by hand.
- Stalker portals on small boxes: no more out-of-memory when adding the portal. Files: [apk/dev/4.17-rc3](apk/dev/4.17-rc3/README.md).

## 4.17-rc2 – 2026-12-10 (Dev channel — stable release candidate, not on Google Play)

- Updates work again on Fire TV and Android 9 boxes ("update file unreadable"): install this version once by hand.
- Scrollable update window; hidden countries stay hidden after adding a source; no more crash on a progress bar without a duration. Files: [apk/dev/4.17-rc2](apk/dev/4.17-rc2/README.md).

## 4.17-rc1 – 2026-12-10 (Dev channel — stable release candidate, not on Google Play)

- First release candidate of 4.17 (audit: no blockers), to try on your devices before the stable release.
- Fixes the app freezing when opening a channel or touching a favourite while the catalogue is loading (with many sources). Files: [apk/dev/4.17-rc1](apk/dev/4.17-rc1/README.md).

## 4.17-dev.23 – 2026-12-09 (Dev channel, testing — not on Google Play)

- Single fix (dev.22 audit), to be audited before any RC1. Anonymous statistics: only your explicit choice (switch, or command from the customer area) turns them on or off; changing any other setting, even from an old copy, can no longer re-enable or disable them. Files: [apk/dev/4.17-dev.23](apk/dev/4.17-dev.23/README.md).

## 4.17-dev.22 – 2026-12-09 (Dev channel, testing — not on Google Play)

- Stabilisation (dev.21 audit), to be audited again before any RC1. Anonymous statistics: your latest saved choice always wins, even if settings were lost; turning them off no longer depends on any other operation in progress.
- Replacing a subscription: categories hidden or pinned during the operation, dropped pending favourites and profile changes are always respected; undo only reverts what the replacement did.
- Settings: always saved in their latest version. Files: [apk/dev/4.17-dev.22](apk/dev/4.17-dev.22/README.md).

## 4.17-dev.21 – 2026-12-09 (Dev channel, testing — not on Google Play)

- Final stabilisation (dev.20 audit), to be audited again before any RC1. Anonymous statistics: a failed purge is redone before any new measurement, even after the app is killed; the screen always matches exactly what is collected.
- Replacing a subscription: every change (watched, history, pending favourites, hidden or pinned categories, positions…) waits for the operation to finish; none is lost or wrongly undone.
- Measurements: a pending signal from a previous version is sent with its original date and is still recognised as a duplicate. Files: [apk/dev/4.17-dev.21](apk/dev/4.17-dev.21/README.md).

## 4.17-dev.20 – 2026-12-09 (Dev channel, testing — not on Google Play)

- Stabilisation only (dev.19 audit). Anonymous statistics: every choice is numbered and the latest always wins, even after the app is killed; the screen says when turning them on or off is really saved.
- Replacing a subscription: renaming, moving a channel, resuming playback or shifting the guide during the operation no longer loses anything; a failed save puts everything back.
- Measurements: a signal that is too old or dated in the future (clock changed) is never sent; the server also checks its date. Files: [apk/dev/4.17-dev.20](apk/dev/4.17-dev.20/README.md).

## 4.17-dev.19 – 2026-12-09 (Dev channel, testing — not on Google Play)

- Stabilisation only (dev.18 audit). Anonymous statistics: turning them off always wins, even mid-send or followed by the app being closed; the screen says whether it is saved.
- Replacing a subscription: its changes and their origin are saved together; no save happening at the same time can split them.
- Measurements: an abandoned signal stays abandoned, even after a restart or a clock change. Files: [apk/dev/4.17-dev.19](apk/dev/4.17-dev.19/README.md).

## 4.17-dev.18 – 2026-12-09 (Dev channel, testing — not on Google Play)

- Stabilisation only (dev.17 audit). Anonymous statistics: nothing is measured at start-up until the saved choice is read; turning them off no longer makes the screen wait; several successive turn-offs no longer interfere.
- Replacing a subscription: after an interruption, data whose origin is not certain is always kept.
- Measurements and playback: an abandoned signal never goes out, even after a restart; ExoPlayer and VLC sound and picture watchers no longer act on a finished playback. Files: [apk/dev/4.17-dev.18](apk/dev/4.17-dev.18/README.md).

## 4.17-dev.17 – 2026-12-09 (Dev channel, testing — not on Google Play)

- Stabilisation only (dev.16 audit). Anonymous statistics: the signal and automatic measurements follow the same consent, checked up to the last moment; a failed wipe blocks every send until it is retried.
- Replacing a subscription: changes made during the operation (another device, a saved position) are never overwritten; an app cut off at any moment gets everything back at the next start.
- Playback: every ExoPlayer and VLC callback first checks it belongs to the current playback; a network or provider outage is never taken for the end of an episode. Files: [apk/dev/4.17-dev.17](apk/dev/4.17-dev.17/README.md).

## 4.17-dev.16 – 2026-12-09 (Dev channel, testing — not on Google Play)

- Stabilisation only (dev.15 audit). Anonymous statistics: turning them off and straight back on can no longer mix anything up; a measurement is never sent twice or counted twice after midnight.
- Undoing a subscription change: a position, name or guide changed since is never overwritten; an app closed in the middle of a replacement gets everything back at the next start.
- Playback: errors and ends from a previous playback are recognised by the engine itself; no false end of episode on Wi-Fi without Internet or during a provider outage. Files: [apk/dev/4.17-dev.16](apk/dev/4.17-dev.16/README.md).

## 4.17-dev.15 – 2026-12-09 (Dev channel, testing — not on Google Play)

- Stabilisation only (dev.14 audit). Anonymous statistics turned off: nothing that was waiting to be sent will go out, even after turning them back on; measurements kept intact after a sudden shutdown, never counted twice.
- Replacing a subscription: a movie or channel present in both subscriptions keeps its positions, names, guides and orders; undoing gives back the exact original values.
- Playback: the end of an episode is accepted only after two close errors at the same spot, not during a network outage; retries and events from a previous playback are ignored. Files: [apk/dev/4.17-dev.15](apk/dev/4.17-dev.15/README.md).

## 4.17-dev.14 – 2026-12-09 (Dev channel, testing — not on Google Play)

- Measurements: an unconfirmed send is kept and sent again unchanged (never counted twice); with anonymous statistics off, nothing is collected.
- Automatic measurements: each batch keeps its original version and is removed only after the server confirms it.
- End of video accepted only in the last 20 seconds; a replaced engine can no longer trigger an error or the next episode. Files: [apk/dev/4.17-dev.14](apk/dev/4.17-dev.14/README.md).

## 4.17-dev.13 – 2026-12-09 (Dev channel, testing — not on Google Play)

- Measurements visible right away: a new version is counted at first launch, measurements sent every 15 min on test versions; “Send measurements now” button.
- Automatic measurements in confirmed batches (nothing lost or counted twice); replacement journal read from its backup copy.
- Undoing a replacement: M3U list downloaded again and categories restored (tested). Files: [apk/dev/4.17-dev.13](apk/dev/4.17-dev.13/README.md).

## 4.17-dev.12 – 2026-12-09 (Dev channel, testing — not on Google Play)

- Stabilisation: subscription replacement (verified saves, re-import when undoing), Chromecast (transfers closed, bounded memory), numbering and zapping following the “One entry per channel” setting.
- Series: a cut at the very end is retried, “Automatic next episode” respected; updates verified (signature, published SHA-256).
- Anonymous statistics can be turned off, each measurement sent once. Files: [apk/dev/4.17-dev.12](apk/dev/4.17-dev.12/README.md).

## 4.17-dev.11 – 2026-12-08 (Dev channel, testing — not on Google Play)

- Update: shorter window with buttons always visible; a damaged download is fetched again instead of being offered in a loop.
- More reliable next episode (list reloaded, badly reported end of file handled); performance measurements sent automatically, with no identifier.
- Engine and sound: nothing is learned after a network failure, manual choice kept; even volume and night mode apply immediately. Files: [apk/dev/4.17-dev.11](apk/dev/4.17-dev.11/README.md).

## 4.17-dev.10 – 2026-12-08 (Dev channel, testing — not on Google Play)

- Chromecast live: no more replayed passages (the phone sticks to the same provider server); relay bounded and closed cleanly.
- Next/previous channel stays in the original list, even on a fallback version; one entry and one number per channel (HD, FHD, 4K, SD merged).
- Subscription replacement saved before it is reported complete. Separate Test build provided. Files: [apk/dev/4.17-dev.10](apk/dev/4.17-dev.10/README.md).

## 4.17-dev.9 – 2026-12-08 (Dev channel, testing — not on Google Play)

- Faster channel switching: a provider refusal or a network drop no longer moves all live TV to VLC; learned switches are reset once, then last 7 days at most.
- New Volume setting: “Even volume” across channels and ads, or “Night mode”; synced across your devices. Files: [apk/dev/4.17-dev.9](apk/dev/4.17-dev.9/README.md).

## 4.17-dev.8 – 2026-12-08 (Dev channel, testing — not on Google Play)

- Chromecast: the channel goes through the phone, in the format the Chromecast accepts; refusals explained.
- No more echo of the previous channel's sound when switching; correct multiview counter.
- Lighter app (3.1 MB less on 64-bit). Files: [apk/dev/4.17-dev.8](apk/dev/4.17-dev.8/README.md).

## 4.17-dev.7 – 2026-12-08 (Dev channel, testing — not on Google Play)

- Subscription replacement: more complete undo (categories, favourites in both subscriptions), retried if it fails.
- My space: a cancelled order no longer comes back, a retry no longer overwrites recent changes, reliable expiry.
- Adding a source keeps going off-screen; "HTTP 407" refusals explained; selective import suggested on small devices. Files: [apk/dev/4.17-dev.7](apk/dev/4.17-dev.7/README.md).

## 4.17-dev.6 – 2026-12-08 (Dev channel, testing — not on Google Play)

- Remote control: the selection no longer jumps to the left menu or to the top of the screen by itself; it returns to the item you left.
- Programme guide: the grid stays put while you browse, and the selection stays on its channel when the guide reloads.
- TV: new "Receive videos even when closed" option for "On the TV". Files: [apk/dev/4.17-dev.6](apk/dev/4.17-dev.6/README.md).

## 4.17-dev.5 – 2026-12-08 (Dev channel, testing — not on Google Play)

- The forum licence key is no longer accepted as a sync code.
- Single-connection accounts: automatic retry when the provider has not yet released the previous connection.
- Storage: cleanup also finds forgotten files; "Forget adjustments" resets the counters. Files: [apk/dev/4.17-dev.5](apk/dev/4.17-dev.5/README.md).

## 4.17-dev.4 – 2026-12-08 (Dev channel, testing — not on Google Play)

- My space: number of channels, movies or series next to each category.
- Home banner when less than 300 MB is left on the device.
- 24/7 channels without a guide: the name of what is showing is displayed. Files: [apk/dev/4.17-dev.4](apk/dev/4.17-dev.4/README.md).

## 4.17-dev.3 – 2026-12-07 (Dev channel, testing — not on Google Play)

- If ExoPlayer freezes the picture on several channels of a device, live TV now opens with VLC straight away on that device (Automatic engine).
- Fire TV: no more closing on "Choose a file" or "Restore" (no file picker). Files: [apk/dev/4.17-dev.3](apk/dev/4.17-dev.3/README.md).

## 4.17-dev.2 – 2026-12-07 (Dev channel, testing — not on Google Play)

- **Categories from My space**: choose which categories to import for several sources with thousands of categories, shared fairly; a source that is too large is flagged instead of disappearing.
- A change made on the device is no longer overwritten by an older request from the site; a request waits for a refresh or playback to end, then applies.
- "Applied" only shows after a check on the device; requests are kept 7 days and can be cancelled.
- Separate Test build ("MUVIXA Test") that installs next to MUVIXA. Files: [apk/dev/4.17-dev.2](apk/dev/4.17-dev.2/README.md).

## 4.17-dev.1 – 2026-12-07 (Dev channel, testing — not on Google Play)

- Provider backup addresses, selective import (countries, languages, categories), favourites kept when changing provider, subscription health, merged TV guides, undoable subscription replacement assistant, 4.17 test report.

## 4.15.1 – 2026-12-05

- **Fix**: no more crash on Android 15 and later when Android stops a long-running background task (refresh, download, recording).
- **MAC portals**: the diagnostic log records the portal's exact answer for live TV, and the source test explains why a channel doesn't start.

## 4.15 – 2026-12-05

- **Remote settings**: every device setting can be changed from muvixa.app; "Remote settings" button (phone: opens the page with the code; TV: QR code to scan).
- **Sync**: a new device picks up country, languages and duplicates from the last device used; lists never opened on a new device no longer erase other devices' hidden categories and favourites; MAC portals keep their original ID. A source deleted then added again no longer disappears.
- **MAC portals**: more reliable live TV (new link on each try, HLS detected, direct address as fallback).
- **Storage screen**: space used by type, clear posters; poster cache sized to the device.
- **Continue watching**: long press "Remove"; follows the series in progress.
- **Customer area**: source changes sent from the website (name, password, TV guide, live format).
- Official Media3 audio decoder (AC3, E-AC3, DTS…), same formats. Warning for http:// sources.
- Anonymous automatic problem reports (can be turned off) and performance measurements.
- **Fixes**: no more crash when quickly returning to the player with background audio (Freebox Pop); no more crash when a refresh fails immediately; malformed HTTP 302 M3U redirects followed. Thanks to the forum testers!

## 4.02 – 2026-12-02

- About: a "💜 Thanks to our supporters" card listing the supporters who agreed to be named. Thanks, rico!
- Customer area: each device shows how many channels, movies and series it displays; a warning appears when devices don't have the same content settings (Only my language, countries, duplicates), with a button to align them.

## 4.01 – 2026-12-02

- Secure DNS (Sources & settings): Automatic (device DNS, with Cloudflare as a backup), Cloudflare, Google or Quad9, for lists, the guide and ExoPlayer playback; a button opens Android's "Private DNS" for VLC. Thanks, mimijoe.
- Home: "Resume here at 42 min" for a movie or episode started on another device in the last 3 days.
- Report: a "Diagnosis" line at the top (list never updated, refresh that keeps restarting, wrong clock, servers not found, repeated stuttering, crashes, expiring subscription…).

## 4.00 – 2026-12-02

- Diagnosis: in the report code window, the buttons are stacked (Copy the code, then Send and Close); on phones, "Send" was cut off and "Close" was hidden.

## 3.99 – 2026-12-02

- Customer area: each device has its own entry in the sync, so "My devices" no longer loses a device when two sync at the same time (thanks, cacou13). "A device is missing?" help and an "Add a source" link on the settings page.
- Report: a device clock that is off (wrong date or time, which skews the guide and catch-up) is flagged.

## 3.98 – 2026-12-02

- Diagnosis: after "Send the report to MUVIXA", the R-XXXXX code shows in large type in a window (Copy the code, Send…) and stays visible under the button. It used to appear at the top of the page, out of view.

## 3.97 – 2026-12-02

- Player: the Format button also works with the VLC engine (often used for movies and series): Fit, Fill (the picture fills the screen, edges are cropped) and Stretch, as with ExoPlayer. Thanks, cacou13.

## 3.96 – 2026-12-02

- Sources: the list refresh now finishes even if you leave MUVIXA right after opening it (it used to start over at every launch). A discreet notification shows during the update.
- Report: the result of each refresh (duration, number of channels, movies and series, or the error), why the app last closed (Android 11+), and "app in the background" told apart from a real memory shortage.

## 3.95 – 2026-12-02

- 🎄 Christmas look until 6 January: Santa hat on the icon and TV banner, snow on the home screen, festive splash screen, and a "Christmas special" row (Christmas movies and series from your provider). Can be turned off: Sources & settings › Christmas decorations.
- Phone remote: on TV, a 📱 button next to every text field; text typed on the phone goes into it, even without opening the TV keyboard.
- Recordings: delete the box's recordings from your phone.

## 3.94 – 2026-12-02

- Phone remote: now goes through muvixa.app; new **Keyboard** tab (typed text goes into the field selected on the TV, Enter confirms) plus arrows, OK, back and menu.
- Updates (More › Updates): install **automatically**, **on exit** or **manually** (requested by str35m).
- Recordings: the box's recordings can be watched on the phone, at home (On my other devices).
- My list: **Share my list** (code or muvixa.app/l/… link) and **Import a list**; only names are shared.

## 3.93 – 2026-12-02

- More menu: the "Updates" tile opens a window with the channel (Stable / Dev), the check and the install.
- Settings: the duplicate "Updates" section is removed.
- A failed check (network, server) is reported instead of showing "You have the latest version".

## 3.92 – 2026-12-02

- Customer area: the TV guide and programme search also show when none of your favourites is a live channel (French DTT channels first, then the first displayed channels that have a guide).

## 3.91 – 2026-12-02

- **Record from the customer area**: the guide sent to the website now includes French DTT channels as well as favourites, so there is always a guide to search. The log shows what was sent (useful if the guide stays empty).

## 3.90 – 2026-12-02

- **Fix**: with many channels, favourites could be missing from the list sent to the customer area, and the "Record a programme" guide stayed empty. Favourites, DTT channels and the app's categories are now always sent.
- **Reminder for every airing**: from a programme's details, or from the customer area search, an alert at the start of each episode of a series (without recording it).

## 3.89 – 2026-12-02

- **Every airing**: in a programme's details (guide), "Every airing" schedules each new airing found in the guide. Also from the customer area, with search ("Columbo", "Koh-Lanta"…). Followed series are listed in More › Recordings.
- **Recording conflicts**: an alert when two recordings overlap on the same subscription (often only one connection is allowed). Also shown in the customer area.
- **Recording finished**: a "Columbo has been recorded" notification, on the recording device and on your other devices (the phone, when the box is recording).
- **Customer area**: search for a programme in the guide of all your favourite channels.

## 3.88 – 2026-12-02

- **Remote recordings**: on muvixa.app, the list of each device's recordings (scheduled, in progress, finished), to cancel or delete in one click.
- **Remote reminders**: 🔔 from the favourites guide on the website, the device alerts you when the programme starts.
- **GitHub**: presentation updated with all the new features (customer area, simplified mode, content language, text size…).

## 3.87 – 2026-12-02

- **Record from the customer area**: on muvixa.app, My account › My devices' settings › Record a programme. Pick the box, a favourite channel and the programme in the guide: the box schedules it at its next sync, even when you're not home.
- **Announcements**: important messages (maintenance, new features) show as a banner on the home screen and close with one gesture.

## 3.86 – 2026-12-02

- **Profiles from the customer area**: first name, avatar or photo, kid profile (allowed hours, minutes per day). The profile PIN is asked for if it has one.
- **Anonymous counter**: once a day, the app reports its version, the device type and model and its language, to count active devices. No identifier, nothing about what you watch. Details in the privacy policy.

## 3.85 – 2026-12-02

- **Simple big-screen mode** (Sources & settings › Appearance): the home screen only shows favourite channels (or free-to-air TV) in very large tiles, with the time and two big buttons. No movies or series. Ideal for older people.
- **Content language** (More › Categories): "Only my language" now works for English, Spanish, German, Italian, Portuguese, Dutch and Polish, not just French. The language follows the app's, or can be chosen separately.
- **Movies and series per source**: in a source's card, "Load movies" and "Load series" can be turned off. Much lighter on small boxes.
- **Broken source**: when a source has stopped answering for 3 days (while the others answer), a banner says so on the home screen.
- Fix: two subscriptions expiring at the same time could crash the home screen.

## 3.84 – 2026-12-02

- **Text size**: Sources & settings › Appearance, from Small to Very large, for the whole app (TV guide included). Also adjustable from the customer area. Thanks, yaoun, for the idea.
- **Send the report to MUVIXA**: one click, no copy-paste, even on TV. The app shows a code (R-XXXXX) to give on the forum or to support. The report still hides your credentials.

## 3.83 – 2026-12-01

- **Live channels from the customer area**: free-to-air TV (in channel-number order), the app's themes and bundles appear at the top of the categories, before the provider's.
- **Hide duplicates** can also be set from the customer area, device by device.

## 3.82 – 2026-12-01

- **App language**: the change applies straight away, without restarting the app, and you return to Sources & settings. On some phones (Android 17), the restart closed the app without reopening it.

## 3.81 – 2026-12-01

- **App language**: changing language no longer closes the app (Android 16 and 17). It restarts by itself in the new language.
- **Countries loaded from the customer area**: on muvixa.app, My account › My devices' settings, tick the countries and languages to load in addition to French (United Kingdom, Spain…), device by device. Fewer channels loaded means a lighter app on small boxes.
- **Live channels from the customer area**: favourites, order (drag and drop), names and hidden channels, for each profile. The list of loaded channels is sent encrypted, separately, only when it changes.

## 3.80 – 2026-12-01

- **Categories from the customer area**: on muvixa.app, My account › My devices' settings › Categories. Hide or pin live, movie and series categories for each profile, or all at once by country and language (e.g. the whole United Kingdom). The change follows the profile on all your devices.
- The category list is sent encrypted with your sync code, only when it changes: our server can't read it.

## 3.79 – 2026-12-01

- **Remote settings**: on muvixa.app, My account › My devices' settings. Video engine, channel quality, buffer, languages, subtitles and habits can be set from a computer or a phone, for one device or all at once. Each device applies them the next time it opens; they can still be changed in the app.
- **Device name**: in Sources & settings › Sync, give each device a name ("Living-room box"…) to recognise it in your customer area.

## 3.78 – 2026-12-01

- **Catch-up**: a progress bar covers the whole programme, even when the provider doesn't give its length. Move along it with your finger or with ◀ ▶ (faster and faster when held). The forward/back buttons also jump further when pressed several times in a row (10 s, 30 s, 1 min, 2 min).
- **Sync at startup**: it now waits for loading to finish. Before, on boxes, the licence was reactivated and every source re-imported at each launch (slow, and a lot of memory used).
- **Plan**: a device switched to Premium releases the subscriptions it was holding under the free plan, so another device can use them.
- **M3U lists**: movies and series recognised even without a file extension (type given by the list, VOD category, title with a year or S01E01).
- **VPN**: the indicator no longer says "VPN on" when the VPN is off (NordVPN left a connection on standby).
- **Categories**: in "Provider categories", the crossed-out eye hides a category (e.g. UK channels, movies or series); a "Manage categories" button sets everything by country and language.

## 3.77 – 2026-12-01

- **Stalker portals (MAC codes)**: like playback since 3.74, multiview, recordings and downloads now present themselves as a MAG box. Some servers refused them.

## 3.76 – 2026-12-01

- **Android 16**: MUVIXA now targets Android 16, as Google Play requires for every new version.
- **Player**: the Back button (remote, gesture or on-screen button) goes through Android's official back system. It always closes the open panel first, then the small window, then the player.

## 3.75 – 2026-12-01

- **My MUVIXA account**: in About, a link opens your area on muvixa.app (licence, linked devices, invoices). On TV, a QR code to scan with your phone.

## 3.74 – 2026-12-01

- **Stalker portals (MAC codes)**: playback now uses a MAG box identity, as for logging in to the portal. Many stream servers refused channels without it ("Playback impossible", and "none of the 3 tested channels start" in the diagnosis).

## 3.73 – 2026-12-01

- **Trakt in production**: MUVIXA is no longer limited to 16 Trakt accounts. Accounts linked with the previous version must be linked once more (Sources & settings › Trakt).
- **Sync**: the text now explains that your sources are synced too, encrypted with your code.
- **About**: Trakt credit added.

## 3.72 – 2026-12-01

- **Favourites with the remote**: long-press a channel › "Add to favourites" (or "Remove from favourites"), without aiming at the little heart.
- **Search**: a "Clear" button empties recent searches.
- **Stalker portals**: optional advanced settings to enter the serial number (SN), Device ID and Device ID 2 given by some providers.
- **Picture format**: the chosen format (Fit, Fill, Stretch) is kept from one channel or episode to the next, including with the VLC player, which lost it when the video changed.

## 3.71 – 2026-12-01

- Sync: your code is never sent any more, only its fingerprint. The code is the encryption key for your sources: our servers can no longer read them, even in theory.
- A source renamed from your customer area on muvixa.app takes its new name on all your devices at the next sync.

## 3.70 – 2026-12-01

- VLC engine updated (3.6.5): compatible with recent phones and TVs that use 16 KB memory pages (a Google requirement).
- Exchanges with MUVIXA services (licences, sync, updates, details) only use HTTPS; your IPTV sources over HTTP are of course still accepted.

## 3.69 – 2026-12-01

- Sync: a source added from the customer area on muvixa.app (or from another device) is never lost, even if this device changed its sources in the meantime.

## 3.68 – 2026-12-01

- Home, Movies, Series: the posters at the top can be scrolled by hand, by swiping, with the ‹ › arrows on the remote or by touching the little dots. Automatic scrolling then resumes from the chosen poster.

## 3.67 – 2026-12-01

- Live TV: long-press a channel › "Rename" or "Hide this channel" (all its SD, HD and 4K versions together). Hidden or renamed channels are listed in More › Categories, with "Show" and "Original name".
- Recordings: new "Network share (NAS)" option (SMB 2 and 3) with address, user and password, tested before being saved. The password stays encrypted on the device. If the NAS doesn't answer, the recording is still made on the device.
- Recordings on the NAS can be played back in MUVIXA (with VLC) and copied or deleted like the others.

## 3.66 – 2026-12-01

- Live TV: long-press a channel › "Move in the list" to move it up or down, or to the very top / bottom. Works in every category and in favourites, with the remote or by touch.
- The chosen order is followed when zapping and synced with your other devices; "Original order" puts it back as before.

## 3.65 – 2026-12-01

- End of episode: the current episode is no longer cut before the end. The "Next episode" card shows during the credits, and the next episode starts at the real end (or straight away if you press Play).
- Player: Previous episode and Next episode buttons next to the 10 s buttons.
- Diagnostic report: state of the sources and the licence noted at each launch.

## 3.64 – 2026-12-01

- Sources received through sync are imported one by one and never while you watch (on a small box, the import froze the picture).
- Refreshing a source runs at low priority: playback stays smooth if you start a channel in the meantime.

## 3.63 – 2026-11-30

- On TV and boxes, the new version is offered as soon as the app opens (it only came after the guide had loaded).
- TMDB credit updated in About.

## 3.62 – 2026-11-30

- Movie and series details, HD posters and trailers available to everyone, without a personal TMDB key (provided by MUVIXA; a personal key is still used first).

## 3.61 – 2026-11-30

- **Playback impossible**: the message can be used with the remote, with **Retry** selected by default (Back closes it).
- **Sync**: when several sources arrive from another device, the TV guide is loaded only once at the end, instead of once per source (much lighter on boxes such as the Freebox Pop).

## 3.60 – 2026-11-30

- **Profiles**: a deleted profile no longer comes back after a restart or through sync between devices (the deletion is now passed on to the other devices).

## 3.59 – 2026-11-30

- **Trakt**: in Sources & settings › Trakt, link your account with a code (QR code to trakt.tv). What you watch to the end, or mark as watched, is sent to Trakt; your Trakt history shows the "watched" badge on movies and episodes already seen elsewhere.
- **Smoother catch-up**: .ts catch-up streams play with the same settings as live TV (no more frozen picture and sound on some streams). If catch-up still stutters with ExoPlayer, MUVIXA switches to VLC by itself, at the same point.

## 3.58 – 2026-11-30

- **Remote**: when opening a tile in More (Sources & settings, My list…) or going back, the selection lands straight in the screen, no need for the right arrow any more.
- **Synced licence**: with the same sync code, your Premium key or the msieurlolo forum code activates by itself on your other devices (encrypted, never readable by the server). Works even from a device still on the free plan.
- **New version**: a window announces it when the app opens (only once per version).
- Forum code: can be replaced from the site's administration if it leaks.

## 3.57 – 2026-11-30

- **More visible updates**: when a version is available, it shows at the very top of More and the remote lands straight on "Install". New **Updates** tile to check at any time ("you have the latest version").
- **Error window** (after a crash): it can now be used with the remote (Send the report, Close).
- On TV, the "Quit" tile in More is removed: the Quit button stays in the side menu.
- Trakt: integration ready, turned on in a coming version.

## 3.56 – 2026-11-30

- **More menu** redesigned for TV: regular three-column grid, tiles of the same height, more readable text.
- **Remote**: OK or the right arrow on the More tab puts the selection straight on your profile (and on "Watch" for Home, Movies and Series).
- **Trailers**: "Trailer" button on details pages and in the carousel, played in the app (no YouTube app needed), and a muted trailer behind the featured poster (adjustable in Sources & settings › TMDB). TMDB key needed.
- **Check the TMDB key**: new button in Sources & settings.
- **VPN**: "VPN on / off" indicator at the top of More.
- **App shortcut**: in More, pick an app (your VPN, for example) to open it without leaving MUVIXA; long-press to change it.
- **Deleting a source**: no more "Close or wait" freeze with many sources.

## 3.55 – 2026-11-30

- "Premium feature" window with a **See the plans** button when a feature isn't included in the free plan (new source, profiles, sync, Dev channel).
- **My plan**: the free plan shows its limits (1 source · 1 profile · 1 device).
- Premium sales are open on [muvixa.app/tarifs](https://muvixa.app/go/github-tarifs). msieurlolo forum members: lifetime Premium with the code posted on the forum.

## 3.54 – 2026-11-30

- More menu reorganised.
- Free plan: one subscription on a single device (once sales open).
- Stalker portals more tolerant, clearer errors.

## 3.53 – 2026-11-30

- Premium benefits applied (sources, profiles, sync, Dev channel) as soon as sales open.

## 3.52 – 2026-11-30

- Shared code for the msieurlolo forum members' lifetime licence.

## 3.51 – 2026-11-30

- "My plan" screen linked to muvixa.app (licence keys, devices, msieurlolo lifetime licence).

## 3.50 – 2026-11-30

- Fix for a memory crash on some TVs (Mi TV).
- Keyboard: only opens with OK on the remote.
- TV menu: the selection goes straight into the chosen screen.
- Diagnostic report retrievable on the phone with a QR code.
- New Android TV banner.
- Lifetime licence for msieurlolo forum members.

## 3.49 – 2026-11-30

- Stalker / MAG portals (portal address + MAC address).
- Stable or Dev (preview) update channel.
- Password-encrypted backup.
- Diagnosis per source.
- Less memory used during playback on low-end TVs.

## 3.48 – 2026-11-30

- Several large M3U lists fit on low-end TVs (much less memory used).
- ⏪ Catch-up section in the guide, and restart of the current programme from the beginning.
- Warning when casting an MKV to a Chromecast.

## 3.47 – 2026-11-30

- 24-hour catch-up from the TV guide, for channels that offer it.

## 3.46 – 2026-11-30

- Keyboard with the remote: opens with OK only, no more automatic opening.
- Import of large M3U files and links (100 MB and more).
- Clearer error messages when adding an M3U link.

## 3.45 – 2026-11-27

- Fix: when the provider numbers several episodes the same way (Kaamelott, compilations…), the next episode always restarted the same one. MUVIXA now follows the real order of the list, and skips a "next" that points to the same file.

## 3.44 – 2026-11-27

- Animated start screen in the banner's colours: the logo bounces, "Your TV. Your content. Your rules.", then the device icons light up one after another while loading. It never makes loading longer.
- Next episode: it no longer starts before the end of the episode. The "Next episode" card appears during the last seconds (at most 8% of the episode, handy for short episodes) and the next episode starts at the real end. The early switch only happens for a series whose credits you already skipped with "Play", and with the stream's real length.
- Credits learned by previous versions (sometimes wrong) are reset.

## 3.43 – 2026-11-27

- Unified logo: the header, the TV side menu, the start screen and the introduction now show the real MUVIXA logo, identical to the app icon.

## 3.42 – 2026-11-27

- Remote: an episode's menu (OK held) opens on release and stays open (it used to close straight away).
- Remote: the "About & support" and "Statistics" pages scroll with the arrows.
- Thanks: Enzo joins the list of testers.
- GitHub page: features, FAQ and screenshots updated.

## 3.41 – 2026-11-26

- New "About & support" screen (More tab): version, supporting the project on Ko-fi (QR code on TV), thanks to the testers, libraries used.
- Episodes with the remote: holding OK opens a small menu (watched / unwatched, download the episode). On phones, a long press still marks watched / unwatched directly.
- Smoother fast-forward on the progress bar when held: one step every 0.4 s, from 10 s up to 2 min at most.

## 3.40 – 2026-11-26

- Progress bar with the remote: ◀ ▶ skip faster and faster (10 s, 30 s, 1 min, 2 min, 5 min) when held or pressed several times. The target position shows, and playback jumps there on release.
- Next episode: a small discreet card in the corner, offered later (45 s before the end by default) so the end of the episode is no longer cut.
- Long-press OK on the remote: marks an episode watched / unwatched (and picture-in-picture of a channel works too). The download icon no longer takes the focus.

## 3.39 – 2026-11-26

- Series: episodes already watched have a green ✓ badge. Long-press an episode to mark it watched or unwatched. Follows the profile on synced devices.
- A series' card offers the first episode not yet watched.
- History: new "Clear channel history" button (the channels also disappear from "Recent" on the home screen).
- Fix: a finished movie or episode could reappear in "Continue" after a sync.

## 3.38 – 2026-11-26

- History: in Sources & settings, two buttons "Clear film history" and "Clear series history". Titles in progress also disappear from "Continue" on the home screen, and don't come back with sync.

## 3.37 – 2026-11-26

- Channel quality: in Sources & settings › Playback, choose Automatic, 4K, Full HD, HD, SD or HEVC. Free-to-air TV and all channels available in several versions follow this choice (HD or SD for ADSL).
- Compatible sound for VLC: new option for boxes where a movie or series has picture but no sound.
- Stream info (VLC): each audio track is detailed (name, format, channels), and the current track is marked.

## 3.36 – 2026-11-26

- Country choice: under "Source", a "Country" row (All · 🇫🇷 France · 🇪🇸 Spain…) in Live TV, Movies and Series. It only appears when there are several countries. France always comes first.
- Country names translated into the 8 languages.

## 3.35 – 2026-11-26

- Profiles: the name can be edited (pencil next to "My profile").
- "Quit MUVIXA" button on phones too, at the bottom of the More tab.
- Categories: "Show all" also shows all languages when the "French from France" filter is on (before, nothing changed).
- Xtream accounts added from the web remote: format chosen automatically, as in the app.
- Last untranslated texts (profile PINs, voice search, playback notification…).

## 3.34 – 2026-11-26

- Photo avatar: in Profiles, tap 📷 to pick a photo from your gallery. It is cropped, made lighter, and follows your profile on your synced devices (TV included).

## 3.33 – 2026-11-26

- Countries and languages besides French: in More › Categories, tapping a country (Spain, Italy…) adds it to French, channels, movies and series included. Before, it stayed empty when "French from France only" was on.
- Subscription validity shown in colour in Sources & settings: end date and days left (green, orange under 30 days, red under 7 days).
- Fix: with the interface in Spanish, German, Italian, Portuguese, Dutch or Polish, an active Xtream account could be refused when added.
- Fix: "access denied" and "too many connections" errors recognised whatever the language.

## 3.32 – 2026-11-26

- Remote: the first-launch introduction finally responds to the arrows (the hidden menu underneath kept the focus). The first choice is selected by default.
- Input fields: up and down leave them, and the active field is outlined (you no longer get stuck in them on boxes).
- Several providers: choice of source (All, or a single one) at the top of Live TV, Movies and Series.
- Quit button in the menu, on TV and boxes.
- Adding links from a computer: the remote keyboard's address shows next to the QR code.
- Faster TV guide: sources read at the same time, dates read much faster, useless channels ignored.
- Download page: on TV and boxes, always the armeabi-v7a version.

## 3.31 – 2026-11-26

- Interface available in Spanish, German, Italian, Portuguese, Dutch and Polish (as well as French and English). The language follows the device's, adjustable in Sources & settings.
- Days and months shown in the chosen language (TV guide, statistics, reminders).
- Widget translated into the 8 languages.

## 3.30 – 2026-11-26

### Added
- "Watch later": a button on movie and series details, a row on the home screen and in Movies/Series, removed automatically once watched; synced between devices.
- "Because you watched…" rows for each profile.
- Phone home-screen widget: resume playback and 4 favourite channels.

## 3.29 – 2026-11-26

### Added
- Automatic live quality: switches to a lighter version of the same channel when it stutters, kept for 30 minutes.
- Search in the TV guide: programmes on now and over the next 7 days, with a reminder or recording.
- Phone player: swipe horizontally to skip forward or back, or to change channel on live TV.

## 3.28 – 2026-11-26

### Changed
- "Skip intro" shown for only 12 seconds at the start of the episode.
- Next episode offered as soon as the end credits start, even when the video doesn't give its length; starts automatically after 10 s.
- Start of the end credits learned for each series when you move on to the next episode.

## 3.27 – 2026-11-26

### Added
- English interface: follows the device language, adjustable in Sources & settings (Langue · Language).
- In English, the whole catalogue is shown by default at first launch.

## 3.26 – 2026-11-26

### Added
- Offline: download movies, episodes or whole seasons, and watch without a connection (More › Offline).
- Interrupted downloads resume; automatic pause during online playback so as not to use the subscription's connection.

## 3.25 – 2026-11-26

### Changed
- Movies and series stored on the device (SQLite database) instead of in memory: lists read page by page, search, sorting and categories computed by the database. Memory no longer depends on the size of the subscriptions.
- First launch: sorting runs in the background, shown by a badge.

## 3.24 – 2026-11-26

### Added
- On TV, updates download automatically in the background (never during playback), then install in one click.
- Android TV home screen: "MUVIXA · Free-to-air TV" and "MUVIXA · Now showing" rows, besides favourites and "Continue watching".

## 3.23 – 2026-11-26

### Fixed
- 3.22 closed as soon as it opened: a title-sorting rule was refused by Android.

### Added
- Guided introduction at first launch: language, subscription, linked devices.
- Remote: typing 1 to 26 opens the free-to-air channel with that number, with a preview of the name while typing.
- On TV, after a crash, the report shows as a QR code to scan with the phone.

## 3.22 – 2026-11-26

### Added
- Movies and series like a streaming service: scrolling poster, tiles per platform, Box office, New and genre rows.
- Live TV laid out like a set-top box: free-to-air TV first with the official numbering, then themes, operators' bundles and platforms.
- A single version per channel (the best quality, the others as backup) and a single card per movie or series, with automatic switch to another source.
- Length of movies and episodes, end time during playback.
- Add a source by simply pasting the provider's link or message.
- AC3, E-AC3 and DTS sound decoded directly (FFmpeg).

### Changed
- French from France only by default (adjustable): much less memory used.
- The provider's original categories kept separately.

### Fixed
- Crashes on TVs with several large subscriptions (out of memory).
- Clear message when an address is blocked by a private DNS or an ad blocker.

## 3.21 – 2026-11-25

### Added
- Automatic live format: MUVIXA measures smoothness and keeps the best of MPEG-TS and HLS, source by source.

## 3.20 – 2026-11-25

### Changed
- Automatic switch to HLS removed, as it caused "too many connections" refusals on single-connection subscriptions.
- More detailed diagnosis of how the server splits live TV.

## 3.19 – 2026-11-25

### Fixed
- Chromecast: sound is back on live TV; playback on the phone is really stopped while casting, then resumes at the same point.
- HTTP 509 error: waits for the provider to release the connection instead of retrying in a loop.

## 3.18 – 2026-11-25

### Fixed
- Chromecast: first fix for missing sound on live TV.

## 3.17 – 2026-11-25

### Changed
- A live segment sent again unchanged is no longer downloaded again.
- The "the stream is stuttering" message now shows only once per session.

## 3.16 – 2026-11-25

### Fixed
- Live TV without repeated passages when the server sends a segment already seen (realigned on the stream clock).

## 3.15 – 2026-11-25

### Fixed
- Live TV: continuous reopening when the server cuts the connection about every 20 seconds.

### Changed
- Automatic channel check turned off by default.
- Shorter diagnostic report, most recent events first.

## 3.14 – 2026-11-25

### Fixed
- Automatic reconnection when the provider cuts the stream, resuming at the same point for a movie or episode.

## 3.13 – 2026-11-25

### Fixed
- Next episode after resuming from "Continue".
- Catalogues about 25% lighter in memory.

### Added
- Crash details shown at the next launch, and safe mode after several crashes.

## 3.12 – 2026-11-25

### Added
- Adaptive buffer, remembered for each channel.

### Changed
- About 4 times faster opening with large catalogues.

## 3.11 – 2026-11-25

### Added
- "Who's watching?" at launch, "On TV", viewing statistics, recordings to a USB stick or drive.

### Fixed
- Freezes every 10 seconds and closures during updates, small screen jumps.

## 3.10 – 2026-11-25

### Added
- Automatic next episode, seasons played in a row, "Skip intro".
- Suggestions of the same genre at the end of a movie.
- Picture-in-picture of a second channel, live preview, resume from one device to another, "Still watching?".

### Fixed
- Chromecast button crash, duplicate sources after sync.

## 3.9 – 2026-11-25

### Added
- Phone remote rebuilt (real time, stays connected).
- Set-top-box style channel list and information banner during playback.
- Google Assistant, series tracking, screen time for kid profiles.

## 3.8 – 2026-11-25

### Added
- Channel list during playback, phone remote, 30-second time-shift, recordings, sport alerts, PIN and avatar per profile.
- Broken channels detected and hidden.

## 3.7 – 2026-11-25

### Added
- Smart categories (New, Box office, top rated, 4K, platforms, genres), a single "Adult" category, pinned categories.
- Fixed channel numbers, live pause, automatic start with the TV.

## 3.6 – 2026-11-25

### Fixed
- Closable "Playback impossible" message, full TV navigation, guide aligned with the time, many layout touch-ups.

## 3.5 – 2026-11-25

### Fixed
- Out-of-memory crashes with large catalogues, duplicate sources, smoother scrolling.

## 3.4 – 2026-11-24

### Added
- Adult content adjustable per profile, category selection by country and language, duplicates hidden.
