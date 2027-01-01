# Auftrag: die Bilder von Akt <NR> anschließen

Die Bilder sind schon gezeichnet. Du bringst sie ins Spiel, du malst nichts um. Verrate in Commits nichts, was über „Akt <NR>“ hinausgeht.

## Lies
1. Im Auftrag `<ORDNER>/auftrag.md` nur den Abschnitt „Bilder“. Dort stehen Ordner, Branch und Namen.
2. Die `notizen.md` in dem Ordner, den der Abschnitt nennt. Die Schlüssel der Szenen stehen in `akt.go`; heißen die Funktionen des Zeichners anders, verbindet sie `NAMES` in seinem `story_….py`.
3. `art/acts.py` ganz: Was in `art/act_<name>.py` stehen darf. `<name>` steht als Letztes in `core/acts.go`.
4. `act.go` bis `func (a actLook) join`: was in `look_<name>.go` stehen darf.
5. Für ein Gebiet als Muster: `grep -n "plot := scenery" -A35 world.go`. Für Figuren: `grep -n '"topiary"' *.go`.

## Bau
1. Skripte und fertige Orte des Zeichners sind schon da. Fehlt ein Ort (er kann beim Zeichner anders heißen, siehe `notizen.md`): `git checkout origin/<branch> -- assets/<ort>_*.png stands_<ort>.go`.
2. `art/act_<name>.py` ausfüllen.
3. Nur das Neue malen lassen, nie alles (das ändert fremde Bilder): `python3 art/build.py <Figuren>`, `python3 art/scene_<…>.py <Orte>`, `python3 art/story.py <Szenen>`, `python3 art/town.py <Orte>`, `python3 art/map.py <Welt>`, `python3 art/skills.py docs/skills/skills.json /tmp/act/skills` (danach `skills.png` und `skills_fine.png` nach `assets/` und `icons.go` in den Hauptordner), `python3 art/tin.py`, `python3 art/gear.py`, `python3 art/ship.py`, `python3 art/chart.py`, danach `gofmt -w *.go`.
   Drei Dinge fehlen beim Zeichner oft und dürfen ergänzt werden: In `art/map_<…>.py` verlangt `map.py` `AXLE`, `FINDS` und `wheel(turn)`, etwas Kleines, das sich dreht (Vorbild `art/map_yard.py`, Zeile 55 bis 75). Die Stadt (`town_<ort>`) ist ein fertiges Standbild des Ortes ohne Text (`TOWNS` in `art/act_yard.py`). Steine aus `art/concept/` kommen nach `GEMS` (Vorbild ebenda).
4. `python3 art/looks.py` prüft alles Neue: Niemand schaut aus dem Bild heraus, weg von allen anderen, und nichts liegt vor einem Auge. Was es meldet, umdrehen (`flip` von `big` und `seat`) oder mit Grund in `art/looks.txt` eintragen. Dann `git status --short assets` ansehen: Ein geändertes Bild, das nicht zum Akt gehört und kein Sammelblatt ist, mit `git checkout` zurückholen.
5. `python3 art/pixels.py` prüft die Pixelregel (`docs/pixel.md`): nichts größer ziehen, als es gemalt ist. Neue Szenen sind 640 breit.
6. Was die Notizen „noch nicht in gear.py“ nennen (Steine, Funde), kommt nach `art/act_<name>.py` (`GEMS`, `PARTS`), nicht in die gemeinsamen Skripte. Andenken: `SOUVENIRS` in `art/act_<name>.py`, Platz in `hangs`, Schlüssel in `Souvenirs` des Akts, dann `python3 art/galley.py`. Ansehen, dass es niemanden und nichts verdeckt.
7. `look_<name>.go` ausfüllen: weitere Himmel eines Orts (`<ort>_<name>_far`) in `fars`, ein `scenery` je Gebiet und schwerem Weg, ein `look` je Figur (`plain("name")` in ihren eigenen Farben), `day: evening(himmel, boden)` für ein Licht, das sich nur beim Boss ändert, `rings` für breite Bosse, `icons` für Züge der Bosse, die das Bild eines passenden Skills bekommen, `over` und `life` für eine neue Welt.

## Fertig
`CGO_ENABLED=0 go test .` und `GOOS=js GOARCH=wasm go vet .` sind sauber. Die Tests sagen genau, welches Bild fehlt. Nie `go test ./core` ganz, es rechnet lange.

Antworte in höchstens zehn Zeilen: was angeschlossen ist, welches Bild fehlt, was in den Notizen unklar war. Fehlt eine Zeichnung, male keine eigene, sondern sag es.

## Sitzen

Wer sitzt, sitzt auf etwas. `art/looks.py` meldet Tau und Riva, wenn unter ihnen weder ein Ding liegt noch eine Kante im Bild, zum
Beispiel die eines Stegs. `sit` aus `stills()` ist für Stühle und Kanten, `sit` aus `frames()` für den Boden.

## Augen

Jedes Auge muss zum Kopf gehören. Die Augenprüfung in `python3 art/looks.py` meldet Augen, die am Rand des Gesichts kleben, und
solche, vor denen etwas liegt. Punkte, die sich berühren, malt `Canvas.settle` als ein rundes Auge. Trotzdem jede neue Figur
einmal groß ansehen.

Menschen bekommen ihre Augen mit `Rig.face` (es ruft `Canvas.eye` in `art/raster.py`). Das Auge wird in den fertigen Kopf gemalt: Es nimmt das Licht der Haut um es herum, unten ist es rund, oben liegt der Schatten des Lids, und was vom Haar verdeckt ist, bleibt Haar. Nie Weiß und Braue als `dot` auf ein Gesicht setzen, das sieht aufgeklebt aus.
