# One Against - A Hero vs Enemy Game

Play in the browser (touch): https://martin-ludwig.github.io/oneagainst/

To install it on a phone, open the page and choose "Add to Home screen" / "Install app".
After the first visit it works offline.

## Build

| Target | Command |
|---|---|
| Desktop | `go run .` |
| Web | `web/build.sh`, then `python3 -m http.server -d dist/web` |
| Anbernic RG 35 | `devices/rg35/build.sh` |

## Controls

Everything can be tapped. With keyboard or gamepad, select with arrows / D-pad, confirm with
Enter / A and go back with Esc / B. The letters A, B, X, Y, L and R also work on a keyboard, in the
browser as well. Once keys are used, every button shows its key. In menus L and R turn pages. In a
fight, skills have their own buttons:

| Slot | Keyboard | Gamepad |
|---|---|---|
| Attack | 1 | L1 |
| Heal | 2 | X |
| Free | 3 | Y |
| Free | 4 | R1 |

## Release

Work happens on `dev`. To release, raise `core/VERSION` and merge `dev` into `main`.
The workflow publishes the web version and creates the tag `v<version>`.
