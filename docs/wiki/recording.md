---
title: Recording
summary: REC, clip growth and length snapping, latency compensation, automation.
sources: [src/lpgrid/05-sequencer.js, src/lpgrid/04-audio.js]
updated: v3.15
---

# Recording

- **REC** records into the selected track's clip (`recTrack()`); one UNDO step per take. With REC WAITS,
  REC while stopped arms and your first note starts playback on step 1.
- **Notes**: quantized to the nearest 16th, length from how long you hold. Velocity from Launchpad / MIDI
  (screen taps are full unless FULL VEL is off). ARP / REPEAT record what they play.
- **A new clip grows**: it starts at 16 steps and only gets longer when you play past its end (`growFit`).
  When REC ends (`growEnd`) the length snaps to the nearest 16 / 32 / 48 / 64 from where you stopped; empty
  bars at the start / end are dropped (middle ones kept). Max `MAX_CLIP` = 64.
- **Latency**: a note is placed where you *heard* the beat: `AC.outputLatency` (or `baseLatency`) plus
  **Record offset** is subtracted (`recLat()`). MIDI notes use their own timestamps (`recAt`).
- **Automation**: FX on/off and sliders, sound sliders / presets / kits, loop sliders and volume are stored in
  the clip at the exact moment (`recordAuto`) and replayed each loop (`applyAuto`); CLEAR + tap removes it.
- **Clock**: the sequencer schedules 120 ms ahead on ticks from an AudioWorklet (audio thread), else a worker,
  else a timer (Settings > Diagnostics shows which).
