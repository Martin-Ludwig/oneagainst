"""The map of The Tracks, painted by art/map.py: a wide land of snow, and through it runs one footprint after the other as a long S. Four acts share it.

paint(open_way, step=1): the picture for the act that is open. 1: the bottle. 2: the night train has stopped. 3: the lanterns burn in the harbour of ice. 4: the village on the hill.
5: all is done, and the track runs past the last village and out of the picture."""
import numpy as np
import map as green, ship
from clock import disc, drum
from map import LAND, MATS, W, Map, canvas, curve, done as cut, rgb
from map_even import shrunk
from minihopper import sits
from raster import Canvas, bezier, crag, hexc, rot, slab
from scene import noise

R = lambda *c: [hexc(x) for x in c]
MATS |= {'t warm': (R('f08828', 'f89c38', 'ffb048', 'ffc860'), 'glow'), 't snow': (R('6c80b8', '9cb0dc', 'ccd8f0', 'f0f6fc', 'ffffff'), .1), 't firm': (R('5c70ac', '8ca0d0', 'b0c4e8'), .1), 't wood': (R('3c2434', '6c4440', 'a06c4c', 'cc9864', 'ecc890'), .1), 't dark': (R('241c34', '3c2c44', '584058'), .1), 't glass': (R('184c48', '2c7868', '58a890', 'a0dcc0', 'e4fcec'), .8),
         't cork': (R('6c4428', 'a06c40', 'cc9860', 'ecc890'), .1), 't blue': (R('141c44', '24346c', '3c5498', '6484c4', 'a4c0e8'), .3), 't gold': (R('8c5820', 'd09030', 'f8d060', 'fff0a8'), .3), 't iron': (R('2c3048', '50566c', '808898', 'b4bcc8', 'e8ecf0'), .3), 't teal': (R('144850', '1c7074', '3ca09c', '84d0c0'), .1),
         't lamp': (R('f8a838', 'ffd468', 'fff0b0', 'ffffff'), 'glow'), 't pine': (R('16344c', '1c4c58', '2c6c68', '4c9080'), .1), 't plum': (R('4c2c5c', '7c4c88', 'a878b0', 'd8b0d8'), .1), 't leaf': (R('2c6440', '4c9450', '88c464'), .1), 't roof': (R('5c3c30', '94603c', 'c48c50', 'e4b87c'), .1), 't case': (R('5c3424', '905838', 'c48c50'), .1)}
PLACES = dict(ship=(26, 170), rest=(70, 176), cork=(110, 172), bottleneck=(148, 158), platform=(186, 172), carfour=(224, 156), sign=(262, 166), carnine=(292, 132), lantern=(256, 106), lamps=(216, 90), ladder=(172, 106), tallorder=(128, 90))
WAY = [*PLACES]
BEND = {('ship', 'rest'): [(48, 180)], ('rest', 'cork'): [(90, 182)], ('cork', 'bottleneck'): [(130, 174)], ('bottleneck', 'platform'): [(168, 170)], ('platform', 'carfour'): [(208, 170)], ('carfour', 'sign'): [(244, 168)], ('sign', 'carnine'): [(286, 158), (298, 146)], ('carnine', 'lantern'): [(282, 112)], ('lantern', 'lamps'): [(236, 102)], ('lamps', 'ladder'): [(192, 98)], ('ladder', 'tallorder'): [(150, 108)]}
LAST = [(100, 92), (72, 76), (40, 68), (14, 72), (-6, 64)]
END = {1: 'bottleneck', 2: 'carnine', 3: 'lamps', 4: 'tallorder', 5: 'tallorder'}


def fir(seed, s=.8): c = canvas(24, 36); c.tube([(0, 0, 0), (0, 4, 0)], [1.2], 't wood'); [(c.hull((0, y * s, 0), drum(3 * s, r * s, 9, .6), 't pine'), c.hull((0, (y + 1.6) * s, 0), drum(1.8 * s, r * .74 * s, 9, .4), 't snow')) for y, r in ((6, 6.4), (11, 5), (16, 3.6))]; return cut(c)
def boulder(i, s=1.): c = canvas(26, 22); c.hull((0, 3 * s, 0), crag(i, 6 * s, 6 * s, 5 * s), 't iron'); c.blob((0, 7 * s, 0), (4.4 * s, 1.8 * s, 3.8 * s), 't snow'); return cut(c)


def rest_stop():
    """A place to rest: a post with three arms, a kettle over a small fire, and a board full of notes."""
    c = canvas(56, 40, 14); c.tube([(-12, 0, 0), (-12, 22, 0)], [1.3], 't wood'); [c.hull((-12 + d * 5, y, 1.4), slab(6, 1.9, .7), m) for d, y, m in ((1, 19, 't gold'), (-1, 14.6, 't teal'), (1, 10.4, 't plum'))]; c.blob((-12, 22.6, 0), (2.2, 1.4, 2.2), 't snow'); c.tube([(-12, 22, 0), (-12, 29, 0)], [.8], 't wood')
    [c.tube([(x, 0, 0), (x, 13, 0)], [1.1], 't wood') for x in (6, 20)]; c.hull((13, 10, .6), slab(8.6, 5, .8), 't case'); c.hull((13, 15.6, .6), slab(9.6, 1.2, 2.4), 't snow'); [c.hull((x, y, 1.8), slab(1.7, 1.5, .3), m) for x, y, m in ((8, 11.6, 't snow'), (12.4, 9, 't gold'), (17.4, 11.6, 't snow'))]
    c.blob((-1, 2.6, 8), (3.6, 2.8, 3.4), 't iron'); c.tube([(-4, 3, 8), (-6.4, 4.8, 8)], [.8], 't iron'); c.tube([(-3, 5, 8), (-1, 7.6, 8), (1, 5, 8)], [.6], 't iron'); return cut(c)


AXLE = (58, 145)                                                                # on the post of the Rest Stop
FINDS = {}                                                                     # the cork and the rest are painted on the map


def wheel(turn):
    """A paper pinwheel on the signpost, for whoever walks past."""
    c = Canvas(28, 28, 14, 14, yaw=12, pitch=6)
    for i in range(4):
        q = np.radians(turn) + i * np.pi / 2; d, k = np.array([np.cos(q), np.sin(q), 0]), np.array([-np.sin(q), np.cos(q), 0])
        c.poly([d * .8 - k * .5, d * 6 - k * .5, d * 4.4 + k * 3.4], ('t gold', 't teal', 't plum', 't snow')[i], normal=(.2, .5, .8), new=True)
    c.blob((0, 0, 1), 1.2, 't dark'); return c.finish(MATS, front=1)[0]


def cork_(): c = canvas(24, 22, 30); c.hull((0, 4.4, 0), drum(6, 4.2, 14, 5), 't cork', R=rot('z', 78)); c.blob((0, 8.4, 0), (4.4, 1.2, 3), 't snow'); return cut(c)


def bottle_():
    """It lies in the snow, as large as a house, and in it stands a ship."""
    c = canvas(80, 50, -10); y = 10.6
    c.tube([(26, y, 0), (22, y, 0), (-6, y, 0), (-13, y, 0), (-20, y - .6, 0), (-31, y - 1.6, 0)], [10, 11.4, 11.4, 9.4, 4.6, 3.6], 't glass'); c.tube([(-30, y - 1.6, 0), (-32.6, y - 1.6, 0)], [5], 't glass')
    n = 9; c.new(); [c.blob((8 + 12 * t, y - 5 + 1.6 * abs(t) ** 3, 11), (3, 2.6, 1.6), 't roof', new=False) for t in np.linspace(-1, 1, n)]; c.tube([(9, y - 4, 12), (9, y + 9, 10)], [.9], 't wood'); c.hull((9, y + 3.6, 12), slab(5.6, 3.4, .5), 't snow'); c.hull((-1.4, y - .4, 12), slab(1.4, 3, .5), 't gold', R=rot('z', 24)); c.tube([(17, y - 3, 12), (17, y + .4, 12)], [1.5], 't iron')
    c.tube([(-5, y + 9.6, 5), (24, y + 9.6, 5)], [1], 't snow'); [c.blob((x, .8, z), (r, 3, 5), 't snow') for x, z, r in ((24, 10, 9), (8, 12, 10), (-8, 11, 9), (-24, 7, 8))]; c.blob((20, y + 10.6, -2), (8, 1.8, 5), 't snow'); return cut(c)


def car(last=False, lit=True, yaw=-24):
    """One car of the night train: blue, with a warm light in a few of its windows and snow on the roof."""
    c = canvas(62, 40, yaw); c.hull((0, 8.4, 0), slab(20, 6, 6), 't blue'); c.hull((0, 5.4, 0), slab(20.4, .9, 6.3), 't gold'); c.hull((0, 15.4, 0), slab(20.6, 1.2, 6.6), 't iron'); c.blob((0, 16.6, 0), (20, 2.2, 6), 't snow'); [c.hull((-14 + 7 * i, 10.4, 6.2), slab(2.2, 2.4, .3), 't lamp' if lit and i in ((1, 4) if last else (0, 2, 3)) else 't dark') for i in range(5)]
    [c.hull((x, 2, z), disc(1, 2.4, 10), 't dark') for x in (-13, -8, 8, 13) for z in (-5, 5.4)]
    if last: c.hull((20.8, 8, 0), slab(.5, 5, 3), 't teal'); c.blob((21, 14, 4), 1.4, 't lamp')
    return cut(c)


def platform_(): c = canvas(48, 36, -24); c.hull((0, 1.6, 0), slab(15, 1.6, 6), 't iron'); c.hull((0, 3.6, 0), slab(14.6, .8, 5.4), 't snow'); [c.tube([(x, 3, -3), (x, 14, -3)], [1], 't wood') for x in (-9, 9)]; c.hull((0, 14.6, -2), slab(12.6, .9, 5), 't teal'); c.blob((0, 16, -2), (12, 1.6, 4.6), 't snow'); c.hull((-3, 6, 0), slab(4.4, .7, 1.6), 't wood'); c.hull((7, 11, 1), disc(.8, 2.4, 14), 't gold'); return cut(c)
def sign_(): c = canvas(28, 32, 14); c.tube([(0, 0, 0), (0, 19, 0)], [1.2], 't wood'); c.hull((0, 14, 1.4), slab(8, 4, .7), 't blue'); c.hull((0, 14, 2.2), slab(6, .7, .2), 't snow'); c.hull((-1, 11.8, 2.2), slab(4, .6, .2), 't snow'); c.blob((0, 18.8, 0), (8, 1.4, 2), 't snow'); return cut(c)
def lantern(s=1.): c = canvas(18, 28, 10); c.hull((0, 1, 0), slab(3, 1, 3), 't snow'); c.hull((0, 3 * s, 0), slab(2.8 * s, 1 * s, 2.8 * s), 't iron'); c.hull((0, 7.4 * s, 0), slab(2. * s, 3.4 * s, 2. * s), 't gold'); [c.tube([(x * s, 3 * s, 2.6 * s), (x * s, 12 * s, 2.6 * s)], [.7], 't iron') for x in (-2.6, 2.6)]; c.hull((0, 12 * s, 0), drum(1.4 * s, 3.4 * s, 6, .8), 't iron'); return cut(c)


def boat(col='t teal', lit=True, yaw=24, s=1.):
    """A small boat, frozen in, and a lantern stands in it so that nobody has to look for it."""
    c = canvas(36, 28, yaw); n = 9; c.new()
    for i in range(n): t = -1 + 2 * i / (n - 1); r = (1 - abs(t) ** 2.4) ** .5; c.blob((11 * t * s, (3.2 + 1.8 * abs(t) ** 3) * s, 0), (2.2 * s, 2.6 * s, (4.6 * r + .6) * s), col, new=False)
    c.hull((0, 5.4 * s, 0), slab(8.6 * s, .5, 2.8 * s), 't dark'); c.hull((2, 5.8 * s, 0), slab(1.6 * s, .6, 3.4 * s), 't wood'); c.tube([(-4 * s, 5 * s, 0), (-4 * s, 14 * s, 0)], [.7], 't wood'); c.hull((-4 * s, 14.6 * s, 0), slab(1.5 * s, 2 * s, 1.5 * s), 't lamp' if lit else 't dark'); c.hull((-4 * s, 17.4 * s, 0), drum(.8, 2.1 * s, 6, .5), 't iron'); return cut(c)


def ladder_(): c = canvas(26, 46, 8); [c.tube([(x, 0, 3), (x, 34, -4)], [1], 't wood') for x in (-4, 4)]; [c.tube([(-4, y, 3 - y * .2), (4, y, 3 - y * .2)], [.8], 't gold') for y in range(4, 34, 5)]; return cut(c)


def house(seed, s=1., lit=True, church=False):
    c = canvas(34, 52, (20, -16, 28, 8)[seed % 4]); w = (5.4, 4.6, 6)[seed % 3] * s; h = (4.6, 5.4)[seed % 2] * s; c.hull((0, h, 0), slab(w, h, 4.4 * s), ('t case', 't snow', 't plum', 't teal')[seed % 4]); green.roof(c, 0, 2 * h, 0, w * 1.24, 5.6 * s, 5 * s, 't roof'); green.roof(c, 0, 2 * h + 1.3, 0, w * 1.14, 5.4 * s, 5 * s, 't snow')
    c.hull((-.4 * w, h, 4.6 * s), slab(1.3 * s, 1.4 * s, .3), 't lamp' if lit else 't dark'); c.hull((.4 * w, h * .7, 4.6 * s), slab(1.3 * s, h * .7, .3), 't dark')
    if church: c.hull((-w - 2, 11, 0), slab(3.2, 11, 3.2), 't snow'); c.hull((-w - 2, 26.6, 0), drum(4.6, 5, 4, .4), 't roof', R=rot('y', 45)); c.hull((-w - 2, 28.4, 0), drum(3.4, 3.4, 4, .4), 't snow', R=rot('y', 45)); c.hull((-w - 2, 17, 3.4), disc(.4, 1.8, 12), 't gold')
    return cut(c)


def hopper(): c = canvas(24, 26, 10); sits(c, lambda x, y, z: np.array([x, y, z], float), .62, 't leaf', 't wood', 't case', slab); return cut(c)


def road(a, b): p = [PLACES[a]]; k = WAY[WAY.index(a):WAY.index(b) + 1]; [p.extend(BEND.get(q, []) + [PLACES[q[1]]]) for q in zip(k, k[1:])]; return p


def paint(open_way=True, step=1):
    yy, xx = np.mgrid[0:LAND, 0:W].astype(float); s = Map(); n, fine, broad = (noise(LAND, W, *q) for q in ((40, 4, 91), (6, 2, 9), (90, 3, 27))); pick = lambda pal, v: np.array([rgb(c) for c in pal], float)[np.clip(np.asarray(v).astype(int), 0, len(pal) - 1)] / 255
    # an evening that is still rose behind the hills
    s.a[:] = pick(('4c5ca4', '7078b8', '9c94c8', 'd0b0cc', 'f4ccc4', 'ffe4c4'), yy / 9 + .7 * (fine - .5) + (broad - .5)); d = np.hypot(xx - 58, yy - 30); s.a[d < 8] = rgb('fff8e0') / 255
    land = lambda top, pal, k=0.: (lambda m: s.a.__setitem__(m, pick(pal, 2.6 + 2.6 * (broad - .5) + 1.5 * (n - .5) + .8 * (fine - .5) + .6 * np.sin((yy + 7 * np.sin(xx / 27)) / 4.6) + k + 2 * (yy < top + 2))[m]))(yy >= top)
    P0 = ('7c8cc8', '98a8d8', 'b4c4e8', 'ccd8f0', 'e4ecfa'); P1 = ('8c9cd4', 'a8b8e4', 'c4d4f0', 'dce8f8', 'f4f8fc')
    land(56 - 9 * np.sin(xx / 34 + 1) - 5 * np.sin(xx / 11) + 8 * (n[30] - .5), P0, -1.4)
    # the hill in the middle has a long back and one bent arm, and that is no coincidence
    hill = 78 - 40 * np.exp(-((xx - 122) / 46) ** 2) - 12 * np.exp(-((xx - 176) / 22) ** 2) + 2 * np.sin(xx / 7); m = (yy > hill) & (yy < 122) & (xx < 214); shade = np.where(xx > 122 + (yy - hill) * .5, -.9, .3); s.a[m] = pick(P1, 2.7 + shade + 1.5 * (n - .5) + .8 * (fine - .5) + 1.6 * (yy < hill + 2))[m]
    fold = np.abs(yy - (104 - 15 * np.exp(-((xx - 128) / 34) ** 2) - 4 * np.sin(xx / 30))) < 1.1; s.a[fold & (xx > 82) & (xx < 178)] = rgb('8c9cd0') / 255                    # the crook of the arm
    land(112 + 5 * np.sin(xx / 40 + 2) + 5 * (n[90] - .5) - 14 * np.exp(-((xx - 300) / 46) ** 2), P1)
    # a bay of ice on the right, behind the train
    ice = ((xx - 226) / 52) ** 2 + ((yy - 88) / 17) ** 2 + .34 * (n - .5); m = ice < 1; s.a[m] = pick(('4c80b4', '70a4cc', '98c4e0', 'c0e0f0', 'e8f8fc'), 1.9 + 1.4 * (broad - .5) + 1.6 * (np.sin((xx + 2.4 * yy) / 9) > .82) + .5 * (fine - .5) + .8 * (yy < 82))[m]; s.a[(ice >= 1) & (ice < 1.14)] = 1.; s.a[(ice >= .92) & (ice < 1)] = rgb('3c6ca0') / 255
    # rails: they come from the right edge, pass the platform, and end in the snow
    rail = curve([(150, 199), (196, 181), (232, 164), (270, 148), (300, 126), (326, 108)]); near = lambda p: np.hypot(xx - p[:, 0][:, None, None], (yy - p[:, 1][:, None, None]) * 1.25).min(0); D = near(np.array(rail))
    s.a[D < 5.2] = rgb('a4b4dc') / 255
    for i, (x, y) in enumerate(rail):
        if i % 4 == 0: s.a[int(np.clip(y - 2, 0, LAND - 1)):int(np.clip(y + 3, 0, LAND)), int(np.clip(x, 0, W - 1)):int(np.clip(x + 2, 0, W))] = rgb('6c4c50') / 255
    for q in (-3, 3): E = near(np.array([(x, y + q) for x, y in rail])); s.a[E < .9] = rgb('50587c') / 255
    # the footprints: always one left and one right, and nobody has been in a hurry
    path = np.array(curve(road('ship', END[step]))); path = path if step < 5 else np.array(curve(road('ship', END[step]) + LAST)); D = near(path); on = D < 5.4; s.a[on] = s.a[on] * .35 + rgb('ffffff') / 255 * .65; e = (D >= 5.4) & (D < 6.6); s.a[e] = s.a[e] * .5 + rgb('8c9cd0') / 255 * .5
    L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(path, axis=0).T))])
    for i, t in enumerate(np.arange(4, L[-1], 5.2)):
        k = int(np.searchsorted(L, t)); k = min(max(k, 1), len(path) - 1); u = path[k] - path[k - 1]; u = u / (np.linalg.norm(u) + 1e-6); p = path[k] + np.array([-u[1], u[0]]) * (1.7 if i % 2 else -1.7); m = (((xx - p[0]) * u[0] + (yy - p[1]) * u[1]) / 1.9) ** 2 + ((-(xx - p[0]) * u[1] + (yy - p[1]) * u[0]) / 1.05) ** 2 < 1; s.a[m] = rgb('5468b0' if open_way else '98a4d0') / 255
    T = [(70, 172, rest_stop(), .3), (110, 172, cork_(), .3), (150, 162, bottle_(), .16), (28, 178, shrunk(ship.finish(ship.ship(ship.ALL, turn=0, words=False)), 150, 162, 5), .3), (194, 176, platform_(), .3), (174, 108, ladder_(), .2)]
    if step > 1: T += [(226, 162, car(), .3), (263, 146, car(yaw=-30), .3), (298, 126, car(True, yaw=-40), .3), (262, 174, sign_(), .3)]
    T += [(256, 108, lantern(1.1), .3)] if step > 1 else []
    boats = [(204, 84, 't teal', 24, .8), (232, 80, 't plum', -20, .7), (250, 94, 't gold', 30, .75), (218, 98, 't teal', -16, .95), (190, 94, 't plum', 26, .8)]; T += [(x, y, boat(c, step > 2, a, k), .2) for x, y, c, a, k in boats]
    if step > 2: T += [(228, 96, hopper(), .2)]
    homes = [(96, 78, 0, .7), (112, 72, 1, .75), (128, 84, 2, .95), (146, 76, 3, .8), (108, 88, 3, .85), (146, 92, 5, .9), (90, 90, 6, .8), (162, 86, 4, .7)]; T += [(x, y, house(i, k, step > 3, i == 2), .3) for x, y, i, k in homes]
    T += [(x, y, fir(i, k), .3) for i, (x, y, k) in enumerate(((8, 146, .9), (46, 146, .8), (60, 152, .7), (92, 156, .8), (52, 194, .8), (126, 192, 1.), (96, 194, .8), (182, 194, .8), (222, 190, .9), (244, 194, 1.), (306, 186, .9), (290, 194, .8), (276, 184, .7), (184, 138, .8), (196, 144, .7), (170, 134, .6), (306, 104, .7), (286, 86, .6), (298, 82, .7), (274, 78, .5), (52, 96, .7), (36, 104, .8), (14, 100, .7), (68, 108, .7), (24, 122, .8), (60, 126, .6), (120, 122, .7), (134, 126, .8), (202, 62, .5), (228, 66, .5))) if not (step == 5 and (x, y) == (14, 100))]
    T += [(x, y, boulder(i, k), .3) for i, (x, y, k) in enumerate(((84, 134, .7), (232, 132, .6), (150, 188, .6), (310, 164, .7), (44, 116, .5), (218, 124, .5)))]
    for x, y, t, k in sorted(T, key=lambda t: t[1]): s.put(t, x, y, k)
    s.glow(158, 152, 18, 'fff0b0', .22)
    if step > 1: [s.glow(x, y, 12, 'ffc860', .42) for x, y in ((220, 152), (258, 137), (292, 116))]
    if step > 2: [s.glow(x - 4, y - 12 * k, 10, 'ffc050', .6) for x, y, _, _, k in boats]
    if step > 3: [s.glow(x, y - 4, 9, 'ffc860', .5) for x, y, _, _ in homes]
    return s.a


if __name__ == '__main__':
    from PIL import Image; from concurrent.futures import ProcessPoolExecutor
    import functools
    with ProcessPoolExecutor(4) as ex: a = list(ex.map(functools.partial(paint, True), (1, 2, 4, 5)))
    a = np.concatenate([np.concatenate(a[:2], 1), np.concatenate(a[2:], 1)]); Image.fromarray(np.uint8(np.clip(a, 0, 1) * 255)).resize((1920, a.shape[0] * 3), 0).save('/tmp/v.png')


def neon_asleep(green):
    """The map of Midnight from the end of the twenty-sixth act: Neon Alley sleeps under a cap of snow, and below it somebody has left the light on."""
    s = Map(); s.a = green[..., :3] / 255.; yy, xx = np.mgrid[0:s.a.shape[0], 0:s.a.shape[1]].astype(float); x, y = 233, 86
    c = Canvas(80, 72, 40, 14, yaw=0, pitch=24); R_ = np.random.default_rng(4)
    for hx_, hz, w, h in ((-10, -12, 7, 17), (9, -13, 7, 22), (-21, -2, 7, 9), (20, -2, 7, 11), (-1, 0, 7.4, 13), (-11, 11, 7, 6), (12, 11, 7, 7)):                     # seven houses, and their roofs carry so much snow that it hangs together
        h += 3; c.hull((hx_, h / 2, hz), slab(w, h / 2, 6), 't blue'); [c.hull((hx_ + q * (w * .46), 3.4, hz + 6.4), slab(1.7, 2, .3), 't warm') for q in (-1, 1)]; c.blob((hx_, h + 2.4, hz + 1), (w + 4, 5.2, 9), 't snow'); c.blob((hx_ + R_.uniform(-4, 4), h + 1.4, hz + 6), (5, 3, 3.4), 't snow', new=False)
    c.tube([(9, 26, -13), (9, 34, -13)], [1.8], 't wood'); c.blob((9, 35, -13), (3, 1.4, 3), 't snow'); im = cut(c); im = np.asarray(im[0] if isinstance(im, tuple) else im, float); h, w = im.shape[:2]; py, px = y - h + 26, x - w // 2; a = im[..., 3] > 0
    glow = np.exp(-(((xx - x) / 34) ** 2 + ((yy - y - 12) / 17) ** 2) ** 1.4)[..., None] * .55; s.a = s.a * (1 - glow) + np.array(rgb('ffa848')) / 255 * glow; s.a[py:py + h, px:px + w][a] = im[..., :3][a] / 255
    return np.dstack([np.clip(s.a, 0, 1) * 255, np.full(s.a.shape[:2], 255.)])
