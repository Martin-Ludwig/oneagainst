"""The map of The Rounds, painted by art/map.py: one road that comes back to where it began, in the evening, with the ship in its middle.

paint(open_way, oven=True, echo=True): what has been delivered. Without the oven it rains over Crumbly Corner; without the echo nothing answers in the
caves, and there is no light on the second hill. Checkered Hill and Number 44 can be seen from the start and stay shut."""
import numpy as np
import map as green
from cavern import CAVE, crystal
from map import LAND, MATS, W, Map, canvas, crag, curve, done, drum, house, rgb, roof, tree
from raster import Canvas, hexc, rot, slab
from scene import noise
from snow import WINTER, line

MATS |= {k: WINTER[k] for k in ('cream', 'edge', 'crate', 'aqua', 'sun', 'candy', 'coat', 'air', 'soot', 'white', 'wood', 'shawl')} | {k: CAVE[k] for k in ('crystal', 'crystal2', 'lit', 'lit2', 'rock', 'dusk', 'throat')} | {
    'plaster': ([hexc(x) for x in ('6c5470', 'a88c94', 'dcc0a8', 'fce8c4')], .1), 'tiles': ([hexc(x) for x in ('3c2c54', '5c4478', '80649c', 'b094c0')], .1), 'view': ([hexc(x) for x in ('58a8e0', '80c4f0', 'a8dcf8', 'd8f4ff')], 'glow'), 'autumn': ([hexc(x) for x in ('5c3c3c', '946040', 'cc9048', 'f0c870')], .1), 'grove': ([hexc(x) for x in ('1c3c44', '305c50', '54845c', '94b070', 'c8d890')], .1)}
PLACES = dict(ship=(160, 112), corner=(62, 104), caves=(256, 94), hill=(172, 40), house=(116, 164))
STOPS = dict(entrance=(232, 106), water=(276, 122), deep=(290, 82))      # where one can listen
LOOP = [(62, 104), (84, 62), (128, 46), (172, 50), (216, 58), (256, 100), (232, 138), (180, 160), (116, 158), (74, 138)]
SPURS = dict(corner=[(150, 114), (118, 122), (90, 112), (62, 104)], caves=[(172, 114), (204, 120), (230, 108), (256, 100)])
WAY = ['ship', 'corner', 'caves']


def way():
    """The whole round. The two spurs lead from the ship to its first two stops."""
    return curve(LOOP + LOOP[:1])


def bakery(dry):
    c = canvas(56, 58, 26); c.hull((0, 7.4, 0), slab(15, 7.4, 7.4), 'plaster'); roof(c, 0, 14, -1, 16.4, 8, 8, 'tiles'); c.hull((3, 22, -1), slab(2, 5, 2), 'stone'); c.hull((3, 27.4, -1), slab(2.7, .8, 2.7), 'wood')
    for x in (-15, -5, 5, 15): c.hull((x, 6, 7.5), slab(.6, 6, .4), 'tiles')
    for x in (-10, 10): c.hull((x, 3.6, 7.9), slab(3.1, 4.2, .5), 'aqua' if x < 0 else 'candy'); c.hull((x, 5.4, 8.4), slab(1.7, 1.6, .3), 'air'); c.hull((x, 8.4, 9), slab(3.4, .5, 2), 'aqua' if x < 0 else 'candy', R=rot('x', 22)); c.tube([(x + 4 * np.sign(x), 10, 8), (x + 4 * np.sign(x), 9, 12)], [.5], 'soot'); c.blob((x + 4 * np.sign(x), 7, 12), (2.2, 1.5, .8), 'sun')
    c.hull((0, 6, 7.9), slab(3, 2.2, .4), 'air')
    if dry: [c.blob((3 + 1.6 * i, 31 + 4 * i, -1), 1.8 + .7 * i, 'white') for i in range(3)]
    return done(c)


def cloud():
    c = canvas(56, 26, 0); [c.blob((x, y, z), r, 'coat' if y < 9 else 'dusk', new=i == 0) for i, (x, y, z, r) in enumerate(((-14, 8, 0, 6), (-5, 11, 0, 8), (6, 10, 1, 8), (15, 8, 0, 5.4), (0, 7, 3, 6)))]; return done(c)


def cave(sings):
    """A hill with an open mouth, and organ pipes of stone in it."""
    c = canvas(84, 66, 20)
    for x, y, z, r, s in ((0, 10, -8, 24, 2), (-20, 5, -4, 14, 4), (20, 7, -5, 15, 6), (4, 24, -10, 15, 8)): c.hull((x, y, z), crag(s, r, r * .84, r * .7, 24, .12), 'rock')
    c.hull((0, 7, 9), [((0, 0, 1), 1.6), ((0, 0, -1), 6), ((0, -1, 0), 7)] + [((np.cos(a), np.sin(a), 0), 10) for a in np.linspace(0, np.pi, 11)], 'lit2' if sings else 'throat'); [c.tube([(x, 17 - abs(x) * .4, 11), (x, 12 - abs(x) * .2 + abs(x % 4 - 2), 11.4)], [1.5, .5], 'rock') for x in (-7, -3.4, 0, 3.4, 7)]
    for x, z, l, a in ((-15, 9, 11, 14), (-19, 8, 7, 28), (15, 10, 12, -12), (20, 8, 8, -26), (11, 11, 6, -30)): crystal(c, (x, 0, z), rot('z', a), l, 1.7, 'lit' if sings else 'crystal')
    return done(c)


def checkered(state=0):
    """A hill under a tablecloth. state: 0 somebody is having a very long picnic there, 1 a town of ants looks over the edge, 2 both kings have a seat."""
    c = canvas(70, 52, 24); c.blob((0, -4, 0), (25, 17, 17), 'grove'); top = lambda x, z: -4 + 17 * max(1 - (x / 25) ** 2 - (z / 17) ** 2, 0) ** .5
    for i in range(-5, 6):
        for j in range(-4, 5):
            x, z = i * 3.4, j * 3
            if 1 - (x / 25) ** 2 - (z / 17) ** 2 > .32: c.blob((x, top(x, z), z), (2.1, .9, 1.9), 'cream' if (i // 2 + j // 2) % 2 else 'candy', new=False)
    if not state: c.hull((2, 16, 0), slab(3, 2, 2.2, .3), 'wood'); c.tube([(-1, 16, 0), (2, 20.6, 0), (5, 16, 0)], [.6], 'wood'); return done(c)
    c.hull((-5, top(-5, -2) + 2, -2), [((0, 1, 0), 3), ((0, -1, 0), 3), ((0, 0, 1), 2.6), ((.7, 0, -.7), 3.4), ((-1, 0, 0), 5)], 'sun'); c.tube([(-8, 16, -2), (-8, 23, -2)], [.5], 'wood'); c.poly([(-8, 23, -2), (-4, 22, -2), (-8, 20, -2)], 'aqua', normal=(0, 0, 1))
    for x, z, r in ((-13, 3, 2), (-9, 7, 1.7), (-2, 7, 1.8), (-15, -3, 1.7), (3, -6, 1.6)): c.blob((x, top(x, z) + 1.2, z), (r, r * 1.1, r), 'wood')
    if state == 2: c.blob((9, top(9, 1) + 3, 1), (2.7, 3.6, 2.6), 'coat'); c.blob((9.4, top(9, 1) + 7.6, 1), 2.1, 'cream'); [c.tube([(9.4 + d, top(9, 1) + 9, 1.4), (9.4 + d * 1.3, top(9, 1) + 11.6, 1.4)], [.8, .4], 'white', new=d == -1.6) for d in (-1.6, 0, 1.6)]
    else: c.hull((9, top(9, 1) + 2, 1), slab(3, 2, 2.2, .3), 'wood'); c.tube([(6, top(9, 1) + 3, 1), (9, top(9, 1) + 7, 1), (12, top(9, 1) + 3, 1)], [.6], 'wood')
    return done(c)


def flat_crate():
    """Very wide and quite flat. What is in it needs room to both sides."""
    c = canvas(40, 18, -20); c.hull((0, 2.4, 0), slab(14, 2.4, 3.4, .3), 'crate'); [c.hull((x, 2.4, 3.5), slab(.8, 2.4, .4), 'edge') for x in (-12, -4, 4, 12)]; c.hull((0, 5.2, 0), slab(14.4, .5, 3.8), 'edge'); return done(c)


def number(open_=None):
    """One narrow house, and no light in it. open_: False, somebody lives there and has lit the lamps. True: its windows are open at the front and at the back, and one looks through it into the sky."""
    c = canvas(28, 44, 26); c.hull((0, 9, 0), slab(4.4, 9, 4), 'plaster'); roof(c, 0, 18, 0, 5.4, 5, 6, 'tiles'); c.hull((0, 3.4, 4.2), slab(1.5, 3.4, .4), 'shawl'); [c.hull((x, y, 4.2), slab(1.1, 1.3, .4), 'soot') for x, y in ((-2.2, 10), (2.2, 10), (0, 15))]; c.hull((8, 4, 4), slab(.5, 4, .5), 'wood'); c.hull((8, 8.6, 4), slab(2, 1.5, 1.2), 'sun')
    if open_ is not None:
        [c.hull((x, y, 4.5), slab(1.1, 1.3, .4), 'view' if open_ else 'air') for x, y in ((-2.2, 10), (2.2, 10), (0, 15))]
        if open_: [c.hull((x + k * 2., y, 5.2), slab(.6, 1.3, .3), 'shawl', R=rot('y', 50 * k)) for x, y in ((-2.2, 10), (2.2, 10), (0, 15)) for k in (-1, 1)]
        c.hull((-2.6, 23.6, -1), slab(.9, 2.2, .9), 'stone'); c.blob((-3.4, 28, -1), 1.3, 'white'); c.blob((-4.6, 31, -1), 1.7, 'white')
    return done(c)


def hill(lit):
    """The second hill, with a bench, and a lantern once somebody has answered."""
    c = canvas(44, 40, 20); c.blob((0, -3, 0), (17, 12, 11), 'grove'); c.hull((-4, 9.4, 2), slab(3.4, .5, 1.3), 'wood'); c.hull((-4, 11.2, .8), slab(3.4, 1.2, .3), 'wood'); c.tube([(4, 8, 1), (4, 17, 1), (6, 18, 1)], [.7], 'soot'); c.hull((6.4, 15.6, 1), drum(1.6, 1.5, 8), 'air' if lit else 'soot'); return done(c)


def bridge():
    c = canvas(40, 24, 24); pts = [(x, 5 - .022 * x * x, 0) for x in range(-13, 14, 2)]; [c.hull((x, y, 0), slab(1.1, .7, 4), 'wood') for x, y, _ in pts]
    for z in (-4, 4): c.tube([(x, y + 4, z) for x, y, _ in pts], [.6], 'edge'); [c.tube([(x, y, z), (x, y + 4, z)], [.5], 'edge') for x, y, _ in pts[::3]]
    return done(c)


def crate(which):
    """The large one with a bow is the oven, the small one stands on its head so that something may fall out."""
    c = canvas(28, 26, -20); s = 5 if which == 'oven' else 3.6; c.hull((0, s, 0), slab(s, s, s * .8, .3), 'crate'); [c.hull((x * s, s, s * .8), slab(.7, s, .4), 'edge') for x in (-.9, .9)]; c.hull((0, 2 * s, 0), slab(s + .4, .5, s * .8 + .4), 'edge')
    if which == 'oven': c.hull((0, s, 0), slab(1, s + .8, s * .8 + .6), 'aqua'); [c.blob((1.8 * k, 2 * s + 1.6, 1), (1.8, 1.1, 1), 'aqua') for k in (-1, 1)]
    else: c.hull((0, s, s * .8 + .3), slab(1.3, 1.3, .3), 'crystal')
    return done(c)


def lamp():
    c = canvas(16, 26, 0); c.tube([(0, 0, 0), (0, 12, 0)], [.8], 'soot'); c.hull((0, 13.4, 0), drum(1.7, 1.6, 8, 2), 'air'); c.hull((0, 15.6, 0), drum(.6, 2.2, 8, .6), 'soot'); return done(c)


def ringed(s, x, y, r, col='b0fcec'):
    """The place where something was called once."""
    yy, xx = np.mgrid[0:LAND, 0:W]; d = np.hypot(xx - x, (yy - y) * 1.9); [s.a.__setitem__(np.abs(d - q) < .75, s.a[np.abs(d - q) < .75] * .35 + rgb(col) / 255 * .65) for q in (r, r - 3.4)]


def paint(open_way=True, oven=False, echo=False, picnic=0, view=None):
    """view: None, nobody has knocked at Number 44 yet. False: the crate has come, and there is only fog behind the house. True: the windows are open."""
    yy, xx = np.mgrid[0:LAND, 0:W].astype(float); s = Map(); n, fine, broad = noise(LAND, W, 60, 4, 53), noise(LAND, W, 7, 2, 8), noise(LAND, W, 110, 3, 19); pick = lambda pal, v: np.array([rgb(c) for c in pal], float)[np.clip(v.astype(int), 0, len(pal) - 1)] / 255
    slope = np.gradient(n, axis=0) * 40 + np.gradient(n, axis=1) * 24; s.a = pick(('3c5c58', '547858', '749060', '9cac68', 'c8c47c', 'ecd898'), 2.6 - slope * 1.2 + fine * 1.3 + broad * 1.7 - .9)
    fields = np.floor((xx + 14 * n) / 22) * 7 + np.floor((yy * 1.3 + 12 * broad) / 20) * 13; f = (np.sin(fields * 3.7) > .55) & (n > .42); s.a[f] = pick(('b08850', 'd0a45c', 'ecc878'), 1.5 + np.sin((xx + yy * .5) * 1.6) + fine)[f]           # stubble, in rows
    river = curve([(300, 18), (286, 50), (292, 92), (268, 122), (276, 150), (252, 176), (262, 200)]); d = np.hypot(xx - river[:, 0][:, None, None], yy - river[:, 1][:, None, None]).min(0); w = 6 + 2 * n; s.a[d < w + 1.6] = rgb('54483c') / 255; m = d < w; s.a[m] = pick(('3c6c9c', '5890b4', '88bccc', 'f0d0a8'), fine * 2.4 + .8 * np.sin(yy / 2.6 + 5 * n))[m]
    wet = np.hypot((xx - 62) * .6, yy - 104) + (n - .5) * 16 < 24
    if not oven: s.a[wet] = s.a[wet] * .52 + np.array([.18, .24, .42]) * .62; pud = wet & (fine > .60); s.a[pud] = rgb('8cacd4') / 255
    way_ = way(); ds = lambda p: np.hypot(xx - p[:, 0][:, None, None], (yy - p[:, 1][:, None, None]) * 1.25).min(0); D = ds(way_)
    for r, c in ((5.4, '5c4850'), (4.2, 'b89878')): s.a[D < r] = rgb(c) / 255
    m = D < 4.2; s.a[m & (fine > .58)] = rgb('d0b490') / 255; s.a[(D > 2) & (D < 2.7)] = rgb('94745c') / 255                                                              # a road with the ruts of wheels
    for k, p in SPURS.items():
        q = curve(p); e = ds(q); done_ = oven if k == 'corner' else echo
        for r, c in ((4.8, '5c4850'), (3.4, 'fff0c8' if open_way else 'b89878')): s.a[e < r] = rgb(c) / 255
        for x, y in q[8::11]: s.a[int(y):int(y) + 1, int(x):int(x) + 2] = rgb('d8a860') / 255
    for p, k in ((LOOP[2:4], .5), (LOOP[7:9], .5))[1 if picnic else 0:]: q = curve(p); e = ds(q); m = (e < 4.2); s.a[m] = s.a[m] * .62                                                          # not open yet
    for q in STOPS.values(): ringed(s, *q, 8.5)
    import ship
    img = ship.finish(ship.ship(ship.ORDER, turn=0, words=False)); im = green.Image.fromarray(img).resize((img.shape[1] // 5, img.shape[0] // 5), green.Image.BOX); a = np.array(im); a[..., 3] = np.where(a[..., 3] > 120, 255, 0); m = a[..., 3] > 0; rim = m & ~(np.roll(m, 1, 0) & np.roll(m, -1, 0) & np.roll(m, 1, 1) & np.roll(m, -1, 1)); a[rim, :3] = rgb('2c2440')
    T = [(158, 116, (a, 30, (176 - 14) // 5), .3), (60, 104, bakery(oven), .4), (256, 92, cave(echo), .4), (174, 44, checkered(picnic), .3), (112, 160, number(view), .4), (206, 90, hill(echo), .3), (272, 140, bridge(), .3)]
    fixed = [(x, y) for x, y, *_ in T] + [(191, 127)]
    if not oven: T.append((184, 126, crate('oven'), .4))
    if not echo: T.append((198, 128, crate('echo'), .4))
    T += [(x, y, lamp(), .2) for x, y in ((92, 118), (212, 124), (40, 122), (140, 134))] + [(x, y, house('plaster', t, a_), .4) for x, y, t, a_ in ((30, 70, 'tiles', 20), (300, 160, 'tiles', -20), (206, 176, 'tiles', 24))]
    r = np.random.default_rng(11); pts = []
    for _ in range(2600):
        x, y = int(r.integers(4, 316)), int(r.integers(16, LAND - 8))
        if D[min(y, LAND - 1), x] < 10 or d[min(y, LAND - 1), x] < 11 or any(ds_ < 10 for ds_ in [np.hypot(np.array(curve(p))[:, 0] - x, np.array(curve(p))[:, 1] - y).min() for p in SPURS.values()]) or any(np.hypot((x - q[0]) * .7, y - q[1]) < 19 for q in fixed) or 0 < y - 104 < 26 and 34 < x < 98 or any(np.hypot(x - q[0], y - q[1]) < 12 for q in T[7:]) or any(np.hypot(x - q[0], y - q[1]) < 14 for q in STOPS.values()) or any(np.hypot(x - a, y - b) < 9 for a, b in pts) or broad[y, x] < .47 or len(pts) > 74: continue
        pts.append((x, y))
    T += [(x, y, tree(i, ('grove', 'grove', 'autumn')[i % 3]), .35) for i, (x, y) in enumerate(pts)]
    for x, y, t, k in sorted(T, key=lambda t: t[1]): s.put(t, x, y, k)
    if not oven:                                                                                                                                      # one cloud, and it stands over one house only
        for i in range(34): x, y = 40 + (i * 37) % 46, 66 + (i * 23) % 40; [s.a.__setitem__((y + j, x - j // 3), s.a[y + j, x - j // 3] * .4 + rgb('c8dcf8') / 255 * .6) for j in range(5)]
        s.put(cloud(), 62, 74, 0)
    def fog(banks):
        for i, (x, y, w, h) in enumerate(banks):
            q = ((xx - x) / w) ** 2 + ((yy - y - 1.4 * np.sin(xx / 4 + i)) / h) ** 2 + .5 * (fine - .5); m = q < 1; s.a[m] = s.a[m] * .22 + rgb('ece8f0') / 255 * .78; e = m & (yy < y - .3 * h + 1.6 * np.sin(xx / 3.1 + i)); s.a[e] = s.a[e] * .4 + .6
    if view is False: fog(((86, 147, 18, 6), (136, 144, 22, 6), (110, 137, 22, 7), (76, 156, 10, 4), (148, 154, 11, 4))); s.put(number(False), 112, 160, 0); s.put(flat_crate(), 138, 172, .4)     # it lies on both sides of the house and never in front of its face
    if view:                                                                                                                                          # the fog has moved aside, and between its banks one looks into the sky. Far away in it there is one white dot
        m = ((xx - 112) / 25) ** 2 + ((yy - 139) / 13) ** 2 < 1; k = np.clip((yy - 127) / 17, 0, 1); s.a[m] = (rgb('58a8e0') / 255 * (1 - k[..., None]) + rgb('fff0c8') / 255 * k[..., None])[m]; e = m & (yy > 142 - 1.8 * np.cos(xx / 4)); s.a[e] = rgb('8cb4bc') / 255; e = m & (yy > 146 - 1.6 * np.cos(xx / 5 + 1)); s.a[e] = rgb('6c9c84') / 255; s.a[139:141, 124:126] = 1
        fog(((88, 139, 10, 9), (137, 140, 11, 9), (92, 128, 9, 5), (129, 127, 8, 4), (112, 125, 13, 3.4), (84, 150, 14, 4), (140, 151, 15, 4), (112, 151, 26, 3))); s.put(number(True), 112, 160, 0)
    evening = np.interp(yy + (xx - 160) * .12, [0, LAND], [1.0, .80])[..., None]; s.a = s.a * evening * np.array([1.0, .93, .95])
    for x, y in ((92, 104), (212, 110), (40, 108), (140, 120)): s.glow(x, y, 15, 'ffc070', .40)
    s.glow(60, 100, 26, 'ffb860', .30 if not oven else .50); s.glow(158, 106, 30, 'ffc880', .22)
    if view is not None: s.glow(112, 148, 20 if not view else 34, 'ffd890' if not view else 'c8ecff', .35)
    if echo: s.glow(256, 88, 34, '70f0dc', .50); s.glow(212, 74, 16, 'ffd070', .60); [ringed(s, 256, 92, q, '90f4e0') for q in (42,)]
    return s.a


# Two signs at one door. Where one can listen, the game draws the rings.
FINDS = dict(signs=("...oooooooo...", "..oPPPkPPPPo..", ".oPPkkkPPPPo..", "..oPPPkPPPPo..", "...ooooooooo..", "...ooooooooo..", "..oFFFFkFFFFo.", "..oFFFkkkFFFo.", "...ooooooooo..", ".....obbo.....", "......oo......"),
             mainstreet=(".ooooooooooo..", "oPPPPPPPPPPPo.", "oPkkPkkkPkPPo.", "oPPPPPPPPPPPo.", ".ooooooooooo..", "...obo.obo....", "...obo.obo....", ".oFobo.oboFFo.", "oFFFoo.oooFFFo", ".ooo......ooo."))
