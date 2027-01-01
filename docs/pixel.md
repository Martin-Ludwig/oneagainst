# Pixelregel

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
   Augen von 2 Pixeln. Einzelne Pixel sind nur Schmuck. Umrisse sind überall 1 Pixel.
5. **Ganze Pixel.** Bilder liegen auf ganzen Koordinaten. Gedreht oder gestaucht wird beim Malen,
   im Spiel nur, was sich schnell bewegt.
6. **Kein Korn haben** Licht, Schatten, Nebel, die weiche Ferne und die Schrift.

Übergang: Ein altes Bild in 2er-Korn darf durch xBR (`smooth.go`, `art/xbr.py`) auf 1er-Korn
gehen, bis es neu gemalt wird. Neue Bilder entstehen gleich in 1er-Korn.

## Stand

| Teil | Korn | Regel |
|---|---|---|
| Karte der Green World mit Figuren, Zeichen und Fundstücken | 1 | erfüllt |
| Übrige Karten | 1 (xBR) | Übergang |
| Freie Karte mit Figuren | 1 | erfüllt |
| Boden im Kampf | 1 | erfüllt |
| Figuren, Gegner, Dinge und Bäume im Kampf | 2 | offen |
| Schiff, Dorf, Menübilder | 2 | offen |
| Skills: Liste 1, Kampf 2 | 1 und 2 | offen |
| Zeichen der Menüs | 1 bis 2 | offen |
| Szenen: Hintergrund 2, Figuren davor 4 | 2 und 4 | offen, am auffälligsten |
