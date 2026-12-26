"""The map of Whitecap, painted by art/map.py: a seaside resort under snow, and in the end one house of glass that stays green.

paint(open_way, stamps=n, glass=True): n of the three stamps still hold on the crate, glass shows the time after the finale."""
import numpy as np
import map as green
import snowfolk, summerbox
from map import LAND, MATS, W, Map, canvas, crag, curve, disc, done, drum, rgb
from raster import Canvas, bezier, hexc, rot, slab
from scene import noise
from snow import WINTER

MATS |= {k: WINTER[k] for k in ('snow', 'post', 'carrot', 'aqua', 'sun', 'candy', 'coat', 'wool', 'shawl', 'cream', 'edge', 'crate', 'ice', 'deep', 'red', 'air', 'soot', 'white', 'void', 'wood', 'brass')} | {'grass': WINTER['green'], 'fir': ([hexc(x) for x in ('1c3c4c', '2c5c60', '447c74', '84b4a4')], .1)}
PLACES = dict(ship=(38, 150), promenade=(76, 146), doors=(98, 82), market=(184, 100), july=(272, 112), square=(196, 158), parlour=(130, 154))
WAY = ['ship', 'promenade', (92, 126), 'doors', (134, 78), 'market', (226, 98), 'july', (254, 142), 'square']


def way(): return curve([PLACES.get(q, q) if isinstance(q, str) else q for q in WAY])


def door(mat, s=1., yaw=-24):
    c = canvas(34, 40, yaw); c.hull((0, 1, 2), slab(7 * s, 1, 5 * s), 'stone')
    for x in (-5.6, 5.6): c.hull((x * s, 9 * s, 0), slab(1.2 * s, 9 * s, 1.6), 'white')
    c.hull((0, 9 * s, .2), slab(4.6 * s, 8.6 * s, .8), mat); c.hull((0, 18.6 * s, 0), slab(7 * s, 1.4 * s, 2), 'white'); c.hull((0, 21 * s, 0), crag(3, 7.6 * s, 2.6 * s, 3, 18, .08), 'snow'); c.blob((3 * s, 8.4 * s, 1.6), .9, 'brass'); c.hull((0, 2.2, 6 * s), slab(4 * s, .5, 2, .1), 'edge'); return done(c)


def stall(mat, seed):
    c = canvas(44, 38, -24); c.hull((0, 4, 0), slab(10, 4, 5), 'wood'); c.hull((0, 8.6, 1), slab(11, .7, 6), 'edge'); [c.tube([(x, 9, 6), (x, 15, 6)], [.8], 'wood') for x in (-10, 10)]
    for i in range(6): c.tube([(-8 + 3.2 * i, 10.6, 1), (-7.4 + 3.2 * i, 9.6, 6)], [1.3, .6], 'carrot')
    for i in range(7): x = -10.5 + 3.5 * i; c.hull((x, 17, 2), slab(1.75, 1.2, 7.4), mat if i % 2 else 'cream', R=rot('x', 14))
    c.hull((0, 19.6, 0), crag(seed, 12, 3.4, 7.4, 22, .07), 'snow'); return done(c)


def lamp():
    c = canvas(20, 34, 0); c.tube([(0, 0, 0), (0, 17, 0), (4, 18, 0)], [.9], 'soot'); c.hull((4.4, 14.6, 0), drum(2, 1.8, 8, 2.2), 'air'); c.blob((4.4, 18.6, 0), (3, 1.6, 2.6), 'snow'); return done(c)


def shade(mat, seed):
    c = canvas(34, 34, 20); c.tube([(0, 0, 0), (0, 14, 0)], [.8], 'wood'); n = 8; top = np.array([0, 18, 0])
    rim = [np.array([9.4 * np.cos(a), 13, 9.4 * np.sin(a)]) for a in np.arange(n) * 2 * np.pi / n]; [c.poly([top, rim[i], rim[(i + 1) % n]], mat if i % 2 else 'cream', normal=(np.cos((i + .5) * .785), 1, np.sin((i + .5) * .785))) for i in range(n)]
    c.hull((0, 18, 0), crag(seed, 6, 2.6, 6, 18, .08), 'snow'); c.hull((8, 1, 7), slab(5, .7, 2.6, .2), 'aqua' if seed % 2 else 'candy', R=rot('y', 20)); return done(c)


def hut(mat):
    c = canvas(26, 34, 20)
    for i in range(5): c.hull((-4 + 2 * i, 6, 0), slab(1, 6, 4, .1), mat if i % 2 == 0 else 'cream')
    c.hull((0, 5, 4.2), slab(2, 4.4, .4), 'soot'); [c.hull((2.6 * s, 13.6, 0), slab(3.4, .9, 5, .2), 'snow', R=rot('z', -36 * s)) for s in (-1, 1)]; return done(c)


def slide():
    c = canvas(54, 44, 0)
    for z in (-2, 2): c.tube([(-14, 0, z), (-14, 21, z)], [.8], 'iron')
    [c.tube([(-14, y, -2), (-14, y, 2)], [.6], 'iron') for y in (4, 8, 12, 16)]; c.tube(bezier([(-13, 21, 0), (-4, 20, 0), (-4, 10, 0), (3, 10, 0), (9, 9, 0), (12, 3, 0)], 16), [2], 'sun'); c.tube([(2, 0, 0), (2, 9, 0)], [.7], 'iron'); c.hull((15, 2, 0), crag(5, 8, 4, 6, 20, .08), 'snow'); return done(c)


def caught():
    c = canvas(28, 40, 10)
    for i in range(6): a = i * 1.05; c.hull((5 * np.cos(a), 4, 3.4 * np.sin(a)), [(rot('y', t) @ np.array([1, .2, 0]), 2) for t in np.arange(5) * 72] + [((0, 1, 0), 7), ((0, -1, 0), 4)], 'ice' if i % 2 else 'deep', R=rot('z', -16 * np.cos(a)))
    c.tube([(0, 6, 0), (1, 14, 0), (0, 19, 0)], [1.8, 1], 'ice'); o = np.array([0, 23, 0]); [c.tube([o + 4.6 * np.array([np.cos(b) * np.cos(a), np.sin(b), np.cos(b) * np.sin(a)]) for b in np.linspace(-1.4, 1.4, 7)], [.5, 2.6, .5], ('candy', 'cream', 'sun', 'cream', 'aqua', 'cream')[i]) for i, a in enumerate(np.arange(6) * 1.05)]; return done(c)


def glasshouse(warm):
    """Before: one tired palm behind frosted glass. After: summer up to the roof, and the snow around it has gone."""
    c = canvas(62, 54, 18); c.hull((0, 1.4, 0), slab(17, 1.4, 11), 'stone')
    if warm:
        for i in range(16): a = i * 2.4; r = 3 + .7 * i; c.blob((r * np.cos(a), 8 + (i * 5) % 11, .6 * r * np.sin(a)), 4.4, ('grass', 'leaf', 'fresh')[i % 3] if 'fresh' in MATS else 'grass')
        [c.blob((x, y, 9), 1.5, m) for x, y, m in ((-10, 9, 'candy'), (-3, 13, 'sun'), (6, 8, 'candy'), (11, 13, 'sun'))]
    else: c.blob((0, 8, 0), (14, 7, 8), 'grass'); c.blob((2, 13, 0), (8, 5, 6), 'leaf')
    c.tube([(0, 3, 0), (1, 12, 0), (0, 22 if warm else 18, 0)], [1.1], 'bark'); [c.tube([(0, 21 if warm else 18, 0), (5 * np.cos(a), 23 if warm else 17, 4 * np.sin(a)), (9 * np.cos(a), 19 if warm else 11, 7 * np.sin(a))], [1.3, .5], 'leaf') for a in np.arange(7) * .9]
    for x in np.linspace(-16, 16, 6): c.tube([(x, 2, 10), (x, 15, 10), (x * .7, 23, 6), (x * .5, 26, 0)], [.6], 'white')
    for y, x, z in ((9, 16, 10), (15.6, 16.4, 10)): c.tube([(-x, y, z), (x, y, z), (x, y, -z)], [.7], 'white')
    for z in (-10, 0): c.tube([(16, 2, z), (16, 15, z), (11, 24, z * .6)], [.6], 'white')
    c.tube([(-8.6, 26, 0), (8.6, 26, 0)], [.9], 'white')
    if not warm: c.hull((0, 27, 0), crag(5, 9, 2.4, 6, 18, .1), 'snow')
    return done(c)


def parlour():
    """The ice cream parlour is open and sells hot soup."""
    c = canvas(48, 60, 20); c.hull((0, 7, 0), slab(11, 7, 8), 'candy'); c.hull((-4, 6, 8.4), slab(2.6, 5.6, .5), 'white'); c.hull((4.6, 8, 8.4), slab(4, 3, .5), 'air')
    for i in range(7): c.hull((-10.5 + 3.5 * i, 13.4, 9.6), slab(1.75, .7, 3), 'aqua' if i % 2 else 'cream', R=rot('x', 20))
    c.hull((0, 16, 0), crag(6, 13, 3.6, 10, 22, .07), 'snow'); c.hull((0, 22, 0), drum(5, 1, 12, 4.6), 'crate'); c.blob((0, 29, 0), (5.4, 4.4, 5.4), 'candy'); c.blob((0, 34, 0), (4.4, 3.8, 4.4), 'cream'); c.blob((.4, 38.4, 0), 1.5, 'carrot'); return done(c)


def person(who, k=.36, wave=1.):
    c = canvas(34, 40, 0); snowfolk.body(c, (0, 0, 0), rot('y', -70), who, k, wave); img = c.finish(WINTER, front=1)[0]; return img, c.ox, c.h - c.oy


def fir(seed):
    c = canvas(22, 30); c.tube([(0, 0, 0), (0, 5, 0)], [1.2], 'bark')
    for y, r in ((5, 6), (9.6, 4.8), (14, 3.2)): c.hull((0, y + 1.6, 0), drum(2.4, r, 9, r * .3), 'fir', R=rot('y', 20 * seed)); c.hull((.4, y + 3.2, 0), drum(1.1, r * .72, 9, r * .3), 'snow')
    return done(c)


def crate(stamps):
    c = Canvas(40, 34, 20, 6, yaw=-20, pitch=30); c.world = np.eye(3) * .38; c.stretched = True; c.hull((0, 18, 0), slab(31, 18, 22, 1), 'crate'); c.hull((0, 37, 0), slab(33, 2, 24, .8), 'crate'); [c.hull((x, 18, 21), slab(3, 18, 2.4, .4), 'edge') for x in (-28, 28)]; c.hull((0, 34, 23), slab(32, 1.6, 1.6, .3), 'edge'); [c.blob((x, 40, z), (3.4, 1, 3.4), 'soot') for x in (-14, 2, 18) for z in (-9, 9)]; img = c.finish(WINTER, front=1)[0]
    for i in range(3):                                                                                           # the stamps are painted by hand, for on a map they are three pixels wide
        x, y = 10 + 6 * i, 20 + 1 * i; img[y:y + 5, x:x + 5, :3] = rgb('fff4dc'); img[y + 1:y + 4, x + 1:x + 4, :3] = rgb('dc3040') if i < stamps else rgb('ecd0a0')
    return img, 20, 28


def snail_mark():
    """The post cap, stuck on a stick: here he has been."""
    c = canvas(20, 24, 20); c.tube([(0, 0, 0), (0, 9, 0)], [.8], 'wood'); c.hull((0, 10, 0), drum(1.4, 4, 12, 4.6), 'night'); c.hull((0, 12, 0), drum(1, 5.4, 12), 'night'); c.hull((3.6, 9.4, 1), slab(2.4, .5, 3), 'soot'); c.blob((4, 11, 1.4), 1, 'brass'); return done(c)


def paint(open_way=False, stamps=3, glass=False):
    yy, xx = np.mgrid[0:LAND, 0:W].astype(float); s = Map(); n, fine, broad = noise(LAND, W, 60, 4, 23), noise(LAND, W, 7, 2, 8), noise(LAND, W, 110, 3, 9); path = way()
    pick = lambda pal, v: np.array([hexc(c) for c in pal], float)[np.clip(v.astype(int), 0, len(pal) - 1)] / 255
    coast = 178 - 16 * np.sin(xx / 44) * 0 + 9 * np.sin(xx / 31 + 1) + (n - .5) * 22 - 78 * np.clip((xx - 262) / 58, 0, 1) ** 1.6; sea = yy > coast                                     # the sea has stopped along the lower edge
    slope = np.gradient(gauss2(n), axis=0) * 34 + np.gradient(gauss2(n), axis=1) * 20; s.a = pick(('7c98cc', '94b0de', 'aec6ea', 'c6daf4', 'dcecfc', 'f0f8ff'), 2.9 - slope * 1.5 + fine * 1.1 + broad * 1.4 - .9)
    s.a[sea] = pick(('4c8cb4', '64a8c8', '84c4d8', 'a8dce8', 'd0f0f4'), n * 3 + fine * 1.6 + .5 * np.sin(yy / 2.4 + 4 * n))[sea]
    r = np.random.default_rng(3)
    for _ in range(16):                                                                                                                                         # cracks and waves that stand still
        x, y = r.uniform(6, 310), r.uniform(110, 194)
        for i in range(int(r.uniform(10, 26))): a, b = int(x + i), int(y + 1.6 * np.sin(i / 3.)); 0 <= a < W and 0 <= b < LAND and sea[b, a] and s.a.__setitem__((b, a), rgb('f4ffff') / 255)
    for d, c in ((3, 'e8f8ff'), (5, '6c98c4')): m = sea & ~np.roll(sea, d, 0); s.a[m] = rgb(c) / 255 if d == 3 else s.a[m]
    m = sea & (yy < coast + 2.4); s.a[m] = rgb('ffffff') / 255; m = ~sea & (yy > coast - 2); s.a[m] = rgb('6c88bc') / 255
    town = np.hypot((xx - 188) * .62, yy - 128 + 0) + (n - .5) * 16 < 33; t = ((xx + (yy // 4 % 2) * 4) % 8 < 1) | (yy % 4 < 1); v = pick(('6c78a8', '8490bc', '9ca8cc', 'b4c0dc'), fine * 3 + n * 1.4 - .2) if not glass else pick(('8c7c90', 'ac9898', 'c8b4a4', 'e4d4b8'), fine * 3 + n * 1.4 - .2); v[t] *= .9; cover_ = noise(LAND, W, 24, 3, 31) > (.56 if not glass else .74); s.a[town & ~cover_] = v[town & ~cover_]          # the stones of the market
    pool = (np.abs(xx - 276) < 22 - .4 * (yy - 126)) & (yy > 122) & (yy < 134) & ~sea; s.a[pool] = pick(('3c90b0', '54acc4', '7cc8d4'), fine * 3)[pool]; e = np.roll(pool, 1, 0) & ~pool | np.roll(pool, -1, 0) & ~pool; s.a[e] = rgb('f4ffff') / 255
    if glass:                                                                                                                                                     # around the house of glass the ground is green, for ever
        e = np.hypot((xx - 290) * .74, yy - 76) + (fine - .5) * 9; m = e < 19; s.a[m] = pick(('2c6c48', '4c9448', '84bc50', 'c4dc70'), fine * 2.6 + n * 1.6 - .3)[m]; m = (e >= 19) & (e < 22); s.a[m] = rgb('b09c84') / 255
    for rr, c in ((4.8, '7088c0'), (3.4, 'f4faff' if open_way else 'a8bce0')): m = np.hypot(xx - path[:, 0][:, None, None], (yy - path[:, 1][:, None, None]) * 1.25).min(0) < rr; s.a[m] = rgb(c) / 255
    for i, (x, y) in enumerate(path[6::9]): a, b = int(x + 1.4 * (-1) ** i), int(y); s.a[b:b + 1, a:a + 2] = rgb('8ca4d4' if open_way else '7c90bc') / 255
    trail = curve([(74, 143), (52, 135), (26, 122), (28, 106), (46, 98), (64, 90), (60, 70), (92, 48), (150, 50), (196, 62), (238, 54), (262, 70), (312, 52)])                 # a silver line leads away from the crate, before anybody has fought
    for x, y in trail: a, b = int(x), int(y); s.a[b + 1, a] = rgb('8ca4cc') / 255; s.a[b, a] = rgb('e4f0f8') / 255
    for x, y in trail[14::30]: a, b = int(x), int(y); s.a[b - 1:b + 2, a] = s.a[b, a - 1:a + 2] = 1.; s.a[b - 2, a] = s.a[b, a + 2] = rgb('dcecfc') / 255                                     # and glints here and there
    import ship
    img = ship.finish(ship.ship(ship.ORDER, turn=0, words=False)); im = green.Image.fromarray(img).resize((img.shape[1] // 5, img.shape[0] // 5), green.Image.BOX); a = np.array(im); a[..., 3] = np.where(a[..., 3] > 120, 255, 0); m = a[..., 3] > 0; rim = m & ~(np.roll(m, 1, 0) & np.roll(m, -1, 0) & np.roll(m, 1, 1) & np.roll(m, -1, 1)); a[rim, :3] = rgb('2c2440')
    T = [(34, 164, (a, 30, (176 - 14) // 5), .3)]
    if not glass: T.append((76, 142, crate(stamps), .4))
    cols = ('sun', 'aqua', 'candy', 'grass', 'coat', 'post', 'cream', 'wool')
    for i in range(9): q = i / 8; T.append((60 + 88 * q, 74 - 40 * q + 5 * np.sin(i * 1.7), door(cols[i % 8], 1.0 - .55 * q, -20), .4))                         # every colour, as far as the hills
    for i, (x, y) in enumerate(((78, 92), (118, 88), (56, 88))): T.append((x, y, door(cols[(i * 3 + 1) % 8], .95, -28), .4))
    T += [(168, 90, stall('wool', 1), .4), (204, 92, stall('shawl', 2), .4), (152, 112, stall('aqua', 3), .4), (224, 116, stall('shawl', 4), .4), (186, 84, lamp(), .2), (164, 128, lamp(), .2), (216, 134, lamp(), .2), (AXLE[0], AXLE[1] + 15, stick(), .3), (130, 146, parlour(), .4), (196, 142, person(1), .4)]
    T += [(290, 82, glasshouse(glass), .4), (252, 128, shade('aqua', 1), .4), (300, 114, shade('candy', 2), .4), (238, 158, shade('sun', 3), .4), (252, 88, slide(), .3), (278, 128, caught(), .2)] + [(x, y, hut(m_), .4) for x, y, m_ in ((246, 118, 'candy'), (258, 114, 'sun'), (308, 98, 'aqua'))]
    T += [(x, y, person(w, .3), .4) for x, y, w in ((96, 144, 0), (106, 146, 2), (115, 143, 4), (174, 118, 3), (206, 110, 5), (110, 98, 1))] + [(28, 108, snail_mark(), .3)]
    fr = np.random.default_rng(7); pts = []
    for _ in range(3000):
        x, y = int(fr.integers(4, 316)), int(fr.integers(20, 172))
        if sea[min(y + 3, LAND - 1), x] or np.hypot(path[:, 0] - x, path[:, 1] - y).min() < 12 or np.hypot(trail[:, 0] - x, trail[:, 1] - y).min() < 8 or any(np.hypot((x - q[0]) * .8, y - q[1]) < 17 for q in T) or any(np.hypot(x - a, y - b) < 9 for a, b in pts) or broad[y, x] < .5 or town[y, x] or np.hypot((x - 34) * .5, y - 150) < 20: continue
        pts.append((x, y))
    T += [(x, y, fir(i), .35) for i, (x, y) in enumerate(pts)]
    for x, y, t, d in sorted(T, key=lambda t: t[1]): s.put(t, x, y, d)
    for x, y in ((191, 72), (169, 116), (221, 122)): s.glow(x, y, 9, 'ffd890', .30)
    s.glow(290, 66, 24, 'c8ff98', .14 if not glass else .42)
    if not glass: s.glow(76, 134, 13, 'ffd890', .12)
    top = np.clip(1 - yy / 30, 0, 1)[..., None] * .7; s.a = s.a * (1 - top) + np.array([.86, .90, .97]) * top; return s.a


AXLE = (118, 106)


def wheel(turn):
    """A pinwheel from the beach. Somebody stuck it into the snow, and it still turns."""
    c = Canvas(28, 28, 14, 14, yaw=12, pitch=6); a = np.radians(turn * 90 / 90)
    for i in range(4):
        q = a + i * np.pi / 2; d, n = np.array([np.cos(q), np.sin(q), 0]), np.array([-np.sin(q), np.cos(q), 0]); c.poly([d * .5, d * 9.5, d * 6.5 + n * 5.5], ('sun', 'aqua')[i % 2], normal=(.2, .5 - .2 * (i % 2), .8), new=True)
    c.blob((0, 0, 1), 1.7, 'brass'); return c.finish(WINTER, front=1)[0]


def stick():
    c = canvas(12, 26, 0); c.tube([(0, 0, 0), (0, 15, 0)], [.8], 'wood'); c.blob((0, .6, 0), (4, 1.6, 3), 'snow'); return done(c)


def gauss2(a):
    from scipy.ndimage import gaussian_filter
    return gaussian_filter(a, 3)


FINDS = dict(                                                                  # what lies by the road, looked at once
    doormat=("..............", ".oooooooooooo.", "obBbBbBbBbBbo.", "oBbbbbbbbbbBo.", "obbPbPbPbPbbo.", "oBbPPbbPPbbBo.", "obbPbPbPbPbbo.", "oBbbbbbbbbbBo.", "obBbBbBbBbBbo.", ".oooooooooooo.", ".............."),
    towels=("..............", "...oooooooo...", "..oWWWWWWWWo..", "..oSSSSSSSSo..", ".oooooooooooo.", ".oWWWWWWWWWWo.", ".oGGGGGGGGGGo.", "oooooooooooooo", "oWWWWWWWWWWWWo", "oYYYYYYYYYYYYo", ".oooooooooooo."),
    parlour=("....W....W....", ".....W....W...", "....W....W....", "...oooooooo...", "..oFFYYFFYFo..", "..oooooooooo..", "...oPbPbPbo...", "....oPbPbo....", ".....oPbo.....", "......oo......", ".............."),
    silver=("..............", "..............", ".........oooo.", ".....ooooSWSo.", "...ooSSWWSooo.", "..oSSWSoooo...", ".oSWSoo...W...", ".oSSo....WWW..", ".oSWSoo...W...", "..ooSSSo......", "....oooo......"))
