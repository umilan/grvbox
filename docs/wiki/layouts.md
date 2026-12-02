---
title: Layouts
summary: Controller layouts (PRO, Mini), LAYOUTS + geo(), adding a controller.
sources: [src/lpgrid/07-pages.js (LAYOUTS), src/lpgrid/08-render.js (placeOf, applyLayout, hwId)]
updated: v3.15
---

# Layouts

| | LP PRO (10×10) | LP MINI (9×9) |
|---|---|---|
| pads on show | 8 rows | bottom 7 rows (row 0 hidden) |
| arrows | ↑ ↓ ← → top-left | none: octave keys beside keyboards; PROJECTS again pages slots |
| top row | arrows, UNDO, REDO, CLICK, TAP | PLAY, REC, UNDO, CLEAR, DUP, SAVE, CLICK, TAP |
| right column | PLAY, REC, MIDI, MIX, FX, SND, CLIPS, KEYS | SETTINGS, PROJECTS, MIDI, MIX, FX, SND, CLIPS, KEYS |
| left column | A PROJECTS … H SETTINGS | — |

AUTO (Settings) picks the layout from the connected Launchpad's name (`hwOfName`: Mini / X → mini).

## In code
- `LAYOUTS` (`07-pages.js`): `{ topRow, rows, arrows }` per controller; `LY()` = the current one;
  `padTop()` = first pad row on show now.
- Each page's `geo()` turns that into its rows (SND tab / CHOP rows, CLIPS slot shift, KEYS kit layout, octave keys).
- Physical placement: `placeOf` (grid cell per button), `applyLayout` (swaps, LP Mini top row), `hwId` (Launchpad note).
- **Adding a controller**: a `LAYOUTS` entry + placement + `hwOfName`; `tests/pages.test.js` checks a made-up layout draws.
