#!/usr/bin/env bash
# Builds the browser version into dist/web.
#
# Try it locally: web/build.sh && python3 -m http.server -d dist/web
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OUT="$ROOT/dist/web"
cd "$ROOT"

rm -rf "$OUT"
mkdir -p "$OUT/icons" "$OUT/assets"

GOOS=js GOARCH=wasm CGO_ENABLED=0 go build ${PROBE:+-tags probe} -trimpath -ldflags="-s -w" -o "$OUT/app.wasm" .

# raylib itself comes prebuilt with raylib-go, the Go glue with the toolchain.
RL="$(go list -m -f '{{.Dir}}' github.com/gen2brain/raylib-go/raylib)"
gzip -dc "$RL/libs/wasm/raylib.js.gz" > "$OUT/raylib.js"
gzip -dc "$RL/libs/wasm/raylib.wasm.gz" > "$OUT/raylib.wasm"
cat "$RL/libs/wasm/raylib-go.js" > "$OUT/raylib-go.js"
cat "$(go env GOROOT)/lib/wasm/wasm_exec.js" > "$OUT/wasm_exec.js"

cp web/index.html web/manifest.webmanifest "$OUT/"
cp web/icons/*.png "$OUT/icons/"
cp assets/*.png "$OUT/assets/"

# Every file goes into the offline cache under a hash of its content.
LIST="$(cd "$OUT" && find . -type f | sort | sed 's|^\./||' | xargs sha256sum | sed -E "s/^(.{16})[^ ]* +(.*)/'\2': '\1',/" | tr '\n' ' ')"
START="$(cd "$OUT" && { find . -type f ! -path './assets/*' ! -name sw.js; sed 's|.*|./assets/&.png|' "$ROOT/web/start.txt"; } | sort | sed "s|^\./\(.*\)|'\1',|" | tr '\n' ' ')"
# The list is longer than an argument may be, so sed reads it.
printf '%s\n' "s|__FILES__|{ $LIST}|" "s|__START__|[ $START]|" | sed -f - web/sw.js > "$OUT/sw.js"

echo "built $(cat core/VERSION) -> ${OUT#"$ROOT"/}"
