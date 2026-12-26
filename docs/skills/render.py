#!/usr/bin/env python3
"""Writes SKILLS.md from skills.json. Change the data there, never in SKILLS.md."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, "skills.json"), encoding="utf-8"))
V, R, B = D["vocabulary"], D["rules"], D["balance"]
SKILLS = {s["id"]: s for s in D["skills"]}
NAME = {s["id"]: s["name"] for s in V["statuses"]}
STAGES = sum(len(s["stages"]) for s in D["skills"])
ORDER = {o["set"]: o for o in D["buildOrder"]}
SLOT = {"auto": "1 Auto", "heal": "2 Heilung", "free": "3/4 Frei"}
STAND = {"yes": "gibt es", "new": "neu", "partly": "teilweise"}
out = []


def p(*lines):
    out.extend(lines or [""])


def table(head, rows):
    p("| " + " | ".join(head) + " |", "|" + "---|" * len(head))
    p(*("| " + " | ".join(str(c) for c in r) + " |" for r in rows))
    p()


def sec(ms):
    return f"{ms / 1000:g} s".replace(".", ",") if ms else "sofort"


def signed(n):
    return f"+{n}" if n > 0 else str(n).replace("-", "−")


def cost(s):
    parts = [" / ".join(sec(st["chargeMs"]).replace(" s", "") for st in s["stages"]) + (" s" if s["stages"][0]["chargeMs"] else "")]
    if any(st["energy"] for st in s["stages"]):
        parts.append("Kraft " + " / ".join(signed(st["energy"]) for st in s["stages"]))
    if s["cooldown"]:
        parts.append(f"CD {s['cooldown']} s")
    return "<br>".join(parts)


def shape(s):
    n = len(s["stages"])
    if n == 1:
        return "Einzeln"
    return f"{n}er-Combo" + (", bleibt oben" if s["combo"] == "hold" else "")


p("# The Adventures of Tau & Riva: Skills", "",
  f"{len(D['skills'])} Skills in {len(D['sets'])} Sets, {STAGES} Stufen (so viele Bilder), {sum(len(t['enemies']) + 1 for t in D['sets'])} Gegner. "
  "Alles baut auf denselben 16 Zuständen auf, deshalb bleibt jeder Skill reine Datei.", "",
  "Als Erstes bauen: **Basic + Fire**. Die Reihenfolge danach steht am Ende.", "",
  "Diese Datei entsteht aus `skills.json` (`python3 render.py`). Dort ändern, hier lesen.", "",
  "## Die vier Slots", "")
table(["Slot", "Regel", "Auswahl"], [
    ["1", "Autoangriff. Kostet nie etwas, gibt Kraft", sum(s["slot"] == "auto" for s in D["skills"])],
    ["2", "Heilt immer, manchmal mit Schaden. Kosten frei", sum(s["slot"] == "heal" for s in D["skills"])],
    ["3 und 4", "Alles andere", sum(s["slot"] == "free" for s in D["skills"])]])
one = sum(len(s["stages"]) == 1 for s in D["skills"])
p(f"- **Combo:** denselben Skill mehrmals hintereinander benutzen. {one} Skills haben keine, {sum(len(s['stages']) == 2 for s in D['skills'])} haben zwei Stufen, "
  f"{sum(len(s['stages']) > 2 for s in D['skills'])} haben drei oder vier.",
  "- **Bleibt oben:** die letzte Stufe wiederholt sich, solange man dranbleibt.",
  f"- **Passiv:** {sum(s['passive'] is not None for s in D['skills'])} Skills wirken schon dadurch, dass sie ausgerüstet sind, und haben trotzdem einen Knopf.",
  f"- **Sofort:** {sum(not s['stages'][0]['chargeMs'] for s in D['skills'])} Skills laufen ohne Balken, dafür mit Abklingzeit (CD).", "",
  "## Vokabular", "", "### Debuffs auf dem Gegner", "")


def statuses(kind):
    rows = []
    for s in V["statuses"]:
        if s["kind"] != kind:
            continue
        unit = {"stacks": "Stapel", "seconds": "s", "points": "Punkte", "charge": "Ladung"}[s["unit"]]
        limit = f"höchstens {s['cap']} {unit}" + (f", hält {s['lastsSeconds']} s" if s["lastsSeconds"] else "")
        rows.append([f"**{s['name']}**" + ("" if s["exists"] == "new" else " (gibt es)"), s["rule"], limit, s["see"]])
    table(["Name", "Regel", "Grenze", "Man sieht"], rows)


statuses("debuff")
p("### Buffs auf mir", "")
statuses("buff")
p("### Auslöser für Passives", "")
table(["Auslöser", "Wann"], [[f"`{t['id']}`", t["rule"]] for t in V["triggers"]])
p("### Bedingungen für Boni", "")
table(["Bedingung", "Erfüllt, wenn"], [[f"`{c['id']}`", c["rule"]] for c in V["conditions"]])
p("### Folgeeffekte", "",
  "Skills, die Kraft kosten, haben keine Combo. Sie sind ein einzelner Zug und hinterlassen etwas: einen Zustand, einen Passive oder einen Folgeeffekt für den nächsten Zug eines anderen Skills.", "")
table(["Wartet auf", "Welcher Zug ihn auslöst"], [[f"`{f['id']}`", f["rule"]] for f in V["follows"]])
p("### Effekte", "")
table(["Effekt", "Was er tut", "Stand"], [[f"`{e['id']}`", e["rule"], STAND[e["exists"]]] for e in V["effects"]])
p("### Regeln", "", *("- " + t for t in R["text"]), "",
  "Cleanse entfernt in dieser Reihenfolge: " + ", ".join(NAME[i] for i in V["cleanseOrder"]) + ".",
  "Strip: " + ", ".join(NAME[i] for i in V["stripOrder"]) + ".", "")

for t in D["sets"]:
    o = ORDER[t["id"]]
    mine = [s for s in D["skills"] if s["set"] == t["id"]]
    p(f"## {t['name']}", "", f"**{t['playstyle']}**", "", "Farben: " + " ".join(f"`{c}`" for c in t["palette"]), "")
    table(["Skill", "Slot", "Zeit, Kraft", "Text im Spiel"],
          [[f"**{s['name']}**", f"{SLOT[s['slot']]}<br>{shape(s)}", cost(s),
            s["text"] + (f"<br>*Passive: {s['passive']['text']}*" if s["passive"] else "")
            + (f"<br>*This fight: {s['lasting']['text']}*" if s["lasting"] else "")
            + "".join(f"<br>*Link: {st['link']['text']}*" for st in s["stages"] if st.get("link"))
            + "".join(f"<br>*Next: {st['follow']['text']}*" for st in s["stages"] if st["follow"])] for s in mine])
    p("**Was man beim Treffer sieht**", "")
    for s in mine:
        if len(s["stages"]) == 1:
            p(f"- **{s['name']}:** {s['stages'][0]['impact']}")
        else:
            p(f"- **{s['name']}**")
            p(*(f"  - *{st['name']}:* {st['impact']}" for st in s["stages"]))
    p("", "**Synergien**", "")
    p(*(f"- {' + '.join(SKILLS[i]['name'] for i in y['skills'])}: {y['text']}" for y in t["synergies"]))
    p("", f"### Area: {t['area']['name']}", "", t["area"]["look"], "")
    table(["Gegner", "Werte", "Skills", "Trick"],
          [[("Boss: " if k is t["boss"] else "") + f"**{k['name']}**<br>{k['look']}",
            f"{k['hp']} Leben<br>{k['power']} % Power<br>{sec(k['pauseMs'])} Pause",
            ", ".join(SKILLS[i]["name"] for i in k["skills"]), k["trick"]] for k in t["enemies"] + [t["boss"]]])

p("## Balance", "",
  f"Rechengröße: 1 Punkt = 1 Schaden. Ein Skill darf wert sein:", "",
  f"- {B['perChargeSecond']} Punkte je Sekunde Ladezeit",
  f"- {B['perEnergy']} Punkte je Kraft, die er kostet",
  f"- {str(B['perCooldownSecond']).replace('.', ',')} Punkte je Sekunde Abklingzeit",
  f"- ein Passive höchstens {B['maxPassivePerSecond']:g} Punkte pro Sekunde, es wird vom Knopf abgezogen",
  f"- Heilung und Shield zusammen höchstens {str(B['maxSafePerSecond']).replace('.', ',')} pro Sekunde. Das ist die wichtigste Grenze: Gegner machen nur etwa 3 bis 6 Schaden pro Sekunde",
  "", "Daraus folgt: Heilung ist groß, aber etwa einmal pro Kampf. Alle Skills liegen im Rahmen (`balance.py`).", "",
  "Zusätzlich spielt ein simulierter Held ganze Läufe. Zur Eichung lief Blade, Blood, Poison und Kick auf der Green Meadow: 8,5 s je Kampf. Der Go-Test des heutigen Spiels misst dort 8,7 s.", "",
  "Siege von 20 Läufen, durchschnittlicher Spieler (gemessen am ersten Entwurf, vor den Folgeeffekten; aktuelle Werte misst `go test ./core -run Balance -v`):", "")
RUNS = [("Green Meadow", 20, 20), ("Cinder Works", 20, 20), ("Jungle", 16, 20), ("Broken Quarry", 16, 20), ("Mosswood", 19, 20), ("Graveyard", 19, 20),
        ("Silent Lake", 6, 20), ("Dusk Rooftops", 14, 20), ("Glass Fair", 9, 20), ("Thunder Mast", 20, 20), ("Midnight Tower", 1, 20), ("The Mute Opera", 9, 20), ("Neon Alley", 16, 17)]
table(["Area", "Loadout von heute", "Loadout aus dem Set"], RUNS)
p("Das passende Set gewinnt fast immer. Die späten Areas sind also noch zu leicht, sobald man gut ausgerüstet ist. Der Regler dafür ist die Power der Gegner.", "",
  "### Fünf Kombinationen, die das Spiel sprengen könnten", "",
  "Gemessen: Wie viele immer stärkere Gegner schafft ein Loadout am Stück, ohne Level? Mit Blade, Blood und zwei beliebigen Skills sind es im Mittel 4.", "")
table(["Loadout", "Warum", "Ergebnis", "Gegenmittel"], [
    ["Stone Maul, Oil Can, Guard, Grave Ward", "Zwei Shields lösen sich ab, Oil Can holt sie früher zurück", "19 Gegner, aber 20 s je Kampf", "Shield-Grenze von 40 auf 30"],
    ["Vine Lash, Warm Rain, Ash Cloak, Grave Ward", "Shield, Thorns und Burn: der Gegner tötet sich an der Mauer", "19 Gegner, 17 s je Kampf", "Burn von Ash Cloak nur alle 4 s"],
    ["Vine Lash, Oil Can, Guard, Turn Back", "Zwei Skills verkürzen sich gegenseitig die Abklingzeit", "19 Gegner", "Turn Back verkürzt um 3 statt 4 s"],
    ["Tiger Claw, Bear Hug, Body Double, Turn Back", "Fast immer steht ein Decoy, dazu läuft Haste", "18 Gegner", "Decoy-Grenze von 3 auf 2"],
    ["Stone Maul, Mind Sip, Bone Pact, Stage Fright", "Kraft im Überfluss, jeder große Zug des Gegners kostet ihn 34 Leben und mehr", "Boss mit 230 Leben in 9 s, üblich sind 17 s", "Stage Fright mit 4 s Abklingzeit"]])
p("Lustig starke Builds sind erwünscht. Deshalb sind die Gegenmittel nur Vorschläge: nicht eingebaut und nicht getestet.", "",
  "## Reihenfolge zum Bauen", "", "Geordnet nach neuen Regeln: Jedes Set braucht möglichst wenig, was der Code noch nicht kann.", "")


def new(o):
    names = []
    for w in o["newVocabulary"]:
        kind, i = w.split(":")
        names.append(NAME[i] if kind == "status" else "Combo bleibt oben" if w == "combo:hold" else f"`{i}`")
    return ", ".join(names) or "nichts"


table(["Nr.", "Set und Area", "Neu im Code", "Warum jetzt"],
      [[o["step"], f"**{t['name']}**<br>{t['area']['name']}, Rang {o['rank']}, {o['stages']} Ebenen", "Grundlage: alles, was Basic nutzt" if o["step"] == 1 else new(o), o["why"]]
       for o in D["buildOrder"] for t in D["sets"] if t["id"] == o["set"]])
p("## Noch offen", "",
  "- **Freischalten:** Vorschlag: Jeder Boss-Sieg gibt drei Skills aus dem Set zur Auswahl, einen behält man. Noch nicht entschieden.",
  "- **Defensive Loadouts** halten im Test doppelt so lange durch wie offensive, brauchen aber länger. Das Leben bleibt ja zwischen den Kämpfen erhalten. Ein Bonus für schnelle Siege würde das ausgleichen.",
  "- **Schwächste Skills im Test:** Call Guests, Redline und Bone Pact lohnen sich nur mit dem passenden Partner.",
  "- **Zahlen sind Startwerte.** Der simulierte Spieler plant nicht voraus und unterschätzt Combos aus zwei Skills.", "")
open(os.path.join(HERE, "SKILLS.md"), "w", encoding="utf-8").write("\n".join(out))
