# LP grid
## Layout

- `index.html` — the app: [keytones](https://github.com/umilan/keytones) with LP grid in its LP view
- `lpgrid.html` — LP grid (also works on its own), built from `src/lpgrid/`
- `keytones.html` — keytones for `lpgrid.html` on its own (detection via the version tap)
- `src/lpgrid/` — LP grid's source, one file per part (joined in the order listed in `tools/build-lpgrid.py`)
- `loops/` — the built-in audio loops (MP3)
- `tools/build.sh <keytones index.html>` — rebuilds the three pages
- `tests/run.js` — smoke tests: `node tests/run.js` (needs Playwright)
- `tests/pages.test.js` — per-page tests on every controller layout
- `tests/pages-golden.js` — prints a fingerprint of every page's pads and presses; a refactor must keep it

### Adding a controller
Pages read the grid through `LAYOUTS` (in `src/lpgrid/07-pages.js`: first pad row on show, rows, arrow keys)
and their own `geo()`. A new controller needs a `LAYOUTS` entry plus where its physical buttons sit
(`placeOf` / `hwId` in `src/lpgrid/08-render.js`).
