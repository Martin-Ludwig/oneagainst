"""The map of Nestborough, painted by art/map.py: one tree, and a whole town sits in it. The way leads along its roots, then up on the right, back along the lower bough and once more to the right below the crown.

paint(open_way, step). step 1: the roots, everything above lies in golden haze, 2: the first door and the room in the gutter, 3: a window of that room, 4: the lower bough with its cabinets, 5: the upper bough and the crown."""
import numpy as np
import map as green, ship
from clock import disc, drum
from map import LAND, MATS, W, Map, canvas, curve, done as cut, rgb
from map_even import shrunk
from minihopper import sits
from raster import Canvas, hexc, rot, slab
from scene import noise

R = lambda *c: [hexc(x) for x in c]
MATS |= {'n bark': (R('3c2834', '644440', '946850', 'c49868'), .06), 'n nest': (R('54383c', '84604c', 'b48c5c', 'e0bc80'), .05), 'n gold': (R('84501c', 'c88c2c', 'f4cc50', 'fff4ac'), .35), 'n silv': (R('4c5878', '8c9cb8', 'ccd8e8', 'ffffff'), .4), 'n wall': (R('a08068', 'd4b48c', 'f4dcb4', 'fff8e4'), .05), 'n roof': (R('302c50', '4c4c7c', '747cac', 'a8b4d8'), .08),
         'n lamp': (R('f0983c', 'fcc858', 'ffeaa0', 'ffffff'), 'glow'), 'n dark': (R('1c1830', '30284c', '4c4068'), .1), 'n plum': (R('3c2450', '643c78', '945ca4', 'c494cc'), .1), 'n leaf': (R('5c6c24', '8c9c30', 'c4c444', 'f0ec84'), .06), 'n moss': (R('244c3c', '3c7450', '6c9c58', 'a8c878'), .05), 'n paper': (R('b4a08c', 'e0d0b0', 'fcf4dc', 'ffffff'), .04),
         'n teal': (R('1c4c58', '2c7480', '5ca8a8', 'a4dcd0'), .1), 'n skin': (R('8c5438', 'c08058', 'ecb484'), .05), 'n tea': (R('6c3818', 'a86028', 'd89048'), .3), 'n glass': (R('7cb0c8', 'b0dce8', 'e4f8fc', 'ffffff'), .4), 'n hop': (R('2c6440', '4c9450', '88c464'), .1)}
PLACES = dict(nestship=(26, 172), helmetstand=(68, 174), spoons=(108, 166), drop=(150, 168), teapage=(186, 154), ledger=(226, 166), appraisal=(270, 158), doorframe=(305, 146), nursery=(292, 110), roomwindow=(252, 124), smallcoat=(252, 86), coatcheck=(218, 102), pencil=(180, 90), favourites=(146, 104), cabinetwindow=(108, 118), topshelf=(72, 106), weighed=(76, 66), smallprint=(116, 74), longreceipt=(156, 62), smallchair=(196, 56), counting=(236, 52), notforsale=(276, 54))
UNTIL = {1: 'appraisal', 2: 'nursery', 3: 'roomwindow', 4: 'weighed', 5: 'notforsale'}; ORDER = list(PLACES)


def stand_():
    """Helmets for sale, for those who have to go on below the tree."""
    c = canvas(34, 30, 14); [c.tube([(x, 0, z), (x, 15, z)], [1], 'n bark') for x in (-9, 9) for z in (-3, 3)]; c.hull((0, 6, 0), slab(10.4, 1.2, 4), 'n nest'); [c.hull((x, 9, 1), drum(2, 2.8, 12, 1), 'n silv') for x in (-6, 0, 6)]; [c.hull((-8.6 + 4.3 * i, 17, 0), slab(2.2, 1.6, 5.4), ('n teal', 'n paper')[i % 2]) for i in range(5)]; return cut(c)
def bucket_():
    """A bucket full of spoons, and in the middle somebody small."""
    c = canvas(34, 36, 10); c.hull((0, 6, 0), drum(6, 8, 18, 6.4), 'n silv'); c.hull((0, 12.4, 0), drum(.8, 9, 18), 'n silv'); [(c.tube([(x, 11, z), (x * 1.5, 20 + (abs(x) % 3), z)], [.8], 'n silv'), c.blob((x * 1.56, 22 + (abs(x) % 3), z), (1.8, 2.4, .8), 'n silv')) for x, z in ((-7, -2), (7, -2), (-4, -4), (4, -4))]; sits(c, lambda x, y, z: np.array([x, y + 12, z], float), .56, 'n hop', 'n bark', 'n paper', slab); return cut(c)
def crossing():
    """Where it falls most: a sign with a spoon on it, and two that have already landed."""
    c = canvas(40, 38, 12); c.tube([(-4, 0, 0), (-4, 22, 0)], [1.1], 'n bark'); c.hull((-4, 22, 1), slab(5.4, 5.4, .8, .8), 'n gold', R=rot('z', 45)); c.blob((-4, 23.6, 2.4), (1.6, 2.2, .6), 'n dark'); c.tube([(-4, 21, 2.4), (-4, 17.6, 2.4)], [.6], 'n dark')
    c.tube([(9, 3, 2), (11, 18, 2)], [.9], 'n silv'); [c.tube([(9 + q, -1, 2), (9 + q, 4, 2)], [.6], 'n silv') for q in (-2, 0, 2)]; c.tube([(-13, 4, 4), (-15, 14, 4)], [.8], 'n silv'); c.blob((-12.6, 2, 4), (2, 2.8, 1), 'n silv'); return cut(c)
def page_(): c = canvas(26, 26, 12); c.hull((0, .6, 0), slab(8, .5, 6), 'n paper'); c.hull((3, 3, 0), drum(2.2, 3, 14), 'n teal'); c.hull((3, 5, 0), drum(.3, 2.6, 14), 'n tea'); c.tube([(-6, .8, 3), (0, 1.2, -3)], [.5], 'n plum'); return cut(c)
def lane():
    """Two rows of houses with bills between them."""
    c = canvas(56, 44, 16)
    for x, h, z in ((-14, 11, -5), (-4, 13, -7), (7, 10, -6), (17, 12, -4)): c.hull((x, h, z), slab(5.2, h, 4.4), 'n wall'); green.roof(c, x, 2 * h, z, 6.2, 5.2, 4.8, 'n roof'); [c.hull((x + q, y, z + 4.6), slab(3, .5, .2), 'n plum') for q, y in ((0, h * 1.7), (-.6, h * 1.4), (.4, h * 1.1), (0, h * .8))]; c.hull((x + 1, 2.6, z + 4.6), slab(1.4, 2.6, .3), 'n dark')
    c.tube([(-20, 14, 7), (0, 11.4, 8), (20, 14, 7)], [.4], 'n bark'); [c.hull((x, 9.4, 8), slab(1.8, 2.6, .2), 'n paper') for x in (-13, -5, 4, 12)]; return cut(c)
def scale_():
    """The scale on which a whole ship can be weighed."""
    c = canvas(54, 52, 0); c.hull((0, 2, 0), drum(2, 9, 18, 7), 'n gold'); c.tube([(0, 3, 0), (0, 34, 0)], [1.8], 'n gold'); c.blob((0, 36, 0), 2.6, 'n gold'); c.tube([(-18, 28, 0), (0, 33, 0), (18, 36, 0)], [1.4], 'n gold')
    for x, y in ((-18, 28), (18, 36)): [c.tube([(x, y, 0), (x + q, y - 14, 0)], [.5], 'n silv') for q in (-7, 7)]; c.hull((x, y - 15.4, 0), drum(1.4, 8, 18, 5), 'n gold')
    c.hull((-18, 16, 0), slab(3, 2.6, 2.6, 1), 'n plum'); return cut(c)
def frame_(): c = canvas(28, 40, 10); [c.hull((x, 12, 0), slab(1.6, 12, 2), 'n bark') for x in (-7, 7)]; c.hull((0, 25, 0), slab(9, 1.8, 2.4), 'n bark'); [c.hull((-7 + 2, y, 2.2), slab(1.6, .5, .3), 'n gold') for y in (6, 9, 13, 16)]; return cut(c)
def gutter():
    """A room in the gutter below a branch: one window, one bed, one small roof."""
    c = canvas(44, 40, 14); c.hull((0, 4, 0), disc(17, 5, 18), 'n silv'); c.hull((0, 11, -.6), slab(9, 6, 4.4), 'n wall'); green.roof(c, 0, 17, 0, 11, 6.4, 6.4, 'n teal'); c.hull((-3, 11, 4.4), slab(2.4, 3, .3), 'n lamp'); c.tube([(-3, 8, 4.9), (-3, 14, 4.9)], [.4], 'n bark'); c.hull((5, 9.4, 4.4), slab(2, 4.2, .3), 'n plum'); c.hull((9, 22, -2), slab(1.6, 4, 1.6), 'n bark'); return cut(c)
def window_(): c = canvas(26, 34, 8); c.hull((0, 12, 0), slab(7.6, 9, 1.4), 'n bark'); c.hull((0, 12, 1.4), slab(5.8, 7.2, .4), 'n lamp'); c.tube([(0, 5, 2.2), (0, 19, 2.2)], [.6], 'n bark'); c.tube([(-6, 12, 2.2), (6, 12, 2.2)], [.6], 'n bark'); c.hull((0, 2.6, 1), slab(8.6, 1, 2.6), 'n nest'); return cut(c)
def coat_(): c = canvas(24, 34, 0); c.tube([(-7, 24, 0), (7, 24, 0)], [.8], 'n gold'); c.tube([(0, 24, 0), (0, 28, 0), (2, 29, 0)], [.6], 'n gold'); c.hull((0, 14, 1), slab(4.6, 9, 1.8, 1), 'n plum'); [c.tube([(4.6 * q, 21, 1), (7.4 * q, 12, 1)], [1.8], 'n plum') for q in (-1, 1)]; [c.blob((0, y, 3), .7, 'n gold') for y in (10, 14, 18)]; return cut(c)
def cloaks():
    c = canvas(46, 40, 14); c.hull((0, 9, -3), slab(15, 9, 6), 'n wall'); green.roof(c, 0, 18, -3, 17, 8, 7, 'n plum'); c.hull((0, 7, 3.4), slab(4, 7, .4), 'n dark'); c.hull((0, 14.6, 3.6), slab(5, 1.2, .5), 'n gold'); [(c.hull((x, 9, 3.4), slab(2, 4, .6, .6), m), c.tube([(x - 2, 14, 3.6), (x + 2, 14, 3.6)], [.5], 'n gold')) for x, m in ((-10, 'n teal'), (10, 'n plum'))]; c.hull((0, .6, 7), slab(4, .5, 5), 'n teal'); return cut(c)
def pencil_(): c = canvas(26, 40, 0); Q = rot('z', -16); T = lambda y: Q @ np.array([0, y, 0.]); c.tube([T(6), T(28)], [2.6], 'n gold'); c.tube([T(28), T(31)], [2.6], 'n silv'); c.tube([T(31), T(34)], [2.4], 'n plum'); c.tube([T(6), T(1)], [2.4, .5], 'n paper'); c.blob(T(.6), .9, 'n dark'); return cut(c)
def hall():
    """A long hall, and every window in it is a cabinet."""
    c = canvas(60, 44, 10); c.hull((0, 10, 0), slab(21, 10, 7), 'n wall'); c.hull((0, 21, 0), slab(22.6, 1.4, 8.4), 'n gold'); green.roof(c, 0, 22, 0, 21, 8, 6, 'n roof'); [(c.hull((x, 10, 7.2), slab(2.8, 6.4, .3), 'n lamp'), c.hull((x, 6, 7.8), slab(1.2, 1.8, .4), m)) for x, m in ((-16, 'n plum'), (-8, 'n teal'), (8, 'n bark'), (16, 'n plum'))]; c.hull((0, 7, 7.2), slab(3, 7, .5), 'n bark'); c.blob((1.8, 7, 8.4), .7, 'n gold'); return cut(c)
def cabinet():
    """The highest cabinet. Something small stands in it, and a lamp burns above it."""
    c = canvas(36, 54, 14); c.hull((0, 4, 0), slab(9, 4, 6, .8), 'n bark'); [c.tube([(x, 8, z), (x, 34, z)], [1], 'n gold') for x in (-8, 8) for z in (-5, 5)]; [c.hull((0, y, 0), slab(8.4, .7, 5.4), 'n bark') for y in (8.4, 21)]; c.hull((0, 35, 0), slab(10, 1.6, 7, .8), 'n gold'); green.roof(c, 0, 36, 0, 8, 5, 5, 'n bark'); c.hull((0, 24, 0), disc(4.4, 2.2, 14), 'n silv'); c.blob((4.4, 24, 0), 2.2, 'n glass'); c.hull((0, 32.6, 0), drum(.8, 2.4, 12), 'n lamp'); [c.hull((x, 11.6, 1), slab(1.6, 2.4, 1.6, .5), m) for x, m in ((-4, 'n teal'), (0, 'n paper'), (4, 'n plum'))]; return cut(c)
def tag_(): c = canvas(26, 26, 10); c.hull((0, 8, 0), slab(7, 4.6, .8, 1), 'n paper', R=rot('z', 10)); c.blob((-4.8, 7.4, 1), .9, 'n dark'); c.tube([(-4.8, 7.4, 1), (-9, 13, 0), (-4, 17, 0)], [.5], 'n gold'); [c.hull((1.4, y, 1.1), slab(3, .5, .2), 'n plum', R=rot('z', 10)) for y in (9.6, 7.2)]; return cut(c)
def chair_(): c = canvas(20, 26, 20); c.hull((0, 6, 0), slab(3.8, .8, 3.6), 'n gold'); [c.tube([(x, 0, z), (x, 6, z)], [.7], 'n gold') for x in (-3, 3) for z in (-3, 3)]; [c.tube([(x, 6, -3), (x, 15, -3.6)], [.7], 'n gold') for x in (-3, 3)]; c.hull((0, 12.6, -3.4), slab(3.4, 1.8, .5), 'n plum'); return cut(c)
def bank():
    c = canvas(50, 50, 12); c.hull((0, 13, -2), slab(12, 13, 6), 'n wall'); c.hull((0, 27, -2), slab(13.6, 1.4, 7.6), 'n gold'); c.hull((0, 31, -2), drum(4, 8, 18, 4), 'n gold'); [c.hull((x, 11, 5), drum(11, 1.4, 12), 'n paper') for x in (-10, -4, 4, 10)]; c.hull((0, 7, 4.4), slab(2.2, 7, .4), 'n dark')
    for x, n in ((-17, 6), (17, 4), (20.6, 7)): [c.hull((x, .9 + 1.7 * i, 5), drum(.8, 2.6, 14), 'n gold') for i in range(n)]
    return cut(c)
def pillow(): c = canvas(28, 40, 0); c.hull((0, 6, 0), slab(6, 6, 5, .8), 'n paper'); c.hull((0, 13, 0), slab(6.6, 1.6, 5.6, 1.4), 'n plum'); c.tube([(-8, 1, 6), (-8, 13, 6)], [.8], 'n gold'); c.tube([(8, 1, 6), (8, 13, 6)], [.8], 'n gold'); c.tube([(-8, 12, 6), (0, 9, 6.6), (8, 12, 6)], [.7], 'n plum'); return cut(c)


def nest_(k=1., m='n gold'):
    """A nest, and what they have carried into it looks out of it."""
    c = canvas(int(30 * k) + 6, int(26 * k) + 8, 10); c.hull((0, 4 * k, 0), drum(4 * k, 6 * k, 16, 9.4 * k), 'n nest'); c.hull((0, 8 * k, 0), drum(1 * k, 9.8 * k, 16), 'n nest'); [c.tube([(x * k, 7 * k, 0), (x * k * 1.2, h * k, 0)], [w * k], q) for x, h, w, q in ((-5, 14, 1.1, 'n silv'), (0, 17, 1.6, m), (5, 13, 1.2, 'n gold'))]; return cut(c)


AXLE = (68, 148)                                                               # above the roof of the helmet stand
FINDS = {}                                                                     # the bucket of spoons and the page are painted on the map


def wheel(turn):
    """A little wheel of spoons that turns on the helmet stand."""
    c = Canvas(28, 28, 14, 14, yaw=12, pitch=6)
    for i in range(4):
        q = np.radians(turn) + i * np.pi / 2; d = np.array([np.cos(q), np.sin(q), 0])
        c.tube([(0, 0, 0), d * 6], [.5], 'n silv'); c.blob(d * 6.6, (2, 2, .8), 'n silv')
    c.blob((0, 0, 1), 1.5, 'n gold'); return c.finish(MATS, front=1)[0]


def paint(open_way=True, step=1):
    yy, xx = np.mgrid[0:LAND, 0:W].astype(float); s = Map(); n, fine, broad = (noise(LAND, W, *q) for q in ((40, 4, 61), (6, 2, 9), (90, 3, 27))); pick = lambda pal, v: np.array([rgb(c) for c in pal], float)[np.clip(np.asarray(v).astype(int), 0, len(pal) - 1)] / 255
    s.a[:] = pick(('f4d48c', 'f8dc98', 'fae4a8', 'fcecbc'), .4 + 3 * (1 - yy / 150) + 1.2 * (broad - .5))                                                 # the light in which the tree stands
    # the trunk, and its two boughs
    def wood(d, half, u): m = d < half; t = 1.9 - 1.5 * u + 1.0 * np.sin(u * 9 + 5 * (n - .5)) * .6 + .8 * (fine - .5); s.a[m] = pick(('6c4840', '885c4c', 'a87858', 'c4946c', 'dcb484'), t)[m]; s.a[m & (d > half - 1.4) & (u > 0)] = rgb('54343c') / 255
    wood(np.abs(xx - 160 - 5 * np.sin(yy / 30)), 33 + 60 * np.clip((yy - 118) / 40, 0, 1) ** 2 + 16 * np.clip((30 - yy) / 30, 0, 1), (xx - 160) / 40)
    seg = lambda p: np.min(np.hypot(xx[..., None] - p[::3, 0], yy[..., None] - p[::3, 1]), -1)
    for p, w in (([(30, 114), (72, 112), (110, 124), (150, 112), (190, 104), (226, 108), (262, 96), (300, 118), (318, 122)], 6.5), ([(60, 78), (82, 72), (118, 82), (160, 70), (200, 63), (240, 59), (282, 60), (314, 50)], 6)): q = curve(p); d = seg(q); wood(d, w, (yy - np.interp(xx, *q[np.argsort(q[:, 0])].T)) / w)
    # the ground with its roots
    top = 146 + 5 * np.sin(xx / 24) - 7 * np.exp(-((xx - 160) / 70) ** 2); m = yy > top; s.a[m] = pick(('3c7450', '548854', '6c9c58', '8cb464', 'a8c878'), 2.1 + 1.8 * (broad - .5) + 1.6 * (n - .5) + .8 * (fine - .5))[m]; s.a[m & (yy < top + 1.4)] = rgb('c4dc88') / 255
    # the crown
    E = np.full(xx.shape, 9.)
    for x, y, a, b in ((44, 14, 66, 24), (150, 6, 88, 22), (252, 12, 80, 26), (308, 34, 32, 26), (8, 44, 26, 24)): e = ((xx - x) / a) ** 2 + ((yy - y) / b) ** 2 + .30 * (fine - .5) + .16 * np.sin(xx / 3.1) * np.sin(yy / 2.6); m = e < 1; s.a[m] = pick(('9c8c2c', 'bca438', 'd8c044', 'ecdc64', 'f8f094'), 3.3 - 2.2 * (yy - y + b) / (2 * b) + 1.6 * (n - .5) + .7 * (fine - .5))[m]; E = np.minimum(E, e)
    s.a[(E >= 1) & (E < 1.07)] = rgb('7c6c30') / 255
    # the way: planks from place to place
    stops = ORDER[:ORDER.index(UNTIL[step]) + 1]; path = curve([PLACES[q] for q in stops]); d = seg(path); m = d < 2.8; e = (d >= 2.8) & (d < 3.9); s.a[e] = s.a[e] * .55 + rgb('5c3c3c') / 255 * .45; L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(path, axis=0).T))]); k = np.argmin(np.hypot(xx[..., None] - path[::2, 0], yy[..., None] - path[::2, 1]), -1) * 2; s.a[m] = pick(('d8b078', 'f0d49c', 'fce8b8'), 1.2 + 1.1 * (fine - .5))[m]; s.a[m & (L[k] % 6 < 1.2)] = rgb('b48c60') / 255
    # clothes lines with cutlery, and nests in every fork of the tree
    T = [(26, 180, shrunk(ship.finish(ship.ship(ship.ALL, turn=0, words=False)), 150, 162, 5), .3), (68, 172, stand_(), .3), (109, 164, bucket_(), .25), (150, 166, crossing(), .25), (186, 156, page_(), .25), (228, 164, lane(), .3), (272, 158, scale_(), .3)]
    at = lambda q, f, dy=-2, k=.25: (PLACES[q][0], PLACES[q][1] + dy, f(), k)
    if step > 1: T += [at('doorframe', frame_), at('nursery', gutter, 2)]
    if step > 2: T += [at('roomwindow', window_)]
    if step > 3: T += [at('smallcoat', coat_), at('coatcheck', cloaks), at('pencil', pencil_), at('favourites', hall), at('cabinetwindow', window_), at('topshelf', cabinet), at('weighed', tag_)]
    if step > 4: T += [at('smallprint', page_), at('longreceipt', page_), at('smallchair', chair_), at('counting', bank), at('notforsale', pillow)]
    T += [(x, y, nest_(k, q), .2) for x, y, k, q in ((38, 110, .8, 'n gold'), (16, 58, .9, 'n gold'), (308, 50, .7, 'n gold'), (180, 64, .55, 'n silv'))]
    if step > 4:                                                                                                        # the bill: it runs from the ground up into the crown
        q = curve([(156, 146), (168, 128), (150, 112), (166, 92), (152, 74), (160, 50), (150, 24)]); d = seg(q); s.a[d < 5.4] = rgb('fffaea') / 255; s.a[(d >= 5.4) & (d < 6.6)] = rgb('946c54') / 255; s.a[(d < 3.6) & (yy % 4 < 1.2)] = rgb('b4a0a8') / 255
    for x, y, t, k in sorted(T, key=lambda t: t[1]): s.put(t, x, y, k)
    [s.glow(x, y, r, 'ffd070', k) for x, y, r, k in ((226, 150, 20, .22), (270, 136, 24, .25))]; step > 1 and s.glow(290, 98, 16, 'ffc860', .4); step > 3 and [s.glow(x, y, r, 'ffc860', .35) for x, y, r in ((146, 94, 22), (72, 80, 14))]; step > 4 and s.glow(236, 34, 24, 'ffdc70', .35)
    # what has not been told yet lies in golden haze
    if step < 5:
        lim = {1: 128, 2: 128, 3: 128, 4: 0}[step] + 0 * xx; fog = np.clip((lim - yy + 14 * (n - .5) + 10 * (broad - .5)) / 16, 0, 1)
        if step in (2, 3): fog *= 1 - np.clip(1.6 - np.hypot((xx - 290) / (32 if step < 3 else 36), (yy - 112) / 26), 0, 1); step > 2 and np.multiply(fog, 1 - np.clip(1.7 - np.hypot((xx - 254) / 20, (yy - 112) / 20), 0, 1), out=fog)
        if step == 4: fog = np.clip((56 - yy + 12 * (n - .5) + 10 * (broad - .5)) / 12, 0, 1) * np.clip((xx - 92) / 16 + (52 - yy) / 12, 0, 1)
        band = pick(('f4d898', 'f8e0a8', 'fce8b8', 'fef2d0'), 1.9 + 1.8 * (broad - .5) + 1.5 * (n - .5)); k = (np.round(fog * 4) / 4 * .86)[..., None]; s.a = s.a * (1 - k) + band * k
    return s.a


if __name__ == '__main__':
    from PIL import Image; from concurrent.futures import ProcessPoolExecutor
    import functools
    with ProcessPoolExecutor(4) as ex: a = list(ex.map(functools.partial(paint, True), (1, 2, 4, 5)))
    a = np.concatenate([np.concatenate(a[:2], 1), np.concatenate(a[2:], 1)]); Image.fromarray(np.uint8(np.clip(a, 0, 1) * 255)).resize((1920, a.shape[0] * 3), 0).save('/tmp/v.png')
