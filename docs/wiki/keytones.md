---
title: Keytones
summary: Note detection: the host page, messages between the two apps, algorithms.
sources: [tools/build-host.py, tools/build-keytones.py, src/lpgrid/09-settings.js]
updated: v3.18
---

# Keytones

`index.html` is keytones (`umilan/keytones`, built by `tools/build-host.py`) with LP grid in its LP view.
Keytones' MIDI is off there (LP grid owns the Launchpad); its synth is replaced by LP grid tracks
(Settings > Audio > Sound = selected track or track 1–8). Its settings panel opens and closes instantly there
(no width animation, which resized LP grid on every frame), so the Settings tabs switch at once.

## Messages (postMessage)
| from → to | message | meaning |
|---|---|---|
| LP grid → keytones | `lp: ready / algo / ktSettings / tracks / filter` | loaded · algorithm picked in grid settings · open keytones' panel · track names for Sound · Settings filter text |
| keytones → LP grid | `kt: notes / algoNow / openLpSettings / play / err` | detected MIDI notes (every 20 ms on change) · algorithm changed · open LP grid's Settings · play a note on a track · an error for the log |

LP grid knows it is hosted by `KT_HOSTED` (parent has `KT_HOST`). Opened on its own, `lpgrid.html` embeds
`keytones.html` (built by `tools/build-keytones.py`) behind the version tap instead.

Detection takes ~100–200 ms (keytones' check interval + Stability) — fine for showing, too slow to trigger.
Algorithms in grid settings: OFF, M4 YIN, M5 MPM, P1 HPCP, P2 NNLS, P3 CQT, P4 MULTI-F0, P5 ENSEMBLE.
