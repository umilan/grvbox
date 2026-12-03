---
title: Overview
summary: What LP grid is, how it sits inside keytones, the main parts.
sources: [src/lpgrid/, tools/build-host.py, raw/git-history-v3.15.md]
updated: v3.28
---

# Overview

LP grid is a **groovebox played on a Novation Launchpad** (PRO 2015 10×10, Mini MK3 9×9) or on the
screen: 8 tracks, each with a sound (synth preset, drum kit, or audio loop), effects, clips and a step
editor, played through five sections — FX, SND, CLIPS, KEYS, MIX. Formerly "Button Grid" / "groovebox".

The site (`index.html`) is **keytones** — a note-detection app — with LP grid inside its LP view
(`lpgrid.html` in an iframe). Keytones' view switch moves between its piano bars and LP grid; its
detected notes light LP grid's keyboards (one-octave ones by note name); its keys play LP grid's tracks. See [Keytones](keytones.md).

## Main parts
- **Sound**: presets (BASS, SYNTH, PADS, REAL, HITS, FX tabs; 32 each), 32 drum kits, 32 loop slots (5
  built-in MP3 loops), per-sound sliders, 7 effects per track (DELAY, REVERB, DRIVE, FILTER, CHORUS, TREM, CRUSH).
- **Sequencing**: 8 clip slots per track (4 shown), scenes, step editor (up to 64 steps, zoomed out past 32),
  live recording with automation. See [Recording](recording.md).
- **Controllers**: Launchpad in Programmer mode (LEDs mirror the screen), MIDI in/out per track, MIDI clock.
  See [Layouts](layouts.md).
- **Projects**: 128 slots; slot 1 EMPTY is the default. See [Projects](projects.md).
- **Look**: token themes with Launchpad palette LEDs. See [Themes](themes.md).
- **Code**: [Architecture](architecture.md), [Testing](testing.md), [Versioning & deploy](versioning-and-deploy.md).
