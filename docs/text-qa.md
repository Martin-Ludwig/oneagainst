# Text-QA

Jeder neue oder geänderte Text geht vor dem Release hier durch, gelesen von jemandem, der ihn nicht geschrieben hat. Bei nur einer Session ist das ein eigener Durchgang nach dem Schreiben.

So geht es: das Gespräch der Reihe nach lesen, wie beim ersten Spielen und ohne vorher in die Story-Notizen zu sehen. `go test ./core -run Riddle` findet nur grobe Fälle. Jede Zeile wird gelesen.

Eine Zeile fällt durch, wenn eine Antwort Nein ist (Frage 11 gilt für den ganzen Akt):

1. **Laut gesprochen:** Würde ein Mensch das so zu jemandem sagen, der vor ihm steht?
2. **Satzbau:** Steht erst das Subjekt, dann das Verb? Nicht „One sea we had“, nicht „Hummed, you did“, auch nicht als Eigenart einer Figur.
3. **Ganzer Satz:** Sind Subjekt und Verb da? Kurze Antworten sind erlaubt („Every morning.“), weggelassene Subjekte („Fixed it.“) und übrig gebliebene Verben („Counts.“) nicht.
4. **Verständlich:** Ist nur mit dem bisher Gespielten klar, wer oder was gemeint ist? Ein Rätsel darf offen bleiben, wenn die Figuren merken, dass es eines ist.
5. **Antwort:** Geht die Zeile auf die davor ein?
6. **Kein Sinnspruch:** Sagt sie etwas, statt nur klug zu klingen?
7. **Nichts angehängt:** Kein zweiter kurzer Satz, der erklärt oder tröstet.
8. **Stimme:** Kommt sie aus dem, was der Figur wichtig ist, und nicht aus falscher Grammatik? Eine Marotte höchstens einmal je Gespräch.
9. **Zweck:** Weiß man danach etwas Neues über die Handlung oder eine Figur?
10. **Vor einem Kampf:** Ist klar, wer das ist, was er will und warum gekämpft wird?
11. **Unverbraucht:** Braucht genau dieser Akt den Leuchtturmwärter, den leeren Stuhl, die elf Jahre Warten? `python3 tools/act.py worn` zählt solche Wörter in den neuen Zeilen, mit Dateinamen dahinter auch in Story-Texten. Es warnt nur.

Im Zweifel hinschreiben, was man einer Freundin sagen würde.
