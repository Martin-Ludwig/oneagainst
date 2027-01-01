# Einen Akt bauen

Der Weg vom fertigen Plan bis zum Release. Er ist so geschnitten, dass günstige Modelle die Arbeit machen und Skripte prüfen. Wer hier leitet, liest **nur diese Seite** und die Ausgaben von `tools/act.py`, keine Quelltexte und keinen Plan.

## Was vorher da sein muss

Der Ordner des Akts, `/mnt/project-files/akte/<NR>/`:

| Datei | Inhalt | Von |
|---|---|---|
| `akt.go` | alles, was Daten sind: Welt, Gebiete, Szenen, Bitten, Challenges, Texte, ein `Act{…}` am Ende. Wer in einem Fund (`Finds`) spricht und kein Boss ist, steht in `Voices`. Ein Boss mit Titel ist `beatBoss("The Baker")`, einer mit Namen `beatNamed("Miss Beige")`, dann steht kein „the“ davor. Von den fünf Challenges ist genau eine `hard(...)`, Richtwerte in `docs/konzept.md`, „Challenges“. Vorlage: `core/content_even.go` | Game Designer |
| `skills.json` | nur neue `sets` und `skills`, Format wie `docs/skills/skills.json` | Game Designer |
| `auftrag.md` | höchstens zwei Seiten: Regeln der Bosse als Zustände mit Zahlen, je 3 bis 6 Testfälle, Zielwerte, Bilderliste mit Namen und Posen | Game Designer |
| Texte | `/mnt/project-files/story/akt-<NR>-texte.md`, gelesen nach `docs/text-qa.md` | Schreiber |
| Bilder | Skripte und Assets auf einem Branch, `notizen.md` mit Namen und Posen | Zeichner |

Fehlt etwas davon, nicht anfangen und nichts davon selbst erfinden, sondern sagen, was fehlt.

## Aktkarte gegen Verbrauchtes

Bevor jemand Texte schreibt, stehen sechs Zeilen fest: Wer ist der Gegner? Was will er? Warum gibt er es nicht her? Was bringt die Wende? Was kostet sie, und wen? Was zeigt das letzte Bild?

- Mit den Karten der fünf Akte davor vergleichen. Sind zwei Antworten gleich, ändert sich dieser Akt.
- Der heimlich einsame oder beschämte Gegner, der am Ende mit am Tisch sitzt, kommt höchstens in jedem dritten Akt vor, nie zweimal hintereinander. Andere Gründe: Gier, Eitelkeit, Spaß, ein guter Grund, dem man nicht zustimmt.
- **Zehn Entwürfe:** Ein frisches Modell bekommt nur Ort und Figur und nennt zehnmal in einem Satz Grund und Ende. Steht unseres dreimal oder öfter dabei, ist es zu naheliegend.
- Eine Figur aus einem früheren Akt kommt wieder und will dabei etwas Eigenes.

Für jede Saga (Martin, 31.12.2026), beim Planen festlegen, welcher Akt es ist:

1. **Eine Entscheidung zum Übelnehmen:** Einmal trifft Tau oder Riva eine Entscheidung, die ihnen jemand zu Recht übel nimmt. Es wird nicht im selben Akt verziehen.
2. **Ein Akt geht schief:** Er endet schlechter, als er anfing, und das bleibt mindestens den nächsten Akt über so. Beim Spielen verliert man dadurch nichts.
3. **Nicht jeder Akt bekommt ein Schlussbild:** `Last` weglassen, wo der Akt schon gut endet, etwa bei jedem dritten.

## Wer die Geschichte prüft

Erst der Schreiber selbst, dann die QA, dann der Game Designer. Die QA liest Aktkarte und Texte, bevor etwas geplant oder gezeichnet wird: zuerst die Geschichte (typisches Muster, naheliegender Plot, Lösung durch eine Tat, die etwas kostet), dann jede Zeile nach `docs/text-qa.md`, angefangen mit der Probe „Geradeheraus“. Der Schreiber bekommt höchstens fünf Punkte, Sätze bessert die QA selbst aus.

## Ablauf

Mit einer neuen Saga braucht die Sternkarte eine neue Seite: Im ersten Akt einfach `Region` mit dem neuen Namen angeben, sie entsteht von selbst. Neue Bilder gehören nur in `art/act_<name>.py`, nie in gemeinsame Skripte.

Alles auf dem eigenen Branch, von frischem `origin/dev`. Aufgabe in `docs/aufgaben.md` belegen. `A` steht für `python3 tools/act.py`, `O` für den Ordner, `name` ist ein kurzes Wort in kleinen Buchstaben.

| Schritt | Wer | Befehl oder Auftrag | Fertig, wenn |
|---|---|---|---|
| 1 Daten | Skript | `A new O name`, dann `A art <Branch des Zeichners> <Orte aus auftrag.md>` | „ok keys“, „merged“. Liegt in `O/probe/` schon etwas, zuerst `LIES.md` dort |
| 2 Regeln | Sonnet, eigener Agent | `A brief O regeln` | seine Tests grün |
| 3 Bilder | Sonnet, eigener Agent, gleichzeitig mit 2 | `A brief O bilder` | `go test .` grün |
| 4 Anzeige | Sonnet, eigener Agent, nach 2 und 3 | `A brief O anzeige` | Bögen aus `A shots` stimmen |
| 5 Balance | Skript, Sonnet nur wenn nötig | `A fair`, `go test ./core -run 'NormalIsFair/^(<gebiet>)$' -search -v` (mindestens 80 % und 60 %), dann `A fair tune` und `A power`. Welche Zahlen man ohne Rückfrage ändern darf, steht in `/mnt/project-files/akte/ZAHLEN.md` | alles PASS, erst nach Schritt 2 gemessen |
| 6 Wortlaut | Skript | `A words O <Welt oder Gebiet>` | „every line is from the text file“ |
| 7 Abnahme | Opus, eigener Agent | `A brief O abnahme` | keine offenen Punkte |
| 8 Prüfen | Skript | `A check` | „all good“ |
| 9 Release | Skript | `docs/konzept.md` ergänzen, committen, `A release "Siebzehnter Akt"` | „… is live“ |

**So startet man einen Agenten:** Typ `act-builder` (hat nur vier Werkzeuge und startet deshalb klein; kennt die Sitzung ihn nicht, dann `general-purpose`), Modell setzen und als Auftrag nur diesen einen Satz geben: „Führe in `<Repo>` `python3 tools/act.py brief <Ordner> <Teil>` aus und erledige genau diesen Auftrag.“ Nichts dazuerklären. Jeder Teil bekommt einen neuen Agenten, denn ein langer Kontext kostet mehr als alles andere.

Nach jedem Schritt committen (mit den Zeilen der Session, ohne Inhalte des Akts zu verraten).

## Abbrechen und weitergeben

Ein günstiges Modell, das festhängt, ist teurer als ein gutes. Darum gilt für jeden Teil:
- **Zweimal derselbe Fehler:** aufhören. Der nächste Agent ist eine Stufe höher (Haiku, Sonnet, Opus) und bekommt denselben Satz und eine Zeile, woran es lag.
- **Auftrag und Code widersprechen sich, oder eine Regel braucht einen Haken, den `Trick` nicht hat:** aufhören und fragen. Neue Haken baut Opus, danach steht der Haken allen Akten offen.
- **Nie** einen Test abschwächen, eine Zahl der Prüfungen ändern oder einen Text umschreiben, damit etwas grün wird.
- Was der Plan offenlässt, geht zurück an den Game Designer. In `auftrag.md` kommt dann eine Zeile dazu, damit es beim nächsten Akt drinsteht.

## Kosten sparen

- Ausgaben klein halten: `tools/act.py` zeigt nur Fehler, die ganzen Logs liegen in `/tmp/act`.
- Dateien ausschnittweise lesen (`grep -n`, `sed -n`), nie `core/content.go` oder `world.go` ganz.
- Bilder nur als Bogen ansehen, einzelne nur bei Verdacht.
- Nicht auf GitHub warten, das macht `A release`.
- `A check fast` während der Arbeit, `A check` einmal am Ende.

## Nach dem Akt

Eine Zeile in `docs/akte/verlauf.md`: was der Ablauf nicht abgefangen hat, und was sich an dieser Vorlage dadurch geändert hat.
