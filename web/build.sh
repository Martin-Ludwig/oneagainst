#!/usr/bin/env bash
# Builds the browser version into dist/web.
#
# Try it locally: web/build.sh && python3 -m http.server -d dist/web
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OUT="$ROOT/dist/web"
cd "$ROOT"

rm -rf "$OUT"
mkdir -p "$OUT/icons"

GOOS=js GOARCH=wasm CGO_ENABLED=0 go build -trimpath -ldflags="-s -w" -o "$OUT/app.wasm" .

# raylib itself comes prebuilt with raylib-go, the Go glue with the toolchain.
RL="$(go list -m -f '{{.Dir}}' github.com/gen2brain/raylib-go/raylib)"
gzip -dc "$RL/libs/wasm/raylib.js.gz" > "$OUT/raylib.js"
gzip -dc "$RL/libs/wasm/raylib.wasm.gz" > "$OUT/raylib.wasm"
cat "$RL/libs/wasm/raylib-go.js" > "$OUT/raylib-go.js"
cat "$(go env GOROOT)/lib/wasm/wasm_exec.js" > "$OUT/wasm_exec.js"

cp web/index.html web/manifest.webmanifest "$OUT/"
cp web/icons/*.png "$OUT/icons/"

# Every file goes into the offline cache; the hash changes with any of them.
FILES="$(cd "$OUT" && find . -type f | sort)"
BUILD="$(cat core/VERSION)-$(cd "$OUT" && cat $FILES "$ROOT/web/sw.js" | sha256sum | cut -c1-8)"
LIST="['./'$(printf '%s\n' $FILES | sed "s/.*/, '&'/" | tr -d '\n')]"
sed -e "s|__BUILD__|$BUILD|" -e "s|__FILES__|$LIST|" web/sw.js > "$OUT/sw.js"

echo "built $BUILD -> ${OUT#"$ROOT"/}"
