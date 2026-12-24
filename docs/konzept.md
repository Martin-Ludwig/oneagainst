# Spielkonzept (Arbeitsstand)

Vorlage: HvsG2 (nur Design). Alle Anzeigenamen sind vorläufig.

## Entschieden

- Kampf 1 gegen 1 in Echtzeit, mit Dungeon-Auswahl und Fortschritt.
- Grundangriff per Antippen; in den Optionen auf automatisch umstellbar.
- Gegner wachsen nicht mit den Upgrades des Helden mit.
- Gold kauft Vorräte; der Eintritt in ein Gebiet verbraucht Vorräte.
- Erfahrung ist der dauerhafte Fortschritt. Zusätzlich gibt es im Dungeon eine Stufe.

- Das erste Gebiet kostet keine Vorräte.
- Bei Niederlage ist alles aus dem Lauf verloren.
- Talentpunkte bleiben und kommen aus dem Level.

## In 0.2.0 umgesetzt (Startwerte, noch abzustimmen)

- Gold je Gegner, beim Boss das Fünffache; ausgezahlt erst beim Sieg.
- 1 Talentpunkt je erreichtem Level, gutgeschrieben beim Sieg.
- Erfahrung: Durchschnitt der restlichen Lebenspunkte über alle Ebenen.
- Alle Namen und Zahlen: `core/content.go`.

## Kampfsystem „Balkenkampf“ (umgesetzt)

Spielregeln aus dem [Design-Doc](https://claude.ai/artifact/7VLfb9UE8LyKZTZm3ro3dx); dessen Technikvorgaben gelten nicht (es bleibt Go/Raylib, Web und RG35).

1. Balken, Hieb, Early Finish, Counter, Trainingspuppe (Training-Bildschirm, umgesetzt).
2. Ketten mit Finisher, Kraft, Angriff, Gift und Blut (im Training, umgesetzt in 0.3.0).
3. Gegner mit eigener Kette, Sofort-Skill Tritt, Figuren mit Trefferwirkung und Ton (umgesetzt in 0.4.0, Ton seit 0.4.1 standardmäßig aus). Der Balkenkampf hat den alten Kampf im Lauf ersetzt.

Abweichungen vom Design-Doc:

- Alle Balken dauern ein Viertel länger (Hieb 0,5 s), weil 0,4 s zu schnell war.
- Eine offene Kette verfällt deshalb nach 2,5 s statt 2 s. Sonst ginge die „erste Kombo“ kaum noch auf.
- Gegner im Lauf haben 80 bis 250 Leben und 25 bis 40 % Schaden (je Ebene etwas mehr) statt fest 200 und 40 %, weil der Held sein Leben über 8 bis 12 Kämpfe behält.

Im Doc offen, so umgesetzt:

- Gift stapelt sich, Blutung nicht, sie beginnt nur von vorn.
- Gegner beginnen Gift und Blut erst, wenn die Kraft für die ganze Kette reicht. So kündigt sich der Finisher an.
- Ein unterbrochener Gegner ist 1 s benommen und lässt die Kette ruhen, bis sie verfallen ist. Kann er nur angreifen, macht er danach weiter.
- Ein Levelaufstieg im Lauf gibt 10 Leben und 15 % Schaden.

`go test ./core -run Balance -v` spielt jedes Gebiet mit simulierten Spielern und zeigt Siege und Kampfdauer.

## Später

- Karten beim Levelaufstieg, Beute (Finisher), Talente, Stun und Ausbruch.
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
| Aktion auf dem Balken | `Move` |
| Skill mit drei Stufen | `Skill`, sein Stand im Kampf `Chain` |
| Sofort-Skill | `Instant` |
| Kämpfer (Held, Gegner, Puppe) | `Fighter`, Gegner mit eigenem Verhalten `Enemy` |
