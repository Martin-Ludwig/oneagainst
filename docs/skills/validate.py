#!/usr/bin/env python3
"""Checks skills.json. Prints every problem and exits with 1 if there is one."""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, "skills.json"), encoding="utf-8"))
V = D["vocabulary"]
STATUS = {s["id"]: s for s in V["statuses"]}
TRIGGERS = {t["id"] for t in V["triggers"]}
CONDITIONS = {c["id"]: c["fields"] for c in V["conditions"]}
EFFECTS = {e["id"]: e["fields"] for e in V["effects"]}
FOLLOWS = {f["id"] for f in V["follows"]}
MODES = {m["id"] for m in V["comboModes"]}
SKILLS = {s["id"]: s for s in D["skills"]}
SETS = {s["id"]: s for s in D["sets"]}
ANSWER = {"blind", "decoy", "shield", "weak"}
problems = []


def bad(where, what):
    problems.append(f"{where}: {what}")


def hint(where, what):
    """Worth a look, but no reason to stop."""
    if "-v" in sys.argv:
        print(f"hint: {where}: {what}")


def fields(where, thing, *names):
    if set(thing) != set(names):
        bad(where, f"fields {sorted(set(thing) ^ set(names))} are missing or unknown")


def number(where, x, low=1):
    if type(x) is not int or x < low:
        bad(where, f"{x!r} should be a whole number from {low}")


def text(where, x, most, english=False):
    if not x or x != x.strip():
        bad(where, "empty or padded text")
    if len(x) > most:
        bad(where, f"{len(x)} characters, {most} at most: {x}")
    if english and re.search("[äöüßÄÖÜ]", x):
        bad(where, f"should be English: {x}")


def check_condition(where, c):
    if c.get("is") not in CONDITIONS:
        return bad(where, f"unknown condition {c.get('is')}")
    fields(where, c, "is", *CONDITIONS[c["is"]])
    if "who" in c and c["who"] not in ("self", "foe"):
        bad(where, "who is self or foe")
    if "status" in c:
        if c["status"] not in STATUS:
            return bad(where, f"unknown status {c['status']}")
        number(where, c["min"])
        if c["min"] > STATUS[c["status"]]["cap"]:
            bad(where, "asks for more than the cap")


def check_effect(where, e, passive=None):
    do = e.get("do")
    if do not in EFFECTS:
        return bad(where, f"unknown effect {do}")
    must = {f for f in EFFECTS[do] if not f.endswith("?")}
    may = {f.rstrip("?") for f in EFFECTS[do]} | {"do"}
    if not must <= set(e) or not set(e) <= may:
        bad(where, f"{do} has the fields {sorted(e)}")
    if do == "modify":
        if passive is None or passive["trigger"] != "always":
            bad(where, "modify belongs to a passive with the trigger always")
        if e["stat"] not in V["stats"]:
            bad(where, f"unknown stat {e['stat']}")
        return
    if passive and passive["trigger"] == "always":
        bad(where, "always goes only with modify")
    for f in ("amount", "seconds", "hits"):
        if f in e:
            number(where, e[f], 0 if "per" in e else 1)
    for part in (e, e.get("per")):
        if part and "status" in part and part["status"] not in STATUS:
            return bad(where, f"unknown status {part['status']}")
        if part and "who" in part and part["who"] not in ("self", "foe"):
            bad(where, "who is self or foe")
    if "per" in e:
        fields(where, e["per"], "who", "status", "amount")
        number(where, e["per"]["amount"])
    if do == "apply":
        if e["to"] != ("foe" if STATUS[e["status"]]["kind"] == "debuff" else "self"):
            bad(where, f"{e['status']} goes to the wrong side")
        if e["amount"] > STATUS[e["status"]]["cap"]:
            bad(where, f"{e['status']} above its cap")


def check_upgrade(w, s):
    """What the smith makes of a skill. It comes late in the game, so the build order does not count its words."""
    u = s["upgrade"]
    if not {"text"} < set(u) <= {"text", "cooldown", "charges", "effects"}:
        bad(w, f"has the fields {sorted(u)}, it needs a text and something that changes")
    text(w, u.get("text"), 70, True)
    if s["slot"] == "auto" or len(s["stages"]) != 1:
        bad(w, "only for a skill of one stage that is no auto attack")
    if "cooldown" in u:
        number(w, u["cooldown"])
    if "charges" in u:
        number(w, u["charges"], 2)
        if not u.get("cooldown", s["cooldown"]):
            bad(w, "charges need a cooldown")
    if "effects" in u and not u["effects"]:
        bad(w, "its effects are empty")
    for e in u.get("effects", []):
        check_effect(w, e)


def check_skill(s):
    w = s.get("id", "?")
    fields(w, {k: v for k, v in s.items() if k not in ("cast", "upgrade")}, "id", "set", "name", "slot", "text", "passive", "lasting", "cooldown", "combo", "stages")
    if not re.fullmatch(r"[a-z]+_[a-z]+", w):
        bad(w, "id is set_word")
    if s["set"] not in SETS:
        bad(w, "belongs to no set")
    if s["slot"] not in D["rules"]["slots"]:
        bad(w, f"unknown slot {s['slot']}")
    if s["combo"] not in MODES:
        bad(w, f"unknown combo {s['combo']}")
    text(w, s["name"], 14, True)
    text(w, s["text"], 70, True)
    number(w, s["cooldown"], 0)
    if not s["stages"]:
        return bad(w, "no stages")
    if s["combo"] == "hold" and (s["cooldown"] or len(s["stages"]) < 2):
        bad(w, "hold needs two stages and no cooldown")

    for kind in ("passive", "lasting"):
        p, y = s[kind], f"{w} {kind}"
        if not p:
            continue
        fields(y, p, "trigger", "seconds", "if", "effects", "text")
        if p["trigger"] not in TRIGGERS:
            bad(w, f"unknown trigger {p['trigger']}")
        text(y, p["text"], 70, True)
        number(y, p["seconds"], 1 if p["trigger"] == "interval" else 0)
        if p["if"]:
            check_condition(y, p["if"])
        for e in p["effects"]:
            check_effect(y, e, p)
    if s["lasting"] and (s["slot"] == "auto" or s["lasting"]["trigger"] == "fight_start"):
        bad(w, "a lasting power needs a moment when it starts")
    if s["lasting"] and any(st["follow"] for st in s["stages"]):
        bad(w, "leaves a follow-up or a lasting power, not both")

    if "upgrade" in s:
        check_upgrade(w + " upgrade", s)

    if len(s["stages"]) > 1 and any(st["energy"] < 0 for st in s["stages"]):
        bad(w, "only a free skill has a combo")
    heals = damages = False
    for n, st in enumerate(s["stages"], 1):
        x = f"{w} stage {n}"
        link = st.get("link")
        if link:
            fields(x + " link", link, "if", "effects", "text")
            text(x + " link", link["text"], 60, True)
            check_condition(x + " link", link["if"])
            if link["if"]["is"] != "has":
                bad(x, "only a status links two skills")
            for e in link["effects"]:
                check_effect(x + " link", e)
        fields(x, {k: v for k, v in st.items() if k != "link"}, "name", "chargeMs", "energy", "big", "effects", "bonus", "follow", "impact", "icon")
        text(x, st["name"], 14, True)
        text(x, st["impact"], 200)
        text(x, st["icon"], 200, True)
        number(x, st["chargeMs"], 0)
        if not st["chargeMs"] and (len(s["stages"]) > 1 or not s["cooldown"]):
            bad(x, "an instant has one stage and a cooldown")
        if st["big"] and st["chargeMs"] < D["rules"]["bigMinChargeMs"]:
            bad(x, "too fast for a big move, nobody can answer it")
        if not st["effects"]:
            bad(x, "does nothing")
        for e in st["effects"]:
            check_effect(x, e)
        for b in st["bonus"]:
            fields(x + " bonus", b, "if", "effects")
            check_condition(x + " bonus", b["if"])
            for e in b["effects"]:
                check_effect(x + " bonus", e)
        f = st["follow"]
        if f:
            y = x + " follow"
            fields(y, f, "on", "if", "effects", "text")
            if f["on"] not in FOLLOWS:
                bad(y, f"waits for the unknown move {f['on']}")
            text(y, f["text"], 60, True)
            if f["if"]:
                check_condition(y, f["if"])
            for e in f["effects"]:
                check_effect(y, e)
                if f["on"] in ("any", "heal") and (e["do"] not in ("heal", "gain_energy") and e.get("to") != "self"):
                    bad(y, "only a hit can do something to the foe")
        # Whoever pays gets something that lasts longer than the move.
        lasting = ("apply", "interrupt", "speed_cooldowns")
        if st["energy"] < 0 and not f and not s["passive"] and not s["lasting"] and not any(
                e["do"] in lasting for e in st["effects"] + [e for b in st["bonus"] for e in b["effects"]]):
            bad(x, "costs energy and leaves nothing behind")
        heals |= any(e["do"] == "heal" for e in st["effects"])
        damages |= any(e["do"] == "damage" for e in st["effects"])
        if s["slot"] == "auto" and st["energy"] < 0:
            bad(x, "an auto attack costs nothing")
    if s["slot"] == "auto" and (s["cooldown"] or not damages or not s["stages"][0]["chargeMs"]):
        bad(w, "an auto attack has damage, a bar and no cooldown")
    if s["slot"] == "heal" and not heals:
        bad(w, "a heal skill has to heal")


def answers(s):
    """Whether s stops or softens a big move, fast enough to react to one."""
    for st in s["stages"]:
        if st["chargeMs"] > 600:
            continue
        for e in st["effects"] + [e for b in st["bonus"] for e in b["effects"]]:
            if e["do"] == "interrupt" or e["do"] == "apply" and e["status"] in ANSWER:
                return True
    return False


def words(set_id):
    """All vocabulary that the skills of a set use."""
    out = set()
    for s in D["skills"]:
        if s["set"] != set_id:
            continue
        out.add("combo:" + s["combo"])
        follows = [st["follow"] for st in s["stages"] if st["follow"]]
        out |= {"follow:" + f["on"] for f in follows}
        effects = [e for st in s["stages"] for e in st["effects"] + [x for b in st["bonus"] for x in b["effects"]]]
        effects += [e for f in follows for e in f["effects"]]
        conditions = [b["if"] for st in s["stages"] for b in st["bonus"]] + [f["if"] for f in follows if f["if"]]
        for p in filter(None, (s["passive"], s["lasting"])):
            out.add("trigger:" + p["trigger"])
            effects += p["effects"]
            conditions += [p["if"]] if p["if"] else []
        for e in effects:
            out.add("effect:" + e["do"])
            out |= {"status:" + q["status"] for q in (e, e.get("per", {})) if "status" in q}
            if "stat" in e:
                out.add("stat:" + e["stat"])
        for c in conditions:
            out.add("condition:" + c["is"])
            if "status" in c:
                out.add("status:" + c["status"])
    return out


def check_set(t):
    w = "set " + t["id"]
    # Guests are old friends from other sets, content.go says who they are in this area.
    fields(w, {k: v for k, v in t.items() if k != "guests"}, "id", "name", "playstyle", "palette", "synergies", "area", "enemies", "boss")
    guests = t.get("guests", [])
    for g in guests:
        if not any(g == k["id"] for other in D["sets"] if other is not t for k in other["enemies"]):
            bad(w, f"unknown guest {g}")
    mine = [s for s in D["skills"] if s["set"] == t["id"]]
    if len({s["id"].split("_")[0] for s in mine}) > 1:
        bad(w, "its skill ids begin differently")
    for slot in ("auto", "heal"):
        if not any(s["slot"] == slot for s in mine):
            hint(w, f"no {slot} skill, another set of its world has to bring one")
    if sum(s["slot"] == "free" for s in mine) < 2:
        bad(w, "fewer than two free skills")
    if not any(answers(s) for s in mine):
        hint(w, "no answer to a big move")
    if not 3 <= len(t["palette"]) <= 4 or not all(re.fullmatch("#[0-9A-F]{6}", c) for c in t["palette"]):
        bad(w, "palette needs 3 or 4 colours like #FF5A1F")
    fields(w + " area", t["area"], "id", "name", "look")
    for y in t["synergies"]:
        for i in y["skills"]:
            if i not in SKILLS:
                bad(w, f"synergy with unknown skill {i}")
        if not any(s["id"] in y["skills"] for s in mine):
            bad(w, "a synergy without a skill of the set")
    if t["id"] != "basic" and not any(SKILLS[i]["set"] != t["id"] for y in t["synergies"] for i in y["skills"] if i in SKILLS):
        bad(w, "no synergy with another set")
    if not 2 <= len(t["enemies"]) + len(guests) <= 4:
        bad(w, "needs 2 to 4 enemies")
    seen = set()
    for k in t["enemies"] + [t["boss"]]:
        x = f"{w} enemy {k.get('id')}"
        fields(x, k, "id", "name", "hp", "power", "pauseMs", "skills", "look", "trick")
        for i in k["skills"]:
            if i not in SKILLS:
                bad(x, f"unknown skill {i}")
            elif SKILLS[i]["set"] not in (t["id"], "basic"):
                bad(x, f"{i} is from another set")
        seen |= set(k["skills"])
        slots = [SKILLS[i]["slot"] for i in k["skills"] if i in SKILLS]
        if not slots or slots[0] != "auto" or slots.count("auto") != 1 or len(slots) > 4:
            bad(x, "one auto attack first, four skills at most")
        if not 80 <= k["hp"] <= 560:
            bad(x, "HP outside 80 to 560")
    if len([i for i in seen if i in SKILLS and SKILLS[i]["set"] == t["id"]]) < 3 and t["id"] != "basic":
        hint(w, "its enemies show fewer than three of its skills")


def once(what, items):
    items = list(items)
    for i in sorted({i for i in items if items.count(i) > 1}):
        bad(what, f"{i} is there twice")


once("skill ids", (s["id"] for s in D["skills"]))
once("skill names", (s["name"] for s in D["skills"]))
once("stage names", (st["name"] for s in D["skills"] for st in s["stages"]))
once("icons", (st["icon"] for s in D["skills"] for st in s["stages"]))
once("set ids", (s["id"] for s in D["sets"]))
once("enemy ids", (k["id"] for t in D["sets"] for k in t["enemies"] + [t["boss"]]))
for skill in D["skills"]:
    check_skill(skill)
for one in D["sets"]:
    check_set(one)

# Everything in the vocabulary is used, and the build order names what is new.
known = set()
if [o["set"] for o in D["buildOrder"]] != list(SETS):
    bad("buildOrder", "not the same sets in the same order as sets")
for o in D["buildOrder"]:
    new = words(o["set"]) - known
    if new != set(o["newVocabulary"]):
        bad(f"buildOrder {o['set']}", f"newVocabulary should be {sorted(new)}")
    known |= new
every = {"status:" + i for i in STATUS} | {"trigger:" + i for i in TRIGGERS} | {"condition:" + i for i in CONDITIONS} \
    | {"effect:" + i for i in EFFECTS} | {"combo:" + i for i in MODES} | {"follow:" + i for i in FOLLOWS} | {"stat:" + i for i in V["stats"]}
for i in sorted(every - known):
    bad("vocabulary", f"{i} is used by no skill")
once("cleanseOrder", V["cleanseOrder"])
for order, kind in (("cleanseOrder", "debuff"), ("stripOrder", "buff")):
    if set(V[order]) != {i for i, s in STATUS.items() if s["kind"] == kind}:
        bad(order, f"does not hold every {kind}")

for p in problems:
    print(p)
stages = sum(len(s["stages"]) for s in D["skills"])
print(f"{len(SETS)} sets, {len(SKILLS)} skills, {stages} stages, {sum(len(t['enemies']) + 1 for t in D['sets'])} enemies, "
      f"{len(STATUS)} statuses, {len(TRIGGERS)} triggers: {'OK' if not problems else str(len(problems)) + ' problems'}")
sys.exit(bool(problems))
