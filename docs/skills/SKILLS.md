# The Adventures of Tau & Riva: Skills

235 Skills in 40 Sets, 279 Stufen (so viele Bilder), 126 Gegner. Alles baut auf denselben 16 Zuständen auf, deshalb bleibt jeder Skill reine Datei.

Als Erstes bauen: **Basic + Fire**. Die Reihenfolge danach steht am Ende.

Diese Datei entsteht aus `skills.json` (`python3 render.py`). Dort ändern, hier lesen.

## Die vier Slots

| Slot | Regel | Auswahl |
|---|---|---|
| 1 | Autoangriff. Kostet nie etwas, gibt Kraft | 43 |
| 2 | Heilt immer, manchmal mit Schaden. Kosten frei | 46 |
| 3 und 4 | Alles andere | 146 |

- **Combo:** denselben Skill mehrmals hintereinander benutzen. 206 Skills haben keine, 15 haben zwei Stufen, 14 haben drei oder vier.
- **Bleibt oben:** die letzte Stufe wiederholt sich, solange man dranbleibt.
- **Passiv:** 24 Skills wirken schon dadurch, dass sie ausgerüstet sind, und haben trotzdem einen Knopf.
- **Sofort:** 42 Skills laufen ohne Balken, dafür mit Abklingzeit (CD).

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
| **Haste** | Der Balken lädt 30 % schneller. Die längere Zeit gilt. | höchstens 6 s | Nachbilder, der Ring läuft hell voraus. |
| **Rage** | Eigene Treffer machen 6 % mehr Schaden je Stapel. Neues Rage stellt die Uhr zurück. | höchstens 5 Stapel, hält 8 s | Waffe glüht rot, je Stapel heller. |
| **Veil** | Der nächste eigene Treffer macht 50 % mehr Schaden. | höchstens 1 Ladung, hält 6 s | Figur als Silhouette mit hellem Rand. |
| **Decoy** | Der nächste Zug des Gegners, der mich treffen würde, zerstört ein Decoy statt zu wirken. Bleibt, bis es verbraucht ist. | höchstens 3 Stapel | Durchsichtige Doppelgänger hinter der Figur. |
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

### Folgeeffekte

Skills, die Kraft kosten, haben keine Combo. Sie sind ein einzelner Zug und hinterlassen etwas: einen Zustand, einen Passive oder einen Folgeeffekt für den nächsten Zug eines anderen Skills.

| Wartet auf | Welcher Zug ihn auslöst |
|---|---|
| `hit` | Ein Skill, der Schaden macht, nie der Grundangriff |
| `auto` | Der Grundangriff |
| `heal` | Der Heil-Skill |
| `any` | Jeder Skill außer dem Grundangriff. Nur für Wirkungen auf einen selbst, damit ein Zug ohne Ziel nicht verfehlen kann |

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
- Ein Folgeeffekt wartet auf den nächsten Zug eines anderen Skills und kommt zu dessen Wirkung dazu. Passt der Zug nicht, ist er weg. Derselbe Skill erneuert ihn nur. Ein verfehlter Zug verbraucht ihn nicht, das Ende des Kampfs schon.
- Eine Dauerwirkung (lasting) beginnt, wenn der Skill zum ersten Mal wirkt, und hält 20 Sekunden (Gegner 10), auch beim nächsten Gegner. Noch einmal benutzen startet die Zeit neu. Ein Skill hinterlässt einen Folgeeffekt oder eine Dauerwirkung, nie beides.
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

## Basic

**Solide Grundlagen: angreifen, Kraft sammeln, einmal groß ausgeben, den Finisher abwehren.**

Farben: `#F2E8D5` `#FFA437` `#7BE35A` `#FF6AC1`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Blade** | 1 Auto<br>3er-Combo | 0,5 / 0,5 / 0,875 s<br>Kraft +1 / +1 / +3 | Three hits, and the hard last one gives 3 energy. |
| **Quick Jab** | 1 Auto<br>Einzeln | 0,45 s<br>Kraft +1 | One fast punch, 3 stronger if finished early. |
| **Breather** | 2 Heilung<br>Einzeln | sofort<br>CD 14 s | Heal 20 and shake off one debuff.<br>*Next: A hit does 6 more.* |
| **Recovery** | 2 Heilung<br>Einzeln | 0,6 s<br>Kraft −2<br>CD 14 s | Heal 14, then 2 HP each second for 6 seconds.<br>*Passive: Heals 2 every 5 seconds.*<br>*20 seconds: All your healing is 20% stronger.* |
| **Blood** | 2 Heilung<br>Einzeln | 1 s<br>Kraft −4<br>CD 5 s | Hit for 10, heal 12 and make the foe bleed for 4 seconds.<br>*Next: A hit on a bleeding foe heals 12.* |
| **Poison** | 3/4 Frei<br>Einzeln | 0,9 s<br>Kraft −3 | Give the foe 4 Poison and slow it for 2 seconds.<br>*Next: A hit does 3 more for each Poison.* |
| **Kick** | 3/4 Frei<br>Einzeln | sofort<br>CD 8 s | Interrupts and dazes the foe.<br>*Next: A hit does 8 more.* |
| **Guard** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −2<br>CD 9 s | Shield 16, or 26 against a big move, which gives 2 energy back.<br>*Next: A hit does 10 more.* |
| **Heavy Swing** | 3/4 Frei<br>Einzeln | 1 s<br>Kraft −4 | One huge blow for 30 that cracks the armor.<br>*20 seconds: Basic attacks do 3 more.* |
| **Big Shout** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −1<br>CD 10 s | Gain 3 Rage and hit much harder for 8 seconds.<br>*Passive: Every fight starts with 1 Rage.*<br>*20 seconds: You deal 15% more damage.* |
| **Barbed Edge** | 3/4 Frei<br>Einzeln | 0,6 s<br>Kraft −3 | Hit for 10, or for 20 if the foe bleeds.<br>*Passive: Basic attacks make the foe bleed for 2 seconds.* |

**Was man beim Treffer sieht**

- **Blade**
  - *Strike:* Schräger Schnitt über den Gegner, kleine Funken, er zuckt.
  - *Snap:* Gerader Stich, eine Lichtspitze tritt hinten aus dem Gegner.
  - *Final Blow:* Der Schlag wirft den Gegner einen Schritt zurück, der Boden bebt, die Zahl ist doppelt so groß.
- **Quick Jab:** Faust und weißer Stern am Kinn, der Kopf ruckt zurück.
- **Breather:** Der Held atmet sichtbar aus, Blumen zu seinen Füßen gehen auf, ein Debuff fällt als grauer Tropfen ab.
- **Recovery:** Ein grüner Lichtkreis steigt am Helden hoch, danach öffnet sich jede Sekunde ein Blütenblatt.
- **Blood:** Ein roter Schnitt, einzelne Tropfen fallen im Takt der Blutung. Der nächste Treffer zieht einen roten Strahl zum Helden.
- **Poison:** Eine grüne Wolke hüllt den Gegner ein, drei Blumen werden grün. Der nächste Treffer lässt sie aufleuchten.
- **Kick:** Der Ring des Gegners zerspringt, sein Zeichen fällt zu Boden, Sterne kreisen über ihm.
- **Guard:** Ein runder Schild klappt vor dem Helden auf. Der Treffer prallt mit einem Ton ab, die Schildzahl sinkt.
- **Heavy Swing:** Kurzer Stillstand beim Treffer, der Gegner rutscht weit zurück, ein Riss bleibt auf ihm sichtbar.
- **Big Shout:** Schallwelle vom Helden, das Gras legt sich flach, seine Klinge glüht rot.
- **Barbed Edge:** Die Klinge reißt rückwärts heraus. Blutet der Gegner, springt eine zweite, rote Zahl heraus.

**Synergien**

- Poison + Ember Fists: Der erste Hieb nach Poison trifft je Stapel härter
- Barbed Edge + Blood: Barbed Edge hält die Wunde offen, so heilt der Treffer nach Blood sicher
- Big Shout + Heavy Swing: Rage zuerst, dann der schwere Schlag

### Area: Green Meadow

Lichtung im Abendlicht mit hohem Gras und Blumen, Sonnenstrahlen fallen schräg durch alte Laubbäume. Warm, freundlich, wie heute im Spiel.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Hopper**<br>Grüner Grashüpfer auf den Hinterbeinen | 100 Leben<br>25 % Power<br>0,7 s Pause | Blade | Nur Angriffe mit langen Pausen: zum Lernen des Takts |
| **Blue Hopper**<br>Blauer Hüpfer mit Blattschild | 125 Leben<br>30 % Power<br>0,6 s Pause | Quick Jab, Guard | Schützt sich kurz. Große Treffer erst nach dem Schild |
| **Dandelion**<br>Pusteblume mit Gesicht, hält vor jedem Windstoß die Luft an | 95 Leben<br>24 % Power<br>0,9 s Pause | Quick Jab, Heavy Swing | Wartet lange und schlägt dann groß zu: unterbrechen |
| **Garden Gnome**<br>Gartenzwerg mit Spaten, bewegt sich nur, wenn keiner hinsieht | 110 Leben<br>24 % Power<br>0,7 s Pause | Blade, Breather | Holt einmal tief Luft und heilt sich: vorher Druck machen |
| Boss: **Locust**<br>Große Heuschrecke mit Dornenarmen | 190 Leben<br>30 % Power<br>0,4 s Pause | Blade, Poison, Heavy Swing | Sammelt Kraft für Poison. Der Moment für Kick oder Guard |

## Fire

**Das Feuer am Leben halten und im richtigen Moment hochgehen lassen.**

Farben: `#FF5A1F` `#FFB52E` `#7A1E12` `#2B1A1E`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Ember Fists** | 1 Auto<br>2er-Combo | 0,55 / 0,65 s<br>Kraft +1 / +1 | Two punches that each add 1 Burn.<br>*Passive: You deal 10% more damage to burning foes.* |
| **Sear Shut** | 2 Heilung<br>Einzeln | 0,75 s<br>Kraft −2<br>CD 9 s | Heal 18, or 24 if the foe burns.<br>*Next: A basic attack hits for 10 more.* |
| **Kindling** | 3/4 Frei<br>Einzeln | 0,9 s<br>Kraft −4 | Hit for 14 and add 3 Burn.<br>*Link: A poisoned foe takes 8 more.*<br>*Next: A hit adds 2 more Burn.* |
| **Flashpoint** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −2<br>CD 7 s | Uses up all Burn and does 9 damage for each.<br>*Link: Interrupts at 3 Burn.*<br>*Next: The embers stay, so a hit adds 1 Burn.* |
| **Heat Haze** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −3<br>CD 10 s | The foe burns, and its next move misses.<br>*Next: A hit does 8 more.* |
| **Sunfall** | 3/4 Frei<br>Einzeln | 1,25 s<br>Kraft −6 | Call down a small sun for 42 damage and 2 Burn.<br>*20 seconds: The sun hits for 4 every 2 seconds.* |
| **Ash Cloak** | 3/4 Frei<br>Einzeln | 0,6 s<br>Kraft −3<br>CD 9 s | Shield 16 and Thorns for 4 seconds.<br>*Passive: Whoever hits you gets 1 Burn.*<br>*20 seconds: Whoever hits you takes 6.* |
| **Bonfire** | 3/4 Frei<br>Einzeln | 1,1 s<br>Kraft −5 | Hit for 20, and 6 more for each Burn.<br>*Passive: Basic attacks add 1 Burn, every 2 seconds.* |

**Was man beim Treffer sieht**

- **Ember Fists**
  - *Hot Jab:* Faustabdruck glimmt auf dem Gegner nach, eine Flamme mehr sitzt auf ihm.
  - *Hot Cross:* Zweiter Abdruck, die Flammen schlagen höher.
- **Sear Shut:** Funken fliegen vom Gegner zum Helden, eine Wunde schließt sich mit Zischen und Dampf.
- **Kindling:** Eine Feuersäule verschluckt den Gegner, Glut bleibt am Boden liegen. Der nächste Treffer wirbelt sie auf.
- **Flashpoint:** Alle Flammen ziehen sich zu einem Punkt zusammen, dann Knall mit weißem Ring und einer großen Zahl.
- **Heat Haze:** Die Luft vor dem Gegner flimmert, sein nächster Hieb geht sichtbar neben dem Helden ins Leere.
- **Sunfall:** Es wird dunkel, die Kugel fällt von oben ein, Einschlag mit Beben und brennendem Krater.
- **Ash Cloak:** Asche wirbelt um den Helden und verdichtet sich zum Mantel, Angreifer bekommen Funken ab.
- **Bonfire:** Ein Holzstoß flammt unter dem Gegner auf und brennt weiter.

**Synergien**

- Ember Fists + Flashpoint: Jeder Schlag legt Glut nach, Flashpoint kassiert sie
- Ash Cloak + Bedrock: Wer in den Stein schlägt, verbrennt sich
- Flashpoint + Card Trick: Red Card zündet an, Flashpoint sprengt

### Area: Cinder Works

Verlassene Gießerei am Rand eines Lavafelds, umgestürzte Schmelzkessel, orange Glut in den Rissen im Boden. Asche fällt wie Schnee, dahinter schwarze Schornsteine.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Wick**<br>Kleiner Kerzengeist mit Dochtfrisur | 115 Leben<br>32 % Power<br>0,55 s Pause | Ember Fists | Brennt den Helden an. Lässt man ihn gewähren, wächst die Glut |
| **Bellows**<br>Wandelnder Blasebalg auf drei Beinen | 150 Leben<br>34 % Power<br>0,7 s Pause | Quick Jab, Kindling | Pumpt Kraft für Kindling: vorher unterbrechen, dann bleibt auch die Glut aus |
| **Slagback**<br>Schildkröte aus erstarrter Schlacke | 165 Leben<br>34 % Power<br>0,8 s Pause | Blade, Ash Cloak | Wer ihn schlägt, brennt. Große Einzeltreffer statt vieler kleiner |
| **Toast**<br>Scheibe Toast mit Butter, springt immer eine Sekunde zu früh | 100 Leben<br>28 % Power<br>0,45 s Pause | Ember Fists, Kindling | Schnell, hält aber wenig aus |
| Boss: **Foundry Mother**<br>Riesiger lebender Schmelzkessel mit Ofentür als Maul | 250 Leben<br>39 % Power<br>0,4 s Pause | Ember Fists, Kindling, Flashpoint, Sunfall | Sammelt Glut für Flashpoint. Debuffs abschütteln, bevor sie zündet |

## Wild

**Das Rudel jagt: Beute bluten lassen, wilder werden, zubeißen.**

Farben: `#E08A2E` `#7A4B2A` `#F4E3B2` `#B3261E`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Tiger Claw** | 1 Auto<br>3er-Combo, bleibt oben | 0,5 / 0,5 / 0,5 s<br>Kraft +1 / +1 / +1 | Three claws, each stronger, and the last makes the foe bleed. |
| **Bear Hug** | 2 Heilung<br>Einzeln | 0,9 s<br>Kraft −3<br>CD 7 s | Squeeze for 14 and heal 15.<br>*Link: On a poisoned foe you heal 6 more.*<br>*Next: A hit does 8 more.* |
| **Two Wolves** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −3<br>CD 10 s | Call 2 wolves.<br>*20 seconds: The pack bites for 3 every 2 seconds.* |
| **Croc Bite** | 3/4 Frei<br>Einzeln | 0,8 s<br>Kraft −4 | Bite for 26, or for 42 if the foe bleeds.<br>*Link: With Rage you bite for 10 more.*<br>*Next: A heal restores 10 more.* |
| **Ape Roar** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −3<br>CD 9 s | Interrupts and gives you 2 Rage.<br>*20 seconds: You take 12% less damage.* |
| **Viper Kiss** | 3/4 Frei<br>Einzeln | 0,4 s<br>Kraft −2 | A fast bite for 7 that adds 1 Poison.<br>*20 seconds: Basic attacks add 1 Poison, every 5 seconds.*<br>*Link: At 3 Poison on the foe it heals you for 3.* |
| **Turtle Shell** | 3/4 Frei<br>Einzeln | 0,45 s<br>Kraft −2<br>CD 10 s | Shield 16 and Thorns for 3 seconds.<br>*Passive: When hit, gain Shield 2, every 6 seconds.*<br>*Next: A hit does 12 more.* |
| **Last Straw** | 1 Auto<br>2er-Combo | 0,5 / 0,6 s<br>Kraft +1 / +2 | Two hits, and the second one gives 2 energy.<br>*Passive: You deal 60% more damage below 40% HP.* |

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
- **Last Straw**
  - *First Straw:* Schneller Hieb mit einem Halm.
  - *Last Straw:* Der Halm bricht, der Gegner auch fast.

**Synergien**

- Tiger Claw + Croc Bite: Die Kralle öffnet die Wunde, das Krokodil beißt hinein
- Ape Roar + Knife Fan: Rage zählt für jedes Messer
- Viper Kiss + Poison: Schlangengift macht den Treffer nach Poison größer

### Area: Jungle

Dichter Dschungel am Morgen, Lianen, große Blätter und ein ferner Wasserfall. Goldenes Licht zwischen Schatten, Augenpaare im Dunkeln.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Ape**<br>Grauer Affe mit breiter Brust | 120 Leben<br>34 % Power<br>0,55 s Pause | Quick Jab, Ape Roar | Trommelt sich stark und stört dabei den Ring des Helden |
| **Spider**<br>Haarige Spinne mit Giftzähnen | 120 Leben<br>34 % Power<br>0,55 s Pause | Blade, Viper Kiss | Beißt schnell und oft. Gift abschütteln |
| **Troll**<br>Dicker Troll mit Schildkrötenpanzer | 155 Leben<br>43 % Power<br>0,9 s Pause | Blade, Turtle Shell | Lange Pausen, dicker Panzer. Während der Pause groß zuschlagen |
| **Sloth**<br>Faultier mit sehr langen Armen, schläft im Kampf ein | 140 Leben<br>33 % Power<br>1,3 s Pause | Blade, Croc Bite | Sehr lange Pausen, sehr harte Bisse |
| Boss: **Mantis**<br>Riesige Gottesanbeterin mit Sichelarmen | 240 Leben<br>41 % Power<br>0,35 s Pause | Tiger Claw, Croc Bite, Two Wolves, Ape Roar | Wer blutet, wird gebissen. Blutung abschütteln oder Croc Bite unterbrechen |

## Earth

**Langsam, schwer und hinter Stein: Schild aufbauen und ihn dann dem Gegner an den Kopf werfen.**

Farben: `#B98A4E` `#7D7F86` `#4A3A2E` `#E9D3A3`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Stone Maul** | 1 Auto<br>2er-Combo | 0,9 / 1,1 s<br>Kraft +2 / +2 | Two slow, heavy blows, and the second cracks the armor. |
| **Mud Bath** | 2 Heilung<br>Einzeln | 0,7 s<br>Kraft −2<br>CD 12 s | Heal 18, wash off two debuffs and gain Shield 10.<br>*20 seconds: You take 10% less damage.* |
| **Bedrock** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −3<br>CD 14 s | Shield 22.<br>*Passive: Shield 3 every 8 seconds.* |
| **Rockslide** | 3/4 Frei<br>Einzeln | 1 s<br>Kraft −5 | Three rocks hit for 9 each and slow for 3 seconds.<br>*Next: A hit on a slowed foe cracks its armor twice.* |
| **Heavy Foot** | 3/4 Frei<br>Einzeln | 0,6 s<br>Kraft −3<br>CD 5 s | Interrupts, hits for 18 and cracks the armor.<br>*Next: A hit does 10 more.* |
| **Shield Crash** | 3/4 Frei<br>Einzeln | 0,6 s<br>Kraft −2<br>CD 4 s | Hit for 20 and 1 more for each point of Shield.<br>*Next: Any other skill gives you Shield 6.* |
| **Shield Ram** | 3/4 Frei<br>Einzeln | 0,7 s<br>Kraft −3<br>CD 6 s | Hit for 6, and 1 more for each point of Shield.<br>*Passive: Every hit you take gives you Shield 1.* |

**Was man beim Treffer sieht**

- **Stone Maul**
  - *Stone Maul:* Dumpfer Einschlag, Steinsplitter, der Gegner sackt ein.
  - *Ground Slam:* Der Hammer trifft den Boden, ein Riss läuft zum Gegner und an ihm hoch.
- **Mud Bath:** Schlamm steigt am Helden hoch, trocknet und bröckelt samt Debuffs ab.
- **Bedrock:** Felsplatten klappen rund um den Helden hoch. Treffer schlagen Stücke heraus.
- **Rockslide:** Der Hang kommt herunter: drei Einschläge mit Beben, der Gegner steckt bis zu den Knien im Geröll.
- **Heavy Foot:** Der ganze Bildschirm rüttelt, der Gegner verliert den Stand und sein Zeichen fällt.
- **Shield Crash:** Der ganze Schild löst sich vom Helden und kracht als ein Block in den Gegner.
- **Shield Ram:** Der Schild voran, der Gegner rutscht einen Schritt zurück.

**Synergien**

- Bedrock + Shield Crash: Bedrock macht 26 Schild, Crash wirft ihn
- Stone Maul + Heavy Swing: Risse sammeln, dann der große Schlag
- Shield Crash + Guard: Auch Guard ist Munition für Shield Crash

### Area: Broken Quarry

Aufgegebener Steinbruch in Ocker und Grau, Holzkräne über tiefen Terrassen. Staub in der Luft, schwebende Felsbrocken über dem Abgrund.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Pebbler**<br>Kiesel mit Armen und schlechter Laune | 120 Leben<br>42 % Power<br>0,6 s Pause | Quick Jab, Rockslide | Der Steinschlag ist sein großer Zug. Bis dahin Kick aufheben |
| **Mudling**<br>Schlammklumpen mit zwei Augen | 155 Leben<br>42 % Power<br>0,75 s Pause | Blade, Mud Bath | Heilt sich langsam. Mud Bath unterbrechen |
| **Brick**<br>Ziegel mit Dach und Schornstein, sucht sein Haus | 145 Leben<br>31 % Power<br>0,7 s Pause | Quick Jab, Heavy Foot | Macht Cracked. Danach nur noch abwehren |
| Boss: **Quarry King**<br>Golem aus Quadern mit einem Kran als Arm | 275 Leben<br>51 % Power<br>0,6 s Pause | Stone Maul, Bedrock, Shield Crash, Heavy Foot | Sein Schild wird zur Waffe. Schild zerschlagen, bevor er ihn wirft |

## Forest

**Wurzeln schlagen und länger durchhalten: Dornen, Heilung und Gift arbeiten von allein.**

Farben: `#3F7D3A` `#A7D65B` `#6B4A2B` `#E8F2C2`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Vine Lash** | 1 Auto<br>2er-Combo | 0,55 / 0,7 s<br>Kraft +1 / +1 | Two lashes, and the second adds 1 Poison. |
| **Sap Drink** | 2 Heilung<br>Einzeln | 0,8 s<br>CD 9 s | Heal 20, then 2 HP each second for 3 seconds.<br>*20 seconds: All your healing is 20% stronger.*<br>*Link: With a Shield you heal 6 more.* |
| **Full Bloom** | 2 Heilung<br>Einzeln | 0,9 s<br>Kraft −1<br>CD 14 s | Heal 22, then 2 HP each second for 3 seconds.<br>*Next: Any other skill heals 8 and grows Thorns.* |
| **Root Grip** | 3/4 Frei<br>Einzeln | 0,5 s<br>Kraft −3<br>CD 6 s | Interrupts, hits for 14 and slows for 4 seconds.<br>*Next: A hit does 10 more.* |
| **Bramble Coat** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −2<br>CD 10 s | Thorns for 6 seconds and Shield 10.<br>*Passive: You grow 1 second of Thorns every 4 seconds.* |
| **Spore Burst** | 3/4 Frei<br>Einzeln | 0,9 s<br>Kraft −4 | Hit for 10 and give the foe 2 Poison.<br>*Next: A hit adds 1 more Poison and slows the foe.* |
| **Old Oak** | 3/4 Frei<br>Einzeln | 1,2 s<br>Kraft −5 | A tree falls for 28, or for 38 if you have Regen.<br>*Passive: All your healing is 15% stronger.* |
| **Drip** | 1 Auto<br>Einzeln | 0,6 s<br>Kraft +1 | Hit for 2 and 1 more for each Poison, then add 1 Poison. |

**Was man beim Treffer sieht**

- **Vine Lash**
  - *Vine Lash:* Eine Ranke peitscht quer durchs Bild, Blätter fliegen.
  - *Thorn Lash:* Die Ranke wickelt sich um den Gegner und lässt einen grünen Dorn stecken.
- **Sap Drink:** Goldener Saft fließt von oben in den Helden, sein Umriss leuchtet nach.
- **Full Bloom:** Eine mannshohe Blüte öffnet sich, eine Lichtwelle läuft über die Wiese. Mit dem nächsten Zug wachsen Dornen.
- **Root Grip:** Wurzeln schießen aus dem Boden und reißen den Gegner aus seinem Zug, sein Ring zerbricht.
- **Bramble Coat:** Ranken wachsen um den Helden. Jeder Treffer auf ihn schickt eine Zahl zum Gegner zurück.
- **Spore Burst:** Der Pilz platzt, grüne Wellen treffen den Gegner. Sporen bleiben in der Luft, bis der nächste Treffer sie aufwirbelt.
- **Old Oak:** Ein Baumstamm kippt quer durchs Bild auf den Gegner, Laub regnet, der Boden bebt.
- **Drip:** Ein einzelner Tropfen fällt und zischt.

**Synergien**

- Full Bloom + Old Oak: Unter Regen schlägt die Eiche härter zu
- Vine Lash + Poison: Vine Lash legt Gift vor, der Treffer nach Poison zählt jeden Stapel
- Bramble Coat + Bad Echo: Der Gegner bezahlt jeden Treffer doppelt

### Area: Mosswood

Uralter Wald mit armdicken Wurzeln und moosigen Steinen, grünes Dämmerlicht. Leuchtende Pilze am Boden, Sporen schweben durch das Bild.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Sprig**<br>Laufender Setzling mit Peitschenranke | 110 Leben<br>39 % Power<br>0,6 s Pause | Vine Lash | Legt langsam Gift auf. Schnell besiegen |
| **Bristle**<br>Igel aus Brombeerranken | 145 Leben<br>42 % Power<br>0,75 s Pause | Quick Jab, Bramble Coat | Solange die Dornen stehen: nur große Treffer |
| **Sporecap**<br>Pilz mit weitem Hut und kleinen Augen | 130 Leben<br>42 % Power<br>0,6 s Pause | Vine Lash, Spore Burst | Nach Spore Burst bringt sein nächster Treffer noch mehr Gift |
| Boss: **Old Stag**<br>Hirsch aus Holz mit einem Geweih voller Laub | 250 Leben<br>48 % Power<br>0,45 s Pause | Vine Lash, Sap Drink, Root Grip, Old Oak | Heilt sich beim Sap Drink und fällt dann mit Old Oak um sich. Beides lässt sich unterbrechen |

## Ritual

**Mit eigenem Leben bezahlen, Geister rufen und sie im richtigen Moment opfern.**

Farben: `#7FE0C3` `#E6E1CF` `#5B3A6B` `#1D2A2E`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Grave Bell** | 1 Auto<br>Einzeln | 0,8 s<br>Kraft +2 | One slow toll, 3 stronger with a Helper beside you. |
| **Spirit Meal** | 2 Heilung<br>Einzeln | 0,7 s<br>CD 12 s | Heal 20 and 9 more for each Helper, who then leaves.<br>*Next: Any other skill gives 3 more energy.* |
| **Call Guests** | 3/4 Frei<br>Einzeln | 0,7 s<br>Kraft −2 | Call 2 Helpers.<br>*20 seconds: A new Helper comes every 4 seconds.* |
| **Bone Pact** | 3/4 Frei<br>Einzeln | sofort<br>CD 9 s | Lose 3 HP to gain 5 energy and 2 Rage.<br>*20 seconds: You deal 20% more damage.*<br>*Link: With Rage you also get Shield 10.* |
| **Parting Howl** | 3/4 Frei<br>Einzeln | 0,9 s<br>Kraft −3 | Hit for 19 and 14 more for each Helper, who then leaves.<br>*Next: A hit calls one Helper back.* |
| **Grave Ward** | 3/4 Frei<br>Einzeln | 0,6 s<br>Kraft −3<br>CD 9 s | Hit for 10, weaken the foe for 4 seconds and gain Shield 16.<br>*Passive: Once per fight, below 30% HP, you gain Shield 16.*<br>*Next: A hit heals 4.* |
| **Wailing Urn** | 3/4 Frei<br>Einzeln | 0,7 s<br>Kraft −3 | Hit for 8 and add 2 Hex.<br>*20 seconds: The urn adds 1 Hex every 5 seconds.* |
| **Full House** | 3/4 Frei<br>Einzeln | 0,6 s<br>Kraft −3<br>CD 7 s | Hit for 12 and 8 more for each Helper, then call two. |

**Was man beim Treffer sieht**

- **Grave Bell:** Ein Klangring rollt über den Gegner, Helfer leuchten mit auf.
- **Spirit Meal:** Die Geister fliegen in den Helden, je Geist eine grüne Zahl.
- **Call Guests:** Zwei türkise Lichter steigen aus dem Boden und kreisen um den Helden. Beim nächsten Treffer kommt ein drittes dazu.
- **Bone Pact:** Eine Blume des Helden verwelkt, fünf Splitter fliegen in den Kristall und füllen ihn.
- **Parting Howl:** Alle Geister rasen nacheinander durch den Gegner, je Geist ein Einschlag und eine Zahl.
- **Grave Ward:** Ein Grabstein fährt vor dem Helden hoch, der Gegner wird blass und kleiner.
- **Wailing Urn:** Der Deckel springt auf, zwei violette Zeichen kleben am Gegner und schlagen bei jedem seiner Züge zu.
- **Full House:** Alle Helfer springen zugleich los.

**Synergien**

- Call Guests + Parting Howl: Zwei Gäste rufen, mit einem Treffer den dritten, dann alle auf einmal
- Parting Howl + Drone Bay: Auch Drohnen lassen sich opfern
- Bone Pact + Heavy Swing: Kraft aus dem Nichts für große Schläge

### Area: Graveyard

Nebliger Friedhof bei Vollmond, schiefe Grabsteine und eine kleine Kapelle mit offenem Dach. Türkise Lichter schweben zwischen den Gräbern.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Zombie**<br>Schlurfender Toter mit grüner Haut | 150 Leben<br>28 % Power<br>0,65 s Pause | Blade, Poison | Langsam, aber der Treffer nach Poison tut weh |
| **Ghoul**<br>Hagerer Leichenfresser mit Glocke | 150 Leben<br>28 % Power<br>0,55 s Pause | Grave Bell, Blood | Blood unterbrechen, sonst heilt auch sein nächster Treffer |
| **Phantom**<br>Durchscheinendes Hemd mit Gesicht | 150 Leben<br>28 % Power<br>0,55 s Pause | Grave Bell, Call Guests | Ruft Gäste. Je länger der Kampf, desto voller der Raum |
| Boss: **Lich**<br>Gekröntes Skelett im violetten Mantel | 290 Leben<br>32 % Power<br>0,3 s Pause | Grave Bell, Call Guests, Parting Howl, Wailing Urn | Opfert seine Geister in einem Schlag. Drei Lichter um ihn heißen: jetzt abwehren |

## Frost

**Den Gegner einfrieren, bis er kaum noch zum Zug kommt, und ihn dann zerbrechen.**

Farben: `#BFEFFF` `#5AA9E6` `#1F3A5F` `#FFFFFF`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Ice Pick** | 1 Auto<br>Einzeln | 0,65 s<br>Kraft +1 | One solid hit, 3 stronger on a slowed foe. |
| **Igloo** | 2 Heilung<br>Einzeln | 0,9 s<br>CD 16 s | Rest inside, heal 24 and gain Shield 12.<br>*20 seconds: You take 10% less damage.* |
| **Cold Breath** | 3/4 Frei<br>Einzeln | 0,75 s<br>Kraft −3<br>CD 6 s | Hit for 21, slow for 4 seconds and weaken for 2 seconds.<br>*Next: A hit gives you Shield 8.* |
| **Icicle Drop** | 3/4 Frei<br>Einzeln | 0,9 s<br>Kraft −4 | Hit for 20, or for 34 if the foe is slowed.<br>*Next: A hit slows the foe for 3 seconds.* |
| **Ice Cube** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −3<br>CD 9 s | Interrupts, hits for 6 and slows for 5 seconds.<br>*Next: A hit does 10 more.* |
| **Cold Heart** | 3/4 Frei<br>Einzeln | 0,6 s<br>Kraft −3<br>CD 9 s | Hit for 6, slow the foe for 4 seconds and gain Shield 18.<br>*Passive: Slowed foes deal 10% less damage to you.* |
| **Snowball** | 3/4 Frei<br>Einzeln | 1 s<br>Kraft −4 | A huge snowball hits for 22 and slows for 2 seconds.<br>*Next: It rolls back with a hit and does 8 more.* |

**Was man beim Treffer sieht**

- **Ice Pick:** Eissplitter spritzen, auf gebremsten Gegnern bricht eine ganze Platte ab.
- **Igloo:** Schneeblöcke stapeln sich um den Helden, innen glimmt warmes Licht.
- **Cold Breath:** Schneesturm quer durchs Bild, der Gegner stemmt sich dagegen und zittert.
- **Icicle Drop:** Ein mannshoher Zapfen fällt von oben, bei Slow zerspringt der Gegner kurz in Eis und die Zahl ist riesig.
- **Ice Cube:** Der Gegner steckt mitten in der Bewegung in einem Eiswürfel, der dann aufplatzt.
- **Cold Heart:** Eis wächst über die Brust des Helden, Kälte rollt über den Boden zum Gegner.
- **Snowball:** Eine Kugel rollt durchs ganze Bild, darin steckt ein Baum, der Gegner wird überrollt. Beim nächsten Treffer kommt sie zurück.

**Synergien**

- Cold Breath + Icicle Drop: Slow zuerst, dann der Eiszapfen
- Ice Pick + Poison: Poison bremst auch: Ice Pick wird stärker
- Ice Cube + Last Light: Eis kauft die Zeit für den langen letzten Schlag

### Area: Silent Lake

Zugefrorener See in blauer Stunde, alte Schiffe stecken schräg im Eis. Nordlicht am Himmel, Schneeflocken ganz nah vor der Kamera.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Snowhare**<br>Weißer Hase mit Schal | 110 Leben<br>36 % Power<br>0,45 s Pause | Quick Jab, Snowball | Die Kugel kommt mit dem nächsten Treffer zurück. Früh unterbrechen |
| **Ice Fisher**<br>Vermummter Angler mit Laterne | 145 Leben<br>39 % Power<br>0,7 s Pause | Ice Pick, Cold Breath | Bremst den Helden. Sofort-Skills sind davon nicht betroffen |
| **Frozen Sailor**<br>Matrose im Eisblock | 155 Leben<br>40 % Power<br>0,7 s Pause | Blade, Igloo | Baut sich ein Iglu. Unterbrechen oder das Schild zerschlagen |
| **Penguin**<br>Pinguin mit Schaufel, räumt Wege, wo keiner geht | 135 Leben<br>29 % Power<br>0,8 s Pause | Blade, Cold Heart | Selten, aber schwer. Die Pausen nutzen |
| Boss: **Lake Queen**<br>Eiskönigin, halb Schiff, halb Frau | 250 Leben<br>46 % Power<br>0,45 s Pause | Ice Pick, Cold Breath, Icicle Drop, Cold Heart | Verlangsamt und lässt dann Icicle Drop fallen. Die lange Ladezeit ist das Fenster |

## Shadow

**Verschwinden, blenden, zuschlagen: Veil macht den nächsten Treffer groß.**

Farben: `#2A2340` `#6D5BD0` `#C9C4F0` `#F2C14E`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Twin Daggers** | 1 Auto<br>2er-Combo | 0,4 / 0,4 s<br>Kraft +1 / +1 | Two quick cuts, each 3 stronger on a blinded foe. |
| **Night Sip** | 2 Heilung<br>Einzeln | 0,6 s<br>Kraft −2<br>CD 8 s | Hit for 10 and heal 12, or 18 if you have Veil.<br>*Next: A hit heals 4 more.* |
| **Lost Step** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −2<br>CD 6 s | Your next hit does 50% more, and the foe's next one misses. |
| **Smoke Vial** | 3/4 Frei<br>Einzeln | 0,5 s<br>Kraft −2<br>CD 5 s | Hit for 10, blind the foe and weaken it for 3 seconds.<br>*Next: A basic attack hits for 8 more.* |
| **Last Light** | 3/4 Frei<br>Einzeln | 0,9 s<br>Kraft −5 | Hit for 20, or for 44 if the foe is below 35% HP.<br>*Next: A basic attack gives 2 more energy.* |
| **Long Shadow** | 3/4 Frei<br>Einzeln | 0,7 s<br>Kraft −3 | Hit for 13 and make the foe bleed for 4 seconds.<br>*Passive: Every fight starts with Veil.* |
| **Knife Fan** | 3/4 Frei<br>Einzeln | 0,45 s<br>Kraft −2 | Throw two knives for 7 each.<br>*Link: On a poisoned foe you heal 5.*<br>*Next: A hit brings two more knives, 6 each.* |

**Was man beim Treffer sieht**

- **Twin Daggers**
  - *Nick:* Feiner violetter Strich.
  - *Backhand:* Zweiter Strich kreuzt den ersten, das X steht kurz in der Luft.
- **Night Sip:** Der Schatten des Gegners wird kürzer und fließt als dunkler Faden zum Helden.
- **Lost Step:** Der Held wird zur Silhouette mit hellem Rand, neben ihm bleibt ein Schatten stehen.
- **Smoke Vial:** Glas splittert, dunkler Rauch um den Kopf des Gegners. Sein Hieb geht daneben, groß steht MISS da.
- **Last Light:** Das Bild wird schwarz bis auf eine Laterne, ein einziger heller Schnitt. Ein Finale mit doppelter Zahl.
- **Long Shadow:** Der Schatten des Helden wächst über den Boden und sticht von hinten zu.
- **Knife Fan:** Zwei Messer, zwei Zahlen. Zwei weitere schweben hinter dem Helden und fliegen beim nächsten Treffer.

**Synergien**

- Lost Step + Last Light: Aus dem Veil trifft Last Light am härtesten
- Lost Step + Sunfall: Veil gilt für jeden Schaden, auch für eine kleine Sonne
- Smoke Vial + Falling Glass: Während der Gegner danebenschlägt, bleiben die Decoys stehen

### Area: Dusk Rooftops

Dächer einer alten Stadt kurz nach Sonnenuntergang, violetter Himmel und einzelne Laternen. Wäscheleinen, Katzen, lange Schatten über den Ziegeln.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Pickpocket**<br>Dünne Gestalt mit Halstuch | 110 Leben<br>41 % Power<br>0,45 s Pause | Twin Daggers, Lost Step | Der Schlag nach dem Verschwinden tut weh |
| **Soot Owl**<br>Eule aus Ruß | 130 Leben<br>44 % Power<br>0,6 s Pause | Quick Jab, Smoke Vial | Blendet: der nächste Zug geht daneben. Erst einen billigen Hieb opfern |
| **Lamplighter**<br>Hagerer Mann mit langer Löschstange | 145 Leben<br>45 % Power<br>0,6 s Pause | Twin Daggers, Night Sip | Stiehlt Leben. Schnell kämpfen |
| Boss: **Night Mayor**<br>Schatten mit Zylinder und Amtskette | 240 Leben<br>51 % Power<br>0,35 s Pause | Twin Daggers, Lost Step, Smoke Vial, Last Light | Unter 35 % Leben wird Last Light gefährlich. Vorher heilen oder unterbrechen |

## Illusion

**Sich vervielfachen, Treffer ins Leere laufen lassen und dann alles zerspringen lassen.**

Farben: `#8FE8FF` `#FF8AD8` `#FFF3B0` `#37306B`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Glass Shard** | 1 Auto<br>Einzeln | 0,55 s<br>Kraft +1 | One quick throw, 2 stronger for each Decoy you have.<br>*Link: A cracked foe takes 3 more.* |
| **Mirror Tea** | 2 Heilung<br>Einzeln | 0,7 s<br>Kraft −2<br>CD 9 s | Heal 19 and 4 more for each Decoy you keep.<br>*Next: A hit does 6 more.* |
| **Body Double** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −3<br>CD 9 s | Gain 2 Decoys and Haste for 3 seconds. |
| **Falling Glass** | 3/4 Frei<br>Einzeln | 0,55 s<br>Kraft −3 | Shatter your Decoys to hit for 4, plus 13 for each.<br>*Next: Any other skill leaves a Decoy.* |
| **Wrong Door** | 3/4 Frei<br>Einzeln | 0,6 s<br>Kraft −3<br>CD 4 s | Hit for 21, blind the foe and crack the armor.<br>*Next: A hit gives you Shield 8.* |
| **Grand Mirage** | 3/4 Frei<br>Einzeln | 1 s<br>Kraft −5 | Hit for 24 and leave a Decoy behind.<br>*Passive: Leaves a Decoy every 8 seconds.* |
| **Card Trick** | 3/4 Frei<br>Einzeln | 0,9 s<br>Kraft −4 | The black card cuts for 14, and the red one adds 2 Burn.<br>*Next: A hit plays the green card and adds 1 Poison.* |

**Was man beim Treffer sieht**

- **Glass Shard:** Scherbe fliegt, jedes Double wirft eine mit.
- **Mirror Tea:** Der Held trinkt, alle Doubles trinken mit, je Double eine kleine grüne Zahl.
- **Body Double:** Der Held teilt sich in drei. Ein Treffer lässt ein Double zersplittern statt ihn.
- **Falling Glass:** Alle Doubles springen in den Gegner und zersplittern, je Double ein Knall und eine Zahl.
- **Wrong Door:** Eine Tür klappt vor dem Gegner auf, er schlägt hindurch und trifft nichts.
- **Grand Mirage:** Ein riesiges Spiegelbild des Helden schlägt mit, nur eines der Bilder war echt.
- **Card Trick:** Die schwarze Karte dreht sich riesig vor dem Gegner um und schneidet ihn, die rote fängt Feuer. Die grüne kommt mit dem nächsten Treffer.

**Synergien**

- Body Double + Falling Glass: Zwei Doubles, dann in Scherben
- Card Trick + Flashpoint: Card Trick gibt Glut für Flashpoint
- Glass Shard + Lost Step: Auch der Schatten aus Lost Step lässt Glass Shard wachsen

### Area: Glass Fair

Nächtlicher Jahrmarkt aus Spiegeln und buntem Glas, ein stillstehendes Riesenrad. Lichterketten, der Boden spiegelt den Himmel.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Mirror Monkey**<br>Affe mit Spiegelfell | 110 Leben<br>41 % Power<br>0,5 s Pause | Glass Shard, Body Double | Erst die Doubles mit billigen Hieben wegschlagen |
| **Card Shark**<br>Hai im Frack mit Kartendeck | 130 Leben<br>44 % Power<br>0,55 s Pause | Quick Jab, Card Trick | Eine Karte fehlt noch: Grün kommt mit dem nächsten Treffer |
| **Ticket Man**<br>Kassierer mit drehbarem Kopf | 145 Leben<br>44 % Power<br>0,65 s Pause | Blade, Wrong Door | Schickt den nächsten Zug ins Leere. Keinen Finisher verschwenden |
| **Rabbit in a Hat**<br>Kaninchen in einem Zylinder, will nicht heraus | 120 Leben<br>27 % Power<br>0,55 s Pause | Quick Jab, Grand Mirage | Spart auf den großen Trick: unterbrechen |
| Boss: **Ringmaster**<br>Zirkusdirektor aus Glas mit fünf Spiegelbildern | 240 Leben<br>49 % Power<br>0,4 s Pause | Glass Shard, Mirror Tea, Falling Glass, Grand Mirage | Seine Doubles sind Schutz und Munition. Klein treffen, dann groß |

## Storm

**Den Takt treffen: wer früh beendet, bekommt mehr Schaden, Heilung und Tempo.**

Farben: `#FFE74A` `#6C7BFF` `#1B2447` `#E8F0FF`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Static Touch** | 1 Auto<br>Einzeln | 0,45 s<br>Kraft +1 | One quick jolt, 2 stronger if finished early. |
| **Warm Rain** | 2 Heilung<br>Einzeln | 0,6 s<br>Kraft −1<br>CD 9 s | Regen for 3 seconds and heal 18, or 24 if finished early.<br>*20 seconds: The early finish zone is 5% larger.* |
| **Skysplitter** | 3/4 Frei<br>Einzeln | 1 s<br>Kraft −5 | Lightning for 25, or for 30 if finished early.<br>*Link: A slowed foe takes 8 more.*<br>*Next: A hit finished early does 10 more.* |
| **Storm Kite** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −2<br>CD 9 s | Hit for 8, or interrupt a big move and hit for 16.<br>*Passive: Your early finish zone is 5% larger.* |
| **Full Sail** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −2<br>CD 10 s | Haste for 5 seconds and shake off one debuff.<br>*20 seconds: An early finish hits for 4, every 2 seconds.* |
| **Storm Eye** | 3/4 Frei<br>Einzeln | 0,8 s<br>Kraft −4 | Hit for 20, or for 30 if you have Haste.<br>*Passive: An early finish zaps for 3, every 2 seconds.* |

**Was man beim Treffer sieht**

- **Static Touch:** Kleiner Blitz, früh beendet springt ein zweiter Bogen über.
- **Warm Rain:** Goldener Regen nur über dem Helden, Blumen richten sich auf.
- **Skysplitter:** Weißes Bild, dann ein Donnerschlag mit Beben, der Gegner raucht und knistert noch.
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
| **Sparkfly**<br>Libelle mit glühendem Hinterteil | 100 Leben<br>49 % Power<br>0,4 s Pause | Static Touch | Schnell und nervös. Einmal unterbrechen nimmt ihr den Schwung |
| **Deckhand**<br>Matrose mit geblähtem Mantel | 145 Leben<br>52 % Power<br>0,6 s Pause | Blade, Full Sail | Unter Haste kommen seine Züge schneller. Slow hebt das fast auf |
| **Weathercock**<br>Wetterhahn, der nie weiß, wohin, und das selbstbewusst | 120 Leben<br>26 % Power<br>0,5 s Pause | Static Touch, Storm Kite | Unterbricht große Züge. Klein bleiben |
| Boss: **Old Captain**<br>Kapitän mit Wolkenbart und Harpune | 250 Leben<br>60 % Power<br>0,4 s Pause | Static Touch, Warm Rain, Skysplitter, Storm Kite | Blitzt dem Helden in den großen Zug. Den Blitz abwehren |

## Clockwork

**Alles hat seine Zeit: aufziehen, warten, im richtigen Schlag alles loslassen.**

Farben: `#D9A441` `#8C5A2B` `#2F4858` `#F5EBD0`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Tick Tock** | 1 Auto<br>2er-Combo | 0,45 / 0,65 s<br>Kraft +2 / +1 | Tick gives 2 energy, and Tock hits for 10. |
| **Oil Can** | 2 Heilung<br>Einzeln | sofort<br>Kraft −2<br>CD 8 s | Heal 14 and take 2 seconds off the other cooldowns.<br>*20 seconds: The early finish zone is 5% larger.*<br>*Link: A burning foe takes 10 damage.* |
| **Wound Spring** | 3/4 Frei<br>Einzeln | 1 s<br>Kraft −5 | Hit for 20 and gain 2 Rage.<br>*Next: A hit does 14 more.* |
| **Cuckoo** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −2<br>CD 8 s | Interrupts and hits for 7.<br>*Passive: A small bird pecks for 4 every 6 seconds.*<br>*Next: A basic attack hits for 8 more.* |
| **Turn Back** | 3/4 Frei<br>Einzeln | 0,65 s<br>Kraft −3<br>CD 12 s | Heal 14, gain Haste for 4 seconds and cut cooldowns by 4 seconds.<br>*Next: Any other skill gives 3 more energy.* |
| **Pendulum** | 3/4 Frei<br>Einzeln | 0,95 s<br>Kraft −4 | Swings for 22.<br>*Next: A hit does 18 more.* |
| **Brass Shell** | 3/4 Frei<br>Einzeln | 0,5 s<br>Kraft −3<br>CD 12 s | Shield 16 and Thorns for 3 seconds.<br>*Passive: Every fight starts with Shield 3.*<br>*Next: A hit does 8 more.* |
| **Steady Hands** | 2 Heilung<br>Einzeln | 0,7 s<br>Kraft −2<br>CD 9 s | Heal 14.<br>*Passive: Every Perfect heals 3.* |

**Was man beim Treffer sieht**

- **Tick Tock**
  - *Tick:* Kleines Zahnrad klickt am Gegner, der Kristall füllt sich sichtbar.
  - *Tock:* Ein großes Rad kracht hinein, kurzer Stillstand.
- **Oil Can:** Goldene Tropfen laufen über den Helden, die Uhren auf seinen Tasten springen vor.
- **Wound Spring:** Die Feder schnellt durchs ganze Bild, der Gegner fliegt an den Rand. Beim nächsten Treffer schnellt sie zurück.
- **Cuckoo:** Ein Holzvogel schießt an einer Feder aus dem Nichts, der Ring des Gegners bricht.
- **Turn Back:** Alles läuft für einen Moment rückwärts, dann schnellt der Held vor.
- **Pendulum:** Ein riesiges Pendel fegt durchs Bild, der Gegner wird mitgerissen. Beim nächsten Treffer kommt es zurück.
- **Brass Shell:** Messingplatten rasten eine nach der anderen ein, jeder Treffer schlägt Funken zurück.
- **Steady Hands:** Zwei Hände werden ganz ruhig, ein leises Ticken, dann ein warmes Licht.

**Synergien**

- Wound Spring + Oil Can: Oil Can holt Zeit, bis die Feder wieder gespannt ist
- Turn Back + Kick: Zurückgedrehte Uhr heißt: noch ein Kick
- Oil Can + Bedrock: Bedrock ist schneller wieder da

### Area: Midnight Tower

Im Inneren eines Uhrturms, haushohe Messingzahnräder drehen sich langsam. Mondlicht fällt durch das Zifferblatt und wirft Zahlen auf den Boden.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Windup**<br>Blechsoldat mit Schlüssel im Rücken | 125 Leben<br>46 % Power<br>0,6 s Pause | Tick Tock, Wound Spring | Lässt die Feder schnellen, und sie kommt zurück. Beide Male muss die Abwehr sitzen |
| **Cuckoo Bird**<br>Holzvogel mit Federhals | 125 Leben<br>46 % Power<br>0,55 s Pause | Quick Jab, Cuckoo | Ruft im festen Takt. Lange Züge zwischen die Rufe legen |
| **Polisher**<br>Putzmaschine mit Bürstenarmen | 150 Leben<br>48 % Power<br>0,65 s Pause | Tick Tock, Brass Shell, Oil Can | Startet mit Schild. Erst kleine Treffer |
| Boss: **The Timekeeper**<br>Uhrwerk in Menschengestalt, Pendel statt Herz | 275 Leben<br>56 % Power<br>0,4 s Pause | Tick Tock, Wound Spring, Pendulum, Cuckoo | Zwei große Züge, ein fester Takt. Mitzählen lohnt sich |

## Mesmer

**Nicht selbst schlagen, sondern den Gegner für jeden Zug bezahlen lassen.**

Farben: `#B455E6` `#FF9AD5` `#3A1550` `#F6E7FF`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Violet Whip** | 1 Auto<br>3er-Combo | 0,5 / 0,5 / 0,75 s<br>Kraft +1 / +1 / +2 | Three lashes that add 1 Hex.<br>*Link: With Rage the last lash does 5 more.* |
| **Mind Sip** | 2 Heilung<br>Einzeln | 0,75 s<br>CD 10 s | Steal 3 energy and heal 18. |
| **Hush** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −2<br>CD 9 s | Interrupts, and stopping a big move gives 4 energy.<br>*Next: A hit does 10 more.* |
| **Bad Echo** | 3/4 Frei<br>Einzeln | 0,65 s<br>Kraft −3 | Put 3 Hex on the foe, so its moves cost it HP.<br>*20 seconds: The echo adds 1 Hex every 5 seconds.* |
| **Stage Fright** | 3/4 Frei<br>Einzeln | 0,5 s<br>Kraft −3 | Hit for 16, or for 40 and Weak during a big move.<br>*20 seconds: You deal 10% more damage.*<br>*Link: Interrupts a burning foe and heals 4.* |
| **Unpaid Debt** | 3/4 Frei<br>Einzeln | 0,9 s<br>Kraft −4 | Hit for 14 and 10 more for each Hex, which is used up.<br>*Next: A hit adds 1 Hex.* |
| **Cold Applause** | 3/4 Frei<br>Einzeln | 0,6 s<br>Kraft −2<br>CD 6 s | Hit for 20, remove a buff and slow for 4 seconds.<br>*Passive: Interrupting a foe gives you 3 energy.*<br>*Next: A hit heals 5.* |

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
| **Usher**<br>Platzanweiser mit weißer Maske | 120 Leben<br>41 % Power<br>0,55 s Pause | Violet Whip | Verhext. Wenige große Züge sind besser als viele kleine |
| **Prompter**<br>Kopf im Souffleurkasten | 130 Leben<br>42 % Power<br>0,55 s Pause | Quick Jab, Hush, Mind Sip | Stiehlt Kraft und unterbricht. Kraft nicht horten |
| **Understudy**<br>Puppe im Kostüm der Diva | 145 Leben<br>43 % Power<br>0,65 s Pause | Blade, Stage Fright | Bestraft den Finisher des Helden. Lieber kleine Züge |
| Boss: **The Diva**<br>Sängerin ohne Mund im violetten Kleid | 250 Leben<br>49 % Power<br>0,4 s Pause | Violet Whip, Bad Echo, Unpaid Debt, Cold Applause | Drei Zeichen am Helden, dann Unpaid Debt. Abschütteln oder unterbrechen |

## Neon

**Immer etwas zu drücken: Sofort-Skills, Tempo, Drohnen und eine große Ladung.**

Farben: `#19F0E0` `#FF2E93` `#FFE14A` `#14122B`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Neon Pistol** | 1 Auto<br>Einzeln | 0,4 s<br>Kraft +1 | Very fast double shots.<br>*Link: Behind a Shield you hit for 2 more.* |
| **Nano Patch** | 2 Heilung<br>Einzeln | sofort<br>Kraft −3<br>CD 12 s | Heal 17 at once.<br>*Passive: Heals 2 every 5 seconds.*<br>*Next: A hit does 6 more.* |
| **Drone Bay** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −3<br>CD 10 s | Launch 2 drones.<br>*20 seconds: The bay fires for 3 every 2 seconds.* |
| **EMP** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −3<br>CD 9 s | Interrupts, removes a buff and steals 2 energy.<br>*Next: A hit does 10 more.* |
| **Redline** | 3/4 Frei<br>Einzeln | sofort<br>CD 12 s | Lose 5 HP to gain 3 energy and Haste for 5 seconds.<br>*20 seconds: You deal 15% more damage.* |
| **Rail Shot** | 3/4 Frei<br>Einzeln | 0,95 s<br>Kraft −5 | Hit for 28, or 38 if you hold 10 energy, and add 2 Cracked.<br>*Next: A basic attack hits for 12 more.* |
| **Glitch** | 3/4 Frei<br>Einzeln | 0,45 s<br>Kraft −2<br>CD 4 s | Hit for 21, and leave a Decoy if finished early.<br>*Passive: An early finish gives 1 energy, every 3 seconds.*<br>*Link: A cracked foe takes 6 more and gives you Shield 8.* |

**Was man beim Treffer sieht**

- **Neon Pistol:** Zwei türkise Blitze, zwei kleine Zahlen schnell hintereinander.
- **Nano Patch:** Pixel setzen sich am Helden zusammen, ein türkiser Scan läuft einmal über ihn.
- **Drone Bay:** Zwei Drohnen steigen neben dem Helden auf und feuern alle zwei Sekunden sichtbar auf den Gegner.
- **EMP:** Alles Licht geht kurz aus, der Ring des Gegners flackert und erlischt, zwei blaue Punkte fliegen zum Helden.
- **Redline:** Der Held zieht pinke Nachbilder, sein Ring läuft sichtbar schneller.
- **Rail Shot:** Ein Strahl über die ganze Bildbreite, danach glüht die Bahn nach. Das Fadenkreuz bleibt bis zum nächsten Treffer stehen.
- **Glitch:** Das Bild des Gegners verrutscht in Streifen. Früh beendet bleibt ein flackerndes Ebenbild des Helden stehen.

**Synergien**

- Glitch + Rail Shot: Sauberes Timing lädt die Rail Shot nach
- Drone Bay + Parting Howl: Drohnen sind auch nur Helfer: Parting Howl opfert sie
- Redline + Wound Spring: Haste und Rage zugleich: der Treffer danach sitzt

### Area: Neon Alley

Enge Gasse im Regen, übereinander gestapelte Leuchtreklamen spiegeln sich in Pfützen. Dampf aus Gullys, dahinter Hochhäuser mit tausend Fenstern.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Scrapcat**<br>Streunende Katze aus Blech mit Leuchtaugen | 115 Leben<br>42 % Power<br>0,4 s Pause | Neon Pistol | Schießt schnell und schwach. Schild hält das lange aus |
| **Doorman**<br>Breiter Türsteher mit Visier | 165 Leben<br>45 % Power<br>0,7 s Pause | Blade, Drone Bay | Seine Drohnen treffen weiter, auch wenn er benommen ist |
| **Patchwork**<br>Hackerin mit Kabelhaaren | 140 Leben<br>45 % Power<br>0,55 s Pause | Neon Pistol, Nano Patch, EMP | Stört gern den Ring des Helden. Kurze Züge sind sicherer |
| Boss: **Mainframe**<br>Turm aus Monitoren mit einem einzigen Auge | 265 Leben<br>51 % Power<br>0,35 s Pause | Neon Pistol, Redline, Drone Bay, Rail Shot | Rail Shot macht verwundbar. Danach zählt nur noch Abwehr |

## Survey

**Genau und geduldig: ein kräftiger Grundzug, ein Helm und ein Hieb, der sich frühes Beenden merkt.**

Farben: `#F2B632` `#E8483C` `#FFF3D0` `#3A2A1C`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Red Pen** | 1 Auto<br>Einzeln | 0,7 s<br>Kraft +1 | One stroke of the red pen for 10. |
| **Lunch Break** | 2 Heilung<br>Einzeln | 1,1 s<br>Kraft +2<br>CD 13 s | Heal 26 and gain 2 energy.<br>*Next: A hit does 6 more.* |
| **Hard Hat** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −2<br>CD 9 s | Shield 18 at once.<br>*Next: A hit does 8 more.* |
| **Paper Weight** | 3/4 Frei<br>Einzeln | 0,6 s<br>Kraft −3 | Drop 17 on the foe and crack the armor.<br>*Next: A hit does 6 more.* |
| **Measured Blow** | 3/4 Frei<br>Einzeln | 0,95 s<br>Kraft −4 | Hit for 24, or for 32 if finished early.<br>*Next: A basic attack hits for 8 more.* |

**Was man beim Treffer sieht**

- **Red Pen:** Ein roter Strich geht quer durch den Gegner, wie durch einen Fehler im Heft.
- **Lunch Break:** Der Held beißt in ein Brot, und für einen Moment ist es ganz ruhig.
- **Hard Hat:** Ein gelber Helm klappt über dem Helden zu, und es macht klonk.
- **Paper Weight:** Ein Briefbeschwerer fällt senkrecht herunter, unter ihm springt der Boden.
- **Measured Blow:** Eine Maßlinie legt sich an den Gegner, dann sitzt der Hieb genau auf dem Strich.

**Synergien**

- Paper Weight + Measured Blow: Erst knacken, dann sitzt der gemessene Hieb
- Red Pen + Heavy Swing: Der starke Grundzug bezahlt den großen Hieb schnell

### Area: The Clean Square

Die Wiese aus dem ersten Gebiet, aus der ein großes Quadrat fehlt. Darunter kariertes Papier, am Rand Koffer und Zollstöcke.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Tape Measure**<br>Ein Maßband auf zwei Beinen, die Zunge ist das Band | 115 Leben<br>34 % Power<br>0,5 s Pause | Red Pen, Paper Weight | Misst ungefragt nach und knackt die Rüstung |
| **Clip**<br>Eine große Büroklammer mit Augenbrauen | 125 Leben<br>34 % Power<br>0,6 s Pause | Red Pen, Hard Hat | Setzt sich den Helm auf, sobald es ernst wird |
| Boss: **The Surveyor**<br>Spannerraupe mit Bauhelm | 235 Leben<br>38 % Power<br>0,5 s Pause | Red Pen, Paper Weight, Measured Blow | Gestreckt trifft er härter, zusammengezogen hält er mehr aus |

## Paint

**Farbe und Papier: eine leise Combo, Wärme und viel Kleingedrucktes.**

Farben: `#D8443C` `#8C8494` `#FFD0A8` `#2A2430`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Wet Paint** | 1 Auto<br>3er-Combo | 0,5 / 0,5 / 0,6 s<br>Kraft +1 / +1 / +2 | Three strokes, and the last one gives 2 energy. |
| **Warm Blanket** | 2 Heilung<br>Einzeln | 0,8 s<br>Kraft −2<br>CD 12 s | Heal 18 and Shield 10.<br>*Next: A hit heals 6.* |
| **Queue Number** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −2<br>CD 8 s | Shield 12 and slow the foe for 4 seconds.<br>*Next: A hit does 6 more.* |
| **Fine Print** | 3/4 Frei<br>Einzeln | 0,9 s<br>Kraft −4 | Hit for 24 with the small print.<br>*Next: A hit does 10 more.* |

**Was man beim Treffer sieht**

- **Wet Paint**
  - *Wet Paint:* Ein breiter roter Strich klatscht auf den Gegner.
  - *Second Coat:* Der zweite Strich kreuzt den ersten.
  - *Last Coat:* Ein ganzer Schwung Farbe, es tropft noch eine Weile.
- **Warm Blanket:** Eine rote Decke legt sich um beide Schultern.
- **Queue Number:** Dem Gegner klebt ein Zettel mit einer Nummer an der Stirn, und er wartet.
- **Fine Print:** Viele winzige Zeilen wickeln sich um den Gegner und ziehen sich zu.

**Synergien**

- Fine Print + Wet Paint: Das Kleingedruckte wirkt nach, und die drei Striche nutzen es sofort aus
- Queue Number + Icicle Drop: Wer wartet, ist langsam, und der Eiszapfen trifft härter

### Area: Grey Alley

Die Neongasse, aber ohne jedes Rot: graue Schilder, Ampeln mit zwei Lichtern und viele Farbeimer.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Paper Stack**<br>Ein wackliger Stapel Papier mit einem Gummiband | 145 Leben<br>34 % Power<br>0,6 s Pause | Wet Paint, Queue Number | Zieht eine Nummer und lässt dich warten |
| Boss: **Miss Beige**<br>Chamäleon in einem beigen Mantel | 240 Leben<br>38 % Power<br>0,45 s Pause | Wet Paint, Warm Blanket, Fine Print | Sie kennt den Skill, der sie zuletzt traf |

## Office

**Ordnung: ablegen, warten lassen und einmal sehr laut stempeln.**

Farben: `#4C8C7C` `#F0DCA8` `#C8503C` `#1E2A28`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Stapler** | 1 Auto<br>Einzeln | 0,6 s<br>Kraft +1 | Two staples for 5 each. |
| **Decaf** | 2 Heilung<br>Einzeln | sofort<br>Kraft −2<br>CD 12 s | Heal 18 at once.<br>*Next: Any other skill gives 2 energy.* |
| **Wrong Form** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −3<br>CD 9 s | Hit for 5, interrupt and slow for 4 seconds.<br>*Next: A hit gives 2 energy.* |
| **Filing Cabinet** | 3/4 Frei<br>Einzeln | 0,7 s<br>Kraft −2<br>CD 9 s | Shield 20 and shake off one debuff.<br>*Next: A hit does 6 more.* |
| **Big Stamp** | 3/4 Frei<br>Einzeln | 1,1 s<br>Kraft −5 | Stamp for 32 and slow the foe for 4 seconds.<br>*Next: A hit does 8 more.* |

**Was man beim Treffer sieht**

- **Stapler:** Klack, klack, zwei helle Klammern stecken im Gegner.
- **Decaf:** Der Held trinkt einen Schluck aus einem Pappbecher, Dampf steigt auf.
- **Wrong Form:** Dem Gegner flattert ein Formular vor die Augen, es ist das falsche.
- **Filing Cabinet:** Ein Schrank schiebt sich vor den Helden, eine Schublade geht auf und wieder zu.
- **Big Stamp:** Ein Schatten wächst über dem Gegner, dann knallt ein Stempel herunter und lässt einen Kreis auf dem Boden.

**Synergien**

- Wrong Form + Big Stamp: Das falsche Formular schafft Zeit für den Stempel
- Big Stamp + Ice Cube: Beide bremsen, der Gegner kommt kaum zum Zug

### Area: Room 101

Ein Büro ohne Ende: gleiche Topfpflanzen, gleiche Lampen, Schränke bis zur Decke und eine Uhr kurz vor Feierabend.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Water Cooler**<br>Ein Wasserspender mit großer blauer Flasche, in der es blubbert, und einem Pappbecher in der Hand | 150 Leben<br>34 % Power<br>0,7 s Pause | Stapler, Decaf | Trinkt sich gesund, solange man ihn plaudern lässt |
| Boss: **The Archivist**<br>Hamster mit Ärmelschonern und vollen Backen | 245 Leben<br>38 % Power<br>0,5 s Pause | Stapler, Decaf, Wrong Form, Big Stamp | Der offene Schrank ist seine Schwäche |

## Parcels

**Sicher verpackt: schnelle Schnitte, Polster und ein sehr schweres Paket.**

Farben: `#C89A5C` `#FFF0C0` `#7C94C8` `#241C2C`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Letter Opener** | 1 Auto<br>3er-Combo | 0,5 / 0,5 / 0,7 s<br>Kraft +1 / +1 / +2 | Three cuts, and the last one gives 2 energy. |
| **Care Package** | 2 Heilung<br>Einzeln | 0,7 s<br>Kraft −2<br>CD 11 s | Heal 18 and shake off one debuff.<br>*Next: A hit heals 6.* |
| **Bubble Wrap** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −2<br>CD 9 s | Shield 14 at once.<br>*Next: Any other skill gives you Shield 5.* |
| **Heavy Parcel** | 3/4 Frei<br>Einzeln | 1,1 s<br>Kraft −4 | Drop it on the foe for 24.<br>*Link: A slowed foe takes 8 more.*<br>*Next: A hit does 12 more.* |

**Was man beim Treffer sieht**

- **Letter Opener**
  - *Letter Opener:* Ein schmaler, heller Schnitt von links nach rechts.
  - *Along the Fold:* Ein zweiter Schnitt zurück, ein Papierstreifen löst sich.
  - *Torn Open:* Der Umschlag springt auf und Schnipsel fliegen.
- **Care Package:** Ein kleines Paket fällt dem Helden in die Hände und leuchtet warm auf.
- **Bubble Wrap:** Luftpolster legen sich um den Helden, ein paar platzen leise.
- **Heavy Parcel:** Ein riesiges Paket fällt von oben, der Boden staubt.

**Synergien**

- Bubble Wrap + Heavy Parcel: Hinter dem Polster ist Zeit für das schwere Paket
- Heavy Parcel + Wrong Form: Wer gebremst ist, kann nicht ausweichen

### Area: The Moon Aisle

Endlose graue Regale im Dunst. Zwischen zweien hängt ein Mond in Packpapier und leuchtet durch jede Ritze.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Crate**<br>Eine schüchterne Kiste, aus der nur zwei Augen schauen | 140 Leben<br>31 % Power<br>0,6 s Pause | Letter Opener, Bubble Wrap, Heavy Parcel | Zieht sich in sich selbst zurück |
| Boss: **The Packer**<br>Krake mit acht Rollen Klebeband | 245 Leben<br>39 % Power<br>0,5 s Pause | Letter Opener, Heavy Parcel | Jeder Treffer reißt nur eine Schicht Papier ab |

## Night Mail

**Leise Post: zählen, warten und im richtigen Moment zurückschicken.**

Farben: `#8C7CD8` `#FFE0A0` `#F0ECFF` `#1E1838`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Counting Sheep** | 1 Auto<br>3er-Combo | 0,45 / 0,45 / 0,65 s<br>Kraft +1 / +1 / +1 | Three sheep jump for 4, 6 and 13. |
| **Warm Milk** | 2 Heilung<br>Einzeln | sofort<br>Kraft −3<br>CD 12 s | Heal 14 and Shield 8 at once.<br>*Link: On a cracked foe you heal 5 more.*<br>*Next: Any other skill gives 1 energy.* |
| **Address Label** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −2<br>CD 5 s | Hit for 9 and crack the armor.<br>*Link: With a Shield it cracks once more.* |
| **Back to Sender** | 3/4 Frei<br>Einzeln | 1 s<br>Kraft −4 | Hit for 20, or for 40 during a big move.<br>*Next: A hit gives 2 energy.* |

**Was man beim Treffer sieht**

- **Counting Sheep**
  - *One Sheep:* Ein kleines Schaf aus Licht hüpft über den Gegner.
  - *Two Sheep:* Zwei Schafe hüpfen hintereinander.
  - *Three Sheep:* Drei Schafe, und das letzte landet mitten auf dem Gegner.
- **Warm Milk:** Ein Becher dampft, ein heller Schimmer legt sich um den Helden.
- **Address Label:** Ein Etikett klatscht auf den Gegner und bekommt einen Sprung.
- **Back to Sender:** Ein roter Pfeil wirft alles zurück, was der Gegner gerade holt.

**Synergien**

- Address Label + Back to Sender: Erst ein Sprung in der Rüstung, dann alles zurück
- Address Label + Glass Shard: Scherben finden jeden Sprung

### Area: The Dream Aisle

Regale voller Gläser mit warmem Licht. Es ist der einzige Gang, der atmet.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Label**<br>Ein Etikett an einer Schnur, das etwas sucht | 115 Leben<br>31 % Power<br>0,45 s Pause | Counting Sheep, Address Label | Klebt sich an und knackt die Rüstung |
| Boss: **The Stocktaker**<br>Sehr großes Schaf mit Klemmbrett | 255 Leben<br>43 % Power<br>0,5 s Pause | Counting Sheep, Warm Milk, Address Label, Back to Sender | Wer den siebten Zug macht, den überrennt die Herde |

## Sea Freight

**Mit der Strömung: Haken, Abkürzung und eine Welle, die Kraft gibt.**

Farben: `#2CA0B8` `#D8FFF4` `#E8A048` `#0C2838`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Boat Hook** | 1 Auto<br>2er-Combo | 0,7 / 0,7 s<br>Kraft +1 / +2 | A pull for 8 and a push for 11, which gives 2 energy. |
| **Message Bottle** | 2 Heilung<br>Einzeln | 0,6 s<br>Kraft −2<br>CD 12 s | Heal 21.<br>*Link: With Rage you heal 6 more.*<br>*Next: A basic attack does 8 more.* |
| **Shortcut** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −3<br>CD 10 s | Shield 10 and take 5 seconds off the other cooldowns.<br>*Next: Any other skill gives 1 energy.* |
| **Express** | 3/4 Frei<br>Einzeln | 0,8 s<br>Kraft −4 | Hit for 17 and gain 1 Rage.<br>*Link: With a Shield you gain 1 more Rage.* |

**Was man beim Treffer sieht**

- **Boat Hook**
  - *Boat Hook:* Der Haken zieht den Gegner ein Stück heran.
  - *Push Off:* Und stößt ihn wieder weg, Wasser spritzt.
- **Message Bottle:** Eine Flasche rollt heran, der Zettel darin leuchtet.
- **Shortcut:** Eine kleine Tür geht im Boden auf, der Held ist schon da.
- **Express:** Eine Welle trägt den Helden quer durch den Ring.

**Synergien**

- Shortcut + Express: Hinter dem Schild gibt die Welle doppelt Kraft
- Message Bottle + Bone Pact: Mit Rage heilt die Flasche mehr

### Area: The Sea Cellar

Tausende gleiche Kisten unter dem Depot, aus jeder tropft es ein wenig.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Rolling Ladder**<br>Eine Leiter auf Rädern mit unruhigen Knien | 130 Leben<br>33 % Power<br>0,5 s Pause | Boat Hook, Express | Groß, schnell und schlecht zu bremsen |
| Boss: **The Stopper**<br>Walross mit einem Korken auf jedem Stoßzahn | 265 Leben<br>40 % Power<br>0,6 s Pause | Boat Hook, Message Bottle, Express | Sitzend hält er viel aus, in der Luft nichts |

## Hundred Doors

**Klopfen, wärmen, abladen: Wer langsam ist, bekommt die ganze Ladung.**

Farben: `#7C9CE0` `#F8FCFF` `#E8B848` `#24305C`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Hand Shovel** | 1 Auto<br>Einzeln | 0,9 s<br>Kraft +2 | One long swing for 15 that gives 2 energy. |
| **Soup to Go** | 2 Heilung<br>Einzeln | 0,8 s<br>Kraft −2<br>CD 10 s | Heal 20.<br>*Next: Any other skill gives Shield 9.* |
| **Snow Load** | 3/4 Frei<br>Einzeln | 1,2 s<br>Kraft −5 | Hit for 24 and slow for 3 seconds.<br>*Link: A slowed foe takes 8 more.*<br>*Next: A hit does 8 more.* |
| **Knock Knock** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −2<br>CD 9 s | Hit for 8 and interrupt.<br>*Link: A cracked foe takes 8 damage.*<br>*Next: A hit gives 2 energy.* |
| **Doormat** | 3/4 Frei<br>Einzeln | 0,6 s<br>Kraft −2<br>CD 9 s | Shield 22.<br>*20 seconds: Whoever hits you is slowed for 2 seconds, every 4 seconds.* |

**Was man beim Treffer sieht**

- **Hand Shovel:** Eine kleine Schaufel Schnee trifft und stiebt auseinander.
- **Soup to Go:** Dampf steigt auf, der Held wärmt sich die Hände.
- **Snow Load:** Eine ganze Dachlawine rutscht auf den Gegner.
- **Knock Knock:** Zwei kurze Schläge, der Gegner hält inne und horcht.
- **Doormat:** Eine Fußmatte klappt hoch wie ein Schild.

**Synergien**

- Doormat + Snow Load: Wer die Matte trifft, wird langsam, und dann rutscht das Dach
- Knock Knock + Address Label: Erst ein Sprung in der Rüstung, dann klopfen

### Area: Doorstep Pass

Hundert Haustüren im Schnee, ohne die Häuser dahinter.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Letterbox**<br>Ein Briefkasten auf einem Bein, die Klappe steht offen | 140 Leben<br>30 % Power<br>0,7 s Pause | Blade, Doormat | Hebt gern den Schild und wartet |
| Boss: **Sir Shovel**<br>Eine Schneeschaufel in Rüstung | 280 Leben<br>40 % Power<br>0,5 s Pause | Hand Shovel, Snow Load | Sein Haufen fällt auf ihn, wenn man ihn stört |

## Carrot Trade

**Handeln und zuschlagen: Rage macht jeden kleinen Preis größer.**

Farben: `#F08838` `#FFE8C0` `#78A848` `#4C2C40`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Price Tag** | 1 Auto<br>Einzeln | 0,45 s<br>Kraft +1 | One quick flick for 5.<br>*Link: With Rage you hit for 3 more.* |
| **Carrot** | 2 Heilung<br>Einzeln | sofort<br>Kraft −2<br>CD 12 s | Heal 18 at once.<br>*Next: A hit gives 1 Rage.* |
| **Crate Drop** | 3/4 Frei<br>Einzeln | 1,1 s<br>Kraft −5 | Hit for 22 and crack the armor.<br>*Next: A hit does 10 more.* |
| **Pepper** | 3/4 Frei<br>Einzeln | 0,5 s<br>Kraft −2<br>CD 5 s | Hit for 15.<br>*Link: A burning foe takes 8 more.*<br>*Next: Any other skill gives 2 energy.* |
| **Haggle** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −2<br>CD 8 s | Shield 10 and 1 Rage at once.<br>*Next: A hit does 5 more.* |

**Was man beim Treffer sieht**

- **Price Tag:** Ein Preisschild schnippt durch die Luft.
- **Carrot:** Ein lauter Biss, Krümel fliegen.
- **Crate Drop:** Eine Kiste fällt von oben und platzt, Karotten rollen weg.
- **Pepper:** Eine dunkle Wolke, der Gegner niest.
- **Haggle:** Zwei Handflächen klatschen zusammen, der Handel gilt.

**Synergien**

- Haggle + Price Tag: Nach dem Handeln trifft jedes Preisschild härter
- Pepper + Ember Fists: Pfeffer auf Feuer

### Area: Carrot Market

Buden unter Schneehauben, Karotten nach Größe sortiert.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Sunshade**<br>Ein Sonnenschirm mit Schneemütze | 135 Leben<br>30 % Power<br>0,65 s Pause | Quick Jab, Haggle | Der Schild steht oft, der große Zug muss warten |
| **Pepper Mill**<br>Eine Pfeffermühle mit Kurbel | 120 Leben<br>29 % Power<br>0,5 s Pause | Price Tag, Pepper | Viele kleine Treffer |
| Boss: **The Nose Dealer**<br>Ein Kaninchen im langen Mantel voller Karotten | 260 Leben<br>42 % Power<br>0,4 s Pause | Price Tag | Beißt ab und heilt sich, wenn man es lässt |

## Last Swim

**Schwer und breit: einmal Anlauf, dann platscht es.**

Farben: `#40B8D0` `#FFF4C8` `#F07C9C` `#143C5C`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Volley** | 1 Auto<br>2er-Combo | 0,5 / 0,8 s<br>Kraft +1 / +1 | A pass for 5 and a smash for 11. |
| **Ice Cream** | 2 Heilung<br>Einzeln | 0,7 s<br>Kraft −2<br>CD 12 s | Heal 18 and Shield 6.<br>*20 seconds: You take 10% less damage.* |
| **Belly Flop** | 3/4 Frei<br>Einzeln | 1,3 s<br>Kraft −6 | One wide splash for 34.<br>*Next: A hit gives Shield 10.* |
| **Towel Snap** | 3/4 Frei<br>Einzeln | 0,3 s<br>Kraft −2<br>CD 4 s | Hit for 9 and slow for 3 seconds.<br>*Next: A hit does 6 more.* |

**Was man beim Treffer sieht**

- **Volley**
  - *Volley:* Der Ball steigt kurz auf.
  - *Smash:* Und schlägt flach über das Netz ein.
- **Ice Cream:** Drei Kugeln, der Held bekommt eine kalte Nase.
- **Belly Flop:** Der Boden bebt, Wasser und Eis spritzen bis an den Rand.
- **Towel Snap:** Ein Handtuch knallt wie eine Peitsche.

**Synergien**

- Towel Snap + Snow Load: Das Handtuch macht langsam, die Ladung trifft härter
- Belly Flop + Soup to Go: Nach dem Platscher schützt die Suppe

### Area: The Last of July

Ein Strandbad, in dem die Zeit am letzten Julitag steht.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Beach Ball**<br>Ein Wasserball, der den Boden nie ganz berührt | 115 Leben<br>30 % Power<br>0,45 s Pause | Volley, Kick | Unterbricht gern |
| Boss: **The Lifeguard**<br>Ein Seehund auf einem Hochsitz | 265 Leben<br>44 % Power<br>0,4 s Pause | Blade, Belly Flop, Towel Snap | Nach jedem Pfiff gehört die Reihe dem anderen |

## Kitchen

**Warm und schwer: heilen, abwarten, und dann die Pfanne.**

Farben: `#F09A48` `#FFF0C8` `#5C7CA8` `#20202C`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Ladle** | 1 Auto<br>Einzeln | 0,65 s<br>Kraft +1 | One whack with the ladle for 8.<br>*Link: A burning foe takes 3 more.* |
| **Second Helping** | 2 Heilung<br>Einzeln | 1 s<br>Kraft −2<br>CD 12 s | Heal 24.<br>*Next: A hit heals 9.* |
| **Cast Iron** | 3/4 Frei<br>Einzeln | 1,2 s<br>Kraft −5 | Hit for 27 and crack the armor.<br>*Next: A hit adds 2 Burn.* |
| **Pot Lid** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −1<br>CD 8 s | Shield 12 at once.<br>*Next: A hit does 5 more.* |
| **Leftovers** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −2<br>CD 10 s | Gain 3 Rage.<br>*20 seconds: Heals 3 every 4 seconds.* |

**Was man beim Treffer sieht**

- **Ladle:** Die Kelle trifft mit einem hellen Klang, ein Tropfen Suppe spritzt.
- **Second Helping:** Eine zweite Schüssel dampft in den Händen, warmes Licht steigt auf.
- **Cast Iron:** Eine schwere Pfanne kracht herunter, der Boden bebt, am Rand glüht sie nach.
- **Pot Lid:** Ein Topfdeckel schnellt vor die beiden und klingt nach.
- **Leftovers:** Ein Bissen aus der Dose, die Augen leuchten.

**Synergien**

- Cast Iron + Ladle: Die Pfanne lässt Glut zurück, und die Kelle trifft sie härter
- Ladle + Ember Fists: Jede Quelle für Burn macht die Kelle stärker

### Area: Crumbly Corner

Ein Haus mit zwei Türen und einer Backstube, warmes Licht, blauer Regen davor.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Dumpling**<br>Ein zugedrehter Teigbeutel mit zwei Augen | 125 Leben<br>30 % Power<br>0,6 s Pause | Blade, Second Helping | Heilt sich: den großen Zug für danach sparen |
| **Whisk**<br>Ein Stiel mit bauchigem Drahtkopf, der nie stillsteht | 110 Leben<br>30 % Power<br>0,4 s Pause | Quick Jab, Kick | Viele schnelle Züge: rechtzeitig den Schild |
| Boss: **The Old Oven**<br>Breit, auf vier kurzen Beinen, die Klappe ist sein Mund | 285 Leben<br>37 % Power<br>0,45 s Pause | Ladle, Cast Iron, Pot Lid | Wird jede Sekunde heißer, bei offener Klappe kühlt ihn jeder Zug |

## Crystal

**Ein Riss, ein Nachklang: kleine Züge bereiten den nächsten vor.**

Farben: `#9C7CE0` `#C8FFF4` `#38B0A8` `#181430`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Chisel** | 1 Auto<br>2er-Combo | 0,5 / 0,8 s<br>Kraft +1 / +1 | A tap for 6 and a blow for 11.<br>*Link: A cracked foe takes 3 more.* |
| **Salt Bath** | 2 Heilung<br>Einzeln | 0,9 s<br>Kraft −2<br>CD 10 s | Heal 25.<br>*Next: A hit slows the foe for 3 seconds.* |
| **Geode** | 3/4 Frei<br>Einzeln | 1 s<br>Kraft −4 | Throw it at the foe for 17.<br>*Next: It opens with a hit and does 14 more.* |
| **Tuning Fork** | 3/4 Frei<br>Einzeln | 0,4 s<br>Kraft −1<br>CD 4 s | Hit for 14 and crack the armor.<br>*Link: A slowed foe takes 6 more.*<br>*Next: Any other skill gives 2 energy.* |
| **Call Back** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −3<br>CD 10 s | Shield 8 at once.<br>*20 seconds: An early finish hits for 3.* |

**Was man beim Treffer sieht**

- **Chisel**
  - *Chisel:* Ein kurzer Schlag, ein Splitter springt ab.
  - *Split:* Der zweite Schlag spaltet, Splitter fliegen im Bogen.
- **Salt Bath:** Weiße Kristalle steigen wie Blasen um die beiden auf.
- **Geode:** Eine graue Kugel trifft und bekommt einen leuchtenden Riss.
- **Tuning Fork:** Die Gabel summt, Ringe laufen durch den Gegner.
- **Call Back:** Ein Ruf läuft als Ring um die beiden und bleibt dort.

**Synergien**

- Salt Bath + Tuning Fork: Wer langsam ist, hört die Gabel besser
- Chisel + Heavy Swing: Risse machen den zweiten Schlag härter

### Area: Singing Caves

Dunkles Violett und Türkis, Kristalle nur am Rand.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Glimmer**<br>Ein kantiger Stein mit winzigen Flügeln | 105 Leben<br>27 % Power<br>0,55 s Pause | Quick Jab, Geode | Sein großer Zug kommt früh: unterbrechen |
| **Tuner Bat**<br>Hängt kopfüber, Ohren wie eine Stimmgabel | 120 Leben<br>27 % Power<br>0,55 s Pause | Blade | Stiehlt Energie: vorher ausgeben |
| Boss: **The Echo**<br>Ein offener Mund aus Staubringen, zwei Ohren aus Kristall | 280 Leben<br>28 % Power<br>0,45 s Pause | Chisel, Tuning Fork | Der letzte Zug, den es hört, kommt schwächer zurück |

## Shore

**Ruhig und nass: heilen über Zeit, und dann kommt die Welle.**

Farben: `#B7A6C4` `#F6F1E4` `#5E8FB0` `#26222E`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Wet Slap** | 1 Auto<br>2er-Combo | 0,6 / 0,7 s<br>Kraft +1 / +1 | Two wet slaps for 7 and 11. |
| **Tea Break** | 2 Heilung<br>Einzeln | 0,8 s<br>Kraft −2<br>CD 9 s | Heal 16, then 2 HP each second for 5 seconds.<br>*Next: A hit gives 1 energy.* |
| **High Wave** | 3/4 Frei<br>Einzeln | 1,1 s<br>Kraft −5 | A wave breaks for 29.<br>*Next: It runs back with a hit and does 10 more.* |
| **Sand Wall** | 3/4 Frei<br>Einzeln | 0,5 s<br>Kraft −3<br>CD 9 s | Shield 20.<br>*Next: Any other skill gives you Shield 6.* |
| **Driftwood** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −2<br>CD 10 s | Shield 8 and Regen for 4 seconds.<br>*Next: A hit does 5 more.* |
| **Undertow** | 3/4 Frei<br>Einzeln | 0,4 s<br>Kraft −2<br>CD 5 s | Hit for 12 and slow for 3 seconds.<br>*Link: With Regen you hit for 6 more.*<br>*Next: A hit gives 1 energy.* |

**Was man beim Treffer sieht**

- **Wet Slap**
  - *Wet Slap:* Ein nasses Tuch klatscht auf den Gegner, Tropfen fliegen.
  - *Back Again:* Das Tuch kommt von der anderen Seite zurück und klatscht lauter.
- **Tea Break:** Eine Tasse dampft in den Händen, danach steigt jede Sekunde ein grüner Tropfen auf.
- **High Wave:** Eine Welle aus Tuschelinien bäumt sich auf, bricht über den Gegner und läuft zurück.
- **Sand Wall:** Eine Mauer aus nassem Sand mit Zinnen wächst vor den beiden hoch.
- **Driftwood:** Ein Stück Treibholz schiebt sich davor, ein grünes Blatt sitzt noch daran.
- **Undertow:** Das Wasser zieht dem Gegner die Füße weg.

**Synergien**

- Undertow + Tea Break: Die Teepause bringt Regen, und damit zieht der Sog härter
- Driftwood + Old Oak: Jede Quelle für Regen macht die Eiche stärker

### Area: The White Beach

Papier mit dünnen Tuschelinien, warmweiß, ohne Himmel und ohne Schatten.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Drip**<br>Ein Wassertropfen, der sich mit beiden Händen an einem Faden festhält | 105 Leben<br>36 % Power<br>0,5 s Pause | Blade, Tea Break | Heilt sich: den großen Zug bereithalten |
| **Raincoat**<br>Ein leerer Regenmantel mit Kapuze über zwei Stiefeln | 130 Leben<br>36 % Power<br>0,65 s Pause | Quick Jab, Guard | Steht hinter einem Schild: warten, bis er weg ist |
| Boss: **The Lighthouse Painter**<br>Ein geduckter Storch mit Eimer und Leiter, der sich selbst anstreicht | 275 Leben<br>46 % Power<br>0,45 s Pause | Wet Slap, High Wave | Nass heilt er sich, aber jeder Treffer färbt ab |

## Paint

**Genau und geduldig: grundieren, abkleben, dann der breite Strich.**

Farben: `#A98BB6` `#FFE2B0` `#6E8C7C` `#26222E`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Broad Brush** | 1 Auto<br>Einzeln | 0,7 s<br>Kraft +1 | One broad stroke for 9.<br>*Link: With Regen you hit for 3 more.* |
| **Touch Up** | 2 Heilung<br>Einzeln | 0,9 s<br>Kraft −2<br>CD 11 s | Heal 21.<br>*20 seconds: An early finish gives Shield 3, every 1 second.* |
| **Forty Tins** | 3/4 Frei<br>Einzeln | 1,2 s<br>Kraft −5 | Forty tins fall for 24 and slow for 3 seconds.<br>*Next: A hit gives Regen for 3 seconds.* |
| **Primer** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −2<br>CD 9 s | Shield 12.<br>*Next: A hit does 7 more.* |
| **Masking Tape** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −3<br>CD 9 s | Interrupts.<br>*Next: A hit gives you Shield 8.* |
| **Palette Knife** | 3/4 Frei<br>Einzeln | 0,5 s<br>Kraft −2<br>CD 4 s | Hit for 16.<br>*Link: A slowed foe takes 6 more.*<br>*Next: Any other skill gives 1 energy.* |

**Was man beim Treffer sieht**

- **Broad Brush:** Ein breiter Pinsel zieht einen dicken Strich über den Gegner.
- **Touch Up:** Ein kleiner Pinsel bessert die Schrammen aus, danach glänzt der Umriss.
- **Forty Tins:** Ein Turm aus Farbdosen kippt um und rollt über den Gegner.
- **Primer:** Eine helle Grundierung legt sich über die beiden.
- **Masking Tape:** Ein Streifen Klebeband hält fest, was der Gegner gerade tut.
- **Palette Knife:** Eine biegsame Klinge schabt einmal quer.

**Synergien**

- Palette Knife + Forty Tins: Die Dosen machen langsam, und das Messer trifft Langsame härter
- Broad Brush + Tea Break: Mit Regen wird der Pinsel stärker

### Area: Almost Town

Alles in stumpfem Pflaumengrau, nur die Fenster leuchten warm.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Paint Pot**<br>Ein Eimer mit Henkel, aus dem ein Pinsel ragt | 135 Leben<br>35 % Power<br>0,6 s Pause | Broad Brush, Forty Tins | Der große Zug macht langsam: unterbrechen |
| Boss: **The Flag Bearer**<br>Ein senkrechter Flamingo auf einem Bein unter einer zu großen Fahne | 275 Leben<br>42 % Power<br>0,45 s Pause | Broad Brush, Forty Tins, Primer | Oben heilt die Fahne ihn, ein großer Zug senkt sie |

## Picnic

**Viel Proviant und viele Hände: bremsen, aufessen, und am Ende fällt der ganze Korb.**

Farben: `#F0C870` `#FFF4D0` `#F0B4C0` `#241830`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Crumb Throw** | 1 Auto<br>3er-Combo | 0,3 / 0,3 / 0,65 s<br>Kraft +1 / +1 / +1 | Two small crumbs and a large one for 3, 3 and 8. |
| **Jam Sandwich** | 2 Heilung<br>Einzeln | 0,7 s<br>Kraft −1<br>CD 11 s | Heal 22 and Regen for 4 seconds.<br>*Link: On a slowed foe you heal 6 more.* |
| **Picnic Basket** | 3/4 Frei<br>Einzeln | 1,3 s<br>Kraft −6 | The whole basket lands for 28.<br>*Link: With a Shield you hit for 10 more.*<br>*Next: Any other skill heals 6.* |
| **Jam Jar** | 3/4 Frei<br>Einzeln | 0,5 s<br>Kraft −2<br>CD 7 s | Hit for 18 and slow for 3 seconds.<br>*20 seconds: An early finish slows the foe for 1 second.* |
| **Ant Line** | 3/4 Frei<br>Einzeln | 0,6 s<br>Kraft −2<br>CD 8 s | Call 3 Helpers.<br>*Next: Any other skill gives 2 energy.* |
| **Paper Crown** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −2<br>CD 10 s | Shield 14.<br>*20 seconds: All your healing is 20% stronger.* |

**Was man beim Treffer sieht**

- **Crumb Throw**
  - *Crumb Throw:* Ein Krümel prallt mit einem leisen Tock ab.
  - *Another Crumb:* Ein zweiter Krümel kommt gleich hinterher.
  - *Large Crumb:* Ein Brocken Brot zerplatzt am Gegner, Krümel regnen.
- **Jam Sandwich:** Ein Sandwich klappt zu, dunkle Marmelade quillt heraus.
- **Picnic Basket:** Der ganze Korb fällt von oben auf den Gegner, alles klappert.
- **Jam Jar:** Ein Glas kippt um, und der Gegner steht in dunkler Marmelade.
- **Ant Line:** Drei Ameisen laufen los, jede mit einem Krümel.
- **Paper Crown:** Eine gelbe Papierkrone sinkt von oben und leuchtet kurz auf.

**Synergien**

- Jam Jar + Jam Sandwich: Wer in der Marmelade steht, lässt Zeit für ein größeres Sandwich
- Paper Crown + Picnic Basket: Hinter dem Schild der Krone trifft der Korb härter
- Paper Crown + Sap Drink: Mit dem Schild der Krone heilt das Harz mehr

### Area: Checkered Hill

Eine blassrosa karierte Decke im hellen Gras, darauf eine Stadt aus Krümeln.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Crumb Guard**<br>Eine Ameise mit einem Brotkrumen als Schild und einem Zahnstocher | 140 Leben<br>39 % Power<br>0,65 s Pause | Crumb Throw, Paper Crown | Steht hinter dem Krumen: warten, bis er weg ist |
| **Sugar Porter**<br>Ein Zuckerwürfel, darunter nur sechs Beine | 120 Leben<br>41 % Power<br>0,55 s Pause | Quick Jab, Jam Sandwich | Heilt sich: schnell sein |
| Boss: **King Ant the Heavy**<br>Eine daumengroße Ameise mit Papierkrone auf einem umgedrehten Becher | 340 Leben<br>68 % Power<br>0,45 s Pause | Quick Jab, Heavy Swing | Er hebt immer Schwereres: im letzten Drittel stoppen |

## Fair

**Kleine Nummern, dann ein Trommelwirbel, dann der große Knall.**

Farben: `#F0C44C` `#FFF4D0` `#7CD8B8` `#241830`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Juggling Pins** | 1 Auto<br>3er-Combo | 0,35 / 0,35 / 0,6 s<br>Kraft +1 / +1 / +1 | Three pins for 4, 4 and 9. |
| **Popcorn** | 2 Heilung<br>Einzeln | 0,8 s<br>Kraft −2<br>CD 9 s | Heal 17 and Regen for 5 seconds.<br>*Next: Any other skill gives 2 energy.* |
| **Cannonball** | 3/4 Frei<br>Einzeln | 1,3 s<br>Kraft −6 | Somebody flies out of the cannon for 36.<br>*Link: A cracked foe takes 8 more.*<br>*Next: A hit gives the foe 2 Cracked.* |
| **Drum Roll** | 3/4 Frei<br>Einzeln | 0,5 s<br>Kraft −1<br>CD 8 s | Gain 3 Rage.<br>*Next: A hit does 20 more.* |
| **Big Shoes** | 3/4 Frei<br>Einzeln | 0,6 s<br>Kraft −2<br>CD 10 s | Shield 18.<br>*20 seconds: You take 10% less damage.* |

**Was man beim Treffer sieht**

- **Juggling Pins**
  - *Juggling Pins:* Eine Keule dreht sich einmal und tippt den Gegner an.
  - *Second Pin:* Die zweite kommt, bevor die erste gelandet ist.
  - *All the Pins:* Alle Keulen landen auf einmal, eine rollt weg.
- **Popcorn:** Körner springen aus der Tüte, eins nach dem anderen.
- **Cannonball:** Eine bunte Kanone knallt, etwas Rundes fliegt durchs Bild.
- **Drum Roll:** Zwei Stöcke wirbeln, bis die Luft zittert.
- **Big Shoes:** Zwei riesige Schuhe stellen sich davor.

**Synergien**

- Drum Roll + Cannonball: Nach dem Trommelwirbel trifft die Kanone am härtesten
- Popcorn + Cannonball: Das Popcorn zahlt einen Teil der Kanone
- Heavy Swing + Cannonball: Bei einem Gegner mit Rissen fliegt der Schuss tiefer hinein

### Area: Serious Fair

Ein Jahrmarkt mit gebügelten Zelten, auf dem niemand lacht.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Squib**<br>Ein Knallfrosch aus gefaltetem Papier, der noch nie losgegangen ist | 105 Leben<br>34 % Power<br>0,55 s Pause | Quick Jab, Drum Roll | Kleine Treffer machen ihn fröhlich, dann bringt er doppeltes Gold |
| **Custard Pie**<br>Eine Sahnetorte mit dem Abdruck eines Gesichts | 130 Leben<br>34 % Power<br>0,6 s Pause | Juggling Pins, Popcorn | Heilt sich einmal: vorher schnell sein |
| Boss: **The Straight Man**<br>Ein Pinguin im Frack auf einer Trommel, gerade wie ein Ausrufezeichen | 290 Leben<br>50 % Power<br>0,5 s Pause | Quick Jab, Heavy Swing | Er fragt etwas. Was in der Pause trifft, ist die Antwort |

## Jokes

**Langsam erzählen, den Gegner aus dem Takt bringen, Gift wirken lassen.**

Farben: `#A898E0` `#F4ECFF` `#F0C44C` `#241830`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Slow Clap** | 1 Auto<br>Einzeln | 1 s<br>Kraft +2 | One slow clap for 16 that gives 2 energy. |
| **Long Beard** | 2 Heilung<br>Einzeln | 0,9 s<br>Kraft −2<br>CD 9 s | Heal 16 and gain Shield 12.<br>*20 seconds: Heals 2 every 3 seconds.* |
| **Bad Pun** | 3/4 Frei<br>Einzeln | 1,1 s<br>Kraft −5 | Hit for 22 and add 3 Poison.<br>*Next: A hit does 8 more.* |
| **Honk** | 3/4 Frei<br>Einzeln | sofort<br>Kraft −2<br>CD 9 s | Interrupts at once.<br>*Next: Any other skill gives Shield 8.* |
| **Rude Cushion** | 3/4 Frei<br>Einzeln | 0,6 s<br>Kraft −2<br>CD 10 s | Shield 16.<br>*20 seconds: Whoever hits you gets 1 Poison, every 3 seconds.* |

**Was man beim Treffer sieht**

- **Slow Clap:** Zwei Hände, eine lange Pause, ein Klatscher.
- **Long Beard:** Ein weißer Bart rollt sich einmal um den Helden.
- **Bad Pun:** Eine Sprechblase kippt um und fällt auf den Gegner.
- **Honk:** Eine Hupe, sehr nah am Ohr.
- **Rude Cushion:** Ein Kissen bläst sich auf und wartet.

**Synergien**

- Bad Pun + Rude Cushion: Beide geben Gift, und es sammelt sich
- Slow Clap + Bad Pun: Der langsame Applaus bezahlt den schlechten Witz
- Long Beard + Picnic Basket: Hinter dem Bart trifft der Korb härter

### Area: Echo of a Laugh

Eine Gasse voller Hutläden, in der ein altes Lachen hängt.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Old Joke**<br>Ein alter Narr mit sehr langem Bart | 140 Leben<br>32 % Power<br>0,75 s Pause | Slow Clap, Long Beard | Rollt sich in den Bart: ärgern, dann fällt der Schutz |
| Boss: **The Old Laugh**<br>Ein rundes, altes Lachen mit Hut und Weste | 280 Leben<br>46 % Power<br>0,45 s Pause | Quick Jab, Heavy Swing | Hat selbst Launen, und ab der Hälfte ist alles umgekehrt |

## House

**Ein ruhiger Haushalt: schützen, Tee trinken, und dann knallt die Tür.**

Farben: `#98D8C4` `#FFF0D0` `#A07CC4` `#241C38`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Doorbell** | 1 Auto<br>3er-Combo | 0,4 / 0,4 / 0,7 s<br>Kraft +1 / +1 / +1 | Two short rings and a long one for 4, 4 and 10. |
| **Teapot** | 2 Heilung<br>Einzeln | 0,8 s<br>Kraft −2<br>CD 9 s | Heal 19.<br>*Next: Any other skill heals 8.* |
| **Door Slam** | 3/4 Frei<br>Einzeln | 1,3 s<br>Kraft −6 | A door slams for 32.<br>*Link: With a Shield you hit for 8 more.*<br>*Next: Any other skill gives Shield 8.* |
| **Spare Key** | 3/4 Frei<br>Einzeln | 0,5 s<br>Kraft −2<br>CD 6 s | Hit for 19 and add 1 Cracked.<br>*Next: A hit does 12 more.* |
| **Umbrella Stand** | 3/4 Frei<br>Einzeln | 0,6 s<br>Kraft −2<br>CD 10 s | Shield 18.<br>*20 seconds: An early finish gives Shield 2.* |
| **Nightcap** | 3/4 Frei<br>Einzeln | 0,6 s<br>Kraft −2<br>CD 9 s | Heal 8 and gain Regen for 7 seconds.<br>*20 seconds: Heals 3 every 4 seconds.* |

**Was man beim Treffer sieht**

- **Doorbell**
  - *Doorbell:* Ein kurzes Klingeln stupst den Gegner an.
  - *Second Ring:* Noch einmal kurz, etwas ungeduldiger.
  - *Long Ring:* Lang und laut, der ganze Gegner zittert.
- **Teapot:** Heißer Tee fließt in eine Tasse, Dampf steigt auf.
- **Door Slam:** Eine violette Haustür knallt vor dem Gegner zu, Putz rieselt.
- **Spare Key:** Ein großer Schlüssel dreht sich einmal, es knackt.
- **Umbrella Stand:** Drei Schirme springen auf und stehen davor.
- **Nightcap:** Eine gestreifte Schlafmütze sinkt auf den Kopf, ein kleines Z steigt auf.

**Synergien**

- Umbrella Stand + Door Slam: Hinter dem Schirmständer knallt die Tür härter
- Spare Key + Doorbell: Nach dem Schlüssel trifft die Klingel härter
- Nightcap + Undertow: Mit Regen auf dem Helden zieht das Wasser stärker

### Area: Number 44

Ein schmales Haus mit fünf Stockwerken, innen Tapete mit Hügeln und überall Tee.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Doormat**<br>Eine Fußmatte mit WELCOME, Armen und einem breiten Lächeln | 135 Leben<br>41 % Power<br>0,65 s Pause | Blade, Umbrella Stand | Steht hinter seinem Schild: warten, bis er weg ist |
| **Sleepwalker**<br>Eine Schlafmütze ohne Besitzer, die weiterläuft | 120 Leben<br>41 % Power<br>0,6 s Pause | Quick Jab, Nightcap | Heilt sich: schnell sein |
| Boss: **Number 44**<br>Ein schmales Haus auf Zehenspitzen, sein Gesicht aus Fenstern und Tür | 320 Leben<br>60 % Power<br>0,5 s Pause | Quick Jab, Heavy Swing | Es fällt nach vorn: mit Riva oder einem perfekten Zug auffangen |

## Post

**Schnell wie die Post: beeilen, und solange es eilig ist, kommt der Wagen.**

Farben: `#B8C060` `#F8F8D4` `#98A840` `#20162C`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Paper Cut** | 1 Auto<br>3er-Combo | 0,3 / 0,3 / 0,65 s<br>Kraft +1 / +1 / +1 | Three quick cuts for 4, 4 and 10. |
| **Sealing Wax** | 2 Heilung<br>Einzeln | 0,8 s<br>Kraft −2<br>CD 10 s | Heal 18 and Shield 6.<br>*Next: Any other skill heals 5.* |
| **Runaway Cart** | 3/4 Frei<br>Einzeln | 1,3 s<br>Kraft −6 | A cart runs the foe down for 33.<br>*Link: With Haste you hit for 10 more.*<br>*Next: A hit does 6 more.* |
| **Post Horn** | 3/4 Frei<br>Einzeln | 0,4 s<br>Kraft −1<br>CD 9 s | Haste for 6 seconds.<br>*Next: A hit does 10 more.* |
| **Air Mail** | 3/4 Frei<br>Einzeln | 0,5 s<br>Kraft −2<br>CD 6 s | Hit for 20.<br>*20 seconds: An early finish gives Haste for 2 seconds, every 3 seconds.* |

**Was man beim Treffer sieht**

- **Paper Cut**
  - *Paper Cut:* Ein Blatt Papier zieht einen dünnen hellen Strich.
  - *Second Sheet:* Das nächste Blatt kommt von der anderen Seite.
  - *Whole Stack:* Ein ganzer Stapel fliegt fächerförmig durch den Gegner.
- **Sealing Wax:** Goldenes Wachs tropft und wird zu einem Siegel auf der Wunde.
- **Runaway Cart:** Ein Postwagen rollt führerlos durch den Gegner, Briefe wirbeln.
- **Post Horn:** Ein Signal, und alles am Helden läuft schneller.
- **Air Mail:** Ein Umschlag mit zwei Flügeln stößt herab.

**Synergien**

- Post Horn + Runaway Cart: Mit dem Horn wird der Wagen schwerer
- Air Mail + Paper Cut: Viele kurze Züge halten die Eile wach
- Doorstop + Runaway Cart: Der Keil gibt die Eile, der Wagen nutzt sie

### Area: Sorting Hall

Ein Schneckenhaus von innen: Fächer an jeder Windung, Schienen im Boden, fliegende Briefe.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Paper Plane**<br>Ein Papierflieger aus einem Brief, der nie ankommt | 110 Leben<br>38 % Power<br>0,5 s Pause | Quick Jab, Kick | Kurze Pausen: mit kurzen Zügen kontern |
| **Glue Bug**<br>Ein Käfer mit Klebestift und Briefmarken auf dem Panzer | 145 Leben<br>37 % Power<br>0,7 s Pause | Blade, Guard | Zäh, mit Schild: Geduld |
| Boss: **Night Mail**<br>Ein Lokführer auf einer Draisine voller Post | 310 Leben<br>51 % Power<br>0,45 s Pause | Quick Jab, Heavy Swing | Wird mit jedem Zug schneller und bremst im fünften: dort mit einem teuren Zug treffen |

## Waiting

**Wer wartet, wird belohnt: binden, blocken, und die Schlange wird länger.**

Farben: `#58A898` `#FFF0D0` `#D09C78` `#20162C`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Loose End** | 1 Auto<br>2er-Combo | 0,4 / 0,9 s<br>Kraft +1 / +1 | A flick for 5, then the whole rope for 13. |
| **Waiting Chair** | 2 Heilung<br>Einzeln | 0,8 s<br>Kraft −2<br>CD 9 s | Heal 18 and Regen for 5 seconds.<br>*20 seconds: All your healing is 15% stronger.* |
| **Double Knot** | 3/4 Frei<br>Einzeln | 1,1 s<br>Kraft −5 | Hit for 22 and slow for 3 seconds.<br>*Next: A hit does 8 more.* |
| **Doorstop** | 3/4 Frei<br>Einzeln | 0,6 s<br>Kraft −2<br>CD 9 s | Shield 18.<br>*Next: Any other skill gives Haste for 4 seconds.* |
| **Long Queue** | 3/4 Frei<br>Einzeln | 0,8 s<br>Kraft −3<br>CD 9 s | Call 3 Helpers.<br>*20 seconds: A new Helper comes every 5 seconds.* |

**Was man beim Treffer sieht**

- **Loose End**
  - *Loose End:* Das Ende einer Schnur schnippt.
  - *Long End:* Das lange Ende holt aus und knallt.
- **Waiting Chair:** Ein Stuhl schiebt sich unter den Helden, kurz ist alles ruhig.
- **Double Knot:** Eine Schnur schlingt sich zweimal um den Gegner und zieht zu.
- **Doorstop:** Ein Keil rutscht vor den Helden, nichts geht mehr durch.
- **Long Queue:** Drei Wartende treten vor, jeder mit einer Nummer.

**Synergien**

- Doorstop + Loose End: Nach dem Keil läuft die Schnur schneller
- Long Queue + Parting Howl: Helfer aus der Schlange für den großen Schlag
- Waiting Chair + Sap Drink: Der Stuhl macht jede Heilung stärker

### Area: Waiting Room

Ein warmer runder Raum mit Stühlen, Seilen und Koffern, in dem alle auf dasselbe warten.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Fragile**<br>Eine Kiste mit der Aufschrift FRAGILE, die sich selbst hält | 140 Leben<br>36 % Power<br>0,7 s Pause | Blade, Guard | Mit Schild: Geduld |
| Boss: **The String**<br>Eine Schnur mit zwei Enden, die das Paket zuhält | 310 Leben<br>36 % Power<br>0,45 s Pause | Quick Jab, Heavy Swing | Zwei Enden: getroffen wird das, das gerade ausholt |

## Lane

**Wild wie ein Nachmittag ohne Aufsicht: Wut sammeln, dann die Seifenkiste.**

Farben: `#F0B45C` `#FFF4C8` `#5C9CC8` `#20162C`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Skipping Rope** | 1 Auto<br>4er-Combo | 0,3 / 0,3 / 0,3 / 0,65 s<br>Kraft +1 / +1 / +1 / +1 | Three quick skips and a jump for 2, 3, 3 and 9. |
| **Scraped Knee** | 2 Heilung<br>Einzeln | 0,7 s<br>Kraft −2<br>CD 11 s | Heal 23.<br>*Next: A hit heals 6.* |
| **Go-Kart** | 3/4 Frei<br>Einzeln | 1,3 s<br>Kraft −6 | Roll over the foe for 32.<br>*Link: With Rage you hit for 10 more.*<br>*Next: A hit does 6 more.* |
| **Catapult** | 3/4 Frei<br>Einzeln | 0,5 s<br>Kraft −2<br>CD 8 s | Hit for 16 and interrupt.<br>*Next: A hit does 7 more.* |
| **Pinky Promise** | 3/4 Frei<br>Einzeln | 0,6 s<br>Kraft −2<br>CD 10 s | Shield 17 and 2 Rage.<br>*20 seconds: You gain 1 Rage every 6 seconds.* |

**Was man beim Treffer sieht**

- **Skipping Rope**
  - *Skipping Rope:* Ein Seil schnippt vorbei.
  - *Second Skip:* Das Seil kommt von der anderen Seite.
  - *Third Skip:* Schneller, zwei Bögen auf einmal.
  - *Double Jump:* Das Seil knallt auf den Boden.
- **Scraped Knee:** Ein Pflaster klebt, und schon geht es weiter.
- **Go-Kart:** Eine Seifenkiste rollt klappernd durch den Gegner.
- **Catapult:** Ein Kiesel trifft genau den Finger, der zeigen will.
- **Pinky Promise:** Zwei kleine Finger haken sich ein, ein goldener Ring aus Licht.

**Synergien**

- Pinky Promise + Go-Kart: Das Versprechen gibt die Wut, die Seifenkiste nutzt sie
- Catapult + Scraped Knee: Der Stein macht den nächsten Treffer stärker, und der heilt
- Pinky Promise + Skysplitter: Wut aus dem Versprechen hilft auch dem großen Blitz

### Area: Short Trousers Lane

Eine Straße im August, mit der ganzen Aussicht am Ende und einer silbernen Spur.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Kite**<br>Ein Drachen mit Gesicht, der an einer losen Schnur hängt | 110 Leben<br>44 % Power<br>0,5 s Pause | Quick Jab, Kick | Kurze Pausen: mit kurzen Zügen kontern |
| Boss: **Night Mayor, aged seven**<br>Ein Junge mit Laken, zu großem Hut und Taschenlampe | 380 Leben<br>62 % Power<br>0,45 s Pause | Quick Jab, Heavy Swing | Jede zweite Zustellung lässt ihn gähnen, nach drei schläft er kurz ein |

## Noon

**Ein Tag am Meer: Schatten suchen, trinken, und dann eine Burg bauen.**

Farben: `#4CB4D8` `#FFF8D0` `#F0C878` `#20162C`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Toy Shovel** | 1 Auto<br>2er-Combo | 0,4 / 0,9 s<br>Kraft +1 / +1 | A scoop for 5, then the whole shovel for 15. |
| **Cold Lemonade** | 2 Heilung<br>Einzeln | 0,8 s<br>Kraft −2<br>CD 11 s | Heal 21 and Regen for 5 seconds.<br>*20 seconds: Regen also gives 1 energy every 4 seconds.* |
| **Sandcastle** | 3/4 Frei<br>Einzeln | 1,1 s<br>Kraft −5 | Hit for 17 and gain Shield 10.<br>*Next: Any other skill gives Shield 5.* |
| **Splash** | 3/4 Frei<br>Einzeln | 0,5 s<br>Kraft −2<br>CD 8 s | Hit for 22 and slow for 3 seconds.<br>*Next: A hit does 7 more.* |
| **Sun Hat** | 3/4 Frei<br>Einzeln | 0,6 s<br>Kraft −2<br>CD 10 s | Shield 16 and shake off one debuff.<br>*20 seconds: Behind a Shield you take 10% less damage.* |

**Was man beim Treffer sieht**

- **Toy Shovel**
  - *Toy Shovel:* Eine Handvoll Sand fliegt.
  - *Whole Shovel:* Die Schaufel klatscht flach auf.
- **Cold Lemonade:** Ein kaltes Glas, Tropfen laufen daran herunter.
- **Sandcastle:** Eine Burg wächst aus dem Boden und kippt nach vorn.
- **Splash:** Eine Welle aus einem Eimer klatscht über den Gegner.
- **Sun Hat:** Ein breiter Hut wirft Schatten, und darunter ist alles ruhig.

**Synergien**

- Sun Hat + Sandcastle: Unter dem Schild vom Hut hält man mehr aus, und die Burg legt nach
- Cold Lemonade + Waiting Chair: Regen bringt Energie, und der Stuhl macht ihn stärker
- Splash + Back to Sender: Ein nasser Gegner ist langsam genug für den großen Zug

### Area: The Blue Noon

Eine Bucht am Mittag, zu blau und zu still, mit einer Welle, die immer dieselbe ist.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Deck Chair**<br>Ein Liegestuhl, der zuklappt, sobald jemand sitzt | 145 Leben<br>39 % Power<br>0,7 s Pause | Blade, Guard | Zäh, mit Schild: Geduld |
| Boss: **Quarry Prince, aged six**<br>Ein kleiner Junge mit Schaufel, Eimer und zu großer Krone | 290 Leben<br>47 % Power<br>0,45 s Pause | Quick Jab, Heavy Swing | Die Welle nimmt alles mit: den Turm stehen lassen, dann schaut er ihm nach |

## Supper

**Ein Abend mit vielen: Helfer rufen, salzen, und jeder bekommt noch etwas.**

Farben: `#A884D8` `#FFF0D8` `#7CC0A8` `#20162C`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Bread Knife** | 1 Auto<br>3er-Combo | 0,35 / 0,35 / 0,8 s<br>Kraft +1 / +1 / +1 | Two thin slices and a thick one for 5, 5 and 13. |
| **Second Bowl** | 2 Heilung<br>Einzeln | 0,9 s<br>Kraft −3<br>CD 12 s | Heal 28.<br>*Next: Any other skill heals 6.* |
| **Table for Ten** | 3/4 Frei<br>Einzeln | 1,4 s<br>Kraft −6 | Hit for 28 and call 1 Helper.<br>*20 seconds: A new Helper comes every 8 seconds.* |
| **Folded Swan** | 3/4 Frei<br>Einzeln | 0,5 s<br>Kraft −2<br>CD 9 s | Hit for 20 and gain Haste for 3 seconds.<br>*Next: A hit does 8 more.* |
| **Pass the Salt** | 3/4 Frei<br>Einzeln | 0,4 s<br>Kraft −1<br>CD 9 s | Put 4 Cracked on the foe.<br>*Next: Any other skill gives 1 energy.* |

**Was man beim Treffer sieht**

- **Bread Knife**
  - *Bread Knife:* Ein dünner Schnitt mit Krümeln.
  - *Second Slice:* Noch ein dünner Schnitt.
  - *Thick Slice:* Das Messer fällt durch den ganzen Laib.
- **Second Bowl:** Eine zweite Schüssel dampft, und niemand fragt, für wen.
- **Table for Ten:** Ein langer Tisch schiebt sich durch den Gegner, und jemand setzt sich dazu.
- **Folded Swan:** Ein Schwan aus Stoff gleitet durch den Gegner.
- **Pass the Salt:** Eine Prise Salz rieselt, und überall knistert es.

**Synergien**

- Pass the Salt + Table for Ten: Gesalzen trifft der lange Tisch härter
- Table for Ten + Long Queue: Viele Helfer am selben Tisch
- Folded Swan + Runaway Cart: Der Schwan gibt die Eile, der Wagen nutzt sie

### Area: Supper Square

Ein Dorfplatz am Abend mit Lichterketten und einem runden Tisch in der Mitte.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Napkin**<br>Eine gefaltete Serviette, die sich für einen Schwan hält | 115 Leben<br>36 % Power<br>0,5 s Pause | Quick Jab, Guard | Mit Schild: Geduld |
| Boss: **The Tablecloth**<br>Ein kariertes Tischtuch mit einem Gesicht aus Falten | 370 Leben<br>50 % Power<br>0,45 s Pause | Quick Jab, Heavy Swing | Liegt es über allem, zieht ein teurer Zug es weg, perfekt bleibt jedes Glas stehen |

## Shelf

**Festhalten und loslassen: jeder teure Zug lässt etwas für den nächsten zurück.**

Farben: `#4C7CF0` `#D8F4C8` `#6CAC88` `#0C1430`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Razor Clam** | 1 Auto<br>2er-Combo | 0,45 / 0,75 s<br>Kraft +1 / +1 | Snaps twice for 6 and 12. |
| **Kelp Broth** | 2 Heilung<br>Einzeln | 0,8 s<br>Kraft −2<br>CD 10 s | Heal 20 and shake off one debuff.<br>*Next: Any other skill heals 7.* |
| **Boat Nap** | 2 Heilung<br>Einzeln | 0,9 s<br>Kraft −1<br>CD 11 s | Heal 30.<br>*20 seconds: You gain 1 energy every 4 seconds.* |
| **Anchor Drop** | 3/4 Frei<br>Einzeln | 1,3 s<br>Kraft −6 | Hit for 40.<br>*Link: A slowed foe takes 10 more.*<br>*Next: A hit does 10 more.* |
| **Hold Tight** | 3/4 Frei<br>Einzeln | 0,5 s<br>Kraft −2<br>CD 7 s | Hit for 12 and gain Shield 10.<br>*Next: A hit does 10 more.* |
| **Molted Plate** | 3/4 Frei<br>Einzeln | 0,6 s<br>Kraft −2<br>CD 10 s | Shield 30.<br>*Next: Any other skill gives Regen for 6 seconds.* |

**Was man beim Treffer sieht**

- **Razor Clam**
  - *Razor Clam:* Eine schmale Muschel schnappt zu.
  - *Snap Shut:* Die Muschel klappt weit auf und schnappt noch einmal zu.
- **Kelp Broth:** Eine Schüssel Tangbrühe dampft auch unter Wasser.
- **Boat Nap:** Ein kleines Boot schaukelt, und ein Z steigt auf.
- **Anchor Drop:** Ein Anker sinkt erst langsam und kommt dann sehr plötzlich an.
- **Hold Tight:** Eine blaue Kette legt sich um alles und zieht fest.
- **Molted Plate:** Blauschwarze Schalen legen sich wie Ziegel davor.

**Synergien**

- Hold Tight + Anchor Drop: Erst festhalten, dann trifft der Anker härter
- Anchor Drop + Double Knot: Der Knoten bremst, der Anker trifft den Langsamen
- Molted Plate + Nightcap: Zweimal Regen, der sich addiert

### Area: The Quiet Shelf

Der Meeresgrund vor Low Tide: blau, langsam, Seegras in Reihen und leere Panzer in allen Größen.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Tangle**<br>Seegras, das jemanden zum Festhalten gefunden hat | 125 Leben<br>35 % Power<br>0,6 s Pause | Blade, Guard | Mit Schild: Geduld |
| **Empty Shell**<br>Ein leerer Panzer, der sich benimmt, als wäre jemand darin | 125 Leben<br>35 % Power<br>0,7 s Pause | Blade, Heavy Swing | Langsam und zäh |
| **Drifter**<br>Eine Qualle mit Koffer | 105 Leben<br>35 % Power<br>0,5 s Pause | Quick Jab, Kick | Schnell und dünn |
| Boss: **The Undertow**<br>Ein langer Umhang ohne jemanden darin, im Saum alles, was sie je mitgenommen hat | 250 Leben<br>44 % Power<br>0,45 s Pause | Quick Jab, Heavy Swing | Nach jedem Sog kommt ihr großer Zug: vorher festhalten, dann trifft er halb so stark |

## Plot

**Gärtnern: Gift säen und dann groß ernten.**

Farben: `#6C9C48` `#F4E4B8` `#A878A8` `#22301C`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Garden Fork** | 1 Auto<br>3er-Combo | 0,4 / 0,4 / 0,85 s<br>Kraft +1 / +1 / +1 | Digs three times for 5, 5 and 13. |
| **Compost Tea** | 2 Heilung<br>Einzeln | 0,8 s<br>Kraft −2<br>CD 11 s | Heal 23 and shake off one debuff.<br>*Next: A hit gives 2 Poison.* |
| **Prize Turnip** | 3/4 Frei<br>Einzeln | 1,3 s<br>Kraft −6 | Hit for 32.<br>*Link: A poisoned foe takes 10 more.*<br>*Next: Any other skill heals 6.* |
| **Row of Beans** | 3/4 Frei<br>Einzeln | 0,6 s<br>Kraft −2<br>CD 10 s | Shield 16.<br>*20 seconds: The foe gets 1 Poison every 5 seconds.* |
| **Guest Robe** | 3/4 Frei<br>Einzeln | 0,7 s<br>Kraft −2<br>CD 11 s | Shield 14 and Regen for 4 seconds.<br>*20 seconds: You take 8% less damage.* |

**Was man beim Treffer sieht**

- **Garden Fork**
  - *Garden Fork:* Eine Grabegabel sticht kurz zu.
  - *Second Row:* Die Gabel sticht gleich daneben noch einmal zu.
  - *Dig It Over:* Die Gabel hebt eine ganze Scholle Erde aus.
- **Compost Tea:** Ein Becher mit etwas sehr Braunem dampft.
- **Prize Turnip:** Eine preisgekrönte Rübe kommt von oben und ist größer als gedacht.
- **Row of Beans:** Bohnenstangen schießen in einer Reihe aus dem Boden.
- **Guest Robe:** Ein sehr weicher weißer Mantel legt sich um beide.

**Synergien**

- Row of Beans + Prize Turnip: Die Bohnen vergiften, die Rübe trifft Vergiftete härter
- Compost Tea + Heavy Swing: Der Tee gibt dem nächsten Treffer Gift mit
- Guest Robe + Molted Plate: Schild und Regen zusammen

### Area: The Shared Garden

Ein verwilderter Garten mit zwei Toren, in den sich niemand traut.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Hedge Clipper**<br>Ein Heckenschneider, der alles gleich hoch haben will | 130 Leben<br>42 % Power<br>0,6 s Pause | Blade, Guard | Mit Schild: Geduld |
| **Turnip**<br>Eine Rübe, die sich beim Wachsen nicht stören lässt | 120 Leben<br>44 % Power<br>0,5 s Pause | Quick Jab, Kick | Schnell |
| Boss: **The Topiary**<br>Ein Buchsbaum, von einer Seite Pfau, von der anderen Teekanne | 340 Leben<br>56 % Power<br>0,45 s Pause | Quick Jab, Heavy Swing | Beim Drehen mit einem teuren Zug treffen, dann bleibt er stecken |

## Hedge

**Gute Nachbarschaft: abwechseln lohnt sich, jeder teure Zug hilft dem nächsten.**

Farben: `#8CB4D8` `#FCF4E0` `#5C8C5C` `#26304C`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Long Shears** | 1 Auto<br>2er-Combo | 0,35 / 0,8 s<br>Kraft +1 / +1 | Snips twice for 4 and 13. |
| **Borrowed Sugar** | 2 Heilung<br>Einzeln | 0,7 s<br>Kraft −2<br>CD 11 s | Heal 25.<br>*Next: Any other skill gives 1 energy.* |
| **Shared Sweater** | 3/4 Frei<br>Einzeln | 1,1 s<br>Kraft −5 | Hit for 20 and gain Shield 12.<br>*Next: Any other skill gives Shield 6.* |
| **Hedge Trim** | 3/4 Frei<br>Einzeln | 0,5 s<br>Kraft −2<br>CD 8 s | Hit for 24 and remove a buff.<br>*Next: A hit does 7 more.* |
| **Good Fence** | 3/4 Frei<br>Einzeln | 0,6 s<br>Kraft −2<br>CD 10 s | Shield 16 and slow the foe for 3 seconds.<br>*Next: A hit does 6 more.* |

**Was man beim Treffer sieht**

- **Long Shears**
  - *Long Shears:* Eine lange Schere schnippt einmal zur Probe.
  - *Clean Cut:* Die Schere schneidet einen ganz geraden Strich.
- **Borrowed Sugar:** Eine geliehene Tasse Zucker rieselt herab.
- **Shared Sweater:** Ein Pullover mit zwei Halslöchern stülpt sich über alles.
- **Hedge Trim:** Blätter fliegen, und eine Seite ist danach kürzer.
- **Good Fence:** Ein Lattenzaun klappt aus dem Boden, das Tor bleibt zu.

**Synergien**

- Good Fence + Hedge Trim: Erst der Zaun, dann der Schnitt
- Borrowed Sugar + Shared Sweater: Der Zucker zahlt einen Teil des Pullovers zurück
- Good Fence + Anchor Drop: Der Zaun bremst, der Anker trifft den Langsamen

### Area: Hedge Street

Eine Straße, in der links und rechts der Hecke genau dasselbe steht.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Yes-Bird**<br>Ein Vogel, der schon nickt, bevor man etwas sagt | 110 Leben<br>37 % Power<br>0,5 s Pause | Quick Jab, Guard | Schnell, mit Schild |
| **Doorbell**<br>Eine Türklingel auf Beinen, die nie gedrückt wird | 140 Leben<br>37 % Power<br>0,7 s Pause | Blade, Kick | Langsam |
| Boss: **The Twins Next Door**<br>Zwei Schildkröten in einem Pullover | 250 Leben<br>36 % Power<br>0,45 s Pause | Quick Jab, Heavy Swing | Laden zwei Balken zugleich, der untere ist ein Ärmel, der Treffer schluckt |

## Hall

**Widerspruch: unterbrechen, wenn alle nicken.**

Farben: `#D8B45C` `#FCF4E0` `#8C6C9C` `#2C2438`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Little Mallet** | 1 Auto<br>2er-Combo | 0,45 / 0,9 s<br>Kraft +1 / +1 | Knocks twice for 5 and 15. |
| **Fresh Air** | 2 Heilung<br>Einzeln | 0,9 s<br>Kraft −3<br>CD 12 s | Heal 26 and shake off two debuffs.<br>*Next: Any other skill heals 6.* |
| **Counter Vote** | 3/4 Frei<br>Einzeln | 1,4 s<br>Kraft −6 | Interrupts and hits for 30.<br>*Next: A hit does 8 more.* |
| **Point of Order** | 3/4 Frei<br>Einzeln | 0,4 s<br>Kraft −1<br>CD 8 s | Interrupts and hits for 8.<br>*Next: A hit does 6 more.* |
| **Show of Hands** | 3/4 Frei<br>Einzeln | 0,8 s<br>Kraft −3<br>CD 10 s | Call 2 Helpers.<br>*20 seconds: You gain 1 Rage every 6 seconds.* |

**Was man beim Treffer sieht**

- **Little Mallet**
  - *Little Mallet:* Ein kleiner Hammer klopft höflich auf das Pult.
  - *Order, Please:* Der kleine Hammer klopft weniger höflich.
- **Fresh Air:** Ein Fenster geht auf, und alle atmen durch.
- **Counter Vote:** Ein riesiger Stimmzettel mit einem Kreuz landet flach auf allem.
- **Point of Order:** Ein ausgestreckter Zeigefinger tippt genau einmal.
- **Show of Hands:** Zwei Hände gehen hoch und kommen mit.

**Synergien**

- Point of Order + Little Mallet: Nach dem Einwand klopft der Hammer härter
- Show of Hands + Full House: Noch mehr Helfer
- Fresh Air + Heavy Swing: Nach der frischen Luft heilt auch der schwere Schlag

### Area: The Quiet Parliament

Ein Saal mit hundert Sitzen, in dem alle dafür sind.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Raised Hand**<br>Ein Ärmel mit einer Hand, die seit Jahren oben ist | 125 Leben<br>31 % Power<br>0,55 s Pause | Quick Jab, Heavy Swing | Holt weit aus: den großen Zug unterbrechen |
| Boss: **Madam Speaker**<br>Eine Gans am Pult mit einem Glöckchen | 350 Leben<br>38 % Power<br>0,45 s Pause | Quick Jab, Heavy Swing | Während der Abstimmung perfekt treffen gilt als Nein, drei davon machen sie sprachlos |

## Queue

**Höflich warten und dann im richtigen Moment vordrängeln.**

Farben: `#D8B45C` `#FFF8E0` `#4C8C94` `#28243C`

| Skill | Slot | Zeit, Kraft | Text im Spiel |
|---|---|---|---|
| **Walking Stick** | 1 Auto<br>3er-Combo | 0,35 / 0,35 / 0,85 s<br>Kraft +1 / +1 / +1 | Taps twice for 4, then pokes for 13. |
| **After You** | 2 Heilung<br>Einzeln | 0,8 s<br>Kraft −2<br>CD 11 s | Heal 29.<br>*Next: A hit does 12 more.* |
| **Hat Tip** | 2 Heilung<br>Einzeln | 0,5 s<br>Kraft −1<br>CD 9 s | Heal 18 and shake off one debuff.<br>*Next: Any other skill gives Haste for 4 seconds.* |
| **Push In** | 3/4 Frei<br>Einzeln | 0,9 s<br>Kraft −5 | Hit for 31.<br>*Link: A slowed foe takes 10 more.*<br>*Next: A hit does 8 more.* |
| **Velvet Rope** | 3/4 Frei<br>Einzeln | 0,6 s<br>Kraft −2<br>CD 10 s | Shield 20.<br>*20 seconds: The foe is slowed for 2 seconds every 6 seconds.* |
| **Wait Your Turn** | 3/4 Frei<br>Einzeln | 0,5 s<br>Kraft −2<br>CD 8 s | Interrupts and hits for 20.<br>*Next: Any other skill gives Shield 9.* |

**Was man beim Treffer sieht**

- **Walking Stick**
  - *Walking Stick:* Ein Spazierstock tippt kurz an.
  - *Second Tap:* Der Stock tippt gleich noch einmal.
  - *Firm Poke:* Der Stock schiebt den Gegner einen Schritt weiter.
- **After You:** Eine Hand im weißen Handschuh weist nach vorn.
- **Hat Tip:** Ein Hut hebt sich kurz und setzt sich wieder.
- **Push In:** Eine Schulter schiebt sich vor alle anderen.
- **Velvet Rope:** Eine Kordel spannt sich zwischen zwei Pfosten.
- **Wait Your Turn:** Eine Hand hält alles auf, ein Schuh tippt auf den Boden.

**Synergien**

- Velvet Rope + Push In: Die Kordel bremst, das Vordrängeln trifft den Langsamen
- Good Fence + Push In: Auch der Zaun bremst
- Hat Tip + Wait Your Turn: Nach dem Hut kommt der Einwurf schneller

### Area: The Long Queue

Eine Passstraße, auf der alle in einer Reihe wohnen und warten.

| Gegner | Werte | Skills | Trick |
|---|---|---|---|
| **Hat Tipper**<br>Ein Hut, der sich selbst zieht, niemand ist darunter | 115 Leben<br>29 % Power<br>0,45 s Pause | Quick Jab, Guard | Schnell, mit Schild |
| **Folding Chair**<br>Ein Klappstuhl, der sich anbietet und es sich anders überlegt | 140 Leben<br>27 % Power<br>0,65 s Pause | Blade, Heavy Swing | Holt weit aus |
| **Price Tag**<br>Ein Preisschild an einer Schnur, das Plätze ganz hinten verkauft | 120 Leben<br>27 % Power<br>0,5 s Pause | Quick Jab, Kick | Unterbricht |
| Boss: **The Doorman**<br>Der Türsteher aus Midnight im Urlaub, mit Sonnenhut | 340 Leben<br>42 % Power<br>0,45 s Pause | Quick Jab, Heavy Swing | Wartet nach jedem Zug, bis der Spieler einen Skill benutzt. Wer in die zweite Hälfte seines großen Zugs trifft, drängelt sich vor |

## Balance

Rechengröße: 1 Punkt = 1 Schaden. Ein Skill darf wert sein:

- 18 Punkte je Sekunde Ladezeit
- 3 Punkte je Kraft, die er kostet
- 1,5 Punkte je Sekunde Abklingzeit
- ein Passive höchstens 2 Punkte pro Sekunde, es wird vom Knopf abgezogen
- Heilung und Shield zusammen höchstens 2,3 pro Sekunde. Das ist die wichtigste Grenze: Gegner machen nur etwa 3 bis 6 Schaden pro Sekunde

Daraus folgt: Heilung ist groß, aber etwa einmal pro Kampf. Alle Skills liegen im Rahmen (`balance.py`).

Zusätzlich spielt ein simulierter Held ganze Läufe. Zur Eichung lief Blade, Blood, Poison und Kick auf der Green Meadow: 8,5 s je Kampf. Der Go-Test des heutigen Spiels misst dort 8,7 s.

Siege von 20 Läufen, durchschnittlicher Spieler (gemessen am ersten Entwurf, vor den Folgeeffekten; aktuelle Werte misst `go test ./core -run Balance -v`):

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
| 2 | **Fire**<br>Cinder Works, Rang 2, 10 Ebenen | `consume`, `auto`, Blind, Burn, Thorns, `hit_taken` | Größte Wirkung für wenig Regeln und Martins eigenes Beispiel (Ember Fists). |
| 3 | **Wild**<br>Jungle, Rang 2, 10 Ebenen | Combo bleibt oben, `hp_below`, `heal`, `damage_taken`, Helper | Der Dschungel ist schon im Spiel. Bringt Helfer und die Combo, die oben bleibt. |
| 4 | **Earth**<br>Broken Quarry, Rang 3, 10 Ebenen | `any` | Braucht keine einzige neue Regel mehr, nur Daten und Bilder. |
| 5 | **Forest**<br>Mosswood, Rang 3, 10 Ebenen | nichts | Fast nur Daten. Gibt den ersten Durchhalte-Stil. |
| 6 | **Ritual**<br>Graveyard, Rang 3, 12 Ebenen | `lose_hp`, Hex, Weak, `low_hp` | Der Friedhof ist schon im Spiel. Helfer sind seit Wild da, jetzt kann man sie opfern. |
| 7 | **Frost**<br>Silent Lake, Rang 4, 10 Ebenen | nichts | Nur ein neuer Passiv-Wert. Guter Gegenpol zu Fire. |
| 8 | **Shadow**<br>Dusk Rooftops, Rang 4, 10 Ebenen | Decoy, Veil | Bringt Decoy und Veil. |
| 9 | **Illusion**<br>Glass Fair, Rang 5, 10 Ebenen | Haste | Baut auf Decoy auf, dazu Haste. |
| 10 | **Storm**<br>Thunder Mast, Rang 5, 10 Ebenen | `gate`, `early_finish` | Nutzt das Timing. Lohnt sich erst, wenn Spieler das Gate beherrschen. |
| 11 | **Clockwork**<br>Midnight Tower, Rang 6, 10 Ebenen | `speed_cooldowns` | Braucht mehrere Skills mit Abklingzeit im Bestand, damit sich das Kürzen lohnt. |
| 12 | **Mesmer**<br>The Mute Opera, Rang 6, 10 Ebenen | `drain_energy`, `strip`, `interrupt` | Ist erst spannend gegen Gegner mit Buffs und großen Zügen. |
| 13 | **Neon**<br>Neon Alley, Rang 7, 12 Ebenen | `energy` | Meiste Sonderregeln, größter optischer Sprung. Gutes Finale. |
| 14 | **Survey**<br>The Clean Square, Rang 8, 10 Ebenen | nichts | Vierter Akt, erstes Gebiet: nur Daten. |
| 15 | **Paint**<br>Grey Alley, Rang 8, 10 Ebenen | nichts | Vierter Akt, zweites Gebiet: nur Daten. |
| 16 | **Office**<br>Room 101, Rang 8, 10 Ebenen | nichts | Vierter Akt, drittes Gebiet: nur Daten. |
| 17 | **Parcels**<br>The Moon Aisle, Rang 13, 6 Ebenen | nichts | Fünfter Akt, erstes Gebiet: nur Daten. |
| 18 | **Night Mail**<br>The Dream Aisle, Rang 13, 6 Ebenen | nichts | Fünfter Akt, zweites Gebiet: nur Daten. |
| 19 | **Sea Freight**<br>The Sea Cellar, Rang 13, 5 Ebenen | nichts | Fünfter Akt, drittes Gebiet: nur Daten. |
| 20 | **Hundred Doors**<br>Doorstep Pass, Rang 15, 5 Ebenen | nichts | Sechster Akt, erstes Gebiet: nur Daten. |
| 21 | **Carrot Trade**<br>Carrot Market, Rang 15, 5 Ebenen | nichts | Sechster Akt, zweites Gebiet: nur Daten. |
| 22 | **Last Swim**<br>The Last of July, Rang 15, 5 Ebenen | nichts | Sechster Akt, drittes Gebiet: nur Daten. |
| 23 | **Kitchen**<br>Crumbly Corner, Rang 16, 10 Ebenen | nichts | Siebter Akt: nur Daten. |
| 24 | **Crystal**<br>Singing Caves, Rang 16, 10 Ebenen | nichts | Achter Akt: nur Daten. |
| 25 | **Shore**<br>The White Beach, Rang 17, 10 Ebenen | nichts | Neunter Akt, erstes Gebiet: nur Daten. |
| 26 | **Paint**<br>Almost Town, Rang 17, 10 Ebenen | nichts | Neunter Akt, zweites Gebiet: nur Daten. |
| 27 | **Picnic**<br>Checkered Hill, Rang 18, 10 Ebenen | nichts | Zehnter Akt: nur Daten. |
| 28 | **Fair**<br>Serious Fair, Rang 19, 10 Ebenen | nichts | Elfter Akt, erstes Gebiet: nur Daten. |
| 29 | **Jokes**<br>Echo of a Laugh, Rang 19, 10 Ebenen | nichts | Elfter Akt, zweites Gebiet: nur Daten. |
| 30 | **House**<br>Number 44, Rang 20, 10 Ebenen | nichts | Zwölfter Akt: nur Daten. |
| 31 | **Post**<br>Sorting Hall, Rang 21, 10 Ebenen | nichts | Dreizehnter Akt, erstes Gebiet: der Boss lehrt Haste. |
| 32 | **Waiting**<br>Waiting Room, Rang 21, 10 Ebenen | nichts | Dreizehnter Akt, zweites Gebiet: Eile für andere Skills. |
| 33 | **Lane**<br>Short Trousers Lane, Rang 22, 10 Ebenen | nichts | Vierzehnter Akt, erstes Gebiet: nur Daten. |
| 34 | **Noon**<br>The Blue Noon, Rang 22, 10 Ebenen | nichts | Vierzehnter Akt, zweites Gebiet: nur Daten. |
| 35 | **Supper**<br>Supper Square, Rang 22, 10 Ebenen | nichts | Vierzehnter Akt, drittes Gebiet: nur Daten. |
| 36 | **Shelf**<br>The Quiet Shelf, Rang 23, 9 Ebenen | nichts | Fünfzehnter Akt: nur Daten. |
| 37 | **Plot**<br>The Shared Garden, Rang 24, 10 Ebenen | nichts | Sechzehnter Akt: nur Daten. |
| 38 | **Hedge**<br>Hedge Street, Rang 24, 10 Ebenen | nichts | Sechzehnter Akt: nur Daten. |
| 39 | **Hall**<br>The Quiet Parliament, Rang 24, 10 Ebenen | nichts | Sechzehnter Akt: nur Daten. |
| 40 | **Queue**<br>The Long Queue, Rang 25, 10 Ebenen | nichts | Siebzehnter Akt: nur Daten. |

## Noch offen

- **Freischalten:** Vorschlag: Jeder Boss-Sieg gibt drei Skills aus dem Set zur Auswahl, einen behält man. Noch nicht entschieden.
- **Defensive Loadouts** halten im Test doppelt so lange durch wie offensive, brauchen aber länger. Das Leben bleibt ja zwischen den Kämpfen erhalten. Ein Bonus für schnelle Siege würde das ausgleichen.
- **Schwächste Skills im Test:** Call Guests, Redline und Bone Pact lohnen sich nur mit dem passenden Partner.
- **Zahlen sind Startwerte.** Der simulierte Spieler plant nicht voraus und unterschätzt Combos aus zwei Skills.
