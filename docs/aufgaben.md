# Aufgaben

Gemeinsame Liste für alle Sessions, die an diesem Repo arbeiten: das Projekt, einzelne Tasks und der PC. Sie sehen einander nicht, nur dieses Repo. Stand: 25.12.2026, live ist 0.16.0.

## Wie parallele Sessions sich nicht in die Quere kommen

1. **Zuerst holen:** `git fetch`, dann `dev` und diese Liste auf GitHub lesen, nicht die eigene alte Kopie.
2. **Aufgabe belegen:** in der Tabelle „belegt“ mit Datum und Branch eintragen und nur diese Änderung sofort nach `dev` pushen. Ist sie schon belegt, eine andere nehmen oder Martin fragen.
3. **Eigener Branch** je Aufgabe, von `origin/dev`. Neues in neue Dateien, gemeinsame Dateien nicht umsortieren oder neu formatieren.
4. **Vor jedem Push** nach `dev` noch einmal holen und zusammenführen, danach alle Prüfungen laufen lassen. Nie mit Gewalt pushen.
5. **Erzeugte Dateien** bei Konflikten nie von Hand mischen: erst die Skripte in `art/` zusammenführen, dann `python3 art/build.py` und `gofmt -w atlas.go` (`atlas.go`, `props.png`, Figuren).
6. **Version** erst direkt vor dem Release erhöhen, auf die nächste freie nach `git fetch --tags`. Fertige und geprüfte Features dürfen ohne Rückfrage nach `dev` und `main`.
7. **Fertig:** Zeile auf „fertig“ setzen, `docs/konzept.md` anpassen.

## Offen

| Nr | Aufgabe | Wer | Stand |
|---|---|---|---|
| 1 | Bilder je Gebiet nachladen, kleinerer Start | Projekt „One against“ | fertig 25.12.2026, 0.15.0 |
| 2 | Broken Quarry (Earth) | Projekt, `claude/project-thread-uy3cpc` | fertig 26.12.2026, 0.56.0 |
| 3 | Mosswood (Forest) | Projekt, `claude/project-thread-uy3cpc` | fertig 26.12.2026, 0.56.0 |
| 4 | Silent Lake (Frost) | Projekt, `claude/project-thread-uy3cpc` | fertig 26.12.2026, 0.56.0 |
| 5 | Dusk Rooftops (Shadow) | Projekt, `claude/project-thread-27rl5v` | belegt 26.12.2026, siehe 44 |
| 6 | Glass Fair (Illusion) | Projekt, `claude/project-thread-27rl5v` | belegt 26.12.2026, nach 5 |
| 7 | Thunder Mast (Storm) | Projekt, `claude/project-thread-uy3cpc` | fertig 26.12.2026, 0.56.0 |
| 8 | The Mute Opera (Mesmer) | Projekt, `claude/project-thread-27rl5v` | belegt 26.12.2026, nach 6 |
| 9 | Neon Alley (Neon) | Projekt | fertig |
| 10 | Test auf dem RG 35 | PC | frei |
| 11 | Ungepushte Änderungen vom PC retten | PC | frei |
| 12 | Balance und Gate | – | frei |
| 13 | Kleinigkeiten im Kampfbild | – | frei |
| 14 | Umbau auf Ausrüstung: Waffe, Handschuhe, Rüstung, Schmuck | Projekt | fertig in 0.16.0 |
| 15 | Menüführung: Startmenü, Gebietsauswahl, Tasten für den RG 35 | Projekt | fertig 25.12.2026, 0.18.0 |
| 16 | Ausrüstung Stufe 2: nicht gefundene Skills in der Skill-Liste herstellen (`docs/konzept.md`) | – | frei |
| 17 | Ausrüstung Stufe 3: neue Stücke in Booster-Packs, zuerst ein Satz aus Cinder Works | – | frei |
| 18 | Ausrüstung, Beute und Edelsteine für neue Spieler verständlich machen (ein Bildschirm statt zwei) | Projekt | fertig 25.12.2026, 0.19.0 |
| 19 | Mehr räumliche Tiefe in den Hintergründen (`depth.go`, `art/depth.py`, Vorbilder `art/scene_meadow.py` und `art/scene_tower.py`) | Projekt | fertig 25.12.2026, 0.25.0: alle Gebiete. Neue Gebiete bitte gleich so bauen und mit `art/shots/contrast.sh` messen |
| 20 | Arc 1: Schiff auf dem Startbildschirm, Bildschirm „Ship“, Fundszenen, Dach in der Gebietsliste, Auftakt und Ende (`core/ship.go`, `ship.go`) | Projekt, World Builder | Schiff, Teile und Fundszenen fertig in 0.23.0. Dach, Auftakt und Ende fertig in 0.24.0 |
| 21 | Arc 1, Schritt 2: gespiegelter Kampf gegen Another, Balance und Belohnung (nur `core/`; Gebietsliste und Bilder machen andere) | Projekt | fertig 25.12.2026 auf `dev`, für Spieler erst sichtbar, wenn die Karte „First Light“ in der Gebietsliste steht |
| 22 | Arc 1: Bilder und Gestaltung. Schiff und Teile (`art/ship.py`, `shipart.go`), Startbildschirm, Ship und Fundszene, danach Another und das Dach | Projekt, UI Designer | fertig 25.12.2026: auch die sechs Standbilder (`art/story.py`), der kleine Hopper am Rand jedes Gebiets und der leere Sockel im Midnight Tower |
| 23 | Burn der Gegner macht keinen Schaden (Rundung), danach Cinder Works ausgleichen (`core/status.go`, `TUNE` in `art/skilldata.py`) | Projekt | fertig 25.12.2026, kommt mit 0.24.0 |
| 24 | Karte der Green World, Bilder und Gestaltung: `art/map.py`, `assets/map_green.png`, `town_*`, Aussehen von `map.go` (Regeln und Veröffentlichung macht der Thread „Schiff und Teile-Funde“) | Projekt, UI Designer | fertig 25.12.2026 auf `dev` |
| 25 | Karte der Green World, Regeln und Bedienung: `core/map.go`, `greenSpots` in `core/content.go`, einfache Fassung von `map.go`, danach Veröffentlichung | Projekt, World Builder | fertig 25.12.2026, 0.26.0. Ersetzt `showAreas` |
| 26 | Haltepunkte auf den Wegen der Karte (`Spot.Stop` in `core/map.go`, `greenSpots`), Aussehen in `map.go` | Projekt, World Builder und UI Designer | fertig 25.12.2026, 0.27.0 |
| 27 | Dorf in Highbough: Händler, Quests, Schmied (Ausrüstung zieht aus dem Startmenü dorthin, neu: Stücke verbessern). `core/village.go`, `core/quest.go`, `village.go`, `art/village.py`, Schild für Städte auf der Karte | Projekt, `claude/project-thread-6km57o` | fertig 25.12.2026, Schilder 0.28.0, Dorf 0.29.0 |
| 28 | Mehr Inhalte fürs Dorf aus dem Story-Dokument: Quests, Zeilen (`core/content.go`, `core/quest.go`, `core/village.go`, `village.go`) | Projekt, `claude/project-thread-6km57o` | fertig 25.12.2026, 0.30.0 |
| 29 | Ersten Akt polieren: Ergebnis eines Laufs (`fight.go`, `goals.go`, `core/run.go`), Hinweis zum nächsten Rang auf der Karte, kleine Fehler | Projekt, `claude/project-thread-odwmqx` | fertig 25.12.2026, 0.31.0 |
| 30 | Finale des ersten Akts umbauen (`core/finale.go`, `leap.go`, `story.go`, das Dach, `art/story.py`, Texte dazu). Achtung, Spoiler: Martin nichts davon verraten | Projekt, `claude/project-thread-cqmchu` | fertig 25.12.2026, 0.32.0 |
| 31 | Skills mit Kosten verlieren die Kombo und geben einen Folgeeffekt (`docs/skills/skills.json`, `core/effect.go`, `core/skill.go`, `core/fighter.go`, Anzeige in `fight.go` und `lists.go`, Balance aller Gebiete) | Projekt, `claude/project-thread-hc9dfp` | fertig 25.12.2026, 0.33.0 |
| 32 | Debuffs, Buffs und Edelsteine nach und nach freischalten (`core/lesson.go`, `core/profile.go`, `core/gem.go`, `core/skill.go`, Texte in `docs/skills/skills.json`, Anzeigen dazu) | Projekt, `claude/project-thread-ft0yth` | fertig 25.12.2026, 0.34.0; ohne Edelstein am Ende von Akt 1 seit 0.34.1 |
| 33 | Angehängte zweite Sätze aus Hinweisen, Menüs und Skill-Texten streichen (`core/content.go`, `docs/skills/skills.json`, `goals.go`, `village.go`) | Projekt, `claude/project-thread-66cabs` | fertig 25.12.2026, 0.34.2 |
| 34 | Pause im Kampf: Button oben rechts, Start auf dem RG 35 (`core/run.go`, `core/input.go`, `fight.go`, `input_*.go`) | Projekt, `claude/project-thread-s8q3qw` | fertig 25.12.2026, 0.35.0 |
| 35 | Dialoge und Quest-Texte: angehängte zweite Sätze streichen oder in den ersten aufnehmen (nur Texte in `core/content.go`) | Projekt, `claude/project-thread-66cabs` | fertig 25.12.2026, 0.35.1 |
| 36 | Booster neu gestalten: Illustration und Öffnen-Bildschirm (`pack.go`, `art/`, Anzeige der Scrap Parts). Regeln in `core/` macht der Thread „Booster auf 2 Skills umstellen“ | Projekt, `claude/project-thread-xqxqqi` | fertig 26.12.2026, 0.39.0 |
| 37 | Skills mit mehr Wirkung: Kraft für den Rest des Kampfes, längere Buffs, mehr Folgeeffekte, spürbarere Treffer, Balance (`docs/skills/skills.json`, `core/effect.go`, `core/skill.go`, `core/fighter.go`, `core/skills.json`, `fight.go`, `juice`) | Projekt, `claude/project-thread-hc9dfp` | fertig 26.12.2026, 0.38.0 |
| 38 | Info-Ansicht für Skills: erklärt den Skill und automatisch alle seine Effekte, erreichbar aus Skill-Liste, Ausrüstung und Booster (neu: `core/info.go`, `info.go`; je eine Zeile in `core/skilllist.go`, `core/equipment.go`, `core/scout.go`, `describe` in `lists.go`) | Projekt, `claude/project-thread-8vmzfo` | fertig 26.12.2026, 0.36.0 |
| 39 | Booster geben zwei Skills aus einer Loottable, Doppelte werden zu Scrap Parts, seltene Skills kommen vom Boss (`core/scout.go`, `core/content.go`, `core/profile.go`, `core/challenge.go`) | Projekt, `claude/project-thread-ukc6xz` | fertig 26.12.2026, 0.37.0 |
| 40 | Optionen: Knopf, der den Spielstand löscht und von vorn beginnt, mit Rückfrage (`core/town.go`, `core/content.go`, `draw.go`) | Projekt, `claude/project-thread-f2lmqf` | fertig 26.12.2026, 0.40.0 |
| 41 | Fortschritt des Akts in Prozent auf der Karte, sobald das Finale geschafft ist (`core/challenge.go`, `core/lesson.go`, `core/profile.go`, `map.go`) | Projekt, `claude/project-thread-4gb7yw` | fertig 26.12.2026, 0.41.0 |
| 42 | Akt 1: Erreichbarkeit der Challenges und Achievements als Test (`core/challenge_test.go`, `core/balance_test.go`), klarere Story-Texte (nur Texte in `core/content.go`) | Projekt, `claude/project-thread-odwmqx` | fertig 26.12.2026, 0.42.0 |
| 43 | Akt 1 weiter polieren: abwechslungsreichere Wiederholungen in Graveyard und Midnight Tower, Kurve bei Cinder Works und Jungle, je eine Überraschung im Kampf für Cinder Works und Midnight Tower (`core/run.go`, `core/enemy.go`, `core/skills.json`, `core/content.go`, `fight.go`, `scene.go`) | Projekt, `claude/project-thread-odwmqx` | fertig 26.12.2026, 0.43.0 |
| 44 | Zweiter Akt, Schritt für Schritt (Achtung, Spoiler: Martin nichts davon verraten). Zuerst: zweite Welt mit Karte, Wechsel mit L und R, Ankunft, erstes Gebiet, Währung aus Quests, erster Edelstein (`core/content.go`, `core/map.go`, `core/challenge.go`, `core/quest.go`, `core/village.go`, `core/ship.go`, `core/story.go`, `core/gem.go`, `map.go`, `village.go`, `ship.go`, `world.go`, `art/`) | Projekt, `claude/project-thread-27rl5v` | Schritt 1 (Welt, Karte, Dusk Rooftops, Quests, Favours) fertig 26.12.2026, 0.46.0; Glass Fair und The Mute Opera fertig, 0.49.0; Finale und klarere Texte fertig, 0.52.0 |
| 45 | Händler: nur Vorräte und Schrott, Splitter erst mit ihrem Edelstein, Schrott verkaufen (`core/village.go`, `village.go`, `core/content.go`) | Projekt, `claude/project-thread-6km57o` | fertig 26.12.2026, 0.44.0 |
| 46 | Jeder Rang kommt einen Lauf früher (`core/content.go`, `core/profile.go`) | Projekt, `claude/project-thread-odwmqx` | fertig 26.12.2026, 0.43.1 |
| 47 | Handbuch im Hauptmenü: erklärt Regeln, Effekte, Gebiete, Gegner und Systeme, Unbekanntes bleibt verdeckt (neu: `core/guide.go`, `guide.go`; Knopf in `core/town.go`) | Projekt, `claude/project-thread-kdrk8y` | fertig 26.12.2026, 0.45.0 |
| 48 | Another hält den Kern nur mit dem linken Arm davor (`art/another.py`, `art/ship.py`) | Projekt, `claude/project-thread-pjjb5w` | fertig 26.12.2026, 0.44.1 |
| 49 | Zwei Helden, Tau und Riva: neu gezeichnet, der Skill entscheidet, wer den Zug macht (neu: `pair.go`, `art/rig.py`, `art/hero.py`, `art/partner.py`; `core/story.go`, `core/equipment.go`, alle Standbilder mit dem Helden) | Projekt, `claude/project-thread-ghyvk2` | fertig 26.12.2026, 0.48.0 |
| 50 | Achievements und Skills einzeln neben den Prozenten auf der Karte (`map.go`, `core/challenge.go`) | Projekt, `claude/project-thread-4gb7yw` | fertig 26.12.2026, 0.46.1 |
| 51 | Neuer Titel „The Adventures of Tau & Riva“: Titelbild beim Start (neu: `core/title.go`, `title.go`), Zeichen & in der Schrift (`art/ui.py`), Name der Web-App, Doku. Schriftzug am Schiff und Speicherort bleiben | Projekt, `claude/project-thread-uji0qh` | fertig 26.12.2026, 0.47.0 |
| 52 | Prototyp „Free roam: Unsold Acres“ unter Options > Prototypes: laufen, Zufallskämpfe im Gras, eigener Spielstand bleibt unberührt (neu: `core/roam.go`, `core/prototype.go`, `roam.go`, `art/acres.py`, `art/walk.py`; kleine Haken in `core/run.go`, `core/input.go`, `input_*.go`, `core/town.go`, `draw.go`) | Projekt, `claude/project-thread-5zdwoe` | fertig 26.12.2026, 0.50.0 |
| 53 | Neue Schrift mit Klein- und Großbuchstaben (neu: `art/font.py`, `art/fonts/`, `letters.go`, `assets/font.png`; `hud.go`, `art/ui.py`, `art/ship.py`, kleine Abstände in den Bildschirmen) | Projekt, `claude/project-thread-sv9x8l` | fertig 26.12.2026, 0.51.0 |
| 54 | Code-Review, Fehlersuche und Aufräumen im ganzen Code. Zuerst das, woran niemand arbeitet: `core/` ohne `run.go`, `input.go`, `town.go` und Inhalte, dann `web/`, Speichern, Eingabe. Dateien aus 44, 52 und 53 zuletzt und nur mit kleinen Änderungen | Projekt, `claude/project-thread-mpee2a` | fertig 26.12.2026, 0.51.1 |
| 55 | App-Icon mit Tau und Riva statt des Platzhalters (neu: `art/icon.py`; `web/icons/`, `web/manifest.webmanifest`, `web/index.html`) | Projekt, `claude/project-thread-ufux7z` | fertig 26.12.2026, 0.50.1 |
| 56 | Artwork zur Story: Zeichenwerkzeug und 14 große Bilder zu Akt 1, nichts davon im Spiel (neu: `art/artwork/`) | Projekt, `claude/project-thread-i66saf` | fertig 26.12.2026. Dazu Standbild `takeoff` ohne die Bosse, 0.54.1, und das Schiff im Spiel ausgearbeitet (`art/ship.py`, `Canvas.mark` in `art/raster.py`), 0.56.1 |
| 57 | Dialog vor jedem Boss: wer das ist, warum er unser Teil hat, warum gekämpft wird (neu: `core/words.go`; `core/run.go`, `fight.go`, Gebiete von Akt 1 in `core/content.go`). Dazu der neue Prolog | Projekt, `claude/project-thread-odwmqx` | fertig 26.12.2026, 0.53.0 |
| 58 | Dritter Akt, Schritt für Schritt (Achtung, Spoiler: Martin nichts davon verraten): dritte Welt, eine neue Kampfregel, vier Gebiete, Loadouts, Finale (neu: `core/tide.go`, `core/preset.go`; `core/content.go`, `core/run.go`, `core/fighter.go`, `core/quest.go`, `fight.go`, `world.go`, `art/`). Nimmt 2, 3, 4 und 7 mit | Projekt, `claude/project-thread-uy3cpc` | fertig 26.12.2026, 0.56.0 |
| 59 | In Dialogen hat der Name vor dem Doppelpunkt eine Farbe: Riva orange, Tau hellbraun, alle anderen blau (neu: `core/voice.go`; `voices` in `core/content.go`, `write` in `hud.go`) | Projekt, `claude/project-thread-sv9x8l` | fertig 26.12.2026, 0.54.0 |
| 60 | Free roam nach Martins Test: Stick unter dem Daumen, Truhe (`art/chest.py`), Quests, die kein starker Gegner sind | Projekt, `claude/project-thread-5zdwoe` | fertig 26.12.2026 |
| 61 | Geöffnete Dose zeigt neue Skills nur noch, ohne „Pay once“ und „Equip“, mit Hinweis auf das Schiff | Projekt, `claude/project-thread-5zdwoe` | fertig 26.12.2026, 0.55.1 |
| 62 | Vierter Akt, Schritt für Schritt (Achtung, Spoiler: Martin nichts davon verraten): eine neue Kampfregel, neues Skill-Set, drei Gebiete; das Finale wird gebaut, aber erst mit dem fünften Akt geöffnet (neu: `core/stamp.go`; `core/content.go`, `core/run.go`, `core/fighter.go`, `docs/skills/skills.json`, `fight.go`, `world.go`, `art/`) | Projekt, `claude/project-thread-ilnfuv` | fertig 26.12.2026: Gebiete in 0.58.0, Finale in 0.63.0 hinter `preview`; der fünfte Akt öffnet es |
| 63 | Rang öffnet jeden Akt (zusätzlich zum Finale davor), Quests und die Truhe geben Rang-Erfahrung (`core/content.go`, `core/profile.go`, `core/challenge.go`, `core/map.go`, `core/quest.go`, `village.go`, `map.go`) | Projekt, `claude/project-thread-gdzu5n` | fertig 26.12.2026, 0.57.0. Neue Welten brauchen `World.Rank`, empfohlen 11 für Akt 4 und 13 für Akt 5 |
| 64 | Mehr Nähe zwischen Tau und Riva (Achtung, Spoiler: Martin nichts davon verraten): neue Seiten und Szenen in den Akten 1 bis 3, Handschlag vor jedem Lauf, Gesten im Kampf, Tag und Nacht mit Abenden an Bord (`core/story.go`, `core/run.go`, Texte in `core/content.go`, `pair.go`, `scene.go`, `fight.go`, `art/story*.py`; neu: `core/day.go`, `core/shake.go`) | Projekt, `claude/project-thread-smq0ul` | fertig 26.12.2026 |
| 67 | Free roam „Unsold Acres“ als fertiger Modus: Kapitel je Bereich, Wetter, echter Lohn, sechs extra seltene Skills, Speichern im Lauf, letzter Gegner (`core/roam*.go`, `roam.go`, neues Set in `docs/skills/skills.json`, `core/content.go`). Danach Boss Rush bei 100 % eines Akts (neu: `core/rush.go`, `rush.go`; `map.go`) | Projekt, `claude/project-thread-5zdwoe` | fertig 26.12.2026, 0.61.0, 0.64.0 und 0.66.0 |
| 65 | Skills ausbalancieren, Zusammenspiel verschiedener Skills stärken: Simulation aller Builds, danach Werte (neu: `core/builds_test.go`; `docs/skills/skills.json`, `TUNE` in `art/skilldata.py`, `core/skills.json`; bei Bedarf `core/effect.go`, `core/skill.go`). Bei Konflikten in `core/skills.json` neu erzeugen, nicht mischen | Projekt, `claude/project-thread-80q4km` | fertig 26.12.2026, 0.65.0 |
| 66 | Sternenkarte: Das Schiff fliegt von Planet zu Planet, statt die Welten durchzuschalten (neu: `core/chart.go`, `chart.go`, `art/chart.py`; kleine Haken in `core/map.go`, `core/content.go`, `pictures.go`, `draw.go`, `core/guide.go`). Jede Welt in `Worlds` braucht danach einen Platz in `Regions`, ein Test meldet fehlende | Projekt, `claude/project-thread-f9252l` | fertig 26.12.2026, 0.60.0 |
| 68 | Chance auf den seltenen Skill vor dem Start zeigen, Scout-Schritt auch für eine Niederlage beim Boss (`core/scout.go`, `core/run.go`, `goals.go`, `fight.go`) | Projekt, `claude/project-thread-ebxf33` | fertig 26.12.2026, 0.59.0 |
| 69 | Mehr verschiedene Gegner: jedes Gebiet hat mindestens vier, jede Nacht mindestens drei, nie zweimal derselbe hintereinander. Acht neue Figuren (neu: `art/dandelion.py`, `gnome.py`, `toast.py`, `sloth.py`, `rabbit.py`, `brick.py`, `penguin.py`, `weathercock.py`), Gäste aus anderen Gebieten (`Guests` und `nights` in `core/content.go`, `core/finale.go`, `world.go`, `docs/skills/skills.json`) | Projekt, `claude/project-thread-f9252l` | fertig 26.12.2026, 0.67.0 |
| 70 | Fünfter Akt, das Ende der ersten Saga (Achtung, Spoiler: Martin nichts davon verraten): fünfte Welt, eine neue Kampfregel, neues Skill-Set, Gebiete, Finale; öffnet dabei das Finale des vierten Akts (`core/content.go`, `core/finale.go`, `core/run.go`, `docs/skills/skills.json`, `fight.go`, `world.go`, `art/`) | Projekt, `claude/project-thread-v8fm66` | fertig 26.12.2026, 0.69.0 |
| 71 | Zweiter Akt nach dem Review (Achtung, Spoiler: Martin nichts davon verraten): Himmel über Dusk Rooftops, Riesenrad in Glass Fair, Soot Owl, eine Zeile Gerede (`art/scene_dusk.py`, `art/scene_fair.py`, `art/sootowl.py`, `core/content.go`) | Projekt, `claude/project-thread-27rl5v` | fertig 26.12.2026, 0.67.1 |
| 72 | Nachbesserung am dritten Akt (Achtung, Spoiler: Martin nichts davon verraten): neue Szene nach dem dritten Gebiet, Leute der Stadt mit Beinen (neu: `art/townsfolk.py`; `art/story_low.py`, `core/content.go`), einzelne Bilder, Karte | Projekt, `claude/project-thread-uy3cpc` | fertig 26.12.2026, 0.67.2 |
| 73 | Eine Bordküche für alle Akte (Achtung, Spoiler: Martin nichts davon verraten): neu `art/galley.py`, `galley.go`, `core/galley.go`; `art/story_home.py`, `kitchen` in `art/story_dusk.py`, Bilder `quarrel` und `promise` | Projekt, `claude/project-thread-smq0ul` | fertig 26.12.2026, 0.68.0 |
| 74 | Sechster Akt, parallel zu 70 (Achtung, Spoiler: Martin nichts davon verraten): zuerst eine neue Regel allein (neu: `core/fork.go`, `fork.go`), danach Welt, Skill-Sets, Gebiete, Finale (neu: `core/content_august.go`, `art/`). Erscheint erst nach 70. Gemeinsame Dateien nur mit kleinen Haken | Projekt, `claude/project-thread-aeha5q` | fertig 26.12.2026, 0.70.0 |
| 75 | Siebter und achter Akt zusammen, parallel zu 74 (Achtung, Spoiler: Martin nichts davon verraten): neu `core/content_rounds.go`, `core/oven.go`, `core/echo.go`, zwei kleine Skill-Sets, zwei Gebiete, Karte, Regel für Welten ohne Finale, `art/`. Erscheint erst nach 74. Gemeinsame Dateien nur mit kleinen Haken | Projekt, `claude/project-thread-koyp06` | fertig 26.12.2026, 0.71.0 |
| 76 | Neunter Akt, parallel zu 75 (Achtung, Spoiler: Martin nichts davon verraten): neu `core/content_bay.go`, `core/bay.go`, zwei kleine Skill-Sets, zwei Gebiete, Finale, Karte, `art/`. Erscheint erst nach 75. Gemeinsame Dateien nur mit kleinen Haken | Projekt, `claude/project-thread-6a7l9j` | fertig 26.12.2026, 0.72.0 |
| 77 | Zehnter Akt, parallel zu 76 (Achtung, Spoiler: Martin nichts davon verraten): neu `core/content_picnic.go`, `core/picnic.go`, `core/tier.go`, ein kleines Skill-Set, ein Gebiet auf der Karte der siebten Welt, erste Stufe für Ausrüstung beim Schmied, `art/`. Erscheint erst nach 76. Gemeinsame Dateien nur mit kleinen Haken | Projekt, `claude/project-thread-sq0zkb` | fertig 26.12.2026, 0.73.0 |
| 78 | Elfter Akt, parallel zu 77 (Achtung, Spoiler: Martin nichts davon verraten): neu `core/content_guffaw.go`, `core/mood.go`, `mood.go`, zwei kleine Skill-Sets, zwei Gebiete, Karte, `art/`. Erscheint erst nach 77. Gemeinsame Dateien nur mit kleinen Haken | Projekt, `claude/project-thread-7b5oy2` | fertig 26.12.2026, 0.74.0 |
| 79 | Zwölfter Akt (Achtung, Spoiler: Martin nichts davon verraten): neu `core/content_house.go`, `core/house.go`, `house.go`, ein kleines Skill-Set, ein Gebiet auf der Karte der siebten Welt, `art/`. Gemeinsame Dateien nur mit kleinen Haken | Projekt, `claude/project-thread-hgja46` | fertig 26.12.2026, 0.75.0 |
| 80 | Dreizehnter Akt, parallel zu 79 (Achtung, Spoiler: Martin nichts davon verraten): neu `core/content_post.go`, `core/mail.go`, `mail.go`, zwei kleine Skill-Sets, zwei Gebiete, Karte, `art/`. Erscheint erst nach 79. Gemeinsame Dateien nur mit kleinen Haken | Projekt, `claude/project-thread-dfw9xb` | fertig 26.12.2026, 0.76.0 |
| 81 | Vierzehnter Akt, parallel zu 80 (Achtung, Spoiler: Martin nichts davon verraten): neu `core/content_yesterday.go`, `core/yesterday.go`, `yesterday.go`, ein Skill-Set, drei Gebiete, Finale, Karte, `art/`. Erscheint erst nach 80. Gemeinsame Dateien nur mit kleinen Haken | Projekt, `claude/project-thread-vcs38s` | fertig 26.12.2026, 0.77.0 |
| 82 | Fünfzehnter Akt, parallel zu 81 (Achtung, Spoiler: Martin nichts davon verraten): neu `core/content_shelf.go`, `core/pull.go`, `shelf.go`, ein kleines Skill-Set, ein Gebiet auf der Karte der dritten Welt, `art/`. Erscheint erst nach 81. Gemeinsame Dateien nur mit kleinen Haken | Projekt, `claude/project-thread-l3e5ky` | fertig 26.12.2026, 0.78.0 |
| 83 | Sechzehnter Akt (Achtung, Spoiler: Martin nichts davon verraten): neu `core/content_even.go`, `core/nod.go`, `nod.go`, drei kleine Skill-Sets, drei Gebiete, Finale, Karte, `art/`. Gemeinsame Dateien nur mit kleinen Haken | Projekt, `claude/project-thread-j9ibr6` | fertig 26.12.2026, 0.79.0 |
| 84 | Qualitätskontrolle der Akte 2 bis 16 (Achtung, Spoiler: Martin nichts davon verraten): jeden Akt an Akt 1 messen und gezielt nachbessern (Überraschungen der Bosse, Nächte, Dialoge, Texte, Bilder, Balance). Gemeinsame Dateien nur mit kleinen Änderungen | Projekt, `claude/project-thread-visi0r` | fertig 26.12.2026, 0.80.0 |
| 85 | Kurze Szene nach dem Ende jedes Akts, alle 16 Akte (Achtung, Spoiler: Martin nichts davon verraten, auch nicht zu Akt 1): neu `core/content_after.go`, 15 Standbilder aus `art/story_after.py`; kleine Haken in `core/late.go` und `core/story.go` | Projekt, `claude/project-thread-2ygpvc` | fertig 26.12.2026, 0.81.0 |
| 86 | Alle Spieltexte überarbeiten: angehängte Sätze und andere KI-Muster streichen, zuerst Menüs, Skills, Handbuch, Quests, Meldungen, danach die Dialoge; jede Figur mit eigener Stimme (Achtung, Spoiler: Martin nichts davon verraten). Nur Texte | Projekt, `claude/project-thread-pgznes` | fertig 26.12.2026, Akt 1 und 2 in 0.82.0, der Rest in 0.82.1 |
| 87 | Zwei Schwierigkeiten, Easy und Normal: Auswahl am Anfang und in den Optionen, auf Normal treffen große Züge der Gegner härter, wenn der Held sie nicht mit einem perfekten Zug abfängt (neu: `core/difficulty.go`, `core/difficulty_test.go`; kleine Haken in `core/profile.go`, `core/game.go`, `core/title.go`, `core/town.go` (nur Optionen), `core/run.go`, `core/effect.go`, `fight.go`, `draw.go`) | Projekt, `claude/project-thread-n0nssk` | fertig 26.12.2026, 0.85.0 |
| 88 | Hauptmenü wächst mit: Village, Handbuch-Einträge und Orte erst, wenn man hin kann; Training kommt ganz heraus, auch der Code (`core/town.go`, `core/training.go`, `core/map.go`, `core/guide.go`, `core/equipment.go`, `core/skilllist.go`, `core/preset.go`, `draw.go`, `fight.go`) | Projekt, `claude/project-thread-9g0iqe` | fertig 26.12.2026, 0.84.0 |
| 89 | Neue Versionen kommen zuverlässig bei installierten Spielen an: kleiner Startsatz im Service Worker, Übernahme durch die Seite, Knopf „Update“ (`web/sw.js`, `web/index.html`, `core/update.go`) | Projekt, `claude/project-thread-nre2bf` | fertig 26.12.2026, 0.83.0 |
| 90 | Basis-Angriff läuft immer von selbst, vier Skills zum Drücken, Schuhe als fünftes Teil, runde Uhr in der Mitte des Kampfbilds, Balance von Easy und Normal dazu (`core/fighter.go`, `core/buttons.go`, `core/equipment.go`, `fight.go`, `gear.go`, `art/gear.py`) | Projekt, `claude/project-thread-mpvd4s` | fertig 26.12.2026, 0.86.0 |
| 91 | Beschreibung eines Skills überall gleich groß (`lists.go`, `info.go`) | Projekt, `claude/project-thread-o2408u` | fertig 26.12.2026, 0.86.2 |
| 92 | Troll, Polisher, Doorman und Patchwork auf einen Blick erkennbar: klarer Umriss, freies Gesicht, wenige große Farbflächen (`art/troll.py`, `art/polisher.py`, `art/doorman.py`, `art/patchwork.py`) | Projekt, `claude/project-thread-i66saf` | fertig 26.12.2026, 0.86.1 |
| 93 | Textfenster für alle Dialoge: der Text läuft Buchstabe für Buchstabe, ein Druck zeigt den Rest, der nächste geht weiter. Danach längere Dialoge, Akt für Akt, zuerst 1 und 2 (Achtung, Spoiler: Martin nichts verraten, was nach Dusk Rooftops kommt). Neu: `core/talk.go`, `talk.go`; `core/story.go`, `core/words.go`, `story.go`, `words` in `fight.go`, `spoken` in `roam.go`, Orte und Dorf, Dialogtexte in `core/content*.go` | Projekt, `claude/project-thread-xhndel` | fertig 26.12.2026, 0.88.0 |
| 94 | Akte 2 bis 16 für den Basis-Angriff, der von selbst läuft, nachprüfen: Bossregeln, Aufträge, Herausforderungen (Achtung, Spoiler: Martin nichts davon verraten). Nur Regeln und Zahlen in `core/` (Regeldateien der Bosse, `core/challenge.go`, Ziele in `core/content*.go`), keine Dialoge | Projekt, `claude/project-thread-visi0r` | fertig 26.12.2026, 0.87.1 |
| 95 | Bedienung: Zeichen für Energie, Ladezeit und Abklingzeit bei jedem Skill (neu: `cost.go`), Ausrüstung mit einem Druck aus Hauptmenü, Karte, Sternenkarte und vor einem Lauf, zweiter Druck auf Stück oder Skill geht weiter (`core/town.go`, `core/map.go`, `core/equipment.go`, `core/skilllist.go`, `lists.go`, `gear.go`, `info.go`, `map.go`, `goals.go`, `art/ui.py`) | Projekt, `claude/project-thread-mvhww3` | fertig 26.12.2026, 0.87.0 |
| 96 | Folgeeffekte warten auf den nächsten gedrückten Skill, der Basis-Angriff verbraucht sie nicht mehr, auch bei Gegnern; Texte und Balance dazu (`core/skill.go`, `core/effect.go`, `core/fighter.go`, ein Eintrag in `core/content.go`, `docs/skills/skills.json`) | Projekt, `claude/project-thread-mpvd4s` | fertig 27.12.2026, 0.89.1 |
| 97 | Der Spieler kämpft halb so schnell und wirkt doppelt so stark, das Tempo ist ein Wert (`core/fighter.go`, `core/effect.go`, `core/status.go`, `core/skill.go`, Zahlen in `core/content*.go`, Texte der Skills in `core/library.go`, Bossregeln und Herausforderungen, die Züge zählen) | Projekt, `claude/project-thread-mpvd4s` | fertig 27.12.2026, 0.90.0 |
| 98 | Die Uhr des Basis-Angriffs ist drückbar, per Tippen und mit A: beendet am goldenen Ende den laufenden Zug früh. Tau und Riva wechseln sich beim Basis-Angriff nach jeder Kombo ab (`pair.go`, `core/effect.go`, `core/fighter.go`, `core/bar.go`, `core/buttons.go`, `core/run.go`, `clock.go`) | Projekt, `claude/project-thread-mpvd4s` | fertig 27.12.2026, 0.91.0 |
| 99 | Jede gesprochene Zeile aller Akte lesen und in normales gesprochenes Englisch bringen, dazu das Stimmenblatt (`core/content*.go`, `docs/stimmen.md`; Achtung, Spoiler: Martin nichts davon verraten). | Projekt, `claude/project-thread-xhndel` | fertig 27.12.2026, 0.91.2 |
| 100 | Code-Review von allem seit 0.51.1: Speichern und Laden, Tempo des Helden, frühes Beenden, Basis-Angriff im Wechsel, danach die Regeln der Akte und das Zeichnen. Nur kleine Änderungen, Fehler mit Test (`core/`, `store_*.go`, `input_*.go`, `clock.go`, `pair.go`, `web/`) | Projekt, `claude/project-thread-uj3ffm` | fertig 28.12.2026, 0.95.1 und 0.97.1 |
| 101 | Story der Akte 1 bis 16 für die Veröffentlichung verfeinern: Gründe für jeden Kampf, Folgen danach, Seeds und Auflösungen, Widersprüche, flache Stellen, Entwicklung von Tau und Riva (nur Texte in `core/content*.go`; Achtung, Spoiler: Martin nichts davon verraten) | Projekt, `claude/project-thread-mqzo5b` | fertig 28.12.2026, 0.91.3 |
| 102 | Eine Schnittstelle für alles, was länger ist als ein Kampf (`venture` in `core/venture.go`, ersetzt `roam` und `rush` im `Run`), damit neue Modi keine eigenen Haken brauchen. Darauf zwei Modi unter Options > Prototypes: viele schwache Gegner vor dem Boss, und ein Boss, der nach jeweils 25 % geht und wiederkommt (neu: `core/arena.go`, `arena.go`; Haken in `core/town.go`, `draw.go`, Texte am Ende von `core/content.go`) | Projekt, `claude/project-thread-ke3vul` | fertig 28.12.2026, 0.92.0 |
| 103 | Free roam weiterbauen (`core/roam.go`, `core/trip.go`, `roam.go`, `roamZones` in `core/content.go`, `art/acres.py`) | Projekt, `claude/project-thread-ke3vul` | fertig 28.12.2026, 0.95.0 |
| 104 | Siebzehnter Akt (Achtung, Spoiler: Martin nichts davon verraten): neu `core/content_queue.go`, `core/queue.go`, `queue.go`, ein kleines Skill-Set, ein Gebiet, Karte einer neuen Welt, `art/`. Gemeinsame Dateien nur mit kleinen Haken | Projekt, `claude/project-thread-74t32d` | fertig 28.12.2026, 0.96.0 |
| 109 | Ambush Survival: Überfall auf Highbough, alle 20 Sekunden ein Helfer aus dreien, nach 2:30 Minuten der Boss (neu: `core/ambush.go`, `core/content_ambush.go`, `ambush.go`, `art/ambush.py`; kleine Haken in `core/town.go`, `core/day.go`, `core/map.go`, `fight.go`, `map.go`) | Projekt, `claude/project-thread-nc3ifi` | fertig 28.12.2026, 0.93.0 |
| 105 | Alle übrigen Texte lesen und in klares Englisch bringen: Skill-Beschreibungen, Edelsteine, Handbuch, Menüs, Meldungen. Nur Texte, keine Zahlen (`docs/skills/skills.json` nur `text`, `core/skills.json`, Texte in `core/content.go`) | Projekt, `claude/project-thread-o4w9cw` | fertig 28.12.2026, 0.91.3 |
| 107 | Alle 16 Akte auf Easy und Normal durchmessen und spielen: Wände, lange Strecken, Belohnungen, Zahlen der Skills (`core/skills.json` über `docs/skills/skills.json` und `TUNE`, Zahlen in `core/content*.go`, `core/pace_test.go`, `core/difficulty_test.go`; keine Dialoge. Achtung, Spoiler: Martin nichts davon verraten) | Projekt, `claude/project-thread-visi0r` | fertig 28.12.2026 (0.94.0, 0.97.0, 0.98.0) |
| 108 | Baukasten für neue Akte: ein Akt meldet sich an einer Stelle an (`core/act.go`, `core/acts.go`, `core/trick.go`, `act.go`, `art/acts.py`), Prüfskripte (`tools/act.py`), feste Vorlage (`docs/akte/`). Akte 16 bis 19 liegen darin | Projekt, `claude/project-thread-sehs0e` | fertig 28.12.2026 (0.99.0) |
| 110 | Zwanzigster bis dreiundzwanzigster Akt, einer nach dem anderen (Achtung, Spoiler: Martin nichts davon verraten): je ein Akt nach `docs/akte/README.md`, dazu die Skill-Verbesserungen beim Schmied | Projekt, `claude/project-thread-c8zzn2` | fertig 29.12.2026 |
| 116 | Tipp nach einer Niederlage: was an der Ausrüstung noch fehlt und wo es das gibt (neu: `core/tip.go`, `core/content_tip.go`, `tip.go`; kleine Haken in `core/run.go`, `core/difficulty.go`, `core/rush.go`, `core/arena.go`, `core/ambush.go`, `core/roam.go` und deren Bildschirmen) | Projekt, `claude/project-thread-9cf3y8` | fertig 29.12.2026, 0.102.0 |
| 111 | Edelsteine nur noch beim Schmied im Dorf: „Equipment“ zeigt sie an, freie Fassungen fallen auf, das Schild des Schmieds sagt es (`core/equipment.go`, `core/gem.go`, `core/village.go`, `gear.go`, `village.go`, Texte in `core/content.go`) | Projekt, `claude/project-thread-jtr11a` | fertig 29.12.2026, 0.103.0 |
| 112 | Normal fairer machen: Stärke der Gegner, Abklingzeit der Heil-Skills, Parieren, Boss Rush, Ambush Survival, Zahlen der Herausforderungen und Erfolge (`core/difficulty.go`, `core/challenge.go`, `core/rush.go`, `core/ambush.go`, Zahlen in `core/content*.go`, Simulation in `core/balance_test.go`) | Projekt, `claude/project-thread-ynjop6` | fertig 29.12.2026, 0.105.0 |
| 113 | Kurze Übergänge zwischen den Bildschirmen: Flug zu den Sternen, Beginn eines Kampfs, sonst eine kurze Blende (neu: `passage.go`; Haken in `main.go`) | Projekt, `claude/project-thread-71j10q` | fertig 29.12.2026, 0.101.0 |
| 118 | Blickrichtungen: Vor dem ersten Kampf schauen Tau und Riva den Gegner an, der spricht (`core/shake.go`), Bilder `quarrel`, `coat`, `whom`, `stove`, `helmet`, `plug` gedreht, Gesicht und Blasen von Admiral Puddle (`art/puddle.py`) | Projekt, `claude/project-thread-k16xfa` | fertig 29.12.2026, 0.104.1 |
| 119 | Prüfung für Blickrichtungen und verdeckte Augen (neu: `art/looks.py`, `art/looks.txt`; Teil von `tools/act.py check`), sechs weitere Bilder korrigiert | Projekt, `claude/project-thread-k16xfa` | fertig 29.12.2026, 0.105.2 |
| 117 | Zeichen für Währungen im Stil der Spielbilder, ein Bildschirm, der sie erklärt, Rang und Tageszeit oben auf der Karte, eigenes Zeichen für die Herausforderungen eines Gebiets (`art/ui.py`, `draw.go`, `map.go`, `goals.go`, `guide.go`, `village.go`, neu: `core/purse.go`, `purse.go`; je ein Knopf in `core/village.go` und `core/quest.go`) | Projekt, `claude/project-thread-43op6g` | fertig 29.12.2026 |
| 120 | Akte 24 bis 26, einer nach dem anderen nach `docs/akte/README.md` | Projekt, `claude/project-thread-9jjf0p` | fertig 29.12.2026, 0.107.0 bis 0.109.0 |
| 121 | Akte 27 bis 33, einer nach dem anderen nach `docs/akte/README.md` | Projekt, `claude/project-thread-n8470a` | fertig 30.12.2026, 0.110.0 bis 0.117.0 (ohne 0.113.0) |
| 122 | Zeichen der Tasten im Bau für das RG 35 | Projekt, `claude/project-thread-at3sgj` | fertig 29.12.2026, 0.109.1 |
| 123 | Akte 34 bis 41, einer nach dem anderen nach `docs/akte/README.md` | Projekt, `claude/project-thread-n8470a` | fertig 30.12.2026, 0.118.0 bis 0.125.0 |
| 124 | Quests des Tages: alle in einem Gebiet, nach jeder Nacht neue, Geschichten bleiben (neu: `core/daily.go`; `core/quest.go`, `core/day.go`, `Quests` in `core/content.go`, `map.go`, `village.go`) | Projekt, `claude/project-thread-hu3syw` | fertig 30.12.2026, 0.126.0 |
| 125 | Akte 42 bis 49, einer nach dem anderen nach `docs/akte/README.md` | Projekt, `claude/project-thread-zmfkjh` | fertig 30.12.2026, 0.128.0 und 0.130.0 bis 0.136.0 |
| 126 | Herausforderungen verständlich und schaffbar: genaue Texte, je Gebiet genau eine schwere (`core/challenge.go`, `goals.go`, nur die Listen `Challenges` in `core/content*.go`) | Projekt, `claude/project-thread-qaehas` | fertig 30.12.2026, 0.127.0 |
| 127 | Poison, Burn und Bleed gehen auf den nächsten Gegner über, die erste Parade wird geübt (`core/status.go`, `core/difficulty.go`, `parry.go`) | Projekt, `claude/project-thread-g5s491` | fertig 30.12.2026, 0.129.0 |
| 128 | Akte 50 bis 57, einer nach dem anderen nach `docs/akte/README.md`, dazu zwei neue Regeln im Kern (Achtung, Spoiler: Martin nichts davon verraten) | Projekt, `claude/project-thread-5qnawh` | fertig 30.12.2026 (0.137.0 bis 0.144.0) |
| 129 | Tau und Riva deutlicher (Achtung, Spoiler: Martin nichts davon verraten): zwei Listen in der Kombüse, Abende, Zurufe im Kampf (neu: `core/chatter.go`), Szenen der Akte 2 und 3 in `core/content.go`, `art/story_dusk.py`, `art/story_home.py`, `art/galley.py` | Projekt, `claude/project-thread-0fkw1m` | fertig 30.12.2026, 0.145.0 |
| 130 | Akte 58 bis 61, einer nach dem anderen nach `docs/akte/README.md`, dazu eine neue Regel im Kern (neu: `core/dish.go`, `dish.go`; Haken in `goals.go`, `core/town.go`, `core/run.go`) (Achtung, Spoiler: Martin nichts davon verraten) | Projekt, `claude/project-thread-f1s32f` | fertig 31.12.2026, 0.146.0 bis 0.149.0 |
| 131 | Gezeiten im Kampf lesbarer: über ihrer Uhr steht dauerhaft Name und Wirkung (`core/tide.go`, `fight.go`) | Projekt, `claude/project-thread-pj6ne2` | fertig 30.12.2026, 0.145.1 |
| 132 | Code vereinfachen und prüfen: Nachschlagen statt Durchsuchen (neu: `core/lookup.go`), gemeinsame Bausteine für Akte (`core/act.go`, `world.go`, alle `core/content_*.go` und `look_*.go`), Zufallsspieler für späte Gebiete | Projekt, `claude/project-thread-4rg9c6` | fertig 31.12.2026, 0.149.1 |
| 133 | Verbrauchte Muster in der Story: Gründe einiger Gegner neu, Prüfung für neue Akte (`tools/act.py worn`, `docs/akte/README.md`) (Achtung, Spoiler: Martin nur zu den Akten 1 bis 3 etwas sagen) | Projekt, `claude/project-thread-d4ivoa` | fertig 31.12.2026, 0.150.0 |
| 134 | KI-Sätze und KI-Wörter: Zeilen umgeschrieben, Frage 12 in `docs/text-qa.md`, drei Regeln je Saga in `docs/akte/README.md`, Schlussbild ist kein Muss mehr | Projekt, `claude/project-thread-d4ivoa` | fertig 31.12.2026, 0.150.1 |
| 135 | 2.5D-Look: Kampf diagonal mit leichter Unschärfe hinten, erste Weltkarte gekippt, freie Karte mit Dingen, hinter denen man läuft, alle anderen Karten geglättet. Alles in einer Version | Projekt, `claude/project-thread-pb8oja` | fertig 31.12.2026, 0.151.0 |
| 136 | Pixelregel (`docs/pixel.md`, `art/pixels.py`), erste Weltkarte mit Höhe und Tiefe, Helden laufen hinter Bäumen und Häusern, Helden, Schilder und Menüzeichen in voller Auflösung | Projekt, `claude/project-thread-pb8oja` | fertig 31.12.2026, 0.152.0 |
| 137 | Karten von Akt 2 und 3 kippen wie die grüne (`art/map_tilt.py`) | Projekt, `claude/project-thread-pb8oja` | fertig 1.1.2027, 0.153.0 |
| 138 | Augen und Brauen der Menschen gehören zum Kopf (`Canvas.eye` in `art/raster.py`): Haar davor, Licht der Haut. Alle Figuren und Szenenbilder damit gemalt | Projekt, `claude/project-thread-pb8oja` | fertig 1.1.2027, 0.154.0 |

Höchstens zwei Gebiete gleichzeitig. Aufgabe 1 zuerst, denn jedes weitere Gebiet macht den Start sonst schwerer.

### 1 Bilder nachladen (fertig)

Beim ersten Start lädt der Browser 2,7 MB statt 4,8 MB, bis das Spiel läuft (gzip, gemessen mit 0.15.0). Ein neues Gebiet macht den Start nicht mehr schwerer. Danach kommen die übrigen Bilder im Hintergrund, Gebiet für Gebiet, und zuletzt speichert der Service Worker alles für offline. Beim ersten Besuch wird nichts mehr doppelt geladen: 4,8 MB statt bis zu 9,6 MB. Ein Update lädt nur Dateien, deren Inhalt sich geändert hat.

Für ein neues Gebiet ist nichts Besonderes zu tun: Bilder nach `assets/`, Zeilen in `sceneries` und `looks` in `world.go`. `pictures.go` leitet daraus ab, was wann geladen wird, `go test .` findet fehlende Bilder. Klein bleiben müssen nur die Bilder in `startPictures`, also auch `props.png` und `skills.png`.

### 2 bis 9 Ein neues Gebiet

Skills, Gegner und Werte stehen schon in `core/skills.json`. Es fehlen Bilder, Ziele, Edelstein und Balance. Aussehen von Gebiet und Gegnern, ihre Tricks und die Palette: `docs/skills/skills.json` (`sets[].area.look`, `enemies[].look`, `boss`), lesbar in `docs/skills/SKILLS.md`.

| Gebiet | Set-Id | Gegner | Boss |
|---|---|---|---|
| Broken Quarry | `earth` | Pebbler, Mudling, Brick | Quarry King |
| Mosswood | `forest` | Sprig, Bristle, Sporecap | Old Stag |
| Silent Lake | `frost` | Snowhare, Ice Fisher, Frozen Sailor, Penguin | Lake Queen |
| Dusk Rooftops | `shadow` | Pickpocket, Soot Owl, Lamplighter | Night Mayor |
| Glass Fair | `illusion` | Mirror Monkey, Card Shark, Ticket Man, Rabbit in a Hat | Ringmaster |
| Thunder Mast | `storm` | Sparkfly, Deckhand, Weathercock | Old Captain |
| The Mute Opera | `mesmer` | Usher, Prompter, Understudy | The Diva |
| Neon Alley | `neon` | Scrapcat, Doorman, Patchwork | Mainframe |

Vorbild für den ganzen Ablauf ist der Commit bb2b828 (Midnight Tower), für Qualität und Technik der Bilder `art/mother.py`, `art/lich.py`, `art/mantis.py` und die `art/scene_*.py`.

Fertig heißt:

- Jeder Gegner hat eine eigene Silhouette und Bewegung, keine umgefärbte Figur. Beim Boss sieht man, dass ein großer Zug lädt.
- Eigene Landschaft, eigene Partikel, eigene Lebensblume, Tageslauf bis zum Boss, auf der Postkarte sofort zu erkennen.
- Füße auf y = 290, Held x = 185, Gegner x = 455, unter y = 330 ruhig und dunkel. Keine Shader, höchstens rund 450 KB neue Bilder.
- In `content.go`: fünf Ziele, Rang und Vorräte, Platz in `allAreas`, `Areas` um eins länger. Dazu der Edelstein (`core/gem.go`, `art/gear.py`).
- `go test ./core -run Balance -v`: für den guten Bot machbar, Boss 15 bis 45 s. Abweichungen in `TUNE` in `art/skilldata.py`, dann `python3 art/skilldata.py docs/skills/skills.json`.
- Alle Gebiete mit `art/shots/areas.js` angesehen (Namen dort ergänzen).

### 10 Test auf dem RG 35

Bauen mit `devices/rg35/build.sh`, Anleitung in `devices/rg35/RG_35.md`. Spielen: Foundry Mother und The Timekeeper (je rund 5 MB Texturen), dann Mantis und Lich. Notieren: Bilder pro Sekunde, Ladezeit beim Betreten, Abstürze, ob jeder Bildschirm mit dem Gamepad geht, auch Ausrüstung, Skill-Liste und Edelsteine. Ist es zu langsam, zuerst Nebel und große Lichter weglassen, dann die Ebenen `near` und `rays`, dann Zwischenbilder der Bosse.

### 11 Änderungen vom PC retten

Am 24.12. ist der PC abgestürzt, ungepushte Arbeit an einem alten Stand (0.4.1) liegt wohl noch dort. Erst auf einem eigenen Branch sichern, dann vergleichen, was davon heute noch fehlt. Seitdem ist fast alles umgebaut, deshalb Ideen übernehmen statt Dateien zu mischen.

### 12 Balance und Gate

- Das Gate öffnet bei 90 %, beim Strike sind das 50 ms. Vorschlag: 85 %. Im Browser zusätzlich rund 30 ms Nachsicht für Touch. Martin entscheidet nach dem Spielen.
- Langsame Spieler schaffen Jungle, Graveyard und Midnight Tower in der Simulation seit 0.16.0 in einem Drittel bis der Hälfte der Läufe.
- Schwach beim Bot: Viper Kiss, Call Guests, Bone Pact, Barbed Edge, Redline.
- Sets ohne Gebiet sind kaum gespielt. Vor jedem neuen Gebiet dessen Skills prüfen.

### 13 Kleinigkeiten im Kampfbild

- (erledigt in 0.31.0) Der Name eines Gegnerzugs überdeckte beim Auftritt den Namen des Gegners und das kleine Bild daneben.
- Bei Bossen kreuzen Stab, Kelle, Fühler oder Sichel das Gate des Rings.

## Werkzeuge

- **Bauen in der Cloud:** Ist `proxy.golang.org` gesperrt, hilft `export GOPROXY=direct`. Ohne DRM-Header geht `go build .` nicht, dann stattdessen `CGO_ENABLED=0 go vet .` und `GOOS=js GOARCH=wasm go vet .`.
- **Ansehen:** `web/build.sh && node art/shots/shoot.js dist/web /tmp/shots art/shots/areas.js` spielt im Browser und macht Bilder. Ein eigener Ablauf ist eine kleine Datei wie `areas.js`.
- **Skill-Entwurf:** `docs/skills/skills.json` ist die Quelle für `core/skills.json` und die Skill-Bilder. `validate.py` prüft ihn, `render.py` schreibt `SKILLS.md`. Zahlen, die im Spiel abweichen, stehen als `TUNE` in `art/skilldata.py`.
- **Interface-Entwurf:** `docs/interface-entwurf.md` erklärt, warum Ring, Zeichen und Kristall so sind. In Teilen überholt, es gilt `docs/konzept.md`.
