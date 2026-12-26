# Artwork zur Story

Große, stimmungsvolle Bilder zur Story (2560x1440). Nichts davon ist im Spiel, die Standbilder der Szenen zeichnet weiterhin `art/story.py`.

Einmalig: `pip install scipy numba opencv-python-headless`

`python3 art/artwork/act1.py <Ordner> [Bild ...] [-w Breite] [-s Strahlen]` zeichnet die Bilder zu Akt 1. Mit `-w 1280 -s 6` dauert ein Entwurf etwa 30 Sekunden, ein fertiges Bild ein bis zwei Minuten.

- `trace.py`: ein kleiner Raytracer. Die Farbe einer Fläche mischt das Licht nicht frei, es wählt sie aus der Farbreihe des Materials, darum sehen die Bilder gemalt aus und passen zum Spiel.
- `model.py`: nimmt eine Figur oder ein Ding aus `art/` als 3D-Modell auf und stellt es in die Szene.
- `people.py`: Tau und Riva, feiner als im Kampf, mit Händen, Blick und Mund je Pose. `cast` holt jede andere Figur in einer ihrer Posen.
- `craft.py`: das Schiff und seine Teile mit einzelnen Blechen, Nieten, Rohren und Räumen hinter den Fenstern. Umriss, Farben und Maße kommen von `../ship.py`.
- `sheet.py`: die Referenzblätter zu Tau, Riva und den Bossen von Akt 1 (`python3 art/artwork/sheet.py <Ordner>`), nach jeder Änderung an einem Modell neu erzeugen.
- `covers.py`: die Cover der Akte nach dem ersten (Spoiler, dem Auftraggeber nicht zeigen).
- `sets.py`: Himmel, Wolken, Boden, Gras, Bäume, Dampf und die letzte Farbstimmung.
- `act1.py`: die Bilder. `cover` ist flach wie ein Plakat gedruckt (`flat`, `pencil`), die Szenen sind räumlich. Ein neuer Akt bekommt eine eigene Datei mit `PICTURES`.

Bilder späterer Akte verraten die Story, also gehören sie ins Story-Dokument und nicht in Nachrichten an Martin.
