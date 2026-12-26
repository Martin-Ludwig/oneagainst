"""The map of The Post Office, painted by art/map.py: fields that are folded like letters, the shell of a snail that is long gone and full of mail,
and a round hall with a queue before it.

paint(open_way, shared=False): before the parcel is opened everybody stands in line, and the line gets longer. Afterwards they sit in the grass
together and the line is gone. vane(turn) is the paper plane that turns on the shell (AXLE)."""
import numpy as np
import map as green
from map import LAND, MATS, W, Map, canvas, curve, done, drum, rgb, tree
from map_guffaw import folk
from raster import Canvas, hexc, rot, slab
from scene import noise

R = lambda *c: [hexc(x) for x in c]
MATS |= {'p shell': (R('4c3448', '86605c', 'c0946c', 'e8c890', 'fff0c4'), .15), 'p rib': (R('3c2c50', '64486c', '94708c', 'c4a0a4', 'f0d4c4'), .15), 'p wood': (R('34243c', '5c3c48', '8c6054', 'c08c64', 'ecc48c'), .1), 'p cream': (R('6c5c78', 'a894a0', 'dcccbc', 'f8f0dc', 'fffcf4'), .1),
         'p blue': (R('1c2850', '30487c', '4c74a8', '84acd0', 'c8e4f0'), .15), 'p gold': (R('6c4430', 'a87434', 'dcac44', 'fcdc7c', 'fff8cc'), .3), 'p leaf': (R('1c4450', '2c6858', '548c5c', '94b468', 'd4d888'), .1), 'p deep': (R('183848', '28584c', '447850', '74a05c', 'b4c878'), .1), 'p sack': (R('4c3840', '7c6050', 'ac8c64', 'd4b884', 'f0dcac'), .05)}
PLACES = dict(ship=(44, 160), counter=(122, 154), hall=(106, 88), wait=(240, 92))
WAY = ['ship', 'counter', 'hall', 'wait']
BEND = {('ship', 'counter'): [(84, 164)], ('counter', 'hall'): [(132, 126)], ('hall', 'wait'): [(150, 112), (196, 124), (236, 116)]}
AXLE = (110, 25)


def vane(turn):
    """A paper plane on a pole. It turns the way the wind goes, and the mail with it."""
    c = Canvas(28, 28, 14, 14, yaw=0, pitch=26); T = rot('y', turn); g = lambda *v: T @ np.array(v, float); nose, tail = g(10, 1, 0), g(-7, 3, 0)
    for s in (-1, 1): c.poly([nose, tail, g(-8, 3.4, 8 * s)], 'p cream', normal=T @ np.array([0, 1, .5 * s])); c.poly([nose, tail, g(-6, -2.4, 0)], 'p blue', normal=T @ np.array([0, 0, 1. * s]))
    return c.finish(MATS, front=1)[0]


def shell(plain=False, dot=2):
    """The sorting hall. It was a house that somebody carried, and since it lies here every turn has got pigeonholes."""
    c = canvas(104, 92, 0); T = np.linspace(0, 1, 74); P = []; a0 = -1.35
    for t in T: a = a0 + 15.2 * t; r = 27 * (1 - t) ** 1.25 + .4; P.append((np.array([1.09 * r * np.cos(a), 31 + r * np.sin(a) * 1.02, 4 + 9 * t]), .5 + 12.6 * (1 - t) ** 1.12, a))
    for i, (p, r, a) in enumerate(P): c.blob(p, (r, r, r * .94), 'p rib' if i % 6 == 0 else 'p shell', new=i % 6 < 2)
    for i, (p, r, a) in enumerate(P[4:56]):
        if i % 2 == 0 and not plain:
            for k in (-.42, .1): q = p + np.array([np.cos(a) * r * k, np.sin(a) * r * k, r * .92]); c.dot(q, dot, dot + dot // 3, hexc('fff0a8' if (i // 2 + (k > 0)) % 3 else '4c3448'))
    c.hull((-13, 9, 14), drum(9.4, 9, 18, 7), 'p wood'); c.hull((-13, 8, 21.4), slab(5, 8, 1, 3), 'p gold'); c.hull((-13, 7, 22.2), slab(3.8, 7, .8, 2.4), 'lamp'); c.hull((-13, .8, 24), slab(8, .8, 4), 'p cream')
    c.tube([(4, 58, 6), (4, 71, 6)], [.8], 'p wood'); return done(c)


def lounge(number='397'):
    """The waiting room, a round roof like a loaf of bread, and a number above the door."""
    c = canvas(104, 72, 14); n = 11
    for i in range(n): x = -30 + 6 * i; r = 17 + 1.4 * (i % 2) - .9 * abs(i - 5) * (abs(i - 5) > 3); c.hull((x, 6, 0), drum(3.2, r, 22), 'p rib' if i % 2 else 'p shell', R=rot('z', 90))
    for x in (-24, -12, 12, 24): c.hull((x, 8, 17.6), drum(1, 4.4, 14), 'p wood', R=rot('x', 90)); c.hull((x, 8, 18.6), drum(.8, 3.3, 14), 'lamp', R=rot('x', 90))
    c.hull((0, 9, 18), slab(6.4, 9, 2, 2), 'p wood'); c.hull((0, 7.6, 20.4), slab(4.2, 7.4, .6, 2), 'lamp'); c.hull((0, 22.4, 18.4), slab(10, 4.6, 1.4, .6), 'p rib'); c.hull((-20, 27, -3), drum(6, 2.4, 10), 'p wood'); c.hull((-20, 33, -3), drum(.9, 3.2, 10), 'p cream')
    img, ox, oy = done(c); img = img.copy(); S = np.argwhere((np.abs(img[..., :3].astype(int) - 0).sum(-1) >= 0) & (img[..., 3] > 0)); g = {'3': ('##.', '..#', '.#.', '..#', '##.'), '9': ('###', '#.#', '###', '..#', '##.'), '7': ('###', '..#', '.#.', '.#.', '.#.')}
    p = c.project((0, 22.4, 20)) if hasattr(c, 'project') else None; x0, y0 = (int(p[0]) - 5, int(p[1]) - 2) if p is not None else (ox - 1, oy - 29)
    for k, q in enumerate(number): [img.__setitem__((y0 + j, x0 + 4 * k + i), (*hexc('fff0a8'), 255)) for j, row in enumerate(g[q]) for i, v in enumerate(row) if v == '#']
    return img, ox, oy


def desk():
    """Counter 1: a counter with a bell, and next to it a door that stands in the open and is held."""
    c = canvas(62, 48, 16); c.hull((-8, 4.4, 2), slab(9, 4.4, 3.6), 'p wood'); c.hull((-8, 9.4, 2), slab(10.4, .9, 5), 'p cream'); c.hull((-3, 11, 3), drum(1.2, 2, 12, 1), 'p gold'); c.dot((-3, 12.8, 3), 2, 1, hexc('fff8cc')); c.hull((-12, 11.4, 1), slab(2, 1.4, 1.6), 'p sack')
    for x in (-17, 1): c.tube([(x, 0, -2), (x, 19, -2)], [.8], 'p wood')
    for i in range(6): x = -18.6 + 3.55 * i; c.poly([(x, 21, -3), (x + 3.55, 21, -3), (x + 3.55, 17.4, 6), (x, 17.4, 6)], 'p blue' if i % 2 else 'p cream', normal=(0, .9, .4))
    for x in (9, 20): c.hull((x, 10, -2), slab(1, 10, 1.2), 'p wood')
    c.hull((14.5, 20.4, -2), slab(7, 1.1, 1.4), 'p wood'); T = rot('y', 62); c.hull(np.array([9.6, 9.6, 3.2]), slab(4.6, 9, .8), 'p blue', R=T); c.blob((12, 9, 7), .8, 'p gold'); return done(c)


INSPECTOR = ('..kkkkk..', '..kkkkk..', '.kkkkkkk.', '..kwwwk..', '..wkwkw..', '..wwkww..', '..vvvvv..', '.ovvvvvo.', '.ooovooo.', '.ooovooo.', '..ooooo..', '..b...b..')


def small(rows, col):
    a = np.zeros((len(rows) + 2, len(rows[0]) + 2, 4), np.uint8)
    for y, r in enumerate(rows): [a.__setitem__((y + 1, x + 1), (*hexc(col[q]), 255)) for x, q in enumerate(r) if q != '.']
    m = a[..., 3] > 0; e = ~m & (np.roll(m, 1, 0) | np.roll(m, -1, 0) | np.roll(m, 1, 1) | np.roll(m, -1, 1)); a[e] = (*hexc('2c2440'), 255); return a, a.shape[1] // 2, a.shape[0] - 1


def inspector(): return small(INSPECTOR, dict(k='3c3850', w='f8f0e4', v='ecd8a4', o='bc9464', b='5c4458'))                          # in a cardigan


def sacks(n):
    c = canvas(26, 20, 10); [(c.blob((x, 3 * k, z), (3.4 * k, 3.6 * k, 3 * k), 'p sack'), c.blob((x, 6.6 * k, z), 1.1, 'p sack')) for x, z, k in ((-4, 0, 1), (4, 1, .84), (0, 5, .7))[:n]]; return done(c)


def cart():
    """The handcar of the Night Mail, and it is waiting."""
    c = canvas(28, 22, 20); [c.hull((x, 1.6, z), drum(.6, 1.7, 10), 'p blue', R=rot('x', 90)) for x in (-5, 5) for z in (-3, 3)]; c.hull((0, 4, 0), slab(8, 1, 4), 'p gold'); c.tube([(0, 5, 0), (0, 9, 0)], [.8], 'p wood'); c.tube([(-5, 11, 0), (5, 8, 0)], [.7], 'p wood'); c.hull((5, 6, 0), slab(2, 1.6, 2), 'p sack'); return done(c)


def way(): p = [PLACES['ship']]; [p.extend(BEND.get(k, []) + [PLACES[k[1]]]) for k in zip(WAY, WAY[1:])]; return curve(p)


def paint(open_way=True, shared=False):
    yy, xx = np.mgrid[0:LAND, 0:W].astype(float); s = Map(); n, fine, broad = noise(LAND, W, 60, 4, 81), noise(LAND, W, 7, 2, 9), noise(LAND, W, 110, 3, 33); pick = lambda pal, v: np.array([rgb(c) for c in pal], float)[np.clip(v.astype(int), 0, len(pal) - 1)] / 255
    u, v = (xx + .42 * yy + 16 * (broad - .5)) / 47, (yy - .10 * xx + 14 * (n - .5)) / 25; v = v + .5 * (np.floor(u) % 2); I, J = np.floor(u).astype(int), np.floor(v).astype(int); a, b = u - I, v - J; kind = (I * 7 + J * 5 + I * J) % 5; ab = np.minimum(a, 1 - a)
    pal = (('5c9468', '7cb074', 'a0c884', 'c8dc98'), ('84a468', 'a8bc74', 'ccd48c', 'e8e8ac'), ('b89c68', 'd4b878', 'ecd494', 'fcecbc'), ('6c9c80', '8cb890', 'b0d0a4', 'd4e8c0'), ('9cac84', 'bcc498', 'dcdcb4', 'f4f0d4')); tone = 1.4 + 2.2 * (fine - .5) + 1.6 * (broad - .5) + .5 * (b < 1.2 * ab)
    for k in range(5): m = kind == k; s.a[m] = pick(pal[k], tone)[m]
    fold = np.abs(b - 1.2 * ab) < .045; s.a[fold & (ab > .05)] *= np.array([.80, .84, .86]); low = np.abs((1 - b) - .62 * ab) < .035; s.a[low & (b > .62) & (ab > .05)] *= np.array([.86, .90, .90]); edge = (ab < .035) | (b < .06) | (b > .95); s.a[edge] = pick(('386450', '4c7c58', '68945c'), .6 + 2 * fine)[edge]
    m = (kind == 2) & (a > .74) & (a < .92) & (b > .14) & (b < .42); s.a[m] = pick(('4c74a8', '6c94bc', 'a4c4d4'), 1 + 2 * (fine - .4))[m]; m &= (a < .77) | (a > .89) | (b < .19) | (b > .37); s.a[m] = rgb('fff4d8') / 255           # a stamp of cornflowers
    yard = np.hypot((xx - 106) * .8, (yy - 90) * 1.5) + 9 * (n - .5) < 40; yard |= np.hypot((xx - 240) * .62, (yy - 96) * 1.5) + 9 * (n - .5) < 34; q = np.floor(xx / 4 + .5 * (np.floor(yy / 3) % 2)) * 7 + np.floor(yy / 3) * 13; s.a[yard] = pick(('a88c90', 'c4a8a0', 'dcc4b0', 'f0dcc4'), 1.4 + np.sin(q * 3.7) + fine)[yard]
    # the railway: once around the shell, over to the hall and back
    t = np.linspace(0, 1, 13)[:-1]; rail = curve([(40, 112), (74, 118), (110, 116), (160, 98), (196, 112), (250, 134), (300, 116), (304, 70), (262, 42), (196, 40), (150, 34), (84, 34), (44, 60), (40, 112)]); D2 = np.hypot(xx - rail[:, 0][:, None, None], (yy - rail[:, 1][:, None, None]) * 1.2)
    near, far = D2.argmin(0), D2.min(0); s.a[far < 4.4] = pick(('8c7c80', 'a8968c', 'c0ac98'), .6 + 2 * fine)[far < 4.4]; m = (far < 3.4) & (near % 6 < 2); s.a[m] = rgb('6c4c4c') / 255; m = (far > 1.5) & (far < 2.5); s.a[m] = rgb('3c4060') / 255; s.a[m & (np.roll(far, 1, 0) >= 2.5)] = rgb('b4c0d4') / 255
    way_ = way(); D = np.hypot(xx - way_[:, 0][:, None, None], (yy - way_[:, 1][:, None, None]) * 1.25).min(0)
    for r, c in ((5.4, '6c5864'), (4., 'fff4d8' if open_way else 'c8b8a4')): s.a[D < r] = rgb(c) / 255
    for x, y in way_[6::10]: s.a[int(y):int(y) + 1, int(x):int(x) + 2] = rgb('6c94bc') / 255
    import ship
    img = ship.finish(ship.ship(ship.ORDER, turn=0, words=False)); im = green.Image.fromarray(img).resize((img.shape[1] // 5, img.shape[0] // 5), green.Image.BOX); a = np.array(im); a[..., 3] = np.where(a[..., 3] > 120, 255, 0); m = a[..., 3] > 0; rim = m & ~(np.roll(m, 1, 0) & np.roll(m, -1, 0) & np.roll(m, 1, 1) & np.roll(m, -1, 1)); a[rim, :3] = hexc('2c2440')
    T = [(42, 164, (a, 30, (176 - 14) // 5), .3), (106, 84, shell(), .4), (240, 90, lounge(), .4), (118, 146, desk(), .35), (138, 150, inspector(), .3), (66, 92, sacks(3), .3), (146, 88, sacks(2), .3), (178, 104, cart(), .2)]
    line = [(228 - 9 * i, 116 + 2 * (i % 2)) for i in range(4)] + [(194 - 4 * i, 124 + 9 * i) for i in range(3)] + [(192 + 10 * i, 151 + (i % 2)) for i in range(8)]
    if shared: line = [(186, 146), (196, 142), (208, 141), (219, 144), (226, 151), (182, 155), (192, 162), (206, 164), (219, 160), (256, 158), (266, 154), (276, 158)]
    T += [(x, y, folk(i, False), .3) for i, (x, y) in enumerate(line)]; fixed = [(x, y) for x, y, *_ in T] + [(x, y - 14) for x, y in line]
    if shared: m = np.abs((xx - 204) / 26) + np.abs((yy - 151) / 13) < 1; s.a[m] = np.where(((np.floor((xx + 2 * yy) / 8) + np.floor((xx - 2 * yy) / 8)) % 2)[..., None] > 0, rgb('fff8e4') / 255, rgb('84acd0') / 255)[m]; T.append((204, 154, sacks(1), .2))
    r = np.random.default_rng(6); pts = [(12 + 15 * i + int(r.integers(-3, 4)), 28 + int(r.integers(0, 6))) for i in range(21) if not 76 < 12 + 15 * i < 142]
    for _ in range(1500):
        x, y = int(r.integers(8, 312)), int(r.integers(30, LAND - 8))
        if len(pts) > 54 or min(D[y, x], D[y - 7, x], D[y - 14, x]) < 9 or min(far[y, x], far[y - 8, x], far[y - 14, x]) < 6 or yard[y, x] or yard[y - 10, x] or edge[y - 1:y + 2, x].sum() < 1 or any(np.hypot((x - a_) * .8, y - b_) < 15 for a_, b_ in fixed) or 56 < x < 156 and 24 < y < 92 or 186 < x < 294 and 40 < y < 100 or x < 90 and y > 134 or any(np.hypot(x - a_, (y - b_) * 1.4) < 13 for a_, b_ in pts): continue
        pts.append((x, y))
    T += [(x, y, tree(i, ('p leaf', 'p deep')[i % 2], .82 + .2 * ((i * 7) % 5) / 5), .35) for i, (x, y) in enumerate(pts)]
    for x, y, t, k in sorted(T, key=lambda t: t[1]): s.put(t, x, y, k)
    for i, (x, y) in enumerate(((60, 26), (166, 52), (184, 24), (282, 30), (30, 80), (164, 140), (300, 150))):               # letters that are still flying
        s.a[y + 9:y + 10, x - 2:x + 3] *= .78; s.a[y, x - 2:x + 3] = 1; s.a[y + 1, x - 1:x + 2] = rgb('dce4f0') / 255; s.a[y + 2, x] = rgb('6c94bc') / 255; s.a[y - 1, x + (1 if i % 2 else -1)] = rgb('b8c8dc') / 255
    s.glow(240, 92, 46, 'ffd888', .20); s.glow(100, 84, 40, 'ffd888', .14); return s.a


FINDS = dict(blank=("..............", "..oooooooooo..", ".oYYYbbYYYYo..", "oYYYYbbYYYYYo.", "oooooooooooooo", "oLLLLbbLLLLLLo", "oLWWWbbLLLLLLo", "oLWWWbbLLLLLLo", "oLLLLbbLLLLLLo", "oLLLLbbLLLLLLo", "oooooooooooooo"),
             numbers=("..oooooooo....", ".oBBBBBBBBo...", ".oBWWWWWWBo...", ".oBWkWkkWBo...", ".oBWkWkWWBo...", ".oBWWWWWWBo...", ".oBBBBBBBBo...", "..oWWWWWo.....", "..oWkkkWo.....", "..oWWWWWo.....", "...ooooo......"),
             note=("..ooooooooo...", "..oWWWWWWWo...", "..oWkkkkkWo...", "..oWWWWWWWo...", "..oWkkkkWWo...", "..oWWWWWWWo...", "..oWkkkkkWo...", "..oWWWWWWWo...", "..oWWWWWWGo...", "..ooooooooo...", ".............."))
