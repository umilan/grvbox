---
title: Architecture
summary: Source parts, engine vs screen (UI hooks), clock, saved-data upgrades.
sources: [src/lpgrid/, tools/build-lpgrid.py]
updated: v3.16
---

# Architecture

One page, joined from `src/lpgrid/` in this order:

| part | holds |
|---|---|
| head.html, style.css, markup.html | title, styles, grid / Settings markup |
| 01-data.js | version, storage moves, error log, presets, FX, kits |
| 02-state.js | tracks, built-in projects, MIDI inputs, prefs + `PREFS_UPGRADES` |
| 03-history.js | UNDO / REDO |
| 04-audio.js | audio graph, voices, ARP/LATCH, effects, `UI` hooks |
| 05-sequencer.js | clock (worklet / worker / timer), scheduler, metronome, automation, recording |
| 06-ui-build.js | building the buttons, rename, CLEAR / DUP, tap tempo |
| 07-pages.js | `LAYOUTS`, `PAGES`, `OVERLAY_PAGES` |
| 07-actions.js | pad layouts, projects, loops, XY, clips, swipe, computer keyboard, padDown / padUp |
| 08-render.js | drawing pads, layouts, Launchpad LEDs, themes, meters, screen side of `UI` |
| 09-settings.js | Settings panel, keytones bridge, theme editor, diagnostics, settings filter, MIDI learn |

- **Engine vs screen**: audio / sequencer never draw; they call `UI.played / transport / stepShown / autoChanged / message`,
  filled in by `08-render.js`.
- **Which page shows**: `activeMode` + `page2`, or an overlay (`onOverlay()`).
- **Saved data**: settings upgraded once by `PREFS_UPGRADES` (`prefs.dataVer`), projects by `PROJECT_UPGRADES` (`p.v`).
- **Undo**: `commit()` snapshots the tracks and `prefs.midiMap`; `restore` puts both back.
- **Errors**: `logError` keeps the last 40 (`lpgrid-errors`); Settings > Diagnostics copies them.
