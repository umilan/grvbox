# LP grid

A groovebox for Novation Launchpads (PRO 2015, Mini MK3), in the browser. The site is keytones
(note detection, `umilan/keytones`) with LP grid inside its LP view. Served by GitHub Pages from `main`.

## Working on it
- Edit LP grid in `src/lpgrid/` (parts joined in the order in `tools/build-lpgrid.py`); never edit
  `lpgrid.html` / `index.html` / `keytones.html` by hand — `tools/build.sh <keytones index.html> [<artifact dir>]` rebuilds them.
- Tests (Playwright): `node tests/run.js` (smoke), `node tests/pages.test.js` (every page, every layout),
  `node tests/pages-golden.js` (fingerprint of every page's pads and presses — a refactor must keep it).
- Version: `APP_VERSION` in `src/lpgrid/01-data.js`, `vX.YY`; bump it with every change (one bump per push).
- Saved data: change a stored format only with a new step at the end of `PREFS_UPGRADES` / `PROJECT_UPGRADES`.

## Documentation wiki (LLM-maintained, same pattern as keytones)
- `docs/raw/` — immutable sources (history snapshots, user reports, device notes). Never edit; add files. `docs/raw/README.md` lists them.
- `docs/wiki/` — the wiki, one markdown page per topic, written by the agent.
  - `index.md` — catalog: one line per page (link + summary). Read it first; keep it in sync.
  - `log.md` — append-only: `## [YYYY-MM-DD] <ingest|query|lint> | <subject>` + what changed.

### Page conventions
- Front matter: `title`, `summary` (one line, same as in `index.md`), `sources` (code / raw files), `updated` (app version described).
- Plain words first, then specifics (defaults, constants, function names). Tables for settings and gestures.
- Relative links between pages (`[Pages](pages.md)`). State only what the code supports; say so when unsure.
- Lower-case hyphenated file names; split a page when it passes ~150 lines.

### Workflows
- **Ingest** (a code change or a new source): update every affected page and its `updated` version, add pages for
  new topics, update `index.md`, append to `log.md`. **Every push that changes behaviour updates the wiki in the same commit.**
- **Query**: answer from `index.md` → pages (→ code only if the wiki lacks it); file reusable answers back into a page.
- **Lint** (when asked, or every ~10 versions): check pages against the code (settings lists, gestures, defaults),
  broken links, pages missing from the index, stale `updated` versions; fix and log.
