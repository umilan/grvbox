#!/bin/sh
# Rebuild the site: LP grid (lpgrid.html) inside keytones (index.html).
#   tools/build.sh <LP grid source fragment> <keytones index.html>
set -e
cd "$(dirname "$0")/.."
{ cat tools/lp-head.html; cat "$1"; printf '\n</body>\n</html>\n'; } > lpgrid.html
python3 tools/build-host.py "$2" index.html
python3 tools/build-keytones.py "$2" keytones.html   # keytones for LP grid opened on its own (lpgrid.html)
