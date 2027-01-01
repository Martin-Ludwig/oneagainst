# Auftrag: Akt <NR> abnehmen

Du hast den Akt nicht gebaut. Such, was falsch ist, und behebe Kleines selbst. Verrate in Commits nichts, was über „Akt <NR>“ hinausgeht.

## Sieh an
1. `<ORDNER>/auftrag.md`
2. `git diff origin/dev --stat`, dann `core/<name>.go` mit Tests und `look_<name>.go`. `<name>` steht als Letztes in `core/acts.go`.
3. Die Bögen `/tmp/act/sheet-*.png` (sonst `python3 tools/act.py shots <Welt oder Gebiet>`).
4. `python3 tools/act.py script <Welt oder Gebiet>`: jedes Wort des Akts in der Reihenfolge des Spielers.

## Prüfe
1. **Regeln:** Jede Zahl und jeder Testfall des Auftrags ist da. Der Grundangriff ist nie eine Tat. Was geschieht, wenn der Boss mitten in der Regel fällt, wenn der Lauf abgebrochen wird, auf Easy, beim Boss Rush (`core/rush.go`)?
2. **Bilder:** Man erkennt ohne Text, was der Boss gerade tut. Nichts verdeckt HP, Gesichter oder Knöpfe. Figur und Hintergrund heben sich ab. Wer spricht, schaut den anderen an, auch im Streit: Ein Rücken als Geste sieht nach einem Fehler aus. `python3 art/looks.py` meldet nur die klaren Fälle, und jede neue Zeile in `art/looks.txt` braucht einen Grund, der stimmt. Pixelregel (`docs/pixel.md`): Auf einem Bildschirm sind alle Pixel gleich groß. `python3 art/pixels.py` muss sauber sein, und `art/pixels.txt` wird nie länger.
3. **Texte:** `docs/text-qa.md`, Zeile für Zeile, als jemand, der nur kennt, was vorher gespielt wurde. Zuerst das Gespräch lesen, dann den Plan.
4. **Spaß:** Was gibt es nur in diesem Akt? Warum spielt man danach weiter? Ist jede Challenge zu schaffen, aber nicht nebenbei (Grenzen in `/mnt/project-files/akte/ZAHLEN.md`)?
5. **Spielstand:** `core/testdata/keys.txt` hat nur neue Zeilen.

Kleines behebst du sofort (Test dazu, `python3 tools/act.py check fast`). Größeres schreibst du auf, mit Datei und Zeile, das Schwerste zuerst. Antworte in höchstens fünfzehn Zeilen. „Nichts gefunden“ ist eine gute Antwort, wenn sie stimmt.
