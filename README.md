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

## Release

Work happens on `dev`. To release, raise `core/VERSION` and merge `dev` into `main`.
The workflow publishes the web version and creates the tag `v<version>`.
