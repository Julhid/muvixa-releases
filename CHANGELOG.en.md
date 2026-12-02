# Changelog

Notable changes to MUVIXA, in English. Older versions are only described in the French [CHANGELOG.md](CHANGELOG.md).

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
