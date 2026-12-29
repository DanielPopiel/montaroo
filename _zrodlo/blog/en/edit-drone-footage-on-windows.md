---
title: How to edit drone footage on Windows (D-Log M, LUTs and a quick workflow)
seo_title: How to edit drone footage on Windows: D-Log M, LUTs, H.265 (2026)
desc: Grey D-Log M clips, H.265 files that will not play and hours of hovering shots. A simple Windows workflow for drone footage, from the SD card to a finished film.
kicker: Guide · Drone video
date: 2026-12-29
foto: dron-nad-droga
foto_alt: A drone shot of an empty desert road in the American Southwest
pair: montaz-nagran-z-drona-na-windows
---

A drone gives you the best shots of the whole trip. It also gives you the most annoying files: grey, washed-out clips, H.265 videos that Windows refuses to play, and long minutes of slow flying where only five seconds are worth keeping.

This guide is a practical Windows workflow for drone footage, written for people who fly on holiday, not for professional colourists. It covers the three problems almost everyone hits: **playback, colour and length**.

## Step 1: Copy the card, do not edit from it

Start by copying the whole SD card into one folder on your PC, for example `Trip 2026/Drone`. Do not edit straight from the card or from the drone over a cable: it is slow, and one unplugged cable can corrupt a project.

Keep the original file names. DJI file names and the recording time in each file are what lets any editor (and any automatic tool) put the drone clips in the right order next to phone footage.

If several people filmed the trip, put each device in its own subfolder. We described the full method in [how to combine videos from multiple phones](/blog/combine-videos-from-multiple-phones/).

## Step 2: Make Windows play H.265 (HEVC) files

Many DJI drones can record in H.265, also called HEVC. It gives smaller files at the same quality, but on Windows it often means a black preview, a missing thumbnail or an error in the Photos app.

The reason is a codec. Windows needs the **HEVC Video Extensions** from the Microsoft Store to decode H.265 in its own apps, and Microsoft sells it as a paid add-on ([Windows Central](https://www.windowscentral.com/microsoft-now-charging-hevc-video-extensions)). Some PCs have it preinstalled by the manufacturer. You have three options:

- install the HEVC extension from the Microsoft Store,
- use an editor that brings its own decoder (many paid editors and free players such as VLC do),
- or switch the drone to **H.264** for the next trip, if your model offers it. Files are bigger, but they open everywhere.

If your PC struggles even with playback, the problem may be 4K at high frame rates, not the codec. Most editors can create lighter proxy files for editing.

## Step 3: Decide what to do with D-Log M

D-Log M is a flat colour profile on newer DJI drones. It keeps more detail in the bright sky and dark shadows, but straight out of the drone it looks grey and dull. That is expected: it is meant to be corrected.

[[grafika dron]]

You have two simple ways to get the colour back:

- **Official DJI LUT.** DJI publishes free LUT files for its cameras on its [LUT download page](https://www.dji.com/lut). A LUT is a small file that turns the flat image back into natural colour. Almost every Windows editor that supports colour correction can load a `.cube` LUT: you add it to the clip, then fine-tune exposure and saturation.
- **Colour Recovery in DJI Fly.** The DJI Fly app has a Colour Recovery option in its editor that applies DJI's LUT to D-Log M footage in one tap; according to [DroneXL](https://dronexl.co/2025/10/30/dji-mini-5-pro-dlog-m-color-color-grading) it works with models such as the Air 3, Flip, Mavic 4 Pro and Mini 5 Pro. This is fine for a single clip for social media, less practical for a whole trip.

Our honest advice for holiday flying: **if you do not enjoy colour grading, record in the Normal profile.** You lose a little dynamic range, but every clip is ready to use, matches your phone footage better and works with any automatic editor. Keep D-Log M for the flights where you know you want to spend time on colour.

[[cta]]

## Step 4: Cut the hovering, keep the reveal

Drone clips are long. You take off, climb, look for the shot, fly the shot, then come back. Out of a three-minute clip, the good part is often the few seconds of the reveal: the moment the canyon opens up or the road appears below.

A few rules that work for travel films:

- **One drone shot per place.** Two at most. Viewers love the first aerial and get bored by the fourth.
- **Keep 4–8 seconds.** Enough to feel the movement, short enough to keep the pace.
- **Use the drone to open a chapter.** An aerial establishing shot followed by phone footage from the ground is the classic travel film structure.
- **Cut on movement.** Start the clip when the drone is already moving, not when it is still turning.

On our 10-day US trip, the drone footage was a small part of the **1,434 clips**, but it gave the film its structure: almost every new place in the roughly 12-minute film starts from the air.

[[foto kanion-z-gory|Grand Canyon from the drone: a typical opening shot for a new chapter of the trip]]

## Step 5: Put the drone clips in the same timeline as the phones

The drone is only one camera. The rest of the story is on your phones: people, food, the car, the jokes. The best travel films mix both in time order.

Two things to check before you do it:

- **Same clock.** The drone takes its time from the phone app it connects to, so it is usually correct. Action cameras and older cameras are the ones that drift. Check one clip from each device against your phone.
- **Same frame rate on the timeline.** If the drone recorded 4K at 60 fps for slow motion, set your project to 25 or 30 fps and let the editor slow the clip down, instead of mixing frame rates at random.

## Step 6: Export once, in the right format

For a family film watched on a TV or a laptop, 1080p or 4K in H.264 is the safest choice: it plays everywhere. For YouTube, upload the highest quality you have. For Reels and Shorts, export a separate vertical version and keep it short; we covered lengths in [how long should a travel video be](/blog/how-long-should-a-travel-video-be/).

## Where Montaroo fits

Montaroo is a Windows app that edits the trip for you, offline. You point it at the folder with all your devices, the drone included, and it orders everything by recording time, picks the best moments and builds a film with music. You can change any part afterwards.

It works best with footage that already looks good, so for drone clips we recommend the Normal profile, or a LUT applied before. Montaroo is in free beta on Windows from early 2027; after the beta it will be a one-time purchase, with no subscription.

## FAQ

### Why does my DJI drone footage look grey?

You probably recorded in D-Log M (or another log profile). It is a flat profile that keeps more detail for colour grading. Add DJI's official LUT for your drone, or record in the Normal profile if you do not want to grade.

### Why won't my drone videos play on Windows?

Usually because they are H.265 (HEVC) and Windows has no HEVC decoder installed. Install the HEVC Video Extensions from the Microsoft Store, use a player or editor with its own decoder, or record in H.264.

### Where do I get the official DJI LUT?

From DJI's own LUT download page at dji.com/lut. Pick the file for your drone model and load it as a `.cube` LUT in your editor.

### Should I record drone video in D-Log M or Normal for a holiday?

If you enjoy colour grading and want maximum detail, D-Log M. If you want clips that are ready to use and match your phone footage, Normal. For most holiday films, Normal is the faster choice.

### How long should a drone shot be in a travel video?

Usually 4–8 seconds. Long enough to feel the movement, short enough to keep the film moving. One or two aerial shots per place is plenty.
