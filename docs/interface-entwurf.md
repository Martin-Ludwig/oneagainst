# The Adventures of Tau & Riva: Interface-Konzept „Licht und Zeichen“

**Zwei Regeln: Licht ist Leben, Zeichen sind Aktionen.** Jeder Kämpfer steht in einem Lichtkreis, der mit den Lebenspunkten schrumpft. Jede Aktion ist ein Zeichen (Klinge = Steel, Tropfen = Venom, Sichel = Blood), klein für einen Zug, groß für den Finisher. Dieselben Zeichen stehen auf den Buttons, laufen im Ring und kommen vom Gegner geflogen. Unten wird gehandelt, oben links verlassen, der Rest ist Szene.

## Brauchen wir Balken? Nein

| Heute | Entscheidung dahinter | Neu |
|---|---|---|
| Ladebalken, Early-Zone, „early!“ | Jetzt drücken? | **Ring um den Gegner** mit fester Marke („Gate“). Zwei Punkte teilen den Weg in drei gleiche Takte: tick, tick, Gate |
| Gegner: 3 Kettenfelder, Ladebalken | Kick jetzt? | 3 kleine Zeichen über dem Kopf, nur bei offener Kette. **Der Finisher fliegt auf den Helden zu**, der Kick leuchtet |
| 2 HP-Balken, 2 Texte „x/y HP“ | Heilen, fliehen, durchziehen? | Lichtkreis (Umriss = Maximum) und eine Zahl. Unter 30 %: Zahl größer, Rand dunkel |
| 15 Kraftfelder, 4 Kostenzahlen | Komme ich bis zum Finisher? | Ein Kristall mit Zahl. Bezahlbare Züge haben einen Umriss, unbezahlbare sind **gepunktet** |
| 9 Kettenstriche, Verfall | Welche Kette weiter? | Gefüllte Zeichen laufen aus, bis die Kette verfällt |
| Button-Namen und Rahmen | Was macht der Button? | Zeichen; Namen nur auf Rang 1 und im Training |
| Kick-Countdown | Ist er bereit? | Der Stiefel füllt sich |
| „Poison x3“, „Bleeding“, „Slowed“ | Plague jetzt? | Tropfen (1 je Stapel), Sicheln (1 je Sekunde), Sanduhr neben der HP-Zahl |
| Counter | Motivation | Klein am Gate, ab 2; fällt bei einem Fehler herunter |
| Gebiet, Stage, Level, Name, „defeated!“ | Im Kampf keine | Nur zwischen Kämpfen: Punkteweg zum Boss, Gegnername, „LEVEL 3“ |
| Flee (150 × 72, oben rechts) | Selten | Blasser Pfeil oben links. Die Rückfrage erscheint in der **Mitte**, ein Doppeltipp flieht also nicht |

## Zwei Konzepte

| | A „Licht und Zeichen“ (empfohlen) | B „Flugbahn“ (`final/14`) |
|---|---|---|
| Timing | Ring, Gate 55 px (Balken heute: 56 px) | Bogen zwischen den Figuren, Gate rund 41 px, Tempo wirkt ungleichmäßig |
| Blickweg | Alles Schnelle liegt am Gegner | Blick pendelt zwischen zwei gegenläufigen Bahnen |
| Leben | Licht am Boden, Sprite bleibt frei | Körper leert sich und verdeckt das Sprite |
| Buttons | Form statt Text | Wörter, auf kleinen Handys schwach |

**Warum A:** Der 560-px-Balken passt als Ring in 176 px um den Punkt, auf den man ohnehin schaut. Der naheliegende *schrumpfende* Kreis fiel weg: In einer [Studie von 2025](https://www.csit.carleton.ca/~rteather/pdfs/GI2025_Response_Tasks.pdf) war er deutlich ungenauer als gerade und runde Anzeigen. Gerade Balken gaben dort schnellere Reaktionen; dafür spart der Ring den Blickweg. [Anzeigen nahe am Ziel](https://www.yorku.ca/mack/ieee_gem2015.html) schnitten in einem Shooter besser ab (dort nur für Munition). Von B übernimmt A den fliegenden Gegner-Finisher.

## Maße (640 × 480)

| Element | Werte |
|---|---|
| Ring | Mitte (455, 206), r 88, im Uhrzeigersinn ab 12 Uhr. Spur 2 px, Fortschritt 5 px in Familienfarbe, dunkler Rand. **Hinter** dem Sprite: Spur; davor: Rest |
| Gate | Von `Threshold` bis 100 %, 14 px breit; im Fenster weiß. In Ruhe nur das Gate mit 55 % Deckkraft |
| Taktpunkte | Bei ⅓ und ⅔ von `Threshold` |
| Counter | Rechtsbündig x 386, Unterkante y 140 |
| Lichtkreis | (185 / 455, 290), Radius 58·√(MaxHP/100) × 24 % Höhe, Licht = HP-Anteil; Verlust kurz rot |
| HP, Zustände | y 310, Schrift ×3 (unter 30 %: ×4); Gift links, Blut und Slow rechts |
| Gegnerkette | y 46 bis 90; Finisherflug (455, 96) nach (203, 176) im Bogen |
| Skills, Treffer | Je 148 × 150 ab x 0, 148, 344, 492, y 330; Reihenfolge = L1, X, Y, R1 |
| Skills, Bild | Mitte x 70, 207, 433, 570, Grundlinie y 440. Klein 8 × 13, groß 12 × 22 Pixel, ×4; Finisher bereit: nur das große, ×5, mit Lichtkegel |
| Fußlinie | y 474, 104 × 4: nur wenn drückbar |
| Kristall | (320, 402), Radius 33 |
| Verlassen / Rückfrage | (0, 0, 72, 72) / (210, 0, 220, 72) |
| Farben | Tinte `#120d1a`, Elfenbein `#fbefd5`, Steel `#ffa53a`, Venom `#86e65c`, Blood `#ff6ac6`, Licht `#ffdf9a`/`#fff4d4`, Kraft `#5d86d6`, gesperrt `#a79fb0` |

Abgelehnt: Button und Kristall wackeln 300 ms. Auswahl per Steuerkreuz: vier weiße Ecken, erst nach dem ersten Tastendruck. Alle Zeichen liegen in `glyphs.png` (24er-Zellen; Spalten: voll, Umriss, gepunktet), die 5×7-Schrift im Prototyp.

**Für den Code:** Core braucht zur Anzeige noch „Zug verworfen“ (mit Fortschritt und altem Counter), „unterbrochen bei x %“ und Zugriff auf Restticks. In `input_js.go` zählen Tipps neben oder unter dem Bild (ab y 330) zum nächsten Button; so werden die schwarzen Ränder Teil der Buttons. „Continue“ reagiert erst nach 0,8 s, sonst tippt man es im Kampfrausch weg.

## Verbleibende Texte

- **Kampf:** Zahlen, Gegnername, Gebietsname (erste Ebene), LEVEL n, GIVE UP?
- **Rang 1 und Training:** Namen der Züge, GATE +n%
- **Menüs:** THE ADVENTURES OF TAU & RIVA, EXPLORE, SUPPLIES, TRAINING, OPTIONS, RANK n, Gebietsnamen, ATTACK TAP/AUTO, SOUND OFF/ON, Version, QUIT (nur Desktop, oben links)
- **Ende:** VICTORY, DEFEATED, RUN LOST, CONTINUE

„Points“ entfällt, bis man sie ausgeben kann.

## Vorschläge zu Regeln (nicht umgesetzt)

1. **Gate ab 85 % statt 90 %.** Bei Hieb sind es heute 50 ms, also 3 Bilder; das löst keine Anzeige. Gerechnet (nicht gemessen), bei 25 ms Streuung und perfekt gezieltem Drücken: 68 % Treffer heute, 87 % mit 85 %.
2. **Touch-Ausgleich:** Im Browser bis etwa 30 ms vor dem Gate noch als Treffer werten.
3. **Supplies in die Gebietswahl** ziehen („+1“ neben dem Vorrat). Ein Bildschirm weniger.
