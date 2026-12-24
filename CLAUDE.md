# oneagainst

A small hero-vs-enemies game in Go 1.27 + raylib-go v0.63. Claude writes and implements the code; the owner directs the design. Talk to the owner in German.

- Design reference only (never port code): https://github.com/Martin-Ludwig/HvsG2 (Lua).
- Keep `devices/` and `docs/`.

## Targets

| Target | Build | Input |
|---|---|---|
| Browser / phone (PWA, must work offline) | `web/build.sh` | touch only |
| Anbernic RG 35 (640x480 handheld) | `devices/rg35/build.sh` | gamepad |
| Desktop (development) | `go run .` | keyboard, gamepad, mouse |

## Rules

- `core/` holds state, rules and button layout. It never imports raylib or `syscall/js` and has tests.
- Display names and tuning numbers live in `core/content.go`; code names stay generic (Area, Stage, Perk, ...). See `docs/konzept.md`.
- The root `main` package is the thin raylib layer: loop, drawing, input, storage. Add further packages only after discussing it.
- Devices only fill `core.Input` (`input_native.go`, `input_js.go`). Everything must be playable by tapping and by gamepad.
- Screen is always 640x480. Touch targets are at least 72 px high.
- Idiomatic Go: `gofmt`, small types, no premature interfaces or abstractions.
- Before calling something done: `go test ./...`, `go vet ./...`, `go build .` and `web/build.sh` pass.

## Branches and versions

- Work on `dev`. Pushing `dev` builds nothing.
- A release is a merge of `dev` into `main`: raise `core/VERSION` first. The push publishes GitHub Pages and tags `v<VERSION>`.
- Merge to `main` only when the owner asks for a release.
