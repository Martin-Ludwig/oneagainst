"""The map of Case 400, painted by art/map.py. It is the green world of the first act, and
somebody is packing it: squares of the land are cut out, graph paper lies where they were,
and whatever still stands has a number."""
import numpy as np
import map as green
from map import LAND, MATS, SAILS, W, Map, block, canvas, curve, done, house, mountain, pine, rgb, rock, sails, tower, tree, treehouse, windmill
from clock import drum
from raster import hexc, rot, slab
from scene import noise

R = lambda *c: [hexc(x) for x in c]
MATS |= {'grey': (R('2c2c38', '4c4e5c', '787c8c', 'a8b0bc', 'dce4e8'), .1), 'pale': (R('5c5e6c', '8c90a0', 'b8bcc8', 'dce0e4', 'ffffff'), .1), 'paper': (R('8c94a8', 'c4ccd8', 'f0f4f8', 'ffffff', 'ffffff'), .1), 'case': (R('4c2830', '84483c', 'c07c4c', 'e8b070', 'fce0a8'), .1), 'file': (R('183c3c', '2c6054', '549074', '9ccca0', 'dcf4d0'), .1), 'rope': (R('a02c3c', 'e05048', 'ff9080'), .1), 'coat1': (R('24406c', '3c6ca0', '78a8d0'), .1), 'coat2': (R('6c3c70', 'a05c9c', 'd898c8'), .1), 'coat3': (R('8c5c20', 'd09c38', 'f8d878'), .1), 'face': (R('8c5040', 'd09070', 'fcd0a8'), .1)}
PLACES = dict(clearing=(35, 159), queue=(89, 128), square=(168, 159), alley=(250, 119), office=(260, 61), ring=(159, 66))
WAY = ['clearing', 'queue', (125, 150), 'square', (212, 150), 'alley', (279, 90), 'office', (215, 46), 'ring']      # caseSpots in core/content.go
MILL = (112, 112); AXLE = (MILL[0] + 1, MILL[1] - SAILS); wheel = sails
CELL = 26                                                                     # how large the squares are that are cut out


def way(): return curve([PLACES.get(q, q) if isinstance(q, str) else q for q in WAY])


def roll():
    """A piece of meadow, ready to be carried away."""
    c = canvas(32, 26, 40); c.hull((0, 5, 0), drum(10, 5, 14), 'leaf', R=rot('x', 90)); c.hull((0, 5, 10.2), drum(.4, 4.4, 14), 'bark', R=rot('x', 90)); c.hull((0, 5, 10.7), drum(.3, 2.4, 10), 'leaf', R=rot('x', 90))
    for z in (-5, 5): c.tube([(5.4 * np.cos(a), 5 + 5.4 * np.sin(a), z) for a in np.linspace(-.3, 3.4, 9)], [.7], 'rope')
    return done(c)


def cases(seed):
    c = canvas(26, 26, 20 - 40 * (seed % 2))
    for x, y, w, h, m in ((-3, 0, 5, 3.6, 'case'), (5, 0, 3, 2.8, 'roof'), (-2, 7.2, 3.6, 2.4, 'file')): c.hull((x, y + h, 0), slab(w, h, 2.6), m); c.tube([(x - 1.2, y + 2 * h, 0), (x, y + 2 * h + 1.4, 0), (x + 1.2, y + 2 * h, 0)], [.6], 'bark')
    return done(c)


def number():
    """A peg with a number on it."""
    c = canvas(14, 20, 16); c.tube([(0, 0, 0), (0, 9, 0)], [.7], 'bark'); c.hull((0, 9, .8), slab(3.4, 2.4, .4), 'paper'); c.hull((.4, 9, 1.4), slab(1.8, .7, .2), 'rope'); return done(c)


def painted(seed, h):
    """A house of the big town, and it is grey now."""
    r = np.random.default_rng(seed); w = 5 + seed % 3; c = canvas(32, h * 2 + 26, 24); c.hull((0, h, 0), slab(w, h, 5), 'grey'); c.hull((0, 2 * h + .8, 0), slab(w + .8, .9, 5.8), 'pale')
    for y in np.arange(3, 2 * h - 1, 4):
        for x in np.arange(-w + 2, w - 1, 3.2): c.hull((x, y, 5), slab(.75, .95, .3), 'paper' if r.random() < .45 else 'pale')
    if seed % 2: c.hull((-1, 2 * h - 2, 5.5), slab(w * .6, 1.4, .5), 'pale'); [c.tube([(x, 2 * h - 3, 6), (x, 2 * h - 5.4 - x % 2, 6)], [.6], 'pale') for x in (-3, 0)]
    return done(c)


def archive():
    """The tower with a thirteenth floor that looks like a drawer pulled out."""
    c = canvas(56, 92, 24); c.hull((0, 4, 0), slab(12, 4, 11), 'slate'); c.hull((0, 21, 0), slab(8, 21, 7.4), 'night'); c.hull((0, 42, 0), slab(9, 1, 8.2), 'brass'); c.hull((2, 30, 5), slab(8.6, 4.4, 7.4), 'file'); c.hull((2, 30, 12.6), slab(6.8, 3, .5), 'file'); c.hull((2, 31, 13.2), slab(2.6, 1, .3), 'paper'); c.hull((2, 28.6, 13.2), slab(2.2, .5, .5), 'brass')
    for x in (-4, 0, 4): c.hull((x, 35.6, 8), slab(1.6, 3, 2.4), 'paper', R=rot('z', x))
    c.hull((0, 47, 0), drum(4, 9, 8, .6), 'green')
    for y in (8, 13, 18, 23):
        for x in (-4, 0, 4): c.hull((x, y, 7.4), slab(.8, 1.2, .3), 'lamp')
    return done(c)


def person(i):
    c = canvas(14, 18, 30); c.tube([(0, .6, 0), (0, 5, 0)], [2.1, 1.6], ('coat1', 'coat2', 'coat3', 'green', 'roof')[i % 5]); c.blob((0, 7.4, 0), 1.9, 'face' if i % 3 else 'leaf')
    if i % 3 == 1: c.hull((0, 9.2, 0), drum(.9, 2, 8, 1.2), 'bark')
    return done(c)


def stand():
    """Where the case will be decided: a floor of boards and a board with a number."""
    c = canvas(52, 50, 24); c.hull((0, 1.6, 0), slab(15, 1.6, 11), 'bark'); c.hull((0, 3.4, 0), slab(13.4, .4, 9.4), 'case')
    for x in (-13, 13):
        for z in (-9, 9): c.tube([(x, 3, z), (x, 11, z)], [.8], 'brass')
    for z in (-9, 9): c.tube([(-13, 9.6, z), (0, 8.2, z), (13, 9.6, z)], [.6], 'rope')
    for x in (-6, 6): c.tube([(x, 3, -9), (x, 20, -9)], [.8], 'iron')
    c.hull((0, 21, -9), slab(9, 4.4, 1), 'black'); [c.hull((x, 21, -7.8), slab(1.5, 2.4, .3), 'fire') for x in (-4.6, 0, 4.6)]; return done(c)


def paint(open_way=False):
    yy, xx = np.mgrid[0:LAND, 0:W].astype(float); s = Map(); n, fine = noise(LAND, W, 60, 4, 3), noise(LAND, W, 7, 2, 8); path = way(); dp = np.min(np.hypot(xx[..., None] - path[::4, 0], yy[..., None] - path[::4, 1]), -1)
    pick = lambda pal, v: np.array([hexc(c) for c in pal], float)[np.clip(v.astype(int), 0, len(pal) - 1)] / 255
    land = 1 - np.maximum(np.abs((xx - 160) / 170) ** 3, np.abs((yy - 100) / 108) ** 3) + (n - .5) * 1.0
    land -= np.exp(-(((xx - 296) / 34) ** 2 + ((yy - 172) / 30) ** 2)) * 1.3 + np.exp(-(((xx - 20) / 30) ** 2 + ((yy - 90) / 26) ** 2)) * 1.1; land = np.maximum(land, .80 - dp / 46); sea = land < .12
    s.a = pick(('74c8bc', '48a0b0', '2c7898', '20588c'), np.clip((.12 - land) * 2.2, 0, 1) * 4 + fine * .9 - .45); tone = n * 3 + fine * 2.4 - 1
    wx, wy = (noise(LAND, W, 34, 3, 21) - .5) * 50, (noise(LAND, W, 34, 3, 22) - .5) * 50; near = lambda x, y, r: np.exp(-((xx + wx - x) ** 2 + ((yy + wy - y) * 1.1) ** 2) / (r * r))
    kind = (np.stack([np.full((LAND, W), .5), near(60, 90, 40) * 1.2, near(254, 112, 42) * 1.3]) + (fine - .5) * .3 * np.array([1, -1, 1])[:, None, None]).argmax(0)
    for i, pal in enumerate((('58984c', '6cb050', '88c058', 'a8d068'), ('1f5b46', '2b6f4c', '3b8450', '529a55'), ('60626c', '74767e', '888a92', '9c9ea4'))): m = (kind == i) & ~sea; s.a[m] = pick(pal, tone)[m]
    s.a[(land < .19) & ~sea] = rgb('ecdca4') / 255; cliff = sea & np.roll(~sea, 3, 0); s.a[cliff] = rgb('8c6c58') / 255; foam = sea & ~cliff & (np.roll(~sea, 5, 0) | np.roll(~sea, 2, 1) | np.roll(~sea, -2, 1)) & (xx > 1) & (xx < W - 2) & (yy > 5) & (yy < LAND - 2); s.a[foam] = rgb('d8f4e4') / 255
    # what is gone: whole squares, also out of the sea
    gx, gy = np.floor((xx + 4) / CELL), np.floor((yy + 6) / (CELL * .8)); u, v = (xx + 4) % CELL, (yy + 6) % (CELL * .8); gone = np.zeros((LAND, W), bool)
    for i, j in ((5, 6), (6, 8), (7, 8), (8, 6), (7, 6), (2, 8), (3, 8), (4, 3), (5, 4), (6, 4), (7, 3), (2, 2), (3, 1), (1, 1), (11, 7), (11, 8), (12, 8), (10, 8), (0, 3), (0, 4), (12, 1), (6, 1), (1, 8), (8, 4), (4, 1)): gone |= (gx == i) & (gy == j)
    gone &= dp > 6.5; line = (u % 4 < 1) | (v % 3.4 < 1); s.a[gone] = np.where(line[..., None], rgb('98b8d8'), rgb('e4ecf4'))[gone] / 255
    top = gone & np.roll(~gone, 1, 0); s.a[top | (gone & np.roll(~gone, 2, 0))] = rgb('6c4c3c') / 255; s.a[gone & np.roll(~gone, 3, 0) & ~np.roll(~gone, 2, 0)] = rgb('a08060') / 255; s.a[gone & np.roll(~gone, 1, 1)] = rgb('7c98b8') / 255
    sand, grey, white = ('f8e2ac', 'ffffff', 'f8e2ac') if open_way else ('a48a68', 'a8a8b0', 'a48a68')
    for r, c in ((4.8, '4c3838'), (3.3, sand)):
        m = np.hypot(xx - path[:, 0][:, None, None], (yy - path[:, 1][:, None, None]) * 1.25).min(0) < r; col = np.broadcast_to(rgb(c) / 255, s.a.shape).copy(); col[kind == 2] = rgb('30323c' if r > 4 else grey) / 255; s.a[m] = col[m]
    import ship
    img = ship.finish(ship.ship(ship.ORDER, turn=0, words=False)); im = green.Image.fromarray(img).resize((img.shape[1] // 5, img.shape[0] // 5), green.Image.BOX); a = np.array(im); a[..., 3] = np.where(a[..., 3] > 120, 255, 0)
    m = a[..., 3] > 0; rim = m & ~(np.roll(m, 1, 0) & np.roll(m, -1, 0) & np.roll(m, 1, 1) & np.roll(m, -1, 1)); a[rim, :3] = rgb('2c2440')
    T = [(x, y, t, .4) for x, y, t in ((26, 172, (a, 30, (176 - 14) // 5)), (72, 118, house()), (*MILL, windmill()), (84, 112, house('wall', 'green', -24, 4)), (56, 106, treehouse(.8)), (42, 122, treehouse(.62, -20)),
        (149, 150, roll()), (188, 168, roll()), (180, 146, cases(1)), (146, 174, cases(2)), (212, 141, tree(3, 'leaf', 1.2)), (268, 60, archive()), (159, 72, stand()))]
    T += [(int(98 + 6.4 * i), int(134 + 5 * np.sin(i * .9) - i * .2), person(i), .2) for i in range(5)] + [(int(58 + 5.6 * i), int(140 - i * .5 + (i % 2)), person(i + 3), .2) for i in range(4)]
    for i, (x, y, h) in enumerate(((228, 112, 8), (240, 104, 12), (254, 98, 9), (270, 108, 10), (232, 128, 5), (282, 122, 7), (268, 132, 5), (246, 134, 4), (294, 108, 6))): T.append((x, y, painted(i + 1, h), .4))
    r = np.random.default_rng(6); pts = []; kinds = ([tree(i) for i in range(4)] + [pine(1), pine(2), number()], [tree(i, 'deep', 1.05) for i in range(4)] + [pine(3)], [painted(20, 3), painted(22, 4), number()]); clear = dict(clearing=26, queue=26, square=24, alley=24, office=26, ring=26)
    for _ in range(9000):
        x, y = int(r.integers(5, 315)), int(r.integers(16, 192)); k = kind[y, x]
        if land[y, x] < .28 or gone[max(y - 3, 0):y + 2, max(x - 4, 0):x + 5].any() or dp[y, x] < 9 or any(dp[max(y - q, 0), x] < 8 for q in (6, 12, 18)) or any(np.hypot(x - a, (y - 4 - b) * 1.1) < clear[q] for q, (a, b) in PLACES.items()) or any(np.hypot(x - a, (y - b) * 1.3) < (17, 10, 17)[k] for a, b in pts) or any(np.hypot(x - q[0], (y - q[1]) * 1.3) < 15 for q in T if q[3] == .4) or (y < 44 and (x < 124 or x > 290)): continue
        pts.append((x, y)); T.append((x, y, kinds[k][int(r.integers(len(kinds[k])))], .35))
    for i, (x, y) in enumerate(((143, 126), (196, 150), (92, 170), (232, 172), (120, 80), (198, 92))): T.append((x, y, number(), .3))
    for x, y, q in ((34, 34, 1.), (58, 28, .8), (82, 36, .95), (108, 26, .7), (300, 32, .8)): T.append((x, y, mountain(int(x), q), .3)); T.append((x + 5, y + 4, number(), .1))
    for x, y, t, d in sorted(T, key=lambda t: t[1]): s.put(t, x, y, d)
    for x, y, q, c, k in ((89, 118, 30, 'ffe090', .16), (159, 60, 30, 'ffd890', .3), (264, 40, 26, 'c8ffd0', .16), (30, 160, 26, 'fff0b0', .2)): s.glow(x, y, q, c, k)
    return s.a


FINDS = dict(
    last=("......kkkk....", ".....kPPPPk...", "....kPkPPPPk..", "..LLLPPPPPkk..", "....kkkkkkBk..", "....kWWkkBBk..", "bb..kWWkkBBkb.", ".b..kkkkkkkkb.", ".bbbbbbbbbbbb.", "..b..L..L..b..", "..b.LL.LL..b..", ".bb........bb."),
    tree=("....oooooo....", "..ooGGGGGgoo..", ".oGGWGGGGGggo.", ".oGGGGGGGGggo.", ".oGGGGGGGgggo.", "..oogGGgggoo..", "....oobboo....", "......bb.oooo.", "......bbooMMo.", "......bb.oRRo.", ".....obbo.oo.."),
    folder=(".oooooo.......", "oGGGGGGoooooo.", "oGWWWWWWWWWGGo", "oGWkkkkWWWWWGo", "oGWWWWWWRRWWGo", "oGWkkkkkRRWWGo", "oggggggggggggo", "ogGGGGGGGGGGgo", "ogGGGMMMMGGGgo", "ogGGGGGGGGGGgo", ".oooooooooooo."))
