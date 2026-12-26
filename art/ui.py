"""Paints the marks of the interface into assets/ui.png and writes
marks.go. Run from anywhere: python3 art/ui.py && gofmt -w marks.go
"""
import math, os
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
clamp = lambda v, a, b: max(a, min(b, v))

# A shape says whether a point belongs to it: u runs from -1 to 1 across, v
# from 0 to 1 down.
def steel(u, v):
    if v < .7: return abs(u) < min(v * 2.4, .52)
    return abs(u) <= 1 if v < .8 else abs(u) < .3
def venom(u, v):
    return abs(u) < (v / .55) ** 1.25 * .93 if v < .55 else math.hypot(u, (v - .62) / .38) < 1
def blood(u, v):
    c = -.3 + (2 * v - 1) ** 2 + (.5 - v) * .45
    return abs(u - c) < .68 * math.sin(math.pi * clamp(v, .05, .95)) ** .7
def kick(u, v):
    return (v < .62 and -.5 < u < .1 and not .1 < v < .17) or (.5 <= v < .84 and -.56 < u < .2 + math.sqrt(clamp((v - .5) / .34, 0, 1)) * .72) or (v >= .89 and -.62 < u < 1)
def pack(u, v):
    return (v < .16 and abs(u) < .3 + (.16 - v) * 2.2) or (.16 <= v < .24 and abs(u) < .52) or (v >= .24 and math.hypot(u / .96, (v - .64) / .37) < 1 and not (.5 < v < .78 and abs(u) < .13) and not (.59 < v < .69 and abs(u) < .4))
def dummy(u, v):
    return (v < .26 and abs(u) < .34) or .32 <= v < .44 or (.44 <= v < .72 and abs(u) < .3) or (.72 <= v < .92 and abs(u) < .12) or (v >= .92 and abs(u) < .5)
def path(u, v):
    return abs(u + .1) < .13 or (.08 < v < .36 and -.8 < u < .95 - abs(v - .22) * 3) or (.46 < v < .7 and -.95 + abs(v - .58) * 3 < u < .6) or (v > .92 and abs(u + .1) < .5)
def gear(u, v):
    y = 2 * v - 1; r = math.hypot(u, y)
    return .34 < r < (1 if math.cos(math.atan2(y, u) * 6) > .1 else .72)
def coin(u, v):
    r = math.hypot(u, 2 * v - 1); return r < 1 and not .4 < r < .62
def star(u, v):
    return math.sqrt(abs(u)) + math.sqrt(abs(2 * v - 1)) < 1.08
def lock(u, v):
    return (v < .46 and abs(math.hypot(u * 1.25, (v - .42) * 2.2) - .68) < .22) or (v >= .42 and abs(u) < .9 and not (.6 < v < .8 and abs(u) < .16))
def slow(u, v):
    return v < .1 or v > .9 or abs(u) < abs(2 * v - 1) * .8 + .08
def door(u, v):
    y = 2 * v - 1; return (u < .1 and abs(y) < (u + 1) * .85) or (u >= .1 and abs(y) < .24)

def onward(u, v): return door(-u, v)
def slots(u, v):
    y = 2 * v - 1; return .12 < abs(u) < .95 and .12 < abs(y) < .95 and not (u > 0 and y > 0 and .34 < u < .73 and .34 < y < .73)
def scout(u, v):
    lens = math.hypot(abs(u) - .54, (v - .7) / .42); return (lens < .46 and not .16 < lens < .27) or (v < .62 and .2 < abs(u) < .34 + v) or (.3 < v < .5 and abs(u) < .3)
def trophy(u, v):
    if v < .08: return abs(u) < .72
    if v < .56: return abs(u) < .56 * math.sqrt(1 - (v / .6) ** 4) or (.1 < v < .42 and .74 < abs(u) < .98) or (.08 < v < .16 or .36 < v < .46) and .5 < abs(u) < .9
    return abs(u) < .14 if v < .8 else abs(u) < (.34 if v < .88 else .62)
def anvil(u, v):
    return (v < .4 and -.72 < u < 1) or (.04 < v < .3 and -1 - (v - .3) * .8 < u < 0) or (.4 <= v < .74 and abs(u - .1) < .32) or (v >= .74 and abs(u - .1) < .68)
def ship(u, v):
    if v < .34: return (-.95 < u < -.95 + (v + .06) * 1.3) or (math.hypot((u + .25) / .34, (v - .34) / .3) < 1)
    if .5 < v < .72 and (-.35 < u < -.2 or -.05 < u < .1): return False
    if v > .5 and .3 < u < .48: return False
    return -.86 + abs(v - .62) * .3 < u < (.5 + (v - .34) * 2.2 if v < .56 else 1 - (v - .56) * 1.1)
def swords(u, v):
    y = 2 * v - 1
    for x in (u, -u):
        along, across = (x + y) / 2, (x - y) / 2
        if abs(across) < .11 or .3 < along < .46 and abs(across) < .36: return True
    return False
def house(u, v):
    return abs(u) < .12 + v * 1.75 if v < .5 else abs(u) < .74 and not (v > .64 and abs(u) < .2)
def ribbon(u, v):  # a knot with two loops and two loose ends
    if math.hypot(u / .2, (v - .38) / .17) < 1: return True
    x = abs(u) - .56; loop = (x / .44) ** 2 + ((v - .3 + .1 * x) / .3) ** 2
    if .28 < loop < 1: return True
    return .42 < v and abs(abs(u) - (v - .38) * 1.05) < .17
def book(u, v):
    a = abs(u); d = v - .14 * (1 - math.sin(math.pi * min(a, .95)))
    return a > .07 and 0 < d < .84 and not (.26 < a < .78 and (.2 < d < .3 or .48 < d < .58))
def check(u, v):
    y = 2 * v - 1; return abs(y - (u + .35 if u < -.25 else -u * 1.05 - .16) - .3) < .36

def wave(u, v):  # two waves, one below the other
    crest = lambda at: abs(v - at - .11 * math.sin((u + 1) * math.pi * 1.5)) < .1
    return crest(.22) or crest(.78)
def anchor(u, v):
    if v < .26: return .3 < math.hypot(u / .42, (v - .13) / .13) * .7 < .75
    if abs(u) < .13: return True
    if .3 < v < .4: return abs(u) < .5
    r = math.hypot(u, (v - .52) / .46)
    return v > .56 and .68 < r < 1 or .5 < v < .72 and abs(abs(u) - .82) < .3 - (.72 - v) * .9
def hook(u, v):  # what coats and loadouts hang on
    if v < .16: return abs(u) < .5
    if v < .62: return abs(u) < .16
    return .5 < math.hypot((u + .32) / .62, (v - .66) / .3) < 1.05 and (v > .66 or u > 0)

def sun(u, v):
    y = 2 * v - 1; r = math.hypot(u, y)
    return r < .52 or .68 < r < 1.02 and math.cos(math.atan2(y, u) * 8) > .3
def moon(u, v):
    y = 2 * v - 1; return math.hypot(u, y) < 1 and math.hypot(u - .5, y + .3) > .84
def small(u, v):  # a bare foot with five toes
    if math.hypot((u + .08) / .46, (v - .8) / .19) < 1 or math.hypot((u - .02) / .62, (v - .47) / .2) < 1 or (.45 < v < .82 and abs(u + .04) < .38): return True
    return any(math.hypot((u - x) / r, (v - y) / (r * .62)) < 1 for x, y, r in ((-.62, .22, .25), (-.24, .12, .2), (.12, .11, .18), (.44, .17, .17), (.72, .27, .15)))
def twice(u, v):  # two arrows the same way, crossed out
    y = 2 * v - 1
    if abs(y - u) < .17: return True
    if abs(y - u) < .36: return False
    return any(-.95 < u < .3 and abs(y - at) < .13 or .1 < u < .95 and abs(y - at) < (.95 - u) * .55 for at in (-.45, .45))
def hourglass(u, v):
    if v < .1 or v > .9: return True
    w = abs(2 * v - 1) * .74 + .12
    if abs(u) > w: return False
    return abs(u) > w - .2 or .3 < v < .5 or v > .74 or abs(u) < .1

def fork(u, v):  # one road that becomes two
    if v > .56: return abs(u) < .17
    return abs(abs(u) - (.56 - v) * 1.5) < .2 and v > .12 or v < .3 and .42 < abs(u) < .98 and v > abs(abs(u) - .7) * .9
def parcel(u, v):  # a box with a string and a bow
    if v < .24: return .08 < abs(u) < .5 and abs(v - .12) < .13 - abs(abs(u) - .3) * .3
    if v < .46: return abs(u) < 1 and not (.12 < abs(u) < .22)
    return v > .52 and abs(u) < .88 and not (.12 < abs(u) < .22) and not (.68 < v < .74 and abs(u) > .12)

def cast(u, v):  # a clock: how long a skill loads
    y = 2 * v - 1; r = math.hypot(u, y)
    return .74 < r < 1.04 or abs(u) < .09 and -.55 < y < .1 or abs(y) < .09 and 0 < u < .5
def drawn(text):  # a shape that is painted pixel by pixel
    rows = text.split()
    return lambda u, v: rows[int(v * len(rows))][int((u + 1) / 2 * len(rows[0]))] == '#'
recharge = drawn("""
....#####....
..#########.#
.###.....####
.##.......###
##.......####
##...........
##...........
##.........##
##.........##
.##.......##.
.###.....###.
..#########..
....#####....""")  # an arrow in a circle: how long it rests
tunic = drawn("""
...###.....###...
.######...######.
########.########
#################
#################
####.#######.####
###..#######..###
.#...#######...#.
.....#######.....
.....#######.....
.................
.....#######.....
....#########....
....#########....
....#########....""")  # what the two wear

MARKS = [('steel', steel, 8, 13), ('steelBig', steel, 12, 22), ('venom', venom, 8, 13), ('venomBig', venom, 12, 22),
         ('blood', blood, 8, 13), ('bloodBig', blood, 12, 22), ('kick', kick, 18, 17), ('slow', slow, 7, 11),
         ('door', door, 11, 10), ('pack', pack, 14, 16), ('packSmall', pack, 11, 12), ('packHuge', pack, 22, 26),
         ('coin', coin, 11, 11), ('star', star, 11, 11), ('lock', lock, 15, 18), ('path', path, 16, 16),
         ('dummy', dummy, 15, 16), ('gear', gear, 16, 16), ('onward', onward, 11, 10), ('slots', slots, 18, 18),
         ('scout', scout, 16, 13),
         ('trophy', trophy, 15, 16), ('check', check, 14, 12), ('anvil', anvil, 20, 15), ('ship', ship, 24, 15),
         ('swords', swords, 17, 17), ('house', house, 15, 14), ('book', book, 19, 15), ('ribbon', ribbon, 17, 15),
         ('wave', wave, 16, 12), ('anchor', anchor, 15, 16), ('hook', hook, 13, 17),
         ('small', small, 14, 18), ('twice', twice, 17, 17), ('hourglass', hourglass, 13, 18),
         ('sun', sun, 13, 13), ('moon', moon, 11, 11), ('fork', fork, 15, 16), ('parcel', parcel, 19, 19),
         ('cast', cast, 13, 13), ('recharge', recharge, 13, 13), ('tunic', tunic, 17, 15)]

CELL, W = 28, 28 * 3
rows = len(MARKS)
sheet = np.zeros((rows * CELL, W), bool)
go = ['// Code generated by art/ui.py. DO NOT EDIT.', '', 'package main', '',
      '// marks holds the signs of the interface: their row in the sheet and size.', 'var marks = map[string]mark{']
for r, (name, shape, w, h) in enumerate(MARKS):
    m = np.zeros((h + 2, w + 2), bool)
    for y in range(h):
        for x in range(w):
            m[y + 1, x + 1] = bool(shape((x + .5) / w * 2 - 1, (y + .5) / h))
    rim = m & ~(np.roll(m, 1, 0) & np.roll(m, -1, 0) & np.roll(m, 1, 1) & np.roll(m, -1, 1))
    yy, xx = np.mgrid[0:h + 2, 0:w + 2]
    for c, v in enumerate((m, rim, rim & ((xx + yy) % 2 == 0))):
        sheet[r * CELL + 1:r * CELL + 1 + h, c * CELL + 1:c * CELL + 1 + w] = v[1:-1, 1:-1]
    go.append(f'"{name}": {{{r * CELL + 1}, {w}, {h}}},')
go += ['}', '']
out = np.zeros((*sheet.shape, 4), np.uint8); out[..., :3] = 255; out[..., 3] = sheet * 255
Image.fromarray(out, 'RGBA').save(os.path.join(HERE, '..', 'assets', 'ui.png'), optimize=True)
open(os.path.join(HERE, '..', 'marks.go'), 'w').write('\n'.join(go))
