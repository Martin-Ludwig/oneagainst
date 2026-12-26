"""Paints the marks and letters of the interface into assets/ui.png and writes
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

MARKS = [('steel', steel, 8, 13), ('steelBig', steel, 12, 22), ('venom', venom, 8, 13), ('venomBig', venom, 12, 22),
         ('blood', blood, 8, 13), ('bloodBig', blood, 12, 22), ('kick', kick, 18, 17), ('slow', slow, 7, 11),
         ('door', door, 11, 10), ('pack', pack, 14, 16), ('packSmall', pack, 11, 12), ('packHuge', pack, 22, 26),
         ('coin', coin, 11, 11), ('star', star, 11, 11), ('lock', lock, 15, 18), ('path', path, 16, 16),
         ('dummy', dummy, 15, 16), ('gear', gear, 16, 16), ('onward', onward, 11, 10), ('slots', slots, 18, 18),
         ('scout', scout, 16, 13),
         ('trophy', trophy, 15, 16), ('check', check, 14, 12), ('anvil', anvil, 20, 15), ('ship', ship, 24, 15),
         ('swords', swords, 17, 17), ('house', house, 15, 14), ('book', book, 19, 15), ('ribbon', ribbon, 17, 15)]

# Letters are five pixels wide, one hexadecimal pair for each of seven rows.
FONT = dict(l.split(':', 1) for l in '''A:0E11111F111111 B:1E11111E11111E C:0E11101010110E D:1E11111111111E E:1F10101E10101F F:1F10101E101010 G:0E11101711110F
H:1111111F111111 I:0E04040404040E J:0702020202120C K:11121418141211 L:1010101010101F M:111B1515111111 N:11111915131111 O:0E11111111110E
P:1E11111E101010 Q:0E11111115120D R:1E11111E141211 S:0F10100E01011E T:1F040404040404 U:1111111111110E V:11111111110A04 W:1111111515150A
X:11110A040A1111 Y:11110A04040404 Z:1F01020408101F 0:0E11111111110E 1:040C040404040E 2:0E11010204081F 3:1F02040201110E 4:02060A121F0202
5:1F101E0101110E 6:0608101E11110E 7:1F010204080808 8:0E11110E11110E 9:0E11110F01020C +:0004041F040400 -:0000001F000000 ?:0E110102040004
.:0000000000000C ,:00000000000408  ':04040800000000 %:18190204081303 /:01020204080810 &:0C12140815120D'''.split())
FONT[':'] = '00000C000C0000'

CELL, W = 28, 28 * 3
rows = len(MARKS)
sheet = np.zeros((rows * CELL + 9 * 4, W), bool)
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
go += ['}', '', '// letters holds the font: place in the sheet and width.', 'var letters = map[rune]letter{']
x, y = 1, rows * CELL + 1
for ch, code in FONT.items():
    bits = np.array([[int(code[i * 2:i * 2 + 2], 16) >> (4 - b) & 1 for b in range(5)] for i in range(7)], bool)
    used = np.where(bits.any(0))[0]; bits = bits[:, used[0]:used[-1] + 1]; w = bits.shape[1]
    if x + w + 1 > W: x, y = 1, y + 9
    sheet[y:y + 7, x:x + w] = bits
    go.append(f"{ord(ch)}: {{{x}, {y}, {w}}}, // {ch}"); x += w + 2
go += ['}', '']
out = np.zeros((*sheet.shape, 4), np.uint8); out[..., :3] = 255; out[..., 3] = sheet * 255
Image.fromarray(out, 'RGBA').save(os.path.join(HERE, '..', 'assets', 'ui.png'), optimize=True)
open(os.path.join(HERE, '..', 'marks.go'), 'w').write('\n'.join(go))
