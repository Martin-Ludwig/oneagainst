#!/usr/bin/env bash
# Measures how well the fighters stand out from the place they fight in.
#
#   art/shots/contrast.sh 0 4      areas by their number in the list, from 0
#
# Plays the same fight twice, once without the fighters. What differs is the
# fighter, a ring around that is what lies behind it.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT
mkdir "$TMP/src"; cd "$ROOT"; tar c --exclude=.git --exclude=dist . | tar x -C "$TMP/src"; cd "$TMP/src"
web/build.sh > /dev/null; mv dist/web "$TMP/with"
grep -q '^	first()$' diorama.go || { echo "drawing the fighters looks different now, adapt $0" >&2; exit 1; }
sed -i 's/^\tfirst()$/\tif false { first(); second() }/; s/^\tsecond()$//' diorama.go
web/build.sh > /dev/null; mv dist/web "$TMP/without"
for area in "$@"; do
  node "$ROOT/art/shots/film.js" "$TMP/with" "$TMP/a$area" "$area" & node "$ROOT/art/shots/film.js" "$TMP/without" "$TMP/b$area" "$area" & wait
  python3 "$ROOT/art/contrast.py" "$TMP/a$area" "$TMP/b$area" "area $area"
done
