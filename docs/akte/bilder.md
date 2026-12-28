# Auftrag: die Bilder von Akt <NR> anschließen

Die Bilder sind schon gezeichnet. Du bringst sie ins Spiel, du malst nichts um. Verrate in Commits nichts, was über „Akt <NR>“ hinausgeht.

## Lies
1. Im Auftrag `<ORDNER>/auftrag.md` nur den Abschnitt „Bilder“. Dort stehen Ordner, Branch und Namen.
2. Die `notizen.md` in diesem Ordner.
3. `art/acts.py` ganz: Was in `art/act_<name>.py` stehen darf. `<name>` steht als Letztes in `core/acts.go`.
4. `act.go` bis `func (a actLook) join`: was in `look_<name>.go` stehen darf.
5. Für ein Gebiet als Muster: `grep -n "plot := scenery" -A35 world.go`. Für Figuren: `grep -n '"topiary"' *.go`.

## Bau
1. Skripte und fertige Orte des Zeichners sind schon da. Fehlt ein Ort: `git checkout origin/<branch> -- assets/<ort>_*.png stands_<ort>.go`.
2. `art/act_<name>.py` ausfüllen.
3. Nur das Neue malen lassen, nie alles (das ändert fremde Bilder): `python3 art/build.py <Figuren>`, `python3 art/scene_<…>.py <Orte>`, `python3 art/story.py <Szenen>`, `python3 art/town.py <Orte>`, `python3 art/map.py <Welt>`, `python3 art/skills.py`, `python3 art/tin.py`, `python3 art/gear.py`, `python3 art/ship.py`, `python3 art/chart.py`, danach `gofmt -w *.go`.
4. `git status --short assets` ansehen: Ein geändertes Bild, das nicht zum Akt gehört und kein Sammelblatt ist, mit `git checkout` zurückholen.
5. Was die Notizen „noch nicht in gear.py“ nennen (Steine, Funde), kommt nach `art/act_<name>.py` (`GEMS`, `PARTS`), nicht in die gemeinsamen Skripte. Andenken: Bild in `art/galley.py`, Platz in `galley.go`, Schlüssel in `Souvenirs` des Akts.
6. `look_<name>.go` ausfüllen: ein `scenery` je Gebiet und schwerem Weg, ein `look` je Figur, `rings` für breite Bosse, `over` und `life` für eine neue Welt.

## Fertig
`CGO_ENABLED=0 go test .` und `GOOS=js GOARCH=wasm go vet .` sind sauber. Die Tests sagen genau, welches Bild fehlt.

Antworte in höchstens zehn Zeilen: was angeschlossen ist, welches Bild fehlt, was in den Notizen unklar war. Fehlt eine Zeichnung, male keine eigene, sondern sag es.
