"""The map Backstage, painted by art/map.py: yesterday from behind. Everything is boards, ropes and battens, and the bright stage lies far in front.

paint(open_way, step, lit). step 1: the mill and the meadow (act 50), 2: the first door (51), 3: the second (52), 4: the third (53). Whatever comes later is a dark curtain. lit: all three doors have a lamp."""
import numpy as np
import map as green
from clock import disc, drum
from map import LAND, MATS, W, Map, canvas, curve, done as cut, rgb
from map_stove import R, shoe_
from raster import Canvas, rot, slab
from scene import noise

MATS |= {'b wood': (R('4c2c24', '7c5038', 'b07c50', 'dcb07c'), .05), 'b lat': (R('6c4430', 'a87848', 'd8a868', 'f8d8a0'), .05), 'b mill': (R('8c7c78', 'c4b4a4', 'ecdcc4', 'fff8e4'), .05), 'b roof': (R('7c5040', 'b07c58', 'dcac7c', 'f8dcac'), .1), 'b green': (R('245038', '44884c', '80b868', 'c4e090'), .05), 'b sun': (R('b87820', 'ecb03c', 'fcdc6c', 'fff8bc'), .2), 'b lamp': (R('f0983c', 'fcc858', 'ffeaa0', 'ffffff'), 'glow'), 'b dark': (R('140f24', '241c38', '382c50'), .05), 'b sack': (R('6c5c48', 'a89070', 'dcc8a0', 'f8f0d8'), .0), 'b iron': (R('2c3048', '50587c', '8890b0', 'c8d0e4'), .3), 'b teal': (R('14484c', '247c7c', '54b8ac', 'a8ecd4'), .2), 'b plum': (R('3c2450', '643c78', '945ca4', 'c494cc'), .08), 'b white': (R('9098b8', 'ccd4e8', 'f4f8ff', 'ffffff'), .1), 'b glas': (R('34689c', '5ca0d0', 'a0dcf0', 'f0fcff'), .5), 'b fish': (R('a44c10', 'e08420', 'fcb43c', 'ffe07c'), .4), 'b scarf': (R('5c1420', 'a42438', 'dc2c44', 'f87c84'), .1), 'b gold': (R('84501c', 'c88c2c', 'f4cc50', 'fff4ac'), .35), 'b red': (R('8c400c', 'd07c24', 'f4b050', 'fce4a4'), .2)}
PLACES = dict(mill=(26, 172), greenroom=(68, 174), calendar=(108, 166), millworks=(150, 168), clouds=(186, 154), backmeadow=(226, 166), goodevening=(270, 158), oven=(305, 146), shifts=(292, 110), letters=(252, 86), fullharbour=(218, 102), planks=(180, 90), frontseats=(146, 104), bucketchain=(102, 76), shoes=(108, 118), underneath=(72, 106))
UNTIL = {1: 'goodevening', 2: 'shifts', 3: 'bucketchain', 4: 'underneath'}; ORDER = list(PLACES)


def mill():
    c = canvas(56, 62, 12); c.hull((0, 13, 0), drum(13, 11, 24, 7.6), 'b mill'); c.hull((0, 31, 0), drum(5, 8.6, 24, 1), 'b roof'); c.hull((0, 6, 10), slab(2.8, 5.4, .8, .3), 'b wood'); c.blob((0, 17, 9), (2, 2.4, .8), 'b lamp')
    for a in (28, 118, 208, 298): D = rot('z', a); c.tube([np.array([0, 28, 10.]), np.array([0, 28, 10.]) + D @ np.array([18, 0, 0.])], [.8], 'b wood'); c.hull(np.array([0, 28, 10.]) + D @ np.array([11, 2.4, 0.]), slab(7, 2.2, .4, .1), 'b sack', R=D)
    c.blob((0, 28, 11), 1.6, 'b wood'); c.hull((19, 5, 5), drum(1.6, 6, 18), 'b wood', R=rot('x', 86)); return cut(c)


def room():
    """The Green Room: an open box of boards, a sofa, a lamp and a kettle."""
    c = canvas(54, 40, 12); c.hull((0, 11, -7), slab(19, 11, 1, .3), 'b green'); [c.hull((x, 11, -6), slab(1.2, 11, 1, .2), 'b lat') for x in (-18, 0, 18)]; c.hull((-6, 5, 2), slab(9, 3, 4, 1.6), 'b plum'); c.hull((-6, 9, -1), slab(9, 4, 1.6, 1.2), 'b plum'); c.hull((11, 5, 2), slab(4, .8, 4, .3), 'b wood'); c.tube([(11, 0, 2), (11, 5, 2)], [1], 'b wood'); c.blob((11, 8, 2), (2.6, 2.4, 2.4), 'b iron'); c.blob((8, 19, -2), 2.4, 'b lamp'); return cut(c)


def page(): c = canvas(28, 32, 8); c.hull((0, 14, 0), slab(8, 10, 1, .4), 'b white', R=rot('z', -6)); c.hull((.8, 22, 1), slab(8.2, 2.6, .6, .2), 'b teal', R=rot('z', -6)); [c.tube([(-4, y, 1.4), (4, y - .8, 1.4)], [.6], 'b dark') for y in (16, 12, 8)]; c.blob((1, 26, 1), 1.2, 'b iron'); return cut(c)


def cogs():
    c = canvas(64, 54, 12)
    for x, y, z, r, m, n in ((-8, 15, -3, 14, 'b wood', 12), (13, 10, 2, 9, 'b lat', 9)):
        c.hull((x, y, z), drum(1.8, r, 28), m, R=rot('x', 90)); [c.hull((x + (r + 1) * np.cos(a), y + (r + 1) * np.sin(a), z), slab(1.8, 1.6, 1.7, .3), m, R=rot('z', np.degrees(a))) for a in np.linspace(0, 6.283, n + 1)[:-1]]; c.hull((x, y, z + 1.8), drum(.4, r * .74, 28), 'b dark', R=rot('x', 90))
        for a in np.linspace(0, 3.1416, 4)[:-1]: u = np.array([np.cos(a), np.sin(a), 0]) * r * .78; c.tube([np.array([x, y, z + 2.4]) - u, np.array([x, y, z + 2.4]) + u], [1.1], m)
        c.blob((x, y, z + 3), r * .2, 'b gold')
    c.blob((-23, 5, 6), (5, 6, 4), 'b sack'); return cut(c)


def cloudrow(): c = canvas(48, 40, 6); [(c.hull((x + d, y + e, 0), drum(1, r, 18), 'b white', R=rot('x', 90)), ) for x, y in ((-10, 20), (9, 24)) for d, e, r in ((-5, 0, 4), (0, 2, 5.4), (5, 0, 4))]; [c.tube([(x, y, -2), (x, 0, -2)], [.9], 'b lat') for x, y in ((-10, 18), (9, 22))]; c.hull((9, 13, 1), slab(4, 2, .4, .1), 'b sack'); return cut(c)


def hills():
    """Two hills of boards from behind, a sun on a rope, a tree with its strut."""
    c = canvas(72, 62, 12)
    for x, r, h, z in ((-13, 15, 20, -4), (13, 15, 15, 0)): P = [(x + r * np.cos(a), h * np.sin(a), z) for a in np.linspace(0, np.pi, 19)]; c.poly(P, 'b green', normal=(0, .2, 1)); c.poly([(x + (r - 2) * np.cos(a), (h - 2) * np.sin(a), z + 1) for a in np.linspace(0, np.pi, 19)], 'b wood', normal=(0, .2, 1)); [c.tube([(x + q, .4, z + 2), (x + q, (h - 2) * np.sqrt(max(0, 1 - (q / (r - 2)) ** 2)), z + 2)], [.9], 'b lat') for q in (-7, 0, 7)]; c.tube([(x - r + 4, 5, z + 2.4), (x + r - 4, 5, z + 2.4)], [.9], 'b lat')
    c.tube([(-22, 0, -8), (-22, 44, -8), (8, 44, -8)], [1.1], 'b wood'); c.tube([(2, 44, -7), (2, 36, -7)], [.6], 'b sack'); c.hull((2, 30, -7), drum(1, 6.4, 22), 'b sun', R=rot('x', 90)); [c.tube([(2 + 7 * np.cos(a), 30 + 7 * np.sin(a), -7), (2 + 9.6 * np.cos(a), 30 + 9.6 * np.sin(a), -7)], [.9], 'b sun') for a in np.arange(0, 6.28, .785)]; [c.tube([(2 - 4 * s, 26, -5.6), (2 + 4 * s, 34, -5.6)], [.8], 'b lat') for s in (-1, 1)]; return cut(c)


def evening():
    """A door that stands alone, and in front of it a glass on four feet."""
    c = canvas(54, 46, 12); c.hull((8, 15, -4), slab(9, 15, 1.4, .3), 'b wood'); c.hull((8, 14, -2.4), slab(6.6, 13, .4, .1), 'b lamp'); c.hull((19, 14, 1), slab(.8, 13, 6, .2), 'b teal', R=rot('y', 14)); c.blob((-10, 11, 4), (8, 7.4, 6.4), 'b glas'); c.tube([(-10 + 6.4 * np.cos(a), 17, 4 + 5 * np.sin(a)) for a in np.linspace(0, 6.283, 19)], [.9], 'b gold'); c.blob((-10, 11, 10), (3, 2.2, 1), 'b fish'); c.poly([(-7.6, 11, 10.4), (-4, 13.6, 10.4), (-4, 8.6, 10.4)], 'b fish', normal=(0, 0, 1)); [c.tube([(-10 + 5 * s, 6, z), (-10 + 6 * s, 1, z + 1)], [1.6], 'b gold') for s in (-1, 1) for z in (1, 8)]; return cut(c)


def ovenback():
    """The back of the large furnace, and a marble that shines beside it."""
    c = canvas(40, 40, 10); c.hull((0, 12, 0), slab(11, 12, 7, 1.4), 'b iron'); c.hull((0, 11, 7.4), drum(1, 6.4, 22), 'b dark', R=rot('x', 88)); c.hull((0, 11, 8.6), drum(.6, 5, 22), 'b lamp', R=rot('x', 88)); [c.tube([(x, 6, 9.4), (x, 16, 9.4)], [.7], 'b iron') for x in (-2, 2)]; c.tube([(5, 23, -2), (5, 33, -2)], [2.4], 'b iron'); c.blob((14, 2.4, 7), 2.4, 'b lamp'); return cut(c)


def foundry():
    """A hall from behind: a bench with lunch tins, a steam whistle on the roof, a tin as tall as a man."""
    c = canvas(66, 58, 12); c.hull((0, 12, -6), slab(22, 12, 1.4, .3), 'b red'); [c.hull((x, 12, -4.4), slab(1.2, 12, .8, .2), 'b lat') for x in (-20, -7, 7, 20)]; c.hull((0, 25, -6), slab(24, 1.6, 4, .3), 'b wood'); c.hull((-9, 32, -5), drum(6, 4, 20), 'b gold'); c.hull((-9, 39, -5), drum(1, 5, 20), 'b iron'); [c.blob((-15 - 4 * i, 37 + 3 * i, -4), 2.6 + i, 'b white') for i in range(2)]
    c.hull((9, 5, 4), slab(12, 1, 3, .3), 'b wood'); [c.tube([(x, 0, 4), (x, 5, 4)], [.9], 'b wood') for x in (0, 18)]; [c.hull((x, 8.6, 4), slab(2.6, 2.6, 2, .5), m) for x, m in ((2, 'b teal'), (9, 'b gold'), (16, 'b plum'))]; c.blob((-13, 10, 5), (6.4, 10, 2.4), 'b iron'); c.blob((-13, 10, 6.4), (4.4, 7.4, 2), 'b white'); c.blob((-13, 19, 7), 1.2, 'b gold'); c.poly([(-17, 12, 8), (-21, 5, 9), (-16, 7, 9)], 'b scarf', normal=(0, 0, 1)); return cut(c)


def harbour():
    """A pool of boards full of water, two boats, a house and a striped lighthouse."""
    c = canvas(66, 58, 12); c.hull((0, 3, 2), slab(24, 3, 10, .6), 'b wood'); c.hull((0, 6.2, 2), slab(22, .6, 8.4, .2), 'b glas'); c.hull((-15, 14, -8), slab(6, 9, 3, .3), 'b red'); c.poly([(-22, 22, -4.6), (-8, 22, -4.6), (-15, 30, -4.6)], 'b plum', normal=(0, .2, 1)); [c.hull((x, y, -4.6), slab(1.3, 1.7, .5, .1), 'b glas') for x in (-17.6, -12.4) for y in (11, 18)]
    [c.hull((16, 10 + 6 * i, -7), drum(3, 4.2 - .4 * i, 18, 3.8 - .4 * i), 'b white' if i % 2 == 0 else 'b teal') for i in range(5)]; c.hull((16, 38, -7), drum(2, 2.4, 14), 'b lamp'); c.hull((16, 41.4, -7), drum(1.6, 3.4, 14, .4), 'b iron')
    for x, z, m in ((-6, 5, 'b red'), (9, 6, 'b teal')): c.hull((x, 8.4, z), slab(5, 1.8, 2.4, 1), m); c.tube([(x, 9, z), (x, 21, z)], [.7], 'b wood'); c.poly([(x + 1, 20, z), (x + 7, 11.4, z), (x + 1, 11.4, z)], 'b white', normal=(0, 0, 1))
    return cut(c)


def seats():
    """The last row of chairs, from behind, and a bit of awning."""
    c = canvas(56, 46, 12)
    for x in (-14, 0, 14): m = 'b teal' if x else 'b red'; c.hull((x, 15, 4), slab(5, 4, .8, .3), m); [c.tube([(x + a, 0, 4), (x + a, 20, 4)], [.8], 'b wood') for a in (-5, 5)]; c.hull((x, 8.4, 0), slab(5, .8, 4, .2), 'b lat')
    [c.tube([(x, 0, -9), (x, 33, -9)], [1], 'b lat') for x in (-18, 18)]; [c.hull((-15 + 7.5 * i, 31, -8), slab(3.8, 3, .8, .3), 'b white' if i % 2 == 0 else 'b glas') for i in range(5)]; return cut(c)


def chainrow():
    """Four boxes with a wave on them, and a bucket."""
    c = canvas(48, 36, 12); [c.hull((x, y, z), slab(6, 5, 5, .4), 'b lat') or c.tube([(x - 4 + 1.6 * i, y + 1.2 * np.sin(i * 1.9), z + 5.4) for i in range(6)], [.8], 'b glas') for x, y, z in ((-12, 5, -3), (1, 5, -3), (-6, 15.4, -3))]; c.hull((12, 4, 4), drum(4, 2.8, 16, 4), 'b iron'); c.hull((12, 8, 4), drum(.4, 3.4, 16), 'b glas'); c.tube([(12 + 4 * np.cos(a), 8 + 5 * np.sin(a), 4) for a in np.linspace(0, 3.14, 9)], [.6], 'b iron'); return cut(c)


def tables():
    """A long table with its cloth, legs and shoes below it, a candle and a cake on it."""
    c = canvas(66, 50, 12); c.hull((0, 21, 0), slab(23, 1.2, 8, .4), 'b white'); c.hull((0, 18, 7.4), slab(23, 2.6, .8, .3), 'b white'); [c.blob((x, 15.4, 8), (2, 1.8, 1), 'b white') for x in range(-20, 21, 5)]
    for i, x in enumerate((-19, -11, -3, 5, 13, 20)): [c.tube([(x + d, 3, 2), (x + d, 16, 2)], [1.1], 'b wood' if i % 2 else 'b iron') for d in (-1.6, 1.6)]; [c.hull((x + d - .8, 1.6, 3.4), slab(2, 1.6, 2.6, .8), ('b plum', 'b gold', 'b teal')[i % 3]) for d in (-1.8, 1.8)]
    c.hull((-6, 26, 0), drum(3.6, 3.4, 18), 'b sun'); c.hull((-6, 30, 0), drum(.6, 3.8, 18), 'b white'); c.tube([(-6, 30, 0), (-6, 36, 0)], [1.5, .4], 'b lamp'); c.hull((8, 24, 0), slab(5, 2.2, 4, .8), 'b red'); c.hull((8, 26.6, 0), slab(5, .8, 4, .6), 'b white'); return cut(c)


LATER = {2: dict(oven=ovenback, shifts=foundry), 3: dict(fullharbour=harbour, frontseats=seats, bucketchain=chainrow), 4: dict(underneath=tables)}                                                                     # step: {place: painter}, filled below by the acts that come after
AXLE = (150, 142)                                                              # behind the large cog of the mill
FINDS = {}


def wheel(turn):
    """A small wooden cog that turns when somebody walks by."""
    c = Canvas(28, 28, 14, 14, yaw=12, pitch=6); c.tube([(6 * np.cos(a), 6 * np.sin(a), 0) for a in np.linspace(0, 6.283, 21)], [1.5], 'b lat')
    for i in range(8): q = np.radians(turn + 45 * i); d = np.array([np.cos(q), np.sin(q), 0]); c.tube([d * 6, d * 8.8], [1.3], 'b lat'); i % 2 or c.tube([d, d * 6], [.8], 'b wood')
    c.blob((0, 0, 1), 1.9, 'b gold'); return c.finish(MATS, front=1)[0]


def paint(open_way=True, step=1, lit=False):
    yy, xx = np.mgrid[0:LAND, 0:W].astype(float); s = Map(); n, fine, broad = (noise(LAND, W, *q) for q in ((40, 4, 91), (6, 2, 39), (90, 3, 57))); pick = lambda pal, v: np.array([rgb(c) for c in pal], float)[np.clip(np.asarray(v).astype(int), 0, len(pal) - 1)] / 255
    # the dark above the boards, ropes, and far in front the bright stage
    s.a[:] = pick(('241c30', '30263e', '3c3048', '4c3c54'), 1.6 + 2.2 * (broad - .5) + .6 * (fine - .5))
    # upper floor
    q = yy > 66 + 2 * np.sin(xx / 30); b = np.floor((xx + (yy - 66) * (xx - 160) / 260) / 12); s.a[q] = pick(('4c3848', '5e4652', '74585c', '907068', 'b0907c'), 1.7 + .8 * np.sin(b * 2.1) + 1.3 * (broad - .5) + .8 * (fine - .5))[q]; s.a[q & ((xx + (yy - 66) * (xx - 160) / 260) % 12 < 1)] = rgb('30243a') / 255; s.a[np.abs(yy - 66 - 2 * np.sin(xx / 30)) < 1.2] = rgb('d0a884') / 255
    # lower floor
    top = 132 + 2 * np.sin(xx / 36); q = yy > top; b = np.floor(yy / 11); s.a[q] = pick(('6c4c3c', '86603f', 'a27a4e', 'be9462', 'e0bc88'), 1.7 + .8 * np.sin(b * 2.4) + 1.2 * (broad - .5) + .8 * (fine - .5) + .35 * np.sin(xx / 6 + 3 * np.sin(yy / 5 + b)))[q]; s.a[q & (yy % 11 < 1)] = rgb('4c3028') / 255; m = (yy > top - 6) & (yy <= top); s.a[m] = rgb('382638') / 255; s.a[m & (xx % 26 < 2)] = rgb('74523c') / 255; s.a[(yy > top) & (yy < top + 2)] = rgb('f8dcac') / 255
    # flour round the mill, painted grass where the meadow stands
    e = ((xx - 20) / 52) ** 2 + ((yy - 184) / 20) ** 2 + .4 * (n - .5); s.a[e < 1] = pick(('b8a088', 'd8c4a8', 'f0e4cc'), 1.5 + 1.6 * (broad - .5) + 1.2 * (fine - .5))[e < 1]; e = ((xx - 226) / 40) ** 2 + ((yy - 164) / 13) ** 2 + .5 * (n - .5); s.a[e < 1] = pick(('5c8c4c', '74a858', '94c470'), 1.5 + 1.6 * (broad - .5) + 1.2 * (fine - .5))[e < 1]
    # the way
    seg = lambda p: np.min(np.hypot(xx[..., None] - p[::3, 0], yy[..., None] - p[::3, 1]), -1); stops = ORDER[:ORDER.index(UNTIL[step]) + 1]; path = curve([PLACES[q] for q in stops]); d = seg(path); m = d < 2.6; e = (d >= 2.6) & (d < 3.8); s.a[e] = s.a[e] * .5 + rgb('241828') / 255 * .5; L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(path, axis=0).T))]); k = np.argmin(np.hypot(xx[..., None] - path[::2, 0], yy[..., None] - path[::2, 1]), -1) * 2; s.a[m] = pick(('dcb888', 'f0d4a4', 'fff0cc'), 1.2 + 1.1 * (fine - .5))[m]; s.a[m & (L[k] % 6 < 1.2)] = rgb('a87c50') / 255
    at = lambda q, f, dy=-2, k=.3: (PLACES[q][0], PLACES[q][1] + dy, f(), k); T = [at('mill', mill), at('greenroom', room), at('calendar', page), at('millworks', cogs), at('clouds', cloudrow), at('backmeadow', hills, -4), at('goodevening', evening)]
    for i in range(2, step + 1): T += [at(q, f) for q, f in LATER.get(i, {}).items()]
    for x, y, t, k in sorted(T, key=lambda t: t[1]): s.put(t, x, y, k)
    s.glow(262, 146, 24, 'ffc060', .36); s.glow(26, 154, 22, 'ffd890', .26); s.glow(72, 158, 20, 'ffd890', .24)
    # a dark curtain in front of what has not been told
    if step < 4:
        fold = 6 * np.sin(xx / 5.2) + 3 * np.sin(xx / 13); edge = {1: 130 + 0 * xx, 2: np.where(xx > 270, 0, 128 + 0 * xx), 3: np.where(xx > 82, 0, 128 + 0 * xx)}[step]; hide = (yy < edge - 3 - 2 * np.sin(xx / 7)); s.a[hide] = pick(('2c1c3c', '3a2650', '4a3264', '5c407a', '745494'), 2 + .22 * fold + .7 * (broad - .5) + .4 * (fine - .5))[hide]; r = (yy >= edge - 7 - 2 * np.sin(xx / 7)) & hide; s.a[r] = rgb('e0b050') / 255; s.a[r & (yy < edge - 5.6 - 2 * np.sin(xx / 7))] = rgb('8c5c24') / 255
        for x in (81, 269): (step == 3 and x == 81 or step == 2 and x == 269) and s.a.__setitem__((np.abs(xx - x - np.sin(yy / 6)) < 2) & (yy < 124), rgb('8c5c24') / 255)
    # the front: small and bright, one can always see it
    q = (np.abs(xx - 160) < 48) & (yy > 6) & (yy < 58); g = (np.abs(xx - 160) < 50) & (yy > 4) & (yy < 60); s.a[g] = rgb('1c1428') / 255; s.a[q] = pick(('70bcec', '98d4f4', 'c4ecfc'), (yy[q] - 6) / 14); s.a[q & (yy > 40 + 5 * np.sin(xx / 13))] = rgb('8ccc68') / 255; s.a[q & (yy > 47 + 4 * np.sin(xx / 19 + 2))] = rgb('b0e080') / 255; [s.a.__setitem__(q & (np.hypot((xx - x) / 1.6, yy - y) < r), rgb('ffffff') / 255) for x, y, r in ((134, 18, 5), (142, 16, 6), (186, 24, 4), (180, 22, 4.6))]; s.glow(160, 40, 70, 'fff0b0', .22)
    return s.a


if __name__ == '__main__':
    from PIL import Image
    a = [paint(True, i) for i in (1, 2, 3, 4)]; a = np.concatenate([np.concatenate(a[:2], 1), np.concatenate(a[2:], 1)]); Image.fromarray(np.uint8(np.clip(a, 0, 1) * 255)).resize((1280, a.shape[0] * 2), 0).save('/tmp/v.png')
