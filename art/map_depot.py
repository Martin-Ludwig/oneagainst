"""The map of the Depot, painted by art/map.py: rows of shelves on slabs that lie in the mist, and no end to be seen.

paint(back=n) shows it after n things went home: each aisle keeps some of the colour that passed through it."""
import numpy as np
from scipy.ndimage import label
import map as green
from map import LAND, MATS, W, Map, canvas, crag, curve, done, rgb
from clock import disc, drum
from depot import STORE
from raster import Canvas, bezier, hexc, rot, slab
from scene import noise

MATS |= {k: STORE[k] for k in ('shelf', 'dim', 'crate', 'brown', 'tape', 'core', 'stave', 'hoop', 'wave', 'void', 'dorm', 'wool', 'plum', 'mirth', 'heat', 'tone')} | {'silk': STORE['teal'], 'cloth': ([hexc(x) for x in ('6c1428', 'a82434', 'dc3c3c', 'f87858')], .1), 'plate': STORE['paper'], 'note': STORE['ink']}
PLACES = dict(ship=(32, 89), door=(90, 100), moon=(165, 94), dream=(276, 84), sea=(223, 153), drawer=(125, 160))
WAY = ['ship', (62, 104), 'door', (126, 104), 'moon', (204, 104), (244, 98), 'dream', (290, 112), (266, 140), 'sea', (182, 166), 'drawer']
AXLE = (150, 60)
GATES = ((222, 109, 8, 20), (281, 133, -30, 8), (172, 172, 6, 16))                            # x, y, and how far each shelf moves aside
AIR = {'moon': (165, 80, 44), 'dream': (276, 74, 46), 'sea': (223, 146, 48), 'drawer': (125, 150, 40)}     # how far the colour of an aisle reaches


def way(): return curve([PLACES.get(q, q) if isinstance(q, str) else q for q in WAY])


def row(seed, n=3, tall=7, tones=('dim', 'shelf', 'core'), yaw=28):
    """One row of shelves with crates in it."""
    r = np.random.default_rng(seed); L = 5 * n; c = canvas(2 * L + 22, int(2 * tall) + 26, yaw); c.hull((0, tall, 0), slab(L, tall, 2.6), 'void')
    for y in np.arange(0, 2 * tall + .1, 4.6): c.hull((0, y + .4, .2), slab(L + .6, .5, 3.4), 'shelf')
    for x in np.linspace(-L, L, n + 1): c.hull((x, tall, .2), slab(.6, tall + .4, 3.4), 'shelf')
    for y in np.arange(1, 2 * tall - 1, 4.6):
        for x in np.arange(-L + 2.2, L - 1, 3.4):
            if r.random() < .84: h = r.uniform(1, 1.7); c.hull((x, y + h, 1.2), slab(1.35, h, 2.2), tones[int(r.integers(len(tones)))])
    if seed % 3 == 0: c.hull((L * .4, 2 * tall + 2, 0), slab(2.2, 1.6, 2), 'crate')
    return done(c)


def door():
    """A door without a wall. The sign on it was there from the beginning, and one can read it."""
    c = canvas(50, 60, 18); c.hull((0, 1, 0), slab(13, 1, 7), 'stone')
    for x in (-9.4, 9.4): c.hull((x, 15, 0), slab(2.2, 14, 3), 'shelf')
    c.hull((0, 30, 0), slab(13, 2, 3.6), 'shelf'); c.hull((0, 14.6, .6), slab(7.4, 13, 1.4), 'dim'); c.hull((0, 14.6, 2.2), slab(.4, 13, .3), 'void'); c.hull((0, 20, 2.6), slab(6.6, 4.2, .6), 'plate')
    for i, l in enumerate(('101', '111', '111', '101')):
        for j, o in enumerate(l):
            if o == '1': c.hull((-4.6 + 1.5 * j, 22.4 - 1.6 * i, 3.4), slab(.75, .8, .3), 'note')
    for i, l in enumerate(('111', '101', '101', '111')):
        for j, o in enumerate(l):
            if o == '1': c.hull((1.6 + 1.5 * j, 22.4 - 1.6 * i, 3.4), slab(.75, .8, .3), 'note')
    c.blob((3, 12, 2.6), 1, 'brass'); return done(c)


def parcel(gone):
    """Two tall shelves, and between them a moon in brown paper."""
    c = canvas(70, 76, 14)
    for s in (-1, 1): c.hull((17 * s, 15, 0), slab(4.6, 15, 4), 'shelf'); [c.hull((17 * s, 3.6 + 5.6 * i, 3.4), slab(3.6, 2, 1.2), ('dim', 'core', 'void')[(i + (s > 0)) % 3]) for i in range(5)]
    if gone: c.tube([(-6, 1, 3), (0, .8, 5), (7, 1.2, 2)], [.8], 'silk'); c.hull((2, .8, -2), slab(6, .5, 4), 'brown', R=rot('y', 20)); return done(c)
    c.blob((0, 20, 0), 11, 'brown')
    for i in range(9): a = i * 2.4; y = 1 - 2 * (i + .5) / 9; q = np.array([np.sqrt(1 - y * y) * np.cos(a), y, abs(np.sqrt(1 - y * y) * np.sin(a))]) * 10.6; c.tube([q + (0, 20, 0), q * (.9, .8, 1) + (2, 20 + 2 * (i % 3 - 1), 1)], [.8], 'lamp')
    for u, v in (((1, 0, 0), (0, 0, 1)), ((0, 1, 0), (0, 0, 1))): c.tube([np.array([0, 20, 0]) + 11.4 * (np.array(u) * np.cos(a) + np.array(v) * np.sin(a)) for a in np.linspace(0, 6.3, 25)], [.8], 'silk')
    for s in (-1, 1): c.tube([(0, 31.4, 1), (5 * s, 35.6, 1), (7 * s, 32, 1), (0, 31.4, 1)], [1.2], 'silk')
    return done(c)


def dreams(lit):
    """A shelf of jars that leans a little, for it breathes."""
    c = canvas(58, 60, 20)
    for y in (0, 9, 18, 27): c.hull((np.sin(y / 7) * 1.4, y + .6, 0), slab(14, .7, 4.4), 'plum')
    for x in (-13.6, 13.6): c.tube([(x + np.sin(y / 7) * 1.4, y, 0) for y in (0, 9, 18, 28)], [1.1], 'plum')
    for j in range(3):
        for i in range(5): x, y = -10.4 + 5.2 * i + np.sin((9 * j + 4) / 7) * 1.4, 9 * j + 1.4; k = (i + j) % 4; c.hull((x, y + 2.8, 1), drum(2.8, 1.9, 9), (('lamp', 'mirth', 'tone', 'heat')[k] if lit or (i * 3 + j) % 4 == 0 else 'core')); c.hull((x, y + 5.9, 1), drum(.5, 1.7, 9), 'bark')
    return done(c)


def barrel(up):
    """The largest barrel stands in a hollow, among crates that are all the same. After that there is a sea in it."""
    c = canvas(64, 56, 20)
    if up:
        c.hull((0, 1, 0), drum(1, 10, 16), 'stave'); [c.tube(bezier([(0, 2, 0), (9 * np.cos(a), 18, 9 * np.sin(a)), (17 * np.cos(a), 1, 17 * np.sin(a))], 7), [2, 1.4, .8], 'wave') for a in np.arange(7) * .9]; return done(c)
    for y, a, b in ((6, 8, 10), (18, 10, 8)): c.hull((0, y, 0), drum(6, a, 16, b), 'stave', new=y == 6)
    for y, r in ((2, 8.8), (9, 10.2), (15, 10.2), (22, 8.8)): c.hull((0, y, 0), drum(.8, r, 16), 'hoop')
    c.blob((0, 28, 0), (6.4, 6, 5.6), 'dorm'); c.blob((2, 34, 2), 3.6, 'dorm'); c.hull((2, 37.6, 2), drum(1, 3, 10), 'night'); [c.tube([(2 + 1.6 * s, 32, 5.4), (2 + 1.8 * s, 28.8, 6)], [.7], 'enamel') for s in (-1, 1)]; return done(c)


def same(i):
    c = canvas(26, 24, 24); [c.hull((x, y + 2.4, z), slab(2.7, 2.4, 2.6), 'night') or c.hull((x, y + 2.6, z + 2.8), slab(1.4, .8, .3), 'plate') for x, y, z in ((-3, 0, 0), (3.2, 0, 0), (0, 4.9, 0))[:3 - i % 2]]; return done(c)


def last(open_):
    """A tall cupboard with a coat around it. The lowest drawer is small, and light comes out of it."""
    c = canvas(56, 72, 22); c.hull((0, 18, 0), slab(10, 16, 7), 'slate'); c.hull((0, 35, 0), slab(11.4, 1.4, 8.2), 'shelf'); c.hull((0, 41, 0), slab(6, 5, 5), 'slate'); c.hull((0, 46.6, 0), slab(7, 1, 6), 'shelf')
    for s in (-1, 1): c.blob((2.4 * s, 42, 5), 1.3, 'lamp'); c.tube([(10 * s, 33, 2), (15 * s, 20, 4), (13 * s, 3, 5)], [3, 3.4, 4], 'dim')
    for j in range(5):
        for i in range(3):
            if j or i != 1: c.hull((-6 + 6 * i, 6 + 6 * j, 7.2), slab(2.6, 2.4, .5), 'dim' if (i + j) % 2 else 'shelf'); c.blob((-6 + 6 * i, 5.4 + 6 * j, 8), .7, 'brass')
    c.hull((0, 5.4, 9 + 2 * open_), slab(3, 2.4, 2 + 2 * open_), 'crate'); c.hull((0, 8.2, 8.6 + 2 * open_), slab(2.4, .5, 1.4), 'lamp')
    if open_: [c.blob((1.6 * s, 10.6, 10), (1, 1.4, 1), 'dorm') for s in (-1, 1)]
    c.hull((-15, 26, 5), slab(4.4, 4.4, .7), 'plate'); c.tube([(-15, 0, 5), (-15, 22, 5)], [.7], 'bark'); [c.tube([a, b], [.6], 'note') for a, b in (((-17.2, 23.4, 6.2), (-15, 29, 6.2)), ((-15, 29, 6.2), (-12.8, 23.4, 6.2)), ((-16.4, 25.4, 6.2), (-13.6, 25.4, 6.2)))]; return done(c)


def wheel(turn):
    """A roll of tape as large as a mill. It turns whenever somebody packs, so always."""
    c = Canvas(28, 28, 14, 14, yaw=0, pitch=0); K = rot('z', turn); at = np.zeros(3)                       # as large as on every other map
    c.tube([at + (8.4 * np.cos(a), 8.4 * np.sin(a), 0) for a in np.linspace(0, 6.3, 25)], [3], 'tape'); c.tube([at + (5.4 * np.cos(a), 5.4 * np.sin(a), 1.4) for a in np.linspace(0, 6.3, 17)], [1], 'core')
    for i in range(3): c.tube([at, at + K @ rot('z', 120 * i) @ np.array([5, 0, 1.])], [.8], 'bark')
    return c.finish(MATS, front=1)[0]


def paint(open_way=False, back=0):
    yy, xx = np.mgrid[0:LAND, 0:W].astype(float); s = Map(); n, fine = noise(LAND, W, 60, 4, 13), noise(LAND, W, 7, 2, 8); path = way(); dp = np.min(np.hypot(xx[..., None] - path[::4, 0], yy[..., None] - path[::4, 1]), -1)
    pick = lambda pal, v: np.array([hexc(c) for c in pal], float)[np.clip(v.astype(int), 0, len(pal) - 1)] / 255
    # slabs of floor in the mist: straight edges, because everything here has straight edges
    gx, gy = np.floor((xx + yy * .5 + 6) / 23), np.floor((yy + 3) / 15); r = np.random.default_rng(4).random((60, 40)); cell = r[(gx + 10).astype(int), (gy + 5).astype(int)]
    close = np.zeros_like(xx) + 99
    for x, y in ((90, 98), (165, 88), (276, 80), (223, 148), (125, 154), (205, 104), (245, 100), (285, 116), (180, 162)): close = np.minimum(close, np.hypot((xx - x) * .62, yy - y + 6))
    land = (dp < 9 + 9 * cell) | (close < 22 + 12 * cell) | ((cell > .60) & (yy > 26) & (xx > 62)); land &= (xx > 52) & (yy > 40) & (yy < 188); parts, _ = label(land); land = np.isin(parts, np.flatnonzero(np.bincount(parts.ravel()) > 300)[1:])      # no crumbs
    s.a = pick(('8c98b0', '9caabf', 'aebaca', 'c0cad6', 'd2dae2'), (1 - yy / LAND) * 2.4 + n * 3.4 + fine * .7 - .6)                                                                    # nothing but mist
    tone = pick(('5c667c', '6c768c', '7c879b', '8c97a9'), n * 2.6 + fine * 1.6 + cell * 1.2 - .9); s.a[land] = tone[land]; joint = land & (((xx + yy * .5 + 6) % 23 < 1) | ((yy + 3) % 15 < 1)); s.a[joint] = rgb('4c566c') / 255
    edge = ~land & np.roll(land, 1, 0); deep = ~land & (np.roll(land, 2, 0) | np.roll(land, 4, 0) | np.roll(land, 6, 0)); s.a[deep] = rgb('465068') / 255; s.a[edge] = rgb('a4b0c0') / 255; low_ = ~land & ~deep & (np.roll(land, 9, 0) | np.roll(land, 11, 0)); s.a[low_] = s.a[low_] * .86
    hues = dict(moon=('4c64a8', '7c98dc', 'c8dcff'), dream=('8c5c94', 'd094b4', 'ffd8b0'), sea=('14789c', '30b4c4', 'a8f4e8'), drawer=('8c6434', 'd8a450', 'ffe8a0'))
    for i, k in enumerate(('moon', 'dream', 'sea', 'drawer')):                                                 # what has been brought back leaves some of itself here
        if back <= i: continue
        x, y, q = AIR[k]; e = np.hypot((xx - x) * .74, (yy - y) * 1.1) + (n - .5) * 34; v = (fine * 1.2 + n + (1 - e / q).clip(0)) * 1.1; c = pick(hues[k], v); mixk = np.floor(np.clip((q * 1.25 - e) / q * 1.5, 0, 1) * 5 + (yy + xx) % 2 * .5)[..., None] / 5 * np.where(land, .62, .44)[..., None]; s.a = s.a * (1 - mixk) + c * mixk
    hollow = np.hypot((xx - 223) * .62, yy - 148) < 17; rim = (np.hypot((xx - 223) * .62, yy - 148) < 19) & ~hollow; s.a[rim] = rgb('a4b0c0') / 255; s.a[hollow] = pick(('2c4060', '3c5474', '4c6888') if back < 3 else ('1c88b0', '34b8cc', '90ecec'), fine * 2 + n)[hollow]
    for rr, c in ((4.6, '3c465c'), (3.2, 'e4e8ec' if open_way else '98a2b2')): m = np.hypot(xx - path[:, 0][:, None, None], (yy - path[:, 1][:, None, None]) * 1.25).min(0) < rr; s.a[m] = rgb(c) / 255
    shift = path + np.stack([np.zeros(len(path)), 1.0 * np.sin(np.arange(len(path)) / 9)], 1); m = (np.hypot(xx - shift[:, 0][:, None, None], (yy - shift[:, 1][:, None, None]) * 1.2)[82:].min(0) < 1.5); s.a[m] = rgb('dc3c3c' if open_way else 'a83444') / 255; s.a[m & np.roll(~m, 1, 0)] = rgb('ff7c60' if open_way else 'c84c54') / 255    # the cloth begins behind the door and does not leave the way
    import ship
    img = ship.finish(ship.ship(ship.ORDER, turn=0, words=False)); im = green.Image.fromarray(img).resize((img.shape[1] // 5, img.shape[0] // 5), green.Image.BOX); a = np.array(im); a[..., 3] = np.where(a[..., 3] > 120, 255, 0); m = a[..., 3] > 0; rim = m & ~(np.roll(m, 1, 0) & np.roll(m, -1, 0) & np.roll(m, 1, 1) & np.roll(m, -1, 1)); a[rim, :3] = rgb('2c2440')
    T = [(28, 104, (a, 30, (176 - 14) // 5), 0), (90, 92, door(), .4), (165, 82, parcel(back > 0), .4), (276, 72, dreams(back > 1), .4), (223, 150, barrel(back > 2), .3), (125, 150, last(back > 3), .4)]
    T += [(x, y, same(i), .3) for i, (x, y) in enumerate(((198, 142), (246, 138), (252, 152), (196, 156), (206, 132)))]
    tint = {0: ('dim', 'shelf', 'core'), 1: ('night', 'shelf', 'enamel'), 2: ('plum', 'crate', 'pink')}; g = np.random.default_rng(7); pts = []
    for _ in range(7000):                                                                                      # shelves wherever there is room, all of them turned the same way
        x, y = int(g.integers(70, 314)), int(g.integers(34, 190)); k = int(g.integers(2, 4))
        if not land[max(y - 3, 0):y + 3, max(x - 9, 0):min(x + 10, W)].all() or dp[y, x] < 12 or dp[max(y - 9, 0), x] < 9 or dp[max(y - 16, 0), x] < 6 or any(np.hypot((x - a) * .72, y - b) < 15 for a, b in pts) or any(np.hypot((x - q[0]) * .72, y - q[1]) < 21 for q in T[:6]) or any(np.hypot(x - q[0], y - q[1]) < 14 for q in T[6:]) or np.hypot(x - AXLE[0], y - AXLE[1] - 12) < 16: continue
        pts.append((x, y)); q = 1 if back > 0 and np.hypot(x - 165, y - 80) < 60 else 2 if back > 1 and np.hypot(x - 276, y - 74) < 60 else 0; T.append((x, y, row(len(pts), k, 6 + 1.5 * (len(pts) % 3), tint[q]), .4))
    for i, (x, y, dx, dy) in enumerate(GATES):                                                                 # a shelf stands across the way until something has gone home
        if back > i:
            for q in np.linspace(0, 1, 24)[4:]:
                for o in (-5, 5): X, Y = int(x + dx * q + o), int(y + dy * q + o * .3); s.a[Y, X:X + 2] = rgb('dce4ec') / 255                # what it has scratched into the floor
        T.append((x + dx * (back > i), y + dy * (back > i), row(40 + 3 * i, 3, 9, ('crate', 'shelf', 'core'), -52 if back <= i else 28), .4))
    for x, y, t, d in sorted(T, key=lambda t: t[1]): s.put(t, x, y, d)
    s.a[73:82, 83:97] = rgb('fcf4e0') / 255; s.a[81, 83:97] = rgb('b8a890') / 255                              # the sign: one can read it on the map, too
    for i, line in enumerate(('1..1.111', '11.1.1.1', '1.11.1.1', '1..1.111')):
        for j, on in enumerate(line):
            if on == '1': s.a[75 + i, 86 + j] = rgb('3c3454') / 255
    s.glow(165, 62, 26, 'fff0b0' if back < 1 else 'c0d4ff', .34 if back < 1 else .16); s.glow(276, 56, 30, 'ffc890', .10 + .24 * (back > 1)); s.glow(223, 140, 30, '90f0f0', .06 + .22 * (back > 2)); s.glow(125, 152, 16, 'ffd880', .24 + .16 * (back > 3))
    top = np.clip(1 - (yy - 0) / 44, 0, 1)[..., None] * .8; s.a = s.a * (1 - top) + np.array([.82, .86, .91]) * top; return s.a                                                         # the shelves end in the haze


NOTE = ("..oooooooo....", "..oPPPPPPoo...", "..oPkkkkPoPo..", "..oPPPPPPooo..", "..oPkkkkkkPo..", "..oPPPPPPPPo..", "..oPkkkkkPPo..", "..oPPPPPPPPo..", "..oPkkPPRRPo..", "..oPPPPPRRPo..", "..oooooooooo..")
FINDS = dict(
    sign=(".....g..g.....", "....g....g....", "oooooooooooooo", "oPPPPPPPPPPPPo", "oPkPPkPkkkkPPo", "oPkkPkPkPPkPPo", "oPkPkkPkPPkPPo", "oPkPPkPkkkkPPo", "oPPPPPPPPPPPPo", "oooooooooooooo", ".............."),
    note1=NOTE,
    flat=("..............", "..oooooooooo..", ".oCCCCCCCCCCo.", ".oCPBPBPBPBCo.", ".oCBPBPBPBPCo.", ".oCPBPBPBPBCo.", ".oCCCCCCCCCCo.", ".occccccccccoo", ".oPPPkkkccccco", ".occccccccccoo", "..oooooooooo.."),
    note2=NOTE,
    note3=NOTE)
