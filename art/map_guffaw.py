"""The map of Guffaw, painted by art/map.py: a tidy fair in daylight on the left, crooked lanes full of hat shops on the right, and the ship below.

paint(open_way, laughing=False): before, the grass is mown in stripes, everybody stands straight and a cloud giggles over the hats. Afterwards the big wheel
turns (wheel, AXLE), the bunting hangs as it likes, and whoever stands by the road laughs."""
import numpy as np
import map as green
from guffaw import FAIR
from map import LAND, MATS, W, Map, canvas, crag, curve, done, drum, house, rgb, roof, tree
from raster import Canvas, hexc, rot, slab
from scene import noise

MATS |= {'g ' + k: FAIR[k][:2] for k in ('mustard', 'mint', 'cream', 'whip', 'bake', 'suit', 'plume', 'gold', 'dust', 'dust2', 'jam')} | {'g black': FAIR['black'][:2], 'g leaf': ([hexc(x) for x in ('1c5044', '2c7858', '54a460', '98cc68', 'dcec90')], .1), 'g deep': ([hexc(x) for x in ('184448', '246458', '3c8860', '70b068', 'b4d880')], .1)}
PLACES = dict(ship=(44, 160), booth=(118, 146), fair=(94, 86), echo=(244, 88))
WAY = ['ship', 'booth', 'fair', 'echo']
BEND = {('fair', 'echo'): [(136, 106), (180, 112), (212, 100)]}
WHEEL = (150, 60); AXLE = (WHEEL[0], WHEEL[1] - 21)
HATS = ('g suit', 'g mint', 'g mustard', 'g bake', 'g plume', 'g cream', 'g jam')


def wheel(turn):
    """The big wheel, a sixth of a turn looks like the next. It stands still until somebody laughs."""
    c = Canvas(28, 28, 14, 14, yaw=10, pitch=6); a = np.radians(turn * 60 / 90); c.tube([(11 * np.cos(t), 11 * np.sin(t), 0) for t in np.linspace(0, 2 * np.pi, 25)], [.8], 'g mint')
    for i in range(6): q = a + i * np.pi / 3; d = np.array([np.cos(q), np.sin(q), 0]); c.tube([(0, 0, 0), d * 11], [.45], 'g cream'); c.blob(d * 11 - (0, 1.2, 0), 1.8, ('g mustard', 'g cream', 'g plume')[i % 3])
    c.blob((0, 0, 1), 1.6, 'g gold'); return c.finish(MATS, front=1)[0]


def legs(): c = canvas(24, 34, 10); [c.tube([(5 * s, 0, 0), (0, 21, 0)], [.9], 'g cream') for s in (-1, 1)]; c.tube([(-3, 8, 0), (3, 8, 0)], [.6], 'g cream'); return done(c)


def tent(k=1., mat='g mustard'):
    c = canvas(int(52 * k) + 6, int(56 * k) + 6, 20); n = 14; p = lambda t, r, y: (r * k * np.cos(t), y * k, r * k * np.sin(t))
    for i in range(n):
        a, b = 6.2832 * i / n, 6.2832 * (i + 1) / n; m = (a + b) / 2; q = mat if i % 2 else 'g cream'; c.poly([p(a, 15, 0), p(b, 15, 0), p(b, 14, 12), p(a, 14, 12)], q, normal=(np.cos(m), .1, np.sin(m)))
        for (r0, y0), (r1, y1) in (((17, 11), (8, 20)), ((8, 20), (1, 31))): c.poly([p(a, r0, y0), p(b, r0, y0), p(b, r1, y1), p(a, r1, y1)], q, normal=(np.cos(m), .8, np.sin(m)), new=y0 == 11)
    c.poly([(-3.4 * k, 0, 15 * k), (3.4 * k, 0, 15 * k), (0, 9 * k, 14.6 * k)], 'g black', normal=(0, 0, 1)); c.tube([(0, 30 * k, 0), (0, 37 * k, 0)], [.7], 'g bake'); c.poly([(0, 37 * k, 0), (7, 35 * k, 1), (0, 32.6 * k, 0)], 'g mint', normal=(0, .2, 1)); return done(c)


def coaster():
    c = canvas(76, 44, 12); y = lambda x: 9 + 11 * np.exp(-((x + 14) / 8) ** 2) + 7 * np.exp(-((x - 14) / 7) ** 2); X = np.linspace(-32, 32, 41); [c.tube([(x, 0, 0), (x, y(x), 0)], [.7], 'g cream') for x in X[::4]]; [c.tube([(a, 0, 0), (b, y(b), 0)], [.4], 'g whip') for a, b in zip(X[::4], X[4::4])]; c.tube([(x, y(x), 0) for x in X], [1.1], 'g mint')
    for i, x in enumerate((-19, -14, -9)): c.hull((x, y(x) + 2.4, 0), slab(2.2, 1.4, 1.8, .4), 'g mustard' if i % 2 else 'g plume'); c.blob((x, y(x) + 5, 0), 1.3, 'g dust2')
    return done(c)


def stall(mat):
    c = canvas(26, 26, 18); c.hull((0, 3, 0), slab(5.4, 3, 3), mat); [c.tube([(x, 0, 2.6), (x, 10, 2.6)], [.5], 'g cream') for x in (-5, 5)]
    for i in range(6): x = -6.6 + 2.2 * i; c.poly([(x, 12, -3), (x + 2.2, 12, -3), (x + 2.2, 9, 5), (x, 9, 5)], mat if i % 2 else 'g cream', normal=(0, .9, .4))
    return done(c)


def booth():
    """Where one gets a ticket: a narrow house with one window, a rubber stamp for a sign, and a barrier."""
    c = canvas(56, 54, 24); c.hull((0, 9, 0), slab(8, 9, 7), 'g mint'); c.hull((0, 10, 7.2), slab(5, 4.4, .5), 'g cream'); c.hull((0, 10, 7.6), slab(3.8, 3.4, .4), 'lamp'); c.hull((0, 5.4, 9), slab(6, .7, 2.2), 'g bake'); c.hull((0, 18.8, 0), slab(10, 1, 9), 'g mustard')
    for i in range(8): x = -10 + 2.5 * i; c.poly([(x, 19, 8), (x + 2.5, 19, 8), (x + 2.5, 15.4, 12.4), (x, 15.4, 12.4)], 'g mustard' if i % 2 else 'g cream', normal=(0, .8, .5))
    c.hull((0, 22.6, 0), drum(3, 4.4, 14), 'g plume'); c.tube([(0, 25, 0), (0, 31, 0)], [1.8], 'g bake'); c.blob((0, 32.4, 0), 3, 'g bake')
    c.tube([(12, 0, 6), (12, 6, 6)], [1], 'g cream'); c.tube([(12, 6, 6), (22, 6, 6)], [.9], 'g mustard'); c.tube([(-13, 0, 4), (-13, 5, 4)], [.8], 'g gold'); c.tube([(-19, 0, 6), (-19, 5, 6)], [.8], 'g gold'); c.tube([(-13, 5, 4), (-16, 3, 5), (-19, 5, 6)], [.6], 'g mint'); return done(c)


def shop(seed, k=1.):
    """A crooked house with a hat on a bracket."""
    c = canvas(34, 40, 24 if seed % 2 else -16); w = 4.6 + .7 * (seed % 3); h = 6 + 1.6 * (seed % 3); T = rot('z', (-1) ** seed * 3); wall = ('g cream', 'g dust2', 'wall')[seed % 3]; c.hull(T @ (0, h, 0), slab(w, h, 4.6), wall, R=T); top = ('slate', 'g plume', 'g jam', 'g mint')[seed % 4]
    roof(c, 0, 2 * h, 0, w + 1.4, 6, 8, top); c.hull((0, 3, 4.8), slab(w * .7, 2.2, .5), 'g black'); [c.blob((x, 2.6, 5.6), (1.2, .9, .8), HATS[(seed + i) % 7]) for i, x in enumerate((-2, 0, 2))]; [c.hull((x, 2 * h - 3, 4.8), slab(1, 1.2, .4), 'lamp') for x in (-2.2, 2.2)]; c.tube([(w, 2 * h - 2, 4), (w + 4, 2 * h - 2, 5)], [.4], 'g black'); q = np.array([w + 4, 2 * h - 6, 5]); c.hull(q, drum(.5, 2.8, 10), HATS[seed % 7]); c.hull(q + (0, 1.8, 0), drum(1.6, 1.6, 10), HATS[seed % 7]); return done(c)


def tophat():
    c = canvas(48, 56, 20); c.hull((0, 1, 0), drum(1, 16, 22), 'g suit'); c.hull((0, 15, 0), drum(13, 10, 22, 12), 'g suit'); c.hull((0, 28.4, 0), drum(.8, 12.2, 22), 'g plume'); c.hull((0, 5.6, 0), drum(1.8, 10.7, 22), 'g mustard'); c.hull((0, 5, 10.2), slab(2.6, 4, 1), 'g mint'); [c.hull((x, 19, 11), slab(1.7, 2.2, 1), 'lamp') for x in (-4.4, 4.4)]; c.tube([(4, 29, -2), (4, 35, -2)], [1.2], 'brick'); return done(c)


def cloud(k=1.):
    """The laugh, while nobody has caught it."""
    c = canvas(64, 34, 0); [c.blob((x, y, z), r, 'g dust2', new=i == 0) for i, (x, y, z, r) in enumerate(((-15, 8, 0, 6), (-6, 12, 0, 8), (6, 11, 1, 8.4), (16, 8, 0, 5.6), (0, 7, 3, 7)))]; img, ox, oy = done(c)
    img = img.copy(); y, x = 14, 25
    for j, row in enumerate((' ##    ## ', '#  #  #  #', '          ', ' ######## ', '  ######  ', '    ##    ')): [img.__setitem__((y + j, x + i), (*hexc('4c4068'), 255)) for i, q in enumerate(row) if q == '#']
    return img, ox, oy


FOLK = ('.hhhhh.', '.hhhhh.', 'hhhhhhh', '.fffff.', '.fkfkf.', '.fffff.', '.fmmmf.', '..fff..', '.ccccc.', 'ccccccc', 'ccccccc', '.ccccc.', '.k...k.')
GLAD = ('.hhhhh.', 'hhhhhhh', '.......', '.fffff.', '.kfffk.', '.fffff.', '.mmmmm.', '.fwwwf.', 'c.ccc.c', 'ccccccc', '.ccccc.', '.ccccc.', 'k.....k')          # the hat has jumped


def folk(i, laughing):
    """Somebody by the road, so small that every pixel is set by hand. The mouth is a line, or it is a bow and the hat flies."""
    hat, coat = (('3c4270', 'd8a02c'), ('d8a02c', '34807c'), ('34807c', '645890'), ('b87830', '385070'))[i % 4]; rows = GLAD if laughing else FOLK; a = np.zeros((15, 9, 4), np.uint8); col = dict(h=hat, c=coat, f='f8d4a8', k='1c1230', m='1c1230' if not laughing else '6c2c50', w='ffffff')
    for y, r in enumerate(rows): [a.__setitem__((y + 1, x + 1), (*hexc(col[q]), 255)) for x, q in enumerate(r) if q != '.']
    m = a[..., 3] > 0; e = ~m & (np.roll(m, 1, 0) | np.roll(m, -1, 0) | np.roll(m, 1, 1) | np.roll(m, -1, 1)); a[e] = (*hexc('2c2440'), 255); return a, 4, 14


def way(): p = [PLACES['ship']]; [p.extend(BEND.get(k, []) + [PLACES[k[1]]]) for k in zip(WAY, WAY[1:])]; return curve(p)


def paint(open_way=True, laughing=False):
    yy, xx = np.mgrid[0:LAND, 0:W].astype(float); s = Map(); n, fine, broad = noise(LAND, W, 60, 4, 61), noise(LAND, W, 7, 2, 9), noise(LAND, W, 110, 3, 23); pick = lambda pal, v: np.array([rgb(c) for c in pal], float)[np.clip(v.astype(int), 0, len(pal) - 1)] / 255
    slope = np.gradient(n, axis=0) * 34 + np.gradient(n, axis=1) * 20; stripe = (np.floor((xx + yy * .55) / 9) % 2) * (.95 if not laughing else 0); s.a = pick(('3c7c60', '58986c', '78b478', '9ccc80', 'c0e08c', 'e4f0ac') if not laughing else ('3c8050', '58a454', '80c45c', 'acdc64', 'd4ec78', 'f4f8a8'), 2.2 - slope + fine * (1 if not laughing else 1.8) + broad * 1.1 + stripe - .6)
    town = np.hypot((xx - 250) * .82, (yy - 74) * 1.1) + (n - .5) * 26 < 62; q = np.floor(xx / 4 + .5 * (np.floor(yy / 3) % 2)) * 7 + np.floor(yy / 3) * 13; s.a[town] = pick(('8c7894', 'a890a4', 'c4acb0', 'dcc8bc'), 1.4 + np.sin(q * 3.7) + fine)[town]; e = town & ~np.roll(town, -1, 0); s.a[e] = rgb('5c4c6c') / 255
    pond = ((xx - 176) / 26) ** 2 + ((yy - 168) / 11) ** 2 + (n - .5) * .7; s.a[pond < 1.25] = rgb('e8dcb0') / 255; m = pond < 1; s.a[m] = pick(('4c94a8', '74bcc0', 'a4dcd0', 'd8f4e4'), fine * 2 + .9 + .8 * np.sin(yy * .9 + 4 * n))[m]                                   # a round pond for rowing in a circle
    way_ = way(); D = np.hypot(xx - way_[:, 0][:, None, None], (yy - way_[:, 1][:, None, None]) * 1.25).min(0)
    for r, c in ((5.4, '5c5068'), (4., 'fff4d0' if open_way else 'c8b898')): s.a[D < r] = rgb(c) / 255
    for x, y in way_[6::10]: s.a[int(y):int(y) + 1, int(x):int(x) + 2] = rgb('d8a850') / 255
    import ship
    img = ship.finish(ship.ship(ship.ORDER, turn=0, words=False)); im = green.Image.fromarray(img).resize((img.shape[1] // 5, img.shape[0] // 5), green.Image.BOX); a = np.array(im); a[..., 3] = np.where(a[..., 3] > 120, 255, 0); m = a[..., 3] > 0; rim = m & ~(np.roll(m, 1, 0) & np.roll(m, -1, 0) & np.roll(m, 1, 1) & np.roll(m, -1, 1)); a[rim, :3] = rgb('2c2440')
    T = [(42, 164, (a, 30, (176 - 14) // 5), .3), (118, 143, booth(), .4), (94, 82, tent(1.06), .4), (52, 98, tent(.62, 'g mint'), .4), (46, 60, coaster(), .3), (*WHEEL, legs(), .3), (246, 82, tophat(), .4)]
    T += [(x, y, stall(m_), .3) for x, y, m_ in ((130, 88, 'g mint'), (24, 118, 'g mustard'), (76, 118, 'g plume'))]
    T += [(x, y, shop(i), .4) for i, (x, y) in enumerate(((214, 74), (282, 72), (204, 46), (236, 40), (270, 42), (296, 100), (222, 128), (264, 126), (304, 54), (292, 132)))]
    T += [(x, y, folk(i, laughing), .3) for i, (x, y) in enumerate(((82, 134), (92, 136), (102, 138), (66, 92), (116, 96), (124, 112), (196, 120), (240, 112), (262, 106), (212, 100), (156, 152), (36, 122)))]
    fixed = [(x, y) for x, y, *_ in T]; r = np.random.default_rng(6); pts = [(16 + 15 * i, 28 + 3 * (i % 2)) for i in range(12)] if not laughing else []; pts = pts or [(16 + 15 * i + r.integers(-3, 4), 27 + r.integers(0, 6)) for i in range(12)]
    for _ in range(1500):
        x, y = int(r.integers(8, 312)), int(r.integers(30, LAND - 10))
        if len(pts) > 46 or min(D[y, x], D[y - 7, x], D[y - 14, x]) < 9 or town[y, x] or min(pond[y, x], pond[y - 12, x]) < 1.6 or any(np.hypot((x - a_) * .8, y - b_) < 15 for a_, b_ in fixed) or x < 128 and 38 < y < 84 or x < 84 and y > 132 or any(np.hypot(x - a_, y - b_) < 11 for a_, b_ in pts): continue
        pts.append((x, y))
    T += [(x, y, tree(i, ('g leaf', 'g deep')[i % 2], .92 if not laughing else .85 + .3 * ((i * 7) % 5) / 5), .35) for i, (x, y) in enumerate(pts)]
    for x, y, t, k in sorted(T, key=lambda t: t[1]): s.put(t, x, y, k)
    ropes = (((94, 46), (52, 72)), ((94, 46), (136, 70)), ((214, 50), (246, 48)), ((246, 48), (284, 52)))                    # bunting: level with a ruler, or as it falls
    for (x0, y0), (x1, y1) in ropes:
        for i in range(29):
            t = i / 28; x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t + (3 if not laughing else 11 + 2 * np.sin(t * 9)) * np.sin(3.1416 * t); X, Y = int(x), int(y); s.a[Y, X] = rgb('4c4068') / 255
            if i % 4 == 2: s.a[Y + 1:Y + 3, X - 1:X + 2] = rgb(('f8cc58', 'fff6dc', '6cc0a8')[i // 4 % 3]) / 255; s.a[Y + 3, X] = rgb(('d8a02c', 'f0dcb4', '34807c')[i // 4 % 3]) / 255
    if not laughing: s.put(cloud(), 250, 34, 0); s.a = s.a * np.array([.93, .96, 1.0])
    else:
        for i in range(90): x, y = int(r.integers(20, 300)), int(r.integers(34, 150)); s.a[y:y + 1 + i % 2, x:x + 2 - i % 2] = rgb(('f8cc58', 'ffffff', '6cc0a8', 'c8bce0')[i % 4]) / 255
        s.glow(94, 70, 50, 'ffe090', .22); s.glow(246, 74, 50, 'ffe090', .22)
    return s.a


FINDS = dict(coaster=("....ooooo.....", "...oYYYYYo....", "..oYPPPPPYo...", "..oYPkkkPYo...", "..oYPPPPPYo...", "..oYPkkPPYo...", "...oYYYYYo....", "....ooooo.....", ".....obo......", ".....obo......", "....oobboo...."),
             mirrors=("....ooooo.....", "..ooYYYYYoo...", ".oYYWWWWWYYo..", ".oYWGGWWGGYo..", "oYWGGWWGGGWYo.", "oYWGWWGGGWWYo.", "oYWWWGGGWWGYo.", ".oYWGGGWWGYo..", ".oYYGGWWGYYo..", "..ooYYYYYoo...", "....ooooo....."))
