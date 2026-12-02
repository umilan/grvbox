#!/bin/sh
# Rebuild the site from src/ and your keytones checkout.
#   tools/build.sh <keytones index.html> [<dir for the claude.ai artifact fragments>]
#   → lpgrid.html (LP grid), index.html (keytones with LP grid inside), keytones.html (for lpgrid.html on its own)
set -e
cd "$(dirname "$0")/.."
KT="$1"; OUT="$2"
if [ -n "$OUT" ]; then
  python3 tools/build-lpgrid.py --fragment "$OUT/lpgrid-frag.html"
  python3 tools/build-host.py "$KT" index.html "$OUT/host-frag.html"
else
  python3 tools/build-lpgrid.py
  python3 tools/build-host.py "$KT" index.html
fi
python3 tools/build-keytones.py "$KT" keytones.html
