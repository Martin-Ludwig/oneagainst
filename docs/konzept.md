# Spielkonzept (Arbeitsstand)

Vorlage: HvsG2 (nur Design). Alle Anzeigenamen sind vorläufig.

Neue Akte entstehen nach dem [Bauplan für Akte](https://claude.ai/artifact/RngmasEM8qgLDxzFGgDjSZ): Prinzipien aus Akt 1, was fest ist und was ein Akt ändern darf, Maße und Steckbrief.

## Entschieden

- Kampf 1 gegen 1 in Echtzeit, mit Dungeon-Auswahl und Fortschritt.
- Der Basis-Angriff läuft immer von selbst (seit 0.86.0), gedrückt werden die vier anderen Skills.
- Alles Gesprochene läuft seit 0.88.0 Buchstabe für Buchstabe durch ein Textfenster (`core/talk.go`, `talk.go`). Ein Druck zeigt den Rest, der nächste geht weiter.
- „Reset progress“ in den Optionen löscht nach einer Rückfrage den ganzen Spielstand und beginnt wieder mit der Story. Der Ton bleibt.
- Gegner wachsen nicht mit den Upgrades des Helden mit.
- Gold kauft Vorräte; der Eintritt in ein Gebiet verbraucht Vorräte.
- Erfahrung ist der dauerhafte Fortschritt. Zusätzlich gibt es im Dungeon eine Stufe.

- Das erste Gebiet kostet keine Vorräte.
- Bei Niederlage sind Gold und Erfahrung des Laufs verloren. Wer den Boss erreicht hat, bekommt trotzdem einen Schritt im Scout-Auftrag.
- Talentpunkte bleiben und kommen aus dem Level.

## In 0.2.0 umgesetzt (Startwerte, noch abzustimmen)

- Gold je Gegner, beim Boss das Fünffache; ausgezahlt erst beim Sieg.
- 1 Talentpunkt je erreichtem Level, gutgeschrieben beim Sieg.
- Erfahrung: Durchschnitt der restlichen Lebenspunkte über alle Ebenen.
- Namen und Zahlen: `core/content.go`, die der Skills und Gegner: `core/skills.json`.

## Kampfsystem „Balkenkampf“ (umgesetzt)

Spielregeln aus dem [Design-Doc](https://claude.ai/artifact/7VLfb9UE8LyKZTZm3ro3dx); dessen Technikvorgaben gelten nicht (es bleibt Go/Raylib, Web und RG35).

1. Balken, Hieb, Early Finish, Counter, Trainingspuppe (umgesetzt, das Training ist inzwischen wieder ausgebaut).
2. Ketten mit Finisher, Kraft, Angriff, Gift und Blut (umgesetzt in 0.3.0).
3. Gegner mit eigener Kette, Sofort-Skill Tritt, Figuren mit Trefferwirkung und Ton (umgesetzt in 0.4.0, Ton seit 0.4.1 standardmäßig aus). Der Balkenkampf hat den alten Kampf im Lauf ersetzt.

4. Neue Grafik und neues Interface (umgesetzt in 0.5.0, siehe unten).
5. Freie Skills statt drei fester Ketten (umgesetzt, siehe „Skills und Sets“).

Abweichungen vom Design-Doc:

- Alle Balken dauern ein Viertel länger (Hieb 0,5 s), weil 0,4 s zu schnell war.
- Eine offene Kette verfällt deshalb nach 2,5 s statt 2 s. Sonst ginge die „erste Kombo“ kaum noch auf.
- Gegner im Lauf haben 80 bis 250 Leben und 25 bis 40 % Schaden (je Ebene etwas mehr) statt fest 200 und 40 %, weil der Held sein Leben über 8 bis 12 Kämpfe behält.

Im Doc offen, so umgesetzt:

- Gegner nehmen sich einen Skill vor und greifen an, bis die Kraft für die ganze Combo reicht. So kündigt sich der große Zug an.
- Ein unterbrochener Gegner ist 1 s benommen, 4 s immun und lässt den Skill so lange ruhen.
- Ein Levelaufstieg im Lauf gibt 10 Leben und 15 % Schaden.

## Skills und Sets (umgesetzt)

93 Skills in 13 Sets. Jeder Skill ist reine Daten in `core/skills.json`; die Regeln dazu stehen in `core/effect.go` und `core/status.go`, die Zahlen der Zustände in `core/content.go`.

- **Fünf Skills, je einer in einem Ausrüstungsstück:** siehe „Ausrüstung und Einprägen“. Der Basis-Angriff der Waffe hat keinen Button.
- **Basis-Angriff (seit 0.86.0, `Fighter.Tireless`):** Er lädt von selbst weiter. Ein Skill mit Ladezeit nimmt seinen Platz im Balken, danach fängt der Ring wieder von vorn an (`goOn`, Vorgabe von Martin, 1.1.2027). Das gilt auch für Skills, die sofort wirken. Die Stufe der Combo bleibt, sonst käme bei vielen Skills nie ein letzter Hieb. So lohnt es sich, auf das Ende des Rings zu warten: Dann trifft der Hieb noch, und der Skill beginnt gleich danach. Bis 0.156.0 ging der Hieb dort weiter, wo er war.
- **Halbes Tempo, doppelte Wirkung (seit 0.90.0, Vorgabe, `core/pace.go`):** Alles, was der Spieler tut, lädt und kühlt doppelt so lange (`heroPace` 50 %), dafür zählen Schaden, Heilung und Schild doppelt (`heroMight` 200 %). Was er bewirkt, hält doppelt so lange: Gift tickt weiter jede Sekunde gleich stark, nur länger. So bleibt die Leistung pro Sekunde gleich, und jeder Druck ist wichtiger. Energie bleibt, wie sie ist, denn Kosten und Gewinn kommen beide halb so oft.
  - Die Gegner behalten das Tempo der Daten, sonst wären Unterbrechen und Parieren andere Aufgaben. `skills.json` gilt für beide, der Spieler liest umgerechnete Texte (`heroic`).
  - Das Tempo ist eine Zahl je Kämpfer (`Fighter.Pace`), damit es in späteren Sagas mit dem Fortschritt steigen kann. Das ist noch nicht gebaut.
  - Man beendet halb so viele Züge und pariert deshalb seltener. Dafür sind die Gegner auf Normal etwas milder und haben wieder ihr einfaches Leben. Gemessen in 48 Gebieten: 10,3 s je Kampf, vorher 10,0 s.
  - **Skills nachgemessen (0.94.0):** Mit dem halben Tempo hatten sich die Skills verschoben, gemessen mit zufälligen Ausrüstungen in sechs Gebieten (`TestBuilds` auf Normal). Zu schwach waren langsame Basis-Angriffe, reine Schadens-Skills für die Schuhe, lange Heilungen und alles mit Helpers, weil der Kampf endet, bevor sie sich lohnen. Zu stark waren Passives, die nicht vom Tempo abhängen („Every fight starts with …“, „Every Perfect heals …“). Rund 45 Skills haben neue Zahlen, ein Helper trifft für 4 statt 3. Weil Unterbrechen auf Normal so viel wert ist, liegen solche Skills weiter vorn.
  - Bossregeln, die auf viele Züge warten, zählen jeden Zug des Helden doppelt (`moveCounts`). Aufträge und Herausforderungen verlangen etwa halb so viele Züge.
- **Perfekt beenden:** Am Ende des Rings beendet jeder der vier Buttons den Zug, auch wenn sein Skill noch abkühlt oder zu teuer ist (`finishes`). Dadurch kann man immer parieren. Ist der Skill bereit, beginnt er gleich danach.
- **Regeln und Basis-Angriff (seit 0.87.1, `chosen` in `land`, `core/strikes_test.go`):** Was von selbst läuft, ist keine Tat. Alle Bossregeln, Aufträge und Herausforderungen, die Züge, Treffer oder große Züge zählen, zählen einen Basis-Angriff deshalb nur, wenn der Spieler ihn perfekt beendet hat. Sonst füllten sich Eimer und Zeichen ohne Zutun, und wer etwas lassen soll (die Herde, das Echo, der Turm im Sand), könnte es nicht.
- Auch Gegner-Skills, die während eines großen Zugs härter treffen, und der Drachen des Captains reagieren nur auf große Skills (`Fighter.Swings`). Vorher traf Stage Fright doppelt, sobald die Klinge von selbst zu ihrem letzten Hieb ausholte.
- **Lieber über Zeit als je Gegner (Vorgabe von Martin, 1.1.2027):** Was wirkt, hat eine eigene Zeit und hört nicht auf, weil ein Gegner fällt. Helpers, Shield, Haste und alle anderen Buffs laufen beim nächsten Gegner weiter, auch Debuffs auf den Helden, ein wartender Folgeeffekt und die Dauerwirkungen (`Fighter.rest`). Zwischen zwei Kämpfen steht die Zeit. `Fighter.calm` räumt alles ab, wenn niemand mehr kämpft. Neue Skills und Regeln halten sich daran.
- **Debuffs liegen auf dem Boden (`Run.passOn` in `core/status.go`, gezeichnet in `ground.go`, gemalt von `art/puddles.py`):** Alle Debuffs eines Gegners sieht man als Lache, Feuer, Eis oder Risse unter ihm. Fällt er, bleiben sie mit ihrer Restzeit liegen, und der nächste steht darin, auch der Boss. Tritt ein Boss für seine Kleinen zur Seite, stehen die darin. Nicht auf Gegner, die nie angreifen, und nicht, wenn man den letzten in Frieden gelassen hat. Grund: Martin fand sie zu schwach, weil sie bei jedem Gegner neu anfangen, und die Simulation gab ihm recht (Skill Poison gewann in Dusk Rooftops 25 Punkte weniger als der Durchschnitt, jetzt 3, und Kämpfe damit dauern 6,2 statt 8,1 s). Der Skill Poison gibt jetzt 5 Poison, Flashpoint trifft fester, Viper Kiss kostet dafür 3 Kraft.
- **Folgeeffekte warten auf den nächsten gedrückten Skill (seit 0.89.1, `Follow.suits`):** Der Basis-Angriff verbraucht sie nicht, auch nicht perfekt beendet. Vorher holte er sie sich nach etwa einer halben Sekunde, und es war fast egal, was man danach drückte. Ausnahme sind Folgeeffekte, die den Basis-Angriff nennen („A basic attack hits for 8 more“). Im Text steht deshalb „Next skill:“ oder bei diesen „Next:“ (`Follow.Says`). Für Gegner gilt dasselbe.
- Regeln auf dem Boden gelten nur für gedrückte Skills. Für „No repeats“ zählt der Skill davor, auch wenn dazwischen der Basis-Angriff getroffen hat. Etwa jeder vierte gedrückte Skill wiederholt den davor, die Regel ist also spürbar.
- Ausnahmen mit Absicht: Launen (Akt 11), Papier (jeder Treffer), die Neigung des Hauses (Schaden). Dort arbeitet der Basis-Angriff mit, und der Spieler entscheidet, wann er teure Skills dazwischensetzt.
- Zahlen dazu (vor dem halben Tempo): In einem Lauf mit zehn Kämpfen drückt man etwa 30 bis 40 Skills. Dazu kommen ein perfekter Basis-Angriff oder keiner bei langsamen, etwa 28 bei durchschnittlichen und 70 bei guten Spielern.
- **Combo:** Nur Skills, die nichts kosten, haben mehrere Stufen (bis zu 3). Danach beginnt die Combo vorn, oder die letzte Stufe wiederholt sich.
- **Folgeeffekte (seit 0.33.0):** Ein Skill, der Kraft kostet, ist ein einzelner starker Zug und hinterlässt etwas: einen Zustand, der länger hält, oder einen Folgeeffekt (`Follow` in `core/skill.go`). Früher lag das Beste erst in der letzten Stufe, deshalb fühlte sich alles andere falsch an.
  - Der nächste andere Skill löst ihn ein und tut zusätzlich, was da steht. Er kann auf einen Treffer (`hit`), den Grundangriff (`auto`), eine Heilung (`heal`) oder alles (`any`) warten und eine Bedingung haben („A hit on a bleeding foe heals 12“).
  - Passt der nächste Skill nicht, ist der Folgeeffekt weg. Ein verfehlter Zug verbraucht ihn nicht, und er wartet auch beim nächsten Gegner noch. Zeitdruck gibt es keinen.
  - Derselbe Skill löst seinen eigenen Folgeeffekt nie ein, er erneuert ihn nur. Sonst wäre dreimal hintereinander wieder das Beste.
  - Es wartet immer nur einer. Gegner folgen denselben Regeln.
- **Dauerwirkungen (seit 0.38.0):** Statt eines Folgeeffekts kann ein Skill eine Wirkung hinterlassen, die 20 Sekunden bleibt, auch beim nächsten Gegner (bis 0.156.0 bis zum Ende des Kampfs, `lastingTime`). Noch einmal benutzen startet die Zeit neu (`Lasting` in `core/skill.go`, gebaut wie ein `Passive`). Grund: Im ersten Akt fehlen die meisten Zustände noch, und viele Skills waren dort nur eine Zahl.
  - Sie beginnt, wenn der Skill zum ersten Mal wirkt. Noch einmal benutzen verstärkt sie nicht, sonst wäre wieder dreimal hintereinander das Beste. Ein verfehlter Zug schaltet sie nicht ein.
  - Ein Skill hinterlässt einen Folgeeffekt oder eine Dauerwirkung, nie beides. Grundangriffe haben keine.
  - Jeder Skill, den man ohne gelernte Effekte benutzen kann, hinterlässt schon etwas oder hat eine passive Wirkung (`TestSkillsLeaveSomethingFromTheStart`). Dafür nur Schaden, Heilung, Kraft und Prozente nehmen, keinen neuen Zustand.
- **Links (seit 0.65.0):** Ein Zug kann mehr, solange ein Zustand wirkt, den ein anderer Skill bringt (`Link` in `core/skill.go`): Croc Bite beißt mit Rage fester, Fright unterbricht einen brennenden Gegner. Grund: Vorher lohnte fast jede Kombination gleich, weil 42 von 46 Folgeeffekten ohne Bedingung waren.
  - Ein Link verbraucht nichts und ist nur ein Aufschlag. Kennt der Spieler den Zustand noch nicht, fehlt der Link, der Rest des Skills bleibt.
  - Zu jedem Link gibt es in einem anderen Ausrüstungsstück einen Skill, der den Zustand bringt (`TestEveryLinkHasAPartner`).
  - Anzeige: Das Zeichen des Zustands steht links auf dem Button, solange der Link wirkt. Nach dem Zug steht „+ Rage“ unter seinem Namen. Ansehen: `art/shots/links.js`.
  - Jeder Helper zieht 7 % von den Treffern des Gegners ab, damit Skills mit Helfern auch schützen.
- **Effekte kommen nach und nach (seit 0.34.0):** Am Anfang gibt es nur Schild. Der erste Sieg über einen Boss lehrt höchstens einen Effekt (`Area.Teaches`), danach erklärt ihn ein Bildschirm (`Lesson`). Grund: Wer alles gleichzeitig sieht, lernt nichts davon, und spätere Akte sollen noch etwas Neues haben.

  | Boss in | bringt |
  |---|---|
  | Green Meadow | Poison (und den Skill Poison, den jeder bekommt) |
  | Cinder Works | nichts |
  | Jungle | Rage |
  | Graveyard | Helpers |
  | Midnight Tower | nichts |
  | Neon Alley | Cracked |
  | First Light | Burn |
  | Silent Lake (dritte Welt) | Slow |

  - Bleed, Weak, Blind, Hex, Regen, Haste, Veil, Decoy und Thorns lehrt noch niemand, sie warten auf spätere Akte. Ein neues Gebiet braucht dafür nur `Teaches` und einen Satz in `effectTexts`.
  - **Sparsam bleiben:** Geplant sind auf lange Sicht hunderte Akte in unterschiedlicher Länge. Zehn Effekte und sechs Edelsteine sind dafür wenig. Ein Akt bringt deshalb höchstens einen neuen Effekt oder einen Edelstein, viele Akte bringen keins von beiden und leben von neuen Gegnern, Skills und Kombinationen des Bekannten.
  - Gespeichert wird nichts Eigenes: Was man kann, ergibt sich aus den besiegten Bossen (`core/lesson.go`).
  - Skills, die auch ohne einen Effekt taugen, sind von Anfang an zu finden und tun nur den Rest (`sleepers` in `core/content.go`, mit eigenem Text). Lernt man den Effekt, können sie sofort mehr. Alle anderen warten („Not yet“) und liegen in keinem Pack.
  - Gegner können, was der Held kann, und dazu, was ihr Boss lehrt. In den Cinder Works brennt es also erst, wenn man Burn kennt.
  - Challenges zu einem unbekannten Effekt zeigen „Later“.
  - Alte Spielstände verlieren nichts: Gefundene Skills und Steine warten, bis ihr Effekt dran ist.
- **Sofort-Skills** wirken neben dem Balken. Gegner laden sie 0,6 s, damit man sie kommen sieht.
- **Große Züge** ersetzen den Finisher: Sie kündigen sich an und lassen sich unterbrechen, abblocken oder ins Leere locken.
- **Passiv** wirkt ein Skill schon durch das Ausrüsten. Passives löst nie anderes Passives aus.
- **Lange Kämpfe:** Nach 25 s wird der Gegner alle 5 s 15 % stärker.

**Gebiete:** Jedes Set hat ein Gebiet. Spielbar sind Green Meadow (Basic), Cinder Works (Fire), Jungle (Wild), Graveyard (Ritual), Midnight Tower (Clockwork) und Neon Alley (Neon), in der zweiten Welt Dusk Rooftops (Shadow), Glass Fair (Illusion) und The Mute Opera (Mesmer), in der dritten Mosswood (Forest), Broken Quarry (Earth), Silent Lake (Frost) und Thunder Mast (Storm).

**Challenges:** Jedes Gebiet hat fünf, wie die Ziele eines Levels in Tony Hawk's Pro Skater. Man sieht sie vor dem Start und kann mehrere in einem Lauf schaffen.

- Geschafft ist geschafft: Eine Challenge zählt sofort, auch wenn der Lauf danach verloren geht. Sie zahlt einmal das Vierfache des Goldes je Gegner.
- Die erste ist immer der Boss. **Genau eine ist schwer (seit 0.127.0, Wunsch von Martin, `hard` in `core/challenge.go`)**: Sie trägt „Hard“, zahlt das Doppelte und verlangt passende Ausrüstung. Alle anderen schafft auch ein Gelegenheitsspieler, der es darauf anlegt (`trying` in `core/challenge_test.go`). Ein Test zählt die schweren und misst die anderen.
- Der Text sagt, was zählt: „one foe“ ist ein Gegner, „in one trip“ alles zwischen Start und Boss, „the whole trip“ der ganze Lauf. Was sich über mehrere Läufe sammelt (`counted`), zeigt in der Liste seinen Stand, etwa 4/15.
- Richtwerte, gemessen auf Normal: 5 Perfects in Folge (Finale 4), höchstens 5 Heil-Skills (Finale 1 oder 2), 60 % HP. Schwer: höchstens 3 Heil-Skills, 80 % HP oder eine Zeit, die `trying` mit den ersten Skills in etwa jedem dritten Lauf schafft.
- Die Regeln stehen in `core/challenge.go`, die Listen und Zahlen in `core/content.go`. Gespeichert wird der Schlüssel (`basic/poison`): Zahlen darf man ändern, Schlüssel nicht.
- `go test ./core -run Fair -v` zeigt, wie oft simulierte Spieler jede Challenge schaffen, und schlägt an, wenn eine unmöglich ist oder nebenbei passiert.
- Alle Skills der ersten Welt brauchen 63 bis 93 Siege ohne angeheuerte Scouts (`TestEverySkillOfTheWorldComes`). Eine Welt verlangt dazu 250 Gegner und 300 perfekte Züge (bis 0.126.0 waren es 500), das sind etwa 25 Läufe.

**Nächte (seit 0.43.0):** Wer nach dem ersten Sieg über den Boss in ein Gebiet zurückkommt, trifft dort etwas anderes an (`core/night.go`, Listen als `nights` in `core/content.go`). Bisher haben Graveyard und Midnight Tower je drei, weil dort die meisten Wiederholungen anfallen: der Rang öffnet erst danach das nächste Gebiet.

- **Abwechslung (seit 0.67.0):** Jedes Gebiet hat mindestens vier verschiedene Gegner, jede Nacht mindestens drei, und nie kommt derselbe zweimal hintereinander (`Run.another`). Gäste aus anderen Gebieten stehen in `Area.Guests` und haben dort eigene Kraft (`strong`). Ein Test zählt nach.
- Eine Nacht hat einen Namen, eigene Gegner (auch Gäste aus anderen Gebieten, wo es passt) und auf halbem Weg einen Champion mit mehr Leben und anderen Skills. Zahl der Kämpfe, Gold und Boss bleiben gleich, damit Tempo und Wirtschaft gleich bleiben.
- Sie wechseln sich ab, nach der letzten kommt einmal der gewöhnliche Lauf (`Profile.Nights`). Der erste Besuch ist immer gewöhnlich.
- `TestNightsAreFair` prüft, dass jede ungefähr so gut zu gewinnen ist wie ein gewöhnlicher Lauf.

**Überraschungen der Bosse (seit 0.43.0):** Die beiden Bosse, die keinen Effekt lehren, tun bei halbem Leben etwas, das sonst niemand kann (`core/twist.go`). Neue Regeln muss man dafür nicht kennen, ein Satz im Bild genügt.

- **Foundry Mother** schickt zwei Little Wicks vor. Man bekämpft sie nacheinander, dann ist sie wieder da, wie sie war. Ihr Leben ist dafür um ein Zehntel kleiner.
- **The Timekeeper** lädt „Midnight“, einen großen Zug von 3 s. Schlägt er durch, haben beide wieder das Leben von vor 8 s. Meist will man ihn unterbrechen, nach einem schlechten Tausch lässt man ihn vielleicht gewähren.
- **Ringmaster** (zweite Welt) spiegelt die Knöpfe: Der erste Skill steht dann ganz rechts, die Tasten wandern mit (`Fighter.Place`).
- **The Diva** (zweite Welt) hält einen Ton: ein großer Zug von sechs Sekunden, der dem Helden jede Sekunde Energie nimmt (`doHold`), bis er unterbrochen wird.

**Finale „First Light“ (seit 0.24.0, neu gebaut in 0.32.0; Achtung, dieser Abschnitt verrät die Geschichte):** Ein einzelner Kampf auf dem Dach gegen Baron Magpie (`core/finale.go`, hängt an `World.Finale`, `Area.Duel`). Er versteigert dem Helden die eigenen Skills (`core/auction.go`).

- **Auktion:** ein großer Zug von 3,6 s. Zu Beginn hängt ein Preisschild an einem Skill, der gerade einsetzbar ist, nie am Autoangriff und möglichst nicht zweimal am selben. Wer ihn vor dem Hammer benutzt, behält ihn („No sale“): Der Zug bricht ab, der Baron ist benommen und bekommt 5 Cracked. Sonst ist der Skill 9 s weg („Sold“), und der Baron bekommt 20 Schild. Unterbrechen hilft wie bei jedem großen Zug. Einen neuen Knopf braucht es nicht.
- **Halbe Leben:** Er versteigert den Morgen, der Himmel verliert seine Farbe, und die Auktionen kommen doppelt so schnell. Jedes „No sale“ bringt ein Drittel der Farbe zurück (`Enemy.Morning`), der Sieg alles.
- Seine Skills (`magpieSkills`) stehen in `core/content.go` und nicht in `skills.json`, weil niemand sie finden kann. Neu sind die Wirkungen `sell` und `take` (nimmt Schild und gute Wirkungen).
- 592 Leben, 66 % Schaden, 0,5 s Pause zwischen zwei Zügen.
- Seit 0.38.0 gewinnen in der Stichprobe von 69 Loadouts gute und durchschnittliche Spieler immer (22 s und 29 s), langsame 84 % (45 s). Davor galt:
- Siege in der Simulation über alle 11.089 erreichbaren Loadouts: gut 99 % (24 s), durchschnittlich 99 % (31 s), langsam 68 % (45 s), mit den ersten Skills 38 von 40. Wer das Preisschild nie beachtet, gewinnt auch: gut 97 %, langsam 42 %. Aussichtslos ist für gute Spieler kein Loadout, für durchschnittliche sieben, alle mit Neon Pistol und Parting Howl ohne Helfer. Nachmessen: `go test ./core -run FinaleIsWinnable -search -v` (rund 8 Minuten).
- Belohnung: 40 Gold und höchstens 12 Erfahrung, weil weniger als acht Kämpfe (`fullRun`) weniger Erfahrung zahlen. Keine Scouts, kein Pack. Je Minute bringt Neon Alley mehr, das hält ein Test fest.
- Es ist der letzte Ort auf der Karte, von Anfang an zu sehen, und öffnet sich mit dem sechsten Teil statt mit einem Rang (`Area.Parts`, `MayEnter`). Seine Challenges zählen für die Achievements der Welt mit.
- **Szenen** (`Scene` in `core/story.go`, Texte in `core/content.go`): Zwei kurze Besuche kommen nach dem dritten und dem fünften Teil (`visits`), drei Bilder vor dem ersten Kampf (`meeting`), vier nach dem ersten Sieg (`ending`). Jede sieht man einmal, gespeichert in `Profile.Seen`. Wer das alte Finale schon gewonnen hatte, behält alles und sieht `meeting` und `ending` beim nächsten Besuch einmal. Das Ergebnis heißt immer „Baron Magpie got away“.
- `art/shots/roof.js` geht das Finale durch.

**Das Schiff (seit 0.23.0):** Das Ziel des Spiels. Das Schiff steht kaputt in der Wiese, sechs Teile fehlen, jeder Boss hat eines (`core/ship.go`, Texte als `Parts` in `core/content.go`).

- Ein Teil gilt als gefunden, wenn die Boss-Challenge des Gebiets geschafft ist (`fire/boss`). Gespeichert wird dafür nichts Eigenes, alte Spielstände haben ihre Teile sofort.
- Der erste Sieg über einen Boss zeigt nach dem Ergebnis die Fundszene (`Discovery`): das Teil, ein Hinweis, danach ein kurzes Gespräch im Textfenster. Danach kommt ein mögliches Booster-Pack.
- „Ship“ zeigt alle sechs. Gefundene erzählen ihren Hinweis noch einmal, fehlende nennen Boss und Gebiet.
- Gebiete öffnen sich nach Rang. Jeder Hinweis muss deshalb für sich allein verständlich sein.
- **Auftakt:** Nur ein ganz neues Spiel beginnt mit fünf Standbildern (`core/story.go`, `prologue` in `core/content.go`, Bilder `assets/story_<Schlüssel>.png`). Jeder Druck blättert weiter, B oder „Skip“ überspringt alles. Hat sich der Auftakt stark geändert, bekommt `prologueKey` eine neue Nummer, dann sehen ihn alte Spielstände einmal nach dem Titelbild.
- **Worte vor dem Boss:** Vor dem ersten Kampf gegen einen Boss sagen er, das Schiff und Tau in höchstens fünf Zeilen, wer das ist, warum er das Teil hat und warum er es nicht hergibt (`Area.Words` in `core/content.go`, `core/words.go`, gezeichnet in `fight.go`). Die Zeit steht dabei still, danach kommen sie nicht wieder. Rätsel dürfen offen bleiben, der Grund für einen Kampf nicht.
- `art/shots/ship.js` geht die Bildschirme durch.

**Achievements:** Gehören zur Welt und laufen über viele Läufe. Die sechs spielbaren Gebiete sind die erste Welt, „Green World“ (Name vorläufig). Jedes gibt 3 Vorräte.

**Eine neue Welt (seit 0.46.0)** ist fast nur Inhalt. Eine Zeile in `Worlds` (`core/content.go`) nennt:

- `After` (das Finale, nach dem man hinfliegen kann), `Rank` (der Rang, den es außerdem braucht, siehe „Balance“; mit der Simulation messen), `Arrival` (Szene beim ersten Flug), `Meeting` und `Ending` (vor und nach dem Finale), `Aims` (Sätze über das Ziel).
- `Host`: Aufträge einer Person, die die Gebiete nacheinander öffnen, statt des Rangs. Auch verlorene Läufe zählen. Der Ort dieser Person hat `Spot.Host`.
- `Spots` und `Paths`: die Karte. `Soon` sperrt einen Ort bis zum nächsten Update. So kann ein Akt in Schritten erscheinen, ohne dass jemand feststeckt. Ein leeres `Finale` ist erlaubt, solange die Welt nicht fertig ist.

Dazu gehören Bilder: die Karte (ein Maler wie `art/map_dusk.py`, angemeldet in `art/map.py`, Bewegung darauf in `mapLives`), Standbilder (`art/story_dusk.py`), eine Stadt (`art/town.py`), ein Platz auf der Sternenkarte (`Regions`, ein neuer Planet in `art/chart.py`), je Gebiet ein Schiffsteil (`art/ship.py`), ein Deckel (`art/tin.py`) und ein Edelstein (`art/gear.py`).

**Was man sammelt:** Gold (Münze), Vorräte (Rucksack), Erfahrung (Schild mit Stern, dasselbe Zeichen wie der Rang), Favours (Schleife), Schrott, Splitter und Star Crumbs. Das i oben rechts im Dorf und bei den Quests (Taste Y) sagt zu jedem, wofür es gut ist (`core/purse.go`, `purse.go`); eine neue Währung braucht dort eine Zeile. Die Zeichen sind gemalt, mit eigenen Farben (`PAINTED` in `art/ui.py`). Die Zielscheibe steht für die Challenges eines Gebiets, der Pokal nur für die Achievements einer Welt. Karte und Sternenkarte zeigen den Rang unter dem Gold.

**Favours:** Eine Währung, die es nur für Quests gibt, ab der zweiten Welt. Sie kauft beim Händler Steine, die sonst nirgends zu finden sind (`Good.Cut`). Man sieht sie nur im Dorf, beim Händler und bei den Quests.

**Szene vor einem Gebiet (`Area.Opening`):** Vor dem ersten Lauf sagt sie in höchstens drei Seiten, wer dort wartet, was er will und warum gekämpft wird. Rätsel dürfen offen bleiben, der Grund für einen Kampf nicht (Rückmeldung von Martin zu Akt 2). Wer das Gebiet schon kennt, sieht eine neue Szene beim nächsten Besuch.

**Finale „The Long Good Night“ (Achtung, verrät die Geschichte):** Ein Kampf vor Publikum (`Area.Hall`, `core/hall.go`, `hall.go`, Bilder aus `art/gallery.py` und `art/hush.py`).

- Zehn Schläfer sitzen oben im Bild. Was laut ist, weckt einen: ein Perfect, eine Unterbrechung, ein großer Zug, der trifft, und ein eingelöster Folgeeffekt (`Deeds.Loud`). Dieselbe Zahl zählt die dritte Quest davor.
- Riva schläft zuerst mit, ihre beiden Skills auch. Sie wacht als Erste auf, spätestens nach 10 Sekunden, und bleibt wach.
- Wer wach ist, wirft Kissen. Lullaby, der große Zug der Gegnerin, schläfert vier wieder ein. Bei 50, 35 und 20 % zerbricht ein Glas und weckt zwei.
- Unter 10 % ist sie müde. Dann gewinnt, wer zwei Sekunden nichts drückt, jeder Druck beginnt die Zeit von vorn. Nach acht Sekunden verblassen die Skills und „Let her sleep“ erscheint.
- Gemessen: 33 s langsam, 24 s durchschnittlich, 20 s gut, alle gewinnen 60 von 60.
- Danach steht der ganze Name auf dem Schiff (`Profile.Named`).

**Gezeiten (Achtung, ab hier verrät es die dritte Welt):** `World.Tides` schaltet eine Uhr ein (`core/tide.go`), die Flut und Ebbe abwechselt, für beide Kämpfer gleich. Bei Flut laden alle Balken schneller, bei Ebbe treffen große Züge härter (`tideHeavy`). Es zählt der Moment, in dem der Zug landet: Eine Marke im Ring zeigt, wann es umschlägt. Über der Uhr steht die ganze Zeit, welche Gezeit ist und was sie tut (`Tide.Says`), denn der Name allein verrät es nicht. Die Uhr läuft nur im Kampf und über die Gegner hinweg weiter. Jeder Boss geht anders damit um (`waits`, `drifts` und die Drachen des Captains, in `core/library.go`).

**Loadouts:** Ab dem Sieg über den zweiten Boss der dritten Welt (`hooksAfter`) hält „Loadouts“ unter Equipment sechsmal alle fünf Skills fest (`core/preset.go`, `rack.go`): speichern, laden, umbenennen, löschen. Namen werden aus Skills und Effekten gewählt, weil das RG 35 keine Tastatur hat. Gespeichert wird der Schlüssel des Namens.

**Tat in einer Szene (`Slide.Button`):** Eine Seite kann auf einen Knopf warten, der etwas tut („Say it“). „Skip“ hält dort an. **Mehr zu lesen (`Stop.More`):** Ein Haltepunkt zeigt bei jedem „Look“ den nächsten Satz.

**Finale der dritten Welt:** Jeder große Zug, der trifft, füllt einen von acht Eimern (`TubBuckets`, `tub.go`, Bilder aus `art/buckets.py`). Gemessen: 23 s durchschnittlich, 18 s gut, langsame Spieler gewinnen 40 von 40. Der Basis-Angriff füllt seit 0.87.1 nur dann einen, wenn man ihn perfekt beendet.

**Bilder der dritten Welt:** Landschaften `art/scene_low.py` mit Material aus `art/tide.py` und Dingen am Rand aus `art/shore.py`, Karte `art/map_low.py`, Standbilder `art/story_low.py`, ihre Leute `art/townsfolk.py` (drei Körperformen, jeder mit einem eigenen Ding), Symbole des Finales `art/skillicons_puddle.py`. `LOW=<Teil> node art/shots/shoot.js dist/web /tmp/shots art/shots/low.js` geht alles durch.

**Regeln am Boden (Achtung, ab hier verrät es die vierte Welt):** `Area.Rules` lässt im Kampf Regeln auf den Boden stempeln (`core/stamp.go`, gezeichnet in `rule.go`), sie gelten für beide Kämpfer 6 s lang, danach ist 4 s Pause. Es gibt drei: große Züge treffen halb so hart, derselbe Skill zweimal hintereinander trifft halb so hart (eine Combo zählt als ein Skill), Skills mit Kosten kosten 1 Energie mehr. Ein teurer Zug im perfekten Moment hebt die Regel auf („Objection“). Ein Siegel auf dem Knopf zeigt, welchen Skill die Regel gerade trifft. Rivas Hinweis kommt nur bis zum ersten Einspruch.

- Jeder Boss hat eine Eigenheit: gestreckt trifft mehr, zusammengezogen trifft weniger (`Fighter.Form`); wiederholte Skills prallen ab (`mimics`); ein Schrank steht nach einer Unterbrechung offen (`Fighter.Cabinet`).
- Gemessen, Siege langsamer Spieler von 60: 50, 53 und 50. Durchschnittliche und gute gewinnen alle.
- `Profile.Outfits` nennt die Kleidung für beide Figuren, neue Kleidung hängt an einer gesehenen Szene (`outfits` in `core/content.go`).
- **Das Finale** (`core/finale.go`) ging zusammen mit der fünften Welt auf, denn nach ihm fehlt Riva.
- `Area.Alone`: Tau kämpft allein und macht alle vier Züge, Riva schaut zu (`Hero.Watched`). `Area.Won` und `Area.Lost` ersetzen die Worte am Ende. Die Menge am Rand hüpft bei jedem Einspruch (`ring.go`).
- `Profile.Gone` sagt, dass Riva fort ist, in allen Welten und auf allen Bildern. `Profile.Duo` fragt danach. Die fünfte Welt holt sie dort zurück (`Profile.Returned`).
- **Antworten:** Eine Folie kann zwei Knöpfe haben (`Slide.Button`, `Slide.Other`). Mit `Asks` wird die erste Antwort gespeichert (`Profile.Answers`), und eine spätere Folie mit `After` zeigt das passende Bild. `Reply` antwortet, bevor es weitergeht, und `Stands` hält eine stille Folie fest. Die erste Frage ist, wer am Fenster schläft (`window`).
- Gemessen im Finale: Langsame, durchschnittliche und gute Spieler gewinnen je 40 von 40, in 42, 29 und 23 s.
- **Bilder:** Landschaften `art/scene_case.py`, Dinge am Rand `art/desk.py`, Karte `art/map_case.py`, Standbilder `art/story_case.py` und `art/story_verdict.py`, blasse Gäste `art/grey.py` (nach jedem Neubau von `scrapcat`, `patchwork` oder `doorman` noch einmal laufen lassen). `CASE=<Teil> node art/shots/shoot.js dist/web /tmp/shots art/shots/case.js` geht alles durch.

**Die fünfte Welt (Achtung, verrät das Ende der ersten Saga):** Alle Namen, Texte und Zahlen stehen in `core/content_depot.go`, die Regeln in `core/helper.go`, `core/depot.go` und `core/form.go`, gezeichnet in `ringside.go` und `lastform.go`.

- **Helfer am Ring (`World.Helped`, `core/helper.go`):** Tau kämpft allein, aber ein früherer Gegner steht daneben. Jeder Skill, der trifft, füllt dessen Zeichen um einen Punkt, ein perfekter Zug um zwei (`Profile.newRing`, `helperNeeds`). Ist es voll, hilft er von selbst: einen großen Zug verkaufen, den Gegner einschläfern, Taus Balken beschleunigen, gute Wirkungen streichen. Es gibt keinen Knopf dafür, weil vier Skills und ein Balken schon genug zu entscheiden sind. Die Punkte bleiben von Gegner zu Gegner. Wer dort steht, wählt man vor dem Lauf, je Gebiet gemerkt (`Profile.Chosen`), vorgeschlagen wird, wer am besten passt.
- **Bosse:** Papier hält je Schicht höchstens 14 Schaden ab, jeder Treffer reißt genau eine ab, also sind viele kleine Treffer besser als ein großer. Ein zugeklebter Skill geht nach 8 s oder zwei perfekten Zügen auf. Der siebte Zug, egal von wem, bringt die Herde. Auf dem Fass trifft alles halb, nach dem eigenen großen Zug des Bosses doppelt. Das Zeichen dafür steht immer zwischen den Kämpfern (`token`).
- **Finale:** Drei Züge des Gegners sind Schubladen, eine Unterbrechung leert sie für den Rest des Kampfes. Vier Helfer wechseln sich ab. Bei 47 % kommt Riva zurück (`Run.comeBack`), Balken, Energie und Abklingzeiten bleiben dabei stehen, und kein Druck geht verloren. Bei 20 % endet der Kampf, niemand hat verloren. Danach gibt es ein Formular, und nur das leere ist richtig (`Form`).
- Jeder Schritt danach ist gespeichert (`Game.resume`): Wer das Spiel mittendrin schließt, macht dort weiter. Die letzten zwei Szenen warten auf der Karte der ersten Welt (`homeSteps`), eine Lampe blinkt dort.
- Gemessen, Siege langsamer Spieler von 30 mit den ersten Skills: 12, 26 und 14, mit Skills aus der Welt mehr. Durchschnittliche und gute gewinnen alle. Das Finale gewinnen alle, in 31 bis 41 s mit den ersten Skills.
- **Figuren, die sich im Kampf ändern:** `freed`, `formOf` und `poseOf` (`world.go`, `rule.go`) sagen, welches Bild gilt. The Packer hat eines je Papierschicht, The Stopper eines ohne Wasser und eines mit, The Claimant eines je Größe (`states` in `art/build.py`). Was zurückgegeben ist, ändert auch die Karte (`map_depot_1` bis `_4`) und die Landschaften.
- **Bilder:** Landschaften `art/scene_depot.py`, Dinge am Rand `art/depot_props.py`, Karte `art/map_depot.py`, Standbilder `art/story_refund.py` und die Schlüsselszenen in `art/story_depot.py`. Riva trägt vom Nähen bis zum Ende von Case 400 nichts Rotes, und Taus Schal ist so lange doppelt so lang (`outfits`, `hero_double`, `partner_plain`).
- **Ansehen:** `DEPOT=<Teil> node art/shots/shoot.js dist/web /tmp/shots art/shots/depot.js` geht alles durch.

**Die sechste Welt (Achtung, verrät den Anfang der zweiten Saga):** Alle Namen, Texte und Zahlen stehen in `core/content_august.go`, die Regeln in `core/fork.go`, `core/august.go`, `core/whistle.go` und `core/lid.go`, gezeichnet in `fork.go` und `host.go`.

- **Abzweigungen (`Area.Forks`, bleiben ab hier):** Dreimal je Lauf teilt sich der Weg, in jedem Gebiet vor anderen Kämpfen (`Forks.Before`), damit man es nicht vorausahnt. Zur ersten Abzweigung eines Gebiets gehört ein eigener Satz (`Forks.Line`). Links steht ein gewöhnlicher Gegner, rechts ein stärkerer mit 60 % mehr HP und 40 % mehr Kraft. Dort liegt ein Paket, je Lauf eines von jeder Art: ein Level sofort, 2 Schrott oder ein Schritt für die Scouts. Schrott und Schritt gibt es erst mit dem Sieg über den Lauf. Gold liegt nie darin, weil am Ende eines Akts ohnehin viel davon übrig ist. Die Zeit steht still, und nichts ist ausgewählt, bis die Person selbst wählt. Andere Welten geben den Wegen eigene Namen (`Forks.Names`).
- **Erste Begegnung (`Area.Hails`):** Wo keine Szene ein Gebiet eröffnet, sagt der erste Gegner beim ersten Besuch drei kurze Zeilen. Wer das Gebiet schon geschafft hat, hört sie nicht mehr. Vor jedem Boss, auch in den Gebieten mit Eröffnung, stehen drei bis fünf Zeilen (`Area.Words`).
- **Lesbarkeit:** Hinter den Worten einer Szene liegt ein dunkler Verlauf (`story.go`), hinter langen Sätzen im Kampf eine dunkle Fläche (`backing` in `fight.go`), weil viele Bilder unten oder am Himmel hell sind.
- **Aussehen des stärkeren Gegners (`scenery.drift`, `world.go`):** Was um seine Füße liegt und um ihn fällt, gehört zum Ort. `speed` unter 0 lässt es steigen.
- **Bosse:** Zwei Regeln bricht man mit einer Unterbrechung oder mit einem großen Zug, der Energie kostet (`Skill.Loose`), so wird kein bestimmter Skill verlangt. Beim dritten sagt eine Pfeife, wer dran ist: Außer der Reihe trifft man nur schwächer, gleich nach dem Pfiff stärker. Das Zeichen dafür steht zwischen den Kämpfern, und es leuchtet, sobald der eigene Zug die Regel bricht.
- **Finale:** Die Gegnerin strickt einen Schild und daraus einen Schal, der den nächsten Treffer verfehlen lässt. Bei einem Drittel ihrer HP endet der Kampf, niemand hat verloren. Danach drücken alle drei gemeinsam den Deckel zu (`Lid`), jeder gedrückte Zug, der trifft, zählt einen Schritt, ein perfekter zwei.
- Gemessen, Siege langsamer Spieler von 60 auf geräumten Wegen: 60, 60 und 60, auf den schweren 57, 56 und 53. Durchschnittliche und gute gewinnen alle. Das Finale gewinnen alle, in 47, 29 und 21 s. Der Akt dauert 8 Läufe, und niemand muss für den Rang üben (`World.Rank` 15, langsame Spieler kommen mit 15,7 an).
- **Bilder:** Landschaften `art/scene_august.py`, Dinge am Rand `art/winter_props.py`, Karte `art/map_august.py` (vier Stände wie im Depot), Standbilder `art/story_august.py`. Reines Weiß gehört den Figuren, Schnee am Boden ist hellblau, sonst verschwinden sie darin.
- **Ansehen:** `AUGUST=<Teil> node art/shots/shoot.js dist/web /tmp/shots art/shots/august.js` geht alles durch.

**Die siebte Welt (Achtung, verrät den siebten und achten Akt):** Zwei Akte in einer kleinen Welt. Alle Namen, Texte und Zahlen stehen in `core/content_rounds.go`, die Regeln der beiden Bosse in `core/oven.go` und `core/echo.go`, gezeichnet in `rounds.go`.

- **Freie Reihenfolge:** Beide Gebiete sind sofort offen. Was Tau und Riva schon tragen, hängt deshalb von der Reihenfolge ab: `Slide.Beaten` nennt ein Gebiet, nach dessen Boss ein Bild mit „_too“ im Namen gilt, und die Karte hat für jede Lieferung ein eigenes Bild (`Profile.Homes`).
- **Welt ohne Finale:** Sie gilt als geschafft, sobald alle offenen Gebiete geschafft sind. Das wird gespeichert, damit spätere Gebiete sie nicht wieder schließen.
- **Der Ofen** wird mit jeder Sekunde heißer und trifft damit stärker. Nach seinem großen Zug steht die Klappe offen, und jeder Treffer kühlt ihn. Das Thermometer steht am rechten Rand.
- **Das Echo** lauscht alle 6 s für 2 s. Der letzte Zug aus dieser Zeit kommt schwächer zurück, sein Zeichen steht bis dahin im Mund. Ab halben HP merkt es sich zwei.
- **Stellen zum Horchen** sind Halte am Weg, die erst zwei Sekunden still bleiben (`rippling` in `map.go`).
- Gemessen, Siege langsamer Spieler von 60 auf den leichten Wegen: 54 bis 60, auf den schweren 32 und 51. Durchschnittliche und gute gewinnen alle. Die Welt dauert zwei Läufe, wenn man nur die Geschichte spielt, und niemand muss für Rang 16 üben.
- **Bilder:** Landschaften `art/scene_rounds.py`, Karte `art/map_rounds.py`, Standbilder `art/story_rounds.py`. **Ansehen:** `ROUNDS=<Teil> node art/shots/shoot.js dist/web /tmp/shots art/shots/rounds.js`.

**Die achte Welt (Achtung, verrät den neunten Akt):** Marrow Bay, zwei Gebiete und ein Finale. Alle Namen, Texte und Zahlen stehen in `core/content_bay.go`, die Regeln der Bosse in `core/bay.go`, gezeichnet in `bay.go`.

- **Regen** ist der Effekt dieser Welt, der erste Boss bringt ihn bei. Damit wachen auch ältere Skills auf, die darauf gewartet haben.
- **Der Painter** streicht sich selbst mit nasser Farbe, die ihn heilt. Jeder Treffer wischt etwas davon ab, deshalb helfen viele kleine Treffer mehr als ein großer. Der Tropfen neben ihm steht, solange die Farbe nass ist.
- **Der Flag Bearer** wird umso stärker, je höher seine Flagge hängt. Ein großer Zug holt sie herunter.
- **Old Blue** ist zu groß für die Bucht: In festem Takt kommt eine Welle und heilt den, der zuletzt getroffen hat. Das Zeichen in der Mitte zeigt mit einem Ring, wann sie kommt, und mit einem Pfeil, zu wem.
- **Die Küste verändert sich:** `Profile.Coast` sagt, wie weit, von 0 bis `CoastLooks`. Die Karte hat für jede Stufe ein Bild, und nach dem Finale hängt sie von der Tageszeit ab.
- **Schwere Wege:** am Strand tiefes Wasser, in der Stadt frische Farbe, im Finale das ferne Blau (`scenery.drift`).
- Gemessen: Die Welt dauert 5 bis 6,5 Läufe, niemand muss für Rang 17 üben, und auch langsame Spieler gewinnen das Finale.
- **Bilder:** Landschaften `art/scene_bay.py`, Karte `art/map_bay.py`, Standbilder `art/story_bay.py`, Dinge am Boden `art/bay.py`, Symbole `art/skillicons_shore.py` und `art/skillicons_paint.py`. **Ansehen:** `BAY=<Teil> node art/shots/shoot.js dist/web /tmp/shots art/shots/bay.js`.

**Der zehnte Akt (Achtung, verrät ihn):** Die Geschichte kehrt in die siebte Welt zurück, ein Gebiet auf derselben Karte. Namen, Texte und Zahlen stehen in `core/content_picnic.go`.

- **Rückkehr in eine fertige Welt** (`Sequel`, `core/sequel.go`): Die Ankunft wartet an einem Ort der Welt davor, erst danach zeigen Karte, Guide und Sternenkarte das Gebiet. Die Welt bleibt dabei geschafft. Weitere solche Akte sind ein Eintrag in `sequels`.
- **King Ant** hebt in einem langen Zug drei Lasten nacheinander, jede schwerer (`core/picnic.go`, gezeichnet in `lift.go`). Wer ihn unterbricht, lässt die Last auf ihn fallen, die letzte trifft am stärksten. Es gibt dafür keinen bestimmten Skill, auch ein großer Zug, der Kraft kostet, reicht (`Skill.Loose`). Unter halben HP fängt er gleich mit dem Korb an.
- **Garden Gnome** steht hier still, solange er nicht angreift. Im hohen Gras stehen die Kämpfer hinter Halmen (`drift.blades`).
- **Erste Stufe der Ausrüstung** (`core/tier.go`, `tier.go`): Nach dem Boss hebt der Schmied ein dreimal verbessertes Stück für 5000 Gold, 8 Schrott und 20 Star Crumbs auf „Common“. Seine Eigenschaft steigt von 11 auf 15 %, und es bekommt einen Rahmen mit einer Niete. Weitere Stufen sind Zeilen in `tiers`.
- **Star Crumbs:** Die ersten 20 gibt der Boss. Danach hat jeder Boss einen, sobald drei andere besiegt sind, die Karte zeigt ihn am Schild. Drei je Nacht (bis 0.93 einen) verkaufen die Ameisen für je 1000 Gold (`Ants`, Knopf in der Leiste der Karte).
- **Gemessen:** Wer nur der Geschichte folgt, braucht 2 Läufe und wartet nie auf Rang 18. Alle gewinnen 60 von 60, auch auf den schweren Wegen, der Boss dauert 19 bis 31 s. Am Ende des Akts bleiben mit einem gehobenen Stück 16500 bis 20200 Gold, ohne Schmied etwa 27000. Die drei anderen Stücke kosten zusammen 15000 Gold und 60 Star Crumbs, damit hat das Gold bis zur nächsten Stufe einen Zweck.
- **Bilder:** Landschaft `art/scene_picnic.py`, Karte `art/map_rounds.py`, Standbilder `art/story_picnic.py`, Symbole `art/skillicons_picnic.py`. **Ansehen:** `PICNIC=<Teil> node art/shots/shoot.js dist/web /tmp/shots art/shots/picnic.js`.

**Die neunte Welt (Achtung, verrät den elften Akt):** Guffaw, zwei Gebiete ohne Finale. Namen, Texte und Zahlen stehen in `core/content_guffaw.go`.

- **Laune** (`core/mood.go`, gezeichnet in `mood.go`) gibt es nur hier. Kleine Treffer machen den Gegner fröhlich, wer ihn so besiegt, bekommt doppeltes Gold. Züge, die Kraft kosten, ärgern ihn: Er verliert seinen Schild und nimmt 20 % mehr Schaden. Der nächste Gegner beginnt mit der Laune des letzten. Das Gesicht zwischen den Lebensbalken zeigt sie.
- **Straight Man** stellt eine Frage und macht dann eine Pause. Was in der Pause landet, ist die Antwort. Ein bestimmter Skill ist dafür nicht nötig.
- **Old Laugh** hat selbst Launen, zwei Schilder zeigen die Regel, und unter halben HP dreht er sie um.
- **Wünsche des Dorfs** öffnen das zweite Gebiet. Die Karte hat ein zweites Bild, sobald die Welt geschafft ist, erst dann dreht sich das Rad.
- **Gemessen:** Wer nur der Geschichte folgt, braucht 3 Läufe und wartet nie auf den Rang. Langsame Spieler gewinnen mindestens 48 von 60, auch auf den schweren Wegen und in den Nächten, alle anderen 60. Die Bosse dauern 16 bis 31 s.
- **Bilder:** Landschaften `art/scene_guffaw.py`, Karte `art/map_guffaw.py`, Standbilder `art/story_guffaw.py`, Gesichter `art/mood.py`, Symbole `art/skillicons_fair.py` und `art/skillicons_jokes.py`. **Ansehen:** `LAUGH=<Teil> node art/shots/shoot.js dist/web /tmp/shots art/shots/laugh.js`.

**Der zwölfte Akt (Achtung, verrät ihn):** Die Geschichte kehrt noch einmal auf die Karte der siebten Welt zurück, ein Gebiet. Namen, Texte und Zahlen stehen in `core/content_house.go`.

- **Ein Ende, das wartet:** Bei diesem `Sequel` wohnt jemand im Gebiet und hat einen Wunsch. Der Akt ist erst zu Ende (`Sequel.Home`), wenn der Boss besiegt und der Wunsch erfüllt ist, bis dahin nennt die Karte ihn als Ziel (`Sequel.Wish`). Deshalb dauert der Akt drei Läufe statt einem.
- **Das Haus neigt sich** (`core/house.go`, gezeichnet in `house.go`): Nach vorn sind die Züge des Gegners langsam und schwer, nach hinten schnell und leicht. Unten steht es gerade, ab dem dritten Stockwerk liegt die Neigung je Kampf fest. Der Raum dreht sich dabei nur als Bild, Lampe und Bilder hängen dagegen, die Knöpfe bleiben gerade.
- **Number 44** kippt durch den Schaden der Helden nach hinten, bis es fällt. Ein perfekter Zug oder irgendein Zug von Riva fängt es auf, ein bestimmter Skill ist nicht nötig. Der Ring um die Tasse zeigt, wie weit es ist und wie lange man zum Fangen hat. Wer im Atlas `straight` hat, bleibt nach dem Kampf stehen (`actor.stays`).
- **Gemessen:** Wer nur der Geschichte folgt, braucht 3 Läufe und wartet nie auf Rang 20. Durchschnittliche und gute Spieler gewinnen 60 von 60. Langsame gewinnen auf den leichten Wegen 60, auf den schweren 49 und in den Nächten 40 und 51. Mit verbesserten Stücken gewinnen alle 60. Der Boss dauert 17 bis 32 s.
- **Bilder:** Landschaft `art/scene_house.py`, Karte `art/map_rounds.py`, Standbilder `art/story_view.py`, Symbole `art/skillicons_house.py`. **Ansehen:** `HOUSE=<Teil> node art/shots/shoot.js dist/web /tmp/shots art/shots/house.js`.

**Die zehnte Welt (Achtung, verrät den dreizehnten Akt):** The Post Office, zwei Gebiete ohne Finale, ab Rang 21. Namen, Texte und Zahlen stehen in `core/content_post.go`, die Regeln der Bosse in `core/mail.go`, gezeichnet in `mail.go`.

- **Haste:** Der erste Boss lehrt den Effekt. Die Leiste lädt damit 30 % schneller, denn mit 20 % waren alle Skills mit Haste viel zu schwach. Ältere Skills wachen dadurch auf (Turn Back, Storm Eye, Full Sail, Redline), keiner davon ist gemessen zu stark. Striche hinter der Figur zeigen Haste auch ohne Farbe.
- **Night Mail** wird mit jedem Zug schneller und bremst im fünften, der Kurve. Ein Treffer mit einem Zug, der Energie kostet, oder ein Unterbrechen wirft ihn dort von den Schienen. Die fünf Stücke Gleis zwischen den beiden zeigen, wie weit es bis zur Kurve ist. Gezählt werden Züge und keine Zeit.
- **The String** hat zwei Enden mit eigenen HP. Ein Treffer geht an das Ende, das gerade ausholt, und das Ende mit mehr HP wird schneller. Der helle, umrandete Balken ist das Ende, das man trifft.
- **Drei Antworten:** `Slide.Choices` stellt drei Dinge zur Wahl. Die Antworten auf `sender` und `closed` werden gespeichert, weil spätere Akte sie brauchen. Eine Welt ohne Finale mit `World.Ending` ist erst fertig, wenn diese Szene erzählt ist.
- **Gemessen:** Wer nur der Geschichte folgt, braucht 4 Läufe und wartet nie auf Rang 21. Durchschnittliche und gute Spieler gewinnen 60 von 60. Langsame gewinnen auf den leichten Wegen 59 und 60, auf den schweren 47 und 50, in den Nächten zwischen 28 und 60. Mit verbesserten Stücken gewinnen alle 60. Die Bosse dauern 15 bis 35 s.
- **Bilder:** Landschaften `art/scene_post.py` (braucht scipy), Karte `art/map_post.py`, Standbilder `art/story_post.py`, Symbole `art/skillicons_post.py`. **Ansehen:** `POST=<Teil> node art/shots/shoot.js dist/web /tmp/shots art/shots/post.js`.

**Die elfte Welt (Achtung, verrät den vierzehnten Akt und das Ende der zweiten Saga):** Yesterday, drei Gebiete und ein Finale, ab Rang 22. Namen, Texte und Zahlen stehen in `core/content_yesterday.go`, die Regeln in `core/yesterday.go`, gezeichnet in `yesterday.go`.

- **Zweimal zugestellt (`World.Twice`):** Ein Zug, der Energie kostet, landet nach 5 s noch einmal mit halber Stärke, auf beiden Seiten. Offene Post geht in den nächsten Kampf mit. Die Umschläge zwischen den beiden zeigen, was noch kommt, in zwei Reihen und mit einem Zeichen je Seite. Es gibt keinen neuen Effekt und keinen Edelstein, die Regel gilt nur hier.
- **Kinder:** Tau und Riva sind hier klein (`hero_child`, `partner_child`, `young` in `yesterday.go`), mit denselben Animationen wie sonst. Ab dem Ende der Welt sind sie es nicht mehr.
- **Night Mayor** gähnt, sobald ein Zug zum zweiten Mal bei ihm landet, und schläft nach dem dritten Mal kurz ein. Drei Monde zeigen, wie weit es ist.
- **Quarry Prince** baut 3,5 s vor jeder Welle einen Turm, der Skills abfängt. Der Basis-Angriff geht daran vorbei, also kann man den Turm stehen lassen. Die Welle nimmt alle Schilde und offene Post mit. Steht der Turm dann noch, schaut der Prinz ihm nach und tut 2,5 s nichts.
- **Tablecloth** legt sich über den Ring, und darunter warten alle Zustände und die ganze Post. Ein Zug, der Energie kostet, zieht es weg, ein perfekter lässt dabei alle Gläser stehen.
- **Postmaster Snail** wird nicht besiegt. Was zum zweiten Mal bei ihm landet, trocknet seine Spur. Bei einem Drittel der HP geht er in sein Haus, danach kann niemand mehr verlieren, und ein Knopf an der Stelle der Skills beendet den Kampf.
- **Gemessen:** Wer nur der Geschichte folgt, braucht 7 Läufe und wartet nie auf Rang 22. Durchschnittliche und gute Spieler gewinnen 60 von 60. Langsame gewinnen auf den leichten Wegen 58 bis 60, auf den schweren 51 bis 60, am Strand in den Nächten 39 und 40. Mit verbesserten Stücken gewinnen alle 60. Die Bosse dauern 15 bis 43 s. Dafür schlägt der Quarry Prince rund 10 % schwächer zu als geplant (`go test ./core -run TestYesterday$ -search -v`).
- **Bilder:** Landschaften `art/scene_yesterday.py`, Karte `art/map_yesterday.py`, Standbilder `art/story_yesterday.py`, Symbole `art/skillicons_yesterday.py`. **Ansehen:** `PART=<Teil> node art/shots/shoot.js dist/web /tmp/shots art/shots/yesterday.js`.

**Der fünfzehnte Akt (Achtung, verrät ihn):** The Quiet Shelf, ein Gebiet auf der Karte von Low Tide, ab Rang 23, eine `Sequel` zwischen der zweiten und der dritten Saga. Namen, Texte und Zahlen stehen in `core/content_shelf.go`, die Regeln in `core/pull.go`, gezeichnet in `shelf.go`.

- **Der Sog (`Area.Pulls`):** Alle 8 s zieht er durch den Ring. Wen er mitnimmt, der treibt 1 s und lädt so lange nichts. Den Gegner erwischt er immer. Die Helden halten sich 4 s lang aneinander fest, sobald ein Zug aus Handschuhen oder Rüstung landet. Das Kettenglied neben den HP zeigt, wie lange noch. Kurz vorher legt sich das Seegras hin (`scenery.low`).
- **Riva fehlt (`Profile.Astray`):** Bis zum vierten Kampf ist nur Tau zu sehen. Ihre beiden Knöpfe gehen trotzdem und heißen Somebody's Hand und Somebody's Shield. Wer zeichnet, wer an Bord ist, fragt `Profile.Together` statt `Duo`.
- **Mitten im Lauf (`Area.Midway`):** Eine Szene nach dem vierten Kampf, einmal. Danach ist es dort heller (`scenery.later`). Sie zählt auch, wenn der Lauf verloren geht.
- **The Undertow** zieht bei 66, 55 und 44 % HP je ein Kostüm an, das zuerst kaputtgehen muss. Der Balken aus Stoff über den HP zeigt, was es noch hält. Der Helm schluckt den ersten Treffer, der Bart heilt. Im letzten Drittel hat sie nichts mehr, und der Sog nimmt nur noch sie mit.
- **Dinge ansehen (`Slide.Looks`):** Ein Bild mit vier Knöpfen, jeder sagt eine Zeile. `Scene.Gives` schenkt einen Skill, der in keinem Pack liegt.
- **Gemessen:** Ein Lauf, niemand wartet auf Rang 23. Durchschnittliche und gute Spieler gewinnen 60 von 60. Langsame ohne verbesserte Stücke gewinnen 59, in den Nächten 57 und 39. Der Boss dauert 25 bis 47 s (`go test ./core -run TestShelf$ -search -v`).
- **Bilder:** Landschaften `art/scene_shelf.py`, Karte `map_low_1` aus `art/map_low.py`, Standbilder `art/story_shelf.py`, Symbole `art/skillicons_shelf.py`, Kette und Schild vom Bildrand `art/somebody.py`. **Ansehen:** `PART=<Teil> node art/shots/shoot.js dist/web /tmp/shots art/shots/shelf.js`.

**Der sechzehnte Akt (Achtung, verrät ihn):** Evenfield, eigene Welt und Anfang der dritten Saga, ab Rang 24, drei Gebiete und ein Finale. Namen, Texte und Zahlen stehen in `core/content_even.go`, die Regeln in `core/nod.go`, gezeichnet in `nod.go`.

- **Applaus (`World.Agrees`, `Applause`):** Wer denselben Skill mit Kosten noch einmal trifft, bekommt ein Nicken. Jedes macht den nächsten Einsatz dieses Skills um 15 % stärker, höchstens um 45 %. Beim vierten lädt der Gegner die Standing Ovation. Ein anderer Skill mit Kosten beendet den Applaus ohne Schaden. Freie Skills zählen nicht, und der Applaus gilt im nächsten Kampf weiter. Die Hände stehen über dem Gegner und auf dem Knopf des Skills.
- **The Topiary (`Hedge`)** dreht sich zwischen Pfau und Teekanne. Ein teurer Treffer beim Drehen oder zwei auf die Teekanne klemmen sie fest.
- **The Twins Next Door (`Sweater`)** haben zwei Balken. Der obere greift an, der untere zieht einen Ärmel über beide, der Schaden schluckt.
- **Madam Speaker (`Votes`)** wartet auf drei Nein. Ein perfekter Treffer, während ihr Antrag lädt, ist eins, zwei teure Treffer sind auch eins. Danach ist sie sprachlos und nimmt mehr Schaden.
- **The Nod (`Nodder`)** hat im letzten Drittel keine Antwort auf den Skill, der im Kampf am seltensten getroffen hat. Der beendet den Kampf sofort. Wer das nicht findet, gewinnt auch so.
- **Die Karte** ist grau, bis das Finale geschafft ist (`map_evenfield`, danach `map_evenfield_1`).
- **Gemessen:** Sieben Läufe. Durchschnittliche und gute Spieler gewinnen 60 von 60, langsame je nach Gebiet und Skills 44 bis 60. Die Bosse dauern 14 bis 50 s (`go test ./core -run TestEvenfield$ -search -v`).
- **Bilder:** Karte `art/map_even.py`, Symbole `art/skillicons_evenfield.py`. **Ansehen:** `PART=<Teil> node art/shots/shoot.js dist/web /tmp/shots art/shots/even.js`.

**Der siebzehnte Akt (Achtung, verrät ihn):** The Smooth Road, eine Straße, die spätere Akte fortsetzen, ab Rang 25, bisher ein Gebiet. Namen, Texte und Zahlen stehen in `core/content_queue.go`, die Regel des Bosses in `core/queue.go`, gezeichnet in `queue.go`. Das Set und das Gebiet heißen `pass`, weil `queue` schon eine Stadt in Case 400 ist. Die Skills heißen trotzdem `queue_*`.

- **Die Schlange (`Area.Counts`):** Über dem Kampf steht, wie viele noch vor einem sind („10th in line“ bis „1st in line“). Der Tunnel kommt nach dem dritten und dem sechsten Kampf näher (`scenery.nears`), der schwere Weg führt hinter die Zelte. `Forks.Lines` gibt jeder Gabelung ihre eigene Zeile.
- **The Doorman (`Manners`)** lässt den Vortritt: Vor dem Kampf und nach jedem Zug wartet er höchstens 2 s, bis ein Skill mit Kosten trifft, und schlägt dann 25 % härter zu, unter halbem Leben 50 %. Wer in der zweiten Hälfte seines großen Balkens trifft (gestreift), drängelt sich vor: Der Zug ist weg, und er nimmt 3 s lang 50 % mehr Schaden. Unter halbem Leben geht das bei jedem Zug, dauert aber nur 1,5 s. Der Grundangriff zählt für beides nicht.
- **Die Karte** und der Planet ändern sich, sobald das Gebiet geschafft ist (`map_smooth_1`). Die Welt hat noch kein Finale, zwei Orte sind mit `Spot.Soon` zu.
- **Gemessen (0.96.0):** Zwei Läufe. Ohne Schwierigkeit gewinnen alle, der Boss dauert 18 bis 27 s (`go test ./core -run TestQueue -search -v`). Auf Normal verlieren durchschnittliche Spieler jeden zwanzigsten Lauf und behalten 75 % Leben, gute verlieren nie (`-run Pace`).
- **Bilder:** Landschaft `art/scene_pass.py`, Karte `art/map_smooth.py`, Standbilder `art/story_passage.py`, Symbole `art/skillicons_queue.py`. **Ansehen:** `PART=<Teil> node art/shots/shoot.js dist/web /tmp/shots art/shots/queue.js`.

**Der achtzehnte Akt (Achtung, verrät ihn):** Sugarloaf, zwei Gebiete (`avenue`, `bakery`) und ein Duell (`baking`) auf derselben Karte, ab Rang 26, eine `Sequel`. Namen, Texte und Zahlen stehen in `core/content_sugar.go`, die Regeln in `core/sugar.go`, das Aussehen in `look_sugar.go`. Der erste Akt aus dem Baukasten in `docs/akte/`.

- **Komplimente (`Compliments`, in beiden Gebieten):** Alle 5 s lobt der Gegner die Helden: 20 % mehr Schaden, aber 15 % langsamer, oder 15 % schneller, aber 15 % weniger Schaden. Ein perfekter Skill oder zwei gedrückte weisen das Lob zurück und leeren den Balken des Gegners. Der Grundangriff zählt nicht.
- **The Portrait** malt die Helden alle 9 s für 4,5 s schön: Skills machen 30 % mehr, der Grundangriff halb so viel. Bei halbem Leben ist die Farbe alle.
- **The Seventh Layer** wird Schicht für Schicht gegessen, kein Treffer geht in die nächste hinein. Schicht 2 verstärkt große Züge beider, Schicht 4 schwächt sie, bis ein perfekter Skill mit Kosten den Stempel löst, Schicht 6 lobt, in der letzten ist er langsam.
- **Der Backwettbewerb (`BakingContest`)** kostet niemanden HP: Wer zuerst 24 Zutaten hat, beendet ihn, und gewonnen ist er immer. Besser backen ist eine eigene Challenge.
- **Gemessen:** Durchschnittliche Spieler gewinnen auf Leicht und Normal alle 60 Läufe, die Bosse dauern 24 bis 44 s (`python3 tools/act.py fair avenue bakery baking`).

**Der neunzehnte Akt (Achtung, verrät ihn):** The Gangway, ein Gebiet auf derselben Karte, ab Rang 27, eine `Sequel`, die mit ihrem Boss endet. Namen, Texte und Zahlen stehen in `core/content_moor.go`, die Regel in `core/moor.go`, das Aussehen in `look_moor.go`.

- **The Mooring Rope (`Rope`)** ist im Wechsel 6 s straff (alles 20 % schneller, aber schwächer) und 6 s schlaff (umgekehrt), für beide Seiten. Ein gedrückter Skill von Tau hält das linke Ende, einer von Riva das rechte. Sind beide gehalten, ruht es 3 s und nimmt 25 % mehr Schaden.
- **Der Himmel** zeigt, welches Schiff zieht (`scenery.fars`, `display.far`). Die Antwort auf die Frage nach dem Kissen liegt unter `pillow`, ein späterer Akt liest sie.
- **Gemessen:** Durchschnittliche Spieler gewinnen auf Leicht und Normal alle 60 Läufe, auf dem schweren Weg 56, der Boss dauert 24 s.

**Schlafen:** Gegner der zweiten Welt fallen nicht um, sie schlafen ein (Animation `nap`). Der Night Mayor schläft bei halben HP kurz ein, und ein Treffer mit genug Schaden weckt ihn (`NapHit`, `core/twist.go`).

**Fortschritt einer Welt (seit 0.41.0):** Ist das Finale geschafft, steht auf der Karte unter dem Namen der Welt, wie viel Prozent man hat (`Profile.Completion`). Daneben stehen Achievements und Skills einzeln, wie „3/6“. Die eine Hälfte der Prozente sind die gefundenen Skills der Welt, die andere ihre Achievements, jedes so weit, wie es gekommen ist. Die Challenges zählen dadurch über „Nothing Left“ mit. Es wird abgerundet, 100 % heißt also wirklich alles. Skills mit Effekten aus späteren Welten zählen nicht (`World.lore`), damit eine fertige Welt fertig bleibt.

**Freischalten:** Ein gewonnener Lauf gibt nur Gold und Erfahrung. Skills finden die Scouts: Jedes Gebiet hat einen Auftrag mit drei Schritten. Jeder Kampf gegen den Boss füllt einen, gewonnen oder verloren, ein angeheuerter Scout für Gold auch (Preis: das Zehnfache des Goldes je Gegner, etwas weniger als ein Lauf einbringt). Ein fertiger Auftrag bringt ein Booster-Pack mit zwei Skills des Gebiets, danach beginnt er von vorn. **Seit 0.94.0 bringt der erste Sieg über den Boss jedes Gebiets sofort ein Pack** (`Area.FirstTin`), nur das allererste Gebiet zeigt, wie der Auftrag Schritt für Schritt geht. Der Grund: Die Geschichte führt nur ein bis drei Mal durch ein Gebiet, deshalb fanden Spieler in acht der sechzehn Akte im Schnitt keinen einzigen neuen Skill (29 im ganzen Spiel, jetzt etwa 78, in jedem Akt mindestens zwei). Wer vor dem Boss verliert oder flieht, bekommt keinen Schritt. Seit 0.59.0 zählt auch der verlorene Kampf: Simulierte langsame Spieler finden dadurch in den ersten drei Akten 25 statt 17 Skills (mit Quests 21 statt 12) und spielen höchstens 10 statt 11 Läufe ohne Neues (mit Quests 6 statt 10). Für alle anderen ändert sich nichts. Außerdem liegt in jedem Pack Material (siehe „Edelsteine“), aber nie Gold. Neue Spieler und alte Spielstände besitzen Blade, Breather, Heavy Swing, Kick und Quick Jab. Poison kommt mit dem ersten Boss dazu, Blood erst mit Bleed.

**Booster-Packs (Vorgabe, seit 0.37.0):** Zwei Skills je Pack, beide einzeln aus einer Loottable gezogen (`core/scout.go`, Zahlen in `core/content.go`).

- **Loottable** (`packLots`): Angriff, Heilung und Unterstützung haben je 4 Lose, Elite 2, Skills, die jeder von Anfang an hat, 1. Was man noch nicht hat, zählt dreifach (`newFactor`). Auch derselbe Skill kann zweimal im Pack liegen.
- **Doppelte** werden beim Öffnen zu 4 bis 7 Scrap Parts. 10 Scrap Parts werden sofort zu 1 Schrott, der Rest bleibt gespeichert (`Profile.ScrapParts`).
- **Aussehen (seit 0.39.0):** Im Spiel heißt das Pack „Lunch tin“: Metall merkt sich, was es oft tut, ein Skill steckt in einer Niete, und die Scouts sammeln abgesprungene Nieten in ihrer Brotdose. „Rivet“ ist nur ein Wort für das Bild, die Skills heißen weiter Skills. Deckel und Aufkleber zeigen das Gebiet (`art/tin.py`, Sprüche der Scouts als `scoutLines` in `core/content.go`, jeder kommt einmal). Ein neues Gebiet braucht dort eine Zeile in `LIDS` und einen Aufkleber, sonst bekommt es einen schlichten Deckel.
- **Öffnen:** `core/tin.go` plant den Ablauf (Nieten drehen sich, fallen um, Doppelte zerspringen, Parts hüpfen in zehn Kerben), `tin.go` zeichnet ihn. Beschreibung und Knöpfe kommen erst, wenn alles liegt. Ein zweiter Druck springt ans Ende.
- **Seltene Skills** (`rareSkills`, ein großer Zug je Gebiet außer dem ersten) liegen in keinem Pack. Der Boss des Gebiets lässt sie fallen: beim ersten Sieg mit 10 %, mit jedem weiteren 10 % mehr, spätestens also beim zehnten (`Profile.Hunts`). Im Schnitt dauert das knapp vier Siege. Die Chance des nächsten Siegs steht vor dem Start oben rechts („Rare skill 30%“, `Profile.RareChance`), damit man die Jagd sieht. Fehlt ein Effekt dafür, zählen die Siege noch nicht.
- **Gemessen** (Simulation, nur gewonnene Läufe, ohne angeheuerte Scouts): Die Hälfte der Skills eines Gebiets hat man nach 4 bis 6 Siegen (vorher 3 bis 6), alle nach 12 bis 16 (vorher 6 bis 9). Schrott gibt es 1,1 statt 1,0 je Sieg. Der erste Akt dauert gleich lang, weil der Rang ihn bestimmt: ein durchschnittlicher Spieler braucht 17 Läufe und findet dabei gut 8 statt knapp 10 Skills.

**Die zwei Helden (seit 0.48.0; Achtung, verrät das Ende von Akt 1):** Tau und Riva stehen beide im Kampf. Es gibt keinen Knopf zum Wechseln, der Skill entscheidet.

- Waffe, Schmuck und Schuhe gehören Tau, Handschuhe und Rüstung Riva (`Piece.Hers`, `Fighter.Hers`). Der Basis-Angriff gehört beiden (Martins Idee, seit 0.91.0): Nach jeder ganzen Kombo ist der andere dran. Wer einen Skill benutzt, bleibt vorn und führt die Kombo zu Ende, auch nach einer Unterbrechung. Deshalb haben die Uhr und die Waffe keinen Kopf (`takeTurns`). Leben, Kraft, Ring und alle Zahlen sind gemeinsam und unverändert, deshalb gilt die Balance weiter.
- Bis zum ersten Sieg im Finale ist Tau allein und macht alle vier Züge (`Profile.Duo`). Danach nimmt Another die Maske ab (Szene `unmasking`), und vor dem nächsten Kampf erklärt ein Bild die Regel (Szene `partners`). Wer das Finale schon kannte, sieht beides beim nächsten Aufbruch einmal (`introductions`).
- `pair.go` zeigt es: Die beiden stehen schräg hintereinander: Wer am Zug ist, tritt nach vorn, der andere wartet dahinter, etwas höher im Bild und 90 % so groß (eigene Bilder, `behind` in `art/rig.py`, damit kein Pixel verzerrt wird). Sie tauschen im Bogen, und wer vorn steht, bleibt mindestens eine halbe Sekunde (`stays`), sonst flackert es bei schnellen Zügen. Wo der hintere steht, sagt `mateAt`. Köpfe auf der rechten unteren Ecke der Knöpfe (gezeichnet in `art/gear.py`) und an der Ausrüstung sagen, wem etwas gehört. Tau schießt bei den Zügen in `shots`, sonst kämpft er mit dem Dolch. Riva hebt den Schild bei allem, was den Gegner nicht trifft, sonst zerlegt sich ihr Unterarm in Kettenglieder und schlägt zu, oder sie streckt die Hand aus.
- **Begrüßung** (`core/shake.go`, `greet.go`): Vor jedem Lauf treffen sich zwei Fäuste, dann berührt jeder sein rotes Tuch. Das dauert 0,8 Sekunden, die Zeit des Kampfs steht still, und jeder Druck beendet es und zählt schon. Spricht vorher ein Gegner, schauen sie so lange ihn an (`Run.Greeting`). Nach dem Streit in Akt 3 schauen sie dabei weg. Ein späterer Akt ändert die Begrüßung in `Profile.shake`.
- **Gesten** (`core/gesture.go`): höchstens eine je Kampf, nur zu sehen, ohne Wirkung. Heilt Riva im letzten Moment, fasst Tau an sein Tuch. Fängt ein Schild einen großen Zug ab, atmet er auf. Gewinnt sein großer Zug, hebt sie den Daumen. War es knapp, setzen sich beide Rücken an Rücken.
- **Nachgereichte Szenen** (`core/late.go`): Bekommt ein Akt später eine Szene dazu, steht sie in `additions`. Wer den Akt schon kennt, sieht sie beim nächsten Start einmal, mit einer Zeile davor, die sagt, wann das war.
- **Szene nach dem Akt** (`core/content_after.go`, seit 0.81.0): Nach dem letzten Bild der meisten Akte kommt noch eines (seit 0.150.1 kein Muss mehr), das Tau und Riva nicht sehen und das eine Frage aufwirft. „Skip“ im Ende davor überspringt es nicht, ein Druck beendet es. Es steht mit `Last` in `additions`, deshalb bekommt es auch, wer den Akt schon kennt. Akt 15 hat dafür `secondShip`.

**Tag und Nacht (Martins Idee):** Ein Tag vergeht mit den Läufen, nicht mit der Uhr (`core/day.go`).

- Ein Tag hat drei Läufe (`TripsPerDay`), ein verlorener beendet ihn sofort. Abgebrochene zählen nicht. Dann essen die beiden an Bord, reden, schlafen, und am Morgen steht ein Korb auf dem Tisch. Das sind zwei Bilder, „Skip“ oder B überspringt beide. Mitten im Lauf wird es nie Abend, und nach einer Szene der Geschichte wartet er auf die nächste Heimkehr.
- **Vorräte am Morgen:** zufällig von 1 bis zur Hälfte dessen, was die Läufe des Tages gekostet haben, plus 1 (`Day.Spent`). So lohnt es sich nie, absichtlich zu verlieren.
- **Gemessen** (`TestPace`, Akte 1 bis 3): 11 bis 12 Nächte ohne Niederlagen, also etwa vier je Akt und eine alle zehn Minuten. Sie bringen gut 50 Vorräte im Wert von 1000 Gold, bei 9000 Gold, die am Ende übrig sind.
- **Gespräche:** `evenings` und `mornings` in `core/content.go`, in der Reihenfolge, in der sie kommen: erst die der Welt, dann allgemeine. Jede Zeile kommt einmal, bevor sich eine wiederholt. `When` sagt, wann sie passt. Eine neue Welt braucht `Table` (Bild der Küche mit den Kleidern dieser Welt, `art/story_home.py`) und `Blanket` (nach drei Niederlagen in Folge).
- **Tau und Riva erkennen (seit 0.145.0):** Nach zwei Akten konnte Martin beide nur am Aussehen beschreiben und übersprang die Abende. Darum sagt die Szene `lists` im zweiten Akt, wer sie sind, und fragt den Spieler, was Tau versprochen hat (`said_yes`); das Versprochene steht im dritten Akt im Schiff. Die Listen hängen als Andenken an der Wand. Ein Abend darf etwas zu tun haben (`Other`, `Reply`). In den ersten drei Welten rufen sich beide einmal je Lauf etwas zu (`core/chatter.go`, vierter Kampf).
- **Bordküche:** Alle Szenen in der Küche benutzen denselben Raum, `kitchen()` in `art/galley.py`, damit man ihn wiedererkennt. `hers=False` ist die Küche, bevor Riva an Bord wohnt: ohne Vorhang und Lappen. Was die beiden später mitbringen, steht nicht in den Standbildern, sondern auf einem eigenen Blatt (`THINGS`, `assets/galley.png`). Das Spiel hängt es auf, sobald die Szene dazu erzählt ist (`Souvenirs` in `core/galley.go`, Plätze in `galley.go`), und zwar in jedem Bild aus `galleyLight`. Ein neues Andenken braucht also nur ein Bild, einen Platz und eine Szene. Ein neues Küchenbild gehört in `galleyLight`.
- Auf Welten mit eigenem Himmel entscheidet die Uhr des Schiffs, wann Nacht ist. Auf der Karte zeigen Sonnen, wie viele Läufe der Tag noch hat. Die wechselnden Gegner in `core/night.go` haben damit nichts zu tun, im Handbuch heißen sie deshalb „Special trips“.
- Gezeichnet in `art/hero.py` und `art/partner.py` auf demselben Gerüst (`art/rig.py`). Neue Kleidung heißt: andere Farben in `MATS` und andere Teile in `dress`. Rot bleibt immer dabei. Tau trägt zwei Patronen im Haar. Vorgaben für Riva: Hand statt Kanonenarm, keine Brille, kein Scannen, keine Lichtfäden, keine lose Kette.
- Neue Kleidung kommt mit einer Szene der Geschichte (`outfits` in `core/content.go`) und ist eine eigene Figur, zum Beispiel `hero_dusk` aus `art/hero.py`. `scene.wear` zieht sie an, sobald ihre Bilder da sind.
- `art/shots/duo.js` geht es durch.
- **App-Icon** (`art/icon.py`, schreibt `web/icons/`): beide vor der Morgensonne, dahinter das rote Tuch. Es benutzt dieselben Figuren, nach einer neuen Kleidung also neu erzeugen. `icon-maskable.png` hat mehr Rand, weil Android daraus Kreise und andere Formen schneidet. Ansehen: `python3 art/icon.py <Bild>`.

**Ausrüstung und Einprägen (seit 0.16.0):** Skills kommen aus der Ausrüstung. Jedes Stück nimmt eine Art Skill auf und bringt eine kleine Eigenschaft mit, die immer wirkt und die der Schmied verstärkt. Im Kampf stehen von links Schuhe, Schmuck, Handschuhe und Rüstung (`places` in `core/buttons.go`), die Waffe ist die Uhr in der Mitte. In Spielständen steht der Skill der Schuhe an fünfter Stelle, damit alte weiter passen:

| Stück | Skills | Am Anfang | Eigenschaft |
|---|---|---|---|
| Waffe | Basis-Angriff | Old Dagger mit Blade | Gate 5 % größer |
| Handschuhe | Heilung | Work Gloves mit Breather | heilt 5 % mehr |
| Schmuck | Elite: freie Skills mit einem großen Zug | Plain Amulet mit Heavy Swing | 5 % mehr Schaden |
| Rüstung | alle anderen freien Skills | Dented Armor mit Guard | 5 % weniger Schaden erlitten |
| Schuhe (seit 0.86.0) | freie Skills ohne großen Zug, die Schaden machen | Old Shoes mit Kick | Skills 5 % früher bereit |

- Elite oder nicht ergibt sich aus den Daten: Ein Zug mit `big` macht einen freien Skill zu Elite (`Skill.Kind`). Neue Skills brauchen keine Angabe.
- Dadurch hat man immer genau einen Basis-Angriff, eine Heilung, einen großen Zug, einen kleinen Angriff und eine Unterstützung. Reine Schild- oder Heil-Loadouts gehen nicht mehr, die alte Regel „Heilung im freien Slot heilt halb“ ist weg.
- **Einprägen (im Spiel „Equip“):** Einen gefundenen Skill zum ersten Mal auszurüsten kostet 2 Schrott, bei Elite dazu 1 Splitter seines Gebiets. Das Stück merkt sich alle Skills, der Wechsel zurück kostet nichts. Das Wort „Imprint“ steht nirgends im Spiel, weil neue Spieler es nicht verstanden haben.
- „Equipment“ zeigt die fünf Stücke (`core/equipment.go`) und die Skills darin: „Change skill“ (`core/skilllist.go`). Edelsteine zeigt es nur an, eingesetzt und gewechselt werden sie beim Schmied: „Add gem“ (`core/gemlist.go`, Martins Wunsch). Beide Listen funktionieren gleich: Antippen beschreibt nur, der Button „Equip“ handelt und nennt den Preis.
- **Alte Spielstände:** Alle gefundenen Skills sind gratis eingeprägt. Passen zwei Skills in dasselbe Stück, bleibt der erste, die Lücke füllt Poison oder Kick. Fassungen benutzter Skills wandern in das Stück, für die anderen gibt es 3 Schrott zurück.
- Die Eigenschaften helfen vor allem langsamen Spielern (Jungle vorher 4, jetzt 20 von 60 Läufen in der Simulation).
- Geplant: Skills selbst herstellen (Stufe 2), neue Ausrüstung in den Booster-Packs (Stufe 3, zuerst ein Satz aus Cinder Works).

**Edelsteine (seit 0.34.0 erst ab dem zweiten Akt):** Im ersten Akt gibt es keinen, auch nicht an seinem Ende (Vorgabe, 0.34.1). Danach kommen sie einzeln und mit großem Abstand (`Gem.After` in `core/content.go`, leer heißt „noch nicht“). Vorher zeigt das Spiel keine Fassungen, Splitter braucht man nur für Elite-Skills. Jedes Stück kann einen Edelstein tragen. Der Stein wirkt, wenn man den Skill des Stücks benutzt: in der Waffe einfach und höchstens alle 4 s, in den anderen Stücken doppelt und höchstens alle 8 s. Ohne diese Pause gehörte jeder Stein in die Waffe.

| Stein | Gebiet | In der Waffe | Sonst |
|---|---|---|---|
| Amber | Green Meadow | 1 Energie | 2 Energie |
| Ruby | Cinder Works | 1 Burn | 2 Burn |
| Tiger's Eye | Jungle | 3 s Bleed | 6 s Bleed |
| Moonstone | Graveyard | 1 Schild | 2 Schild |
| Sapphire | Midnight Tower | 2 s Haste | 4 s Haste |
| Opal | Neon Alley | 1 Cracked | 2 Cracked |

- Jedes Booster-Pack enthält 3 Schrott (Scrap) und 1 Splitter (Shard) des Gebiets. Ein Stein kostet 2 Splitter, der erste Stein in einem Stück dazu 3 Schrott für die Fassung. „Equip“ erledigt alles in einem Schritt. Wechseln und Herausnehmen ist kostenlos, nichts geht verloren.
- Eine eigene Werkstatt gibt es nicht mehr: Sie sah aus wie die Ausrüstung und verlangte drei Schritte für einen Stein. Das Herstellen von Skills (Stufe 2) gehört in die Skill-Liste, zu den Skills mit „Not found“.
- Die Steine nutzen dieselben Wirkungen wie die Skills (`core/gem.go`).
- `go test ./core -run GemBalance -v` zeigt, wie viel ein Stein gegen stärkere Gegner hilft. Der Mondstein ist einer der stärksten und kommt deshalb aus einem späten Gebiet.

**Das Dorf (seit 0.29.0):** Highbough ist ein Ort ohne Kampf (`Spot.Market`, `core/village.go`, `core/quest.go`, gezeichnet in `village.go`). Der Weg dorthin öffnet mit dem ersten Sieg über den Boss von Green Meadow (`Spot.After`), wie der nach Millstead. Vorher zeigt die Karte dort ein Schloss, und „Village“ fehlt im Startmenü. Danach steht dort „New“, bis man einmal da war.

**Das Startmenü wächst mit:** Es zeigt nur, was man nutzen kann (`showTown` in `core/town.go`). Spielstände aus der Zeit davor haben kein `Profile.Paced` und behalten alles.

- **Händler (seit 0.44.0):** Vorräte und Schrott für je 20 Gold, Schrott kauft er für 10 zurück (`ScrapSale`). Splitter verkauft er erst, wenn ihr Edelstein freigeschaltet ist, für das Zehnfache des Goldes je Gegner in ihrem Gebiet, im ersten Akt also keine. Dort braucht man sie nur für Elite-Skills und findet sie in Brotdosen und bei Quests; fehlt einer, nennt der Button das Gebiet. Schrott zu verkaufen lohnt sich weder nach dem Kauf noch über angeheuerte Scouts (`TestSellingScrapIsNoGoldMine`). Skills verkauft er nicht, die bringen nur die Booster-Packs.
- **Quests:** Jeder Tag hat drei, alle im selben Gebiet (`core/daily.go`, Texte in `Quests`). Vorher lagen sie verstreut, und wer alle drei wollte, musste in drei Gebiete. Am Morgen sagt ein Satz, wo sie heute sind, das Brett sagt es auch, und auf der Karte steht dort ein Ausrufezeichen (`Profile.Wanted`).
  - **Welches Gebiet:** jeden zweiten Tag das, in dem die Geschichte weitergeht (`storyVenue`), dazwischen ein anderes derselben Welt, nie zweimal hintereinander dasselbe. Hat die Welt zu wenige oder wartet die Geschichte, kommt jedes offene Gebiet infrage. Duelle, erzählte Kämpfe und Gebiete mit friedlichen Gegnern haben keine.
  - **Welche Quests:** eine, die zum Gebiet gehört, wenn es eine gibt, und zwei, die überall passen (ohne `Task.Area`, das Gebiet steht in `Errand.Area`). Neue Gebiete haben also von selbst welche. Die drei kommen von verschiedenen Leuten und wollen Verschiedenes. Sie sind so groß, dass ein oft verspäteter Spieler nach ein bis zwei Läufen fertig ist.
  - **In der Nacht** geht nichts verloren: Was fertig ist, wartet auf den Spieler und gibt seinen Platz danach an eine Quest des neuen Tages. Was nur begonnen ist, zahlt am Morgen seinen Anteil (`Reward.part`), ohne Erfahrung und Favour. Mehr als drei neue am Tag gibt es nicht.
  - Niemand muss sie annehmen: Sie zählen im Kampf von selbst, auch in verlorenen Läufen. Ein Stern an Karte und Startmenü zeigt, dass eine Belohnung wartet. Schlüssel sind gespeichert, nie umbenennen. Begonnene Quests aus älteren Spielständen gelten bis zur nächsten Nacht weiter, auch die ohne Gebiet.
- **Geschichten (seit 0.30.0):** `Tales` in `core/content.go` sind Quests, die zusammengehören. Jede Person erzählt eine, Teil für Teil und nur einmal (`Profile.Told`). Ein Teil hängt immer unter den Quests des Tages und bleibt über Nacht, bis er fertig ist. Als Nächstes kommt am liebsten einer, der im Gebiet des Tages oder überall geht, sonst wer bisher am wenigsten erzählt hat. Hinter einem Buch steht, welcher Teil es ist („Part 2 of 6“). Am Ende eines Teils steht statt der Quest ein Dank (`Quest.Thanks`), bis man ihn wegdrückt, die Belohnung ist da schon gespeichert.
- **Gerede:** Was man beim Hereinkommen hört (`Spot.News`), richtet sich nach dem letzten Erfolg, zu dem dort jemand etwas zu sagen hat. Gibt es mehrere Sätze, wechseln sie mit jedem besiegten Gegner. `TestVillageTextsFit` prüft, ob alle Texte des Dorfs passen.
- **Schmied:** alles, was „Equipment“ kann, dazu „Improve“ und als einziger die Edelsteine. Passt irgendwo einer hinein und reicht das Material (`Profile.GemFits`), steht das auf seinem Schild, er beginnt mit diesem Stück, und ein goldenes Plus zeigt an der Ausrüstung jede solche Fassung. Jedes Stück lässt sich dreimal verbessern, seine Eigenschaft steigt von 5 auf 7, 9 und 11 %. Preise: 60, 120 und 200 Gold mit 3, 5 und 8 Schrott (`Improvements`). In der Simulation hilft das den langsamen Spielern (Siege in 40 Läufen ohne, mit einer und mit drei Verbesserungen aller Stücke: Jungle 11, 23, 32, Midnight Tower 16, 29, 37, Neon Alley 5, 7, 19). Durchschnittliche gewinnen auch ohne. Seit dem zehnten Akt geht es danach mit Stufen weiter (`core/tier.go`).
- **Wo man die Ausrüstung ändert:** am Schiff und beim Schmied, nicht mehr im Startmenü. Eine geöffnete Dose zeigt neue Skills nur und sagt, wo man sie freischaltet und anlegt.
- Ansehen: `art/shots/village.js`. Bild: `art/village.py`.

**Menüs:** Titelbild (`core/title.go`, `title.go`, jeder Druck führt weiter), Startbildschirm, dann die Karte, dann der letzte Halt vor dem Gebiet, dann der Kampf. Zurück ist immer oben links und auf B.

**Übergänge** (`passage.go`): Beim Abflug schrumpft die Karte zu ihrem Planeten, bei der Landung wächst sie aus ihm heraus. Vor einem Kampf zerschneidet ein Hieb mit einem einzelnen Blitz den Bildschirm. Alles andere blendet in 0,16 Sekunden über. Kein Übergang dauert eine halbe Sekunde, und der neue Bildschirm nimmt sofort Eingaben an. Bilder davon macht `art/shots/passages.js`.

- Jeder Bildschirm hat einen hellen Button für den üblichen nächsten Schritt. Alles, was Gold kostet, steht in Worten auf dem Button.
- **Die Karte** (`core/map.go`, `map.go`, Orte und Texte als `greenSpots` in `core/content.go`) ersetzt die Gebietsliste. Eine Karte zeigt auf einen Blick, wo man war und wohin es geht. Orte sind Gebiete, Städte (ein Bild mit einem Satz) und das Schiff.
  - Antippen oder Steuerkreuz wählt einen Ort nur aus, der Held läuft hin (0,45 s, man muss nicht warten), und die Leiste beschreibt ihn. Bei einem gesperrten Ort bleibt der Held stehen, die Leiste sagt, was ihn öffnet. Der helle Button handelt: „Go“, „Visit“, „View“. Wer den gewählten Ort noch einmal antippt oder A drückt, geht ebenfalls hin.
  - Der nächste Ort der Geschichte (`Profile.next`) ist markiert: das erste offene Gebiet, dessen Boss noch steht. Ändert er sich, ist er beim Öffnen schon gewählt. Neue Spieler brauchen deshalb nur den hellen Button.
  - Das Schild eines offenen Gebiets hängt neben dem Ort und lässt sich ebenfalls antippen (`Spot.Sign`). Daneben getippt zählt der nächste Ort.
  - **Haltepunkte** (`Spot.Stop`) liegen auf den Wegen, je Weg höchstens einer. „Look“ zeigt einen Satz und gibt einmal Gold oder Vorräte (gespeichert als `stops`). Sie sind freiwillig, und jeder erscheint erst mit dem Gebiet dahinter, damit neue Spieler nicht abgelenkt werden. Gesehene überspringt das Steuerkreuz. Bilder: `mapFinds`, ansehen mit `art/shots/stops.js`.
  - Das Steuerkreuz folgt dem Weg (`Map.neighbor`), sonst wählt es den nächsten Ort in der Richtung.
  - Gebiete öffnen sich nach Rang, das Dach nach Teilen, nicht nach der Reihenfolge am Weg. Damit der Held nie durch ein gesperrtes Gebiet läuft, gibt es zwei Nebenwege (`greenPaths`, gemalt über `PATHS` in `art/map.py`): von der Wiese zum Dorf und von den Cinder Works zum Midnight Tower. Er nimmt den kürzesten offenen Weg (`Map.route`). Gesperrte sagen, was fehlt.
  - Ein neuer Ort braucht 76 x 76 Pixel ohne Überlappung, das prüft `TestButtonsAreLargeEnough`. `Way` sind Biegungen des Wegs. Der Name der Welt oben, L und R führen zur Sternenkarte, sobald das Schiff fliegen kann (`Profile.Flies`).
  - Ansehen: `art/shots/map.js`.
- **Die Sternenkarte (seit 0.60.0)** (`core/chart.go`, `chart.go`, Orte als `Regions` in `core/content.go`, Bilder `art/chart.py`) zeigt alle Welten als kleine Planeten. Sie öffnet sich nach dem ersten Finale über „Fly“ am Schiff oder den Namen der Welt.
  - Bedient wird sie wie die Karte: Auswählen schickt das Schiff hin und beschreibt die Welt, „Land“ handelt. Geht die Geschichte woanders weiter, fliegt das Schiff beim Öffnen schon dorthin. Der erste Flug erzählt wie bisher `World.Arrival`. X öffnet die Ausrüstung.
  - Eine Seite (`Region`) ist eine Saga, L und R blättern. So bleibt die Karte auch bei über hundert Akten übersichtlich, denn eine Seite fasst höchstens etwa zehn Landeplätze. Die Seite der Saga danach darf schon dunkel zu sehen sein.
  - Vier Zustände (`Profile.Site`): dunkel mit Schloss und „???“ (unbekannt), dunkel mit Schloss und Namen (das Finale davor ist geschafft, der Rang fehlt), farbig mit Pfeil (man kann hin), farbig (man war dort). Punkte unter dem Namen sind die Bosse. Die Leiste nennt Rang und Bedingung.
  - **Keine Spoiler:** Ein unbekannter Planet hat nur die dunkle Kugel aus `Planet.Veil`, nie seinen Umriss. Kehrt die Geschichte auf einen Planeten zurück, erscheint dieser zweite Landeplatz erst, wenn sein Name bekannt ist (`Profile.sites`).
  - Eine neue Welt braucht einen `Site` mit ihrer ID, `TestEveryWorldIsOnTheChart` meldet fehlende. Ein neuer Planet braucht `Planet.Key` und eine Funktion in `PLANETS` (`art/chart.py`): Boden malen, dann die Dinge der Weltkarte mit `put` rundherum stellen, sie drehen sich von selbst mit. Danach `python3 art/chart.py && gofmt -w chartart.go`.
  - Ansehen: `art/shots/chart.js`.
- **Kurze Wege (seit 0.87.0):** Die Ausrüstung liegt im Hauptmenü, auf jeder Karte und auf der Sternenkarte (X) und auf dem letzten Halt vor dem Gebiet (L, mit den Bildern der fünf Skills). Zurück führt immer dorthin, wo man war. Vorher waren es von der Karte drei und vom letzten Halt vier Schritte, jetzt überall einer.
  - Ein zweiter Druck auf dasselbe Stück öffnet seine Skills, ein zweiter auf denselben Skill rüstet ihn aus, wenn das nichts kostet. Kostet es etwas, handelt nur der Button mit dem Preis. Beim Schmied führt der zweite Druck nicht weiter, dort geht es ums Verbessern.
  - Einen freien Skill vor einem Lauf zu tauschen und zu starten, braucht auf dem Handy 8 statt 14 Mal Tippen.
- **„New“ an der Ausrüstung (seit 0.89.0):** steht im Hauptmenü, auf der Karte, vor dem Lauf und am Stück, sobald man einen gefundenen Skill freischalten kann. Es geht weg, wenn man ihn in der Liste angesehen hat (`Profile.Looked`).
- **Zeichen für die Kosten (`cost.go`):** Kristall für Energie (grün mit Plus, wenn der Skill welche gibt), Uhr für die Ladezeit, Pfeil im Kreis für die Abklingzeit, Zeiten in Sekunden. Eine Uhr mit 0 heißt: wirkt sofort. Bei Angriffen mit mehreren Stufen zählen alle zusammen. Die Info-Seite schreibt die Zeichen in Worten aus. Auf einem Gebiet der Karte, in dem jemand wohnt, gehört X weiter diesem Bewohner.
- Vorräte kauft man dort, wo sie fehlen: auf dem letzten Halt vor dem Gebiet, neben Start. Fehlen welche, ist der Kauf schon ausgewählt.
- „Continue“ im geöffneten Booster-Pack führt dorthin zurück, wo man vorher war.
- Jeder Druck bekommt eine Antwort: Ein Hinweis oben sagt, was passiert ist oder was fehlt, in einem kurzen Satz ohne angehängte Erklärung (Vorgabe). Material und Gold kosten nur Buttons, auf denen der Preis steht.
- Nach einem Lauf, gewonnen oder verloren, kommt man zu diesem Gebiet zurück. Die Karte kommt nach dem ersten Sieg über einen Boss und immer dann, wenn die Geschichte jetzt woanders weitergeht (`Game.onward`).
- Das Ergebnis zeigt den Rang mit seinem Fortschritt und was ein neuer Rang öffnet (`Profile.risen`). Sind alle offenen Bosse besiegt, sagt die Karte, welcher Rang weiterhilft (`Profile.Waits`).
- „Buy“ vor einem Gebiet kauft auf einmal so viele Vorräte, wie fehlen. Reicht das Gold nicht, nennt Start das kostenlose Gebiet.
- **Info über einen Skill** (`core/info.go`, `info.go`, Texte in `statusTexts` und `termTexts`): Das i neben dem Namen oder Y öffnet eine Seite mit Ladezeit, Kosten, Text und einer Tabelle aller Begriffe, die der Skill benutzt. Sie entsteht aus den Daten des Skills, die Zahlen kommen aus `statusRules`. So bleibt sie richtig, wenn sich Werte ändern. Effekte, die der Spieler noch nicht kennt, fehlen dort wie im Skill-Text. In der Ausrüstung liegt das i auf dem Bild des Skills, weil L, X, Y, R dort die vier Stücke sind. Ansehen: `art/shots/info.js`.
- **Tasten (RG 35):** Steuerkreuz wählt den nächsten Button in dieser Richtung, A bestätigt, B geht zurück, L und R blättern, X und Y lösen den Button aus, auf dem sie stehen. Im Kampf und bei der Ausrüstung sind L, X, Y, R die Plätze der vier Skills zum Drücken. Die Tasten stehen auf den Buttons, sobald jemand Tasten benutzt, auf dem Handheld von Anfang an. `core/buttons.go`, `hud.go`. Nur im Bau für das RG 35 (Tag `rg35`) sind es gemalte Knöpfe: A rot, B gelb, X blau, Y grün, L1, R1 und Start grau (`keys_rg35.go`, `art/keys.py`).
- `node art/shots/shoot.js dist/web /tmp/shots art/shots/menus.js` geht alle Menüs durch, erst mit Tippen, dann mit Tasten.

### Balance

- **Normal ist für echte Spieler gemacht (seit 0.105.0, Wunsch von Martin):** Die bisherigen simulierten Spieler nutzen jeden Skill sofort und richtig und gewannen deshalb fast immer. `casual` in `core/balance_test.go` ist oft spät, pariert jeden vierten großen Zug und drückt in mehr als der Hälfte der Fälle irgendetwas, das bereit ist. Mit zufälligen Skills gewann er in der dritten Welt nur etwa jeden dritten Lauf und nie einen Boss Rush.
  - Heil-Skills des Spielers haben noch 60 % ihrer Abklingzeit (`healRests`, Breather 16 statt 26 Sekunden). Ein Kampf dauert 6 bis 7 Sekunden, vorher half ein Heil-Skill in jedem vierten.
  - Parieren heilt 8 HP (`parryHeals`). So hat jeder Build eine Verteidigung, auch einer ohne Schild.
  - Auf Normal machen große Züge 230 statt 270 % mehr Schaden, alle Treffer bis zu 16 statt 22 %, im Finale 60 statt 70.
  - **Wieder schwerer (Vorgabe von Martin, 1.1.2027):** `casual` gewann auf Normal mit den ersten Skills jeden Lauf und behielt 80 % HP. Die neuen Regeln für Effekte machen die Helden außerdem stärker. Jetzt machen große Züge auf Normal 280 und auf Easy 120 % mehr Schaden, alle Treffer bis zu 50 und 30 %, im Finale 70 und 40. Der erste Finalkampf zählt wie ein gewöhnliches Gebiet. Durch die Hintertür (`behindWeight`) gilt davon nur 80 %, weil der Boss dort zuerst kommt und danach kein Aufstieg heilt. In den Modi (`ventureWeight`, `venturePower`) sind große Züge mit 75 % davon schwer, und die übrigen Treffer bekommen 30 % des Aufschlags: Dort folgt Gegner auf Gegner, und mit den vollen Zahlen gewann `casual` im Boss Rush der ersten Welt fast nie. Gemessen mit `TestPace` auf Normal: Wer als `casual` anlegt und verbessert, was er findet, behält in den ersten drei Welten 64, 74 und 59 % HP statt 72, 85 und 72 %. Ohne Edelsteine und Schmied gewinnt er mit zufälligen Skills etwa jeden zweiten Lauf.
  - Die erste Parade wird geübt (`Run.drill`): Der Kampf steht still, sobald man zum ersten Mal parieren könnte, und wartet auf den Druck. Danach steht dort, was eine Parade von einer Unterbrechung trennt. Auch alte Spielstände bekommen das einmal, denn Martin kam bis Akt 3, ohne je zu parieren.
  - Nach einem verlorenen Lauf sagt das Spiel im nächsten noch einmal, wie man pariert.
  - Gemessen, `casual` auf Normal mit zufälligen Skills, vorher und nachher: Neon Alley 33 und 84 %, Mosswood 38 und 86 %, Broken Quarry 29 und 80 %, Silent Lake 30 und 90 %, Thunder Mast 38 und 78 %. `go test ./core -run NormalIsFair -search -v` misst alle Gebiete.
  - Wer nur drückt, was bereit ist, und nie pariert, kommt jetzt auf Normal weiter als vorher, scheitert aber noch in Neon Alley (17 % der Läufe) und gewinnt im Graveyard nur 60 %.
  - Herausforderungen: siehe „Challenges“, die Tests dazu rechnen auf Normal.
- **Easy und Normal** (`core/difficulty.go`, Zahlen in `strengths` in `core/content.go`, Anzeige in `parry.go`): Ein neues Spiel fragt zuerst danach, ein alter Spielstand einmal hinter dem Titel, in den Optionen lässt es sich jederzeit ändern. Gegner, Skills und Lohn sind gleich.
  - Große Züge der Gegner sind schwer: auf Easy 120 % mehr Schaden (im ersten Gebiet 80 %), auf Normal 280 % (190 %). Wer einen Zug perfekt beendet, während so einer lädt, pariert ihn, dann bleibt die Hälfte des einfachen Schadens (`parriedShare`). Das Gate leuchtet solange golden, danach steht „Parried“ statt „Perfect“, und das Bild des Zugs schrumpft.
  - **Tipp nach einer Niederlage** (`core/tip.go`, Texte in `core/content_tip.go`, gezeichnet in `tip.go`): Nach einem verlorenen Lauf, Boss Rush, Überfall, Kampf in einem Modus oder Streifzug steht dort, was an der Ausrüstung noch fehlt und wo es das gibt: ein neuer Skill, ein Edelstein, der Schmied, die leere Form. Genannt wird nur, was freigeschaltet und bezahlbar ist. Geht gerade nichts, steht dort, wie viel Gold bis zur nächsten Verbesserung fehlt, und ist alles getan, bleibt der Tipp weg. Jede Niederlage bringt den nächsten. Nach drei verlorenen Läufen hintereinander auf Normal steht an derselben Stelle der Hinweis auf Easy.
  - Dazu schlagen alle Gegner härter zu: auf Easy bis zu 30 %, auf Normal bis zu 50 %, in Schritten von Gebiet zu Gebiet. Mehr Leben hat niemand.
  - **Seit 0.94.0 halten die Gegner mit der Ausrüstung mit** (`later`, `laterAfter`): Ab dem elften Gebiet schlagen sie mit jedem weiteren auf Normal 2 und auf Easy 1 Prozentpunkt härter zu. Vorher wurde Normal immer leichter: Wer neue Skills, Edelsteine und Stufen nutzte, behielt im letzten Drittel über 90 % Leben und verlor nie. Jetzt behalten gute Spieler durchgehend 75 bis 90 %, durchschnittliche 50 bis 80 %, und diese verlieren etwa jeden vierzigsten Lauf. Wer nur die ersten Skills behält, hat es dort auf Normal schwer, das ist Absicht.
  - **Finale dürfen Kraft kosten (seit 0.98.0, `strength.finale`):** Ein Finale ist nur ein Kampf, und man kommt frisch. Gemessen war der Höhepunkt jedes Akts deshalb leichter als die Bosse davor: Durchschnittliche Spieler hatten auf Normal danach noch 80 bis 95 % HP. Gegner im Finale schlagen auf Normal 70 und auf Easy 40 Prozentpunkte härter, im allerersten nicht (seit 0.157.0). Danach bleiben auf Normal meist 70 bis 85 %, und etwa jeder zehnte Versuch geht verloren (acht Siege je Finale gemessen). Ein neuer Versuch kostet nur diesen einen Kampf. Auf Easy verlieren auch langsame Spieler kein Finale, solange sie anlegen, was sie finden.
  - **Mainframe schlägt seit 0.98.0 etwas schwächer zu (33 statt 36):** Auf Normal gingen dort 5 von 13 gemessenen Läufen eines durchschnittlichen Spielers verloren, jetzt 1 von 9. Ebenso Raised Hand (27 statt 31) und Empty Shell (31 statt 35): An gewöhnlichen Gegnern sollen nicht mehr Läufe enden als am Boss.
  - Wer auf Normal dreimal hintereinander verliert, liest einmal, dass es in den Optionen Easy gibt (`Game.consoles`).
  - Gemessen mit den ersten Skills: Wer nur den Basis-Angriff laufen lässt und drückt, was bereit ist, gewinnt auf Easy fast überall. Auf Normal gewinnt so ab dem dritten Gebiet des ersten Akts kaum noch jemand, in späteren Akten sind es etwa zwei von drei Läufen, weil deren Gegner für andere Skills gemacht sind. Wer gar nichts drückt, gewinnt nirgends. Durchschnittliche Spieler, die gut jeden zweiten schweren Zug parieren, gewinnen auf Normal fast immer. Ohne die Regel, dass jeder Button den Basis-Angriff beenden kann, gewannen sie in der Neon Alley auf Normal nur 9 von 24 Läufen.
  - `go test ./core -run Difficulties -search -v` misst alle Gebiete auf beiden Stufen. Die anderen Simulationen rechnen ohne Schwierigkeit.
  - Hard kommt später als Freischaltung.

- **Rang als Bedingung für jeden Akt (seit 0.57.0, Vorgabe):** Zum Finale davor kommt für jede weitere Welt ein Rang dazu (`World.Rank`): Welt 2 Rang 6, Welt 3 Rang 8, danach empfohlen 11 und 13. Er wird am Schiff geprüft, beim ersten Flug (`Profile.MayFly`), nie mitten in einem Akt. Wer einmal dort war, darf immer wieder hin.
  - Erfahrung bringen gewonnene Läufe (im Schnitt rund 90), Quests am Brett 30 (`questXP`) und Quests, die ein Gebiet öffnen, 60 (`hostXP`). Die Truhe im Free Roam bringt 250 (`chestXP`).
  - Ab Rang 5 kostet jeder Rang gleich viel (300, `rankXPLater`). Vorher stieg der Preis bis 1050, also auf über elf Läufe, und mit vielen Akten wäre der Rang eine Mauer geworden. Der erste Akt behält seine Kurve, wird aber durch Quests bis zu drei Läufe kürzer. Seit 0.97.0 kostet auch dort kein Rang mehr als 300: Rang 5 kostete vorher 440, und das waren bis zu fünf Läufe hintereinander im selben Gebiet.
  - **Kein Warten nach einem Finale (seit 0.97.0):** Fehlt der nächsten Welt beim ersten Sieg im Finale noch ein Rang, bringt der Sieg 300 Erfahrung mehr (`finaleXP`). Direkt nach dem Höhepunkt eines Akts soll es weitergehen und nicht noch zweimal in ein altes Gebiet. Fehlt kein Rang, gibt es nichts dazu, sonst würden die Ränge späterer Akte wertlos.
  - **Nach dem Lauf geht es dort weiter, wo die Story ist (seit 0.97.0, `Game.onward`):** Wartet jemand mit Dank, reicht jetzt der Rang oder ist etwas Neues offen, führt der Lauf zur Karte. Vorher stand man wieder vor demselben Gebiet, „Start“ war gewählt, und nichts sagte, dass man fertig ist.
  - Quests, die ein Gebiet öffnen, verlangen im zweiten und dritten Akt nicht mehr überall drei Läufe (0.97.0): `laughter` 24, `nets` 20, `ferry` 24 Gegner. Die erste Quest am Brett ist mit dem ersten Lauf fertig (8 Gegner statt 10).
  - `core/walk_test.go` spielt die ganze Story vom Titel bis zum letzten Ende mit einem Spieler, der auf jedem Bildschirm nur A drückt und auf der Karte dem Pfeil folgt. Er scheitert, wenn ein Bildschirm festhält, die Karte nichts zeigt oder ein fertiges Gebiet noch einmal angeboten wird. Neue Akte sind von selbst dabei.
  - Gemessen (`go test ./core -run Pace -search -v`, spielt jetzt alle Akte, je 40 Spieler): Vor Welt 2 fehlen durchschnittlichen Spielern 2 Läufe, mit Quests 1, langsamen 5 oder 3 (höchstens 10). Vor Welt 3 fehlt durchschnittlichen nichts, langsamen im Schnitt weniger als ein Lauf (höchstens 3). Am Ende von Welt 3 haben sie Rang 12 oder 10.
  - Alte Spielstände werden einmal auf den Rang gehoben, den ihre offenen Welten brauchen (`catchUp`), damit sich nichts schließt.
- Seit 0.43.1 kommt jeder Rang einen Lauf früher (Vorgabe): Rang 2 kostet 65 statt 150 Erfahrung, jeder weitere wie bisher 125 mehr. Durchschnittliche Spieler brauchen für den ersten Akt 14 statt 18 Läufe und kämpfen 18 statt 23 Minuten, langsame 21 statt 25 Läufe und 40 statt 48 Minuten. Skills finden sie bis dahin gut 6 statt gut 8. Alte Spielstände steigen beim Laden auf, wenn ihre Erfahrung schon reicht.
- Seit 0.43.0 ist die Kurve glatter. Siege mit den ersten Skills in 60 Läufen, langsame Spieler: 60, 53, 48, 46, 27, 22 (vorher 60, 59, 37, 30, 27, 22). Durchschnittliche gewinnen weiter überall. Der ganze Akt dauert für sie wie vorher 18 Läufe, für langsame 25 statt 38, und davon gehen 5 statt 17 verloren (`go test ./core -run Pace -search -v`).
- Solange man Burn nicht kennt, schlagen die Gegner der Cinder Works 30 % härter zu (`Area.Cold`), weil ihre Skills ohne Burn schwach sind.
- Seit 0.38.0 sind fast alle Skills stärker und die Gegner haben rund ein Viertel mehr Leben, damit ein Kampf so lange dauert wie vorher (im Schnitt 7 bis 8 s). Die Gegner schlagen ab dem Jungle etwas schwächer zu, weil auch ihre Skills stärker wurden. Mit den ersten Skills gewinnen durchschnittliche Spieler überall 60 von 60 Läufen, langsame 60, 59, 37, 30, 27 und 22.
- Seit 0.34.0 rechnen die Simulationen mit den Effekten, die man an der Stelle kennt. Cinder Works ist ohne Burn das leichteste Gebiet und wird mit Burn deutlich schwerer. Graveyard, Midnight Tower und Neon Alley schlagen dafür rund 10 bis 15 % schwächer zu.

- Mit den Folgeeffekten (0.33.0) wurden alle Gebiete neu gemessen: durchschnittliche Spieler gewinnen überall 60 von 60 Läufen, Kämpfe dauern im Schnitt 9 bis 10,5 s (vorher 9 bis 10 s). Zahlen in diesem Dokument zu Schmied, Ausrüstung und Finale stammen von davor.
- **Alle Builds messen (seit 0.65.0):** `go test ./core -run Builds -search -v -builds 1300 -in neon -bot 1` spielt ein Gebiet mit zufälligen Builds aus allen Skills, die man bis dahin finden kann, gegen so starke Gegner, dass etwa die Hälfte verliert. Es zeigt je Skill, wie viele Prozentpunkte er bringt, was Links mit Partner wert sind, und die besten Builds.
  - Gemessen: Schild und Unterbrechung sind im Rüstungsplatz für durchschnittliche Spieler rund 20 bis 40 Punkte besser als reiner Schaden. Schadens-Skills sind dafür bis zu 25 % schneller, und mit einem Partner für ihren Link holen die meisten auf (Glitch −31 allein, −7 bis +25 mit Cracked). Pact und Flash bleiben riskante Skills.
  - Der langsame Bot benutzt Unterbrechungen fast nie, deshalb sehen sie bei ihm zu schwach aus.
  - Siege mit den ersten Skills von 60, langsame Spieler: Akt 1 60, 59, 59, 60, 49, 37, Akt 2 53, 50, 53, Akt 3 60, 53, 54, 35 (Thunder Mast vorher 23). Durchschnittliche gewinnen überall.
- `go test ./core -run Pace -search -v` spielt den ganzen Akt mit 40 simulierten Spielern: Läufe, Kampfzeit und wie viele Läufe hintereinander nichts Neues bringen.
- `go test ./core -run Balance -v` spielt jedes Gebiet mit simulierten Spielern: Siege, Kampfdauer, Bosszeit.
- `go test ./core -run Turtles -v` vergleicht Loadouts, die sich schützen, mit angreifenden.
- `go test ./core -run Loadouts -search -v` probiert viele Loadouts und zeigt starke und schwache Skills.
- Burn wird in Hundertsteln gezählt (`owed` in `core/status.go`). Vorher rundete das Spiel jeden Tick, und Burn von Gegnern unter 50 % Schaden tat nichts. Dafür schlagen die Gegner der Cinder Works rund 20 % schwächer zu: Langsame Spieler gewinnen dort weiter gut 90 %.
- Bosse haben das 3,2-Fache ihres Lebens, weil der Held bis dahin mehrere Level gewonnen hat. So dauern sie 20 bis 40 s.
- Abweichungen vom Skill-Entwurf stehen als `TUNE` in `art/skilldata.py`.
- Schilde laufen meist ab, bevor sie verbraucht sind. An ihnen dreht man deshalb über die Abklingzeit, nicht über die Punkte.

## Grafik und Interface (umgesetzt in 0.5.0)

2.5D: Pixel-Figuren in einem Diorama mit Tiefe, Licht und Partikeln, ohne Shader. Die Szene zeigt, was sie zeigen kann; Balken gibt es keine mehr.

| Bedeutung | Anzeige |
|---|---|
| Leben | Zehn Blumen je Kämpfer und eine Zahl, bei den Gegnern der Cinder Works Flammen, im Jungle Hibiskus, auf dem Graveyard kalte Kerzen, die herunterbrennen, im Midnight Tower Zahnräder, in der Neon Alley Blüten aus Leuchtröhren. Vergiftete sind grün |
| Basis-Angriff | Uhr zwischen den Daumen (`clock.go`): rundes Bild, darum der Ring, der sich füllt, außen 15 Striche für die Kraft und die Zahl im Kristall. Grau, solange ein Skill lädt. Am goldenen Ende leuchtet sie: Antippen oder A schließt den laufenden Zug früh ab und pariert. Zu früh gedrückt läuft der Zug normal weiter, aber die Uhr nimmt für ihn keinen zweiten Versuch an, sonst machte Dauerdrücken jeden Zug perfekt |
| Balken des Helden | Ring um den Gegner, nur solange ein Skill lädt oder ein perfektes Ende parieren würde. Am Ende das Gate (Early Finish), zwei Punkte geben den Takt vor |
| Button | Bild der nächsten Stufe. Dunkel mit leerem Kristall = zu wenig Kraft, dunkel mit Zahl = Abklingzeit, leuchtend = großer Zug bereit oder hilft gerade gegen einen |
| Combo | Kleine Kästchen unter dem Bild, darunter läuft die Restzeit ab |
| Folgeeffekt | Kleines Bild des letzten Skills unten links auf jedem Button, der ihn jetzt einlösen würde. Danach steht unter dem Namen des Zugs „+ Blood“. Beim Gegner hängt das Bild über seiner Schulter |
| Dauerwirkung | Stern unter dem Bild auf dem Button und kleines Bild des Skills außen neben der Figur, daneben die Sekunden, die noch bleiben. Beim Einschalten steht „For 20 seconds“ unter dem Namen des Zugs |
| Wucht eines Treffers | Stillstand, Rückstoß, Beben, Licht und Tonhöhe wachsen mit dem Schaden (`weightOf` in `scene.go`) |
| Kraft | Kristall mit Zahl |
| Zustände | Bis zu fünf Zeichen mit Zahl außen neben der Figur. Doubles, Helfer, Schild, Veil, Rage und Flammen sieht man auch an der Figur |
| Zug des Gegners | Bild über seiner Schulter. Ein großer Zug fliegt mit Namen auf den Helden zu, es wird dunkel |
| Wirkung | Name des Zugs, Zahl in der Farbe der Ursache, sonst ein Wort: Miss, Blocked, Interrupted, Immune |
| Weg zum Boss | Punkte zwischen den Kämpfen und die Tageszeit |

- Licht und Funken haben die Farbe des Sets. Nichts hängt nur an der Farbe.
- Namen der Züge stehen nur auf Rang 1.
- **Handbuch** („Guide“ im Hauptmenü, `core/guide.go`, `guide.go`): sechs Kapitel. Fights und Travel erklären die Regeln, Einträge zu Dose, Schrott, Händler, Quests und Schmied kommen erst dazu, wenn man sie braucht (`Profile.sofar`). Gebiete, ihre Gegner, Skills und Effekte stehen erst darin, wenn das Gebiet offen ist. Effects, Skills, Foes und Areas füllen sich beim Spielen. Verdecktes heißt „???“ und sagt nur, wie man es aufdeckt, ein Gegner ist bis zur ersten Begegnung ein Schatten (`Profile.Met`). Das Finale, spätere Welten und Edelsteine stehen erst darin, wenn es so weit ist.
- Aufgeben: Pfeil oben links, die Rückfrage kommt oben in der Mitte.
- Pause: Button oben rechts, auf dem RG 35 Start, auf der Tastatur P. Kampf und Szene stehen still, bis man weitermacht (`Run.Paused`). Start und B führen zurück in den Kampf, „Give up“ beendet den Lauf ohne weitere Rückfrage.
- „Points“ werden weiter gespeichert, aber erst wieder gezeigt, wenn man sie ausgeben kann.

Offen:

- Alle sechs Gebiete haben eigene Landschaft und Gegner: Green Meadow, Cinder Works, Jungle (Wasserfall, Augen im Dunkeln; Ape, Spider, Troll, Mantis), Graveyard (Vollmond, Nebel, Kapelle ohne Dach; Zombie, Ghoul, Phantom, Lich), Midnight Tower (Uhrenkammer hinter dem großen Zifferblatt; Windup, Cuckoo Bird, Polisher, The Timekeeper) und Neon Alley (Regen, Leuchtreklamen, die sich in Pfützen spiegeln; Scrapcat, Doorman, Patchwork, Mainframe). Nur die Trainingspuppe leiht sich noch den Hopper.
- Im Jungle bewegen sich auch Dinge in den Ebenen: Wasserfall und Augen im Dunkeln (`fall` und `eyes` in `world.go`, gezeichnet in `wildlife.go`).
- **Karte** (`art/map.py`, `map.go`): Erst stehen die Orte fest, darum herum wird gemalt. Jeder Ort hat ein Wahrzeichen und braucht keine Legende. Zwei Arten von Schildern, verschieden in Farbe und Form: orange und eckig mit gekreuzten Schwertern, wo gekämpft wird, blau und rund (Haus oder Schiff), wo es ruhig ist (`Spot.Quiet`). Haltepunkte sind helle Rauten. Gebiete haben drei Zustände: dunkel mit Schloss (gesperrt), Schwerter (offen), dazu ein Haken (geschafft). Dasselbe Schild steht unten in der Leiste vor dem Namen. Der Pfeil zeigt, wo die Geschichte weitergeht, der helle Sandweg (`openRoad`), wie weit man kommt, dahinter ist er dunkel, und der Held ist der Cursor. Die Karten der ersten drei Welten sind gekippt (`art/map_tilt.py`, eine `view_of` je Welt): Was weiter weg ist, ist kleiner und wird neu gezeichnet statt verkleinert. Ihre Orte in `core/content.go` sind durch dieselbe Kamera gerechnet (`shown`). Häuser, Bäume und Berge darauf stehen in `art/map_things.py`, im Stil der freien Karte: zwei sichtbare Wände, Dächer, eine tiefe Sonne rechts, deren Schatten auch auf die Nachbarn fallen. `map_<name>_feet.png` sagt für jeden Punkt, wo das steht, was man dort sieht. Damit laufen die Helden hinter Bäumen und Häusern durch (`mapfront.go`). Wo sie halten, verdeckt sie nichts, das prüft ein Test. Alle anderen Karten glättet das Spiel beim Laden mit xBR (`smooth.go`). Eine neue Karte braucht dafür nichts. Tau und Riva (`art/walk.py`) und die Schilder (`art/signs.py`, `art/menu.py`) sind in der Auflösung des Bildschirms gemalt, auf jeder Karte dieselben. Maßgeblich ist `docs/pixel.md`. Städte: `art/town.py`, das Dorf: `art/village.py`.
- **Räumliche Tiefe** (seit 0.25.0 in allen Gebieten): Bäume, Steine, Säulen, Häuser und Zahnräder kommen aus demselben Renderer wie die Figuren und stehen jeder in eigener Entfernung (`stands` in `world.go`, `stands_<name>.go`, geschrieben von `art/depth.py`, gezeichnet in `depth.go`). `_mid` ist das Blatt mit ihren Bildern. Bei großen Treffern fährt die Kamera heran, statt das Bild zu vergrößern. Himmel und ferne Dinge (`sharpAt`) werden beim Laden einmal leicht unscharf gerechnet (`soft.go`), so heben sich die Kämpfer ab, und es kostet beim Spielen nichts. Kein Shader. Die Wände der Neon Alley sind Pixel für Pixel in echter Perspektive gemalt (`house` in `art/scene_neon.py`).
- **Klarheit vor Details:** Hinter Kämpfern, Ring und Zahlen bleibt es ruhig, kühl und kontrastarm. Details gehören an die Ränder und in die Ferne, kräftige Farben und schwarze Umrisse den Kämpfern. Gemessen als Helligkeit L* von 0 bis 100: Die Figuren liegen im Schnitt bei 45 bis 65, deshalb soll es direkt hinter ihnen im Schnitt höchstens rund 40 sein, bei einer Streuung (`spread`) bis etwa 15 und einer Überschneidung (`overlap`) bis etwa 35 %. Helle Stellen (Himmel, Mond, Weg) gehören zwischen die Kämpfer. Dazu dunkelt `dim` in `diorama.go` überall etwas hinter den Figuren ab, und `keyLight` trifft nur sie. Messen: `art/shots/contrast.sh 0 4` (Nummern der Gebiete, 6 ist das Dach, 7 Dusk Rooftops, 8 Glass Fair, 9 The Mute Opera, 10 das Finale; seit zwei Helden kämpfen, liegt die Streuung bei beiden rund 6 höher) und `art/contrast.py` (alle Figuren). Prüfen: Kampfbild in Graustufen und stark verkleinert ansehen.
- **Das Schiff** (`art/ship.py`, `shipart.go`, `parts.go`): Rumpf und Teile sind einzelne Ausschnitte in `ship.png`, die übereinander gezeichnet werden, die sechs Teile allein stehen in `parts.png`. Der Schriftzug „ONE AGAINST“ am Rumpf war einmal der Titel des Spiels, heute gehört er nur zur Story. Links und rechts davon fehlt je eine Platte, die Halterung der Antenne auf dem Dach bleibt leer.
- **First Light** (`art/scene_roof.py`): das Dach des Uhrturms mit der einzigen Morgensonne. Sie steht zwischen den Kämpfern, damit sie weder Figuren noch Ring überstrahlt. Stühle, Koffer und wer gefesselt am Rand steht, sind Teil der Kulisse. Wer die Animation `leap` hat, fällt nicht um, sondern fliegt davon, und Preisschilder regnen herab (`leap.go`). Der Baron ist `art/magpie.py`, die Symbole seiner Skills sind `art/skillicons_magpie.py`, die Preisschilder im Kampf zeichnet `lot` in `hud.go`.
- Ein neues Gebiet braucht in `world.go` eine Zeile in `sceneries` und je Gegner eine in `looks`, dazu `stands_<name>.go` und die Bilder `assets/<name>_far`, `_mid`, `_ground`, `_near`, `_rays` (und `_lava`, wenn der Boden glüht). Geladen wird immer nur, was das Gebiet braucht. Im Browser sind die Bilder eigene Dateien neben `app.wasm`: Der Start wartet nur auf `startPictures` (`pictures.go`), der Rest kommt im Hintergrund. Fehlt etwas, zeigt die Postkarte drei Punkte, ein Kampf wartet höchstens 8 Sekunden und beginnt sonst mit Wiese und Hopper als Ersatz.
- The Timekeeper und Foundry Mother sind mit je rund 5 MB die größten Figuren im Texturspeicher. Zu viel für den RG 35? Zuerst Zwischenbilder streichen.
- Auf dem RG 35 nicht getestet. Als Vorsorge misst `pace.go` die Bildrate im Kampf: Bleibt sie 3 Sekunden unter 40 Bildern pro Sekunde, fallen erst das Glühen im Boden und `near` weg, dann `rays` und Nebel. Bringt das nichts (etwa weil ein Handy im Stromsparmodus nur 30 Bilder zeigt), kommt der letzte Schritt zurück.
- Vorschlag: Gate schon ab 85 % statt 90 %. Beim Strike sind es heute 50 ms.

Bilder neu erzeugen: `python3 art/build.py` (alle Figuren, rund zwei Minuten; mit Namen dahinter nur diese), `art/tin.py` (Brotdose, Nieten, Scrap Parts), `art/scene.py`, `art/scene_meadow.py`, `art/scene_cinder.py`, `art/scene_jungle.py`, `art/scene_graveyard.py`, `art/scene_tower.py` und `art/scene_neon.py` (Landschaft), `art/ui.py` (Zeichen), `art/font.py` (Schrift: EB Garamond aus `art/fonts`, kleine Größen im kräftigeren Schnitt), `art/gear.py` (Ausrüstung, Steine, Material), danach `gofmt -w atlas.go marks.go letters.go`. Eine Figur beim Zeichnen ansehen: `art/preview.py wick <Bild>`. Skill-Daten: `art/skilldata.py docs/skills/skills.json`. Skill-Bilder: `art/skills.py docs/skills/skills.json <Ordner>`, daraus `skills.png` und `skills_fine.png` nach `assets/` und `icons.go` ins Hauptverzeichnis.

## Baukasten für neue Akte

Ein Akt liegt in einer Datei und meldet sich an einer Stelle an. Der Ablauf und die Aufträge für die einzelnen Teile stehen in `docs/akte/`, `tools/act.py` nimmt alles ab, was kein Nachdenken braucht.

- **Daten** (`core/act.go`): `Act` hält die Welt oder den Rückweg in eine alte, Gebiete, Szenen, Bitten, Edelsteine, Nächte und Texte. `core/acts.go` zählt die Akte auf. Ab dem sechzehnten Akt, die älteren liegen noch verteilt in `core/content.go`.
- **Regeln** (`core/trick.go`): Ein `Trick` ist die Regel eines Bosses oder eines Ortes. Er erfährt von jedem Treffer beider Seiten und kann Tempo, Kraft und Schaden ändern, den Gegner anhalten, seinen Balken leeren und zählen (`Profile.Counts`). Der Kampf selbst kennt keinen einzelnen Boss mehr.
- **Aussehen** (`act.go`): `actLook` für Orte und Figuren, `show` für das, was eine Regel zeigt. `TestEveryTrickHasADisplay` meldet fehlende.
- **Karten** ändern sich in Schritten (`actLook.steps`): Gebiete der Welt selbst zählen bis zu ihrem Ende, dann gilt `_1`, und spätere Akte dürfen darauf noch etwas ändern.
- **Der Knoten** (`core/knot.go`, `knot.go`) ist eine Regel, die ab dem vierundzwanzigsten Akt in mehreren Akten gilt. Sie kommt über `Area.Also` an jedes Gebiet.
- **At Once** (`core/atonce.go`) gilt nach der Szene `at_once` in jedem Kampf, vorher zeigt nichts darauf. Jeder Wechsel zwischen einem gedrückten Skill von Tau und einem von Riva gibt einen Funken, zwölf machen den Knopf über der Uhr bereit (Steuerkreuz nach oben). Dann haben beide 30 Sekunden Kampfzeit lang einen eigenen Balken, HP, Energie und Zustände bleiben gemeinsam. Energie, die der eine schon verplant hat, kann der andere nicht ausgeben. Rivas Grundangriff trifft so lange mit halber Kraft, damit alte Bosse nicht zu schnell fallen. Die Uhr gehört dem, der als Nächster trifft. Was am Ende noch lädt, landet. Außerdem beginnt jeder Kampf mit 1 Energie mehr.
- **Bilder** (`art/acts.py`): Jede Datei `art/act_<name>.py` wird von allen Skripten gefunden.
- **Alles ansehen** (`core/probe.go`, `probe_js.go`, nur mit `PROBE=1 web/build.sh`): stellt jeden Kampf, jede Szene und jede Karte eines Akts nach, ohne dorthin zu spielen.
- **Schlüssel** (`core/testdata/keys.txt`): alles, was ein Spielstand kennt. Ein Schlüssel, der dort steht, darf nie verschwinden.

## Umgießen

Ab dem zwanzigsten Akt gibt es an der Ausrüstung den Knopf „Mould“: Was ein Skill für den nächsten hinterlässt (`Follow`), geht in einen anderen Skill, der Energie kostet und keine Wirkung für den ganzen Kampf hat. Es gibt eine Form, Umgießen ist kostenlos und jederzeit rückgängig. Die Quelle muss gefunden sein, aber nicht getragen werden, und hinterlässt solange nichts. Der Effekt kommt höchstens so oft, wie die Abklingzeit der Quelle erlaubt, mindestens alle 6 s der Daten, sonst wäre ein Skill ohne Abklingzeit das beste Ziel für alles. Gemessen behalten die besten umgegossenen Loadouts 87 HP, die besten ohne 83. Gespeichert werden zwei Schlüssel (`Profile.Mould`), Loadouts ändern die Form nicht. Code: `core/mould.go`, `mould.go`.

**The Back Door (ab dem ersten Gebiet des fünfzigsten Akts, für immer):** Ein fertiges Gebiet kann man von hinten betreten. Der Boss kommt zuerst, dann die übrigen Gegner rückwärts, und nach jedem Kampf verlieren die Helden eine Stufe statt eine zu gewinnen. Man fängt also stark an und muss mit wenig auskommen, das spielt sich anders, ohne dass eine Zahl der Gegner steigt. Gemessen sind alle Gebiete von hinten etwa so fair wie von vorn (36 bis 40 von 40). Am Ende steht manchmal ein Standbild, das zeigt, wie die Kulisse von hinten aussieht (`behinds`). Was davon abhängt, wie weit ein Lauf ist, fragt `Run.Depth`, nie `Run.Stage`. Code: `core/backdoor.go`.

**Dish of the Day (nach der Szene `dish_of_the_day` im achtundfünfzigsten Akt, für immer):** Vor einem Lauf steht neben dem Start ein Teller. Ein Gericht gilt für genau einen Lauf und kostet nichts. Fünf Geschmäcker, jeder mit einer guten und einer schlechten Seite, darum gibt es kein bestes, sondern eines, das zu den Skills passt. Jedes weitere Gericht desselben Geschmacks macht die gute Seite um ein Viertel größer. Die Zutaten liegen in Gebieten, auch in alten: So lohnt sich ein Weg zurück. Gemessen ändert kein Geschmack mehr als 3 von 60 Läufen. Code: `core/dish.go`.

## Skillverbesserungen

Ein verbesserter Skill kann etwas Neues, statt höhere Zahlen zu haben. Bisher gibt es zwei: Kick hat zwei Ladungen, Breather gibt auch Regen. Der Smith macht sie, sobald der zweiundzwanzigste Akt fertig ist, vorher zeigt nichts darauf. In seiner Skillliste steht der Knopf „Upgrade“, davor stehen beide Fassungen nebeneinander. Preis je Skill: 1000 Gold, 4 Scrap, 1 Splitter des Gebiets, aus dem der Skill kommt. Es gilt für immer, eine kleine Niete am Bild zeigt es.

- **Daten:** das optionale Feld `upgrade` am Skill (`text`, `cooldown`, `charges`, `effects`), geprüft von `validate.py` und vom Lader. Nur Skills mit einer Stufe, nie der Grundangriff.
- **Ladungen** füllen sich nacheinander, auch zwischen den Kämpfen, und alles, was Abklingzeiten verkürzt, wirkt auf sie. Ist der Gegner nicht zu unterbrechen, behält Kick seine Ladung, und am Knopf steht, warum.
- **Gespeichert** werden die Schlüssel der Skills (`Profile.Upgrades`). Umgießen, Edelsteine und Loadouts ändern sich nicht, Gegner behalten den einfachen Skill.
- **Messen:** `bot.better` in `core/balance_test.go`, `go test ./core -run Pace -search -v -upgraded`.

## Boss Rush

Der Lohn für einen Akt, in dem nichts mehr offen ist (`core/rush.go`, `rush.go`). Der Eingang steht bei den Achievements eines Akts, sobald das Finale gewonnen ist, und öffnet bei 100 % (`Profile.Completion`). Einmal offen bleibt er offen, auch wenn später Skills dazukommen (`Profile.Rushes`).

- Alle Bosse des Akts samt Finale nacheinander, jeder an seinem Ort und mit seinen Regeln, mit einem Lebensbalken. Start auf Level 7, nach jedem Boss kommen 60 % des Lebens zurück.
- Drei Regeln zur Wahl (`RushRules` in `core/content.go`). Sie ändern, wie man spielt, nicht die Werte der Gegner:
  - *Plain*: nichts Besonderes, 60 % Leben zurück.
  - *Tired Arms*: Der meistgenutzte Skill ruht, bis der nächste Boss ein Viertel seines Lebens verloren hat (`Chain.Rests`, nie der Grundangriff), 90 % Leben zurück. Wer abwechselt, bestimmt selbst, was ruht.
  - *Calm Nerves*: Jedes Perfect heilt 4 HP, die Bosse geben nichts zurück.
- Gespeichert wird die beste Zeit je Regel (`Profile.BestRush`). Der erste Sieg unter jeder Regel zahlt 500 Gold, die Karte zeigt, wie viele geschafft sind. Der Eintritt kostet nichts.
- Unter Options > Prototypes lässt sich der Boss Rush des ersten Akts nach dessen Finale ausprobieren, ohne Zeit und Gold.
- Seit 0.105.0 gewinnt `casual` auf Normal mit den Start-Skills etwa jeden zweiten Boss Rush des ersten Akts (vorher keinen), unter Tired Arms jeden siebten.
- Simuliert (`go test ./core -run RushBalance -search -v`, Start-Skills): Durchschnittliche Spieler gewinnen fast immer, langsame kommen bis zum zweiten Boss. Ein Sieg im ersten Akt dauert gemessen rund drei Minuten.

## Ambush Survival

An manchen Abenden wird ein Ort angegriffen, an dem Leute wohnen (`core/ambush.go`, Texte und Zahlen in `core/content_ambush.go`, Bild in `ambush.go`). Tau und Riva stehen vor dem Tor, die Leute helfen von der Mauer. Vorbild ist Vampire Survivors, aber ohne Laufen und ohne Hunderte Gegner auf dem Feld: ein Gegner steht vorn, die übrigen warten sichtbar dahinter.

- **Ablauf:** 2:30 Minuten lang kommen Gegner, dann der Boss (30 bis 45 Sekunden), ein Lebensbalken für alles. Am Anfang und alle 20 Sekunden wählt man einen von drei Helfern. Der Kampf steht dabei still, und die Wahl kommt immer zwischen zwei Gegnern.
- **Helfer** (`Folk`): sechs, höchstens vier auf der Mauer, drei Stufen. Drei schlagen nur zu, drei schützen und schlagen halb so stark. Im Angebot steht immer einer von jeder Art, solange es sie gibt, beim ersten Mal nur solche, die zuschlagen.
- **Schützen ist die Aufgabe des Spielers.** Ein großer Zug, der Leben kostet, wirft einen Helfer für 8 Sekunden um. Wird er pariert oder unterbrochen, schlagen alle sofort zusammen zu (`Siege.rally`). Die Helfer machen rund zwei Drittel des Schadens.
- **Wann** (`Game.raided`): frühestens nach dem ersten Finale, wenn beide zusammen und nicht zerstritten sind, nie nach einem verlorenen Lauf. Das erste Mal am zweiten Abend, danach zwei ruhige Tage, dann jeden Abend mit 1 zu 3, am fünften sicher. "Not today" kostet nichts, und eine Niederlage beendet nichts.
- **Lohn:** Gold wie etwa drei Läufe im besten geschafften Gebiet (`Profile.wage`), 80 Rang-Erfahrung, beim ersten Sieg eine Lunch tin. Wer verliert, bekommt etwas Gold für jede Wahl. Nichts davon zählt zu den 100 %.
- **Schwierigkeit** (`go test ./core -run Raid -v -search`): Auf Normal hält ein durchschnittlicher Spieler mit zufälligen Helfern das Tor in etwa 7 von 10 Versuchen, ein guter in 9 von 10. Nur Schläger auf der Mauer gehen meist schief. Wer nichts drückt, gewinnt nie. Auf Easy machen die Gegner zusätzlich 25 % weniger Schaden. Seit 0.105.0 hält `casual` das Tor auf Normal in 55 statt 40 % der Versuche: 45 statt 30 HP je Wahl, Gegner wachsen langsamer, der Boss hat 5800 statt 6400 HP.
- Ein neuer Angriff ist ein Eintrag in `Raids`: Ort (`sceneries` mit `wall`), Gegner, Boss, Helfer und Gespräche. Die Bilder kommen aus `art/ambush.py` (Helfer), `art/scene_ambush.py` (Tor und Mauer) und `art/bolster.py`, zum Prüfen `art/shots/ambush.js`.
- Zum Ausprobieren liegt der erste unter Options > Prototypes, dort wird nichts gespeichert.

## Prototypen

Unter Options > Prototypes liegt, was ausprobiert werden soll, bevor es seinen Platz im Spiel bekommt.

**Free roam: Unsold Acres** (`core/roam.go` Laufen und Karte, `core/trip.go` Ablauf und Lohn, `roam.go` Zeichnen, Texte und Zahlen am Ende von `core/content.go`). Offen nach dem ersten Finale (`Profile.Duo`). Der Modus spielt mit dem echten Spielstand.

- **Vor dem Lauf** (`AcresGate`) wählt man das Wetter. Jedes Wetter hat eine Regel für alle Kämpfer (`Weathers`, `Fighter.Weather`: Gift, Brand oder Schild und Helfer halten doppelt so lange) und zwei Skills, die es nur in dieser Truhe gibt.
- **Ablauf:** Wächter eines Tors besiegen, im Fort die Tafel lesen, drei von vier Bereichen helfen, letzter Kampf im Fort, Truhe. Im hohen Gras kommen nach 3 bis 7 Schritten drei Gegner, zweimal je Wiese. Alle 8 Gegner und jede Quest bringen ein Level.
- **Quests** (`roamZones`): Jeder Bereich erzählt drei Kapitel, eines je Lauf, wer am wenigsten erzählt hat, kommt zuerst. Arten: starker Gegner, dreimal unterbrechen (oder besiegen), drei Gruppen im Gras, fünf Dinge suchen. Jede Hilfe ändert den Lauf: eine Tür als Abkürzung, ein viertes Feuer, leeres Gras, ein müder letzter Gegner.
- **Leben** bleibt zwischen den Kämpfen. Drei Lagerfeuer heilen einmal oder retten nach einer Niederlage. An Feuern und an der Tafel lässt sich die Ausrüstung wechseln.
- **Lohn:** Tor, jede Quest und der letzte Gegner zahlen sofort 100 Gold, 2 Scrap und ab der zweiten Welt 1 Favour, das bleibt auch nach einer Niederlage. Truhe: 400 Gold, 4 Scrap, 2 Lunch tins (`Profile.Tins` ist die Warteschlange), 250 Rang-Erfahrung und mit 5 % einen der zwei Skills. Jede Truhe ohne Skill erhöht die Chance um 5 Punkte, Doppelte gibt es nicht. Diese Skills liegen in keiner Dose und zählen nicht zu 100 % (`Skill.ChestSkill`).
- **Gespeichert** wird nach jedem Kampf und jeder Tat (`Trip` in `Profile.Acres`). Was wo steht, ergibt sich daraus (`arrange`), die gesuchten Dinge aus dem Startwert.
- **Stick:** Auf dem Touchscreen ist er dort, wo der Daumen aufsetzt, auch neben dem Bild; ein kurzer Tipp nennt ein Ziel.
- Karte und Felder kommen aus `art/acres.py`: der Boden als ein Bild, Bäume, Häuser und Steine einzeln (`art/acres_things.py`, `acresart.go`). Das Spiel ordnet sie nach ihrem Fuß zwischen die Helden ein, und was einen Helden verdeckt, wird durchsichtig (`roam.go`). Das Raster der Regeln (`core/acres.txt`) hängt nicht am Bild. Weiter kommen die laufenden Figuren aus `art/walk.py`, die Truhe aus `art/chest.py`, der letzte Gegner aus `art/gavel.py`. Bilder zum Prüfen: `art/shots/roam.js`.
- **Abwechslung:** Aus dem Gras kommen drei gewöhnliche Gegner, in einem Viertel der Fälle sieben schwache auf einmal (`swarm`, wie in Crowd Control), manchmal ein einzelner großer (`Roam.group`). Nach der Tafel stehen drei Dinge auf der Karte, um die niemand bittet, auf der großen Karte ein Fragezeichen (`Trip.scatter`): eine Horde aus 13 Gegnern, ein Polisher, der für 150 Gold ein abgebranntes Lagerfeuer wieder anzündet, und ein Ausreißer (`strays`). Er läuft mit je einem Drittel seiner HP weg und wartet woanders mit denselben Wunden. Beim dritten Mal bleibt er und bringt 10 Punkte mehr Chance auf einen Skill (`Trip.Luck`).
- **Lange Reise** (`Trip.Long`): vier Nachbarn, Gegner mit 25 % mehr HP und 20 % mehr Kraft, dafür doppelte Chance, doppeltes Gold und eine Dose mehr. Gegner wachsen auf jeder Reise mit dem Level des Helden (`Trip.harder`).
- **Plätze** für solche Dinge sucht `Trip.corner`: nie im Fort, nie neben jemandem, und nie so, dass man nicht mehr vorbeikommt (`aside`).
- **Schwierigkeit** (`go test ./core -run RoamBalance -search -v`, Start-Skills, je 16 Reisen): Durchschnittliche Spieler gewinnen die kurze Reise fast immer (Easy 16, Normal 15), die lange auf Easy 16 und auf Normal 8. Langsame gewinnen die kurze auf Easy 9 Mal. Gemessene Zeit rund 5 und 7 Minuten, echte Spieler brauchen etwa das 2,7-fache.

**Crowd Control und Unfinished Business** (`core/arena.go`, `arena.go`, Texte und Zahlen vor dem Free roam in `core/content.go`). Beide nehmen ein Gebiet, das der Spieler schon geschafft hat, mit dessen Gegnern und Boss (Welten 1 bis 3, `arenaWorlds`). Sie speichern nichts und zahlen nichts, solange sie Prototypen sind.

- **Crowd Control:** drei Wellen zu zwölf Gegnern, dann der Boss. Elf davon sind schwach (18 % HP, 60 % Kraft), der letzte ist ein gewöhnlicher. Schaden, den ein Gegner nicht mehr braucht, trifft den nächsten (`Fighter.spare`), so fallen mehrere mit einem Hieb. Für den Helden ist alles ein Kampf (`Run.whole`): Schild, Folgeeffekte und Kräfte bleiben. In jeder Welle trägt jemand Suppe, die 20 % heilt. Wer als Nächstes kommt, steht klein dahinter (`Run.Waiting`).
- **Unfinished Business:** Der Boss geht nach jedem Viertel seiner HP (`Enemy.floor`) und kommt mit denselben Wunden wieder, dazwischen 3, 3, 2 und 1 andere Gegner. Erst bringt er ein Schild mit, dann hat er es eilig, zuletzt ist er wütend und kann alles, auch seine Überraschung bei halben HP. Jedes Mal, wenn er geht, bringt das dem Helden ein Level und 15 % HP.
- **Gemessen** (`go test ./core -run ArenaBalance -search -v`, Start-Skills): Durchschnittliche Spieler gewinnen auf Easy immer, auf Normal meist (am schwersten: Neon Alley mit 9 von 24 in der Menge, Silent Lake mit 11 von 24 gegen den Boss). Reine Kampfzeit 1:20 bis 2:15 und 1:05 bis 1:40.
- **Schnittstelle:** Alles, was länger ist als ein Kampf (Free roam, Boss Rush, diese Modi), ist ein `venture` (`core/venture.go`). Es sagt, wer als Nächstes kommt, was ein gefallener Gegner bringt und wohin es danach geht. `core/run.go` braucht für einen neuen Modus keine eigenen Haken.

## Später

- Karten beim Levelaufstieg, Talente.
- Upgrades, Elite-Fähigkeit (Perk), Endlosmodus.
- Gruppe gegen Gruppe.

## Namen im Code

| Bedeutung | Im Code |
|---|---|
| Dungeon | `Area` |
| Ebene im Dungeon | `Stage` |
| Stufe im Dungeon | `Level` |
| Dauerhafter Rang | `Rank` |
| Kraft | `Energy` |
| Vorräte | `Supplies` |
| Elite-Fähigkeit | `Perk` |
| Skill mit seinen Stufen | `Skill`, eine Stufe `Move`, sein Stand im Kampf `Chain` |
| Passive Wirkung | `Passive` |
| Ziel in einem Gebiet | `Challenge`, was es verlangt `Goal`, was der Held dafür getan hat `Deeds` |
| Gruppe von Gebieten | `World` mit `Achievement`, der Zähler dazu `Tally` |
| Zustand (Buff, Debuff) | `Status` |
| Folgeeffekt | `Follow`, der Zug, der ihn hinterlassen hat, `Fighter.Waiting` |
| Dauerwirkung | `Lasting`, ob sie an ist `Chain.On` |
| Thema mit Skills und Gebiet | `Set` |
| Die fünf gewählten Skills | `Loadout`, der Bildschirm dazu `Equipment`, die Auswahl `SkillList` |
| Ausrüstungsstück, seine Eigenschaft | `Piece`, `Trait`, der Bildschirm dazu `Equipment` |
| Einprägen | `Imprints`, der Bildschirm dazu `Imprint` |
| Edelstein, Fassung, Schrott, Splitter | `Gem`, `Sockets`, `Scrap`, `Raw`, der Bildschirm dazu `GemList` |
| Dorf, Händler, Brett mit Quests | `Village`, `Shop` mit `Good`, `QuestBoard` |
| Quest, eine am Brett, Verbesserung | `Quest`, `Errand`, `Improvement` |
| Auftrag der Scouts, Booster-Pack | `Scouts`, `Pack` |
| Teil des Schiffs, Bildschirm, Fundszene | `Part`, `Ship`, `Discovery` |
| Zwei Helden, wem ein Stück gehört | `Profile.Duo`, `Piece.Hers` |
| Kämpfer (Held, Gegner, Puppe) | `Fighter`, Gegner mit eigenem Verhalten `Enemy` |
