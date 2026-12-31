"""Paints the maps: python3 art/map.py [green|dusk|low ...], those of the other worlds are in map_dusk.py and map_low.py

The places come first (PLACES, the middle of what can be tapped, half of the pixels of the
screen), the land is painted around them. Below the map, from row LAND on, lie the small
pictures that move on it: the sails of the windmill and the hero who walks there.

Writes assets/map_<world>.png and mapart.go. The small pictures have the same places on all maps. The game darkens what is still closed.
"""
import os, sys
import numpy as np
from PIL import Image
import hero, partner, ship
from clock import METAL, disc, drum
from raster import Canvas, hexc, rot, slab, crag
from scene import noise

rgb = lambda c: np.array(hexc(c), float)
ART = os.path.dirname(os.path.abspath(__file__)); W, LAND = 320, 196
PLACES = dict(ship=(30, 163), meadow=(84, 169), millstead=(142, 161), cinder=(220, 167), jungle=(153, 111),
              highbough=(84, 76), graveyard=(168, 54), neon=(233, 95), tower=(278, 100), roof=(278, 53))
WAY = ['ship', 'meadow', 'millstead', 'cinder', 'jungle', 'highbough', 'graveyard', 'neon', 'tower']
BEND = {('cinder', 'jungle'): [(204, 138)], ('jungle', 'highbough'): [(112, 104)], ('graveyard', 'neon'): [(206, 70)]}     # a point the way takes in between

PATHS = [('meadow', (72, 140), (66, 110), (72, 92), 'highbough'), ('cinder', (250, 146), (276, 126), 'tower')]     # ways around what may be shut, greenPaths in core/content.go

R = lambda *c: [hexc(x) for x in c]
MATS = METAL | {
    'leaf': (R('1c4a3c', '2c6c48', '4c9448', '8cbc50', 'd8e078'), .1), 'deep': (R('123a3a', '1c5044', '2c6c48', '509050', '98c060'), .1),
    'bark': (R('2c2030', '4c3440', '785444', 'a87c54', 'd8b078'), .1), 'wall': (R('6c5464', 'a88880', 'dcc4a0', 'f8ecc8', 'fffbe8'), .1),
    'roof': (R('5c2438', '94383c', 'd05c44', 'f08c58', 'ffc890'), .1), 'green': (R('1c4448', '2c6c60', '4c9c78', '84c890', 'c8f0b0'), .1),
    'iron': (R('201828', '382c40', '58485c', '80707c', 'b0a0a4'), .2), 'brick': (R('30202c', '543440', '80504c', 'ac7058', 'd89c74'), .1),
    'stone': (R('343450', '585a7c', '8488a4', 'b0b4c8', 'e0e4ec'), .1), 'night': (R('141430', '20244c', '343c70', '505c98', '8494cc'), .2),
    'slate': (R('181838', '2c3060', '484c88', '6c74b0', 'a0acdc'), .2), 'fire': (R('e05c28', 'ff9838', 'ffd070', 'fff4c0'), 'glow'),
    'pink': (R('d83088', 'ff58a8', 'ffa0d0', 'ffe0f0'), 'glow'), 'teal': (R('1898a8', '30d8d0', '90fff0', 'e0fffc'), 'glow')}
PITCH = 32                                                                    # one looks down on it


def canvas(w, h, yaw=24): return Canvas(w, h, w / 2, 6, yaw=yaw, pitch=PITCH)


def done(c): return c.finish(MATS, front=1)[0], c.ox, c.h - c.oy


class Map:
    def __init__(s): s.a = np.zeros((LAND, W, 3))

    def put(s, thing, x, y, shade=.45):
        """Stands thing with its foot at x, y."""
        img, ox, oy = thing; h, w = img.shape[:2]; x0, y0 = int(round(x - ox)), int(round(y - oy))
        if shade:                                                             # its shadow falls to the left, the sun is on the right
            yy, xx = np.mgrid[0:LAND, 0:W]; r = max((img[..., 3] > 0).any(0).sum() / 2, 3)
            s.a[((xx - x + 2) / (r + 1)) ** 2 + ((yy - y) / (r * .45 + 1)) ** 2 < 1] *= 1 - shade
        X0, Y0, X1, Y1 = max(x0, 0), max(y0, 0), min(x0 + w, W), min(y0 + h, LAND); p = img[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]; m = p[..., 3] > 0
        s.a[Y0:Y1, X0:X1][m] = p[..., :3][m] / 255

    def glow(s, x, y, r, c, k):
        yy, xx = np.mgrid[0:LAND, 0:W]; g = np.round(np.exp(-((xx - x) ** 2 + ((yy - y) * 1.25) ** 2) / (r * r)) * 7) / 7
        s.a = np.clip(s.a + g[..., None] * k * rgb(c) / 255 * (.35 + .65 * s.a), 0, 1)


OPEN = LAND + 71                                                                # below the small pictures: the way that is open


def way():
    """The points of the way, from one place to the next."""
    p = [PLACES[WAY[0]]]
    for a, b in zip(WAY, WAY[1:]): p += BEND.get((a, b), []) + [PLACES[b]]
    return curve(p)


def curve(p):
    p = np.array([p[0]] + p + [p[-1]], float); out = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for t in np.linspace(0, 1, 40, endpoint=False): out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(out)


def tree(seed, mat='leaf', s=1.):
    r = np.random.default_rng(seed); c = canvas(22, 26); c.tube([(0, 0, 0), (0, 6 * s, 0)], [1.3 * s], 'bark'); c.blob((0, 9.5 * s, 0), (5.6 * s, 5.4 * s, 5.6 * s), mat)
    for _ in range(4): a = r.uniform(0, 6.3); c.blob((3.6 * s * np.cos(a), (9 + r.uniform(-1, 4)) * s, 3.6 * s * np.sin(a)), 3.3 * s, mat, new=False)
    return done(c)


def palm(seed):
    c = canvas(24, 26); top = np.array([1.5, 12, 0]); c.tube([(0, 0, 0), (.4, 6, 0), top], [1.2, .8], 'bark')
    for i in range(7): a = i * .9 + seed; d = np.array([np.cos(a), 0, np.sin(a)]); c.tube([top, top + d * 4 + (0, 1.4, 0), top + d * 8 - (0, 2.4, 0)], [1.3, .5], 'deep', new=i % 2 == 0)
    return done(c)


def bare(seed):
    r = np.random.default_rng(seed); c = canvas(20, 24); c.tube([(0, 0, 0), (0, 8, 0)], [1.1, .8], 'iron')
    for i in range(4): a = r.uniform(0, 6.3); c.tube([(0, 5 + i, 0), (3.4 * np.cos(a), 9 + i, 3 * np.sin(a)), (5 * np.cos(a), 12 + i, 3 * np.sin(a))], [.8, .5], 'iron', new=False)
    return done(c)


def tomb(seed):
    c = canvas(14, 16, 20 if seed % 2 else -14); c.hull((0, 3, 0), slab(2.2, 3.4, .9, 1.2), 'stone'); return done(c)


def pine(seed, s=1.):
    c = canvas(20, 30); c.tube([(0, 0, 0), (0, 4, 0)], [1.1], 'bark')
    for y, r in ((6, 5), (10, 4), (14, 2.8)): c.hull((0, y * s, 0), drum(2.8 * s, r * s, 9, .4), 'deep')
    return done(c)


def mountain(seed, s=1.):
    c = canvas(60, 56, 24)
    for x, h, r in ((0, 17, 13), (-9, 10, 9), (9, 12, 10)): c.hull((x * s, h * s, 0), drum(h * s, r * s, 6 + seed % 3, .8), 'stone'); c.hull((x * s, h * s * 1.7 + .3, 0), drum(h * s * .3 + .5, r * s * .3 + 1.2, 6 + seed % 3, .8), 'enamel')
    return done(c)


def flower(i):
    import build
    f = build.grid(build.FLOWER[0], build.PETALS['foe' if i % 3 else 'hero'] | build.GREEN); return f, 6, 12


def rock(seed, mat='brick', s=1.): c = canvas(22, 20); c.hull((0, 3 * s, 0), crag(seed, 6 * s, 6 * s, 5 * s), mat); return done(c)


def roof(c, x, y, z, w, d, h, mat):
    """A saddle roof along x."""
    c.hull((x, y, z), [((0, -1, 0), 0), ((1, 0, 0), w), ((-1, 0, 0), w), ((0, d / np.hypot(d, h), h / np.hypot(d, h)), d * h / np.hypot(d, h)), ((0, d / np.hypot(d, h), -h / np.hypot(d, h)), d * h / np.hypot(d, h))], mat)


def house(wall='wall', top='roof', yaw=28, w=5, lit='lamp'):
    c = canvas(28, 28, yaw); c.hull((0, 3, 0), slab(w, 3, 4), wall); roof(c, 0, 6, 0, w + 1, 5, 5, top); c.hull((-1, 1.8, 4), slab(1.1, 1.9, .4), 'bark'); c.hull((2.4, 3.4, 4), slab(.9, .9, .4), lit); return done(c)


MILL = (170, 148)                                                             # its foot; the sails turn in front of it, SAILS higher
SAILS = 19


def windmill(): c = canvas(24, 36); c.hull((0, 8, 0), drum(8, 5, 12, 3.4), 'wall'); c.hull((0, 18.4, 0), drum(2.6, 4.4, 12, .6), 'roof'); c.hull((0, 2, 4.6), slab(1.2, 2, .6), 'bark'); return done(c)


def sails(turn):
    c = Canvas(28, 28, 14, 14, yaw=14, pitch=8)
    for i in range(4):
        a = np.radians(turn + 90 * i); d, q = np.array([np.cos(a), np.sin(a), 0]), np.array([-np.sin(a), np.cos(a), 0]); c.tube([(0, 0, 0), d * 11.5], [.5], 'bark'); c.poly([d * 3, d * 11.5, d * 11.5 + q * 3.2, d * 3 + q * 3.2], 'enamel', normal=(.3, .4, .8))
    c.blob((0, 0, 1), 1.4, 'brass'); return c.finish(MATS, front=1)[0]


def works():
    """The foundry: two high chimneys, a great wheel and an oven that glows."""
    c = canvas(66, 74, 24); c.hull((0, 7, 0), slab(14, 7, 8), 'brick'); roof(c, 0, 14, 0, 15, 9, 6, 'iron')
    for x, h in ((-10, 19), (3, 24)): c.hull((x, h, -7), drum(h, 3.8, 12, 2.6), 'brick'); c.hull((x, h * 2 - 2, -7), drum(1.4, 3.6, 12), 'iron'); c.hull((x, h * 2 - 8, -7), drum(.8, 3.4, 12), 'roof')
    c.hull((-5, 5, 8), slab(5, 5, .8, 2.4), 'iron'); c.hull((-5, 4.4, 8.8), slab(3.6, 4, .5, 2), 'fire')
    turn = rot('y', -90); at = np.array([8, 9, 9]); c.hull(at, [(turn @ np.array(n), d) for n, d in disc(1, 5.4, 16)], 'copper'); c.hull(at + (0, 0, 1), [(turn @ np.array(n), d) for n, d in disc(.8, 2.2, 10)], 'black')
    for i in range(8): q = np.radians(i * 45 + 10); c.hull(at + 6.2 * np.array([np.cos(q), np.sin(q), 0]), slab(1.2, 1.2, 1), 'copper')
    return done(c)


def treehouse(s=1., yaw=24):
    c = canvas(44, 58, yaw); c.tube([(0, 0, 0), (0, 20 * s, 0)], [3.2 * s, 2.4 * s], 'bark')
    for a in (0, 2.1, 4.2): c.tube([(0, 2, 0), (5 * s * np.cos(a), 0, 5 * s * np.sin(a))], [1.8 * s, .8], 'bark', new=False)
    c.hull((0, 15 * s, 0), drum(.9, 9 * s, 12), 'bark'); c.hull((0, 19 * s, 0), slab(4.6 * s, 3.4 * s, 4.2 * s), 'wall'); c.hull((0, 24.4 * s, 0), drum(2.8 * s, 7.4 * s, 10, 1), 'green'); c.hull((1.6, 18.6 * s, 4.4 * s), slab(1.1, 1.3, .4), 'lamp')
    for x, y, z, r in ((-6, 28, -5, 5.5), (5, 30, -5, 6), (0, 34, -4, 5)): c.blob((x * s, y * s, z * s), r * s, 'leaf', new=False)
    return done(c)


def chapel():
    c = canvas(46, 60, -26); c.hull((2, 6, 0), slab(9, 6, 5.4), 'stone'); c.hull((-9, 10, 0), slab(4, 10, 4), 'stone'); c.hull((-9, 24, 0), drum(4.6, 5, 8, .4), 'slate')
    for x in (-1, 4, 9): c.hull((x, 6.4, 5.4), slab(1, 2.6, .4, .8), 'teal')
    c.hull((-9, 14, 4), slab(1.1, 2, .4, .8), 'teal')
    c.hull((6, 13, 0), slab(3, 2, 4), 'black'); c.hull((-1, 12, 0), slab(1.6, 3, 5), 'stone')           # it has no roof any more
    c.tube([(-9, 32, 0), (-9, 37, 0)], [.5], 'brass'); c.tube([(-11, 35, 0), (-7, 35, 0)], [.5], 'brass')
    return done(c)


def block(seed, h, top='slate', sign=None):
    """A house of the big town, some of its windows are lit."""
    r = np.random.default_rng(seed); w = 5 + seed % 3; c = canvas(32, h * 2 + 26, 24); c.hull((0, h, 0), slab(w, h, 5), 'night')
    if seed % 2: roof(c, 0, 2 * h, 0, w + .8, 6, 5, top)
    else: c.hull((0, 2 * h + .8, 0), slab(w + .8, .9, 5.8), top)
    for y in np.arange(3, 2 * h - 1, 4):
        for x in np.arange(-w + 2, w - 1, 3.2):
            if r.random() < .55: c.hull((x, y, 5), slab(.75, .95, .3), 'lamp')
    if sign: c.hull((w + .8, h * 1.3, 4.4), slab(.9, h * .55, 1.8), sign); c.hull((-1, 2 * h - 2, 5.5), slab(w * .6, 1.2, .5), sign)
    return done(c)


def tower():
    """Midnight Tower. The place of the last fight is its roof."""
    c = canvas(56, 92, 24); c.hull((0, 4, 0), slab(12, 4, 11), 'slate'); c.hull((0, 24, 0), slab(8, 24, 7.4), 'night'); c.hull((0, 18, 0), slab(8.8, 1, 8.2), 'brass'); c.hull((0, 49, 0), slab(10.4, 1.4, 9.8), 'brass')
    for x, z in ((-9, 8.6), (9, 8.6), (9, -8.6), (-9, -8.6)): c.hull((x, 53, z), slab(1, 3, 1), 'slate'); c.hull((x, 57.4, z), drum(1.8, 1.7, 8, .2), 'green')
    c.hull((0, 37, 7.6), [(rot('y', -90) @ np.array(n), d) for n, d in disc(.8, 7.2, 20)], 'brass'); c.hull((0, 37, 8.4), [(rot('y', -90) @ np.array(n), d) for n, d in disc(.6, 5.8, 20)], 'moon')
    c.tube([(0, 37, 9.6), (0, 41.6, 9.6)], [.6], 'black'); c.tube([(0, 37, 9.6), (-1.4, 40.2, 9.6)], [.7], 'black')
    for x, z in ((-4, 4), (4, 4), (4, -4), (-4, -4)): c.tube([(x, 50, z), (x, 60, z)], [.9], 'slate')
    c.blob((0, 55.6, 0), (2.6, 2.8, 2.6), 'brass'); c.hull((0, 63, 0), drum(3, 7, 8, .6), 'green')
    for y in (9, 14, 23, 28):
        for x in (-4, 0, 4): c.hull((x, y, 7.4), slab(.8, 1.2, .3), 'lamp')
    return done(c)


def wreck():
    img = ship.finish(ship.ship((), turn=ship.TURN, legs=False, words=False)); im = Image.fromarray(img).resize((img.shape[1] // 5, img.shape[0] // 5), Image.BOX); a = np.array(im); a[..., 3] = np.where(a[..., 3] > 120, 255, 0)
    m = a[..., 3] > 0; edge = m & ~(np.roll(m, 1, 0) & np.roll(m, -1, 0) & np.roll(m, 1, 1) & np.roll(m, -1, 1)); a[edge, :3] = rgb('2c2440'); return a, 150 // 5, ship.ROW // 5


def paint(open_way=False):
    yy, xx = np.mgrid[0:LAND, 0:W].astype(float); s = Map(); n, fine = noise(LAND, W, 60, 4, 3), noise(LAND, W, 7, 2, 8); path = np.concatenate([way()] + [curve([PLACES.get(q, q) if isinstance(q, str) else q for q in p]) for p in PATHS])
    dp = np.min(np.hypot(xx[..., None] - path[::4, 0], yy[..., None] - path[::4, 1]), -1)
    land = 1 - np.maximum(np.abs((xx - 160) / 170) ** 3, np.abs((yy - 100) / 108) ** 3) + (n - .5) * 1.0
    land -= np.exp(-(((xx - 292) / 34) ** 2 + ((yy - 168) / 32) ** 2)) * 1.3 + np.exp(-(((xx - 22) / 30) ** 2 + ((yy - 98) / 26) ** 2)) * 1.1
    land = np.maximum(land, .80 - dp / 46); land = np.maximum(land, .8 - np.hypot(xx - 278, (yy - 84) * .8) / 52); sea = land < .12
    pick = lambda pal, v: np.array([hexc(c) for c in pal], float)[np.clip(v.astype(int), 0, len(pal) - 1)] / 255
    s.a = pick(('74c8bc', '48a0b0', '2c7898', '20588c'), np.clip((.12 - land) * 2.2, 0, 1) * 4 + fine * .9 - .45)
    near = lambda x, y, r: np.exp(-((xx - x) ** 2 + ((yy - y) * 1.1) ** 2) / (r * r))
    wx, wy = (noise(LAND, W, 34, 3, 21) - .5) * 58, (noise(LAND, W, 34, 3, 22) - .5) * 58                     # so that no border is a circle
    near = lambda x, y, r: np.exp(-((xx + wx - x) ** 2 + ((yy + wy - y) * 1.1) ** 2) / (r * r))
    kind = np.stack([near(84, 164, 66) + .30, near(140, 104, 40) * 1.35, near(168, 48, 38) * 1.4, near(222, 164, 38) * 1.4, near(266, 84, 48) * 1.4]) + (fine - .5) * .34 * np.array([1, -1, 1, -1, 1])[:, None, None]; kind = kind.argmax(0)
    tone = n * 3 + fine * 2.4 - 1
    for i, pal in enumerate((('58984c', '6cb050', '88c058', 'a8d068'), ('1f5b46', '2b6f4c', '3b8450', '529a55'), ('46446c', '545478', '686484', '7c7894'), ('604848', '785850', '946c58', 'b08864'), ('242858', '2c3468', '384078', '484c88'))):
        m = (kind == i) & ~sea; s.a[m] = pick(pal, tone)[m]
    s.a[(land < .19) & ~sea] = rgb('ecdca4') / 255
    cliff = sea & np.roll(~sea, 3, 0); s.a[cliff] = rgb('8c6c58') / 255; foam = sea & ~cliff & (np.roll(~sea, 5, 0) | np.roll(~sea, 2, 1) | np.roll(~sea, -2, 1)) & (xx > 1) & (xx < W - 2) & (yy > 5) & (yy < LAND - 2); s.a[foam] = rgb('d8f4e4') / 255
    # the way: sand with a dark edge, paved in the town. Pale as far as one can go, dull behind that
    sand, town, stone = ('f8e2ac', 'b0a8dc', 'd0c4d4') if open_way else ('a48a68', '504c78', '70687e')
    for r, c in ((4.8, '4c3838'), (3.3, sand)):
        m = np.hypot(xx - path[:, 0][:, None, None], (yy - path[:, 1][:, None, None]) * 1.25).min(0) < r; col = np.broadcast_to(rgb(c) / 255, s.a.shape).copy(); col[kind == 4] = rgb('18183c' if r > 4 else town) / 255; col[kind == 2] = rgb('30284c' if r > 4 else stone) / 255; s.a[m] = col[m]
    s.a[(np.abs(fine - .5) < .012) & (kind == 3) & ~sea & (dp > 7)] = rgb('f08038') / 255            # cracks with embers
    # what stands on it, from back to front
    r = np.random.default_rng(4); x0, y0 = MILL; T = [(x, y, t, .4) for x, y, t in (
        (*np.add(PLACES['ship'], (3, 9)), wreck()), (124, 154, house()), (146, 147, house(yaw=-26, w=6)), (157, 160, house(w=4)), (x0, y0, windmill()),
        (222, 164, works()), (84, 80, treehouse(1.05)), (61, 73, treehouse(.78, -20)), (107, 74, treehouse(.8)), (168, 56, chapel()), (280, 101, tower()))]
    for i, (x, y, h, sign) in enumerate(((219, 90, 9, 'pink'), (236, 84, 13, 'teal'), (250, 92, 9, None), (246, 104, 6, 'pink'), (212, 102, 5, 'teal'), (259, 74, 8, None), (302, 88, 9, None), (300, 108, 7, None), (262, 114, 5, None), (308, 74, 6, None), (249, 66, 6, None))): T.append((x, y, block(i + 1, h, 'slate', sign), .4))
    kinds = ([tree(i) for i in range(4)] + [tree(9, s=.7)] + [pine(i) for i in range(2)], [tree(i, 'deep', 1.05) for i in range(4)] + [palm(i) for i in range(4)], [bare(i) for i in range(3)] + [tomb(i) for i in range(4)], [rock(i) for i in range(3)] + [rock(7, 'iron', .7)], [block(20, 4), block(21, 3), block(23, 4)]); gap = (17, 9, 13, 16, 17); pts = []
    field = np.zeros((LAND, W), bool)
    for fx, fy, fw, fh, c in ((116, 184, 15, 6, 'e4c060'), (150, 182, 13, 6, 'd0d068'), (122, 138, 13, 6, 'e4c060')):
        m = (np.abs(xx - fx + (yy - fy) * .5) < fw) & (np.abs(yy - fy) < fh); field |= m; s.a[m] = rgb(c) / 255; s.a[m & (((xx + yy * .5) // 2) % 3 == 0)] *= .84; s.a[m & np.roll(~m, -1, 0)] *= .7
    clear = {k: 20 for k in PLACES} | dict(mill=20, ship=25, meadow=17, roof=26, millstead=27, cinder=25, highbough=27, neon=25, tower=25, jungle=13)
    for _ in range(9000):
        x, y = int(r.integers(5, 315)), int(r.integers(16, 192)); k = kind[y, x]
        if land[y, x] < .28 or dp[y, x] < 9 or any(dp[max(y - q, 0), x] < 8 for q in (6, 12, 18)) or (field[y, x] and k == 0) or any(np.hypot(x - a, (y - 4 - b) * 1.1) < clear[q] for q, (a, b) in (PLACES | {'mill': MILL}).items()) or any(np.hypot(x - a, (y - b) * 1.3) < gap[k] for a, b in pts) or (y < 48 and (x < 124 or x > 246)): continue
        pts.append((x, y))
        if k == 0 and r.random() < .35:                                       # flowers instead of a tree
            for _ in range(5): fx, fy = x + int(r.integers(-5, 6)), y + int(r.integers(-3, 4)); s.a[fy, fx] = rgb(('fff0c8', 'f07870', 'c898f0')[int(r.integers(3))]) / 255
        else: T.append((x, y, kinds[k][int(r.integers(len(kinds[k])))], .35))
    for x, y, q in ((34, 34, 1.), (58, 28, .8), (82, 36, .95), (108, 26, .7), (262, 26, .7), (300, 34, .8)): T.append((x, y, mountain(int(x), q), .3))
    mx, my = PLACES['meadow']
    for _ in range(46): a, q = r.uniform(0, 6.3), r.uniform(7, 16); fx, fy = int(mx + q * np.cos(a)), int(my + q * .7 * np.sin(a)); s.a[fy:fy + 2, fx] = rgb('3c7c44') / 255; s.a[fy, fx] = rgb(('fff8e0', 'e0b0ff', 'fff8e0')[int(r.integers(3))]) / 255
    for i, (dx, dy) in enumerate(((-13, -5), (-3, -9), (9, -7), (15, 0), (-16, 4))): T.append((mx + dx, my + dy, flower(i), .25))
    jx, jy = PLACES['jungle']                                                 # the waterfall and its pond
    s.a[((xx - jx - 16) / 9) ** 2 + ((yy - jy + 2) / 5) ** 2 < 1] = rgb('3c98a8') / 255; T.append((jx + 16, jy - 5, rock(3, 'stone', 1.5), .2))
    for x, y, t, d in sorted(T, key=lambda t: t[1]): s.put(t, x, y, d)
    s.a[jy - 16:jy - 1, jx + 15:jx + 19] = rgb('a8e8e8') / 255; s.a[jy - 16:jy - 1:3, jx + 16] = 1; s.a[jy - 2:jy, jx + 12:jx + 22] = rgb('e8fcf8') / 255
    # light: the sun on the meadow, night over the big town, the first light above its roof
    s.a *= 1 - .20 * np.clip(near(262, 90, 60) * 1.5, 0, 1)[..., None] * np.array([1, .8, .3])
    for (x, y, q, c, k) in ((222, 160, 26, 'ff9030', .5), (142, 150, 26, 'ffc870', .2), (278, 40, 26, 'ffb060', .55), (228, 86, 22, 'ff50a8', .30), (168, 48, 20, '50e0d0', .22), (84, 66, 22, 'ffe090', .15)): s.glow(x, y, q, c, k)
    return s.a


FINDS = dict(                                                                  # what lies by the road, looked at once
    bottle=("..........oo..", ".........obbo.", "........oGbbo.", ".......oGGGo..", "....oooGWGo...", "...oGGGWPGo...", "..oGWWPPPGo...", "..oGWPPPGo....", "..oGPPPGGo....", "..oGGGGGo.....", "...ooooo......"),
    mould=("....ooooo.....", "..ooIIIiioo...", ".oIIkkkkkiio..", ".oIkFFFFFkio..", ".oIkFYYYFkio..", ".oRRRRRRRRRo..", ".orRrRrRrRro..", ".oiiiioRRoio..", "..oiiioRroo...", "...ooooRRo....", "......orRo....", ".......oo....."),
    hopper=(".................l.l........", "................l.l.........", "................ool.........", ".........o.....oGGo.........", "........oGo...oGgRRo........", "........oGGo..oGgRwo...ooo..", ".........oGGooGGgRRo..o...o.", "........ooGGGGGgggo..ooooooo", ".......olLogGGGggo...obYbYbo", ".......olLoggggoLo...obbbbbo", "........oLo.oLo.oLo..obbbbbo", "........ooo.ooo.ooo..ooooooo"),
    stone=("....oooo......", "..ooSSSSoo....", ".oSSSSSSSso...", ".oSMMSSSSso...", ".oSMMSSMSsso..", "oSSSSSMMSsso..", "oSSSSSSMSsso..", "oSSSSSSSssso..", "osSSSSSsssso..", "ossssssssdo...", ".ooddddddo....", "...oooooo....."),
    wall=("oooooooooooo..", "oBBBdBBBBdBo..", "oPPBBBTTBBBo..", "oPBPddTdTddo..", "oPPBBBTTBPBo..", "oPBddPTddPdo..", "oPPPBPBTBPBo..", "oddBPPPddddo..", "oBBBdBBBBdBo..", "oddddddddddo..", "oooooooooooo.."))
SHADES = dict(o='241c2c', G='4ca890', W='c8f4e0', P='f4e4b8', b='a87048', I='9890a8', i='645c78', k='342c44', F='e07038', Y='ffd070', R='e04848', r='a02c44', g='7cac3c', L='e09838', l='c88030', w='ffd8d0', S='98a0bc', s='6c7494', d='4c4c70', t='1898a8', M='fff4c0', B='8c6880', T='30d8d0')


def find(name, rows):
    """A small thing by the road, in half of the pixels of the screen."""
    other = dict(timetable=dict(B='3c6cb0', W='fffcf8', k='34406c'), flag=dict(Y='ffc83c', G='e8c07c'), freshpaint=dict(W='fffcf0', k='5c4470'), blank=dict(Y='e4bc84', L='c4925c', b='f8ecc8', W='fffcf8'), numbers=dict(B='6c94bc', W='fffcf8', k='34406c'), coaster=dict(Y='f8cc58', P='fff6dc', k='4c4068', b='a87048'), mirrors=dict(Y='d8a02c', W='f0fcff', G='a8d0e8'), hopper=dict(G='b4d450', g='7cac3c'), wall=dict(P='ff58a8'), folder=dict(G='549074', g='2c6054', W='f8fcff', k='8c94a8'), last=dict(k='241c44', P='f0ecf4', B='5c4c94', W='ffffff'), sign=dict(P='fcf4e0', k='3c3454', g='8492a8'), flat=dict(P='f4e8cc', B='7c5480', C='d8a868', c='9c6c44'), doormat=dict(b='b48454', B='8c5c40', P='f8ecd0'), towels=dict(W='fffaf0', S='ffd868', G='58c0c0', Y='f49cb4'), parlour=dict(W='e8f4ff', F='f08838', Y='ffd070', P='f0c078', b='c08848'), silver=dict(S='b8c8e4', W='ffffff'), signs=dict(P='f8ecd0', F='f0b850', b='8c6048'), paintline=dict(P='fffaf0', A='8a7888', W='b8aab4', F='ffc860'), paintshop=dict(P='f4ead8', A='8a7888', W='c8ccb8', S='b0b4c0'), beachtowel=dict(P='fffaf0', A='8a7888', I='c0a878')).get(name, {}); img = np.zeros((len(rows), len(rows[0]), 4), np.uint8)
    for y, row in enumerate(rows):
        for x, c in enumerate(row):
            if c != '.': img[y, x] = (*hexc((SHADES | other)[c]), 255)
    return img


def lit(im):
    """The same with a light edge around it, so that one finds it at once."""
    im = np.pad(im, ((1, 1), (1, 1), (0, 0))); m = im[..., 3] > 0; edge = (np.roll(m, 1, 0) | np.roll(m, -1, 0) | np.roll(m, 1, 1) | np.roll(m, -1, 1)) & ~m; im[edge] = (*hexc('fffbe8'), 255); return im


def small(turning, finds):
    """What turns on the map, a quarter turn in six pictures, and the two heroes standing and walking."""
    out = [turning(-15 * i) for i in range(6)]; who = [(m, m.frames()['rest'][i]) for m in (hero, partner) for i in (0, 2)]
    for m, p in who:
        img = m.draw(p)[0]; im = np.array(Image.fromarray(img).resize((img.shape[1] * 2 // 5, img.shape[0] * 2 // 5), Image.BOX)); im[..., 3] = np.where(im[..., 3] > 110, 255, 0); y, x = np.where(im[..., 3] > 0); out.append(lit(im[y.min():y.max() + 1, x.min():x.max() + 1]))
    return out + [find(*f) for f in finds.items()] + [lit(find(*f)) for f in finds.items()]


def way_of(a, shut, free, pics):
    """Puts the parts of a map into one picture and returns where the small ones lie."""
    x, y, at = 0, LAND + 1, []; a[:LAND, :, :3] = shut; a[:LAND, :, 3] = 255
    pale = (shut != free).any(-1); a[OPEN:, :][pale] = (*[0] * 3, 255); a[OPEN:, :, :3][pale] = free[pale]      # only what one sees of the way, nothing over ship and houses
    for im in pics:
        h, w = im.shape[:2]
        if x + w > W: x, y = 0, LAND + 36
        a[y:y + h, x:x + w] = im; at.append((x, y, w, h)); x += w + 1
    return at


def sheet(world, paint, turning, finds):
    a = np.zeros((OPEN + LAND, W, 4), np.uint8); shut, free = ((np.clip(paint(o), 0, 1) * 255).round() for o in (False, True)); at = way_of(a, shut, free, small(turning, finds))
    im = Image.fromarray(a).quantize(200, dither=Image.Dither.NONE); path = f'{ART}/../assets/map_{world}.png'; im.save(path, optimize=True); print(path, os.path.getsize(path) // 1024, 'KB'); return at


def main(*worlds):
    import map_tilt, acts, map_august, map_bay, map_case, map_depot, map_dusk, map_even, map_guffaw, map_low, map_post, map_rounds, map_smooth, map_yesterday
    made = dict(green=(paint, sails, FINDS), dusk=(map_dusk.paint, map_dusk.wheel, map_dusk.FINDS), low=(map_low.paint, map_low.wheel, map_low.FINDS), case=(map_case.paint, map_case.wheel, map_case.FINDS), depot=(map_depot.paint, map_depot.wheel, map_depot.FINDS), august=(map_august.paint, map_august.wheel, map_august.FINDS),
                rounds=(map_rounds.paint, sails, map_rounds.FINDS), bay=(map_bay.paint, sails, map_bay.FINDS), guffaw=(map_guffaw.paint, map_guffaw.wheel, map_guffaw.FINDS), postoffice=(map_post.paint, map_post.vane, map_post.FINDS), yesterday=(map_yesterday.paint, map_yesterday.wheel, map_yesterday.FINDS), evenfield=(map_even.paint, map_even.vane, map_even.FINDS), smooth=(map_smooth.paint, map_smooth.vane, map_smooth.FINDS), **{w: (m.paint, m.wheel, m.FINDS) for w, m in acts.merged('MAPS').items()})                # nothing turns there, but the sheets are all alike
    places = {}                                                                # the same for every map, whether it is painted or not
    for world, (land, turning, finds) in made.items():
        at = map_tilt.sheet(world, map_tilt.flat.paint, turning, finds) if world == 'green' and (not worlds or world in worlds) else sheet(world, land, turning, finds) if not worlds or world in worlds else way_of(np.zeros((OPEN + LAND, W, 4), np.uint8), *[np.zeros((LAND, W, 3))] * 2, small(turning, finds)); places[world] = at
    if not worlds or 'depot' in worlds:                                        # there everything that is brought back changes the map
        for back in range(1, 5): sheet(f'depot_{back}', lambda o: map_depot.paint(o, back), map_depot.wheel, map_depot.FINDS)
    if not worlds or 'august' in worlds:                                       # there a stamp falls after every boss, and in the end one house is green
        for won in range(1, 5): sheet(f'august_{won}', lambda o: map_august.paint(o, max(3 - won, 0), won == 4), map_august.wheel, map_august.FINDS)
    if not worlds or 'rounds' in worlds:                                       # there the order is free: one bit for every crate that is home
        for home, ants in ((1, 0), (2, 0), (3, 0), (1, 1), (3, 1), (5, 2), (7, 2)):  # and ants, once the story leads back there
            sheet(f'rounds_{home}' + '_ants' * (ants == 1), lambda o: map_rounds.paint(o, oven=bool(home & 1), echo=bool(home & 2), picnic=ants), sails, map_rounds.FINDS)
        for name, view in (('fog', False), ('view', True)): sheet(f'rounds_7_{name}', lambda o: map_rounds.paint(o, oven=True, echo=True, picnic=2, view=view), sails, map_rounds.FINDS)
    if not worlds or 'bay' in worlds:                                          # see bayMap in pictures.go: the line climbs, the painter and the flag give in, and then there are two skies
        for i, now in enumerate((dict(step=1), dict(painter=True, step=1), dict(painter=True, step=1, bearer=True), dict(painter=True, bearer=True, end='morning'), dict(painter=True, bearer=True, end='evening'))): sheet(f'bay_{i + 1}', lambda o: map_bay.paint(o, **now), sails, map_bay.FINDS)
    if not worlds or 'guffaw' in worlds: sheet('guffaw_1', lambda o: map_guffaw.paint(o, True), map_guffaw.wheel, map_guffaw.FINDS)  # once they can laugh again
    if not worlds or 'postoffice' in worlds: sheet('postoffice_1', lambda o: map_post.paint(o, True), map_post.vane, map_post.FINDS)  # nobody queues any more
    if not worlds or 'yesterday' in worlds: sheet('yesterday_1', lambda o: map_yesterday.paint(o, True), map_yesterday.wheel, map_yesterday.FINDS)  # it has rained
    if not worlds or 'smooth' in worlds: sheet('smooth_1', lambda o: map_smooth.paint(o, 1), map_smooth.vane, map_smooth.FINDS)  # the queue is through
    if not worlds or 'evenfield' in worlds: sheet('evenfield_1', lambda o: map_even.paint(o, True), map_even.vane, map_even.FINDS)  # they talk to each other again
    if not worlds or 'low' in worlds: sheet('low_1', lambda o: map_low.paint(o, True), map_low.wheel, map_low.FINDS)  # somebody has rowed out
    for w, late in acts.merged('OVER').items():
        if not worlds or w in worlds: sheet(f'{w}_1', late, *made[w][1:])
    for name, (w, later) in acts.merged('LATER').items():
        if not worlds or w in worlds: (map_tilt.sheet if w == 'green' else sheet)(name, later, *made[w][1:])
    if any(p[:10] != places['green'][:10] for p in places.values()): sys.exit('what turns has another size on one of the maps')
    at = places['green']; box = lambda b: '{X: %d, Y: %d, Width: %d, Height: %d}' % b; n = lambda w: len(made[w][2])
    rects = lambda first: [f'\t"{name}": {box(b)},' for w in made for name, b in zip(made[w][2], places[w][10 + first * n(w):][:n(w)])]
    go = ['// Code generated by art/map.py. DO NOT EDIT.', '', 'package main', '', 'import rl "github.com/gen2brain/raylib-go/raylib"', '', '// The map is painted half as large as it is shown. The pictures that move on it',
          '// lie below it in the same file, on every map in the same places.', f'const mapLand = {LAND}', '', '// mapOpen is where the way begins that is open, as large as the map.', f'const mapOpen = {OPEN}', '', '// mapTurns are what turns on a map, a quarter turn: a windmill or a big wheel.', 'var mapTurns = [...]rl.Rectangle{'] + [f'\t{box(b)},' for b in at[:6]] + ['}', '',
          '// mapAxles are where their middles are.', 'var mapAxles = map[string]rl.Vector2{', '\t"green": {X: %d, Y: %d},' % map_tilt.axle(), '\t"dusk": {X: %d, Y: %d},' % map_dusk.AXLE, '\t"low": {X: %d, Y: %d},' % map_low.AXLE, '\t"case": {X: %d, Y: %d},' % map_case.AXLE, '\t"depot": {X: %d, Y: %d},' % map_depot.AXLE, '\t"august": {X: %d, Y: %d},' % map_august.AXLE, '\t"guffaw": {X: %d, Y: %d},' % map_guffaw.AXLE, '\t"postoffice": {X: %d, Y: %d},' % map_post.AXLE, '\t"yesterday": {X: %d, Y: %d},' % map_yesterday.AXLE, '\t"evenfield": {X: %d, Y: %d},' % map_even.AXLE, '\t"smooth": {X: %d, Y: %d},' % map_smooth.AXLE, *['\t"%s": {X: %d, Y: %d},' % (w, *m.AXLE) for w, m in acts.merged('MAPS').items()], '}', '',
          '// mapHero is the hero, small.', 'var mapHero = [...]rl.Rectangle{'] + [f'\t{box(b)},' for b in at[6:8]] + ['}', '', '// mapPartner is who comes along.', 'var mapPartner = [...]rl.Rectangle{'] + [f'\t{box(b)},' for b in at[8:10]] + ['}', '', '// mapFinds are the small things by the road.', 'var mapFinds = map[string]rl.Rectangle{'] + rects(0) + ['}', '', '// mapFresh are the same as long as nobody looked at them.', 'var mapFresh = map[string]rl.Rectangle{'] + rects(1) + ['}', '']
    open(f'{ART}/../mapart.go', 'w').write('\n'.join(go))


if __name__ == '__main__': main(*sys.argv[1:])
