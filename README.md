# LP grid
## Layout

- `index.html` — the app: [keytones](https://github.com/umilan/keytones) with LP grid in its LP view
- `lpgrid.html` — LP grid (also works on its own), built from `src/lpgrid/`
- `keytones.html` — keytones for `lpgrid.html` on its own (detection via the version tap)
- `src/lpgrid/` — LP grid's source, one file per part (joined in the order listed in `tools/build-lpgrid.py`)
- `loops/` — the built-in audio loops (MP3)
- `tools/build.sh <keytones index.html>` — rebuilds the three pages
- `tests/run.js` — smoke tests: `node tests/run.js` (needs Playwright)
