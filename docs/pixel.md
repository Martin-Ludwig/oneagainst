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
Nur neue Kampffiguren und Dinge im Kampf haben noch das Korn der alten neben ihnen (2), bis alle zusammen wechseln,
sonst wäre ein Kampf in sich uneinheitlich.

## Stand

| Teil | Korn | Regel |
|---|---|---|
| Karten der ersten drei Welten mit Figuren, Zeichen und Fundstücken | 1 | erfüllt |
| Übrige Karten | 1 (xBR) | Übergang |
| Freie Karte mit Figuren | 1 | erfüllt |
| Boden im Kampf | 1 | erfüllt |
| Figuren, Gegner, Dinge und Bäume im Kampf | 2 | offen |
| Schiff, Dorf, Menübilder | 2 | offen |
| Skills: Liste 1, Kampf 2 | 1 und 2 | offen |
| Große Zeichen auf Karte, Sternenkarte und Hauptmenü | 1 | erfüllt |
| Übrige Zeichen der Menüs | 1 bis 3 | offen |
| Szenen: Hintergrund 2, Figuren davor 4 | 2 und 4 | offen, am auffälligsten |
