# Was die Akte an der Vorlage geändert haben

| Akt | Was nicht aufgefangen wurde | Was sich dadurch geändert hat |
|---|---|---|
| 17 | Der Akt lag noch in `core/content.go` verstreut | Umgezogen: ein `Act`, die Karte wächst über `steps` |
| 18 | Karte braucht ein Bild je Schritt, alte Gäste brauchen neue Posen, HP ausblenden, Zeichnen hinter den Helden | `steps` und `LATER`, `POSES`, `display.peace`, `display.below` |
| 18 | Eine Challenge war nebenbei zu schaffen | `fair` nennt, wie oft jede Challenge gelingt |
| 19 | Ein zweiter Himmel im Kampf, Andenken standen fest in den gemeinsamen Dateien | `scenery.fars`, `display.far`, `SOUVENIRS` und `hangs` |
| Probe 24, 29 | Schaden ohne Zug, Stillstand der Helden, Zeilen hintereinander, zweite Regel eines Orts, langsamer nur für einen | `b.Harm`, `b.Halt`, `b.Strike`, `b.Say(a, b)`, `Area.Also`, `Edges.Tau` und `Riva`, `m.Of()` |
| 20 | Züge der Bosse trugen nur einen Buchstaben, die Orte des Zeichners hießen anders als im Auftrag, eine Bitte aus Akt 18 sperrte alles danach | Test `TestEveryMoveOfABossHasAPicture` und `actLook.icons`, `wishes` übergeht Bitten der Rückkehrer nicht mehr |
| 21 | Ein Trick sprach nicht, solange der Kampf stillstand, eine Pose hatte kein eigenes Bild beim Treffer, ein Titel nach dem Finale war zu breit | `Run.wait` zeigt die Zeilen, `scene.go` nimmt `<pose>_hurt` von selbst, Test für `Area.Won`, jeder Worktree hat seine eigenen Logs |
| 22 | Der Abstand der beiden Helden lag fest, eine Haltung hatte keine eigenen Schläge, die Ansage einer Gabelung überschrieb die Zeile davor, zwei Releases zugleich stießen an der Version zusammen | `scene.part`, `<pose>_wind` und `<pose>_slash` von selbst, `sayNext`, `A release` löst das allein |
| 23 | Ein Skill, der von selbst perfekt endet, ein Fehlschlag ohne Kosten, die Uhr und die Bots liefen weiter, während nur geantwortet wird | `Chain.Sure`, `Misses` kostet keine Energie, `Run.Time` steht bei `Offers`, Bots drücken den ersten Knopf. Der Spieler `casual` verliert an die üblichen Gegner, nicht an den Boss: Power 18 bis 21 für sie |
| 24 | `build.py` brach an Figuren künftiger Akte ab, die Karte einer Welt mit Ende kannte keine Zwischenschritte, übliche Gegner waren nach der Senkung immer noch zu stark, Bitten und Sprüche des Händlers zu lang | `build.py` übergeht sie, `steps` gelten auch bei `over` und danach, `NormalIsFair` gehört zu Schritt 5, Startwerte für übliche Gegner Power 16 bis 18 und HP bis 125, eine Bitte hat höchstens rund 68 Zeichen, ein Spruch zu einem Stein rund 40 |
| 25 | Eine Challenge mit Leben gelang nebenbei, die Stadt hatte kein eigenes Bild, die Bögen zeigten statt der Gegner den Übergang | Reserve ist `noheal` mit drei Heilungen, der Zeichner malt auch jede neue Stadt, die Probe zeigt keine Übergänge |
| 26 | Der nächste Zug des Gegners war in seiner Pause noch nicht zu sehen, ein Boss, der ausweicht, war ohne Worte nicht zu verstehen, ein Schild am Rand der Karte war abgeschnitten, Leben 70 % gelang wieder nebenbei | `b.Next()`, `Spot.Sign`, eine Regel, die Schaden verhindert, braucht beim ersten Mal in jedem Kampf eine Zeile, die sie erklärt |
| 27 | Regeln eines Bosses hoben die Schwelle auf, bei der er in „Unfinished Business“ geht; für einen ruhigen Schluss fehlten Haken | `Fighter.least` in `core/fighter.go`, `him`/`her` und `bare` in `display`, `wonAs`, `Area.Won` statt „Victory“ |
| 28 | Eine Zeile lag über dem Bild, das sie erklärte; eine Szene hatte einen Text aus der Regie statt der Dialoge | Zeilen zu etwas, das man sehen soll, kommen erst danach. Vor dem Einsetzen `akt.go` nach deutschen Wörtern absuchen |
| 29 | Ein Dorf, das zu ist, wirkte an vielen Stellen weiter (Tipps, Überfälle, Bild); vier Knöpfe mit demselben Bild; eine Frage, auf die man schweigen darf | `Profile.Aboard`, `Where`, `display.costume`, `scenery.frees`, `Slide.Quiet` |
| 30 | Der Name eines Planeten am Rand war abgeschnitten; ein Zeichen zeigte nicht, dass die Aufgabe schon verloren war | Namen auf der Sternkarte rücken in den Bildschirm. Ein Zähler für eine Challenge braucht drei Zustände: frei, verbraucht, verloren |
| 31 | Gegner, die nie angreifen, gab es nicht; die Bots warteten bei ihnen ewig; eine Szene hing am Ausgang des Bosskampfs | `core/peace.go` mit Knopf und Abschied, `Sequel.Detour`, `Scene.When`, `Scene.Evening`. Wer eine neue Art Kampf baut, bringt sie zuerst dem Bot in `balance_test.go` bei |
| 32 | Ein Satz, der nur einmal stimmt („die erste, die mir gehört“), kam in jedem Kampf | `Bout.Once` für Sätze über das erste Mal. `Enemy.Fought` kennt die Nummer des Kampfs. Ein Abend darf nichts zitieren, was vor dem Boss noch keiner gesagt hat |
| 33 | Namen und Zahlen im Kampf ließen sich nicht abschalten; eine Szene, in der Warten die Lösung ist, gab es nicht; Karten folgten den Dateinamen statt den Akten | `core/hush.go`, `Slide.Leave`, `Chain.Shut`, `core.ActOf`. Eine Datei `*_windows.go` baut Go nur für Windows. Ein Finale zuerst mit `fairly` (casual) messen, `fair` allein merkt nicht, dass es zu schwer ist |
| 34 | Eine Fähigkeit, die ab hier überall gilt; ein Skill, der zeitweise mehr kostet; das Schiff ist für mehrere Akte fort; ein Boss nimmt Tau ein Kleidungsstück | `core/pinch.go` liegt in jedem Lauf, `Chain.Extra`, `core/shipless.go` und `Profile.Title`, `display.his`. Zufällige Ausrüstung gewann nur 21 %: Startwerte für übliche Gegner jetzt Power 13 bis 14, für den Boss eines Gebiets 22 bis 26, für ein Finale 17 |
| 35 | Nach einem Finale folgte eine Rückkehr mit höherem Rang, und niemand kam hin; ein Knoten fehlte in den neuen Gebieten | `Profile.waitsAfter`: Die Punkte nach einem Finale gibt es auch vor einer `Sequel`. `newKnot` gehört ab Akt 24 an jedes Gebiet. Eine Challenge, bei der etwas ganz leer werden muss, zuerst mit `fair` messen |
| 36 | Eine Rückkehr ohne eigenen Host, deren Ende niemand rief | Die Schlussszene gehört in `Sequel.Home` oder in `Visits`, sonst sieht sie niemand. `core/hat.go` und `Chain.Rests` für Bosse, die einen Skill sperren |
| 37 | Gestohlene Züge bleiben für den ganzen Lauf weg | `Chain.Rests` gilt jetzt auch für Gegner (`choose`). Ein Boss braucht zwei große Züge, sobald man ihm einen nehmen kann |
| 38 | Einer der beiden steht eine Weile nicht am Ring | `Fighter.Inside`: Der andere übernimmt den Grundangriff, Treffer von innen gehen durch Schilde. Eine Figur, die eine Haltung lange behält, braucht auch `_wind`, `_slash` und `_hurt` dazu |
| 39 | Ein Akt, der nur erzählt wird, und beide in anderen Kleidern | `Area.Told` und `Area.InOrder`, `display.hers` neben `his`, `toldLooks` für Gegner, die es auch woanders gibt. Dauer der Kämpfe messen: `fair` misst bei `Told` nichts |
| 40 | Ein Gegner mehr zwischen zwei Kämpfen, ein weggenommener Skill, eine Waage, jemand bleibt zurück | `core/guard.go` mit `calls`, `Profile.lent` für den, der an den Abenden fehlt, `Area.Won` für ein Ende, in dem niemand flieht. Lange Namen an einer Gabelung werden kleiner geschrieben |
| 41 | Zwei Gegner in einem, eine gestohlene Stärkung, Mitbringsel nach einer Antwort | `Souvenir.Kept`, `art/taken.py` lässt weg, was eine Figur in der Kombüse verdeckt, `Slide.After` für ein Bild nach einer alten Antwort. Preisschild und Hut kamen ohne Kopie zurück |

## Was ein Akt kostet

Nur das Bauen, ohne Planung, Texte und Zeichnungen. Dollar nach der Preisliste der API.

| Akt | Wer | Dauer | Kosten | Fehler, die erst die Abnahme fand |
|---|---|---|---|---|
| 15 | Opus, alles in einem Gespräch | rund 1 h | etwa 20 $ | |
| 16 | Opus, alles in einem Gespräch | 63 min | etwa 18 $ | |
| 18 | Sonnet: Regeln (109k Token, 3,5 min), Bilder (199k, 12 min), Anzeige (142k, 4 min) | 20 min | etwa 3 $ | keiner in den Regeln, vier Lücken der Vorlage |
| 19 | Sonnet: Regeln (116k Token, 2,7 min), Anzeige (128k, 2,6 min). Haiku: Bilder (161k, 16 min) | 16 min | etwa 2 $ | keiner in den Regeln, zwei Lücken der Vorlage |
| 20 | Sonnet: Regeln (114k Token, 5 min), Anzeige (127k, 7 min). Haiku: Bilder (177k, 11 min). Opus: das Umgießen mit Bildschirm, Abnahme (192k, 29 min) | 65 min | nicht gerechnet | eine Sperre in der Geschichte (aus Akt 18), eine unmögliche Challenge, zwei fehlende Hinweise |
| 21 | Sonnet: Regeln, Anzeige (115k Token, 12 min). Haiku: Bilder. Opus: Abnahme (174k, 14 min) | rund 40 min | nicht gerechnet | zwei Sätze des Finales zur falschen Zeit, zwei verdeckte Zeichen auf der Karte |
| 22 | Sonnet: Regeln (86k Token, 3 min), Anzeige (82k, 4 min). Haiku: Bilder (113k, 6 min). Opus: zwei Haken, Abnahme (125k, 10 min) | rund 30 min | nicht gerechnet | drei Zeilen, die niemand lesen konnte |
| 23 | Sonnet: Regeln (122k Token, 7 min), Anzeige (136k, 14 min). Haiku: Bilder (159k, 10 min). Opus: Haken, Balance, Abnahme (173k, 22 min) | rund 90 min | nicht gerechnet | ein Skill, den eine Regel weckte und die andere sperrte, ein verdeckter Zugname |
| 24 | Sonnet: Regeln (101k Token, 3,5 min), Bilder (152k, 14 min), Anzeige (155k, 19 min). Haiku: Bilder, abgebrochen (84k, 4 min). Opus: Karten, Balance, Abnahme (179k, 8 min) | rund 90 min | nicht gerechnet | ein Verrat an einem Abend, zwei verdeckte Gesichter |
| 25 | Sonnet: Regeln (76k Token, 4 min), Bilder (135k, 9 min), Anzeige (84k, 25 min neben anderem). Opus: Abnahme (142k, 8 min) | rund 50 min | nicht gerechnet | ein Ziel und ein Morgen, die zu früh etwas nannten |
| 26 | Sonnet: Regeln (99k Token, 6 min), Bilder (151k, 11 min), Anzeige (102k, 15 min). Opus: ein Haken, Balance, Abnahme (147k, 11 min) | rund 60 min | nicht gerechnet | eine unverständliche Regel, ein abgeschnittenes Schild, ein Rücken im Gespräch |
| 27 | Sonnet: Regeln (66k Token, 2 min), Bilder (90k, 7 min), Anzeige (76k, 3 min). Opus: Haken, Balance, Abnahme (120k, 6 min) | rund 45 min | nicht gerechnet | eine Schwelle, die einen anderen Modus kaputt machte |
| 28 | Sonnet: Regeln (85k Token, 3 min), Bilder (65k, 9 min), Anzeige (76k, 22 min neben anderem). Opus: Balance, Abnahme (103k, 8 min) | rund 50 min | nicht gerechnet | eine Pointe unter einer Sprechblase, ein Zeichen unter dem Knoten |
| 29 | Sonnet: Regeln aus der Probe (72k Token, 3 min), Bilder (163k, 23 min), Anzeige (125k, 7 min). Opus: Haken, Balance, Abnahme (169k, 16 min) | rund 100 min | nicht gerechnet | ein Überfall auf ein Dorf, in dem niemand war |
| 30 | Sonnet: Regeln (65k Token, 2 min), Bilder (114k, 9 min), Anzeige (79k, 14 min). Opus: Abnahme (80k, 7 min) | rund 45 min neben anderem | nicht gerechnet | ein Zeichen ohne letzten Zustand |
| 31 | Opus: Haken. Sonnet: Regeln (73k Token, 16 min), Bilder (114k, 20 min), Anzeige (96k, 4 min). Opus: Abnahme (144k, 12 min) | rund 100 min neben anderem | nicht gerechnet | eine Bossregel, die kaum griff, weil ihre Bedingung (volle HP) selten eintrat |
| 32 | Sonnet: Regeln (72k Token, 3 min), Bilder (89k, 14 min), Anzeige (63k, 3 min). Opus: Abnahme (88k, 7 min) | rund 60 min neben anderem | nicht gerechnet | nichts |
| 33 | Opus: Haken. Sonnet: Regeln (108k Token, 5 min), Bilder (110k, 24 min), Anzeige (131k, 18 min). Opus: Abnahme | rund 110 min neben anderem | nicht gerechnet | ein zu schweres Finale (10 % mit zufälliger Ausrüstung), ein Knopf weit weg von dem, was er hochhebt |
| 34 | Opus: Haken. Sonnet: Regeln (87k Token, 4 min), Bilder (121k, 12 min), Anzeige (117k, 25 min). Opus: Balance, Abnahme (153k, 15 min) | rund 90 min | nicht gerechnet | ein Kostüm, das bei Wiederholungen falsch war, Abende in einer Küche, die fort ist |
| 35 | Sonnet: Regeln (62k Token, 2 min), Bilder (117k, 10 min), Anzeige (64k, 4 min). Opus: Balance, Abnahme (113k, 7 min) | rund 60 min neben anderem | nicht gerechnet | eine Rangsperre in der Geschichte |
| 36 | Sonnet: Regeln, Bilder, Anzeige. Opus: Balance, Abnahme (160k Token, 18 min) | rund 70 min neben anderem | nicht gerechnet | das Ende des Akts hing nirgends, ein Hut, der im letzten Moment kippte |
| 37 | Sonnet: Regeln, Bilder, Anzeige (90k Token, 25 min). Opus: Balance, Abnahme (120k, 20 min) | rund 75 min neben anderem | nicht gerechnet | ein Boss, dessen einziger großer Zug gestohlen werden konnte und nie wiederkam |
| 38 | Sonnet: Regeln (88k Token, 4 min), Bilder (91k, 15 min), Anzeige (75k, 16 min). Opus: Haken, Balance, Abnahme (93k, 20 min) | rund 70 min neben anderem | nicht gerechnet | jemand, der verschluckt blieb, wenn der Boss ohne Niederlage ging |
| 39 | Sonnet: Regeln (72k Token, 21 min), Bilder (105k, 19 min), Anzeige (56k, 6 min). Opus: Abnahme (129k, 14 min) | rund 60 min neben anderem | nicht gerechnet | Kämpfe von zwei Sekunden, in denen die Antworten nie zu lesen waren |
| 40 | Sonnet: Regeln (98k Token, 12 min), Bilder (104k, 20 min), Anzeige (104k, 9 min). Opus: Haken, Balance, Abnahme (137k, 12 min) | rund 80 min neben anderem | nicht gerechnet | ein Gewicht für einen parierten Zug, ein Gesicht hinter dem Schiff |
| 41 | Sonnet: Regeln (96k Token, 7 min), Bilder (104k, 17 min), Anzeige (142k, 8 min). Opus: Haken, Balance, Abnahme (160k, 15 min) | rund 90 min | nicht gerechnet | ein fehlendes Mitbringsel aus Akt 20, seit dem jedes spätere das falsche Bild hatte, und Glocken auf Gesichtern |
| 42 | Sonnet: Regeln (105k Token, 4 min), Bilder (134k, 13 min), Anzeige (92k, 5 min). Opus: Haken (Pocket), Balance, Abnahme (159k, 24 min) | rund 90 min | nicht gerechnet | die Bilderliste war für einen Befehl in `web/build.sh` zu lang, Schatten auf dunklem Boden unsichtbar |
| 43 | Sonnet: Regeln, Bilder, Anzeige. Opus: Balance, Abnahme (139k Token, 14 min) | rund 70 min | nicht gerechnet | ein Boss wurde beim Zuschlagen kurz wieder dünn (seit Akt 44 hält `display.firm` die Haltung), in zwei Bildern fehlte, wer spricht |
| 44 | Sonnet: Regeln (62k, 3 min), Bilder (89k, 15 min), Anzeige (94k, 4 min). Opus: Balance, Abnahme | rund 60 min | nicht gerechnet | eine Figur ist manchmal in einer anderen mitgemalt: `display.away` lässt sie dann an ihrem Platz weg |
| 45 | Sonnet: Regeln (102k Token, 4 min), Bilder (94k, 10 min), Anzeige (107k, 22 min). Opus: Balance, Abnahme (109k, 13 min) | rund 75 min neben anderem | nicht gerechnet | Figuren, die ein Trick zusätzlich braucht, stehen in `figures` unter dem Namen des Gegners, nicht der Figur |
| 46 | Sonnet: Regeln (58k Token, 2 min), Bilder (110k, 27 min neben anderem), Anzeige (71k, 4 min). Opus: Balance, Abnahme (83k, 5 min) | rund 60 min neben anderem | nicht gerechnet | nichts, der erste Akt ohne Befund in der Abnahme |
| 47 | Sonnet: Regeln, Bilder, Anzeige. Opus: Haken für die verschlossene Tür (`core/smalldoor.go`), Balance, Abnahme (197k, 21 min) | rund 120 min neben anderem | nicht gerechnet | Ein Ort, aus dem man nicht hinauskommt, fragt überall `Profile.Locked`. Eine Zeile mit `Soon` und `When` hielt jeden Tag kurz, bis sie gesagt war, jetzt wartet sie auf ihr `When` |

## Welches Modell für was

- **Regeln: Sonnet.** Zweimal gegen Haiku getestet (Akt 21, Akt 24). Haiku ist zehnmal billiger, ließ aber eine Regel aus oder prüfte eine falsch. Den Fehler zu finden kostet mehr als der Unterschied.
- **Bilder anschließen: Sonnet**, seit Akt 24: Haiku blieb dort am ersten Fehler eines Skripts hängen. Ohne fehlende Teile beim Zeichner reicht Haiku: bei Akt 19 vollständig, es braucht nur mehr Zeit (16 statt 12 Minuten).
- **Anzeige: Sonnet.** Es muss die Bögen ansehen und urteilen.
- **Abnahme, neue Haken: Opus.**
