# One Against: Skills

93 Skills in 13 Sets, 132 Stufen (so viele Bilder), 49 Gegner. Alles baut auf denselben 16 Zuständen auf, deshalb bleibt jeder Skill reine Datei.

Als Erstes bauen: **Basic + Fire**. Die Reihenfolge danach steht am Ende.

Diese Datei entsteht aus `skills.json` (`python3 render.py`). Dort ändern, hier lesen.

## Die vier Slots

| Slot | Regel | Auswahl |
|---|---|---|
| 1 | Autoangriff. Kostet nie etwas, gibt Kraft | 14 |
| 2 | Heilt immer, manchmal mit Schaden. Kosten frei | 16 |
| 3 und 4 | Alles andere | 63 |

- **Combo:** denselben Skill mehrmals hintereinander benutzen. 70 Skills haben keine, 9 haben zwei Stufen, 14 haben drei oder vier.
- **Bleibt oben:** die letzte Stufe wiederholt sich, solange man dranbleibt.
- **Passiv:** 20 Skills wirken schon dadurch, dass sie ausgerüstet sind, und haben trotzdem einen Knopf.
- **Sofort:** 23 Skills laufen ohne Balken, dafür mit Abklingzeit (CD).

## Vokabular

### Debuffs auf dem Gegner

| Name | Regel | Grenze | Man sieht |
|---|---|---|---|
| **Poison** (gibt es) | 2 Schaden pro Sekunde je Stapel. Jeder Stapel hat seine eigenen 5 s. | höchstens 10 Stapel, hält 5 s | Grüner Tropfen mit Zahl, Lebensblumen färben sich grün. |
| **Burn** | 1 Schaden pro Sekunde je Stapel. Neues Burn stellt die Uhr für alle Stapel auf 4 s zurück. | höchstens 6 Stapel, hält 4 s | Flammen auf der Figur, eine je Stapel. |
| **Bleed** (gibt es) | 2 Schaden pro Sekunde. Stapelt nicht, die längere Zeit gilt. | höchstens 8 s | Rote Tropfen im Sekundentakt. |
| **Slow** (gibt es) | Der Balken lädt 20 % langsamer. Die längere Zeit gilt. | höchstens 6 s | Blauer, zäher Ring. |
| **Weak** | Treffer machen 30 % weniger Schaden. Die längere Zeit gilt. | höchstens 6 s | Figur blass, ihre Zahlen klein und grau. |
| **Cracked** | Erlittene Treffer machen 5 % mehr Schaden je Stapel. | höchstens 5 Stapel, hält 8 s | Helle Risse über der Figur, je Stapel einer. |
| **Blind** | Der nächste Zug verfehlt: nichts davon wirkt auf den Gegner. Was der Zug beim Anwender tut, passiert trotzdem. | höchstens 1 Ladung, hält 5 s | Dunkles Band über den Augen, dann MISS. |
| **Hex** | Jeder eigene Zug, der fertig wird, kostet 6 Leben und einen Stapel. | höchstens 5 Stapel, hält 10 s | Violette Zeichen kreisen, eines platzt je Zug. |

### Buffs auf mir

| Name | Regel | Grenze | Man sieht |
|---|---|---|---|
| **Shield** | Fängt Treffer ab, Punkt für Punkt. Ticks gehen hindurch. Neues Shield addiert sich und stellt die Uhr zurück. | höchstens 40 Punkte, hält 4 s | Schild vor der Figur mit Zahl, bekommt Risse. |
| **Regen** | Heilt 2 Leben pro Sekunde. Die längere Zeit gilt. | höchstens 8 s | Eine Blume geht je Sekunde auf. |
| **Haste** | Der Balken lädt 20 % schneller. Die längere Zeit gilt. | höchstens 6 s | Nachbilder, der Ring läuft hell voraus. |
| **Rage** | Eigene Treffer machen 6 % mehr Schaden je Stapel. Neues Rage stellt die Uhr zurück. | höchstens 5 Stapel, hält 8 s | Waffe glüht rot, je Stapel heller. |
| **Veil** | Der nächste eigene Treffer macht 50 % mehr Schaden. | höchstens 1 Ladung, hält 6 s | Figur als Silhouette mit hellem Rand. |
| **Decoy** | Der nächste Zug des Gegners, der mich treffen würde, zerstört ein Decoy statt zu wirken. Bleibt bis zum Ende des Kampfs. | höchstens 3 Stapel | Durchsichtige Doppelgänger hinter der Figur. |
| **Thorns** | Wer mich mit einem Zug trifft, verliert 3 Leben. Die längere Zeit gilt. | höchstens 8 s | Dornenkranz, Zahl fliegt zum Angreifer zurück. |
| **Helper** | Macht alle 2 s 3 Schaden. Jeder Helfer hat seine eigenen 10 s. Je Set anderes Bild: Geist, Drohne, Wolf. | höchstens 3 Stapel, hält 10 s | Kleine Figur neben dem Helden, greift sichtbar an. |

### Auslöser für Passives

| Auslöser | Wann |
|---|---|
| `always` | Gilt dauerhaft, nur mit modify |
| `interval` | Alle N Sekunden, zum ersten Mal nach N Sekunden |
| `fight_start` | Zu Beginn jedes Kampfs |
| `auto_hit` | Eine Stufe des Autoangriffs trifft |
| `early_finish` | Ein Zug wird früh beendet |
| `hit_taken` | Ein Zug des Gegners mit Schaden trifft mich, auch wenn das Shield alles fängt |
| `interrupt` | Ich unterbreche den Gegner |
| `low_hp` | Leben fällt unter 30 %, einmal je Kampf |

### Bedingungen für Boni

| Bedingung | Erfüllt, wenn |
|---|---|
| `has` | Gegner oder ich habe mindestens N Stapel, Sekunden oder Punkte eines Zustands |
| `hp_below` | Leben unter N Prozent |
| `foe_big_move` | Der Gegner lädt gerade einen großen Zug (big) |
| `early` | Dieser Zug wurde früh beendet |
| `energy` | Ich habe vor dem Bezahlen mindestens N Kraft |

### Effekte

| Effekt | Was er tut | Stand |
|---|---|---|
| `damage` | Schaden am Gegner. hits teilt ihn in mehrere Zahlen, per addiert je Stapel | gibt es |
| `heal` | Leben für mich, per addiert je Stapel | gibt es |
| `apply` | Zustand geben: Debuffs dem Gegner, Buffs mir | teilweise |
| `consume` | Alle Stapel eines Zustands verbrauchen | teilweise |
| `interrupt` | Wirft den ladenden Zug weg, Gegner 1 s benommen, danach 4 s immun | gibt es |
| `cleanse` | Entfernt N Debuff-Arten von mir | neu |
| `strip` | Entfernt N Buff-Arten vom Gegner | neu |
| `gain_energy` | Kraft für mich | neu |
| `drain_energy` | Gegner verliert Kraft, ich bekomme so viel, wie er hatte | neu |
| `lose_hp` | Kostet mich Leben, nie unter 1 | neu |
| `speed_cooldowns` | Meine anderen laufenden Abklingzeiten werden N Sekunden kürzer | neu |
| `modify` | Nur passiv: ändert damage, damage_taken, healing (Prozent) oder gate (Prozentpunkte) | teilweise |

### Regeln

- Eine Stufe wirkt als Ganzes: zuerst werden alle Bedingungen und Stapel gelesen, dann laufen die Effekte in der Reihenfolge der Liste, danach die Boni.
- Die Combo bleibt nach jeder Stufe 2,5 s offen. Andere Skills dazwischen sind erlaubt, wie heute.
- Die Abklingzeit startet, wenn die Combo sich schließt: nach der letzten Stufe oder wenn das Zeitfenster abläuft.
- Schaden = (amount + per) x Power x (1 + Rage + Cracked + Passive, zusammen höchstens +100 %) x 1,5 bei Veil x 0,7 bei Weak. Einmal am Ende runden.
- Heilung und Shield hängen nicht von Power ab. Ticks, Hex, Thorns, Helfer und passiver Schaden zählen nur mit Power, gehen durch das Shield, verfehlen nie und lösen nichts aus.
- Kraft wird bezahlt, wenn die Stufe wirkt (wie heute). Ein unterbrochener Zug kostet nichts.
- Nach einem Unterbrechen ist man 4 s immun. Der Held verliert nur den Balken, er wird nicht benommen.
- Gegner folgen denselben Regeln. Ihre Sofort-Skills laden aber 0,6 s, damit man sie kommen sieht. Züge mit big kündigen sich groß an wie heute der Finisher.
- Zustände enden mit dem Kampf. Leben, Kraft und Abklingzeiten bleiben bis zum nächsten Gegner.
- Gegen endloses Heilen: Nach 25 s steigt die Power des Gegners alle 5 s um 15 %.

Cleanse entfernt in dieser Reihenfolge: Burn, Poison, Bleed, Hex, Cracked, Weak, Slow, Blind.
Strip: Rage, Haste, Shield, Veil, Decoy, Thorns, Regen, Helper.

### Was sich gegenüber heute ändert

- Blade und Kick bleiben genau gleich, ebenso Zeiten und Kosten von Poison und Blood.
- Plague macht 14 statt 12 je Stapel. Gift hat eine Grenze von 10 Stapeln.
- Blood ist jetzt der Heil-Slot: Life Drain 14 Schaden und 14 Heilung statt 12 und 12, danach 4 s Abklingzeit.
- Nach einem Unterbrechen ist man 4 s immun. Sonst könnten vier Unterbrecher einen Gegner einfrieren.
- Die Gegner im Jungle und auf dem Friedhof benutzen die neuen Sets.

## Basic

**Solide Grundlagen: angreifen, Kraft sammeln, einmal groß ausgeben, den Finisher abwehren.**

Farben: `#F2E8D5` `#FFA437` `#7BE35A` `#FF6AC1`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Blade** | 1 Auto<br>3er-Combo | 0,5 / 0,5 / 0,875 s<br>Kraft +1 / +1 / +3 | Three cuts. The last one hits hard and gives 3 energy. |
| **Quick Jab** | 1 Auto<br>Einzeln | 0,45 s<br>Kraft +1 | One fast punch. No combo to lose, but less energy. |
| **Breather** | 2 Heilung<br>Einzeln | sofort<br>CD 14 s | Heal 18 and shake off one debuff. |
| **Recovery** | 2 Heilung<br>Einzeln | 0,9 s<br>Kraft −2<br>CD 14 s | Heal 14, then 2 HP each second for 6 seconds.<br>*Passive: Heals 2 every 5 seconds.* |
| **Blood** | 2 Heilung<br>3er-Combo | 0,5 / 0,625 / 1 s<br>Kraft −1 / −2 / −3<br>CD 4 s | Cut, bleed, drain: the last stage hits for 14 and heals 14. |
| **Poison** | 3/4 Frei<br>3er-Combo | 0,625 / 0,625 / 1 s<br>Kraft −2 / −3 / −5 | Stack poison, then Plague bursts for 14 per stack. |
| **Kick** | 3/4 Frei<br>Einzeln | sofort<br>CD 8 s | Interrupts. The foe loses its move and is dazed. |
| **Guard** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −2<br>CD 9 s | Shield 16. Against a big move: 10 more and 2 energy. |
| **Heavy Swing** | 3/4 Frei<br>Einzeln | 1 s<br>Kraft −4 | One huge blow for 28. Cracks the armour. |
| **Big Shout** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −2<br>CD 10 s | Rage 3: your moves hit much harder for 8 seconds.<br>*Passive: Every fight starts with 1 Rage.* |
| **Barbed Edge** | 3/4 Frei<br>Einzeln | 0,6 s<br>Kraft −3 | Hit for 7. A bleeding foe takes 7 more.<br>*Passive: Auto attacks make the foe bleed for 2 seconds.* |

**Was man beim Treffer sieht**

- **Blade**
  - *Strike:* Schräger Schnitt über den Gegner, kleine Funken, er zuckt.
  - *Stab:* Gerader Stich, eine Lichtspitze tritt hinten aus dem Gegner.
  - *Final Blow:* Der Schlag wirft den Gegner einen Schritt zurück, der Boden bebt, die Zahl ist doppelt so groß.
- **Quick Jab:** Faust und weißer Stern am Kinn, der Kopf ruckt zurück.
- **Breather:** Der Held atmet sichtbar aus, Blumen zu seinen Füßen gehen auf, ein Debuff fällt als grauer Tropfen ab.
- **Recovery:** Ein grüner Lichtkreis steigt am Helden hoch, danach öffnet sich jede Sekunde ein Blütenblatt.
- **Blood**
  - *Cut:* Dünner roter Schnitt, einzelne Tropfen fallen im Takt der Blutung.
  - *Bloodletting:* Kreuzschnitt, rote Spritzer. Gegen Gift färben sie sich grün und die Zahl wächst.
  - *Life Drain:* Ein roter Strahl zieht vom Gegner zum Helden, beide Zahlen erscheinen gleichzeitig.
- **Poison**
  - *Poison:* Ein grüner Tropfen platzt am Gegner, eine Blume wird grün.
  - *Poison Cloud:* Grüne Wolke hüllt den Gegner ein, sein Ring läuft sichtbar zäher.
  - *Plague:* Alle grünen Blumen platzen nacheinander, eine Zahl je Stapel, dann die Summe groß.
- **Kick:** Der Ring des Gegners zerspringt, sein Zeichen fällt zu Boden, Sterne kreisen über ihm.
- **Guard:** Ein runder Schild klappt vor dem Helden auf. Der Treffer prallt mit einem Ton ab, die Schildzahl sinkt.
- **Heavy Swing:** Kurzer Stillstand beim Treffer, der Gegner rutscht weit zurück, ein Riss bleibt auf ihm sichtbar.
- **Big Shout:** Schallwelle vom Helden, das Gras legt sich flach, seine Klinge glüht rot.
- **Barbed Edge:** Die Klinge reißt rückwärts heraus. Blutet der Gegner, springt eine zweite, rote Zahl heraus.

**Synergien**

- Poison + Blood: Bloodletting trifft vergiftete Gegner härter
- Barbed Edge + Blood: Der Dauerschnitt hält die Blutung zwischen den Ketten offen
- Big Shout + Heavy Swing: Rage zuerst, dann der schwere Schlag

### Area: Green Meadow

Lichtung im Abendlicht mit hohem Gras und Blumen, Sonnenstrahlen fallen schräg durch alte Laubbäume. Warm, freundlich, wie heute im Spiel.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Hopper**<br>Grüner Grashüpfer auf den Hinterbeinen | 80 Leben<br>25 % Power<br>0,7 s Pause | Blade | Nur Angriffe mit langen Pausen: zum Lernen des Takts |
| **Blue Hopper**<br>Blauer Hüpfer mit Blattschild | 100 Leben<br>30 % Power<br>0,6 s Pause | Quick Jab, Guard | Schützt sich kurz. Große Treffer erst nach dem Schild |
| Boss: **Locust**<br>Große Heuschrecke mit Dornenarmen | 150 Leben<br>30 % Power<br>0,4 s Pause | Blade, Poison, Heavy Swing | Sammelt Kraft für Plague. Der Moment für Kick oder Guard |

## Fire

**Das Feuer am Leben halten und im richtigen Moment hochgehen lassen.**

Farben: `#FF5A1F` `#FFB52E` `#7A1E12` `#2B1A1E`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Ember Fists** | 1 Auto<br>2er-Combo | 0,55 / 0,65 s<br>Kraft +1 / +1 | Two burning punches. Each one adds 1 Burn.<br>*Passive: You deal 10% more damage to burning foes.* |
| **Sear Shut** | 2 Heilung<br>Einzeln | 0,75 s<br>Kraft −2<br>CD 9 s | Heal 16. If the foe burns, heal 6 more. |
| **Kindling** | 3/4 Frei<br>3er-Combo | 0,5 / 0,5 / 0,9 s<br>Kraft −1 / −2 / −3 | Spark, Flare, Bonfire. The last hits harder per Burn. |
| **Flashpoint** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −3<br>CD 7 s | Uses up all Burn: 6 damage per stack. |
| **Heat Haze** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −3<br>CD 10 s | The next move of the foe misses. It also burns. |
| **Sunfall** | 3/4 Frei<br>Einzeln | 1,25 s<br>Kraft −6 | Call down a small sun for 34 damage and 2 Burn. |
| **Ash Cloak** | 3/4 Frei<br>Einzeln | 0,6 s<br>Kraft −3<br>CD 9 s | Shield 14 and Thorns for 4 seconds.<br>*Passive: Whoever hits you gets 1 Burn.* |

**Was man beim Treffer sieht**

- **Ember Fists**
  - *Hot Jab:* Faustabdruck glimmt auf dem Gegner nach, eine Flamme mehr sitzt auf ihm.
  - *Hot Cross:* Zweiter Abdruck, die Flammen schlagen höher.
- **Sear Shut:** Funken fliegen vom Gegner zum Helden, eine Wunde schließt sich mit Zischen und Dampf.
- **Kindling**
  - *Spark:* Ein Funke springt über und bleibt als Flämmchen sitzen.
  - *Flare:* Stichflamme vor dem Gegner, er weicht zurück.
  - *Bonfire:* Eine Feuersäule verschluckt den Gegner, der ganze Bildschirm wird kurz orange.
- **Flashpoint:** Alle Flammen ziehen sich zu einem Punkt zusammen, dann Knall mit weißem Ring und einer großen Zahl.
- **Heat Haze:** Die Luft vor dem Gegner flimmert, sein nächster Hieb geht sichtbar neben dem Helden ins Leere.
- **Sunfall:** Es wird dunkel, die Kugel fällt von oben ein, Einschlag mit Beben und brennendem Krater.
- **Ash Cloak:** Asche wirbelt um den Helden und verdichtet sich zum Mantel, Angreifer bekommen Funken ab.

**Synergien**

- Ember Fists + Flashpoint: Jeder Schlag legt Glut nach, Flashpoint kassiert sie
- Ash Cloak + Bedrock: Wer in den Stein schlägt, verbrennt sich
- Flashpoint + Card Trick: Red Card zündet an, Flashpoint sprengt

### Area: Cinder Works

Verlassene Gießerei am Rand eines Lavafelds, umgestürzte Schmelzkessel, orange Glut in den Rissen im Boden. Asche fällt wie Schnee, dahinter schwarze Schornsteine.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Wick**<br>Kleiner Kerzengeist mit Dochtfrisur | 90 Leben<br>32 % Power<br>0,55 s Pause | Ember Fists | Brennt den Helden an. Lässt man ihn gewähren, wächst die Glut |
| **Bellows**<br>Wandelnder Blasebalg auf drei Beinen | 120 Leben<br>34 % Power<br>0,7 s Pause | Quick Jab, Kindling | Spark und Flare kündigen Bonfire an: vorher unterbrechen |
| **Slagback**<br>Schildkröte aus erstarrter Schlacke | 130 Leben<br>34 % Power<br>0,8 s Pause | Blade, Ash Cloak | Wer ihn schlägt, brennt. Große Einzeltreffer statt vieler kleiner |
| Boss: **Foundry Mother**<br>Riesiger lebender Schmelzkessel mit Ofentür als Maul | 200 Leben<br>39 % Power<br>0,4 s Pause | Ember Fists, Kindling, Flashpoint, Sunfall | Sammelt Glut für Flashpoint. Debuffs abschütteln, bevor sie zündet |

## Wild

**Das Rudel jagt: Beute bluten lassen, wilder werden, zubeißen.**

Farben: `#E08A2E` `#7A4B2A` `#F4E3B2` `#B3261E`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Tiger Claw** | 1 Auto<br>3er-Combo, bleibt oben | 0,5 / 0,5 / 0,5 s<br>Kraft +1 / +1 / +1 | Gets stronger while you keep it up. Third hit bleeds. |
| **Bear Hug** | 2 Heilung<br>Einzeln | 0,9 s<br>Kraft −3<br>CD 7 s | Squeeze for 12 and heal 16. |
| **Two Wolves** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −5<br>CD 10 s | Call 2 wolves. They bite on their own. |
| **Croc Bite** | 3/4 Frei<br>Einzeln | 0,8 s<br>Kraft −4 | Bite for 16. A bleeding foe takes 16 more. |
| **Ape Roar** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −3<br>CD 9 s | Interrupts and gives you 2 Rage. |
| **Viper Kiss** | 3/4 Frei<br>Einzeln | 0,4 s<br>Kraft −2 | Fast bite: 5 damage and 1 Poison. |
| **Turtle Shell** | 3/4 Frei<br>Einzeln | 0,45 s<br>Kraft −2<br>CD 10 s | Shield 16 and Thorns for 3 seconds.<br>*Passive: When hit, gain Shield 3, every 6 seconds.* |

**Was man beim Treffer sieht**

- **Tiger Claw**
  - *Tiger Claw:* Ein Kratzer.
  - *Double Claw:* Zwei Kratzer über Kreuz.
  - *Tiger Frenzy:* Vier Kratzer reißen das Bild auf, ein Tigerkopf blitzt auf.
- **Bear Hug:** Zwei Bärentatzen schließen sich um den Gegner, er wird gedrückt, ein Herz springt heraus.
- **Two Wolves:** Zwei Wölfe springen ins Bild und schnappen abwechselnd zu.
- **Croc Bite:** Ein Kiefer schnappt von unten und oben zu. Blutet der Gegner, schüttelt er ihn und die Zahl springt.
- **Ape Roar:** Schallwelle mit Druck, der Ring des Gegners zerreißt, die Fäuste des Helden glühen.
- **Viper Kiss:** Kurzer grüner Blitz, zwei Einstiche bleiben sichtbar.
- **Turtle Shell:** Ein Panzer klappt über den Helden, Treffer klingen hohl und prallen ab.

**Synergien**

- Tiger Claw + Croc Bite: Die Kralle öffnet die Wunde, das Krokodil beißt hinein
- Ape Roar + Knife Fan: Rage zählt für jede Messerstufe
- Viper Kiss + Poison: Schlangengift füttert Plague

### Area: Jungle

Dichter Dschungel am Morgen, Lianen, große Blätter und ein ferner Wasserfall. Goldenes Licht zwischen Schatten, Augenpaare im Dunkeln.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Ape**<br>Grauer Affe mit breiter Brust | 100 Leben<br>34 % Power<br>0,55 s Pause | Quick Jab, Ape Roar | Trommelt sich stark und stört dabei den Ring des Helden |
| **Spider**<br>Haarige Spinne mit Giftzähnen | 100 Leben<br>34 % Power<br>0,55 s Pause | Blade, Viper Kiss | Beißt schnell und oft. Gift abschütteln |
| **Troll**<br>Dicker Troll mit Schildkrötenpanzer | 130 Leben<br>43 % Power<br>0,9 s Pause | Blade, Turtle Shell | Lange Pausen, dicker Panzer. Während der Pause groß zuschlagen |
| Boss: **Mantis**<br>Riesige Gottesanbeterin mit Sichelarmen | 200 Leben<br>41 % Power<br>0,35 s Pause | Tiger Claw, Croc Bite, Two Wolves, Ape Roar | Wer blutet, wird gebissen. Blutung abschütteln oder Croc Bite unterbrechen |

## Earth

**Langsam, schwer und hinter Stein: Schild aufbauen und ihn dann dem Gegner an den Kopf werfen.**

Farben: `#B98A4E` `#7D7F86` `#4A3A2E` `#E9D3A3`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Stone Maul** | 1 Auto<br>2er-Combo | 0,9 / 1,1 s<br>Kraft +2 / +2 | Two slow, heavy blows. The second cracks armour. |
| **Mud Bath** | 2 Heilung<br>Einzeln | 1,1 s<br>Kraft −2<br>CD 12 s | Heal 18, wash off two debuffs, Shield 8. |
| **Bedrock** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −3<br>CD 14 s | Shield 26.<br>*Passive: Shield 3 every 8 seconds.* |
| **Rockslide** | 3/4 Frei<br>3er-Combo | 0,5 / 0,7 / 1 s<br>Kraft −1 / −2 / −4 | Pebbles, boulders, rockslide: three growing hits. |
| **Heavy Foot** | 3/4 Frei<br>Einzeln | 0,6 s<br>Kraft −3<br>CD 5 s | Interrupts, hits for 14 and cracks armour. |
| **Shield Crash** | 3/4 Frei<br>Einzeln | 0,6 s<br>Kraft −2<br>CD 4 s | Hit for 12 and throw your Shield: 1 more per point. |

**Was man beim Treffer sieht**

- **Stone Maul**
  - *Stone Maul:* Dumpfer Einschlag, Steinsplitter, der Gegner sackt ein.
  - *Ground Slam:* Der Hammer trifft den Boden, ein Riss läuft zum Gegner und an ihm hoch.
- **Mud Bath:** Schlamm steigt am Helden hoch, trocknet und bröckelt samt Debuffs ab.
- **Bedrock:** Felsplatten klappen rund um den Helden hoch. Treffer schlagen Stücke heraus.
- **Rockslide**
  - *Pebbles:* Drei Kiesel prasseln auf den Gegner.
  - *Boulders:* Zwei Brocken schlagen nacheinander ein, zwei Zahlen.
  - *Rockslide:* Der Hang kommt herunter: drei Einschläge mit Beben, der Gegner steckt bis zu den Knien im Geröll.
- **Heavy Foot:** Der ganze Bildschirm rüttelt, der Gegner verliert den Stand und sein Zeichen fällt.
- **Shield Crash:** Der ganze Schild löst sich vom Helden und kracht als ein Block in den Gegner.

**Synergien**

- Bedrock + Shield Crash: Bedrock macht 26 Schild, Crash wirft ihn
- Stone Maul + Heavy Swing: Risse sammeln, dann der große Schlag
- Shield Crash + Guard: Auch Guard ist Munition für Shield Crash

### Area: Broken Quarry

Aufgegebener Steinbruch in Ocker und Grau, Holzkräne über tiefen Terrassen. Staub in der Luft, schwebende Felsbrocken über dem Abgrund.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Pebbler**<br>Kiesel mit Armen und schlechter Laune | 100 Leben<br>42 % Power<br>0,6 s Pause | Quick Jab, Rockslide | Der dritte Wurf ist der große. Bis dahin Kick aufheben |
| **Mudling**<br>Schlammklumpen mit zwei Augen | 130 Leben<br>42 % Power<br>0,75 s Pause | Blade, Mud Bath | Heilt sich langsam. Mud Bath unterbrechen |
| Boss: **Quarry King**<br>Golem aus Quadern mit einem Kran als Arm | 230 Leben<br>51 % Power<br>0,6 s Pause | Stone Maul, Bedrock, Shield Crash, Heavy Foot | Sein Schild wird zur Waffe. Schild zerschlagen, bevor er ihn wirft |

## Forest

**Wurzeln schlagen und länger durchhalten: Dornen, Heilung und Gift arbeiten von allein.**

Farben: `#3F7D3A` `#A7D65B` `#6B4A2B` `#E8F2C2`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Vine Lash** | 1 Auto<br>2er-Combo | 0,55 / 0,7 s<br>Kraft +1 / +1 | Two lashes. The second leaves 1 Poison. |
| **Sap Drink** | 2 Heilung<br>Einzeln | 0,95 s<br>Kraft −1<br>CD 11 s | Heal 14, then 2 HP each second for 5 seconds. |
| **Full Bloom** | 2 Heilung<br>3er-Combo | 0,5 / 0,55 / 0,7 s<br>Kraft −1 / −2 / −2<br>CD 17 s | Use it three times: each bloom heals more. |
| **Root Grip** | 3/4 Frei<br>Einzeln | 0,5 s<br>Kraft −3<br>CD 6 s | Interrupts, hits for 9 and slows for 4 seconds. |
| **Bramble Coat** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −2<br>CD 10 s | Thorns for 6 seconds and Shield 10.<br>*Passive: Grows 1 second of Thorns every 4 seconds.* |
| **Spore Burst** | 3/4 Frei<br>2er-Combo | 0,5 / 0,8 s<br>Kraft −2 / −3 | Poison twice. The burst hits for 4 more per stack. |
| **Old Oak** | 3/4 Frei<br>Einzeln | 1,2 s<br>Kraft −5 | A tree falls for 28. With Regen on you: 10 more.<br>*Passive: All your healing is 15% stronger.* |

**Was man beim Treffer sieht**

- **Vine Lash**
  - *Vine Lash:* Eine Ranke peitscht quer durchs Bild, Blätter fliegen.
  - *Thorn Lash:* Die Ranke wickelt sich um den Gegner und lässt einen grünen Dorn stecken.
- **Sap Drink:** Goldener Saft fließt von oben in den Helden, sein Umriss leuchtet nach.
- **Full Bloom**
  - *Bud:* Eine Knospe wächst vor dem Helden aus dem Boden.
  - *Blossom:* Die Knospe springt auf, rosa Blätter wirbeln um ihn.
  - *Full Bloom:* Eine mannshohe Blüte öffnet sich, eine Lichtwelle läuft über die Wiese, Dornen bleiben stehen.
- **Root Grip:** Wurzeln schießen aus dem Boden und reißen den Gegner aus seinem Zug, sein Ring zerbricht.
- **Bramble Coat:** Ranken wachsen um den Helden. Jeder Treffer auf ihn schickt eine Zahl zum Gegner zurück.
- **Spore Burst**
  - *Spore Puff:* Kleine Staubwolke, ein grüner Punkt setzt sich fest.
  - *Spore Burst:* Der Pilz platzt, grüne Wellen treffen den Gegner einmal je Stapel. Das Gift bleibt.
- **Old Oak:** Ein Baumstamm kippt quer durchs Bild auf den Gegner, Laub regnet, der Boden bebt.

**Synergien**

- Full Bloom + Old Oak: Unter Regen schlägt die Eiche härter zu
- Vine Lash + Poison: Vine Lash legt das Gift für Plague vor
- Bramble Coat + Bad Echo: Der Gegner bezahlt jeden Treffer doppelt

### Area: Mosswood

Uralter Wald mit armdicken Wurzeln und moosigen Steinen, grünes Dämmerlicht. Leuchtende Pilze am Boden, Sporen schweben durch das Bild.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Sprig**<br>Laufender Setzling mit Peitschenranke | 90 Leben<br>39 % Power<br>0,6 s Pause | Vine Lash | Legt langsam Gift auf. Schnell besiegen |
| **Bristle**<br>Igel aus Brombeerranken | 120 Leben<br>42 % Power<br>0,75 s Pause | Quick Jab, Bramble Coat | Solange die Dornen stehen: nur große Treffer |
| **Sporecap**<br>Pilz mit weitem Hut und kleinen Augen | 110 Leben<br>42 % Power<br>0,6 s Pause | Vine Lash, Spore Burst | Mehr Gift auf dem Helden macht Spore Burst stärker |
| Boss: **Old Stag**<br>Hirsch aus Holz mit einem Geweih voller Laub | 210 Leben<br>48 % Power<br>0,45 s Pause | Vine Lash, Sap Drink, Root Grip, Old Oak | Heilt sich beim Sap Drink und fällt dann mit Old Oak um sich. Beides lässt sich unterbrechen |

## Ritual

**Mit eigenem Leben bezahlen, Geister rufen und sie im richtigen Moment opfern.**

Farben: `#7FE0C3` `#E6E1CF` `#5B3A6B` `#1D2A2E`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Grave Bell** | 1 Auto<br>Einzeln | 0,8 s<br>Kraft +2 | One slow toll. With a Helper at your side: 3 more. |
| **Spirit Meal** | 2 Heilung<br>Einzeln | 0,7 s<br>CD 14 s | Heal 18. Uses up your Helpers: 7 more for each. |
| **Call Guests** | 3/4 Frei<br>3er-Combo | 0,55 / 0,55 / 0,7 s<br>Kraft −2 / −2 / −3 | Each use costs 3 HP and calls a Helper, up to 3. |
| **Bone Pact** | 3/4 Frei<br>Einzeln | sofort<br>CD 9 s | Lose 8 HP. Gain 5 energy and 1 Rage. |
| **Parting Howl** | 3/4 Frei<br>Einzeln | 0,9 s<br>Kraft −3 | Uses up your Helpers: 14 damage for each. |
| **Grave Ward** | 3/4 Frei<br>Einzeln | 0,6 s<br>Kraft −3<br>CD 9 s | Hit for 6, Weak for 4 seconds and Shield 16.<br>*Passive: Below 30% HP, once per fight: Shield 16.* |
| **Wailing Urn** | 3/4 Frei<br>Einzeln | 0,7 s<br>Kraft −3 | Hit for 8 and add 2 Hex: the foe hurts itself. |

**Was man beim Treffer sieht**

- **Grave Bell:** Ein Klangring rollt über den Gegner, Helfer leuchten mit auf.
- **Spirit Meal:** Die Geister fliegen in den Helden, je Geist eine grüne Zahl.
- **Call Guests**
  - *First Guest:* Ein türkises Licht steigt aus dem Boden und kreist um den Helden.
  - *Second Guest:* Ein zweites Licht kommt dazu, beide drehen sich.
  - *Third Guest:* Das dritte Licht fährt erst durch den Gegner hindurch, dann reiht es sich ein.
- **Bone Pact:** Eine Blume des Helden verwelkt, fünf Splitter fliegen in den Kristall und füllen ihn.
- **Parting Howl:** Alle Geister rasen nacheinander durch den Gegner, je Geist ein Einschlag und eine Zahl.
- **Grave Ward:** Ein Grabstein fährt vor dem Helden hoch, der Gegner wird blass und kleiner.
- **Wailing Urn:** Der Deckel springt auf, zwei violette Zeichen kleben am Gegner und schlagen bei jedem seiner Züge zu.

**Synergien**

- Call Guests + Parting Howl: Drei Gäste rufen, dann alle drei auf einmal
- Parting Howl + Drone Bay: Auch Drohnen lassen sich opfern
- Bone Pact + Heavy Swing: Kraft aus dem Nichts für große Schläge

### Area: Graveyard

Nebliger Friedhof bei Vollmond, schiefe Grabsteine und eine kleine Kapelle mit offenem Dach. Türkise Lichter schweben zwischen den Gräbern.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Zombie**<br>Schlurfender Toter mit grüner Haut | 120 Leben<br>28 % Power<br>0,65 s Pause | Blade, Poison | Langsam, aber Plague tut weh |
| **Ghoul**<br>Hagerer Leichenfresser mit Glocke | 120 Leben<br>28 % Power<br>0,55 s Pause | Grave Bell, Blood | Life Drain unterbrechen, sonst dauert es ewig |
| **Phantom**<br>Durchscheinendes Hemd mit Gesicht | 120 Leben<br>28 % Power<br>0,55 s Pause | Grave Bell, Call Guests | Ruft Gäste. Je länger der Kampf, desto voller der Raum |
| Boss: **Lich**<br>Gekröntes Skelett im violetten Mantel | 230 Leben<br>32 % Power<br>0,3 s Pause | Grave Bell, Call Guests, Parting Howl, Wailing Urn | Opfert seine Geister in einem Schlag. Drei Lichter um ihn heißen: jetzt abwehren |

## Frost

**Den Gegner einfrieren, bis er kaum noch zum Zug kommt, und ihn dann zerbrechen.**

Farben: `#BFEFFF` `#5AA9E6` `#1F3A5F` `#FFFFFF`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Ice Pick** | 1 Auto<br>Einzeln | 0,65 s<br>Kraft +1 | One solid hit. A slowed foe takes 3 more. |
| **Igloo** | 2 Heilung<br>Einzeln | 1,2 s<br>CD 16 s | Rest inside: heal 24 and Shield 12. |
| **Cold Breath** | 3/4 Frei<br>2er-Combo | 0,5 / 0,75 s<br>Kraft −1 / −3 | Slow, then a freezing gust: Slow and Weak. |
| **Icicle Drop** | 3/4 Frei<br>Einzeln | 0,9 s<br>Kraft −4 | Hit for 20. A slowed foe takes 14 more. |
| **Ice Cube** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −3<br>CD 9 s | Interrupts, hits for 6 and slows for 5 seconds. |
| **Cold Heart** | 3/4 Frei<br>Einzeln | 0,6 s<br>Kraft −3<br>CD 9 s | Hit for 6, Shield 18 and Slow for 4 seconds.<br>*Passive: Slowed foes deal 10% less damage to you.* |
| **Snowball** | 3/4 Frei<br>4er-Combo | 0,4 / 0,45 / 0,55 / 0,8 s<br>Kraft −1 / −1 / −2 / −3 | Four throws, each one bigger than the last. |

**Was man beim Treffer sieht**

- **Ice Pick:** Eissplitter spritzen, auf gebremsten Gegnern bricht eine ganze Platte ab.
- **Igloo:** Schneeblöcke stapeln sich um den Helden, innen glimmt warmes Licht.
- **Cold Breath**
  - *Cold Breath:* Weißer Hauch, Reif auf dem Gegner, sein Ring wird blau und träge.
  - *White Gust:* Schneesturm quer durchs Bild, der Gegner stemmt sich dagegen und zittert.
- **Icicle Drop:** Ein mannshoher Zapfen fällt von oben, bei Slow zerspringt der Gegner kurz in Eis und die Zahl ist riesig.
- **Ice Cube:** Der Gegner steckt mitten in der Bewegung in einem Eiswürfel, der dann aufplatzt.
- **Cold Heart:** Eis wächst über die Brust des Helden, Kälte rollt über den Boden zum Gegner.
- **Snowball**
  - *Snowball:* Kleiner Ball, kleine Zahl, ein bisschen lächerlich.
  - *Big Snowball:* Kopfgroßer Ball, der Gegner schüttelt sich.
  - *Huge Snowball:* Der Ball ist so groß wie der Held.
  - *Rolling Hill:* Eine Kugel rollt durchs ganze Bild, darin steckt ein Baum, der Gegner wird überrollt.

**Synergien**

- Cold Breath + Icicle Drop: Slow zuerst, dann der Eiszapfen
- Ice Pick + Poison: Poison Cloud bremst auch: Ice Pick wird stärker
- Ice Cube + Last Light: Eis kauft die Zeit für den langen letzten Schlag

### Area: Silent Lake

Zugefrorener See in blauer Stunde, alte Schiffe stecken schräg im Eis. Nordlicht am Himmel, Schneeflocken ganz nah vor der Kamera.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Snowhare**<br>Weißer Hase mit Schal | 90 Leben<br>36 % Power<br>0,45 s Pause | Quick Jab, Snowball | Der Ball wächst mit jedem Wurf. Kette stören |
| **Ice Fisher**<br>Vermummter Angler mit Laterne | 120 Leben<br>39 % Power<br>0,7 s Pause | Ice Pick, Cold Breath | Bremst den Helden. Sofort-Skills sind davon nicht betroffen |
| **Frozen Sailor**<br>Matrose im Eisblock | 130 Leben<br>40 % Power<br>0,7 s Pause | Blade, Igloo | Baut sich ein Iglu. Unterbrechen oder das Schild zerschlagen |
| Boss: **Lake Queen**<br>Eiskönigin, halb Schiff, halb Frau | 210 Leben<br>46 % Power<br>0,45 s Pause | Ice Pick, Cold Breath, Icicle Drop, Cold Heart | Verlangsamt und lässt dann Icicle Drop fallen. Die lange Ladezeit ist das Fenster |

## Shadow

**Verschwinden, blenden, zuschlagen: Veil macht den nächsten Treffer groß.**

Farben: `#2A2340` `#6D5BD0` `#C9C4F0` `#F2C14E`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Twin Daggers** | 1 Auto<br>2er-Combo | 0,4 / 0,4 s<br>Kraft +1 / +1 | Two quick cuts. A blinded foe takes 3 more. |
| **Night Sip** | 2 Heilung<br>Einzeln | 0,6 s<br>Kraft −2<br>CD 6 s | Hit for 10 and heal 12. From Veil: heal 6 more. |
| **Lost Step** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −2<br>CD 6 s | Veil and a Decoy: next hit +50%, next foe hit misses. |
| **Smoke Vial** | 3/4 Frei<br>Einzeln | 0,5 s<br>Kraft −2<br>CD 5 s | Hit for 10. The next foe move misses. Weak for 3 s. |
| **Last Light** | 3/4 Frei<br>Einzeln | 0,9 s<br>Kraft −5 | Hit for 22. Foes below 35% HP take 24 more. |
| **Long Shadow** | 3/4 Frei<br>Einzeln | 0,7 s<br>Kraft −3 | Hit for 13 and make the foe bleed for 4 seconds.<br>*Passive: Every fight starts with Veil.* |
| **Knife Fan** | 3/4 Frei<br>3er-Combo, bleibt oben | 0,4 / 0,4 / 0,45 s<br>Kraft −1 / −2 / −3 | One knife, two knives, then three every time. |

**Was man beim Treffer sieht**

- **Twin Daggers**
  - *Nick:* Feiner violetter Strich.
  - *Backhand:* Zweiter Strich kreuzt den ersten, das X steht kurz in der Luft.
- **Night Sip:** Der Schatten des Gegners wird kürzer und fließt als dunkler Faden zum Helden.
- **Lost Step:** Der Held wird zur Silhouette mit hellem Rand, neben ihm bleibt ein Schatten stehen.
- **Smoke Vial:** Glas splittert, dunkler Rauch um den Kopf des Gegners. Sein Hieb geht daneben, groß steht MISS da.
- **Last Light:** Das Bild wird schwarz bis auf eine Laterne, ein einziger heller Schnitt. Ein Finale mit doppelter Zahl.
- **Long Shadow:** Der Schatten des Helden wächst über den Boden und sticht von hinten zu.
- **Knife Fan**
  - *One Knife:* Ein Wurfmesser, eine Zahl.
  - *Two Knives:* Zwei Messer, zwei Zahlen.
  - *Three Knives:* Drei Messer stecken im Gegner und fallen erst nach einem Moment heraus.

**Synergien**

- Lost Step + Last Light: Aus dem Veil trifft Last Light am härtesten
- Lost Step + Sunfall: Veil gilt für jeden Schaden, auch für eine kleine Sonne
- Smoke Vial + Falling Glass: Während der Gegner danebenschlägt, bleiben die Decoys stehen

### Area: Dusk Rooftops

Dächer einer alten Stadt kurz nach Sonnenuntergang, violetter Himmel und einzelne Laternen. Wäscheleinen, Katzen, lange Schatten über den Ziegeln.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Pickpocket**<br>Dünne Gestalt mit Halstuch | 90 Leben<br>41 % Power<br>0,45 s Pause | Twin Daggers, Lost Step | Der Schlag nach dem Verschwinden tut weh |
| **Soot Owl**<br>Eule aus Ruß | 110 Leben<br>44 % Power<br>0,6 s Pause | Quick Jab, Smoke Vial | Blendet: der nächste Zug geht daneben. Erst einen billigen Hieb opfern |
| **Lamplighter**<br>Hagerer Mann mit langer Löschstange | 120 Leben<br>45 % Power<br>0,6 s Pause | Twin Daggers, Night Sip | Stiehlt Leben. Schnell kämpfen |
| Boss: **Night Mayor**<br>Schatten mit Zylinder und Amtskette | 200 Leben<br>51 % Power<br>0,35 s Pause | Twin Daggers, Lost Step, Smoke Vial, Last Light | Unter 35 % Leben wird Last Light gefährlich. Vorher heilen oder unterbrechen |

## Illusion

**Sich vervielfachen, Treffer ins Leere laufen lassen und dann alles zerspringen lassen.**

Farben: `#8FE8FF` `#FF8AD8` `#FFF3B0` `#37306B`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Glass Shard** | 1 Auto<br>Einzeln | 0,55 s<br>Kraft +1 | One quick throw. 2 more damage per Decoy you have. |
| **Mirror Tea** | 2 Heilung<br>Einzeln | 0,7 s<br>Kraft −2<br>CD 9 s | Heal 15 and 4 more per Decoy. They stay. |
| **Body Double** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −3<br>CD 9 s | 2 Decoys and Haste for 3 seconds. |
| **Falling Glass** | 3/4 Frei<br>Einzeln | 0,55 s<br>Kraft −3 | Shatters your Decoys: 13 damage for each. |
| **Wrong Door** | 3/4 Frei<br>Einzeln | 0,6 s<br>Kraft −3<br>CD 4 s | Hit for 8. The next foe move misses. Cracks armour. |
| **Grand Mirage** | 3/4 Frei<br>Einzeln | 1 s<br>Kraft −5 | Hit for 24 and leave a Decoy behind.<br>*Passive: Leaves a Decoy every 8 seconds.* |
| **Card Trick** | 3/4 Frei<br>3er-Combo | 0,4 / 0,45 / 0,8 s<br>Kraft −1 / −2 / −3 | Red burns, green poisons, black hits for 22. |

**Was man beim Treffer sieht**

- **Glass Shard:** Scherbe fliegt, jedes Double wirft eine mit.
- **Mirror Tea:** Der Held trinkt, alle Doubles trinken mit, je Double eine kleine grüne Zahl.
- **Body Double:** Der Held teilt sich in drei. Ein Treffer lässt ein Double zersplittern statt ihn.
- **Falling Glass:** Alle Doubles springen in den Gegner und zersplittern, je Double ein Knall und eine Zahl.
- **Wrong Door:** Eine Tür klappt vor dem Gegner auf, er schlägt hindurch und trifft nichts.
- **Grand Mirage:** Ein riesiges Spiegelbild des Helden schlägt mit, nur eines der Bilder war echt.
- **Card Trick**
  - *Red Card:* Rote Karte steckt im Gegner und fängt Feuer.
  - *Green Card:* Grüne Karte zerfließt zu Gift.
  - *Black Card:* Die schwarze Karte dreht sich riesig vor dem Gegner um, dann schneidet sie ihn durch.

**Synergien**

- Body Double + Falling Glass: Zwei Doubles, dann in Scherben
- Card Trick + Flashpoint: Red Card gibt Glut für Flashpoint
- Glass Shard + Lost Step: Auch der Schatten aus Lost Step lässt Glass Shard wachsen

### Area: Glass Fair

Nächtlicher Jahrmarkt aus Spiegeln und buntem Glas, ein stillstehendes Riesenrad. Lichterketten, der Boden spiegelt den Himmel.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Mirror Monkey**<br>Affe mit Spiegelfell | 90 Leben<br>41 % Power<br>0,5 s Pause | Glass Shard, Body Double | Erst die Doubles mit billigen Hieben wegschlagen |
| **Card Shark**<br>Hai im Frack mit Kartendeck | 110 Leben<br>44 % Power<br>0,55 s Pause | Quick Jab, Card Trick | Rot, grün, schwarz: die schwarze Karte ist die große |
| **Ticket Man**<br>Kassierer mit drehbarem Kopf | 120 Leben<br>44 % Power<br>0,65 s Pause | Blade, Wrong Door | Schickt den nächsten Zug ins Leere. Keinen Finisher verschwenden |
| Boss: **Ringmaster**<br>Zirkusdirektor aus Glas mit fünf Spiegelbildern | 200 Leben<br>49 % Power<br>0,4 s Pause | Glass Shard, Mirror Tea, Falling Glass, Grand Mirage | Seine Doubles sind Schutz und Munition. Klein treffen, dann groß |

## Storm

**Den Takt treffen: wer früh beendet, bekommt mehr Schaden, Heilung und Tempo.**

Farben: `#FFE74A` `#6C7BFF` `#1B2447` `#E8F0FF`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Static Touch** | 1 Auto<br>Einzeln | 0,45 s<br>Kraft +1 | One quick jolt. Finished early: 2 more damage. |
| **Warm Rain** | 2 Heilung<br>Einzeln | 0,6 s<br>Kraft −2<br>CD 9 s | Heal 8 and Regen 5. Finished early: heal 6 more. |
| **Skysplitter** | 3/4 Frei<br>3er-Combo | 0,4 / 0,4 / 0,85 s<br>Kraft −1 / −2 / −4 | Three growing bolts. Finished early: 3 more each. |
| **Storm Kite** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −2<br>CD 9 s | Hit for 8. During a big move: interrupt and 8 more.<br>*Passive: Your early finish zone is 5% larger.* |
| **Full Sail** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −2<br>CD 10 s | Haste for 5 seconds and shake off one debuff. |
| **Storm Eye** | 3/4 Frei<br>Einzeln | 0,8 s<br>Kraft −4 | Hit for 17. With Haste on you: 10 more.<br>*Passive: Early finish zaps for 3, every 2 seconds.* |

**Was man beim Treffer sieht**

- **Static Touch:** Kleiner Blitz, früh beendet springt ein zweiter Bogen über.
- **Warm Rain:** Goldener Regen nur über dem Helden, Blumen richten sich auf.
- **Skysplitter**
  - *First Bolt:* Dünner Blitz von oben.
  - *Second Bolt:* Zwei Äste, der Himmel wird hell.
  - *Skysplitter:* Weißes Bild, dann ein Donnerschlag mit Beben, der Gegner raucht.
- **Storm Kite:** Ein Drachen steigt über dem Helden auf und zieht einen Blitz an. Der große Zug des Gegners fährt in ihn hinein und schlägt beim Gegner ein.
- **Full Sail:** Ein Segel bläht sich hinter dem Helden, Mantel und Gras wehen nach vorn, der Ring rast.
- **Storm Eye:** Wolken drehen sich um den Gegner, in der Mitte steht er still, dann schlägt es ein.

**Synergien**

- Storm Kite + Static Touch: Das größere Gate macht jeden zweiten Schlag früh
- Storm Eye + Redline: Mit Haste trifft Storm Eye härter und öfter früh
- Full Sail + Tick Tock: Tempo für die Uhr: schneller Takt, mehr Kraft

### Area: Thunder Mast

Schiffsmasten und Blitzableiter ragen aus einem Wolkenmeer, dazwischen Hängebrücken. Blitze beleuchten die Wolken von innen.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Sparkfly**<br>Libelle mit glühendem Hinterteil | 85 Leben<br>49 % Power<br>0,4 s Pause | Static Touch | Schnell und nervös. Einmal unterbrechen nimmt ihr den Schwung |
| **Deckhand**<br>Matrose mit geblähtem Mantel | 120 Leben<br>52 % Power<br>0,6 s Pause | Blade, Full Sail | Unter Haste kommen seine Züge schneller. Slow hebt das fast auf |
| Boss: **Old Captain**<br>Kapitän mit Wolkenbart und Harpune | 210 Leben<br>60 % Power<br>0,4 s Pause | Static Touch, Warm Rain, Skysplitter, Storm Kite | Blitzt dem Helden in den Finisher. Den dritten Blitz abwehren |

## Clockwork

**Alles hat seine Zeit: aufziehen, warten, im richtigen Schlag alles loslassen.**

Farben: `#D9A441` `#8C5A2B` `#2F4858` `#F5EBD0`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Tick Tock** | 1 Auto<br>2er-Combo | 0,45 / 0,65 s<br>Kraft +2 / +1 | Tick gives 2 energy, Tock hits for 10. |
| **Oil Can** | 2 Heilung<br>Einzeln | sofort<br>Kraft −2<br>CD 8 s | Heal 12. Other cooldowns run 2 seconds shorter. |
| **Wound Spring** | 3/4 Frei<br>4er-Combo | 0,35 / 0,35 / 0,35 / 0,8 s<br>Kraft −1 / −1 / −1 / −3 | Wind up three times for Rage, then let go for 34. |
| **Cuckoo** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −2<br>CD 8 s | Interrupts and hits for 5.<br>*Passive: A small bird pecks for 4 every 6 seconds.* |
| **Turn Back** | 3/4 Frei<br>Einzeln | 0,65 s<br>Kraft −3<br>CD 12 s | Heal 12, cooldowns run 4 seconds shorter, Haste 4. |
| **Pendulum** | 3/4 Frei<br>2er-Combo | 0,75 / 0,95 s<br>Kraft −2 / −3 | Swings left for 16, then right for 30. |
| **Brass Shell** | 3/4 Frei<br>Einzeln | 0,5 s<br>Kraft −2<br>CD 10 s | Shield 16 and Thorns for 3 seconds.<br>*Passive: Every fight starts with Shield 10.* |

**Was man beim Treffer sieht**

- **Tick Tock**
  - *Tick:* Kleines Zahnrad klickt am Gegner, der Kristall füllt sich sichtbar.
  - *Tock:* Ein großes Rad kracht hinein, kurzer Stillstand.
- **Oil Can:** Goldene Tropfen laufen über den Helden, die Uhren auf seinen Tasten springen vor.
- **Wound Spring**
  - *First Turn:* Ein Klick, eine Feder am Helden spannt sich.
  - *Second Turn:* Zweiter Klick, die Feder zittert.
  - *Third Turn:* Dritter Klick, die Feder glüht, alles hält den Atem an.
  - *Release:* Die Feder schnellt durchs ganze Bild, der Gegner fliegt an den Rand und zurück.
- **Cuckoo:** Ein Holzvogel schießt an einer Feder aus dem Nichts, der Ring des Gegners bricht.
- **Turn Back:** Alles läuft für einen Moment rückwärts, dann schnellt der Held vor.
- **Pendulum**
  - *Left Swing:* Ein riesiges Pendel fegt von rechts nach links durch.
  - *Right Swing:* Es kommt zurück, doppelt so schnell, der Gegner wird mitgerissen.
- **Brass Shell:** Messingplatten rasten eine nach der anderen ein, jeder Treffer schlägt Funken zurück.

**Synergien**

- Wound Spring + Oil Can: Aufgezogen und geölt: Release kommt öfter
- Turn Back + Kick: Zurückgedrehte Uhr heißt: noch ein Kick
- Oil Can + Bedrock: Bedrock ist schneller wieder da

### Area: Midnight Tower

Im Inneren eines Uhrturms, haushohe Messingzahnräder drehen sich langsam. Mondlicht fällt durch das Zifferblatt und wirft Zahlen auf den Boden.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Windup**<br>Blechsoldat mit Schlüssel im Rücken | 100 Leben<br>46 % Power<br>0,6 s Pause | Tick Tock, Wound Spring | Zieht sich dreimal auf. Nach dem dritten Klick muss die Abwehr sitzen |
| **Cuckoo Bird**<br>Holzvogel mit Federhals | 100 Leben<br>46 % Power<br>0,55 s Pause | Quick Jab, Cuckoo | Ruft im festen Takt. Lange Züge zwischen die Rufe legen |
| **Polisher**<br>Putzmaschine mit Bürstenarmen | 120 Leben<br>48 % Power<br>0,65 s Pause | Tick Tock, Brass Shell, Oil Can | Startet mit Schild. Erst kleine Treffer |
| Boss: **The Timekeeper**<br>Uhrwerk in Menschengestalt, Pendel statt Herz | 220 Leben<br>56 % Power<br>0,4 s Pause | Tick Tock, Wound Spring, Pendulum, Cuckoo | Zwei große Züge, ein fester Takt. Mitzählen lohnt sich |

## Mesmer

**Nicht selbst schlagen, sondern den Gegner für jeden Zug bezahlen lassen.**

Farben: `#B455E6` `#FF9AD5` `#3A1550` `#F6E7FF`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Violet Whip** | 1 Auto<br>3er-Combo | 0,5 / 0,5 / 0,75 s<br>Kraft +1 / +1 / +2 | Three lashes. The last one adds 1 Hex. |
| **Mind Sip** | 2 Heilung<br>Einzeln | 0,75 s<br>CD 10 s | Steal 3 energy and heal 18. |
| **Hush** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −2<br>CD 8 s | Interrupts. Stopping a big move gives 4 energy. |
| **Bad Echo** | 3/4 Frei<br>Einzeln | 0,65 s<br>Kraft −3 | 3 Hex: each foe move costs it 6 HP. |
| **Stage Fright** | 3/4 Frei<br>Einzeln | 0,5 s<br>Kraft −3 | Hit for 10. During a big move: 24 more and Weak. |
| **Unpaid Debt** | 3/4 Frei<br>Einzeln | 0,9 s<br>Kraft −4 | Hit for 16. Uses up all Hex: 10 more for each. |
| **Cold Applause** | 3/4 Frei<br>Einzeln | 0,6 s<br>Kraft −2 | Hit for 8, remove a buff, slow for 4 seconds.<br>*Passive: Interrupting a foe gives you 3 energy.* |

**Was man beim Treffer sieht**

- **Violet Whip**
  - *Tease:* Violette Schleife streift den Gegner.
  - *Tug:* Die Schleife zieht den Gegner einen halben Schritt heran.
  - *Knot:* Das Band knotet sich um den Gegner, ein Zeichen bleibt haften.
- **Mind Sip:** Drei Punkte lösen sich vom Kopf des Gegners und wandern in den Kristall des Helden.
- **Hush:** Totale Stille: Farben weg für einen Moment, der Zug des Gegners fällt lautlos in Scherben.
- **Bad Echo:** Drei Zeichen kreisen um den Gegner. Bei jedem seiner Züge platzt eines in seinem Gesicht.
- **Stage Fright:** Ein Scheinwerfer geht an. Im großen Zug erwischt, erstarrt der Gegner und die Zahl füllt das Bild.
- **Unpaid Debt:** Alle Zeichen fliegen ab, drehen um und schlagen nacheinander ein.
- **Cold Applause:** Zwei bleiche Hände klatschen um den Gegner, ein Buff zerplatzt wie Seifenblase.

**Synergien**

- Violet Whip + Unpaid Debt: Die Peitsche verhext, Unpaid Debt treibt die Schulden ein
- Hush + Cold Applause: Jedes Unterbrechen bringt 3 Kraft zurück
- Bad Echo + Bramble Coat: Hex und Thorns strafen denselben Zug

### Area: The Mute Opera

Verfallenes Opernhaus, rote Vorhänge in Fetzen, violettes Bühnenlicht von unten. Im Saal sitzen leere Masken auf den Stühlen.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Usher**<br>Platzanweiser mit weißer Maske | 100 Leben<br>41 % Power<br>0,55 s Pause | Violet Whip | Verhext. Wenige große Züge sind besser als viele kleine |
| **Prompter**<br>Kopf im Souffleurkasten | 110 Leben<br>42 % Power<br>0,55 s Pause | Quick Jab, Hush, Mind Sip | Stiehlt Kraft und unterbricht. Kraft nicht horten |
| **Understudy**<br>Puppe im Kostüm der Diva | 120 Leben<br>43 % Power<br>0,65 s Pause | Blade, Stage Fright | Bestraft den Finisher des Helden. Lieber kleine Züge |
| Boss: **The Diva**<br>Sängerin ohne Mund im violetten Kleid | 210 Leben<br>49 % Power<br>0,4 s Pause | Violet Whip, Bad Echo, Unpaid Debt, Cold Applause | Drei Zeichen am Helden, dann Unpaid Debt. Abschütteln oder unterbrechen |

## Neon

**Immer etwas zu drücken: Sofort-Skills, Tempo, Drohnen und eine große Ladung.**

Farben: `#19F0E0` `#FF2E93` `#FFE14A` `#14122B`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Neon Pistol** | 1 Auto<br>Einzeln | 0,4 s<br>Kraft +1 | Very fast double shots. |
| **Nano Patch** | 2 Heilung<br>Einzeln | sofort<br>Kraft −3<br>CD 10 s | Heal 15 at once.<br>*Passive: Heals 2 every 5 seconds.* |
| **Drone Bay** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −5<br>CD 10 s | Launch 2 drones. They shoot on their own. |
| **EMP** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −3<br>CD 9 s | Interrupts, removes a buff and steals 2 energy. |
| **Redline** | 3/4 Frei<br>Einzeln | sofort<br>CD 12 s | Lose 5 HP. Haste for 5 seconds and 3 energy. |
| **Rail Shot** | 3/4 Frei<br>2er-Combo | 0,5 / 0,95 s<br>Kraft −1 / −5 | Lock on, then fire for 30. With 10 energy: 8 more. |
| **Glitch** | 3/4 Frei<br>Einzeln | 0,45 s<br>Kraft −2<br>CD 4 s | Hit for 12. Finished early: also a Decoy.<br>*Passive: Early finish gives 1 energy, every 3 seconds.* |

**Was man beim Treffer sieht**

- **Neon Pistol:** Zwei türkise Blitze, zwei kleine Zahlen schnell hintereinander.
- **Nano Patch:** Pixel setzen sich am Helden zusammen, ein türkiser Scan läuft einmal über ihn.
- **Drone Bay:** Zwei Drohnen steigen neben dem Helden auf und feuern alle zwei Sekunden sichtbar auf den Gegner.
- **EMP:** Alles Licht geht kurz aus, der Ring des Gegners flackert und erlischt, zwei blaue Punkte fliegen zum Helden.
- **Redline:** Der Held zieht pinke Nachbilder, sein Ring läuft sichtbar schneller.
- **Rail Shot**
  - *Lock On:* Ein Fadenkreuz rastet auf dem Gegner ein und bleibt stehen.
  - *Rail Shot:* Ein Strahl über die ganze Bildbreite, danach glüht die Bahn nach und der Gegner steht einen Schritt weiter hinten.
- **Glitch:** Das Bild des Gegners verrutscht in Streifen. Früh beendet bleibt ein flackerndes Ebenbild des Helden stehen.

**Synergien**

- Glitch + Rail Shot: Sauberes Timing lädt die Rail Shot nach
- Drone Bay + Parting Howl: Drohnen sind auch nur Helfer: Parting Howl opfert sie
- Redline + Wound Spring: Haste drückt die vier Stufen in kurze Zeit

### Area: Neon Alley

Enge Gasse im Regen, übereinander gestapelte Leuchtreklamen spiegeln sich in Pfützen. Dampf aus Gullys, dahinter Hochhäuser mit tausend Fenstern.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Scrapcat**<br>Streunende Katze aus Blech mit Leuchtaugen | 90 Leben<br>42 % Power<br>0,4 s Pause | Neon Pistol | Schießt schnell und schwach. Schild hält das lange aus |
| **Doorman**<br>Breiter Türsteher mit Visier | 130 Leben<br>45 % Power<br>0,7 s Pause | Blade, Drone Bay | Seine Drohnen treffen weiter, auch wenn er benommen ist |
| **Patchwork**<br>Hackerin mit Kabelhaaren | 110 Leben<br>45 % Power<br>0,55 s Pause | Neon Pistol, Nano Patch, EMP | Stört gern den Ring des Helden. Kurze Züge sind sicherer |
| Boss: **Mainframe**<br>Turm aus Monitoren mit einem einzigen Auge | 210 Leben<br>51 % Power<br>0,35 s Pause | Neon Pistol, Redline, Drone Bay, Rail Shot | Lock On kündigt Rail Shot an. Danach zählt nur noch Abwehr |

## Balance

Rechengröße: 1 Punkt = 1 Schaden. Ein Skill darf wert sein:

- 18 Punkte je Sekunde Ladezeit
- 3 Punkte je Kraft, die er kostet
- 1,5 Punkte je Sekunde Abklingzeit
- ein Passive höchstens 2 Punkte pro Sekunde, es wird vom Knopf abgezogen
- Heilung und Shield zusammen höchstens 2,3 pro Sekunde. Das ist die wichtigste Grenze: Gegner machen nur etwa 3 bis 6 Schaden pro Sekunde

Daraus folgt: Heilung ist groß, aber etwa einmal pro Kampf. Alle Skills liegen im Rahmen (`balance.py`).

Zusätzlich spielt ein simulierter Held ganze Läufe. Zur Eichung lief Blade, Blood, Poison und Kick auf der Green Meadow: 8,5 s je Kampf. Der Go-Test des heutigen Spiels misst dort 8,7 s.

Siege von 20 Läufen, durchschnittlicher Spieler:

| Area | Loadout von heute | Loadout aus dem Set |
|---|---|---|
| Green Meadow | 20 | 20 |
| Cinder Works | 20 | 20 |
| Jungle | 16 | 20 |
| Broken Quarry | 16 | 20 |
| Mosswood | 19 | 20 |
| Graveyard | 19 | 20 |
| Silent Lake | 6 | 20 |
| Dusk Rooftops | 14 | 20 |
| Glass Fair | 9 | 20 |
| Thunder Mast | 20 | 20 |
| Midnight Tower | 1 | 20 |
| The Mute Opera | 9 | 20 |
| Neon Alley | 16 | 17 |

Das passende Set gewinnt fast immer. Die späten Areas sind also noch zu leicht, sobald man gut ausgerüstet ist. Der Regler dafür ist die Power der Gegner.

### Fünf Kombinationen, die das Spiel sprengen könnten

Gemessen: Wie viele immer stärkere Gegner schafft ein Loadout am Stück, ohne Level? Mit Blade, Blood und zwei beliebigen Skills sind es im Mittel 4.

| Loadout | Warum | Ergebnis | Gegenmittel |
|---|---|---|---|
| Stone Maul, Oil Can, Guard, Grave Ward | Zwei Shields lösen sich ab, Oil Can holt sie früher zurück | 19 Gegner, aber 20 s je Kampf | Shield-Grenze von 40 auf 30 |
| Vine Lash, Warm Rain, Ash Cloak, Grave Ward | Shield, Thorns und Burn: der Gegner tötet sich an der Mauer | 19 Gegner, 17 s je Kampf | Burn von Ash Cloak nur alle 4 s |
| Vine Lash, Oil Can, Guard, Turn Back | Zwei Skills verkürzen sich gegenseitig die Abklingzeit | 19 Gegner | Turn Back verkürzt um 3 statt 4 s |
| Tiger Claw, Bear Hug, Body Double, Turn Back | Fast immer steht ein Decoy, dazu läuft Haste | 18 Gegner | Decoy-Grenze von 3 auf 2 |
| Stone Maul, Mind Sip, Bone Pact, Stage Fright | Kraft im Überfluss, jeder große Zug des Gegners kostet ihn 34 Leben und mehr | Boss mit 230 Leben in 9 s, üblich sind 17 s | Stage Fright mit 4 s Abklingzeit |

Lustig starke Builds sind erwünscht. Deshalb sind die Gegenmittel nur Vorschläge: nicht eingebaut und nicht getestet.

## Reihenfolge zum Bauen

Geordnet nach neuen Regeln: Jedes Set braucht möglichst wenig, was der Code noch nicht kann.

| Nr. | Set und Area | Neu im Code | Warum jetzt |
|---|---|---|---|
| 1 | **Basic**<br>Green Meadow, Rang 1, 8 Ebenen | Grundlage: alles, was Basic nutzt | Zusammen mit Fire das erste Paket. Enthält Strike, Poison, Blood und Kick von heute, das Spiel bleibt also spielbar. |
| 2 | **Fire**<br>Cinder Works, Rang 2, 10 Ebenen | `modify`, `damage`, Blind, Burn, Thorns, `always`, `hit_taken` | Größte Wirkung für wenig Regeln und Martins eigenes Beispiel (Ember Fists). |
| 3 | **Wild**<br>Jungle, Rang 2, 10 Ebenen | Combo bleibt oben, Helper | Der Dschungel ist schon im Spiel. Bringt Helfer und die Combo, die oben bleibt. |
| 4 | **Earth**<br>Broken Quarry, Rang 3, 10 Ebenen | nichts | Braucht keine einzige neue Regel mehr, nur Daten und Bilder. |
| 5 | **Forest**<br>Mosswood, Rang 3, 10 Ebenen | `healing` | Fast nur Daten. Gibt den ersten Durchhalte-Stil. |
| 6 | **Ritual**<br>Graveyard, Rang 3, 12 Ebenen | `lose_hp`, Hex, Weak, `low_hp` | Der Friedhof ist schon im Spiel. Helfer sind seit Wild da, jetzt kann man sie opfern. |
| 7 | **Frost**<br>Silent Lake, Rang 4, 10 Ebenen | `damage_taken` | Nur ein neuer Passiv-Wert. Guter Gegenpol zu Fire. |
| 8 | **Shadow**<br>Dusk Rooftops, Rang 4, 10 Ebenen | `hp_below`, Decoy, Veil | Bringt Decoy und Veil. |
| 9 | **Illusion**<br>Glass Fair, Rang 5, 10 Ebenen | Haste | Baut auf Decoy auf, dazu Haste. |
| 10 | **Storm**<br>Thunder Mast, Rang 5, 10 Ebenen | `early`, `gate`, `early_finish` | Nutzt das Timing. Lohnt sich erst, wenn Spieler das Gate beherrschen. |
| 11 | **Clockwork**<br>Midnight Tower, Rang 6, 10 Ebenen | `speed_cooldowns` | Braucht mehrere Skills mit Abklingzeit im Bestand, damit sich das Kürzen lohnt. |
| 12 | **Mesmer**<br>The Mute Opera, Rang 6, 10 Ebenen | `drain_energy`, `strip`, `interrupt` | Ist erst spannend gegen Gegner mit Buffs und großen Zügen. |
| 13 | **Neon**<br>Neon Alley, Rang 7, 12 Ebenen | `energy` | Meiste Sonderregeln, größter optischer Sprung. Gutes Finale. |

## Noch offen

- **Freischalten:** Vorschlag: Jeder Boss-Sieg gibt drei Skills aus dem Set zur Auswahl, einen behält man. Noch nicht entschieden.
- **Defensive Loadouts** halten im Test doppelt so lange durch wie offensive, brauchen aber länger. Das Leben bleibt ja zwischen den Kämpfen erhalten. Ein Bonus für schnelle Siege würde das ausgleichen.
- **Schwächste Skills im Test:** Call Guests, Redline und Bone Pact lohnen sich nur mit dem passenden Partner.
- **Zahlen sind Startwerte.** Der simulierte Spieler plant nicht voraus und unterschätzt Combos aus zwei Skills.
