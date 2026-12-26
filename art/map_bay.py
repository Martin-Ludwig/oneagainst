"""The map of Marrow Bay, painted by art/map.py: a coast that nobody has painted yet, and a town that made its own colour.

paint(open_way, painter, bearer, end, step): the first is the road as one may walk it, the next two say who has been beaten. step: how far the line on the lighthouse has come, 0 to 3. end: None, 'morning' or
'evening', after the last fight. Until then the sky and the sea are paper; the only blue comes out of the cracks of the crate."""
import numpy as np
import map as green
from bay import BAY
from clock import drum
from map import LAND, MATS, W, Map, canvas, curve, done, rgb, roof
from raster import Canvas, crag, slab
from scene import noise

MATS |= {'bay ' + k: v for k, v in BAY.items() if k != 'lit'} | {'glowing': BAY['lit'], 'crackle': BAY['blue']}
PLACES = dict(ship=(44, 158), steps=(150, 122), beach=(96, 72), town=(248, 84), skies=(178, 166))
STOPS = dict(line=(66, 84), shop=(206, 98), towel=(136, 158))      # where one can look
ROADS = dict(steps=[(52, 152), (84, 142), (116, 136), (150, 122)], beach=[(150, 122), (134, 104), (118, 86), (96, 72)], town=[(150, 122), (184, 112), (216, 106), (248, 84)], skies=[(150, 122), (164, 136), (172, 150), (178, 166)])
WAY = ['ship', 'steps', 'beach', 'town', 'skies']
SHORE = [(0, 96), (34, 98), (70, 92), (104, 58), (128, 50), (164, 58), (196, 48), (232, 40), (276, 36), (320, 30)]
SOUTH = [(0, 178), (60, 186), (110, 172), (146, 160), (178, 174), (214, 164), (256, 170), (320, 156)]


def casita(w, h, wall, top, seed):
    """A narrow house with a warm window or two. They keep their Almost at every hour: the town has given back the sky, not the walls."""
    c = canvas(26, 34, 24); c.hull((0, h, 0), slab(w, h, 3.8), wall); roof(c, 0, 2 * h, 0, w + .8, 4.6, 4.4, top); r = np.random.default_rng(seed)
    for y in np.arange(2.4, 2 * h - 1, 4.2):
        for x in (-w * .45, w * .5): c.hull((x, y + .6, 3.9), slab(.8, 1.1, .4), 'glowing' if r.random() < .7 else 'bay ink')
    c.hull((w * .4, 2 * h + 3.4, -1), slab(.8, 2, .8), 'bay timber'); return done(c)


def lighthouse(step, end):
    """White as paper, and from below somebody paints it every day."""
    c = canvas(34, 62, 10); A = np.arange(14) * .449; tall = 34.; part = lambda y0, y1, m, r=0.: c.hull((0, (y0 + y1) / 2, 0), [((0, 1, 0), (y1 - y0) / 2), ((0, -1, 0), (y1 - y0) / 2)] + [((np.cos(a), .06, np.sin(a)), 6.4 + r - (y0 + y1) * .034) for a in A], m); up = 9 + 7.5 * step
    part(0, tall, 'bay paper'); part(0, up, 'bay almost', .5); c.hull((0, tall + .7, 0), drum(.7, 5.4, 14), 'bay ink'); c.hull((0, tall + 3.6, 0), drum(2.6, 2.7, 10), 'glowing'); c.hull((0, tall + 7.4, 0), drum(1.8, 3.8, 12, .6), 'bay paper' if end != 'evening' else 'bay almost'); c.hull((0, 2.6, 6), slab(1.5, 2.6, .5), 'bay timber'); [c.hull((0, y, 6.4 - y * .06), slab(.7, 1.1, .4), 'bay ink') for y in (14, 24)]
    for k in (-1, 1): c.tube([(8 + k, 0, 6), (4.2 + k, up + 3, 4)], [.5], 'bay timber')
    c.hull((10, 1.4, 6), drum(1.4, 1.6, 8), 'bay tin'); return done(c)


def hut(mat):
    c = canvas(20, 22, -22); c.hull((0, 4.4, 0), slab(3.8, 3.6, 3.4), 'bay paper'); c.hull((0, 2.6, 0), slab(3.9, 2, 3.5), mat); roof(c, 0, 8, 0, 4.6, 4.4, 3.4, mat); c.hull((0, 3.6, 3.6), slab(1.2, 2.6, .3), 'bay timber'); return done(c)


def boat():
    c = canvas(28, 24, 20); [c.tube([(-9, 4.5, 0), (-5, 1.2, z), (5, 1.2, z), (9, 4.5, 0)], [1.3], 'bay paper', new=z == 0) for z in (-2.6, 0, 2.6)]; c.tube([(0, 2, 0), (0, 15, 0)], [.6], 'bay timber'); c.poly([(1, 14, 0), (1, 5, 0), (7, 5, 0)], 'bay paper', normal=(.2, .3, 1)); return done(c)


def crate(open_):
    """It stands on the steps during the whole act, shut, and there is light in its cracks."""
    c = canvas(34, 34, -20); s = 7.4
    for i in range(4): c.hull((0, 1.7 + 3.7 * i, 0), slab(s, 1.2, s * .8), 'bay timber')
    if not open_: c.hull((0, 7, 0), slab(s - .5, 6.8, s * .8 - .4), 'crackle')
    [c.hull((x * s, 7, s * .8), slab(.9, 7.4, .5), 'bay rope') for x in (-.88, .88)]
    if not open_: c.hull((0, 15.2, 0), slab(s + .6, .8, s * .8 + .6), 'bay timber')
    else: c.hull((s + 3, 4.4, 2), slab(.8, 6, s * .8), 'bay timber', R=np.array([[.86, -.5, 0], [.5, .86, 0], [0, 0, 1.]]))
    return done(c)


def flag(up):
    c = canvas(36, 60, 0); c.hull((0, 1.2, 0), drum(1.2, 3.4, 10), 'bay deep'); c.tube([(0, 0, 0), (0, 44, 0)], [.9], 'bay timber'); y = 42 if up else 13
    for i in range(12): c.poly([(1 + i * 1.6, y - .8 * np.sin(i * .7) - (0 if up else i * .5), 0), (2.6 + i * 1.6, y - .8 * np.sin(i * .7 + .7) - (0 if up else i * .5 + .5), 0), (2.6 + i * 1.6, y - 12 - .8 * np.sin(i * .7 + .7) - (0 if up else i * .1), 0), (1 + i * 1.6, y - 12 - .8 * np.sin(i * .7) - (0 if up else i * .1), 0)], 'bay pale', normal=(.5 * np.cos(i * .7), .3, .8), new=i == 0)
    return done(c)


def rack():
    c = canvas(22, 20, 18); c.hull((0, 5, -1.4), slab(6, 5, .6), 'bay timber'); [c.hull((x, 1.6 + 4 * j, 0), drum(1.3, 1.1, 8), ('bay wet', 'bay almost', 'bay pale')[(j + int(x)) % 3]) for j in range(2) for x in (-4, -1.4, 1.2, 3.8)]; return done(c)


def towel():
    c = canvas(22, 14, 30); [c.hull((x, .4, 0), slab(1.1, .4, 3.2), 'bay paper' if i % 2 else 'bay wet') for i, x in enumerate(np.arange(-5, 6, 2.2))]; return done(c)


def bush(i, mat): c = canvas(18, 18); r = np.random.default_rng(i); [c.blob((r.uniform(-3, 3), 3 + r.uniform(0, 3), r.uniform(-2, 2)), r.uniform(2.6, 4), mat, new=k == 0) for k in range(4)]; return done(c)
def tufts(s, pts):
    """Grass in the sand is three strokes of the pen, and now and then there is a shell."""
    for i, (x, y) in enumerate(pts):
        if i % 4: [s.a.__setitem__((slice(y - h, y), x + d), s.a[y - h:y, x + d] * .35 + rgb('6c6068') / 255 * .65) for d, h in ((-2, 2), (0, 4), (2, 3))]; s.a[y - 3, x - 3] = s.a[y - 4, x + 3] = rgb('9c9090') / 255
        else: s.a[y - 1:y + 1, x - 1:x + 2] = rgb('a88c98') / 255; s.a[y - 1, x:x + 2] = rgb('fffcf4') / 255


def shine(a, x, y):
    """Blue light on white paper has to be laid over it, adding it would only make the paper whiter."""
    yy, xx = np.mgrid[0:LAND, 0:W]; d = np.hypot(xx - x, (yy - y) * 1.15); k = (np.round(np.clip(1 - (d - 11) / 17, 0, 1) * 5) / 5 * .62 * (d > 11))[..., None]; return a * (1 - k) + rgb('64b4fc') / 255 * k


def paint(open_way=True, painter=False, bearer=False, end=None, step=0):
    yy, xx = np.mgrid[0:LAND, 0:W].astype(float); s = Map(); n, fine, broad = noise(LAND, W, 60, 4, 53), noise(LAND, W, 7, 2, 8), noise(LAND, W, 110, 3, 19); pick = lambda pal, v: np.array([rgb(c) for c in pal], float)[np.clip(v.astype(int), 0, len(pal) - 1)] / 255
    a, b = curve(SHORE), curve(SOUTH); top, low = np.interp(xx[0], a[:, 0], a[:, 1])[None] + 5 * (n - .5), np.interp(xx[0], b[:, 0], b[:, 1])[None] + 5 * (n - .5); sea = (yy < top) | (yy > low); far = np.minimum(np.abs(yy - top), np.abs(yy - low))
    ink = rgb('6c6068') / 255
    if end:                                                                                              # the sea keeps its blue, only the light over it changes
        s.a = pick(('2c80ec', '3c94f0', '64b4fc', '9cd4ff'), 2.6 - far / 12 + fine * 1.2) if end == 'morning' else pick(('7c6a80', '8e7c90', 'a89ca2', 'b8bcac'), 2.8 - far / 14 + fine * 1.4)
    else: s.a = pick(('ece4d2', 'f4eedf', 'fbf7ea'), 1.4 + fine + broad)
    r = np.random.default_rng(3)
    for _ in range(240):                                                                                     # waves: lines of a pen, later of light
        x, y = r.uniform(0, W), r.uniform(4, LAND - 4); i, j = int(y), int(x)
        if not sea[i, j] or far[i, j] < 7: continue
        L = r.uniform(5, 12); t = (xx - x) / L; m = (np.abs(t) < 1) & (np.abs(yy - y + 1.6 * np.abs(np.sin(t * 3.14))) < .55); s.a[m] = s.a[m] * .35 + (ink if not end else rgb('e4f8ff' if end == 'morning' else 'd2dcc6') / 255) * .65
    land = ~sea; line = 168 + 16 * (n - .5) * 2 - (yy - 96) * .18; town = land & (xx > line); sand = land & ~town
    s.a[sand] = pick(('d8c8b0', 'e8dac4', 'f2e8d4', 'f8f2e2') if not end else ('d8b888', 'ecd0a0', 'f8e4b8', 'fff0cc') if end == 'morning' else ('a08c94', 'b8a4a4', 'ccbab2', 'dccec0'), 1.2 + fine * 1.2 + broad)[sand]
    s.a[town] = pick(('58425a', '6c566e', '806c82', '92808e', 'a79fa0') if end != 'morning' else ('5c8c5c', '7ca864', 'a0c070', 'c4d48c', 'e4e4b0'), 1 + broad * 2.2 + fine * 1.2)[town]; e = town & (np.abs(xx - line) < 1.4); s.a[e] = rgb('40304a') / 255 if end != 'morning' else rgb('7c9860') / 255
    m = land & (far < 1.5); s.a[m] = ink if end != 'morning' else rgb('fff8e0') / 255
    for k in (4, 7): m = sea & (np.abs(far - k) < .5) & (fine > .42); s.a[m] = s.a[m] * .4 + (ink if not end else np.array([1., 1, 1])) * .6
    d = lambda p: np.hypot(xx - p[:, 0][:, None, None], (yy - p[:, 1][:, None, None]) * 1.25).min(0); D = {k: d(curve(p)) for k, p in ROADS.items()}
    for k, q in D.items():
        for w, c in ((5.0, '4c3c4c'), (3.7, 'b8a8a4' if end != 'morning' else 'e8c890')): s.a[q < w] = rgb(c) / 255
        m = q < 2.6; open_way and s.a.__setitem__(m, rgb('fff4d8') / 255); m = q < 3.7; open_way or s.a.__setitem__(m, s.a[m] * .62)
    if painter: q = curve(ROADS['beach']); [s.a.__setitem__((slice(int(y) - 1, int(y) + 1), slice(int(x) - 1, int(x) + 2)), rgb('806a82') / 255) for x, y in q[10::13]]                             # his bucket has a hole, one can follow him
    for x, y in STOPS.values():
        dd = np.hypot(xx - x, (yy - y) * 1.9); m = np.abs(dd - 9) < .8; s.a[m] = rgb('fff4d8' if x > 180 else '6c5870') / 255
    m = np.abs(np.hypot((xx - 178) * .52, yy - 170) - 13) < .8; s.a[m] = (rgb('fff0c0') / 255 if painter and bearer else s.a[m] * .6)                                                      # the quay
    T = []; r = np.random.default_rng(17)
    for j, (y, x0, x1) in enumerate(((60, 206, 310), (72, 196, 316), (118, 214, 316), (132, 200, 312), (146, 210, 306))):
        x = x0
        while x < x1:
            w = r.uniform(3.8, 5.2); h = r.uniform(5, 7.6); yb = y - 9 * np.sin((x - 190) / 40) * (j < 2) + r.uniform(-1.5, 1.5); q = int(np.clip(yb, 0, LAND - 1)), int(min(x, W - 1)); near = min(D['town'][q], 99)
            if near > 8 and land[q] and not (228 < x < 270 and 60 < yb < 100) and np.hypot(x - 206, yb - 98) > 15: T.append((x, yb, casita(w, h, ('bay almost', 'bay pale', 'bay deep')[int(r.integers(3))], ('bay deep', 'bay almost', 'bay pale')[int(r.integers(3))], int(r.integers(99))), .35))
            x += 2 * w + r.uniform(2, 5)
    T += [(66, 82, lighthouse(3 if end else step + painter, end), .3), (242, 88, flag(not bearer or bool(end)), .3), (142, 118, crate(bool(end)), .4), (206, 98, rack(), .3), (136, 159, towel(), 0), (24, 112, hut('bay almost'), .3), (112, 112, hut('bay pale'), .3), (40, 122, hut('bay deep'), .3), (30, 64, boat(), 0), (214, 188, boat(), 0), (290, 184, boat(), 0)]
    import ship
    img = ship.finish(ship.ship(ship.ORDER, turn=0, words=False)); im = green.Image.fromarray(img).resize((img.shape[1] // 5, img.shape[0] // 5), green.Image.BOX); p = np.array(im); p[..., 3] = np.where(p[..., 3] > 120, 255, 0); m = p[..., 3] > 0; edge = m & ~(np.roll(m, 1, 0) & np.roll(m, -1, 0) & np.roll(m, 1, 1) & np.roll(m, -1, 1)); p[edge, :3] = rgb('2c2440'); T.append((44, 164, (p, 30, (176 - 14) // 5), .3))
    fixed = [(x, y) for x, y, *_ in T]; pts = []; inside = lambda x, y: land[y, x] and far[y, x] > 5 and min(q[y, x] for q in D.values()) > 9
    for _ in range(1500):
        x, y = int(r.integers(6, 314)), int(r.integers(30, LAND - 8))
        if not inside(x, y) or any(np.hypot(x - q[0], (y - q[1]) * 1.3) < 15 for q in fixed) or any(np.hypot(x - q[0], y - q[1]) < 13 for q in [*STOPS.values(), *pts]) or np.hypot((x - 178) * .5, y - 168) < 13 or len(pts) > 58: continue
        pts.append((x, y)); town[y, x] and T.append((x, y, bush(len(pts), 'bay leaf'), .25))
    tufts(s, [q for q in pts if not town[q[1], q[0]]])
    for x, y, t, k in sorted(T, key=lambda t: t[1]): s.put(t, x, y, k)
    if end != 'morning': [s.glow(x, y - 6, 9, 'ffb860', .30) for x, y, *_ in T[:40:5]]; end and s.glow(66, 46, 22, 'ffe0a0', .30)
    if not end: s.a[:] = shine(s.a, 142, 112)
    if end == 'evening': s.a = s.a * np.array([.94, .88, .95])
    return np.clip(s.a, 0, 1)


# A tower with a line on it, a tin with a stripe and a towel in the sand.
FINDS = dict(paintline=(".....oo.......", "....oFFo......", "...oooooo.....", "....oPPo......", "....oPPo......", "...oPPPPo.....", "...oAAAAo.....", "...oAWAAo.....", "..oAAWAAAo....", "..oAAAAAAo....", "..oooooooo...."),
             paintshop=("...ooooo......", "..o.....o.....", ".ooooooooo....", ".oSAAAAASo....", ".oSSSASSSo....", ".oPPPPPPPo....", ".oAAAAAAAo....", ".oAAWAAAAo....", ".oPPPPPPPo....", ".oSSSSSSSo....", ".ooooooooo...."),
             beachtowel=("..............", "..ooooooooo...", "..oPAAPAAPo...", ".oPAAPAAPo....", ".oPAAPAAPooo..", "oPAAPAAPooIo..", "oPAAPAAPoIIo..", "oooooooooooo.."))
