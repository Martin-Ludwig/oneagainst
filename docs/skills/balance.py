#!/usr/bin/env python3
"""Balance check for skills.json.

  python3 balance.py            budget table: every skill against the frame
  python3 balance.py duel       every skill in a simulated duel
  python3 balance.py run        simulated runs through every area
  python3 balance.py combos     search for the strongest loadouts (minutes)

The duel is a plain reading of the rules in skills.json ("rules",
"vocabulary"), so it can also serve as a reference for the Go code.
"""
import itertools
import json
import multiprocessing
import os
import random
import sys

DATA = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "skills.json"), encoding="utf-8"))
SKILLS = {s["id"]: s for s in DATA["skills"]}
BAL, RULES = DATA["balance"], DATA["rules"]
VAL = BAL["values"]
STATUS = {s["id"]: s for s in DATA["vocabulary"]["statuses"]}
MAX_ENERGY, START_ENERGY = 15, 5


# ---------------------------------------------------------------- budget

def worth(e, stacks=BAL["expectedStacks"]):
    """Value of one effect in points."""
    do = e["do"]
    if do in ("damage", "heal"):
        v = e["amount"] * e.get("hits", 1)
        if "per" in e:
            v += e["per"]["amount"] * stacks[e["per"]["status"]]
        return v * VAL[do]
    if do == "apply":
        return e["amount"] * VAL[e["status"]]
    if do == "consume":
        return -stacks[e["status"]] * BAL["consumedValue"][e["status"]]
    if do == "interrupt":
        return VAL["interrupt"]
    if do in ("cleanse", "strip", "lose_hp"):
        return e["amount"] * VAL[do]
    if do == "gain_energy":
        return e["amount"] * VAL["energyGain"]
    if do == "drain_energy":
        return e["amount"] * VAL["drain"]
    if do == "speed_cooldowns":
        return e["seconds"] * VAL["cooldownSecond"]
    if do == "modify":
        return {"damage": .12, "damage_taken": -.04, "healing": .03, "gate": .16}[e["stat"]] * e["amount"]
    raise ValueError(do)


def passive_rate(p):
    """Value of a passive in points per second."""
    if not p:
        return 0
    v = sum(worth(e) for e in p["effects"])
    every = {"always": 1, "interval": p["seconds"], "fight_start": 10, "auto_hit": max(p["seconds"], 1.9),
             "early_finish": max(p["seconds"], .8) + .3, "hit_taken": max(p["seconds"], 1.2) + .6,
             "interrupt": 10, "low_hp": 20}[p["trigger"]]
    return v / every


def stage_value(st, auto=False):
    v = sum(worth(e) for e in st["effects"]) + max(st["energy"], 0) * VAL["energyGain"]
    if auto:  # it comes again at once, so seconds of a status overlap
        v -= sum((e["amount"] - min(e["amount"], st["chargeMs"] / 1000)) * VAL[e["status"]] for e in st["effects"]
                 if e["do"] == "apply" and STATUS[e["status"]]["unit"] == "seconds")
    v += sum(BAL["bonusWeights"][b["if"]["is"]] * worth(e) for b in st["bonus"] for e in b["effects"])
    if st.get("link"):
        v += BAL["bonusWeights"]["has"] * sum(worth(e) for e in st["link"]["effects"])
    f = st["follow"]
    if f:  # the skill itself mostly brings what the follow-up asks for
        weight = BAL["bonusWeights"]["early"] if f["if"] and f["if"]["is"] == "early" else BAL["followWeight"]
        v += weight * sum(worth(e) for e in f["effects"])
    return v


def raw(st, do):
    """Plain damage or healing of a stage, damage over time included, without bonuses."""
    tick = {"poison": 10, "burn": 4, "bleed": 2, "hex": 6, "ally": 15} if do == "damage" else {"regen": 2}
    total = 0
    for e in st["effects"]:
        if e["do"] == do:
            total += e["amount"] * e.get("hits", 1)
            if "per" in e:
                total += e["per"]["amount"] * BAL["expectedStacks"][e["per"]["status"]]
        if e["do"] == "apply":
            total += tick.get(e["status"], 0) * e["amount"]
    return total


def budget(s):
    """All numbers of a skill. Of a combo that holds, only the last stage counts."""
    stages = s["stages"][-1:] if s["combo"] == "hold" else s["stages"]
    time = sum(st["chargeMs"] for st in stages) / 1000
    energy = sum(st["energy"] for st in stages)
    rate = passive_rate(s["passive"])
    room = BAL["perChargeSecond"] * time + BAL["perEnergy"] * max(-energy, 0) + BAL["perCooldownSecond"] * s["cooldown"]
    room -= BAL["passiveCostSeconds"] * rate
    value = sum(stage_value(st, s["slot"] == "auto") for st in stages)
    value += BAL["lastingSeconds"] * passive_rate(s["lasting"])  # later uses add nothing
    cycle = max(time, .0) + s["cooldown"]
    damage, heal = sum(raw(st, "damage") for st in stages), sum(raw(st, "heal") for st in stages)
    # What one gets when the energy for it comes from the Blade auto attack.
    saving = max(-energy, 0) * 1.875 / 5
    around = max(time + saving, cycle)
    # Healing and shield per second when the skill is used as often as it can be.
    safe = heal + sum(e["amount"] for st in stages for e in st["effects"] if e.get("status") == "shield" and e["do"] == "apply")
    if s["passive"] and s["passive"]["trigger"] == "interval":
        safe += sum(e["amount"] for e in s["passive"]["effects"] if e["do"] == "heal" or e.get("status") == "shield") / s["passive"]["seconds"] * around
    return dict(time=time, energy=energy, cycle=cycle, damage=damage, heal=heal,
                dps=(damage + 22 / 1.875 * (around - time)) / around, hps=heal / around, safe=safe / around,
                eps=energy / max(cycle, .1), passive=rate, value=value, room=room, ratio=value / room)


def print_budget():
    bad = 0
    print(f"{'skill':20}{'slot':5}{'time':>5}{'cd':>4}{'en':>4}{'dmg':>5}{'heal':>5}{'dps':>6}{'safe':>5}{'e/s':>6}{'pass':>5}{'ratio':>6}")
    print("dps: with Blade filling the time for energy and cooldown. safe: healing and shield per second. ratio: value / budget")
    for s in SKILLS.values():
        b = budget(s)
        lo, hi = BAL["tolerance"][s["slot"]]
        note = "" if lo <= b["ratio"] <= hi and b["passive"] <= BAL["maxPassivePerSecond"] and b["safe"] <= BAL["maxSafePerSecond"] else "  <-- out of frame"
        bad += note != ""
        print(f"{s['id']:20}{s['slot']:5}{b['time']:5.2f}{s['cooldown']:4}{b['energy']:4}{b['damage']:5.0f}{b['heal']:5.0f}"
              f"{b['dps']:6.1f}{b['safe']:5.1f}{b['eps']:6.2f}{b['passive']:5.1f}{b['ratio']:6.2f}{note}")
    print(f"{len(SKILLS)} skills, {bad} out of frame")
    return bad


# ---------------------------------------------------------------- duel

DT = .05
STACKS = ("cracked", "rage", "hex", "burn")
SECONDS = ("slow", "weak", "haste", "thorns")


class Fighter:
    def __init__(self, skills, hp=100, power=100, energy=START_ENERGY, foe_rules=False):
        self.skills = [SKILLS[i] for i in skills]
        self.hp, self.max, self.power, self.energy, self.foe_rules = hp, hp, power, energy, foe_rules
        n = len(self.skills)
        self.cd = [0.0] * n
        self.dealt = self.healed = 0
        self.fresh()

    def fresh(self):
        """Start of a fight: HP, energy and cooldowns stay."""
        n = len(self.skills)
        self.stage, self.window = [0] * n, [0.0] * n
        self.bar, self.charged, self.need = None, 0.0, 0.0
        self.n = dict.fromkeys(STATUS, 0)       # stacks, seconds or points
        self.t = dict.fromkeys(STATUS, 0.0)     # time left where a clock is shared
        self.w = dict.fromkeys(STATUS, 0.0)     # towards the next tick
        self.tick = dict.fromkeys(STATUS, 0)
        self.poison, self.allies = [], []
        self.daze = self.steady = 0.0
        self.waiting = None                     # the skill and the follow-up it left
        self.passives = [s["passive"] for s in self.skills if s["passive"]]
        self.ready = [p["seconds"] if p["trigger"] == "interval" else 0.0 for p in self.passives]
        self.low = False

    # -- reading
    def has(self, status):
        if status == "poison":
            return len(self.poison)
        if status == "ally":
            return len(self.allies)
        return self.n[status]

    def test(self, c, foe, early):
        kind = c["is"]
        if kind == "has":
            return (foe if c["who"] == "foe" else self).has(c["status"]) >= c["min"]
        if kind == "hp_below":
            who = foe if c["who"] == "foe" else self
            return who.hp * 100 < who.max * c["percent"]
        if kind == "foe_big_move":
            return foe.big()
        if kind == "early":
            return early
        return self.energy >= c["min"]

    def big(self):
        return self.bar is not None and self.next(self.bar)["big"]

    def next(self, i):
        return self.skills[i]["stages"][self.stage[i]]

    def modifier(self, stat, foe):
        return sum(e["amount"] for p in self.passives if p["trigger"] == "always"
                   and (not p["if"] or self.test(p["if"], foe, False)) for e in p["effects"] if e["stat"] == stat)

    def factor(self, foe):
        up = min(self.n["rage"] * 6 + foe.n["cracked"] * 5 + self.modifier("damage", foe) + foe.modifier("damage_taken", self), 100)
        return (1 + up / 100) * (1.5 if self.n["veil"] else 1) * (.7 if self.n["weak"] else 1) * self.power / 100

    def follows(self, s, st, foe, early):
        """The effects that a stage of s gets from the follow-up of another skill."""
        if not self.waiting or self.waiting[0] is s:
            return []
        f = self.waiting[1]
        suits = {"hit": any(e["do"] == "damage" for e in st["effects"]), "any": True}.get(f["on"], s["slot"] == f["on"])
        return f["effects"] if suits and (not f["if"] or self.test(f["if"], foe, early)) else []

    # -- changing
    def powered(self, x):
        return int(x * self.power / 100 + .5)

    def lose(self, x, by=None):
        self.hp = max(self.hp - x, 0)
        if by:
            by.dealt += x

    def heal(self, x, foe):
        x = min(int(x * (1 + self.modifier("healing", foe) / 100) + .5), self.max - self.hp)
        self.hp += x
        self.healed += x

    def gain(self, status, amount, by):
        cap, st = STATUS[status]["cap"], STATUS[status]
        if status == "poison":
            self.poison += [[5, 0.0, by.powered(2)] for _ in range(min(amount, cap - len(self.poison)))]
        elif status == "ally":
            self.allies = (self.allies + [[5, 0.0, by.powered(3)] for _ in range(amount)])[-cap:]
        elif st["unit"] == "seconds":
            self.n[status] = min(max(self.n[status], amount), cap)
            self.tick[status] = by.powered(2)
        else:
            self.n[status] = min(self.n[status] + amount, cap)
            self.t[status] = st["lastsSeconds"] or 1e9
            self.tick[status] = by.powered(1)

    def drop(self, status):
        self.n[status], self.w[status] = 0, 0.0
        if status == "poison":
            self.poison = []
        if status == "ally":
            self.allies = []

    def shed(self, amount, order):
        for status in order:
            if amount and self.has(status):
                self.drop(status)
                amount -= 1

    def do(self, effects, foe, miss, passive=False, factor=1):
        """Returns whether damage reached the foe."""
        hit = False
        for e, extra in effects:
            do = e["do"]
            if do == "heal":
                self.heal(e["amount"] + extra, foe)
            elif do == "gain_energy":
                self.energy = min(self.energy + e["amount"], MAX_ENERGY)
            elif do == "cleanse":
                self.shed(e["amount"], DATA["vocabulary"]["cleanseOrder"])
            elif do == "lose_hp":
                self.hp = max(self.hp - e["amount"], 1)
            elif do == "speed_cooldowns":
                self.cd = [max(c - e["seconds"], 0) for c in self.cd]
            elif do == "apply" and e["to"] == "self":
                self.gain(e["status"], e["amount"], self)
            elif do == "consume" and e["who"] == "self":
                self.drop(e["status"])
            elif miss:
                continue
            elif do == "damage" and passive:
                foe.lose(self.powered(e["amount"]), self)
            elif do == "damage":
                x = int((e["amount"] * e.get("hits", 1) + extra) * factor + .5)
                held = min(foe.n["shield"], x)
                foe.n["shield"] -= held
                foe.lose(x - held, self)
                hit = True
            elif do == "apply":
                foe.gain(e["status"], e["amount"], self)
            elif do == "consume":
                foe.drop(e["status"])
            elif do == "strip":
                foe.shed(e["amount"], DATA["vocabulary"]["stripOrder"])
            elif do == "drain_energy":
                x = min(e["amount"], foe.energy)
                foe.energy -= x
                self.energy = min(self.energy + x, MAX_ENERGY)
            elif do == "interrupt" and foe.bar is not None and not foe.steady:
                foe.bar, foe.steady = None, RULES["steadyMs"] / 1000
                foe.daze = RULES["dazeMs"] / 1000 if foe.foe_rules else 0
                self.trigger("interrupt", foe)
        return hit

    def trigger(self, name, foe):
        for i, p in enumerate(self.passives):
            if p["trigger"] == name and self.ready[i] <= 0 and (not p["if"] or self.test(p["if"], foe, False)):
                self.ready[i] = p["seconds"]
                self.do([(e, 0) for e in p["effects"]], foe, False, passive=True)

    def land(self, i, foe, early=False):
        s, st = self.skills[i], self.next(i)
        # Everything is read before anything changes.
        todo = st["effects"] + [e for b in st["bonus"] + [st["link"]] * ("link" in st) if self.test(b["if"], foe, early) for e in b["effects"]] + self.follows(s, st, foe, early)
        todo = [(e, e["per"]["amount"] * (foe if e["per"]["who"] == "foe" else self).has(e["per"]["status"]) if "per" in e else 0) for e in todo]
        aims = any(e["do"] in ("damage", "interrupt", "strip", "drain_energy") or e.get("to") == "foe" or e.get("who") == "foe" for e, _ in todo)
        hurts = any(e["do"] == "damage" for e, _ in todo)
        factor = self.factor(foe)
        miss = False
        if aims and self.n["blind"]:
            miss = True
            self.drop("blind")
        elif aims and foe.n["decoy"]:
            miss = True
            foe.n["decoy"] -= 1
        self.energy = max(min(self.energy + st["energy"], MAX_ENERGY), 0)
        if hurts and self.n["veil"]:
            self.drop("veil")
        hit = self.do(todo, foe, miss, factor=factor)
        if s["lasting"] and not miss and s["lasting"] not in self.passives:
            self.passives.append(s["lasting"])
            self.ready.append(s["lasting"]["seconds"] if s["lasting"]["trigger"] == "interval" else 0.0)
        if st["follow"]:
            self.waiting = s, st["follow"]
        elif not miss:
            self.waiting = None
        # The combo moves on.
        last = self.stage[i] == len(s["stages"]) - 1
        if not last:
            self.stage[i] += 1
        elif s["combo"] == "loop":
            self.stage[i] = 0
        self.window[i] = RULES["comboWindowMs"] / 1000 if self.stage[i] else 0
        if last and s["combo"] == "loop":
            self.cd[i] = s["cooldown"]
        # What reacts to it.
        if hit:
            if foe.n["thorns"]:
                self.lose(foe.powered(3), foe)
            foe.trigger("hit_taken", self)
            if s["slot"] == "auto":
                self.trigger("auto_hit", foe)
        if self.n["hex"]:
            self.n["hex"] -= 1
            self.lose(foe.powered(6), foe)
        if early:
            self.trigger("early_finish", foe)

    # -- time
    def pass_time(self, foe):
        for i in range(len(self.cd)):
            self.cd[i] = max(self.cd[i] - DT, 0)
            if self.stage[i] and self.bar != i:
                self.window[i] -= DT
                if self.window[i] <= 0:
                    self.stage[i], self.cd[i] = 0, self.skills[i]["cooldown"]
        self.daze, self.steady = max(self.daze - DT, 0), max(self.steady - DT, 0)
        for i, p in enumerate(self.passives):
            self.ready[i] -= DT
            if p["trigger"] == "interval":
                self.trigger("interval", foe)
        if not self.low and self.hp * 100 < self.max * RULES["lowHpPercent"]:
            self.low = True
            self.trigger("low_hp", foe)
        n, t, w = self.n, self.t, self.w
        due = 0
        if n["burn"]:
            w["burn"] += DT
            if w["burn"] > .999:
                w["burn"] -= 1
                due += n["burn"] * self.tick["burn"]
        for status in ("bleed", "regen"):
            if n[status]:
                w[status] += DT
                if w[status] > .999:
                    w[status] -= 1
                    n[status] -= 1
                    if status == "bleed":
                        due += self.tick["bleed"]
                    else:
                        self.heal(2, foe)
        for stack in self.poison:
            stack[1] += DT
            if stack[1] > .999:
                stack[0], stack[1] = stack[0] - 1, 0.0
                due += stack[2]
        self.poison = [s for s in self.poison if s[0]]
        if due:
            self.lose(due, foe)
        for a in self.allies:
            a[1] += DT
            if a[1] > 1.999:
                a[0], a[1] = a[0] - 1, 0.0
                foe.lose(a[2], self)
        self.allies = [a for a in self.allies if a[0]]
        for status in SECONDS:
            if n[status]:
                n[status] = max(n[status] - DT, 0)
        for status in ("burn", "cracked", "rage", "hex", "blind", "veil", "shield"):
            if n[status]:
                t[status] -= DT
                if t[status] <= 0:
                    self.drop(status)
        if self.bar is not None:
            self.charged += DT * (.8 if n["slow"] else 1) * (1.2 if n["haste"] else 1)

    def start(self, i):
        self.bar, self.charged = i, 0.0
        self.need = self.next(i)["chargeMs"] / 1000 or RULES["enemyInstantChargeMs"] / 1000

    def cost(self, i):
        """Energy to play the rest of the combo."""
        return max(-sum(st["energy"] for st in self.skills[i]["stages"][self.stage[i]:]), 0)


class Foe(Fighter):
    """Acts like the enemies of the game today."""

    def __init__(self, skills, hp, power, pause):
        super().__init__(skills, hp, power, foe_rules=True)
        self.pause = self.wait = pause

    def act(self, hero, rng):
        if self.daze:
            self.wait = self.pause
            return
        if self.bar is not None:
            if self.charged >= self.need:
                i, self.bar = self.bar, None
                self.land(i, hero)
            return
        self.wait -= DT
        if self.wait > 0:
            return
        self.wait = self.pause
        ready = []
        for i in range(len(self.skills)):
            if self.cd[i] or not self.sensible(i, hero):
                continue
            if self.stage[i] and i and self.energy >= -self.next(i)["energy"]:
                ready = [i]
                break
            if i and not self.stage[i] and self.energy >= self.cost(i):
                ready.append(i)
        self.start(rng.choice(ready) if ready else 0)

    def sensible(self, i, hero):
        """An enemy does not heal at full health and does not waste a burst."""
        if self.skills[i]["slot"] == "heal" and self.hp * 100 > self.max * 75 and not self.stage[i]:
            return False
        for e in self.next(i)["effects"]:
            if e["do"] == "consume" and (hero if e["who"] == "foe" else self).has(e["status"]) < (10 if e["status"] == "shield" else 2) and not self.stage[i]:
                return False
        return True


class Hero(Fighter):
    """A simulated player who always takes what is worth most right now."""

    def __init__(self, skills, early=.6, reaction=.2, answers=True):
        super().__init__(skills)
        self.early, self.reaction, self.answers = early, reaction, answers
        self.idle, self.seen, self.plan = 0.0, 0.0, False
        self.uses = [0] * len(skills)

    def score(self, i, foe):
        """Value of the rest of combo i and the time it takes."""
        s, total, time = self.skills[i], 0.0, 0.0
        more, factor = {}, self.factor(foe)

        def have(who, status):
            return (foe if who == "foe" else self).has(status) + more.get((who, status), 0)

        for st in s["stages"][self.stage[i]:]:
            time += st["chargeMs"] / 1000
            todo = list(st["effects"])
            for b in st["bonus"]:
                c = b["if"]
                if c["is"] == "has" and have(c["who"], c["status"]) >= c["min"] or c["is"] == "early" and self.early > .5 \
                        or c["is"] not in ("has", "early") and self.test(c, foe, False):
                    todo += b["effects"]
            todo += self.follows(s, st, foe, self.early > .5)
            for e in todo:
                do = e["do"]
                extra = e["per"]["amount"] * have(e["per"]["who"], e["per"]["status"]) if "per" in e else 0
                if do == "damage":
                    total += (e["amount"] * e.get("hits", 1) + extra) * factor * (.3 if foe.n["decoy"] else 1)
                elif do == "heal":
                    missing = self.max - self.hp
                    total += min(e["amount"] + extra, missing) * (1.6 if missing * 10 > self.max * 4 else 1.0)
                elif do == "apply":
                    who = e["to"]
                    room = max(STATUS[e["status"]]["cap"] - have(who, e["status"]), 0)
                    if STATUS[e["status"]]["unit"] == "seconds":
                        room = e["amount"] - have(who, e["status"])
                    v = VAL[e["status"]]
                    if e["status"] in ("blind", "shield", "weak") and foe.big():
                        v *= 2
                    if e["status"] == "regen" and self.hp > self.max - 10:
                        v = 0
                    total += max(min(e["amount"], room), 0) * v
                    more[who, e["status"]] = more.get((who, e["status"]), 0) + min(e["amount"], max(room, 0))
                elif do == "consume":
                    total -= have(e["who"], e["status"]) * BAL["consumedValue"][e["status"]]
                elif do == "interrupt":
                    total += 0 if foe.bar is None or foe.steady else 14 if foe.big() else 3
                elif do == "cleanse":
                    total += 3 * min(e["amount"], sum(1 for d in DATA["vocabulary"]["cleanseOrder"] if self.has(d)))
                elif do == "strip":
                    total += 5 * min(e["amount"], sum(1 for d in DATA["vocabulary"]["stripOrder"] if foe.has(d)))
                elif do == "gain_energy":
                    total += VAL["energyGain"] * min(e["amount"], MAX_ENERGY - self.energy)
                elif do == "drain_energy":
                    total += VAL["drain"] * min(e["amount"], foe.energy)
                elif do == "lose_hp":
                    total -= e["amount"] * (3 if self.hp * 10 < self.max * 4 else .8)
                elif do == "speed_cooldowns":
                    total += sum(1 for c in self.cd if c > 2) * e["seconds"]
            total += st["energy"] * (VAL["energyGain"] if self.energy < 11 else .6)
        return total, time

    def choose(self, foe):
        best, top = 0, None
        for i, s in enumerate(self.skills):
            if self.cd[i] or self.energy < self.cost(i) or not s["stages"][0]["chargeMs"]:
                continue
            v, t = self.score(i, foe)
            if top is None or v / t > top:
                best, top = i, v / t
        return best

    def act(self, foe, _rng):
        self.seen = self.seen + DT if foe.big() else 0
        # Instants: whenever they are worth their cooldown.
        for i, s in enumerate(self.skills):
            if s["stages"][0]["chargeMs"] or self.cd[i] or self.energy < self.cost(i):
                continue
            answer = any(e["do"] == "interrupt" or e.get("status") in ("blind", "decoy") for st in s["stages"] for e in st["effects"]) or \
                any(b["if"]["is"] == "foe_big_move" for st in s["stages"] for b in st["bonus"])
            if answer and self.answers and not (foe.big() and self.seen > .35):
                # Keep it for the big move, unless there is energy in plenty.
                if self.energy < 11:
                    continue
            v, _ = self.score(i, foe)
            if v > .55 * budget_room(s["id"]):
                self.uses[i] += 1
                self.land(i, foe)
        if self.bar is not None:
            gate = .9 - self.modifier("gate", foe) / 100
            if self.plan and self.charged >= self.need * gate:
                i, self.bar = self.bar, None
                self.land(i, foe, early=True)
            elif self.charged >= self.need:
                i, self.bar = self.bar, None
                self.land(i, foe)
                self.idle = self.reaction
                return
            else:
                return
        self.idle -= DT
        if self.idle > 0 and not self.plan:
            return
        i = self.choose(foe)
        self.uses[i] += 1
        self.start(i)
        self.plan = self.early > 0 and self.uses[0] % 10 < self.early * 10


ROOM = {i: BAL["perEnergy"] * max(-sum(st["energy"] for st in s["stages"]), 0) + BAL["perCooldownSecond"] * s["cooldown"] for i, s in SKILLS.items()}


def budget_room(i):
    return ROOM[i]


def fight(hero, foe, rng, limit=60):
    """One fight. Returns how long it took."""
    hero.fresh()
    hero.plan, hero.idle = False, .3
    hero.trigger("fight_start", foe)
    foe.trigger("fight_start", hero)
    t = over = 0.0
    while hero.hp and foe.hp and t < limit:
        t += DT
        if t > RULES["overtimeAfterSeconds"]:
            over += DT
            if over >= 5:
                over -= 5
                foe.power = int(foe.power * 1.15)
        hero.pass_time(foe)
        hero.act(foe, rng)
        if foe.hp:
            foe.pass_time(hero)
            foe.act(hero, rng)
    return t


# ---------------------------------------------------------------- reports

BASE = ["basic_blade", "basic_blood", "basic_poison", "basic_kick"]


def gauntlet(loadout, seeds=1, limit=25):
    """Strong enemies one after the other, each with more HP and power, no
    levels. Returns how many fall before the hero does, and seconds per fight."""
    beaten = time = fights = 0
    for seed in range(seeds):
        rng, hero = random.Random(seed), Hero(loadout)
        for n in range(limit):
            foe = Foe(GAUNTLET[n % len(GAUNTLET)], 150 + 8 * n, 38 + 2 * n, .4)
            hp = foe.hp
            time += fight(hero, foe, rng)
            fights += 1
            if not hero.hp or foe.hp:
                beaten += (hp - foe.hp) / hp
                break
            beaten += 1
    return beaten / seeds, time / fights


GAUNTLET = [["basic_blade", "basic_poison"], ["basic_blade", "basic_heavy"], ["basic_jab", "basic_blood"]]


def duel(loadout, seeds=4, power=38, hp=230):
    """Time to beat a boss, HP left, wins."""
    t = left = wins = 0
    for seed in range(seeds):
        hero, foe = Hero(loadout), Foe(["basic_blade", "basic_poison", "basic_blood", "basic_heavy"], hp, power, .3)
        t += fight(hero, foe, random.Random(seed))
        left += hero.hp
        wins += foe.hp == 0
    return t / seeds, left / seeds, wins / seeds


def swap(s):
    """The basic loadout with s in a slot where it fits."""
    if s["slot"] == "auto":
        return [s["id"]] + BASE[1:]
    if s["slot"] == "heal":
        return [BASE[0], s["id"]] + BASE[2:]
    keep = "basic_kick" if s["id"] != "basic_kick" else "basic_poison"
    return BASE[:2] + [s["id"], keep]


def print_duel():
    print("Every skill in the basic loadout against a boss with 230 HP, power 38, four skills.")
    print(f"{'skill':20}{'secs':>6}{'HP left':>8}{'wins':>6}{'used':>6}")
    for s in SKILLS.values():
        lo = swap(s)
        t, left, wins = duel(lo)
        hero = Hero(lo)
        fight(hero, Foe(["basic_blade", "basic_poison", "basic_blood", "basic_heavy"], 230, 38, .3), random.Random(9))
        print(f"{s['id']:20}{t:6.1f}{left:8.0f}{wins:6.0%}{hero.uses[lo.index(s['id'])]:6}")


def one_run(area, loadout, seed, stages, **kind):
    """A run with levels like today. Returns stages reached, won, fight times."""
    rng = random.Random(seed)
    hero, xp, times = Hero(loadout, **kind), 0, []
    for stage in range(1, stages + 1):
        k = area["boss"] if stage == stages else rng.choice(area["enemies"])
        foe = Foe(k["skills"], k["hp"] + (stage - 1) * 10, k["power"] + stage - 1, k["pauseMs"] / 1000)
        times.append(fight(hero, foe, rng))
        if not hero.hp or foe.hp:
            return stage, False, times
        xp += hero.hp * 100 // hero.max
        while xp >= 70:
            xp -= 70
            hero.max += 10
            hero.hp = min(hero.hp + 10, hero.max)
            hero.power += 15
    return stages, True, times


PLAYERS = {"slow": dict(early=0, reaction=.4, answers=False), "average": dict(early=.3, reaction=.2), "good": dict(early=.8, reaction=.1)}


def print_run():
    print("Runs with 10 stages (Green Meadow 8), levels as today. Basic loadout, then the set's own.")
    print("Each cell: won of 20, seconds per fight")
    own = own_loadouts()
    for a in DATA["sets"]:
        row = ""
        for name, loadout in (("basic", BASE), ("own", own[a["id"]])):
            for p, kind in PLAYERS.items():
                res = [one_run(a, loadout, seed, 8 if a["id"] == "basic" else 10, **kind) for seed in range(20)]
                times = [t for r in res for t in r[2]]
                row += f"{sum(r[1] for r in res):4}/{sum(times) / len(times):4.1f}"
            row += "  |"
        print(f"{a['id']:10}{row}   {' '.join(own[a['id']])}")


def own_loadouts():
    """The best loadout of every set made only of its own skills."""
    out = {}
    for a in DATA["sets"]:
        mine = [s for s in DATA["skills"] if s["set"] == a["id"]]
        autos, heals, free = ([s["id"] for s in mine if s["slot"] == k] for k in ("auto", "heal", "free"))
        every = [[x, h, *f] for x in autos for h in heals for f in itertools.combinations(free, 2)]
        out[a["id"]] = max(every, key=lambda lo: strength(lo)[0])
    return out


def strength(loadout):
    beaten, time = gauntlet(loadout)
    # More fights count first, faster ones break the tie.
    return beaten + 5 / time, beaten, time, loadout


def print_combos():
    autos, heals, free = ([s["id"] for s in SKILLS.values() if s["slot"] == k] for k in ("auto", "heal", "free"))
    pairs = list(itertools.combinations(free, 2))
    print("How many strong enemies in a row (25 at most) a loadout beats without levels.")
    with multiprocessing.Pool() as pool:
        # First every pair with the basic auto attack and heal, then the best pairs with everything.
        first = pool.map(strength, [["basic_blade", "basic_blood", *p] for p in pairs], 20)
        first.sort(key=lambda r: -r[0])
        print(f"{len(first)} pairs with Blade and Blood: weakest {first[-1][1]:.1f}, median {first[len(first) // 2][1]:.1f}, strongest {first[0][1]:.1f}")
        rest = pool.map(strength, [[x, h, *r[3][2:]] for r in first[:50] for x in autos for h in heals], 50)
    rest.sort(key=lambda r: -r[0])
    print(f"{len(rest)} loadouts from the best 50 pairs: median {rest[len(rest) // 2][1]:.1f}")
    print(f"{'beaten':>6}{'secs':>6}")
    seen = set()
    for r in rest:
        pair = tuple(r[3][2:])
        if pair in seen:
            continue
        seen.add(pair)
        print(f"{r[1]:6.1f}{r[2]:6.1f}  {' '.join(r[3])}")
        if len(seen) == 15:
            break
    counts = {}
    for r in rest[:200]:
        for i in r[3]:
            counts[i] = counts.get(i, 0) + 1
    print("How often a skill is among the 200 strongest:", ", ".join(f"{k} {v}" for k, v in sorted(counts.items(), key=lambda x: -x[1])[:16]))


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "budget"
    if what == "budget":
        sys.exit(print_budget() > 0)
    {"duel": print_duel, "run": print_run, "combos": print_combos}[what]()
