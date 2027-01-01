# Pixelregel

Feste Vorgabe für alles, was man sieht. Auf einem Bildschirm sind alle Pixel gleich groß: Figuren, Gegner,
Welt, Skills und Zeichen.

Maßstab ist der RG 35: 3,5 Zoll, 640x480. Ein Pixel des Spiels ist dort genau ein Pixel des
Bildschirms, rund 0,11 mm breit. Browser und Handy vergrößern nur das fertige Bild, nie einzelne
Teile davon.

1. **Eine Korngröße.** Ein gemalter Pixel ist ein Pixel des Bildschirms (1er-Korn). Das gilt für
   Figuren, Gegner, Welt, Karten, Skills, Zeichen und Szenen.
2. **Größer heißt neu gemalt.** Was näher oder größer erscheint, kommt größer aus dem Renderer
   (`small=` in `rig.render`). Ein fertiges Bild wird nie auf das Zwei- oder Vierfache gezogen.
3. **Zwei Größen, zwei Bilder.** Ein Skill in der Liste (48) und im Kampf (96) hat zwei Bilder mit
   demselben Korn. Nie krumm verkleinern.
4. **Lesbar auf 3,5 Zoll.** Was man erkennen muss, ist mindestens 2 Pixel dick, ein Gesicht hat
   Augen von 2 Pixeln. Einzelne Pixel sind nur Schmuck. Umrisse sind bei Figuren 1 Pixel dick, bei Zeichen 2.
5. **Ganze Pixel.** Bilder liegen auf ganzen Koordinaten. Gedreht oder gestaucht wird beim Malen,
   im Spiel nur, was sich schnell bewegt.
6. **Kein Korn haben** Licht, Schatten, Nebel, die weiche Ferne und die Schrift.

Übergang: Ein altes Bild in 2er-Korn darf durch xBR (`smooth.go`, `art/xbr.py`) auf 1er-Korn
gehen, bis es neu gemalt wird. Neue Bilder entstehen gleich in 1er-Korn.

## Prüfung

`python3 art/pixels.py` misst jedes Bild: wie stark das Spiel es vergrößert, mal der Größe der Pixel im Bild selbst.
Dazu zählt es Zeichen, die der Code größer zieht. Es läuft in `tools/act.py check` und damit vor jeder
Veröffentlichung. Was vor der Regel da war, steht in `art/pixels.txt`. Die Liste darf nur kürzer werden: Wer
etwas verfeinert, schreibt sie mit `python3 art/pixels.py list` neu. Ein neues Bild, das gröber ist, fällt durch.

## So kommt das feine Korn zustande

Gezeichnet wird in Einheiten. Eine Einheit ist im Kampf zwei Pixel breit, und alle Maße in `art/` und `atlas.go` sind
Einheiten. Wie viele Pixel eine Einheit bekommt, sagt `raster.fine(n)`: Alles, was darin gemalt wird, rechnet der Renderer
n-mal so fein. Die Form entsteht dabei neu, es wird nichts vergrößert. Ein fertiges Bild weiß, wie fein es ist (`Picture.F`).

- **Figuren** malt `art/build.py` mit 2. Nur was im Spiel nie größer als gemalt erscheint, steht dort in `ONCE`.
- **Kulissen** (`mid` in `art/scene_*.py`) laufen unter `@raster.fine(2)`, Böden verdoppelt `xbr.double`.
- **Szenen** malt `stage.finely` mehrmals: Eine Figur, die dreifach im Bild steht, wird dreifach fein gerechnet.
- Wer einen fertigen Sprite nachbearbeitet, zählt mit `raster.units`, `raster.empty` und `raster.paste` in Einheiten,
  nie in festen Pixeln. Sonst liegt das Nachbearbeitete an der falschen Stelle.
- Von Hand gesetzte Bilder macht `build.sharp` mit xBR fein.
- Ein Auge (`Canvas.dot`) verschwindet hinter allem, was deutlich davor liegt: Arm, Stock, Hammer. Liegen die Augen selbst tief im Kopf, setzt
  die Figur `c.sunk = True`, sonst fehlen sie. Nach einer neuen Figur die großen Züge ansehen.
- **Skills** malt `art/skills.py` zweimal: mit 48 Pixeln für Listen und, mit `FINE=2`, mit 96 für die Knöpfe. `hud.skillSheet` wählt.
- Dreht oder schneidet eine Szene eine Figur selbst, rechnet sie mit `getattr(im, 'F', 1)`. Nach Änderungen daran die neue Szene klein
  neben die alte legen: Was fehlt, zu groß ist oder verrutscht, fällt nur so auf.

Zum Malen braucht ein neuer Container `pip install scipy numba`.

## Stand

| Teil | Korn | Regel |
|---|---|---|
| Karten der ersten drei Welten mit Figuren, Zeichen und Fundstücken | 1 | erfüllt |
| Übrige Karten | 1 (xBR) | Übergang |
| Freie Karte mit Figuren | 1 | erfüllt |
| Boden im Kampf | 1 | erfüllt |
| Figuren, Gegner, Dinge und Bäume im Kampf | 1 | erfüllt |
| Schiff, Dorf, Städte, Sternkarte, Menübilder | 1 | erfüllt |
| Große Zeichen auf Karte, Sternenkarte und Hauptmenü | 1 | erfüllt |
| Skills auf den Knöpfen im Kampf (`skills_fine.png`), Ausrüstung (`gear_fine.png`) | 1 | erfüllt |
| Übrige Zeichen der Menüs | 1 bis 3 | offen |
| Szenen | 1 | erfüllt |
