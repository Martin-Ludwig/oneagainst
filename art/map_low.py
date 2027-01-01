"""The map of Low Tide, painted by art/map.py. The floor of a sea that is gone: grass where the
waves were, an old shore all around, and nobody has moved the boats."""
import numpy as np
import map as green
from map import LAND, W, MATS, Map, block, canvas, curve, done, rgb, rock, tree
from clock import disc, drum
from raster import Canvas, crag, hexc, rot, slab
from scene import noise

R = lambda *c: [hexc(x) for x in c]
MATS |= {'hull': (R('24304c', '34507c', '5080a8', '88b8d0', 'd0ecf4'), .1), 'red': (R('6c1c30', 'b03440', 'e86450', 'ffa078', 'ffd8b8'), .1), 'chalk': (R('8c7c90', 'c4b4b8', 'ece0d4', 'fff8ec', 'ffffff'), .1),
         'plank': (R('3c2838', '6c4848', 'a4744c', 'd4a468', 'f4d498'), .1), 'storm': (R('241c48', '3c3468', '5c5490', '8c84b8', 'c4bce0'), .1), 'shell': (R('203c38', '34604c', '5c8c58', '94b868', 'd0dc88'), .1),
         'pool': (R('2c6c90', '4498b4', '78ccd4', 'b8f0ec', 'ffffff'), .3), 'coral': (R('7c2c48', 'c05060', 'f08878', 'ffbca0', 'ffe4cc'), .1), 'frozen': (R('4870a8', '78a8d0', 'a8d4ec', 'd8f4ff', 'ffffff'), .5)}
PLACES = dict(shore=(38, 89), drydock=(89, 100), forest=(150, 73), earth=(226, 61), frost=(280, 107), storm=(218, 145), bath=(151, 142))
WAY = ['shore', (62, 98), 'drydock', (118, 93), 'forest', (183, 56), 'earth', (264, 71), 'frost', (260, 146), 'storm', (186, 150), 'bath']      # lowSpots in core/content.go
PUMP = (60, 128); AXLE = (PUMP[0], PUMP[1] - 21)


def way(): return curve([PLACES.get(q, q) if isinstance(q, str) else q for q in WAY])


def wheel(turn):
    """A pump that the wind drives, and there is nothing left to pump."""
    c = Canvas(28, 28, 14, 14, yaw=14, pitch=6); a = np.radians(turn * 60 / 90)
    for i in range(6): q = a + i * np.pi / 3; d, n = np.array([np.cos(q), np.sin(q), 0]), np.array([-np.sin(q), np.cos(q), 0]); c.poly([d * 2, d * 11 - n * 1.4, d * 11 + n * 3, d * 2 + n * 1], ('chalk', 'red')[i % 2], normal=(.3, .4 + .2 * (i % 2), .8), new=True)
    c.blob((0, 0, 1), 2, 'brass'); return c.finish(MATS, front=1)[0]


def legs():
    c = canvas(24, 34, 10)
    for s in (-1, 1): c.tube([(s * 6, 0, 2), (0, 21, 0)], [1], 'plank')
    c.tube([(0, 0, -4), (0, 21, 0)], [1], 'plank'); c.tube([(-3.4, 9, 1), (3.4, 9, 1)], [.8], 'plank'); c.hull((8, 2, 2), slab(4, 1.6, 2.4), 'hull'); return done(c)


def boat(col='hull', s=1., yaw=24, stilts=True, mast=True):
    """A boat on stilts, somebody lives in it."""
    c = canvas(44, 46, yaw); y = 5 * s if stilts else 0
    if stilts:
        for x in (-6, 0, 6): c.tube([(x * s, 0, 2 * s), (x * s, y + 1, 1 * s)], [.8], 'plank')
    for k in range(4): w = (.5 + .17 * k); c.tube([(-10 * s, y + 1 + 1.7 * k * s, 0), (-7 * s, y + 1.6 * k * s, 4 * w * s), (5 * s, y + 1.6 * k * s, 4 * w * s), (12 * s, y + (1 + 2 * k) * s, 0)], [1.3 * s], ('red', col, col, 'chalk')[k]); c.tube([(-10 * s, y + 1 + 1.7 * k * s, 0), (-7 * s, y + 1.6 * k * s, -4 * w * s), (5 * s, y + 1.6 * k * s, -4 * w * s), (12 * s, y + (1 + 2 * k) * s, 0)], [1.3 * s], col)
    c.hull((0, y + 4.6 * s, 0), slab(8 * s, 1, 3 * s), 'plank'); c.hull((-3 * s, y + 8 * s, 0), slab(3.6 * s, 2.8 * s, 2.6 * s), 'chalk'); c.hull((-3 * s, y + 11.2 * s, 0), slab(4.4 * s, .7, 3.2 * s), 'red'); c.hull((-3 * s, y + 8 * s, 2.7 * s), slab(1.2 * s, 1.2 * s, .3), 'lamp')
    if mast: c.tube([(4 * s, y + 5 * s, 0), (4 * s, y + 18 * s, 0)], [.7], 'plank'); c.poly([(4 * s, y + 18 * s, 0), (4 * s, y + 14 * s, 0), (9 * s, y + 16 * s, 0)], 'red', normal=(0, .3, 1))
    return done(c)


def lighthouse():
    c = canvas(34, 64, 20); c.hull((0, 1.6, 0), crag(3, 8, 3, 7), 'stone')
    for i in range(4): c.hull((0, 6 + 7 * i, 0), drum(3.6, 5.6 - .6 * i, 14, 5 - .6 * i), 'chalk' if i % 2 == 0 else 'red')
    c.hull((0, 31.6, 0), drum(.7, 5, 14), 'iron'); c.hull((0, 34.4, 0), drum(2.4, 2.6, 12), 'lamp'); c.hull((0, 38, 0), drum(1.6, 3.8, 12, .8), 'red'); return done(c)


def turtle():
    """A hill with a wood on it. It has a face, but who looks at hills."""
    c = canvas(80, 60, 18); c.blob((0, 3, 0), (19, 13, 13), 'shell')
    for i in range(6): a = i * 1.05; c.blob((11 * np.cos(a), 9.6, 8 * np.sin(a)), (5.4, 3.4, 4.4), 'leaf', new=True)
    c.blob((0, 13.6, 0), (6.4, 3.4, 5), 'leaf'); c.blob((22, 4, 5), (6, 5, 5), 'shell'); c.dot((26, 5.4, 9), 2, 1, hexc('20302c'))
    for x, z in ((-13, 10), (12, 11)): c.blob((x, 1, z), (5.4, 2.6, 3.4), 'shell')
    c.tube([(-3, 15, 1), (-3, 21, 1)], [.8], 'bark'); c.blob((-3, 22.6, 1), 3.6, 'leaf'); c.tube([(4, 15, -1), (4, 19, -1)], [.7], 'bark'); c.blob((4, 20, -1), 3, 'leaf'); return done(c)


def basin(seed, s=1., depth=4):
    """A harbour like an empty swimming bath."""
    c = canvas(48, 36, 26 if seed % 2 else -24); w, d = 9 * s, 6 * s; c.hull((0, 1.4, 0), slab(w + 2, 1.4, d + 2), 'chalk'); c.hull((0, 3, 0), slab(w, .4, d), 'hull'); c.hull((0, 3.4, 0), slab(w - 2, .3, d - 1.6), 'pool')
    for x in (-w - .6, w + .6): c.tube([(x, 2, 0), (x, 6, 0)], [.8], 'red')
    return done(c)


def crane(s=1.):
    c = canvas(56, 58, 24)
    for x in (-3, 3): c.tube([(x * s, 0, 2), (x * .5 * s, 22 * s, 0)], [1], 'red')
    for i in range(3): c.tube([(-2.6 * s, (4 + 6 * i) * s, 1.4), (2.4 * s, (9 + 6 * i) * s, 1)], [.6], 'red')
    c.hull((0, 24 * s, 0), slab(3 * s, 2.2 * s, 2.6 * s), 'chalk'); c.tube([(-8 * s, 26 * s, 0), (19 * s, 32 * s, 0)], [1.1], 'red'); c.tube([(17 * s, 31 * s, 0), (17 * s, 17 * s, 0)], [.5], 'iron'); c.hull((17 * s, 15 * s, 0), slab(2.6 * s, 2 * s, 2.4 * s), 'stone'); return done(c)


def frozen():
    """A ship that the ice has kept."""
    im, ox, oy = boat('frozen', 1.3, -20, False, False); c = canvas(60, 74, -20)
    for k in range(4): w = .5 + .17 * k; c.tube([(-14, 1 + 2.2 * k, 0), (-9, 2 * k, 5 * w), (7, 2 * k, 5 * w), (16, 1 + 2.8 * k, 0)], [1.7], 'hull' if k < 3 else 'frozen')
    for x, h in ((-5, 26), (5, 31)): c.tube([(x, 5, 0), (x, h, 0)], [1], 'plank'); c.tube([(x, h - 5, -7), (x, h - 5, 7)], [.8], 'plank'); c.poly([(x, h - 5, -6), (x, h - 5, 6), (x + 2, h - 15, 5), (x + 2, h - 15, -5)], 'frozen', normal=(.6, .3, .6))
    for i in range(5): c.blob((-14 + 7 * i, .6, 5), (4.4, 2, 3), 'enamel')
    return done(c)


def cloud(seed, s=1., mat='storm'):
    r = np.random.default_rng(seed); c = canvas(64, 48, 10)
    for i in range(9): c.blob((r.uniform(-16, 16) * s, (5 + r.uniform(0, 7)) * s, r.uniform(-6, 6) * s), r.uniform(4.6, 7.4) * s, mat, new=i < 5)
    return done(c)


def mast(h=30, sail=True):
    """What looks out of the cloud: the masts of an old fleet."""
    c = canvas(36, h + 26, 30); c.tube([(0, 0, 0), (0, h, 0)], [1.3, .9], 'plank'); c.hull((0, h - 2, 0), drum(1.4, 2.4, 10, 3), 'plank')
    for y, w in ((h * .78, 6), (h * .5, 8)):
        c.tube([(0, y, -w), (0, y, w)], [.8], 'plank')
        if sail: c.poly([(0, y, -w + 1), (0, y, w - 1), (3, y - h * .22, w - 2), (3, y - h * .22, -w + 2)], 'chalk' if y > h * .6 else 'red', normal=(.7, .3, .5))
    return done(c)


def bolt():
    c = canvas(20, 34, 0); p = [(3, 26, 0), (-1, 17, 0), (3, 16, 0), (-3, 4, 0)]; c.tube(p, [1.6, 1.2, 1.2, .5], 'fire'); return done(c)


def tub():
    """In the deepest place of all: a bath, and all that is left of a sea."""
    c = canvas(60, 48, 24)
    for x in (-8, 8):
        for z in (-3, 5): c.blob((x, 1.4, z), 1.7, 'brass')
    c.hull((0, 6, 0), drum(4.4, 9, 16, 12.4), 'chalk'); c.hull((0, 10.6, 0), drum(.9, 13.2, 16), 'enamel'); c.hull((0, 11.4, 0), drum(.5, 11.6, 16), 'pool')
    for x, z, r in ((-6, 2, 3.2), (-2, 5, 2.4), (5, 4, 2.8), (3, -4, 2.4)): c.blob((x, 12.6, z), r, 'enamel')
    c.tube([(-13, 6, 0), (-15, 17, 0), (-9, 18, 0)], [1], 'brass'); return done(c)


def weed(seed):
    r = np.random.default_rng(seed); c = canvas(16, 24)
    for i in range(4): x = r.uniform(-3, 3); c.tube([(x, 0, 0), (x + r.uniform(-3, 3), 6, 0), (x + r.uniform(-4, 4), r.uniform(8, 13), 0)], [1.2, .5], 'leaf' if i % 2 else 'deep')
    return done(c)


def coral(seed):
    r = np.random.default_rng(seed); c = canvas(18, 22)
    for i in range(4): x, h = -4 + 2.7 * i, r.uniform(5, 10); c.tube([(x * .4, 0, 0), (x, h, 0)], [1.5, 1.1], 'coral' if seed % 2 else 'chalk'); c.blob((x, h, 0), 1.5, 'coral' if seed % 2 else 'chalk', new=False)
    return done(c)


def anchor():
    c = canvas(20, 26, 10); c.tube([(0, 1, 0), (0, 12, 0)], [1], 'iron'); c.tube([(-5, 5, 0), (-3, 1, 0), (3, 1, 0), (5, 5, 0)], [1.1], 'iron'); c.tube([(-3, 10, 0), (3, 10, 0)], [.8], 'iron'); c.blob((0, 13.4, 0), 1.6, 'iron'); return done(c)


def floe(seed): c = canvas(24, 26); c.hull((0, 4, 0), drum(4, 4.4, 5, 1.4), 'frozen'); c.hull((5, 2.4, 2), drum(2.4, 2.8, 5, .8), 'frozen'); return done(c)


def stones(seed): c = canvas(20, 16); [c.hull((x, r * .8, 0), crag(seed + i, r, r * .8, r), 'stone' if i % 2 else 'chalk') for i, (x, r) in enumerate(((-4, 3), (1, 2.4), (5, 1.7)))]; return done(c)


SHELF = (74, 166)                                  # where the rowing boat lies, and below it The Quiet Shelf


def dinghy():
    """A rowing boat with a lantern at its bow, tied to nothing."""
    c = canvas(34, 34, 22)
    for k in range(3):
        for z in (-1, 1): w = .55 + .2 * k; c.tube([(-10, 1.6 + 1.9 * k, 0), (-6, .6 + 1.8 * k, 4.4 * w * z), (5, .6 + 1.8 * k, 4.4 * w * z), (11, 1.8 + 2.2 * k, 0)], [1.3], ('plank', 'plank', 'hull')[k], new=k == 2)
    c.hull((-2, 4, 0), slab(1.4, .5, 3.8), 'chalk'); c.tube([(10, 5, 0), (10.6, 15, 0), (7.6, 16, 0)], [.7], 'plank'); c.blob((7.4, 12.6, 0), (1.9, 2.5, 1.9), 'lamp'); return done(c)


def paint(open_way=False, shelf=False):
    yy, xx = np.mgrid[0:LAND, 0:W].astype(float); s = Map(); n, fine = noise(LAND, W, 60, 4, 23), noise(LAND, W, 7, 2, 28); path = way(); dp = np.min(np.hypot(xx[..., None] - path[::4, 0], yy[..., None] - path[::4, 1]), -1)
    pick = lambda pal, v: np.array([hexc(c) for c in pal], float)[np.clip(v.astype(int), 0, len(pal) - 1)] / 255
    # the floor lies in the middle, the old shore rises around it in two steps
    deep = 1.16 - np.abs((xx - 158) / 168) ** 3.2 - np.abs((yy - 104) / 92) ** 3.4 + (n - .5) * .9 + (fine - .5) * .08; deep = np.maximum(deep, .5 - dp / 60); tone = n * 3 + fine * 2.4 - 1
    s.a = pick(('4c8058', '60985c', '80b064', 'a8c474'), tone); top = deep < .02                                             # meadows above the old waterline
    step = (deep >= .02) & (deep < .20); s.a[step] = pick(('c89c7c', 'dcb48c', 'f0d0a0', 'fce4b8'), tone)[step]                # the beach that nobody needs
    floor = deep >= .20; edge = (noise(LAND, W, 40, 3, 31) - .5) * 44; near = lambda x, y, r: np.exp(-((xx + edge * .5 - x) ** 2 + ((yy + edge * .3 - y) * 1.15) ** 2) / (r * r))
    zone = np.stack([np.full((LAND, W), .34), near(148, 58, 44), near(230, 52, 46), near(292, 100, 42), near(216, 150, 42), near(150, 146, 34)]) + (fine - .5) * .2
    for i in range(1, 6): zone[i] += (noise(LAND, W, 26, 2, 60 + i) - .5) * .42                                              # or two of them would meet in a straight line
    kind = zone.argmax(0)
    for i, pal in enumerate((('6c9c7c', '84b084', '9cc08c', 'bcd09c'), ('24584c', '306c50', '408054', '589460'), ('b8907c', 'cca48c', 'e0bc9c', 'f0d0b0'), ('80a8d0', '9cc4e4', 'b8dcf0', 'd8f4fc'), ('48407c', '584c8c', '685c9c', '7c70b0'), ('b0987c', 'c8b08c', 'dcc89c', 'ecdcb0'))): m = (kind == i) & floor; s.a[m] = pick(pal, tone)[m]
    s.a[(np.abs(np.sin((yy + 4 * np.sin(xx / 9) + 26 * n) / 3.6)) < .15) & np.isin(kind, (0, 5)) & floor] *= .88              # ripples that the waves left
    s.a[(np.abs(fine - .5) < .014) & (kind == 3) & floor] = rgb('6c98c8') / 255
    for m, col in ((top, '7c5c58'), (top | step, 'a88870')):                                                                   # the edge of each step, higher where one looks at it
        e = ~m & (np.roll(m, 1, 0) | np.roll(m, 2, 0) | np.roll(m, 3, 0)); e[:4] = False; s.a[e] = rgb(col) / 255; q = m & (np.roll(~m, 1, 0) | np.roll(~m, -1, 0) | np.roll(~m, 1, 1) | np.roll(~m, -1, 1)); s.a[q] = np.minimum(s.a[q] * 1.22 + .04, 1)
    pool = np.hypot((xx - 151) / 21, (yy - 141) / 9) + (fine - .5) * .3 < 1; s.a[pool] = rgb('70bcd4') / 255; rim = pool & np.roll(~pool, 1, 0); s.a[rim] = rgb('c8f4f4') / 255
    if shelf:                                                                                                                 # where the sea has come back, and a way down to it
        q = np.hypot((xx - SHELF[0]) / 32, (yy - SHELF[1]) / 15) + (n - .5) * .8 + (fine - .5) * .16; s.a[q < 1.16] = rgb('e4c898') / 255; s.a[q < 1.02] = rgb('e8fcf8') / 255
        for a, c in ((.97, '78ccd4'), (.80, '4ca4c4'), (.58, '3478ac'), (.36, '245490')): s.a[q < a] = rgb(c) / 255
        s.a[(q < .9) & (np.sin(yy * 1.6 + 2.2 * np.sin(xx / 7)) > .93) & (np.sin(xx / 4.4 + yy) > .1)] = rgb('b8ecf0') / 255; lane = curve([(46, 104), (40, 122), (44, 138), (56, 154)])
        for r_, c in ((4.2, '8c7058'), (2.8, 'fff0c4')): s.a[(np.hypot(xx - lane[:, 0][:, None, None], (yy - lane[:, 1][:, None, None]) * 1.25).min(0) < r_) & (q > 1.02)] = rgb(c) / 255
    paint.water = pool | (q < 1.02) if shelf else pool
    sand, dull = ('fff0c4', 'e4d4f4') if open_way else ('c0ac8c', '5c547c')
    for r, c in ((5.2, '8c7058'), (3.7, sand)):
        m = np.hypot(xx - path[:, 0][:, None, None], (yy - path[:, 1][:, None, None]) * 1.25).min(0) < r; col = np.broadcast_to(rgb(c) / 255, s.a.shape).copy(); col[kind == 4] = rgb('241c40' if r > 4 else dull) / 255; s.a[m] = col[m]
    import ship
    img = ship.finish(ship.ship(ship.ORDER, turn=0, words=False)); im = green.Image.fromarray(img).resize((img.shape[1] // 5, img.shape[0] // 5), green.Image.BOX); a = np.array(im); a[..., 3] = np.where(a[..., 3] > 120, 255, 0)
    m = a[..., 3] > 0; rim = m & ~(np.roll(m, 1, 0) & np.roll(m, -1, 0) & np.roll(m, 1, 1) & np.roll(m, -1, 1)); a[rim, :3] = rgb('2c2440')
    T = [(x, y, t, .4) for x, y, t in ((28, 102, (a, 30, (176 - 14) // 5)), (16, 62, lighthouse()), (74, 92, boat()), (102, 88, boat('storm', .9, -24)), (110, 106, boat('hull', .8, 26, True, False)), (82, 116, boat('coral', .9, -20)), (*PUMP, legs()), (72, 56, turtle()),
        (226, 46, basin(1)), (250, 54, basin(2, .9)), (204, 48, basin(3, .8)), (246, 34, basin(4, .7)), (262, 40, crane(.9)), (204, 34, crane(.7)), (296, 92, frozen()), (264, 98, boat('frozen', .8, 20, False)), (151, 136, tub()))]
    for i, (x, y, h) in enumerate(((204, 136, 26), (232, 132, 32), (218, 126, 36), (246, 150, 22), (192, 148, 20))): T += [(x, y, mast(h, i != 3), 0)]
    for i, (x, y, q) in enumerate(((206, 138, .8), (234, 136, .8), (220, 130, .9), (246, 154, .7), (190, 152, .6), (238, 168, .9), (212, 170, .8))): T.append((x, y, cloud(i, q), .3))
    if shelf: T += [(SHELF[0] + 2, SHELF[1] + 2, dinghy(), .1)] + [(x, y, weed(i), .3) for i, (x, y) in enumerate(((45, 176), (103, 160), (98, 178)))]
    r = np.random.default_rng(7); pts = []; things = ([weed(i) for i in range(3)] + [coral(1), coral(2), stones(3)], [tree(i, 'deep', .9) for i in range(3)] + [tree(5, 'leaf', .8), anchor()], [stones(i) for i in range(3)] + [basin(7, .45)], [floe(i) for i in range(2)] + [tree(8, 'enamel', .7)], [cloud(i + 9, .4) for i in range(2)], [stones(2), coral(4), weed(4)])
    groups = noise(LAND, W, 46, 2, 40); clear = dict(shore=20, drydock=24, forest=13, earth=20, frost=16, storm=17, bath=24)
    for _ in range(9000):
        x, y = int(r.integers(5, 315)), int(r.integers(14, 192)); k = kind[y, x]
        if .0 < deep[y, x] < .26 or dp[y, x] < 9 or any(dp[max(y - q, 0), x] < 8 for q in (6, 12, 18)) or any(np.hypot(x - a, (y - 4 - b) * 1.1) < clear[q] for q, (a, b) in PLACES.items()) or any(np.hypot(x - a, (y - b) * 1.4) < {1: 9, 4: 20, 0: 12}.get(k, 16) for a, b in pts) or k == 0 and deep[y, x] >= .02 and groups[y, x] < .60 or any(np.hypot(x - q[0], (y - q[1]) * 1.3) < 14 for q in T if q not in pts and q[3] == .4) or any(np.hypot(x - a, y - b) < 15 for a, b in ((127, 104), (182, 50), (270, 64), (266, 152))): continue
        pts.append((x, y)); T.append((x, y, tree(int(r.integers(9)), 'leaf', .8) if deep[y, x] < .02 else things[k][int(r.integers(len(things[k])))], .35))
    for x, y in ((226, 142), (196, 128)): T.append((x + 14, y - 14, bolt(), 0))
    if shelf: T = [t for t in T if np.hypot((t[0] - SHELF[0]) / 40, (t[1] - SHELF[1]) / 20) > 1 or t[3] in (.1, .3)]            # what used to grow there has moved
    for x, y, t, d in sorted(T, key=lambda t: t[1]): s.put(t, x, y, d)
    warm = np.clip(1 - xx / 240, 0, 1)[..., None]; chill = np.clip((xx - 170) / 150, 0, 1)[..., None]; s.a = np.clip(s.a * (.96 + warm * np.array([.10, .02, -.08]) + chill * np.array([-.10, -.02, .06])), 0, 1)
    for x, y, q, c, k in ((16, 28, 40, 'fff0a0', .4), (90, 88, 34, 'ffc870', .2), (151, 128, 26, 'd0f8ff', .24), (222, 130, 34, 'b0a0ff', .2), (290, 84, 30, 'a0ffe8', .14)): s.glow(x, y, q, c, k)
    return s.a


FINDS = dict(
    board=("..oooooooooo..", ".obbbbbbbbbbo.", ".obWWbMMbWWbo.", ".obWWbMMbWWbo.", ".obMMWWbMMbbo.", ".obMMWWbMMRbo.", ".obbbbbbbbbbo.", "..oooooooooo..", "...obo..obo...", "...ooo..ooo..."),
    basin=("..............", ".oooooooooooo.", "oMMMMMMMMMMMMo", "oMTTTTTTTTTTMo", "oMTttttttttTMo", "oMTttWttRttTMo", "oMTttttttttTMo", "oMMMMMMMMMMMMo", "oSSSSSSSSSSSSo", ".oooooooooooo."),
    corner=("...oooooooo...", ".ooWWWWWWWWoo.", "oWWTTTTTTTTWWo", "oWTTTTYYTTTTWo", "oWTTTYYYYTTTWo", "oWTTTYkkYTTTWo", "oWTTTYYYYTTTWo", "oWWTTTTTTTTWWo", ".ooWWWWWWWWoo.", "...oooooooo..."),
    bottles=("oooooooooooooo", "..b....b....b.", "..oo...oo...oo", ".okko.okko.ok.", ".oTTo.oGGo.oT.", "oTMMToGMMGooTM", "oTMMToGMMGooTM", "oTTTToGGGGooTT", "oTTTToGGGGooTT", ".oooo.oooo.ooo"),
    dryring=("..............", "...oooooooo...", ".ooSSSSSSSSoo.", "oSSoooooooSSSo", "oSoPPPPPPPPoSo", "oSoPPbbPPPPoSo", "oSSoooooooSSSo", ".ooSSSSSSSSoo.", "...oooooooo..."),
    seagrass=("..g.......g...", "..g..o.g..gg..", ".gg.oRogg.g...", ".g.oRRo.g.gg..", ".ggooRo.gg.g..", "..go.oo..g.g..", ".gg.gg..gg.gg.", "..ggggggggg...", ".oooooooooooo."))
