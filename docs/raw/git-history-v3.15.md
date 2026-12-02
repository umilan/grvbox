# Git history up to v3.15 (snapshot, newest first)

ca91c9a 2026-12-02 v3.14: error log in Settings > Diagnostics (copy for bug reports, keytones errors too); sequencer clock on the audio thread (AudioWorklet)
f6f0267 2026-12-02 v3.13: LP Mini variations moved into the pages (LAYOUTS + each page's geo); per-page tests on every layout
6a94a07 2026-12-02 v3.12: MIX again = live level meters per track (screen + Launchpad)
31bd759 2026-12-02 v3.11: engine apart from the screen: audio / sequencer report through UI hooks; flashes and redraws live in render
fe3a68a 2026-12-02 v3.10: pages as objects (src/lpgrid/07-pages.js): each section's desc / down, overlay pages in one list
13aa90e 2026-12-02 v3.09: fix a stuck release when a note ends as its decay starts; golden-master test for every page
66061f6 2026-12-02 v3.08: clean-up: storage moved to lpgrid-* names, old floating back button removed, stale comments
e23e587 2026-12-02 v3.07: theme colours in one table (THEME_COLOURS); the old lists are made from it
fbc4c96 2026-12-02 v3.06: LP grid source split into src/lpgrid/ parts, joined by tools/build-lpgrid.py
1bb782c 2026-12-02 v3.05: one place for which page is showing (onOverlay / closeOverlays)
014da0c 2026-12-02 v3.04: versioned saved-data upgrades (settings + projects); smoke tests in tests/run.js
16464e9 2026-12-01 v3.03: latency: recordings compensate output latency (+ Record offset), MIDI timestamps, instant LEDs, worker clock
322cc81 2026-12-01 v3.02: LP Mini: UNDO and DUP swap places
7fed75d 2026-12-01 v3.01: songs are projects; double-tap a project slot on screen to rename it
0431a85 2026-11-30 v3.00: LP Mini: PLAY / REC first in the top row, SETTINGS / SONGS in the right column
1e25538 2026-11-30 v2.99: detected notes stay on top of pressed keys (blink bright / dim)
faaea93 2026-11-30 v2.98: kit / loop tracks: detected notes only on the keyboard rows
7f22fd4 2026-11-30 v2.97: detected notes blink (also over pressed keys); colour in theme Flashing states
d21b55e 2026-11-30 v2.96: keytones' keys play LP grid tracks (its synth removed; Sound = track)
a9226bc 2026-11-30 v2.95: LP grid inside keytones (its LP view); keytones is the main page
8a5da67 2026-11-30 v2.94: Screen switcher (LP GRID / KEYTONES) at the top of both Settings panels
010cbdb 2026-11-30 v2.93: keytones settings tab without its own background
5eb64e3 2026-11-30 v2.92: Settings in the keytones style; LP GRID / KEYTONES tabs in both panels
6ef41d4 2026-11-30 v2.91: Settings tabs LP GRID / KEYTONES
1c00d92 2026-11-30 v2.90: back to LP grid button in the keytones top bar
fd74228 2026-11-30 v2.89: PRO grid settings: detection row next to the bottom
faee077 2026-11-30 v2.88: keytones note detection (version tap = its screen, algorithms in grid settings, detected notes on KEYS)
a25fdb5 2026-11-30 v2.87: loops as MP3, AMEN cut to 2 bars
0451e27 2026-11-30 v2.86: rename the app to LP grid
82b67c4 2026-11-30 v2.85: time sliders run shortest at the bottom (older songs converted)
3492574 2026-11-30 v2.84: REVERB DENSITY slider
2136a5a 2026-11-30 v2.83: DELAY time defaults to 1/16
26ea06a 2026-11-30 v2.82: step editor zooms out clips over 32 steps (max 64)
574cbbb 2026-11-30 v2.81: steps list all their notes instead of +
54afec4 2026-11-30 v2.80: ONE NOTE toggle in the kit step editor
6d683e9 2026-11-30 v2.79: PLAY/STOP acts on key down
5ad75f7 2026-11-30 v2.78: hold TAP TEMPO rounds to the nearest 5 BPM (2 s = blink off)
78d17c5 2026-11-30 v2.77: CLEAR + step clears every note on that step
e862aae 2026-11-30 v2.76: theme editor Export copies the theme to the clipboard
fa40f7d 2026-11-30 v2.75: song 1 EMPTY (kit, bass, synth, pad, real, hit, fx, loop) is the default
97acc0c 2026-11-30 v2.74: recorded clips ignore empty bars when growing and at the end
447e6e4 2026-11-30 v2.73: Sequencer section in theme colours (selected step, playhead, past the end)
d5ff48d 2026-11-30 v2.72: TRACK PAGES: hold a track to switch subpage
c47ec02 2026-11-30 v2.71: arrow keys: up/down sections incl. MIDI, left/right tracks
d81f466 2026-11-30 v2.70: recorded clips start at 16 steps and grow by bars; fix decay curve crash
051a1ec 2026-11-30 v2.69: TRACK PAGES order KEYS, SND, FX
d5ac794 2026-11-30 v2.68: TRACK PAGES grid setting (track tap: KEYS, FX, SND)
82a4d61 2026-11-30 v2.67: palette marks the nearest swatch for colours outside the grid
0b316bc 2026-11-30 v2.66: page and toggle keys act on key down
7251416 2026-11-29 v2.65: CLIPS STOP row is a grid setting, off by default
b8f292c 2026-11-29 v2.64: FX opens on effect settings (EDIT); FX again = pick effects
561dcb7 2026-11-29 v2.63: SND keyboard uses the black / white key colours
8f28d04 2026-11-29 v2.62: drop the Drum kits theme colour (kits use Idle B)
b8dcd7e 2026-11-29 v2.61: ALL key has its own theme colour and blinks with Active when on
f0910bc 2026-11-29 v2.60: right column MIDI, MIX, FX, SND
d581943 2026-11-29 v2.59: swap MIDI/FX and UNDO/SETTINGS; LP Mini top-row action colours in theme
27c5e4d 2026-11-29 v2.58: new recorded clips snap their length to 16/32/48 steps when REC ends
4d8ec20 2026-11-29 v2.57: DUP blinks yellow; Flashing states section in theme colours
ed0525a 2026-11-29 v2.56: SAVE, DUP and CLEAR are exclusive
2ba49c3 2026-11-29 v2.55: any other round button cancels a waiting SAVE, DUP or CLEAR
87fa174 2026-11-29 v2.54: picking a track jumps the SND page to that track's sound tab
2678a57 2026-11-29 v2.53: drop WAV/MP3 on any sound slot to replace it; every SND tab filled to 32
a798f23 2026-11-29 v2.52: SND tabs - HITS (kicks + snares), FX, LOOPS last
c03456f 2026-11-29 v2.51: fix startup crash with older Custom themes; show startup errors with a reset option
b262a1e 2026-11-29 v2.50: edited effect flashes between its state and the selected-page colour
757f7e1 2026-11-29 v2.49: separate theme colours for SND tabs and the active tab
48111e1 2026-11-29 v2.48: SOLO is exclusive; hold a SOLO and tap others for several
13cefad 2026-11-29 v2.47: split views no longer fade the Launchpad page through on screen; LP Mini SETTINGS before UNDO
d1ed55c 2026-11-29 v2.46: REC records keys in the step editor and on the SND page
e63c081 2026-11-29 v2.45: palette reopens on the current colour; optional theme colours can be switched off
aae3c77 2026-11-29 v2.44: split views - no pressed states leak between Launchpad and screen
bc39406 2026-11-29 v2.43: split views - Launchpad presses and note flashes stay off the screen's page
edd3dbf 2026-11-29 v2.42: SPLIT VIEWS - Launchpad and screen keep their own pages
8a4b689 2026-11-29 v2.41: theme editor shows the real colours of MUTE, SOLO, queued etc.
4a9feb4 2026-11-29 v2.40: MONO / POLY toggle above GLIDE
48359e7 2026-11-29 v2.39: LP Mini faders scaled to its 7 visible rows; settings and click sounds moved off the hidden row
25fca3e 2026-11-29 v2.38: KEEP SND SETTINGS option in grid settings
4c5ddb8 2026-11-29 v2.37: theme editor info behind an (i) button, back as arrow icon
e45c5b5 2026-11-29 v2.36: theme colours for side buttons (+active), black keys and 14 more roles; palette picks are solid
c4dfeea 2026-11-29 v2.35: palette picker as colours x intensities, no duplicates
2b9f214 2026-11-29 v2.34: theme editor PALETTE / RGB switch (palette mode without opacity)
e490ab2 2026-11-29 v2.33: save the current setup as the new-song template (grid settings)
ce61562 2026-11-29 v2.32: theme editor picks from the Launchpad palette, RGB as option
50196d3 2026-11-29 v2.31: LP Mini - SETTINGS replaces VIEW, SONGS again pages song slots
4a6c533 2026-11-29 v2.30: LP Mini octave down/up pads beside the keyboards
8107b15 2026-11-29 v2.29: LP Mini layout without left column - A-E on the top row, 8 pad columns, 8 tracks; hold UNDO = REDO, hold SONGS = SETTINGS
f543885 2026-11-29 v2.28: MIDI opens on ARP & LATCH, routing is the second page
c6418dd 2026-11-29 v2.27: STOP releases latched notes
fc075c2 2026-11-29 v2.26: GLIDE fader on the SND page
6f33940 2026-11-29 v2.25: HIGH PASS fader on the SND page
e45db8f 2026-11-29 v2.24: SND page tabs (kits, bass, synth, pads, real, kicks, snares, fx) and 74 new sounds, 6 new kits
cdb2b65 2026-11-29 v2.23: SND sliders ATTACK, hyperbolic DECAY, CUTOFF, RESONANCE, GAIN, VOLUME
7c72945 2026-11-28 v2.22: computer keyboard only writes steps while REC is on
276d9ce 2026-11-28 v2.21: selected active pads blink 75%-100% instead of off-on
f967456 2026-11-28 v2.20: FX edit column shows which effects are on
efb36d0 2026-11-28 v2.19: SLICE ONLY plays the whole slice once
43c737b 2026-11-28 v2.18: slice mode toggles on the left edge
1d19bec 2026-11-28 v2.17: slice play modes TO END / GATE / SLICE ONLY
483d965 2026-11-28 v2.16: loop tracks use the kit KEYS layout with slice pads
c0988e8 2026-11-28 v2.15: kit KEYS sections spaced, drum pads centred, latch/full vel on the right
62dc23e 2026-11-28 v2.14: kit KEYS layout with drum pads, note repeat, latch, velocity
eeee000 2026-11-28 v2.13: ARP and LATCH per track on MIDI page 2; clock in/out in grid settings
2459436 2026-11-28 v2.12: loop recording fallback capture and clearer input errors
549eaf4 2026-11-28 v2.11: What I hear (resampling) as an audio input
45238f8 2026-11-28 v2.10: tap an empty loop pad to record from the audio input
65ce072 2026-11-28 v2.09: drag & drop audio files onto loop pads
117c1ec 2026-11-28 v2.08: FX rows run bottom-up along the signal chain
de4ba95 2026-11-28 v2.08: AUTO layout from connected Launchpad in settings
7823420 2026-11-27 v2.06: slices loop while held; hold CHOP + tap sets slice count
4baa8b8 2026-11-27 v2.05: adjustable loop chop, 1-12 slices (hold a slice pad)
81c27e4 2026-11-27 v2.04: LP Mini slice pads one row higher, visible in both views
ee300ea 2026-11-27 v2.03: REC WAITS setting - REC while stopped starts on the first note
e20b154 2026-11-27 v2.02: PLAY passive and REC passive colours in theme settings
0190999 2026-11-27 v2.01: loops chop into 8 slices, 2x4 slice pads on SND page
97d27d4 2026-11-27 v2.00: PLAY stays green while recording
7c3577c 2026-11-27 v1.99: one UNDO step per recording take (notes and automation together)
d7ec12c 2026-11-27 v1.98: PLAY dim/bright green, REC dim/bright red; TAP beat flash shows on Launchpad LEDs again
bfe7dd4 2026-11-27 v1.97: side-button tint skips status colours (green PLAY/SAVE/DUP, red REC/CLEAR)
8c1611e 2026-11-27 v1.96: PLAY/STOP lights green (success) while playing
0a49572 2026-11-27 v1.95: PLAY/STOP and REC move to the right column, TAP TEMPO and CLICK to the top row
2e7dcd4 2026-11-27 v1.94: fader automation recorded at its exact moment, so swipes play back as a movement
b146788 2026-11-27 v1.93: CLIPS page keyboard (bottom two rows); clip slots 1-4, STOP, scenes 1-4
a9b7566 2026-11-27 v1.92: REC with no clip playing on the track records into a new clip in the first empty slot
32e67b9 2026-11-27 v1.91: tapping an empty song slot starts a new empty song there
d15608a 2026-11-27 v1.90: up arrow before down arrow
b6a1a5c 2026-11-27 v1.89: LP MINI songs page 7 per row from slot 1; tap an empty slot to pick it for SAVE
d07aa01 2026-11-27 v1.88: LP MINI view shifts: E shows the top pad row, F the right pad column
0faf4ce 2026-11-27 v1.87: Launchpad brightness slider (device brightness via SysEx, stepped dimming otherwise)
ecdb62e 2026-11-27 v1.86: also listen on the Launchpad DAW port (side buttons outside Programmer mode), de-duplicated
cf9a685 2026-11-27 v1.85: Launchpad diagnostics log the last 8 messages with what they hit and the page change
2f717c2 2026-11-27 v1.84: separate 'White keys' theme colour; grey in Mono · LP contrast
94f70f8 2026-11-27 v1.83: Mono · LP contrast shows its LED colours on screen too
3a04adb 2026-11-27 v1.82: Mono · LP contrast theme (same screen look, LED colours that stay apart on the Launchpad)
58a2715 2026-11-27 v1.81: Launchpad presses never count as a rename double-tap
7585444 2026-11-27 v1.80: side-buttons tint defaults to #f0f 50 % and shows on the Launchpad LEDs
80ceb30 2026-11-27 v1.79: theme colour 'Side buttons tint' (overlay on the round buttons)
009d2be 2026-11-27 v1.78: remember the current song and reopen it on start, so the songs page always shows it
6678806 2026-11-27 v1.77: CLIPS bottom rows: STOP per track, SCENE 1-6 launch and STOP ALL (mute/solo stay on MIX)
5dd5d1d 2026-11-27 v1.76: FX rows in signal-chain order (drive, crush, filter, chorus, trem, delay, reverb)
4d171ca 2026-11-26 v1.75: highlighted track column is an overlay on the cell colour
590d3d5 2026-11-26 v1.74: DUP in the step editor; paste by tapping or swiping over clips / steps
d689cd6 2026-11-26 v1.73: DUP latches like CLEAR in green: copy blinks, paste flashes, then DUP turns off
3ec5738 2026-11-26 v1.72: pressed pads use the warning colour while CLEAR is on
d48f141 2026-11-26 v1.71: theme editor: reset icon per colour, Reset all to defaults below the list
82913da 2026-11-26 v1.70: theme editor hex fields: # optional, 3-digit form accepted
678558c 2026-11-26 v1.69: step editor keyboard shows notes as they sound (own + other tracks); switch in settings
de8116e 2026-11-26 v1.68: loop edit: 2 preview rows, fader-style sliders with 8 values (name on the first)
05bcbf5 2026-11-26 v1.67: one-time update of Custom themes' highlighted column to #535353
b87d242 2026-11-26 v1.66: Mono: empty clip slots idle B, stopped clips idle, column 10 % over idle B
6bdf598 2026-11-26 v1.65: SAVE arms in place, second tap saves; confirmed by fast flashing for a bar
4ae2d5c 2026-11-26 v1.64: Success colour (green) for SAVE; presses stay visible at least 150 ms
40b73a2 2026-11-26 v1.63: Warning colour (red) for REC on, recording and CLEAR
ab79ff3 2026-11-26 v1.62: queued and record-waiting clips blink at 2x tempo too
14b6ff3 2026-11-26 v1.61: latched CLEAR turns off at the end of the grid gesture (tap or swipe)
6be1e85 2026-11-26 v1.60: latched CLEAR turns off after one use; indicator blinking at 2x tempo
6409f46 2026-11-26 v1.59: step edit: tapping a clip only selects it for editing (no stop / launch)
a7c7c3f 2026-11-26 v1.58: playing clip pads pulse with their notes, like the track buttons
da04c08 2026-11-26 v1.57: playhead colour (played-note colour at 75 %) as a theme setting
29ce4d4 2026-11-26 v1.56: theme editor swatches open the colour picker
2f8bf4c 2026-11-26 v1.55: Mono: round side buttons use idle B
1f3e7ce 2026-11-26 v1.54: theme editor opacity fields drag like sliders
fef03c5 2026-11-26 v1.53: Mono built from seven colours; the theme editor edits those seven
4162a1c 2026-11-26 v1.52: theme editor (hex + opacity per colour, Custom theme); fix Mono roles cut off by a comment
0e6b2f0 2026-11-26 v1.51: songs page: current song active, saved idle, empty idle B; CLEAR blinks while on
ec1b305 2026-11-26 v1.50: SAVE blinks and waits for a slot; back to idle after saving
a223783 2026-11-26 v1.49: Mono: filled steps use the active colour
75622cc 2026-11-26 v1.48: steps numbered through the whole clip; pads past the clip end unlit
9bbbbb3 2026-11-26 v1.47: Mono: sequencer background and XY pad axes in idle B
9efd03c 2026-11-26 v1.46: kaoss pad buttons (X, Y, XY PAD) use idle B in Mono
5f1008d 2026-11-26 v1.45: XY pad axes use the highlighted-column colour
4fd7eba 2026-11-26 v1.44: Mono theme: MUTE uses idle B, SOLO idle
46dfd8b 2026-11-26 v1.43: MUTE row above SOLO (bottom) on MIX and CLIPS
affedc2 2026-11-26 v1.42: Mono theme: empty clip slots use the idle colour
83948e4 2026-11-26 v1.41: Mono theme: selected track column 10 % white
b440de0 2026-11-26 v1.40: volume faders 25-150 %, every track starts at 100 %; older songs converted
9db3c38 2026-11-26 v1.39: Mono theme (white levels: idle 50%, idle B 25%, active 75%, pressed 100%)
3f7b803 2026-11-26 v1.38: no extra colour for playing clips / playhead (white)
6ba665d 2026-11-26 v1.37: selected + state blink for steps, edited clip and picked SND note
94eba8c 2026-11-26 v1.36: built-in songs: slot 2 = start song, slots 3-8 = six demos
06b18d4 2026-11-26 v1.35: Controller & theme in one section, audio at the bottom, MIDI on at start without a SysEx prompt
c536dd7 2026-11-26 v1.34: flat settings panel, segmented layout switch, track outputs accordion, MIDI on at start
cf7ba59 2026-11-26 v1.33: no top bar; version in the top-left corner, settings gear top-right, layout picker in settings
9e2eac9 2026-11-26 v1.32: settings as a sidebar; the grid stays usable while it's open
fc4eea4 2026-11-26 v1.31: 128 song slots on two pages of 64 (up / down arrows)
73eaddf 2026-11-26 v1.30: section key works as BACK from pages without an exit (XY pad, settings, songs, MIDI)
4b9b895 2026-11-26 v1.29: fader names sit on the bottom pad
36be2e5 2026-11-26 v1.28: no focus rings on the grid
5189c4c 2026-11-26 v1.27: delay time starts at 1/64
f36e5f3 2026-11-26 v1.26: every fader pad shows the value it sets (FX, SND, MIX)
6aa43fd 2026-11-26 v1.25: tempo-synced time sliders (delay time, filter/chorus/trem rate) with note-length labels
9b69814 2026-11-26 v1.24: FX and SND sliders show name + value on the top lit pad, like VOL
78747aa 2026-11-26 v1.23: FX edit page: the edited effect blinks white / its on-off colour
13fbeaa 2026-11-26 v1.22: FX edit page: tap the edited effect again to switch it on/off
b270a8b 2026-11-26 v1.21: octave buttons move the SND sound-picking keyboard
b19044c 2026-11-26 v1.20: Novation colours everywhere: Mute = yellow, Solo = blue
9584ac0 2026-11-26 v1.19: Novation-style themes (Live session, Pro sequencer, Circuit) + Original
09465d0 2026-11-26 v1.18: 7 colour themes with matching Launchpad LED colours
19892aa 2026-11-26 v1.17: click outside the Audio & MIDI window to close it
50f9618 2026-11-26 v1.16: Launchpad unused buttons and gaps stay dark, LEDs cleared on connect
9fe6f16 2026-11-26 v1.15: Launchpad diagnostics + LED test, better port choice, MIDI starts on first tap
d46f6da 2026-11-26 v1.14: Audio & MIDI settings window (I/O button in the top bar)
5932c41 2026-11-26 v1.13: app version shown in the top bar
6f7b3e2 2026-11-26 v1.12: Launchpad as the controller (Programmer mode), LEDs mirror the screen
530ef15 2026-11-26 v1.11: LP MINI puts the SND ALL button back at the top-left of the little keyboard
708bca8 2026-11-26 v1.10: LP MINI shows KEYS in the bottom-right corner
978215c 2026-11-26 v1.9: LP MINI keeps clip slot 1 on top, 7 tracks (track 8 hidden and silent)
a092f78 2026-11-26 v1.8: hold a clip to open it in the step editor
4499ef5 2026-11-26 v1.7: MIX faders show VOL before the value
f7d16de 2026-11-26 v1.6: SND sliders no longer play a preview note
fdb48ef 2026-11-26 v1.5: LP MINI layout trimmed from the PRO layout (A-H kept, bottom-left 7x7 pads, tracks shifted right)
4dcaab3 2026-11-26 v1.4: clip pads show instrument + number, sequencer steps count 1-8 per row
011eea2 2026-11-26 v1.3: audio loops play only from visible sequencer launch steps
cd91156 2026-11-26 v1.2: loop edit page with a step sequencer and flat sliders
b0b5daf 2026-11-26 v1.1: LP PRO / LP MINI layout picker in the status bar
ab84a11 2026-11-26 Show the app version (v1.0) in the status screen
c3607e3 2026-11-26 Use full names on the effect sliders
b84691c 2026-11-26 Use full names on the sound sliders
25239f6 2026-11-26 Add LP online groovebox: 8-track button-grid groovebox with default drum loops
