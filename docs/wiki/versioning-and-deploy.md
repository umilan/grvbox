---
title: Versioning & deploy
summary: Version numbers, build, GitHub Pages, the claude.ai artifact.
sources: [CLAUDE.md, tools/build.sh]
updated: v3.20
---

# Versioning & deploy

- `APP_VERSION` (`src/lpgrid/01-data.js`), `vX.YY`, bumped with every change. It is **the** version in the UI: on
  the host page keytones' top bar shows it (keytones' own version in its tooltip) and the grid's corner hides its
  copy; `lpgrid.html` on its own shows it in the grid's corner.
- `tools/build.sh <keytones index.html> <artifact dir>` builds `lpgrid.html`, `index.html`, `keytones.html`
  and the artifact fragments (`lpgrid-frag.html`, `host-frag.html`).
- GitHub: `umilan/lp-grid` (was `grvbox`), Pages from `main`.
- claude.ai artifact: page = `host-frag.html`, files = `lpgrid.html`, `keytones.html`, `loops/*.mp3`.
