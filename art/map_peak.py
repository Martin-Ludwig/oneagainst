"""The map of Hushmount, painted by art/map.py: a mountain in three steps. Below lies the valley with the bells, a cable car crosses the cliff, and from the hooks
a way goes on past the huts to the ridge.

paint(open_way, done=0, home=False): done says how many of the three places before the ridge are done, and so many huts have light. home: after the finale the
round table stands on the ridge, its lanterns lead down to the ship, and a track goes on over the edge."""
import numpy as np
import map as green, ship
from clock import drum
from minihopper import sits
from map import LAND, MATS, W, Map, canvas, curve, done as cut, rgb, rock
from map_even import shrunk
from raster import Canvas, crag, hexc, slab
from scene import noise

R = lambda *c: [hexc(x) for x in c]
MATS |= {'h snow': (R('6474b4', '94a8d8', 'c4d4f0', 'ecf4fc', 'ffffff'), .1), 'h firm': (R('5c6cac', '8498cc', 'a8bce4'), .1), 'h wood': (R('38202c', '643c3c', '945c48', 'c08860', 'e4b888'), .1), 'h dark': (R('241c34', '3c2c44', '584058'), .1), 'h rock': (R('343860', '505888', '7480ac', 'a4b0d0'), .1),
         'h pine': (R('16344c', '1c4c58', '2c6c68', '4c9080'), .1), 'h gold': (R('8c5820', 'd09030', 'f8d060', 'fff0a8'), .3), 'h iron': (R('2c3048', '50566c', '808898', 'b4bcc8', 'e8ecf0'), .3), 'h teal': (R('144850', '1c7074', '3ca09c', '84d0c0'), .1), 'h lamp': (R('f8a838', 'ffd468', 'fff0b0', 'ffffff'), 'glow'),
         'h wool': (R('6c3c74', '94589c', 'c088c0', 'e4bcdc'), .1), 'h leaf': (R('2c6440', '4c9450', '88c464'), .1), 'h case': (R('5c3424', '905838', 'c48c50'), .1)}
PLACES = dict(ship=(28, 168), bells=(74, 172), bell=(114, 156), slope=(158, 166), seat=(202, 152), cable=(246, 122), hooks=(214, 86), huts=(170, 100), telescope=(134, 74), ridge=(90, 56))
WAY = ['ship', 'bells', 'bell', 'slope', 'seat', 'cable', 'hooks', 'huts', 'telescope', 'ridge']
BEND = {('bells', 'bell'): [(100, 172)], ('bell', 'slope'): [(136, 154)], ('slope', 'seat'): [(186, 168)], ('seat', 'cable'): [(236, 156), (254, 158)], ('cable', 'hooks'): [(268, 88), (244, 92)], ('hooks', 'huts'): [(192, 88)], ('huts', 'telescope'): [(146, 98)], ('telescope', 'ridge'): [(122, 60)]}


def cap(c, x, y, z, w, d, h, over=1.4):
    """A roof with thick snow on it."""
    green.roof(c, x, y, z, w, d, h, 'h wood'); green.roof(c, x, y + over, z, w * .92, d * .96, h, 'h snow')


def hut_(lit=True, yaw=26, s=1., who=False):
    """A hut on the ridge. who: the little Hopper sits on its roof, and beside him his small case."""
    c = canvas(46, 48, yaw); c.hull((0, 6 * s, 0), slab(8.4 * s, 6 * s, 6.4 * s), 'h wood'); cap(c, 0, 12 * s, 0, 10.6 * s, 8.6 * s, 7 * s, 1.8); c.tube([(-5 * s, 16 * s, -2), (-5 * s, 22 * s, -2)], [1.7 * s], 'h rock'); c.blob((-5 * s, 22.6 * s, -2), (2.2 * s, 1.2 * s, 2.2 * s), 'h snow')
    c.hull((3.4 * s, 4.2 * s, 6.8 * s), slab(2 * s, 4 * s, .4), 'h dark'); c.hull((-3.4 * s, 6.6 * s, 6.8 * s), slab(2.4 * s, 2.2 * s, .4), 'h lamp' if lit else 'h dark')
    if who: sits(c, lambda x, y, z: np.array([1 + x, 20 + y, 2 + z], float), .62, 'h leaf', 'h wood', 'h case', slab)
    return cut(c)


def bells_(sock=False):
    """A frame with a roof of snow and a bell in it. sock: somebody has knitted something for it."""
    c = canvas(38, 42, 18); [c.tube([(x, 0, 0), (x, 19, 0)], [1.3], 'h wood') for x in (-9, 9)]; c.tube([(-10, 17, 0), (10, 17, 0)], [1.2], 'h wood'); cap(c, 0, 19, 0, 12.6, 5, 5)
    c.hull((0, 10.4, 0), drum(4.6, 5.4, 14, 2.6), 'h wool' if sock else 'h gold'); sock and c.hull((0, 7, 0), drum(1.2, 5.8, 14), 'h snow'); sock or c.blob((0, 5.4, 0), 1.5, 'h iron'); return cut(c)


def small_bell(sock=True):
    """A bell on a post with an arm of two sides, so that it does not hang alone."""
    c = canvas(26, 30, 10); c.hull((0, 2, 0), slab(6, 2, 3.4), 'h rock'); c.hull((0, 9, 0), drum(4.6, 5.4, 14, 2.8), 'h wool'); c.hull((0, 5.2, 0), drum(1.3, 5.9, 14), 'h snow'); c.blob((0, 14.4, 0), 1.8, 'h gold'); return cut(c)


def seat_(): c = canvas(26, 20, 24); c.hull((0, 3.4, 1), slab(7.4, 1, 3), 'h wood'); c.hull((0, 7, -2.4), slab(7.4, 2.6, .8), 'h wood'); [c.hull((x, 1.4, 1), slab(1, 1.6, 2.6), 'h dark') for x in (-5, 5)]; c.blob((0, 9.8, -2.4), (7.6, 1.2, 1.6), 'h snow'); return cut(c)
def hooks_(): c = canvas(34, 30, 12); c.hull((0, 7, 0), slab(11, 7, 1.4), 'h wood'); c.hull((0, 14.4, 0), slab(12.4, 1.2, 3.4), 'h snow'); [(c.blob((x, 11, 2), 1, 'h gold'), c.hull((x, 6.4, 2.6), drum(3.8, 2.4, 9, 1.4), m)) for x, m in ((-7, 'h teal'), (0, 'h wool'))]; c.blob((7, 11, 2), 1, 'h gold'); return cut(c)
def telescope_(): c = canvas(30, 30, 0); [c.tube([(0, 11, 0), (x, 0, z)], [.9], 'h iron') for x, z in ((-5, 2), (5, 2), (0, -4))]; c.tube([(-6, 9.4, 1), (7, 15.4, 1)], [2.4, 1.8], 'h gold'); c.tube([(-7.4, 8.8, 1), (-5, 9.9, 1)], [3], 'h iron'); return cut(c)
def station(yaw=-20): c = canvas(42, 40, yaw); c.hull((0, 2, 0), slab(10, 2, 7), 'h rock'); [c.tube([(x, 3, z), (x, 14, z)], [1.1], 'h wood') for x in (-8, 8) for z in (-5, 5)]; c.hull((0, 8, -5), slab(8, 5, .5), 'h teal'); cap(c, 0, 14, 0, 11, 8, 5); return cut(c)
def cabin_(): c = canvas(24, 28, -16); c.tube([(0, 11, 0), (0, 17, 0)], [.8], 'h iron'); c.hull((0, 6, 0), slab(6.4, 5, 4), 'h wood'); c.hull((0, 7.2, 4.3), slab(5, 2, .3), 'h lamp'); c.hull((0, 2, 0), slab(6.6, 1.2, 4.2), 'h teal'); c.hull((0, 11.6, 0), slab(7, .8, 4.6), 'h snow'); return cut(c)
def fir(seed, s=.8): c = canvas(24, 36); c.tube([(0, 0, 0), (0, 4, 0)], [1.2], 'h wood'); [(c.hull((0, y * s, 0), drum(3 * s, r * s, 9, .6), 'h pine'), c.hull((0, (y + 1.6) * s, 0), drum(1.8 * s, r * .74 * s, 9, .4), 'h snow')) for y, r in ((6, 6.4), (11, 5), (16, 3.6))]; return cut(c)
def boulder(i, s=1.): c = canvas(26, 22); c.hull((0, 3 * s, 0), crag(i, 6 * s, 6 * s, 5 * s), 'h rock'); c.blob((0, 7 * s, 0), (4.4 * s, 1.8 * s, 3.8 * s), 'h snow'); return cut(c)
def sign_(): c = canvas(30, 30, 16); c.hull((0, 1.4, 0), drum(1.6, 7, 14, 5), 'h snow'); c.tube([(0, 2, 0), (0, 17, 0)], [1.3], 'h wood'); c.hull((1.4, 13.4, 1.4), slab(7, 2.6, .8), 'h gold'); c.hull((1.4, 16.8, 1.4), slab(7.4, .9, 1.2), 'h snow'); c.hull((5.4, 4.6, 3), drum(2.6, 2.8, 12), 'h wood'); c.hull((5.4, 4.6, 3), drum(.7, 3.1, 12), 'h gold'); return cut(c)
def lantern(): c = canvas(12, 18, 10); c.hull((0, 1, 0), slab(2, .8, 2), 'h iron'); c.hull((0, 4.2, 0), slab(1.6, 2.6, 1.6), 'h lamp'); c.hull((0, 7.4, 0), drum(1, 2.4, 6, .6), 'h iron'); return cut(c)
def table(): c = canvas(36, 26, 14); [c.tube([(-10, .6, z), (9, .6, z), (12, 3, z)], [.9], 'h teal') for z in (-4, 4)]; [c.tube([(x, 1, z), (x * .6, 7, z * .6)], [.9], 'h wood') for x in (-6, 6) for z in (-4, 4)]; c.hull((0, 8, 0), drum(1, 10, 20), 'h wood'); [(c.hull((x, 10, z), slab(1.3, 1.5, 1.3), 'h lamp'), c.hull((x, 12, z), slab(1.5, .5, 1.5), 'h iron')) for x, z in ((-6, 0), (0, 4), (6, 0))]; return cut(c)


def snowed_in():
    """Lies over a town that Aunt Winter has put to bed: a cap of snow, a door in it, and a knitted dachshund that keeps the draught out."""
    c = Canvas(58, 56, 29, 20, yaw=0, pitch=24); c.blob((0, 5, 0), (22, 14, 15), 'h snow'); c.blob((-12, 4, 5), (11, 9, 9), 'h snow', new=False); c.blob((12, 4, 4), (12, 10, 10), 'h snow', new=False); c.hull((0, 7, 13), slab(5.4, 8, 1.6), 'h rock'); c.hull((0, 6.6, 14.4), slab(4.2, 7, .8), 'h teal'); c.blob((2.6, 6, 15.6), .9, 'h gold')
    c.hull((0, 11, 15.4), slab(2.2, 1.6, .3), 'h iron'); c.tube([(-8, 1.6, 19), (7, 1.6, 19)], [2.8], 'h wool'); c.blob((-9.8, 3.6, 19), (3.4, 3, 2.8), 'h wool'); c.blob((-13, 2.8, 19.4), (1.8, 1.4, 1.4), 'h dark'); c.tube([(7, 2.4, 19), (10, 5, 19)], [.9], 'h wool'); [c.blob((x, 1.8, 20.8), (1., 2.4, 1.4), 'h gold') for x in (-3, 1, 5)]; return cut(c)


def summit(over=False):
    """The peak as one sees it from far away, for the star chart: a hut and its light just below the top."""
    c = canvas(74, 84, 20); [c.hull((x, h, z), drum(h, r, 7, .8), 'h rock') for x, h, r, z in ((0, 28, 19, 0), (-13, 14, 13, 4), (14, 17, 13, 2))]; [c.hull((x, y, z), drum(h, r, 7, .8), 'h snow') for x, y, h, r, z in ((0, 43, 14, 10.4, 0), (-13, 22, 7, 7.4, 4), (14, 26, 9, 7.6, 2))]
    c.hull((2, 25, 17), slab(5.4, 4.4, 4), 'h wood'); cap(c, 2, 29.4, 17, 7, 6, 5, 1.6); c.hull((1.4, 25.4, 21.4), slab(2.6, 2.6, .4), 'h lamp'); return cut(c)


AXLE = (262, 141)                                                               # on the roof of the lower station of the cabin
FINDS = {}                                                                      # everything by the road is painted on the map


def wheel(turn):
    """A little wind wheel on the roof of the lower station, so that one knows before the ride."""
    c = Canvas(28, 28, 14, 14, yaw=12, pitch=6)
    for i in range(4):
        q = np.radians(turn) + i * np.pi / 2; d, k = np.array([np.cos(q), np.sin(q), 0]), np.array([-np.sin(q), np.cos(q), 0])
        c.poly([d * 1.2 - k * .8, d * 6.6 - k * .6, d * 6.6 + k * 2.4, d * 1.6 + k * 1.2], ('h iron', 'h teal')[i % 2], normal=(.2, .5 - .2 * (i % 2), .8), new=True)
    c.blob((0, 0, 1), 1.6, 'h gold'); return c.finish(MATS, front=1)[0]


def way(): p = [PLACES['ship']]; [p.extend(BEND.get(k, []) + [PLACES[k[1]]]) for k in zip(WAY, WAY[1:])]; return curve(p)


def paint(open_way=True, done=0, home=False):
    yy, xx = np.mgrid[0:LAND, 0:W].astype(float); s = Map(); n, fine, broad = (noise(LAND, W, *q) for q in ((40, 4, 71), (6, 2, 9), (80, 3, 23))); pick = lambda pal, v: np.array([rgb(c) for c in pal], float)[np.clip(np.asarray(v).astype(int), 0, len(pal) - 1)] / 255
    s.a[:] = pick(('141c4c', '1c2860', '2c3c7c', '445498', '6470ac'), yy / 15 + .6 * (fine - .5) + (broad - .5))                                                       # the night above the ridge
    for x, y in ((14, 8), (40, 18), (66, 6), (150, 5), (182, 14), (226, 7), (262, 20), (290, 9), (308, 26), (246, 34), (24, 34)): s.a[y, x] = rgb('fff4d0') / 255
    d = np.hypot(xx - 286, yy - 24); s.a[d < 9] = rgb('fff0c4') / 255; s.a[(d < 9) & (np.hypot(xx - 282, yy - 21) < 7)] = rgb('fffbe8') / 255
    wob = lambda f, k: 5 * np.sin(xx / 19 + f) + 2.6 * np.sin(xx / 6.7 + 2 * f) + k * (n[60] - .5)
    peak = 58 - np.maximum(0, 50 - np.abs(xx - 208) * .82) + 3 * np.sin(xx / 5) + 6 * (n[20] - .5); far = yy > peak; s.a[far] = pick(('3c4c90', '6478b8', '94acdc', 'c8d8f4'), np.where(xx + 5 * np.sin(yy / 6) > 208 + (yy - peak) * .22, .3, 2.3) + 1.6 * (fine - .5) - .02 * (yy - peak))[far]
    top = [36 + .06 * np.abs(xx - 80) + 12 * np.clip((xx - 150) / 40, 0, 3) + wob(1, 5), 74 + .22 * np.maximum(0, 150 - xx) + wob(2.4, 4) - 5 * (xx > 180), 141 + wob(4, 4) - .04 * (xx - 160)]
    foot = [88 + .10 * np.abs(xx - 120) + wob(2, 4) - 14 * (xx > 180), 114 + .10 * np.maximum(0, 150 - xx) + wob(3, 4), 999 + 0 * xx]          # each step: snow from top to foot, below it a wall of rock
    order = ((0, 1), (1, 2)); face = lambda m, t, b: s.a.__setitem__(m, pick(('242c60', '34407c', '4c5c98', '6c80b4', '98acd4'), 3.6 - 3.6 * (yy - b) / np.maximum(t - b, 1) + 2. * (np.sin(xx / 4.3 + 2 * np.sin(yy / 9)) > .3) * .6 + 1.4 * (fine - .5))[m])
    for i in range(3):
        m = (yy >= top[i]) & (yy < foot[i]); s.a[m] = pick(('8c9cd4', 'a8b8e4', 'c4d4f0', 'dce8f8', 'f0f6fc'), 2.4 + 2.2 * (broad - .5) + 1.4 * (n - .5) + .8 * (fine - .5) + .5 * np.sin((yy + 6 * np.sin(xx / 24)) / 4.4) - .5 * (2 - i) * .6)[m]; s.a[m & (yy < top[i] + 1.6)] = 1.
        if i < 2: m = (yy >= foot[i]) & ((top[i + 1] - foot[i] > 7) | (yy > top[i + 1])); face(m, top[i + 1] + 2, foot[i]); s.a[m & (yy < foot[i] + 2.4 + 2.4 * (np.sin(xx / 3.1 + i) > 0))] = rgb('fcfeff') / 255
    path = way(); near = lambda p: np.hypot(xx - p[:, 0][:, None, None], (yy - p[:, 1][:, None, None]) * 1.25).min(0)
    air = lambda p: (p[1] > 97) & (p[1] < 146) & (p[0] > 222); walk = np.array([p for p in path if not (air(p) or p[1] < 150 and 238 < p[0] < 262 and p[1] > 100)]); D = near(walk)                                          # nobody walks through the air, there goes the cabin
    for q, c in ((6.4, '8494cc'), (4.8, 'fffaf0' if open_way else 'b4bcd8')): s.a[D < q] = rgb(c) / 255
    for x, y in walk[2::4]: s.a[int(y), int(x):int(x) + 2] = rgb('98a4d0') / 255
    if home:
        for t in np.linspace(0, 1, 13): X, Y = 78 - 66 * t, 58 - 12 * t + 5 * np.sin(4 * t); s.a[int(Y), int(X):int(X) + 2] = rgb('6c80bc') / 255                             # one track goes on
    A, B = (254, 131), (266, 74)
    T = [(74, 176, bells_(), .3), (114, 159, small_bell(), .3), (202, 156, seat_(), .3), (214, 90, hooks_(), .3), (134, 78, telescope_(), .3), (262, 162, station(), .3), (276, 92, station(16), .3), (170, 106, hut_(done > 0 or home), .3), (192, 78, hut_(done > 1 or home, 20, .8), .3), (90, 62, hut_(done > 2 or home, 24, .96, True), .3), (30, 176, shrunk(ship.finish(ship.ship(ship.ALL, turn=0, words=False)), 150, 162, 5), .3)]
    T += [(158, 170, sign_(), .3)]
    if home: T += [(62, 66, table(), .3)] + [(x, y, lantern(), .2) for x, y in ((112, 66), (120, 70), (150, 104), (188, 98), (234, 96), (238, 164), (180, 174), (136, 164), (98, 180), (50, 180))]
    T += [(x, y, fir(i, k), .3) for i, (x, y, k) in enumerate(((12, 150, .8), (48, 156, .9), (96, 150, .7), (138, 182, .9), (178, 190, 1.), (224, 186, .9), (296, 172, 1.), (310, 188, .9), (284, 190, .8), (8, 192, .9), (306, 152, .7), (108, 102, .7), (90, 98, .8), (74, 96, .6), (36, 74, .6), (298, 94, .7), (20, 70, .7), (246, 104, .55), (112, 192, .8)))]
    T += [(x, y, boulder(i, k), .3) for i, (x, y, k) in enumerate(((60, 192, .7), (214, 172, .7), (148, 118, .5), (122, 108, .6), (290, 106, .5), (44, 66, .5), (252, 186, .7)))]
    for x, y, t, k in sorted(T, key=lambda t: t[1]): s.put(t, x, y, k)
    for q in (-2, 2):                                                         # two ropes from the lower roof to the upper one
        for t in np.linspace(0, 1, 260): X, Y = 260 + 14 * t + q - 16 * np.sin(np.pi * t), 143 - 64 * t; s.a[int(Y), int(X)] = rgb('1c2040') / 255
    s.put(cabin_(), 249, 128, 0)
    for (x, y), on in zip(((167, 98), (190, 71), (87, 54)), (done > 0 or home, done > 1 or home, done > 2 or home)): on and s.glow(x, y, 13, 'ffc860', .5)
    s.glow(249, 118, 10, 'ffd880', .35); home and s.glow(62, 54, 24, 'ffc860', .22)
    if home: [s.glow(x, y - 4, 9, 'ffc860', .5) for x, y in ((112, 66), (120, 70), (150, 104), (188, 98), (234, 96), (238, 164), (180, 174), (136, 164), (98, 180), (50, 180))]
    return s.a


if __name__ == '__main__':
    from PIL import Image; a = np.concatenate([paint(True, 1), paint(True, 3, True)], 1); Image.fromarray(np.uint8(np.clip(a, 0, 1) * 255)).resize((1920, 588), 0).save('/tmp/v.png')
