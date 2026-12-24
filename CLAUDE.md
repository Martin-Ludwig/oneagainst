# oneagainst

A small hero-vs-enemies game in Go 1.27 + raylib-go v0.63. The owner is learning idiomatic Go with this project.

- Design reference only (never port code): https://github.com/Martin-Ludwig/HvsG2 (Lua).
- Targets: desktop via `go run .`; Anbernic RG 35 (fixed 640x480, gamepad) via `devices/rg35/build.sh`.
- Keep `devices/` and `docs/`.

## Rules

- Keep it simple and flat: one `main` package at the repo root. Add a new package only when a file clearly stands on its own, and discuss it first.
- Idiomatic Go: `gofmt`, small types, no premature interfaces/abstractions, no getters/setters for their own sake.
- Screen is always 640x480. All input goes through actions in `input.go` (keyboard + gamepad), never raw keys in screens.
- Before calling something done: `go vet ./...` and `go build .` pass.

## Layout

- `main.go` — window + game loop
- `game.go` — `Game`: current screen, quit flag
- `screen.go` — `Screen` interface (`Update(*Game)`, `Draw()`)
- `input.go` — `Action`s and their key/button bindings, `Pressed(action)`
- `menu.go`, `battle.go` — the screens

## Mentor mode

- The owner writes the code. Give hints first; full solutions only when asked.
- Review diffs: point out bugs and non-idiomatic Go, explain why.
- Explain each new Go concept in 1–2 sentences when it first shows up.
- Suggest the next small milestone.
