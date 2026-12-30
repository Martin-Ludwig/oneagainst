"""The map The Little Door, painted by art/map.py: the shelves inside a very small house. Every place lies in a jar or on a board.

paint(open_way, step, lit). step 1: the mill to the half midnight (act 54), 2: as far as the first evening (55), 3: the last minute (56), 4: the heap and Rush Hour (57). Whatever comes later lies under a dust sheet. lit: all jars glow."""
import numpy as np
import map as green
from map_backstage import *
import map_backstage as mb
from map_backstage import MATS

MATS |= {'d glas': (R('3c7c9c', '7cc0d4', 'c4ecf0', 'ffffff'), .6), 'd lid': (R('6c2c58', 'a44c84', 'd880b0', 'f8bcd8'), .2), 'd lidb': (R('1c4c5c', '2c8088', '5cbcb4', 'b0ecdc'), .2), 'd lidg': (R('8c5c14', 'd8a034', 'fce080', 'fff8c8'), .2), 'd nite': (R('1c1c48', '343470', '5c5c9c', '8c8cc4'), .05), 'd bird': (R('2c3c64', '4c6494', '7c98c4', 'b4cce8'), .1)}
PLACES = dict(mill=(26, 172), ferry=(68, 174), glass=(108, 166), cuckoohouse=(150, 168), notneeded=(186, 154), teapot=(226, 166), sleepingship=(270, 158), well=(305, 146), villagebefore=(292, 110), hat=(252, 86), firstrow=(218, 102), notmet=(180, 90), door=(146, 104), lastminute=(108, 118), tea=(72, 106), timepile=(116, 74), rushhour=(156, 58))
UNTIL = {1: 'notneeded', 2: 'sleepingship', 3: 'notmet', 4: 'rushhour'}; ORDER = list(PLACES)


def bottle(c, r=14, h=30, lid='d lid', z=0):
    """A jar around something: a base, two bright edges and a lid that stands off a little. What is inside stands between them."""
    c.hull((0, 1.4, z), drum(1.4, r, 26), 'd glas'); [c.tube([(s * (r - .6), 3, z), (s * r, h * .5, z), (s * (r - 1), h - 1, z)], [.8], 'd glas') for s in (-1, 1)]; c.tube([(-r + 3.4, h * .75, z + 5), (-r + 3, h * .4, z + 5)], [.7], 'b white'); c.hull((0, h, z), drum(.8, r - .6, 26), 'd glas'); c.hull((0, h + 2.4, z), drum(1.7, r - 2, 26), lid)


def boat():
    """The ferry, in a jar with a bit of river."""
    c = canvas(48, 50, 12); bottle(c, 15, 29, 'd lidb'); c.hull((0, 4.6, 0), drum(2, 13, 24), 'b glas'); c.hull((0, 8.6, 1), slab(8.4, 2, 3.4, 1.4), 'b wood'); c.hull((-2, 13, 1), slab(3.4, 2.6, 2.6, .5), 'b sack'); c.tube([(5, 9, 1), (5, 22, 1)], [.8], 'b wood'); c.poly([(5.6, 21, 1), (11, 13, 1), (5.6, 12, 1)], 'b white', normal=(0, 0, 1)); c.blob((-2, 13, 4), 1.3, 'b lamp'); return cut(c)


def little():
    """A cuckoo house that is a good deal larger inside."""
    c = canvas(52, 56, 12); c.hull((0, 13, 0), slab(13, 13, 8, .8), 'b lat'); [c.hull((9 * s, 30, 0), slab(13, 1.8, 10.4, .5), 'b teal', R=rot('z', -40 * s)) for s in (-1, 1)]; c.poly([(-13, 25, 8), (13, 25, 8), (0, 36, 8)], 'b lat', normal=(0, 0, 1)); c.hull((0, 13, 8.4), slab(6.4, 9, .6, .2), 'b lamp'); c.hull((9, 12.6, 11), slab(.7, 9, 5, .2), 'b teal', R=rot('y', 14)); c.hull((0, 30, 9), drum(.7, 3.6, 18), 'b white', R=rot('x', 88))
    for i, m in enumerate(('d lid', 'd lidb', 'd lidg')): c.hull((-16 + 3.4 * i - (6 if i == 2 else 0), 2.6 + (0 if i < 2 else 6), 11), drum(2.4, 2.2, 14), 'd glas'); c.hull((-16 + 3.4 * i - (6 if i == 2 else 0), 5.4 + (0 if i < 2 else 6), 11), drum(.7, 1.9, 14), m)
    c.blob((-3, 13, 12), (3, 2.8, 2.6), 'd bird'); c.tube([(-5, 13, 13), (-8.4, 12.6, 13)], [1, .3], 'b sun'); return cut(c)


def halfnight():
    """Half a midnight made of jars, with a painted moon."""
    c = canvas(56, 66, 12); c.hull((0, 24, -8), slab(20, 24, .8, .3), 'd nite'); c.hull((0, 48, -8), slab(21.4, 1.2, 1.6, .4), 'b wood'); [c.tube([(21 * s, 0, -8), (21 * s, 49, -8)], [1.1], 'b wood') for s in (-1, 1)]; c.hull((-12, 40, -6.4), drum(.6, 4.6, 18), 'b sun', R=rot('x', 88)); c.tube([(-12, 44, -6.4), (-12, 48, -6.4)], [.4], 'b sack'); [c.blob((x, y, -6.6), .9, 'b lamp') for x, y in ((-4, 42), (14, 43), (9, 34), (-15, 28))]
    for i, n in enumerate((4, 3, 3, 2)): [(c.hull(((j - (n - 1) / 2) * 7.4 + 2, 4 + 8 * i, 0), drum(3, 3.1, 14), 'd glas'), c.hull(((j - (n - 1) / 2) * 7.4 + 2, 7.6 + 8 * i, 0), drum(.8, 2.6, 14), ('d lid', 'd lidb', 'd lidg')[(i + j) % 3])) for j in range(n)]
    c.hull((2, 21, 4.4), drum(.8, 6.4, 22), 'b white', R=rot('x', 88)); c.tube([(2, 21, 5.6), (1.4, 26, 5.6)], [.8], 'b dark'); c.tube([(2, 21, 5.6), (1.8, 24, 5.6)], [1], 'b dark'); c.hull((-15, 2.6, 6), slab(4.4, 2.6, 3.4, .4), 'b lat'); return cut(c)


def nightship():
    """The old ship at night, in a jar with a moon."""
    c = canvas(60, 56, 12); bottle(c, 19, 32, 'd lidg'); c.hull((-7, 25, -8), drum(.6, 4, 18), 'b sun', R=rot('x', 90)); c.blob((0, 11, 0), (14, 6, 8), 'b sack'); c.blob((9, 13, 0), (5, 4.4, 5.4), 'b teal'); c.hull((-13, 15, 0), slab(3, 5, 1.2, .5), 'b lat', R=rot('z', 24)); [c.blob((x, 11, 7.8), (1.8, 1.8, .8), 'b sun') for x in (-7, -1, 5)]; [c.tube([(x, 6, 3), (x * 1.3, 2.4, 4)], [.9], 'b wood') for x in (-7, 7)]; return cut(c)


def cottage(c, x, z, h, roof, wall='b white'):
    c.hull((x, h / 2 + 3, z), slab(5, h / 2, 4, .3), wall); [c.hull((x + 3 * s, h + 5.4, z), slab(4.8, 1, 5.2, .3), roof, R=rot('z', -42 * s)) for s in (-1, 1)]; c.hull((x - 1, 5.4, z + 4.2), slab(1.4, 2.6, .4, .1), 'b wood')


def firstmorning():
    """The village before it had a name, in a jar full of morning."""
    c = canvas(60, 56, 12); bottle(c, 19, 32, 'd lidb'); c.hull((0, 3.6, 0), drum(1.4, 17, 28), 'b leaf' if 'b leaf' in MATS else 'b teal'); cottage(c, -9, -2, 7, 'b wood'); cottage(c, 8, -4, 9, 'b teal'); cottage(c, 1, 6, 6, 'd lid'); c.hull((8, 27, -10), drum(.6, 4, 18), 'b sun', R=rot('x', 90)); return cut(c)


def benches():
    """Four benches around a ring of chalk, and a few hats on them."""
    c = canvas(64, 44, 10); c.hull((0, 1, 0), drum(1, 24, 32), 'b leaf' if 'b leaf' in MATS else 'b teal'); [c.blob((13 * np.cos(a), 2.4, 13 * np.sin(a)), 1.1, 'b white') for a in np.arange(0, 6.28, .3)]
    for a in (45, 135, 225, 315): R = rot('y', a); o = R @ np.array([0, 0, 19.]); c.hull(o + np.array([0, 5, 0]), slab(8, 1, 2.6, .3), 'b wood', R=R); [(c.hull(o + R @ np.array([x, 7.6, 0]), drum(.5, 3.6, 16), m), c.hull(o + R @ np.array([x, 9.6, 0]), drum(2, 2.3, 14), m)) for x, m in ((-4, 'd lid'), (4, 'd lidg'))]
    return cut(c)


def cakechair():
    """A table with a cake, and one chair."""
    c = canvas(52, 46, 10); [c.tube([(x, 0, z), (x, 12, z)], [1.1], 'b wood') for x in (-14, 4) for z in (-5, 5)]; c.hull((-5, 13, 0), slab(12, 1, 7, .4), 'b white'); c.hull((-5, 17, 0), drum(3, 6, 22), 'd lid'); c.hull((-5, 20.4, 0), drum(.8, 6.4, 22), 'b white'); [c.blob((-5 + 3.4 * np.cos(a), 22.4, 3.4 * np.sin(a)), 1.3, 'b sun') for a in (0, 2.1, 4.2)]
    [c.tube([(x, 0, z), (x, 8 if x < 18 else 19, z)], [.9], 'b lat') for x in (11, 19) for z in (-4, 4)]; c.hull((15, 8.6, 0), slab(5, .9, 5, .3), 'b lat'); c.hull((19, 16, 0), slab(.8, 2.4, 5, .3), 'b lat'); return cut(c)


def clockstairs():
    """Stairs inside a clock tower, in a jar, with rain on one side."""
    c = canvas(60, 58, 12); bottle(c, 19, 34, 'd lidg'); c.hull((2, 27, -8), drum(.8, 8, 26), 'b sun', R=rot('x', 88)); c.hull((2, 27, -7), drum(.6, 6.6, 26), 'b white', R=rot('x', 88)); [c.tube([(2, 27, -6), (2 + a, 27 + b, -6)], [.8], 'b dark') for a, b in ((-.6, 5.6), (-.4, 3.6))]
    for i in range(6): c.hull((-11 + 4 * i, 4 + 2.6 * i, 3), slab(2.4, 1.2, 5, .3), 'b lat')
    c.hull((13, 22, 0), slab(3.4, 5, .8, .4), 'b wood'); [c.tube([(-12 + 4 * i, 25 - 3 * (i % 2), 6), (-13 + 4 * i, 20 - 3 * (i % 2), 6)], [.6], 'd glas') for i in range(3)]; return cut(c)


def heap_():
    """Cog wheels and lost things in a jar, with a bit of snow."""
    c = canvas(60, 54, 12); bottle(c, 19, 30, 'd lid')
    for x, y, r in ((-7, 21, 7), (7, 25, 5)): c.hull((x, y, -5), drum(1, r, 22), 'b sun', R=rot('x', 88)); c.hull((x, y, -3.6), drum(.6, r * .4, 14), 'b dark', R=rot('x', 88)); [c.blob((x + (r + .8) * np.cos(a), y + (r + .8) * np.sin(a), -5), 1.4, 'b sun') for a in np.arange(0, 6.28, .785)]
    [c.hull((x, y, 4), slab(w, 2.4, 3, .5), m) for x, y, w, m in ((-8, 4, 5, 'b teal'), (3, 4, 4.4, 'b sack'), (-5, 9, 4, 'd lid'))]; c.blob((12, 3.6, 4), (5, 3, 5), 'b white'); [c.blob((x, y, 6), .9, 'b white') for x, y in ((10, 13), (14, 18), (12, 23), (7, 15))]; return cut(c)


def clockdoor():
    """The big clock with a small door in it."""
    c = canvas(56, 62, 12); c.hull((0, 5, 0), slab(14, 5, 7, .8), 'b lat'); c.hull((0, 28, 0), drum(3.4, 19, 34), 'b sun', R=rot('x', 88)); c.hull((0, 28, 3.6), drum(.7, 16.4, 34), 'b white', R=rot('x', 88)); [c.blob((13.6 * np.sin(a), 28 + 13.6 * np.cos(a), 4.6), 1., 'b dark') for a in np.arange(12) * .5236]
    c.tube([(0, 28, 5), (-1.6, 39, 5)], [1], 'b dark'); c.tube([(0, 28, 5), (-.6, 35, 5)], [1.4], 'b dark'); c.hull((0, 19, 5), slab(3, 4.4, .7, .2), 'b wood'); c.blob((1.6, 19, 6.2), .7, 'b sun'); return cut(c)


LATER = {2: {'sleepingship': nightship}, 3: {'villagebefore': firstmorning, 'firstrow': benches, 'notmet': cakechair}, 4: {'lastminute': clockstairs, 'timepile': heap_, 'rushhour': clockdoor}}                                                                    # step: {place: painter}, filled by the acts that come after
AXLE = (128, 146)                                                              # beside the way, near the house
FINDS = {}
wheel = mb.wheel


def paint(open_way=True, step=1, lit=False):
    yy, xx = np.mgrid[0:LAND, 0:W].astype(float); s = Map(); n, fine, broad = (noise(LAND, W, *q) for q in ((40, 4, 191), (6, 2, 139), (90, 3, 157))); pick = lambda pal, v: np.array([rgb(c) for c in pal], float)[np.clip(np.asarray(v).astype(int), 0, len(pal) - 1)] / 255
    # the back wall under a roof, with a shelf full of jars far behind
    s.a[:] = pick(('3c2838', '4c3440', '60444a', '745454'), 1.7 + 1.8 * (broad - .5) + .6 * (fine - .5)); s.a[(xx % 16 < 1) & (yy < 60)] *= .8; r = np.random.default_rng(6)
    for y, h in ((22, 13), (43, 14)):
        x = 6
        while x < W:
            w = int(r.integers(8, 12)); m = (np.abs(xx - x) < w / 2) & (yy > y - h) & (yy <= y); s.a[(np.abs(xx - x) < w / 2 + 1) & (yy > y - h - 3) & (yy <= y)] = rgb('24182c') / 255; s.a[m] = rgb('84aeb4') / 255 * .72; q = np.hypot((xx - x) / (w * .36), (yy - y + h * .45) / (h * .34)) < 1; s.a[q] = rgb(('f8d49c', 'f0b8b4', '7898c0', '50508c', 'a4c4dc')[int(r.integers(5))]) / 255 * .8; s.a[(np.abs(xx - x) < w / 2 - 1) & (yy > y - h - 2) & (yy <= y - h + 1)] = rgb(('b46490', '58948c', 'c49044', '7870ac')[int(r.integers(4))]) / 255 * .8; x += w + int(r.integers(4, 7))
        s.a[(yy > y) & (yy < y + 4)] = rgb('24182c') / 255; s.a[(yy > y) & (yy < y + 3)] = rgb('9c6c44') / 255; s.a[(yy > y) & (yy < y + 2)] = rgb('d0a068') / 255
    # two deep boards, one above the other
    def board(top, low, pal, d):
        q = (yy > top) & (yy <= low); b = np.floor((yy - top) / 13); s.a[q] = pick(pal, 1.7 + .7 * np.sin(b * 2.4 + d) + 1.1 * (broad - .5) + .8 * (fine - .5) + .35 * np.sin(xx / 7 + 3 * np.sin(yy / 5 + b)))[q]; s.a[q & ((yy - top) % 13 < 1)] = rgb(pal[0]) / 255 * .72; s.a[np.abs(yy - top) < 1.2] = rgb('f0c890') / 255
    e0 = 50 + 1.5 * np.sin(xx / 40); board(e0, 126 + 0 * xx, ('6c4438', '845440', '9c684a', 'b88058', 'd8a878'), 0.); m = (yy > 126) & (yy <= 134); s.a[m] = rgb('b07c4c') / 255; s.a[m & (yy < 128)] = rgb('f0c890') / 255; s.a[m & (yy > 132)] = rgb('5c3c2c') / 255; m = (yy > 134) & (yy <= 144); s.a[m] = s.a[m] * 0 + rgb('38242f') / 255
    board(142 + 0 * xx, LAND + 0 * xx, ('6c4438', '8c5c42', 'a87450', 'c49464', 'e8c08c'), 1.)
    for x in (2, 236): [s.a.__setitem__((np.abs(xx - x) < 4) & (yy > 126) & (yy < 146), rgb('24182c') / 255), s.a.__setitem__((np.abs(xx - x) < 3) & (yy > 126) & (yy < 146), rgb('a87450') / 255)]
    # the way, a row of paper labels
    seg = lambda p: np.min(np.hypot(xx[..., None] - p[::3, 0], yy[..., None] - p[::3, 1]), -1); stops = ORDER[:ORDER.index(UNTIL[step]) + 1]; path = curve([PLACES[q] for q in stops]); d = seg(path); m = d < 2.6; e = (d >= 2.6) & (d < 3.8); s.a[e] = s.a[e] * .5 + rgb('3c2428') / 255 * .5; L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(path, axis=0).T))]); k = np.argmin(np.hypot(xx[..., None] - path[::2, 0], yy[..., None] - path[::2, 1]), -1) * 2; s.a[m] = pick(('e8d8b4', 'fff4d8', 'fffaf0'), 1.2 + 1.1 * (fine - .5))[m]; s.a[m & (L[k] % 8 < 1.6)] = rgb('b8906c') / 255
    at = lambda q, f, dy=-2, k=.3: (PLACES[q][0], PLACES[q][1] + dy, f(), k); T = [at('mill', mb.mill), at('ferry', boat), at('cuckoohouse', little), at('notneeded', halfnight, -4)]
    for i in range(2, step + 1): T += [at(q, f) for q, f in LATER.get(i, {}).items()]
    for x, y, t, k in sorted(T, key=lambda t: t[1]): s.put(t, x, y, k)
    s.glow(150, 152, 26, 'ffd890', .30); s.glow(26, 154, 22, 'ffd890', .24); s.glow(68, 160, 20, 'c8f4ff', .22); lit and [s.glow(x, y - 12, 22, 'ffe8a8', .30) for x, y in PLACES.values()]
    # a dust sheet over what has not been told
    if step < 4:
        fold = 5 * np.sin(xx / 6.4 + yy / 40) + 3 * np.sin(xx / 15); hem = lambda b: b - 3 - 2.4 * np.abs(np.sin(xx / 8)); hide = {1: (yy < np.where((xx > 162) & (xx < 214), hem(101), hem(133))) & (yy > 48) | (xx > 211 + 3 * np.sin(yy / 6)) & (yy < hem(188)) & (yy > 48), 2: (yy < np.where((xx > 162) & (xx < 214), hem(101), np.where((xx > 240) & (xx < 300), hem(118), hem(133)))) & (yy > 48) | (xx > 302 + 3 * np.sin(yy / 6)) & (yy < hem(188)) & (yy > 48), 3: (xx < 152 + 3 * np.sin(yy / 6)) & (yy < hem(133)) & (yy > 48)}[step]
        edge = hide & ~(np.roll(hide, 1, 0) & np.roll(hide, -1, 0) & np.roll(hide, 1, 1) & np.roll(hide, -1, 1)); out = ~hide & (np.roll(hide, 1, 0) | np.roll(hide, -1, 0) | np.roll(hide, 1, 1) | np.roll(hide, -1, 1)); s.a[hide] = pick(('8c84a0', 'a49cb4', 'bcb4c8', 'd4cedc', 'e8e4ec'), 2 + .20 * fold + .8 * (broad - .5) + .3 * (fine - .5))[hide]; s.a[edge] = rgb('f0ecf4') / 255; s.a[out] = rgb('2c2038') / 255
    return s.a


if __name__ == '__main__':
    from PIL import Image
    a = [paint(True, i) for i in (1, 2, 3, 4)]; a = np.concatenate([np.concatenate(a[:2], 1), np.concatenate(a[2:], 1)]); Image.fromarray(np.uint8(np.clip(a, 0, 1) * 255)).resize((1280, a.shape[0] * 2), 0).save('/tmp/v.png')
