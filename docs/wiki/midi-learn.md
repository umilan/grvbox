---
title: MIDI learn
summary: Linking knobs, faders and keys of your MIDI devices to pads, buttons and faders.
sources: [src/lpgrid/09-settings.js (MIDI LEARN), src/lpgrid/02-state.js (onMidi), src/lpgrid/03-history.js]
updated: v3.24
---

# MIDI learn

1. **Hold SETTINGS** (600 ms; the round SETTINGS button, on screen or the Launchpad) — listening starts. The
   button cycles the rainbow at **16 colours a beat** of the tap tempo (screen and LED; 2 a beat until v3.23, 8 in v3.23). A tap still opens SETTINGS.
2. **Touch the pad, button or fader** to control (screen or Launchpad). The last one touched is the target and
   cycles the rainbow too (a pad only while its page shows). Touching another changes the target.
3. **Move a control on your MIDI device** (CC or note) — the two are linked; both **flash** white and listening stops.
4. Hold SETTINGS again = stop without linking.

Each link is **one UNDO step** (undo snapshots include `prefs.midiMap`). Settings > MIDI > MIDI learn lists the
links; **Forget all** (also undoable).

## How links play
| target | CC | note |
|---|---|---|
| round button | ≥ 64 = press, < 64 = release (one press per crossing) | on = press, off = release |
| pad in a fader column (≥ 3 fader cells) | value 0–127 = the fader's height | on / off = press / release |
| other pad | as a button | as a button |

A pad plays on **its own page** (remembered with the link: section, second page, XY pad) without changing the
page on show. Links are per device port and channel; the Launchpad itself is never learned from. Stored in
`lpgrid-prefs` as `midiMap: [{ port, type, ch, num, target }]` — global, not per project.
