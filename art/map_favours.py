"""The map of the three favours, painted by art/map.py: a hall that hangs on a branch and swings, a cube of doors on a meadow, and a harbour that lacks its pier.

paint(open_way, step). step 1: the hall, all else is mist, 2: the meadow and the cube, 3: the harbour without its pier, 4: the pier stands."""
import numpy as np
import map as green
from clock import disc, drum
from map import LAND, MATS, PITCH, W, Map, curve, done as cut, rgb
from raster import Canvas, hexc, rot, slab
from scene import noise

R = lambda *c: [hexc(x) for x in c]
MATS |= {'v gold': (R('84501c', 'c88c2c', 'f4cc50', 'fff4ac'), .35), 'v wall': (R('2c5464', '44808c', '74b0ac', 'b4dcc8'), .06), 'v roof': (R('3c2450', '643c78', '945ca4', 'c494cc'), .1), 'v wood': (R('3c2834', '6c4840', 'a07454', 'd4a878'), .06), 'v lamp': (R('f0983c', 'fcc858', 'ffeaa0', 'ffffff'), 'glow'), 'v paper': (R('b4a08c', 'e0d0b0', 'fcf4dc', 'ffffff'), .04), 'v dark': (R('1c1830', '30284c', '4c4068'), .1), 'v stone': (R('4c5878', '7c8cac', 'b4c4d4', 'ecf4f8'), .06), 'v teal': (R('1c4c58', '2c7480', '5ca8a8', 'a4dcd0'), .1), 'v plum': (R('4c2c64', '7c5098', 'ac84c4', 'dcc0ec'), .1), 'v oran': (R('8c4c20', 'd08038', 'f4b868', 'fce4b0'), .1), 'v cream': (R('b09880', 'e4d0ac', 'fcf0d4', 'ffffff'), .05), 'v leaf': (R('5c6c24', '8c9c30', 'c4c444', 'f0ec84'), .06)}
PLACES = dict(postboat=(26, 172), notewall=(68, 174), signs=(108, 164), cheapfloor=(150, 168), chair=(188, 152), gallery=(230, 162), blanket=(270, 154), outerdoors=(294, 114), doorsign=(254, 102), innercell=(214, 90), pearsign=(174, 98), pier=(132, 94))
UNTIL = {1: 'gallery', 2: 'innercell', 3: 'pier', 4: 'pier'}; ORDER = list(PLACES)


AXLE = (108, 135)
FINDS = {}                                                                     # all that lies there is painted on the map


def wheel(turn):
    """A paper pinwheel on top of the signs."""
    c = Canvas(28, 28, 14, 14, yaw=12, pitch=6)
    for i in range(4):
        q = np.radians(turn) + i * np.pi / 2; d, k = np.array([np.cos(q), np.sin(q), 0]), np.array([-np.sin(q), np.cos(q), 0])
        c.poly([d * 1.2 - k * .8, d * 7.6 - k * .6, d * 7.6 + k * 2.6, d * 1.6 + k * 1.2], ('y gold', 'y roof')[i % 2], normal=(.2, .5 - .2 * (i % 2), .8), new=True)
    c.blob((0, 0, 1), 1.6, 'y iron'); return c.finish(MATS, front=1)[0]


def canvas(w, h, yaw=24): return Canvas(w, h, w / 2, 6 if h < 120 else 34, yaw=yaw, pitch=PITCH)      # what is large needs room below the point it stands on
def boat_():
    """The boat of the post. Its sail is a letter."""
    c = canvas(46, 50, 10); [c.hull((0, 2 + 2.6 * i, 0), slab(11 + 2 * i, 1.4, 4 + i, 1.2), ('v wood', 'v teal', 'v oran')[i]) for i in range(3)]; c.tube([(-9, 8, 0), (-9, 33, 0)], [.9], 'v wood'); c.hull((2, 25, 0), slab(10.4, 6.8, .5, .4), 'v paper'); [c.tube([(-8, 31, .9), (2, 24, 1), (12, 31, .9)], [.5], 'v stone')]; c.blob((2, 24, 1.4), 1.6, 'v oran'); return cut(c)
def notes_():
    """The wall with the plan: three drawings, and one of them has grown."""
    c = canvas(34, 36, 12); [c.tube([(x, 0, 0), (x, 22, 0)], [1.1], 'v wood') for x in (-10, 10)]; c.hull((0, 14, .6), slab(12, 8, .8, .6), 'v oran'); [c.hull((x, y, 1.8), slab(w, h, .3), m) for x, y, w, h, m in ((-7, 15, 3, 4, 'v paper'), (1, 16, 3.4, 3, 'v cream'), (7.4, 13, 2.8, 4.4, 'v paper'), (0, 10, 3, 2, 'v paper'))]; [c.blob((x, y, 2.4), .8, 'v plum') for x, y in ((-7, 18), (1, 18), (7.4, 16.4))]; return cut(c)
def signs_():
    c = canvas(34, 38, 12); c.tube([(0, 0, 0), (0, 27, 0)], [1.2], 'v wood'); [c.hull((d, y, 1.2), slab(8, 2.6, .8, .6), m, R=rot('z', a)) for y, d, m, a in ((23, 3, 'v cream', 6), (16, -3, 'v teal', -5), (9.6, 3, 'v oran', 4))]; return cut(c)
def hall_():
    """The hall: below it costs little, above it costs more. It hangs on one iron ring."""
    c = canvas(128, 132, 12)
    c.hull((0, 13, 0), slab(47, 13, 16, 2), 'v wall'); c.hull((0, 27, 0), slab(49, 1.6, 18), 'v gold'); c.hull((2, 38, 0), slab(43, 10, 14, 2), 'v roof'); c.hull((2, 49, 0), slab(45, 1.6, 16), 'v gold'); c.hull((0, 0, 0), slab(49, 1.6, 18), 'v gold')
    for i, x in enumerate((-37, -22, 22, 37)): c.hull((x, 13, 16.6), slab(4.4, 8, .4, 3), 'v lamp'); c.tube([(x, 5, 17.4), (x, 21, 17.4)], [.5], 'v gold')
    c.hull((0, 10, 16.8), slab(6.4, 10, .5, 3), 'v dark'); c.hull((0, 10, 17.2), slab(5, 8.6, .4, 2.6), 'v lamp'); [c.hull((x, 38, 14.6), slab(3.6, 6, .4, 3), 'v lamp') for x in (-32, -19, -6, 8, 21, 35)]; [c.tube([(x, 28, 19), (x, 33, 19)], [.5], 'v gold') for x in range(-44, 47, 6)]; c.tube([(-47, 33.4, 19), (48, 33.4, 19)], [.7], 'v gold')
    c.hull((2, 56, 0), drum(6, 30, 24, 14), 'v wall', R=np.diag([1.2, 1, .5])); c.hull((2, 63, 0), drum(1.6, 14, 20), 'v gold', R=np.diag([1.1, 1, .6])); c.tube([(2, 64, 0), (2, 74, 0)], [1.8], 'v gold'); a = np.linspace(0, 6.283, 20); c.tube([(2 + 6 * np.cos(q), 80 + 6 * np.sin(q), 0) for q in a], [1.5], 'v gold'); return cut(c)
def chair_(): c = canvas(22, 30, 20); c.hull((0, 7, 0), slab(4.4, 1, 4), 'v teal'); [c.tube([(x, 0, z), (x, 7, z)], [.8], 'v gold') for x in (-3.4, 3.4) for z in (-3, 3)]; c.hull((0, 14, -3.6), slab(4, 5, .8, 2), 'v gold'); c.hull((0, 14, -2.8), slab(2.8, 3.8, .5, 1.6), 'v teal'); return cut(c)
def blanket_():
    """A blanket, a basket, a cake. They wait here for somebody to get out."""
    c = canvas(44, 30, 26); c.hull((0, .6, 0), slab(14, .6, 9), 'v cream'); [c.hull((x, 1.4, 0), slab(1.4, .3, 9), 'v oran') for x in (-9, -3, 3, 9)]; c.hull((-6, 4.6, 0), drum(3.4, 3.6, 14, 4.4), 'v wood'); c.tube([(-10, 8, 0), (-6, 13, 0), (-2, 8, 0)], [.7], 'v wood'); c.hull((6, 3, 2), drum(1.8, 4, 16), 'v paper'); c.blob((6, 6, 2), 1.4, 'v plum'); return cut(c)
def cube_(cell=True):
    """A cube, high as a church, all of it doors. On its left side one looks into the innermost room."""
    c = canvas(136, 150, 14); r = np.random.default_rng(7); Q = rot('y', 26); g = lambda x, y, z: Q @ np.array([x, y, z], float); S = 34; c.hull(g(0, S, 0), slab(S, S, S), 'v stone', R=Q); C_ = ('v teal', 'v plum', 'v oran', 'v cream', 'v wall', 'v wood')
    for face in (0, 1):
        for i in range(5):
            for j in range(4):
                u, y = -27.2 + 13.6 * i, 8.6 + 16.6 * j; m = C_[int(r.integers(6))]
                if cell and face == 0 and i in (0, 1) and j == 1: continue
                if face == 0 and i == 4 and j == 0: m = 'v lamp'
                o = g(u, y, S + .8) if face == 0 else g(S + .8, y, -u); s = slab(5, 7, .8, 1.2) if face == 0 else slab(.8, 7, 5); f = slab(6, 7.8, .5, 1.2) if face == 0 else slab(.5, 7.8, 6); c.hull(o, f, 'v dark', R=Q); c.hull(o + Q @ ((0, 0, .6) if face == 0 else (.6, 0, 0)), s, m, R=Q); c.blob(o + Q @ ((3.4, -1, 1.8) if face == 0 else (1.8, -1, -3.4)), 1, 'v gold')
    if cell: a = np.linspace(0, 6.283, 28); c.hull(g(-20, 25, S + 1), slab(11, 11, .6, 6), 'v dark', R=Q); c.hull(g(-20, 25, S + 1.6), slab(8.6, 8.6, .5, 5), 'v lamp', R=Q); c.tube([g(-20 + 12 * np.cos(q), 25 + 12 * np.sin(q), S + 2) for q in a], [1.7], 'v gold')
    c.hull(g(0, 2 * S + 1, 0), slab(S + 1.4, 1.4, S + 1.4), 'v stone', R=Q)
    for i in range(4):
        for j in range(3): o = g(-25 + 16.6 * i, 2 * S + 3, -22 + 22 * j); c.hull(o, slab(6.4, .5, 9, 1), 'v dark', R=Q); c.hull(o + (0, .7, 0), slab(5.4, .6, 8, 1), C_[int(r.integers(6))], R=Q); c.blob(o + Q @ (3.4, 1.8, 1), 1, 'v gold')
    return cut(c)
def sign_(m='v cream', k=1): c = canvas(24, 30, 12); c.tube([(0, 0, 0), (0, 18, 0)], [1.1], 'v wood'); c.hull((0, 17, 1.2), slab(7.4, 4.4, .8, .8), m); [c.hull((0, y, 2.2), slab(4.6, .5, .2), 'v dark') for y in (18.4, 15.8)]; return cut(c)
def pier_(there=True):
    """A pier with a small lighthouse. Without it only the posts are left, and nobody knows where it went."""
    c = canvas(78, 60, 16)
    for x in range(-28, 29, 14): [c.tube([(x, -4, z), (x, 7 if there else 3 + (x % 5), z)], [1.4], 'v wood') for z in (-6, 6)]
    if there: c.hull((0, 8, 0), slab(32, 1.2, 7.6), 'v cream'); [c.hull((x, 9.4, 0), slab(.4, .3, 7.4), 'v wood') for x in range(-28, 30, 7)]; c.hull((-24, 18, 0), drum(9, 5, 18, 3.6), 'v paper'); c.hull((-24, 18, 0), drum(2, 4.8, 18), 'v teal'); c.hull((-24, 29, 0), drum(2.6, 2.8, 14), 'v lamp'); c.hull((-24, 33.4, 0), drum(2, 4.2, 16, .6), 'v oran'); [c.tube([(x, 9, 7), (x, 14, 7)], [.7], 'v wood') for x in (-10, 4, 18, 30)]; c.tube([(-10, 13.4, 7), (30, 13.4, 7)], [.6], 'v paper')
    return cut(c)
def huts_():
    c = canvas(48, 44, 14)
    for x, h, z, m in ((-11, 8, -4, 'v cream'), (3, 10, -6, 'v teal'), (15, 7, -3, 'v oran')): c.hull((x, h, z), slab(5.6, h, 5), m); green.roof(c, x, 2 * h, z, 6.6, 6, 4.8, 'v roof'); c.hull((x, h * .8, z + 5.2), slab(1.5, 2.4, .3), 'v lamp')
    return cut(c)


def paint(open_way=True, step=1):
    yy, xx = np.mgrid[0:LAND, 0:W].astype(float); s = Map(); n, fine, broad = (noise(LAND, W, *q) for q in ((40, 4, 71), (6, 2, 9), (90, 3, 37))); pick = lambda pal, v: np.array([rgb(c) for c in pal], float)[np.clip(np.asarray(v).astype(int), 0, len(pal) - 1)] / 255
    s.a[:] = pick(('7cb4c4', '94c8cc', 'b0d8d0', 'd0e8d4'), .3 + 3 * yy / 150 + 1.3 * (broad - .5))
    seg = lambda p: np.min(np.hypot(xx[..., None] - p[::3, 0], yy[..., None] - p[::3, 1]), -1)
    # the harbour in the upper left: water, and a shore that comes round it
    shore = 158 + 7 * np.sin(yy / 13) + 5 * np.sin(yy / 5.4 + 1); sea = (xx < shore) & (yy > 40) & (yy < 124 + 5 * np.sin(xx / 17)); s.a[sea] = pick(('2c6c8c', '3c84a0', '54a0b0', '7cbcc0'), 1.6 + 1.1 * (n - .5) + 1.4 * (broad - .5) + (np.sin(yy * 1.7 + 3 * np.sin(xx / 11)) > .93) * 1.1)[sea]
    land = ((xx >= shore) & (yy > 44 + 5 * np.sin(xx / 15)) & (yy < 128 + 5 * np.sin(xx / 21))) | ((xx > 244 + 6 * np.sin(yy / 9)) & (yy > 60)) ; s.a[land] = pick(('4c8450', '64a058', '84b864', 'a8d07c', 'd0e49c'), 2.1 + 1.8 * (broad - .5) + 1.6 * (n - .5) + .8 * (fine - .5))[land]
    edge = land & ~np.roll(land, 1, 1) | land & ~np.roll(land, 1, 0); s.a[edge] = rgb('ecf0b8') / 255; r = np.random.default_rng(5)
    for x, y in zip(r.integers(160, 318, 90), r.integers(52, 185, 90)):
        if land[y, x]: s.a[y, x] = rgb(('fcf4d0', 'f4d878', 'dcb8f0')[(x + y) % 3]) / 255
    # the lower meadow on the left, where the boat of the post lies
    top = 150 + 6 * np.sin(xx / 19) + 26 * np.clip((xx - 116) / 16, 0, 1); m = (yy > top) & (xx < 250); s.a[m] = pick(('3c7458', '548c5c', '74a868', '9cc480'), 1.6 + 1.6 * (broad - .5) + 1.6 * (n - .5) + .8 * (fine - .5))[m]; s.a[m & (yy < top + 1.4)] = rgb('d8e8a4') / 255
    # the branch that carries the hall
    q = curve([(88, 100), (120, 118), (160, 116), (194, 112), (238, 120), (262, 134)]); d = seg(q); u = (yy - np.interp(xx, *q[np.argsort(q[:, 0])].T)) / 6; w = 6.4 - np.abs(xx - 176) / 40; m = d < w; s.a[m] = pick(('54343c', '7c5044', 'a87454', 'd0a070'), 1.8 - 1.3 * u + 1.2 * (fine - .5) + .8 * np.sin(xx / 5 + 3 * n))[m]; s.a[(d >= w) & (d < w + 1.1)] = rgb('3c2834') / 255
    for x, y, a in ((98, 104, 9), (112, 110, 8), (246, 122, 9), (136, 112, 7), (258, 130, 8)): e = ((xx - x) / a) ** 2 + ((yy - y) / (a * .6)) ** 2 + .4 * (fine - .5); s.a[e < 1] = pick(('7c8c30', 'acb03c', 'd8cc58', 'f0ec90'), 2.4 - 1.2 * (yy - y) / a + 1.2 * (fine - .5))[e < 1]
    s.put(hall_(), 190, 171, .5)
    # the way
    stops = ORDER[:ORDER.index(UNTIL[step]) + 1]; path = curve([PLACES[q] for q in stops]); d = seg(path); m = d < 2.6; e = (d >= 2.6) & (d < 3.7); s.a[e] = s.a[e] * .55 + rgb('5c3c4c') / 255 * .45; L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(path, axis=0).T))]); k = np.argmin(np.hypot(xx[..., None] - path[::2, 0], yy[..., None] - path[::2, 1]), -1) * 2; s.a[m] = pick(('d8b078', 'f0d49c', 'fce8b8'), 1.2 + 1.1 * (fine - .5))[m]; s.a[m & (L[k] % 6 < 1.2)] = rgb('b48c60') / 255
    T = [(26, 178, boat_(), .3), (68, 170, notes_(), .3), (108, 161, signs_(), .25), (188, 149, chair_(), .2)]
    if step > 1: T += [(250, 109, cube_(), .7), (270, 160, blanket_(), .25)]
    if step > 2: T += [(118, 98, pier_(step > 3), .25), (172, 74, huts_(), .3), (174, 95, sign_('v teal'), .25)]
    for x, y, t, k in sorted(T, key=lambda t: t[1]): s.put(t, x, y, k)
    step > 1 and s.put(sign_(), 254, 106, .15); s.glow(190, 150, 40, 'ffd070', .22)
    if step < 3:                                                                                                         # mist, where nobody has given them a favour to do yet
        lim = 108 + 8 * np.sin(xx / 26); fog = np.clip((lim - yy + 14 * (n - .5) + 10 * (broad - .5)) / 14, 0, 1); right = np.clip((xx - 252 + 12 * (n - .5)) / 14, 0, 1)
        fog = np.maximum(fog, right) if step == 1 else fog * np.clip((196 - xx + 14 * (n - .5)) / 16, 0, 1)
        band = pick(('c8dce0', 'd8e8e4', 'e8f0e8', 'f8f8f0'), 1.9 + 1.8 * (broad - .5) + 1.5 * (n - .5)); k = (np.round(fog * 4) / 4 * .92)[..., None]; s.a = s.a * (1 - k) + band * k
    return s.a


if __name__ == '__main__':
    from PIL import Image; from concurrent.futures import ProcessPoolExecutor
    import functools
    with ProcessPoolExecutor(4) as ex: a = list(ex.map(functools.partial(paint, True), (1, 2, 3, 4)))
    a = np.concatenate([np.concatenate(a[:2], 1), np.concatenate(a[2:], 1)]); Image.fromarray(np.uint8(np.clip(a, 0, 1) * 255)).resize((1920, a.shape[0] * 3), 0).save('/tmp/v.png')
