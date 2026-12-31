# Auftrag: die Regeln von Akt <NR>

Du baust die Regeln der Bosse und Orte aus `<ORDNER>/auftrag.md` in Go, mit Tests. Nichts sonst: keine Bilder, keine Texte, keine Balance. Verrate in Commits und Dateinamen nichts, was über „Akt <NR>“ hinausgeht.

## Lies, in dieser Reihenfolge, und sonst nichts
1. `<ORDNER>/auftrag.md`
2. `core/trick.go` ganz: die Schnittstelle
3. `core/trick_test.go` ganz: zwei vollständige Beispiele mit Tests. So sollen deine Dateien aussehen.
4. `grep -n "Act = Act{" -A60 core/content_<name>.go`: wo die Regeln angemeldet werden. `<name>` steht als Letztes in `core/acts.go`.

## Bau
- Eine Datei `core/<name>.go`, ein exportierter Typ je Boss oder Ort (die Anzeige braucht ihn), dazu `core/<name>_test.go`. Zustand, den man sehen soll, in exportierte Felder mit Kommentar.
- Anmelden: Boss in `Bosses` des Akts (`"gebiet": {Moves: …, Trick: newX}`), Ort in `Area.Trick`. Eigene Züge eines Bosses sind `[]*Skill` nach dem Muster von `uncleCaratSkills` in `core/content_bill.go`, der Grundangriff zuerst. Für schlichte Züge, die nur Schaden machen, gibt es `jab` und `swing` (`core/act.go`); einen `Skill` von Hand schreiben nur, wenn er mehr tut.
- Zählen für Challenges und Bitten: `b.Count("key")`, dann `counted`, `countedOnce` oder `countUp` in der Inhaltsdatei. Die Schlüssel werden gespeichert: nie umbenennen.
- Zahlen als Konstanten mit Namen oben in deiner Datei.
- Jede Zahl aus dem Auftrag gilt so, wie sie dasteht. Zeiten sind Sekunden der Uhr auf dem Schirm.

## Regeln, die für jeden Boss gelten
- Der Grundangriff läuft von selbst. Eine Tat des Spielers ist nur `m.Pressed`. Was Energie kosten soll, ist `m.Costly()`. „Skill mit Schaden“ heißt `m.Damage > 0`.
- Kein Boss verlangt einen bestimmten Skill.
- Ein Treffer kann beliebig stark sein. Darf der Boss eine Schwelle nicht überspringen, setzt du `b.Keep(prozent)` schon in `Begin` und lässt erst los, wenn die Schwelle erreicht ist. Teste es mit einem Treffer von 9999.
- „Sein Balken bleibt stehen“ heißt: `Pass` gibt true zurück und sonst nichts, was er lädt, geht danach weiter. `b.Empty()` ist nur für „vergisst, was er lädt“. „Unser Balken bleibt stehen“ ist `b.Halt(dauer)`.
- Schaden ohne Zug (Lawine, Ofen, Welle) ist `b.Harm(hp)`, er zählt genau so viel, wie dasteht. Ein Schlag des Gegners neben seinem Balken (Schwanz, zweiter Arm) ist `b.Strike(grundschaden)`.
- Wessen Skill es war, sagt `m.Of()` (`Tau`, `Riva`, `Nobody` beim Grundangriff), wer gerade einen lädt `b.Loading()`.
- Langsamer oder schneller nur für einen der beiden: `Edges{Tau: -20}`, `Edges{Riva: 10}`.
- Steht einer der beiden eine Weile nicht am Ring: `b.Heroes.Inside = Tau` (oder `Riva`, danach und in `Begin` wieder `Nobody`). Der Grundangriff gehört so lange dem anderen, Treffer dessen, der fehlt, gehen durch jeden Schild, und die Kulisse lässt ihn weg.
- Ein Gegner mehr zwischen zwei Kämpfen (eine Wache): Der Trick des Ortes bekommt die Methode `calls(r *Run) bool` (`core/guard.go`). Sie wird nach jedem Kampf einmal gefragt, dem eine Wache folgen darf. Alles andere (75 % HP, doppeltes Gold, 10 HP, höchstens zwei, keine vor dem Boss) macht der Lauf, `r.Guard` sagt, dass dieser Gegner eine ist.
- Eine Regel, die in späteren Akten wiederkommt, bekommt einen eigenen Typ in einer eigenen Datei mit neutralem Namen und kommt an jedes Gebiet in `Area.Also`. Sag in der Antwort, wie sie heißt.
- Mehrere Zeilen hintereinander: `b.Say(a, b)`, die zweite wartet, bis die erste gelesen ist. Eine Zeile, die nur einmal im ganzen Spiel kommt, ist `b.Once`.
- „Alle N Sekunden“ ist die ganze Periode, das erste Mal nach N Sekunden. Was „teurer Zug“ heißt, gilt für beide Seiten nur, wenn er landet.
- `Weigh` bekommt den ganzen Zug auf einmal, `m.Raw` ist sein Schaden vor allen Regeln. Den angesagten Schaden des Gegners sagt `b.Coming()`, die leichte Stufe `b.Easy()`.
- Regeln, die zusammenspielen (der Ort und sein Boss), fragen einander über ein kleines Interface: `for _, t := range b.Foe.Tricks { if t, ok := t.(catcher); ok { … } }`.
- Weicht ein Boss aus oder schluckt er Schaden, sagt er beim ersten Mal in jedem Kampf mit einer Zeile, warum und bis wann. Fehlt sie im Auftrag, sag es.
- Was der Gegner als Nächstes tut, auch schon in seiner Pause, sagt `b.Next()` (nur in `Pass`). Ein Skill, dem der Boss mit `Misses` ausweicht, kommt nicht in `Feel` an.
- Ob der große Zug des Gegners pariert wurde, steht in `m.Parried`. Sein Schaden ist dann schon gemindert.
- Was für den Rest des Laufs gilt, gehört in den Trick des Ortes (`Area.Trick`), er sieht jeden Gegner. Was mit dem nächsten Gegner neu beginnt, setzt er in `Begin` zurück.
- Skills der Helden erreichst du mit `b.Skill(i)`, i von 1 bis 4: `Free` macht den nächsten Einsatz kostenlos, `Rests` sperrt ihn, bis du ihn wieder freigibst, `Sure` lässt ihn von selbst perfekt enden (ohne Parade und ohne Zähler). Was `Misses` verfehlen lässt, kostet keine Energie.
- Ein Gebiet, das nur erzählt wird: `Area.Told` (HP fallen nie unter 1, beim zweiten Mal gibt es nichts, zählt für nichts). Gegner in fester Reihenfolge: `Area.InOrder`, dann genau `Stages-1` Gegner und keine Gäste, Gabelungen und `Hails`. Beides in `core/tale.go`.
- Die Regel endet auch dann sauber, wenn der Boss mitten darin fällt oder unterbrochen wird.

## Tests
- Jeder Testfall des Auftrags ist ein Test, dazu immer: Der Grundangriff allein löst nichts aus, auch perfekt beendet.
- Benutze `ring`, `press` und `letPass` aus `core/trick_test.go`. Prüfe Verhalten, nicht nur Felder.

## Fertig
`gofmt -l core`, `go vet ./core` und `go test ./core -run '<deine Tests>|Keys|Trick'` sind sauber. Danach einmal `python3 tools/act.py fair`, vorher zählt es nicht: manche Bosse sind nur mit ihrer Regel gerecht. Nie das ganze `go test ./core`, es rechnet über zehn Minuten: das macht am Ende die Leitung.

Antworte in höchstens zehn Zeilen: welche Typen und Felder die Anzeige zeigen muss, was `fair` sagt, was im Auftrag unklar war. Baust du eine Zeile des Auftrags nicht oder anders, steht das als Erstes da. Hängst du zweimal am selben Fehler oder fehlt ein Haken in `Trick`: hör auf und sag genau das.
