#!/usr/bin/env bash
# Cross-build for the Anbernic RG 35 (aarch64, glibc 2.36) inside an arm64 container.
#
# Usage: devices/rg35/build.sh [name]
#   name  output binary name (default: name of the project folder)
#
# Env:
#   ENGINE  container runtime (default: podman, e.g. ENGINE=docker)
#   PKG     Go package to build, relative to the project root (default: .)
#   TAGS    build tags (default: "sdl es2 rg35", rg35 shows its buttons as pictures)
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"   # devices/rg35 -> project root

ENGINE="${ENGINE:-podman}"
PKG="${PKG:-.}"
TAGS="${TAGS:-sdl es2 rg35}"
NAME="${1:-$(basename "$ROOT")}"
IMAGE="rg35-build"
OUT_REL="dist/rg35/$NAME"
OUT="$ROOT/$OUT_REL"

# Same Go version as on the host, e.g. "go1.27.4 X:..." -> "1.27.4"
GO_VERSION="$(go env GOVERSION | sed 's/^go//; s/[ -].*//')"

echo ">> Image $IMAGE (Go $GO_VERSION)"
"$ENGINE" build --platform linux/arm64 \
  --build-arg GO_VERSION="$GO_VERSION" \
  -t "$IMAGE" \
  -f "$SCRIPT_DIR/Dockerfile" "$SCRIPT_DIR"

echo ">> Building $PKG -> $OUT_REL"
mkdir -p "$(dirname "$OUT")"
"$ENGINE" run --rm --platform linux/arm64 \
  -v "$ROOT":/src -w /src \
  -v rg35-gocache:/root/.cache/go-build \
  -v rg35-gomod:/root/go/pkg/mod \
  "$IMAGE" go build -tags "$TAGS" -o "$OUT_REL" "$PKG"

echo ">> Check"
file "$OUT"
echo -n "max glibc: "
objdump -T "$OUT" | grep -o 'GLIBC_[0-9.]*' | sort -uV | tail -1
