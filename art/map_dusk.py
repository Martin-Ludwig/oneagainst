"""The map of Long Dusk, painted by art/map.py. A narrow strip where it is always evening:
the desert glows on the left, the ice lies on the right, and the wind blows from there."""
import numpy as np
import map as green
from map import LAND, W, MATS, Map, block, canvas, curve, done, house, rgb, rock, roof
from clock import disc, drum
from raster import Canvas, crag, hexc, rot, slab
from scene import noise

R = lambda *c: [hexc(x) for x in c]
MATS |= {'pillow': (R('8c7ca8', 'c0b0d0', 'e8dcec', 'fff8f8', 'ffffff'), .1), 'plum': (R('381c50', '5c3474', '88509c', 'b880c0', 'e4b8e0'), .1),
         'rose': (R('6c2c50', 'a04870', 'd07890', 'f0a8a8', 'ffd8c8'), .1), 'dusk': (R('2c2050', '483470', '6c4c94', '9870b8', 'c8a0dc'), .1),
         'glass': (R('4888a8', '78c0d0', 'b0ecec', 'e8ffff', 'ffffff'), .8), 'ice': (R('4870a8', '78a8d0', 'a8d4ec', 'd8f4ff', 'ffffff'), .5),
         'sand': (R('6c2c30', 'a44c34', 'd8783c', 'f4a850', 'ffdc90'), .1), 'velvet': (R('280c28', '501838', '882c4c', 'b84c60', 'e08888'), .1)}
PLACES = dict(harbour=(42, 165), eventide=(102, 153), shadow=(181, 107), fair=(85, 75), opera=(223, 64), hush=(262, 98))
WAY = ['harbour', 'eventide', (141, 131), 'shadow', (150, 82), 'fair', (130, 48), (176, 46), 'opera', (250, 78), 'hush']            # duskSpots in core/content.go
WHEEL = (100, 84); AXLE = (WHEEL[0], WHEEL[1] - 21)                             # its foot and its middle


def way(): return curve([PLACES.get(q, q) if isinstance(q, str) else q for q in WAY])


def wheel(turn):
    """The big wheel of the fair, a sixth of a turn looks like the next."""
    c = Canvas(28, 28, 14, 14, yaw=10, pitch=6); a = np.radians(turn * 60 / 90)
    ring = [(11 * np.cos(t), 11 * np.sin(t), 0) for t in np.linspace(0, 2 * np.pi, 25)]; c.tube(ring, [.7], 'rose')
    for i in range(6):
        q = a + i * np.pi / 3; d = np.array([np.cos(q), np.sin(q), 0]); c.tube([(0, 0, 0), d * 11], [.45], 'brass'); c.blob(d * 11 - (0, 1.2, 0), 1.7, ('lamp', 'glass', 'pink')[i % 3])
    c.blob((0, 0, 1), 1.6, 'brass'); return c.finish(MATS, front=1)[0]


def legs():
    c = canvas(24, 34, 10)
    for s in (-1, 1): c.tube([(s * 6, 0, 0), (0, 21, 0)], [1], 'dusk')
    c.hull((0, .8, 0), slab(8, .8, 3), 'plum'); return done(c)


def tent(s=1., a='rose', b='pillow'):
    """A round tent in two colors with a small flag."""
    c = canvas(34, 40, 20); c.hull((0, 3 * s, 0), drum(3 * s, 7 * s, 12), a)
    for i in range(8):
        p, q = i * np.pi / 4, (i + 1) * np.pi / 4; at = lambda t, r, y: (r * np.cos(t) * s, y * s, r * np.sin(t) * s)
        c.poly([at(p, 8.6, 6), at(q, 8.6, 6), at((p + q) / 2, .3, 15)], (a, b)[i % 2], normal=(np.cos((p + q) / 2) * .8, .6, np.sin((p + q) / 2) * .8), new=i == 0)
    c.tube([(0, 15 * s, 0), (0, 19 * s, 0)], [.4], 'bark'); c.poly([(0, 19 * s, 0), (0, 16.6 * s, 0), (-4 * s, 17.8 * s, 0)], 'lamp', normal=(0, .2, 1)); c.hull((0, 2.4 * s, 7 * s), slab(1.6, 2.4, .5, .8), 'lamp'); return done(c)


def mirror():
    """One of the halls of the fair, all of glass."""
    c = canvas(30, 34, -20); c.hull((0, 6, 0), slab(6, 6, 4), 'glass'); roof(c, 0, 12, 0, 6.6, 5, 5, 'rose'); c.hull((0, 3, 4), slab(1.4, 3, .4), 'plum'); return done(c)


def soft(yaw=24, w=6, wall='dusk', top='pillow'):
    """A house with a pillow for a roof."""
    c = canvas(34, 32, yaw); c.hull((0, 3.6, 0), slab(w, 3.6, 4.6), wall); c.blob((0, 9, 0), (w + 2.6, 3.4, 6.6), top)
    for x in (-1, 1): c.blob((x * (w + 1.8), 9.6, 4.4), 1.4, top, new=False)
    c.hull((-2, 2.2, 4.6), slab(1.2, 2.2, .4), 'plum'); c.hull((2.4, 4, 4.6), slab(1, 1, .4), 'lamp'); return done(c)


def belfry():
    """The gate of the harbour with its bell."""
    c = canvas(30, 50, 20)
    for x in (-5, 5): c.hull((x, 11, 0), slab(1.4, 11, 1.8), 'dusk')
    c.hull((0, 22.6, 0), slab(7.4, 1.2, 2.6), 'plum'); roof(c, 0, 23.8, 0, 7, 3.4, 4.6, 'pillow'); c.blob((0, 16, 0), (3, 3.2, 3), 'brass'); c.hull((0, 13.4, 0), drum(.9, 3.9, 12), 'brass'); return done(c)


def pier(w=11):
    c = canvas(40, 22, 28)
    for x in (-w + 2, 0, w - 2): c.tube([(x, -3, 4), (x, 3, 4)], [.8], 'bark')
    c.hull((0, 2.4, 0), slab(w, .7, 4), 'bark'); return done(c)


def chimneys(seed, h):
    """A high house of the roofs: steep, with chimneys and a lamp."""
    r = np.random.default_rng(seed); w = 5 + seed % 3; c = canvas(36, h * 2 + 34, 24 if seed % 2 else -22); c.hull((0, h, 0), slab(w, h, 5), 'dusk'); roof(c, 0, 2 * h, 0, w + 1.2, 6.2, 8, ('plum', 'slate', 'rose')[seed % 3])
    for x in (-w * .55, w * .6)[:1 + seed % 2]: c.hull((x, 2 * h + 8, -1.6), slab(1.1, 4, 1.2), 'brick'); c.hull((x, 2 * h + 12.2, -1.6), slab(1.6, .5, 1.7), 'iron')
    for y in np.arange(3, 2 * h - 1, 4.4):
        for x in np.arange(-w + 2.2, w - 1, 3.6):
            if r.random() < .5: c.hull((x, y, 5), slab(.9, 1.1, .3), 'lamp')
    return done(c)


def opera():
    """A house with a dome, columns and a curtain for a door."""
    c = canvas(64, 64, 20); c.hull((0, 1.2, 0), slab(17, 1.2, 11), 'stone'); c.hull((0, 9, -1), slab(14, 7, 8), 'dusk'); c.hull((0, 17, -1), slab(15.4, 1.2, 9.4), 'stone')
    for x in (-12, -7, 7, 12): c.tube([(x, 2, 8.4), (x, 16, 8.4)], [1.3], 'pillow')
    c.hull((0, 7.6, 7.4), slab(4, 5.6, .4, 2), 'velvet'); c.hull((0, 20, -1), drum(2, 9.4, 16), 'pillow'); c.blob((0, 21.4, -1), (9.6, 9, 9.6), 'plum'); c.blob((0, 32, -1), 1.8, 'brass'); c.tube([(0, 32, -1), (0, 37, -1)], [.5], 'brass')
    for a in range(-60, 61, 30): n = np.radians(a); c.hull((9.6 * np.sin(n), 20.2, 9.6 * np.cos(n) - 1), slab(.8, 1, .3), 'lamp', R=rot('y', a))
    return done(c)


def bed():
    """A bed as large as a house, under a roof of its own."""
    c = canvas(44, 46, 24); c.hull((0, 3.4, 0), slab(9, 2.2, 6), 'bark'); c.blob((0, 6.4, 0), (9.4, 2.8, 6.4), 'pillow'); c.blob((2.4, 7.4, 1), (6.6, 2.6, 6), 'rose'); c.blob((-6.4, 9.2, 0), (2.4, 2.4, 4.4), 'pillow')
    for x in (-9, 9):
        for z in (-6, 6): c.tube([(x, 0, z), (x, 19, z)], [.8], 'brass')
    c.hull((0, 19.6, 0), slab(10.4, 1, 7.4), 'plum'); c.blob((0, 21.4, 0), (9.4, 3.6, 6.6), 'plum'); c.blob((0, 25.4, 0), 1.5, 'lamp')
    for i in range(6): c.blob((-9 + 3.6 * i, 18, 7.2), 1.6, 'velvet', new=False)
    return done(c)


def puff(seed, mat='plum', s=1.):
    """A tree like a cushion."""
    r = np.random.default_rng(seed); c = canvas(24, 28); c.tube([(0, 0, 0), (0, 7 * s, 0)], [1.2 * s], 'bark'); c.blob((0, 11 * s, 0), (6.4 * s, 4.8 * s, 6 * s), mat)
    for _ in range(3): a = r.uniform(0, 6.3); c.blob((4 * s * np.cos(a), (10 + r.uniform(0, 4)) * s, 3 * s * np.sin(a)), 3.4 * s, mat, new=False)
    return done(c)


def lantern():
    c = canvas(12, 26); c.tube([(0, 0, 0), (0, 11, 0)], [.7], 'iron'); c.hull((0, 12.6, 0), slab(1.5, 1.7, 1.5), 'lamp'); c.hull((0, 14.8, 0), drum(.8, 2.2, 6, .6), 'plum'); return done(c)


def crystal(seed, s=1.):
    c = canvas(30, 40); r = np.random.default_rng(seed)
    for x, h in ((0, 11), (-4.6, 7), (4.6, 6)): c.hull((x * s, h * s * .5, r.uniform(-1, 1)), drum(h * s * .5, 2.7 * s, 5, 1.2 * s), 'ice'); c.hull((x * s, h * s * 1.1, 0), drum(h * s * .13 + .4, 1.6 * s, 5, .5), 'ice')
    return done(c)


def berg(seed, s=1.):
    c = canvas(56, 54, 24)
    for x, h, r in ((0, 15, 12), (-9, 9, 9), (9, 11, 9)): c.hull((x * s, h * s, 0), drum(h * s, r * s, 5 + seed % 3, .8), 'ice')
    return done(c)


def paint(open_way=False):
    yy, xx = np.mgrid[0:LAND, 0:W].astype(float); s = Map(); n, fine = noise(LAND, W, 60, 4, 13), noise(LAND, W, 7, 2, 18); path = way(); dp = np.min(np.hypot(xx[..., None] - path[::4, 0], yy[..., None] - path[::4, 1]), -1)
    pick = lambda pal, v: np.array([hexc(c) for c in pal], float)[np.clip(v.astype(int), 0, len(pal) - 1)] / 255
    land = 1.05 - np.maximum(np.abs((yy - 88) / 108) ** 3, 0) + (n - .5) * .9 - np.exp(-(((xx - 30) / 62) ** 2 + ((yy - 200) / 26) ** 2)) * 1.5 - np.exp(-(((xx - 190) / 70) ** 2 + ((yy - 196) / 34) ** 2)) * 1.3
    land = np.maximum(land, .80 - dp / 40); sea = land < .12
    s.a = pick(('d890a0', 'a86898', '6c4c8c', '443874'), np.clip((.12 - land) * 1.7, 0, 1) * 4 + fine * .9 - .45)     # the evening lies on the water
    tone = n * 3 + fine * 2.4 - 1; edge = (noise(LAND, W, 40, 3, 31) - .5) * 60
    hot, cold = xx + edge < 46 - 12 * (yy > 130), xx + edge * .8 > 268
    near = lambda x, y, r: np.exp(-((xx + edge * .5 - x) ** 2 + ((yy + edge * .3 - y) * 1.1) ** 2) / (r * r))
    zone = np.stack([np.full((LAND, W), .32), near(188, 104, 40), near(88, 70, 38), near(226, 60, 40)]) + (fine - .5) * .2; kind = zone.argmax(0); kind[hot], kind[cold] = 4, 5
    for i, pal in enumerate((('5c4c84', '6c5890', '80689c', '9c80ac'), ('40386c', '4c407c', '58488c', '64549c'), ('8c587c', 'a46c84', 'bc8490', 'd4a0a0'), ('3c2c5c', '483468', '583c74', '684880'), ('a04838', 'c46440', 'dc8448', 'f0a860'), ('8cb0d4', 'a4c8e4', 'bcdcf0', 'd8f0fc'))):
        m = (kind == i) & ~sea; s.a[m] = pick(pal, tone)[m]
    s.a[(np.abs(np.sin((yy + 5 * np.sin(xx / 11) + 20 * n) / 4.4)) < .16) & (kind == 4) & ~sea] *= .84                  # dunes
    s.a[(np.abs(fine - .5) < .014) & (kind == 5) & ~sea] = rgb('6c98c8') / 255                                       # cracks in the ice
    s.a[(land < .19) & ~sea] = rgb('e8b8a0') / 255
    paint.water = sea; cliff = sea & np.roll(~sea, 3, 0); s.a[cliff] = rgb('5c3c64') / 255; foam = sea & ~cliff & (np.roll(~sea, 5, 0) | np.roll(~sea, 2, 1) | np.roll(~sea, -2, 1)) & (xx > 1) & (xx < W - 2) & (yy > 5) & (yy < LAND - 2); s.a[foam] = rgb('ffdcc8') / 255
    sand, town = ('ffe4b8', 'd4b8f0') if open_way else ('8c7090', '584c88')
    for r, c in ((4.8, '34244c'), (3.3, sand)):
        m = np.hypot(xx - path[:, 0][:, None, None], (yy - path[:, 1][:, None, None]) * 1.25).min(0) < r; col = np.broadcast_to(rgb(c) / 255, s.a.shape).copy(); col[kind == 1] = rgb('241c40' if r > 4 else town) / 255; s.a[m] = col[m]
    import ship
    img = ship.finish(ship.ship(ship.ORDER, turn=0, words=False)); im = green.Image.fromarray(img).resize((img.shape[1] // 5, img.shape[0] // 5), green.Image.BOX); a = np.array(im); a[..., 3] = np.where(a[..., 3] > 120, 255, 0)
    m = a[..., 3] > 0; rim = m & ~(np.roll(m, 1, 0) & np.roll(m, -1, 0) & np.roll(m, 1, 1) & np.roll(m, -1, 1)); a[rim, :3] = rgb('2c2440')
    T = [(x, y, t, .4) for x, y, t in ((30, 176, (a, 30, (176 - 14) // 5)), (66, 176, pier()), (64, 158, belfry()),
        (88, 144, soft()), (112, 142, soft(-22, 5, 'plum')), (124, 152, soft(26, 5, 'dusk', 'rose')), (82, 158, soft(-24, 5)), (120, 166, soft(20, 6, 'plum')), (*WHEEL, legs()), (70, 70, tent()), (66, 84, tent(.8, 'dusk')), (112, 70, mirror()), (92, 58, tent(.7, 'plum')), (223, 66, opera()), (264, 96, bed()))]
    for i, (x, y, h) in enumerate(((160, 100, 7), (170, 90, 9), (186, 88, 11), (202, 96, 8), (164, 118, 6), (198, 114, 7), (212, 108, 6), (178, 78, 7), (150, 110, 5), (206, 84, 6), (192, 126, 5))): T.append((x, y, chimneys(i, h), .4))
    r = np.random.default_rng(6); pts = []; things = ([puff(i) for i in range(3)] + [puff(7, 'dusk'), puff(4, 'rose', .8), lantern()], [lantern(), puff(2, 'dusk', .7)], [lantern(), tent(.45, 'rose'), puff(3, 'rose', .7)], [puff(i, 'velvet', .8) for i in range(2)] + [lantern()], [rock(i, 'sand', 1.1) for i in range(4)], [crystal(i) for i in range(3)] + [crystal(5, .7)])
    clear = dict(harbour=30, eventide=26, shadow=16, fair=17, opera=30, hush=20)
    for _ in range(9000):
        x, y = int(r.integers(5, 315)), int(r.integers(16, 192)); k = kind[y, x]
        if land[y, x] < .28 or dp[y, x] < 9 or any(dp[max(y - q, 0), x] < 8 for q in (6, 12, 18)) or any(np.hypot(x - a, (y - 4 - b) * 1.1) < clear[q] for q, (a, b) in PLACES.items()) or any(np.hypot(x - a, (y - b) * 1.4) < {4: 24, 5: 17}.get(k, 10) for a, b in pts) or any(np.hypot(x - q[0], (y - q[1]) * 1.3) < 13 for q in T if q not in pts and q[3] == .4) or any(np.hypot(x - a, y - b) < 15 for a, b in ((153, 140), (160, 74))): continue
        pts.append((x, y))
        if k == 0 and r.random() < .3:
            for _ in range(5): fx, fy = x + int(r.integers(-5, 6)), y + int(r.integers(-3, 4)); s.a[min(fy, LAND - 1), min(fx, W - 1)] = rgb(('ffe8c0', 'f0a8c8', 'c0b0ff')[int(r.integers(3))]) / 255
        else: T.append((x, y, things[k][int(r.integers(len(things[k])))], .35))
    for x, y, q in ((292, 40, 1.), (312, 66, .9), (296, 120, .8), (270, 26, .8), (310, 160, .9)): T.append((x, y, berg(int(x), q), .3))
    for x, y, t, d in sorted(T, key=lambda t: t[1]): s.put(t, x, y, d)
    warm = np.clip(1 - xx / 200, 0, 1)[..., None]; chill = np.clip((xx - 150) / 170, 0, 1)[..., None]; s.a = np.clip(s.a * (1 + warm * np.array([.12, .0, -.10]) + chill * np.array([-.14, -.04, .06])), 0, 1)
    for x, y, q, c, k in ((8, 90, 60, 'ff8030', .35), (102, 146, 26, 'ffc870', .22), (184, 100, 34, 'ffc070', .16), (90, 66, 30, 'ff90c0', .22), (223, 54, 26, 'c890ff', .20), (58, 156, 20, 'ffc870', .2), (264, 84, 26, 'd8c0ff', .22)): s.glow(x, y, q, c, k)
    return s.a


FINDS = dict(
    gondola=("....oooooo....", "...oRRRRRRo...", "..oRrRrRrRRo..", ".oooooooooooo.", "...o......o...", "...o......o...", "...oWooooWo...", "..oRRRRRRRRo..", "..oRrrrrrrRo..", "...oooooooo..."),
    pillow=("oo........oo..", "oWooooooooWo..", ".oWMMMMMMWo...", ".oMMMMMMMMo...", ".oMMWWWMMMSo..", ".oMMMMMMMSSo..", ".oMMMMMMSSSo..", ".oWMMMSSSSWo..", "oWooooooooWo..", "oo........oo.."),
    chimney=("..oooooooo....", "..oddddddo....", "..ossssssso...", "...oRrRrRo....", "...orRrRro....", "...oRrRrRo....", "...orRrRro....", "...oRrRrRoooo.", "...orRrRrokko.", "...oooooooooo."),
    jar=("...oooooooo...", "...oRRRRRRo...", "..oooooooooo..", "..oWWMMMMWWo..", "..oWMMMMMMWo..", "..oWMMkkMMWo..", "..oWMkkkkMWo..", "..oWMMkkMMWo..", "..oWWMMMMWWo..", "..oooooooooo.."))
