# Text-QA

Jeder neue oder geänderte Text geht vor dem Release hier durch, gelesen von jemandem, der ihn nicht geschrieben hat. Bei nur einer Session ist das ein eigener Durchgang nach dem Schreiben.

**Zuerst diese eine Probe, für jede Zeile:** Sag laut in einem Satz, was die Figur meint. Ist dein Satz klarer als die Zeile, kommt dein Satz ins Spiel. Mehr dazu unter „Geradeheraus“.

Danach die Fragen: das Gespräch der Reihe nach lesen, wie beim ersten Spielen und ohne vorher in die Story-Notizen zu sehen. `go test ./core -run Riddle` findet nur grobe Fälle. Jede Zeile wird gelesen.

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
12. **Keine KI-Sätze:** Kein Satzmuster und kein Wort aus der Liste unten? Diese Frage gilt für jede Zeile.

## Geradeheraus

Martin (1.1.2027): „Can you make the dialogue less mystic and poetic? It's such a weird phrasing, nobody speaks like that.“ Die Zeilen, die er meinte, waren durch alle zwölf Fragen gekommen. Ihre Grammatik stimmte, und für sich gelesen klang jede wie ein netter Einfall. Aber sie deuteten an, statt zu sagen, und wenn das jede Zeile tut, redet niemand mehr wie ein Mensch.

| Muster | So stand es da | So sagt man es |
|---|---|---|
| Andeuten statt sagen | I did what a spoon can do. | Yes, and nobody is going to take it away from me. |
| Der Zusammenhang fehlt | I'd bet ten coins on you. You won, so I got thirty. Then the sea was gone. | Because I'd bet on you. You won, I got thirty coins, and our town lost its sea. |
| Märchenton des Erzählers | The ice melts, and for one evening there is a lake. Whelk finds a band. | The ice has melted, so the Lake Queen can sail again. Whelk has hired a band for her. |
| Pointe statt Antwort | „Who took it?“ „I'm not allowed to take bets on that one.“ | Ask me again when we know each other better. |
| Dinge mit Gefühlen | One rung gave me a funny look. | One rung looked a bit loose. |
| Das Nein fehlt vor dem Kampf | I open it every morning, and there's a meadow behind it. | It's mine now. If you want it back, you'll have to fight me for it. |
| Gewählte Wörter | I find it restful. My hands still know her size. | I can sleep there. I still remember her size. |

- Warum und weshalb aussprechen: because, so, but, then.
- Jede Antwort antwortet auf das, was gefragt wurde.
- Ein Scherz je Gespräch reicht. Er kommt aus der Lage oder daraus, was die Figur will, und die Zeilen darum herum sind ganz gewöhnlich.
- Der Erzähler sagt, was man sieht und wer es tut.
- Ein Geheimnis darf bleiben, aber die Figuren wundern sich darüber wie Menschen: „Who would do that?“

## KI-Wörter und KI-Sätze

Martin (31.12.2026): „Das ist sehr, sehr wichtig.“ `python3 tools/act.py worn` zeigt die Zeilen, die es erkennt. Den Rest findet nur, wer liest.

| Muster | Statt | Besser |
|---|---|---|
| Erst verneinen, dann verbessern | That isn't a ring. It's a screw. | Look at her ring. It's a screw. |
| Nicht nur, sondern auch | It's not just a door. | sagen, was es noch ist |
| Dreiergruppe für den Klang | No noise, no light, no hope. | das eine nennen, das zählt |
| Bruchstücke für die Spannung | Gone. All of it. Overnight. | It was all gone in the morning. |
| Weiser Schlusssatz | Sometimes quiet is an answer too. | mit einer Handlung oder Frage aufhören |
| Gefühl beim Namen genannt | I was so lonely. | zeigen, was die Figur deshalb tut |
| Sofort alles aussprechen | I pushed you away because I was scared. | ausweichen, unterbrechen, etwas anderes sagen |
| Gefühl als Körper | her breath hitched, my heart raced | weglassen |
| Sagen, was die Geschichte bedeutet | We learned that home is people. | weglassen |

Eine Verneinung ist in Ordnung, wenn wirklich jemand das Falsche geglaubt oder gefragt hat.

- **Namen:** Elara, Elias, Elena, Mara, Lyra, Kael, Voss, Vance, Thorne, Aris, Finch, Whispering Woods, Eldoria
- **Wörter:** delve, tapestry, testament, vibrant, crucial, intricate, pivotal, realm, profound, shimmer, whisper, hum, echo, ozone, somehow, unspoken
- **Schon zu oft im Spiel:** nobody, somebody (außer beim Schiff), always, years, quiet, soup

Im Zweifel hinschreiben, was man einer Freundin sagen würde.
