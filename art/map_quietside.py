"""The map of The Quiet Side, painted by art/map.py: almost nothing but snow, for nobody has ever drawn a map of it. What stands there appears only once the story has come that far.

paint(open_way, step). step 1: the bridge that is made of cake, 2: a ring of boats round one room, 3: a door beside the ship and the room with the ring behind it, 4: nothing, a wall of windows and a bench."""
import numpy as np
import map as green, ship
from clock import disc, drum
from map import LAND, MATS, W, Map, canvas, curve, done as cut, rgb
from map_even import shrunk
from map_peak import fir
from minihopper import sits
from raster import Canvas, hexc, rot, slab
from scene import noise

R = lambda *c: [hexc(x) for x in c]
MATS |= {'q snow': (R('a8b4dc', 'd0d8f0', 'f0f4ff', 'ffffff'), .05), 'q ice': (R('6c98c8', '98c0e0', 'c8e4f4', 'f4fcff'), .4), 'q wood': (R('4c3038', '7c5444', 'b07c58', 'dcb084'), .1), 'q cake': (R('a06c50', 'd4a070', 'f0cc94', 'fcecc4'), .08), 'q icing': (R('b8b0dc', 'dcd8f4', 'fcfaff', 'ffffff'), .1), 'q berry': (R('5c2c64', '905094', 'c484c4', 'ecc0e8'), .1), 'q mint': (R('34705c', '60a88c', '98d8b8', 'd0f4e0'), .1), 'q sky': (R('3c5890', '6488c0', '98bce4', 'd0e8fc'), .2),
         'q gold': (R('8c5820', 'd09c38', 'f8d868', 'fff4b0'), .3), 'q iron': (R('24283c', '484c64', '7c8498', 'b8c0cc'), .3), 'q lamp': (R('f8a838', 'ffd468', 'fff0b0', 'ffffff'), 'glow'), 'q dark': (R('1c1830', '30284c', '4c4068'), .1), 'q leaf': (R('2c6440', '4c9450', '88c464'), .1), 'q plum': (R('3c2858', '684c88', '9878b4', 'ccb0dc'), .1), 'q brick': (R('5c4468', '846084', 'b088a0', 'dcb8c0'), .1), 'q mat': (R('283c74', '4860a0', '7890c8', 'b4c4e8'), .1)}
PLACES = dict(ship=(26, 168), lastsign=(70, 174), plate=(110, 162), cakebridge=(150, 168), pots=(190, 158), ringboats=(230, 166), tree=(268, 148), oneroom=(290, 108), door=(62, 132), ringroom=(30, 106), nothing=(254, 80), whitepage=(212, 76), window=(172, 90), windows=(132, 76), bench=(90, 58))
MAIN = ['ship', 'lastsign', 'plate', 'cakebridge', 'pots', 'ringboats', 'tree', 'oneroom', 'nothing', 'whitepage', 'window', 'windows', 'bench']; SIDE = ['ship', 'door', 'ringroom']
BEND = {('oneroom', 'nothing'): [(284, 86)], ('tree', 'oneroom'): [(286, 134)], ('ship', 'door'): [(44, 150)]}


def sign_(): c = canvas(30, 32, 14); c.tube([(0, 0, 0), (0, 17, 0)], [1.2], 'q wood'); c.hull((2, 14, 1.2), slab(8, 3.4, .8), 'q wood'); c.hull((2, 18, 1.2), slab(8.4, 1, 1.4), 'q snow'); c.hull((0, 1, 0), drum(1, 6, 12, 4), 'q snow'); [c.dot((x, 14, 3), 1, 1, hexc('f8d868')) for x in (0, 3, 6)]; return cut(c)
def plate_(): c = canvas(26, 22, 14); c.tube([(-8, 0, 0), (-8, 6, 0)], [1.2], 'q icing'); c.tube([(8, 0, 0), (8, 6, 0)], [1.2], 'q icing'); c.tube([(-10, 7, 0), (10, 7, 0)], [1.4], 'q icing'); c.hull((0, 8.8, 0), drum(.6, 5, 16), 'q sky'); c.hull((0, 11, 0), slab(3, 1.8, 2, .3), 'q cake'); c.hull((0, 13.2, 0), slab(3.2, .7, 2.2, .3), 'q icing'); return cut(c)
def bridge():
    """The bridge, with a slice on its railing that nobody eats."""
    c = canvas(76, 62, 0); H_ = lambda x: 10 + 6 * np.cos(x / 27 * 1.4)
    for x in np.arange(-26, 27, 2.): h = H_(x); lo = 0 if abs(x) > 12 else 7.6 * np.sqrt(max(0, 1 - (x / 12) ** 2)); c.hull((x, (h + lo) / 2, 0), slab(1.1, (h - lo) / 2, 5, .1), 'q cake', new=x == -26); c.hull((x, h + .8, 0), slab(1.1, .8, 5.6, .1), 'q icing', new=x == -26)
    for x, w, h, m in ((-19, 3.6, 4.4, 'q berry'), (-10, 3.2, 3.4, 'q mint'), (10, 3.6, 5, 'q cake'), (19, 3.2, 3.6, 'q sky')): y = H_(x) + 1; c.hull((x, y + h, -1.6), slab(w, h, 2.8), m); green.roof(c, x, y + 2 * h, -1.6, w * 1.3, 3.6, 3.6, 'q icing'); c.hull((x, y + h, 1.5), slab(1, 1.2, .3), 'q lamp')
    [c.tube([(x, H_(x), 5), (x, H_(x) + 3.4, 5)], [.6], 'q icing') for x in range(-25, 26, 5)]; [c.tube([(x, H_(x) + 3.6, 5), (x + 5, H_(x + 5) + 3.6, 5)], [.8], 'q icing') for x in range(-25, 25, 5)]; c.hull((6, 2, 1), slab(2.4, 2.6, 1), 'q wood'); c.hull((6, 2.4, 2.2), slab(.9, 1, .2), 'q lamp'); return cut(c)
def pots_(): c = canvas(26, 34, 10); [(c.hull((dx, y, 0), drum(2, r, 14), m), c.hull((dx, y + 2.2, 0), drum(.4, r + .5, 14), 'q icing')) for y, r, m, dx in ((2, 6, 'q sky', 0), (6.6, 5.4, 'q berry', .6), (11.2, 4.8, 'q mint', -.6), (15.8, 4.2, 'q gold', .4))]; c.blob((.4, 19, 0), 1.1, 'q wood'); return cut(c)
def boat(m, yaw): c = canvas(20, 16, yaw); c.new(); [c.blob((x, 2.2 + .05 * x * x, 0), (1.6, 1.7, 2.8 - .05 * x * x), m, new=False) for x in np.arange(-5, 5.1, 1.)]; c.hull((0, 4, 0), slab(1.8, 1.4, 1.6, .3), 'q icing'); c.blob((0, 6, 0), 1.2, 'q lamp'); return cut(c)
def tree_():
    c = canvas(40, 52, 6); c.tube([(0, 0, 0), (1, 14, 0), (-1, 26, 0)], [2.6, 1.8], 'q wood'); [c.tube([a, b], [1.3, .6], 'q wood') for a, b in (((0, 15, 0), (-12, 25, 1)), ((0, 17, 0), (12, 24, 0)), ((-1, 24, 0), (-7, 36, 0)), ((-1, 24, 0), (7, 36, 0)))]; [c.blob(p, r, 'q snow') for p, r in (((-12, 26, 1), 3), ((12, 26, 0), 3.2), ((-7, 37, 0), 3), ((7, 37, 0), 3), ((0, 32, 0), 3.4))]
    c.hull((8, 6, 4), slab(2.6, .6, 2.4), 'q gold'); c.hull((10.4, 9.6, 4), slab(.6, 3.6, 2.4), 'q gold'); [c.tube([(x, 0, z), (x, 6, z)], [.5], 'q gold') for x in (6, 10) for z in (2.4, 5.6)]; return cut(c)
def cabin():
    """One room, and there is no second one."""
    c = canvas(44, 44, 18); c.hull((0, 7, 0), slab(11, 7, 7), 'q wood'); green.roof(c, 0, 14, 0, 13, 9, 7.6, 'q snow'); c.hull((-4, 7.4, 7.2), slab(3, 3.2, .4), 'q lamp'); c.tube([(-4, 4, 7.8), (-4, 10.8, 7.8)], [.4], 'q wood'); c.hull((5.4, 5, 7.2), slab(2.2, 5, .4), 'q plum'); c.tube([(7, 18, -2), (7, 25, -2)], [1.4], 'q iron'); return cut(c)
def door_(): c = canvas(26, 38, 10); c.hull((0, 11, 0), slab(6.6, 11, 1.4), 'q wood'); c.hull((0, 10.4, 1.2), slab(5, 10, .8), 'q mat'); c.blob((3.4, 10, 2.4), .8, 'q gold'); c.hull((0, 23, 0), slab(7.6, 1.2, 2.4), 'q snow'); c.hull((0, .8, 4), slab(6.4, .8, 3), 'q snow'); c.blob((0, 16, 2.2), (1.6, 1.6, .4), 'q lamp'); return cut(c)
def ring_():
    """A room with its roof off: a ring on the floor, mats against the wall, and something large and round."""
    c = canvas(52, 40, 10); c.hull((0, 1, 0), slab(18, 1, 12), 'q brick'); c.hull((0, 8, -12), slab(18, 8, 1), 'q brick'); c.hull((-18, 8, 0), slab(1, 8, 12), 'q brick'); c.hull((0, 16.6, -12), slab(18.6, .9, 1.6), 'q snow'); c.hull((-18, 16.6, 0), slab(1.6, .9, 12.6), 'q snow'); c.tube([(9 * np.cos(a) + 2, 2.4, 6.4 * np.sin(a)) for a in np.linspace(0, 6.283, 33)], [.8], 'q icing'); [c.hull((-12 + 5 * i, 4, -9), drum(3, 1.9, 10), 'q mat') for i in range(3)]
    c.hull((10, 9, -8.4), disc(.8, 5, 20), 'q gold', R=rot('y', 90)); c.tube([(4.4, 2, -8.4), (4.4, 16, -8.4), (15.6, 16, -8.4), (15.6, 2, -8.4)], [.8], 'q wood'); return cut(c)
def page_(): c = canvas(34, 20, 12); c.hull((0, .6, 0), slab(10, .5, 6), 'q icing'); return cut(c)
def frame_(): c = canvas(26, 32, 8); c.tube([(-6, 4, 0), (-6, 18, 0), (6, 18, 0), (6, 4, 0), (-6, 4, 0)], [1.1], 'q wood'); c.tube([(0, 4, 0), (0, 18, 0)], [.6], 'q wood'); c.tube([(-6, 11, 0), (6, 11, 0)], [.6], 'q wood'); c.hull((0, 3, 1), slab(7.4, .8, 2), 'q snow'); c.hull((0, 19.4, 0), slab(7, .9, 1.4), 'q snow'); [c.tube([(x, 0, 0), (x, 4, 0)], [.8], 'q wood') for x in (-5, 5)]; return cut(c)
def wall_():
    """The wall of a house that is only a wall. A lamp burns behind every window."""
    c = canvas(56, 52, 0); c.hull((0, 16, 0), slab(20, 16, 3), 'q brick'); c.hull((0, 33, 0), slab(21, 1.4, 4), 'q snow'); [c.hull((x, y, 3.2), slab(2.4, 3, .4), 'q lamp' if (i + j) % 4 else 'q dark') for i, x in enumerate((-14, -5, 5, 14)) for j, y in enumerate((8, 17, 26))]; [c.hull((x, y - 3.8, 3.8), slab(3, .5, .9), 'q snow') for x in (-14, -5, 5, 14) for y in (8, 17, 26)]; return cut(c)
def bench_():
    c = canvas(34, 30, 14); c.hull((0, 5, 0), slab(9, .7, 2.4), 'q wood'); c.hull((0, 9.4, -2.4), slab(9, 1.8, .6), 'q wood'); [c.tube([(x, 0, 0), (x, 5, 0)], [.8], 'q iron') for x in (-7, 7)]; [c.tube([(x, 5, -2), (x, 11, -2.6)], [.7], 'q iron') for x in (-7, 7)]; c.hull((-4.6, 6, 0), slab(3.4, .5, 2), 'q snow'); c.hull((0, 11.8, -2.4), slab(9, .6, 1), 'q snow'); return cut(c)
def hopper(): c = canvas(24, 26, 10); sits(c, lambda x, y, z: np.array([x, y, z], float), .62, 'q leaf', 'q wood', 'q cake', slab); return cut(c)


AXLE = (90, 186)                                                                # a paper wheel that somebody has stuck into the snow
FINDS = {}                                                                      # everything by the road is painted on the map


def wheel(turn):
    """It turns in the wind, and its stick stays where it is."""
    c = Canvas(28, 28, 14, 14, yaw=0, pitch=0); c.tube([(0, -11, -2), (0, 0, -2)], [.8], 'q wood')
    for i in range(4):
        q = np.radians(turn) + i * np.pi / 2; a, b = np.array([np.cos(q), np.sin(q), 0]), np.array([np.cos(q + .9), np.sin(q + .9), 0])
        c.poly([a * 0, a * 7, b * 5], ('q berry', 'q mint')[i % 2], normal=(.2, .5, .8), new=True)
    c.blob((0, 0, 1), 1.3, 'q gold'); return c.finish(MATS, front=1)[0]


def road(stops): p = [PLACES[stops[0]]]; [p.extend(BEND.get(q, []) + [PLACES[q[1]]]) for q in zip(stops, stops[1:])]; return np.array(curve(p))
UNTIL = {1: 'cakebridge', 2: 'oneroom', 3: 'oneroom', 4: 'bench'}


def feet(s, xx, yy, path):
    """One left, one right, and always at the same distance."""
    D = np.hypot(xx - path[:, 0][:, None, None], (yy - path[:, 1][:, None, None]) * 1.25).min(0); on = D < 5.2; s.a[on] = s.a[on] * .4 + .6; e = (D >= 5.2) & (D < 6.4); s.a[e] = s.a[e] * .6 + rgb('a4b0dc') / 255 * .4; L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(path, axis=0).T))])
    for i, t in enumerate(np.arange(4, L[-1], 5.2)):
        k = int(np.searchsorted(L, t)); k = min(max(k, 1), len(path) - 1); u = path[k] - path[k - 1]; u = u / (np.linalg.norm(u) + 1e-6); p = path[k] + np.array([-u[1], u[0]]) * (1.7 if i % 2 else -1.7); m = (((xx - p[0]) * u[0] + (yy - p[1]) * u[1]) / 1.9) ** 2 + ((-(xx - p[0]) * u[1] + (yy - p[1]) * u[0]) / 1.05) ** 2 < 1; s.a[m] = rgb('5c6cac') / 255


def paint(open_way=True, step=1):
    yy, xx = np.mgrid[0:LAND, 0:W].astype(float); s = Map(); n, fine, broad = (noise(LAND, W, *q) for q in ((40, 4, 31), (6, 2, 9), (90, 3, 57))); pick = lambda pal, v: np.array([rgb(c) for c in pal], float)[np.clip(np.asarray(v).astype(int), 0, len(pal) - 1)] / 255
    # snow, and the wind has drawn a few long lines in it
    s.a[:] = pick(('c4cfec', 'd4dcf4', 'e2e9fa', 'eef3fd', 'f8faff'), 2.7 + 2.0 * (broad - .5) + 1.3 * (n - .5) + .6 * (fine - .5) + .55 * np.sin((yy + 9 * np.sin(xx / 41) + 4 * np.sin(xx / 17)) / 6.4))
    # the stream below the bridge, and the water round the one room
    st = np.abs(xx - 144 - 5 * np.sin(yy / 13) - .22 * (yy - 168)); m = (st < 8 + 1.5 * (n - .5)) & (yy > 130); fade = np.clip((yy - 130) / 26, 0, 1)[..., None]; ice = pick(('88b0dc', 'a8c8e8', 'c8e0f4', 'e8f6fc'), 1.4 + 1.6 * (n - .5) + .8 * (np.sin((xx + 2 * yy) / 8) > .8)); s.a = np.where(m[..., None], s.a * (1 - fade) + ice * fade, s.a)
    if step > 1: d = ((xx - 262) / 58) ** 2 + ((yy - 140) / 45) ** 2 + .34 * (n - .5); m = d < 1; s.a[m] = pick(('5c8cc0', '78a4d0', '98c0e0', 'bcdaf0', 'e4f4fc'), 1.6 + 1.5 * (broad - .5) + 1.4 * (np.sin((yy + 3 * np.sin(xx / 7)) / 2.6) > .86) + .5 * (fine - .5))[m]; e = (d >= 1) & (d < 1.10); s.a[e] = 1.; e = (d > .92) & (d < 1); s.a[e] = rgb('4c78b0') / 255; i_ = ((xx - 288) / 25) ** 2 + ((yy - 108) / 15) ** 2 + .3 * (n - .5); s.a[i_ < 1] = pick(('d4dcf4', 'eef3fd', 'ffffff'), 1.5 + 2 * (broad - .5) + .5 * (fine - .5))[i_ < 1]; e = (i_ >= 1) & (i_ < 1.2); s.a[e] = rgb('4c78b0') / 255
    if step > 3: d = ((xx - 224) / 46) ** 2 + ((yy - 74) / 20) ** 2 + .5 * (n - .5); k = np.clip(1.5 - d, 0, 1)[..., None]; s.a = s.a * (1 - k) + k * (rgb('fcfdff') / 255)                                                     # here the paper begins
    feet(s, xx, yy, road(MAIN[:MAIN.index(UNTIL[step]) + 1])); step > 2 and feet(s, xx, yy, road(SIDE))
    T = [(26, 178, shrunk(ship.finish(ship.ship(ship.ALL, turn=0, words=False)), 150, 162, 5), .3), (74, 172, sign_(), .3), (112, 158, plate_(), .25), (150, 174, bridge(), .25), (138, 151, hopper(), .2)]
    if step > 1:
        T += [(192, 154, pots_(), .3), (272, 150, tree_(), .3), (290, 110, cabin(), .3)]; r = [(230 + 21 * np.cos(a), 164 + 12 * np.sin(a), ('q sky', 'q berry', 'q mint', 'q gold')[i % 4], np.degrees(a) + 90) for i, a in enumerate(np.linspace(0, 6.283, 11)[:-1])]; T += [(x, y, boat(m, yaw), .2) for x, y, m, yaw in r]
    if step > 2: T += [(62, 130, door_(), .3), (32, 108, ring_(), .25)]
    if step > 3: T += [(172, 88, frame_(), .3), (132, 76, wall_(), .25), (90, 58, bench_(), .3)]
    firs = ((8, 146, .8), (46, 194, .8), (92, 192, .9), (120, 190, .7), (182, 192, .8), (100, 136, .6), (304, 190, .9), (310, 60, .7), (14, 60, .8), (24, 48, .6), (62, 34, .7), (190, 26, .6)); T += [(x, y, fir(i, k), .3) for i, (x, y, k) in enumerate(firs)]
    for x, y, t, k in sorted(T, key=lambda t: t[1]): s.put(t, x, y, k)
    [s.glow(x, y, r, 'ffd070', k) for x, y, r, k in ((160, 146, 14, .25), (140, 146, 14, .25))]
    if step > 1: s.glow(286, 100, 16, 'ffc860', .45); s.glow(230, 160, 24, 'ffd890', .18)
    if step > 2: s.glow(62, 114, 12, 'ffc860', .3)
    if step > 3: s.glow(132, 58, 24, 'ffc860', .3)
    return s.a


if __name__ == '__main__':
    from PIL import Image; from concurrent.futures import ProcessPoolExecutor
    import functools
    with ProcessPoolExecutor(4) as ex: a = list(ex.map(functools.partial(paint, True), (1, 2, 3, 4)))
    a = np.concatenate([np.concatenate(a[:2], 1), np.concatenate(a[2:], 1)]); Image.fromarray(np.uint8(np.clip(a, 0, 1) * 255)).resize((1920, a.shape[0] * 3), 0).save('/tmp/v.png')
