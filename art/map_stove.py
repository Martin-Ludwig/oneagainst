"""The map of Behind the Stove, painted by art/map.py: a whole country in the dark, seen by the light of its few lamps. Above everything hangs the old sun, a round black lid.

paint(open_way, step, lit). step 1: the harbour and Match Street, 2: the grey sea with its plates, 3: the fields below the table, 4: the sewing basket (the only bright house, bright=False after the act), 5: the rug. Whatever comes later lies in soot. lit: after the 49th act the sun is on."""
import numpy as np
import map as green, ship
from clock import disc, drum
from map import LAND, MATS, W, Map, canvas, curve, done as cut, rgb
from map_even import shrunk
from minihopper import sits
from raster import Canvas, hexc, rot, slab
from scene import noise

R = lambda *c: [hexc(x) for x in c]
MATS |= {'s wood': (R('5c4434', '94704c', 'd0a470', 'f4d8a8'), .05), 's head': (R('84380c', 'c86820', 'f4a044', 'fcd490'), .2), 's box': (R('24345c', '3c5890', '6c90c8', 'a8c8ec'), .06), 's green': (R('1c4848', '30706c', '60a49c', 'a4d8cc'), .06), 's plum': (R('3c2450', '643c78', '945ca4', 'c494cc'), .08), 's card': (R('6c5c50', 'a08c74', 'd4bc9c', 'f4e4c8'), .05), 's dark': (R('10122a', '1c2040', '303860'), .08),
         's lamp': (R('f0983c', 'fcc858', 'ffeaa0', 'ffffff'), 'glow'), 's tin': (R('3c4664', '6c7a98', 'a8b4cc', 'e0e8f4', 'ffffff'), .5), 's plate': (R('8c94b4', 'c4cce0', 'f0f4fc', 'ffffff'), .3), 's gold': (R('84501c', 'c88c2c', 'f4cc50', 'fff4ac'), .35), 's leaf': (R('24543c', '40845c', '74b468', 'b4dc90'), .08), 's rope': (R('6c5434', 'a88c58', 'dcc48c'), .04), 's iron': (R('181a30', '2c3050', '4c5478', '747ca0'), .2), 's bread': (R('7c4c24', 'b88040', 'e4b46c', 'f8dca4'), .05), 's wool': (R('4c2c5c', '7c4c88', 'ac78b4', 'd8b0dc'), .03), 's shoe': (R('3c2420', '6c4034', 'a0684c', 'd09c74'), .2)}
PLACES = dict(stoveflap=(26, 172), freshbox=(68, 174), ticket_ladle=(108, 166), sootport=(150, 168), warm_crack=(186, 154), match=(226, 166), kick=(270, 158), photo=(305, 146), plates=(292, 110), pan=(252, 86), whirl=(218, 102), names=(180, 90), crumbs=(146, 104), thimble=(108, 118), pins=(72, 106), thread=(116, 74), ribbons=(156, 62), shoe=(196, 56), rug=(236, 52))
UNTIL = {1: 'kick', 2: 'whirl', 3: 'crumbs', 4: 'ribbons', 5: 'rug'}; ORDER = list(PLACES)


def hut(c, x, y, z, w, h, d, m, lit=0, door=True):
    """A matchbox on its end."""
    c.hull((x, y + h, z), slab(w, h, d, .4), m); c.hull((x, y + 2 * h + .8, z), slab(w * .86, .9, d * .8, .2), 's card'); c.hull((x + w + .3, y + h, z), slab(.4, h * .94, d * .8, .1), 's dark')
    for i, (u, v) in enumerate(((-.45, 1.5), (.45, 1.5), (-.45, .9), (.45, .9))): c.hull((x + u * w, y + v * h, z + d + .2), slab(w * .24, h * .16, .2, .1), 's lamp' if lit & 1 << i else 's dark')
    if door: c.hull((x, y + h * .26, z + d + .2), slab(w * .26, h * .26, .3, .1), 's wood')


def flap(): c = canvas(30, 30, 8); c.hull((0, 9, -1), slab(12, 9, 1.4, .4), 's iron'); c.hull((0, 7, .8), slab(5.6, 7, .6, .4), 's wood'); c.hull((0, 7, 1.6), slab(3.8, 5.2, .3, .2), 's card'); c.blob((3, 7, 2.4), .9, 's gold'); c.blob((-8, 13, 1.6), 1.6, 's lamp'); return cut(c)
def freshbox():
    """The inn: something that fell out of the sky this morning."""
    c = canvas(42, 38, 18); c.hull((0, 9, 0), slab(12, 9, 8, 1), 's card', R=rot('z', 7)); c.hull((0, 9, 8.4), slab(3, 6, .4, .2), 's dark', R=rot('z', 7)); c.hull((-7, 11, 8.4), slab(2.2, 2.4, .3, .1), 's lamp', R=rot('z', 7)); c.hull((7, 10, 8.4), slab(2.2, 2.4, .3, .1), 's lamp', R=rot('z', 7)); [c.hull((q, 19.4, 0), slab(5, .5, 8, .1), 's bread', R=rot('z', a)) for q, a in ((-9, 34), (8, -18))]; return cut(c)
def ladle(): c = canvas(30, 44, 10); c.hull((0, 5, 0), drum(5, 5, 18, 8.4), 's tin'); c.tube([(7.4, 8, 0), (9, 26, -1), (6, 33, -1), (4, 31, -1)], [1.1], 's tin'); c.hull((-1, 6, 6.6), slab(2.4, 2.4, .8, .2), 's wood'); c.blob((-1, 6.4, 7.6), 1.1, 's lamp'); return cut(c)
def port():
    """Three houses at the water, and two spoons with leaves for sails."""
    c = canvas(62, 46, 14); [hut(c, *q) for q in ((-15, 0, -5, 5, 8, 4, 's box', 1), (-4, 0, -7, 5, 11, 4, 's green', 4), (8, 0, -5, 5.4, 7, 4, 's plum', 2))]
    for x, z, m in ((-10, 9, 's leaf'), (13, 8, 's leaf')): c.hull((x, 1.2, z), disc(6, 1.2, 14), 's tin'); c.tube([(x + 5, 1.6, z), (x + 13, 4, z)], [.7], 's tin'); c.tube([(x, 1, z), (x, 14, z)], [.5], 's wood'); c.blob((x + 2.6, 8.6, z), (3.2, 5, .8), m)
    c.tube([(2, 0, 4), (2, 12, 4)], [.7], 's wood'); c.blob((2, 13.6, 4), 1.9, 's lamp'); return cut(c)
def crack(): c = canvas(28, 34, 4); c.hull((0, 11, 0), slab(10, 11, 1.6, .6), 's iron'); c.poly([(-1, 22, 2), (2, 15, 2), (-.6, 10, 2), (2.6, 1, 2), (-2.6, 1, 2), (-3, 9, 2), (-.4, 14, 2)], 's lamp', normal=(0, 0, 1)); return cut(c)
def street(lit=5):
    c = canvas(66, 50, 14); [hut(c, *q) for q in ((-19, 0, -3, 5, 11, 4, 's green', lit & 1), (-8, 0, -7, 5, 8, 4, 's box', 0), (3, 0, -8, 4.6, 9, 4, 's plum', lit & 4), (13, 0, -6, 5, 12, 4, 's card', 0), (23, 0, -2, 4.4, 9, 4, 's box', lit & 2))]; [(c.tube([(x, 0, 5), (x, 11, 5)], [.6], 's wood'), c.blob((x, 12.4, 5), 1.7, 's lamp' if lit > 0 and x < 0 or lit > 7 else 's dark')) for x in (-7, 9)]; return cut(c)
def school():
    """The square with the school, and the wheel that stopped a hand's breadth from its door."""
    c = canvas(58, 48, 12); c.hull((6, 7, -2), slab(10, 7, 6, .3), 's card'); green.roof(c, 6, 14, -2, 11.4, 7.4, 6, 's wood'); c.hull((6, 23, -2), slab(2.4, 3, 2.4, .2), 's wood'); c.blob((6, 22.6, .8), 1.7, 's gold'); [c.hull((x, 8, 4.2), slab(1.8, 2.2, .3, .1), 's lamp') for x in (0, 12)]; c.hull((6, 4, 4.2), slab(2, 4, .3, .1), 's dark')
    c.hull((-13, 8, 5), drum(1.4, 6, 18), 's tin', R=rot('x', 86)); [c.hull((-13 + 7 * np.cos(a), 8 + 7 * np.sin(a), 5), slab(1.4, 1.4, 1.4, .2), 's tin', R=rot('z', np.degrees(a))) for a in np.linspace(0, 6.283, 9)[:-1]]; c.hull((-13, 8, 6.8), drum(.6, 2, 12), 's gold', R=rot('x', 86)); return cut(c)
def photo_(): c = canvas(26, 34, 14); c.hull((0, 11, 0), slab(8, 10, 1.2, .3), 's gold', R=rot('x', -8)); c.hull((0, 11, 1.4), slab(6, 8, .4, .1), 's card', R=rot('x', -8)); [c.blob((x, y, 2.4), r, m) for x, y, r, m in ((-2, 12, 1.9, 's shoe'), (2.4, 11.4, 1.9, 's gold'), (-2, 7.4, (2.4, 3, .8), 's plum'), (2.4, 7, (2.4, 2.8, .8), 's green'))]; return cut(c)
def isles():
    """Plates in the washing-up water. One of them carries a house."""
    c = canvas(66, 40, 14)
    for x, y, z, r in ((-18, 0, 4, 9), (2, 0, -4, 12), (20, 0, 5, 8)): c.hull((x, 1, z), drum(1, r * .7, 20, r), 's plate'); c.hull((x, 2.1, z), drum(.3, r * .62, 20), 's tin')
    hut(c, 1, 2, -5, 4.4, 7, 3.6, 's box', 2); hut(c, -18, 2, 3, 3.4, 5, 3, 's plum', 1); c.hull((20, 6, 4), drum(3.6, 3, 14, 3.8), 's plate'); c.tube([(24, 8, 4), (26.4, 6, 4), (23.6, 4, 4)], [.7], 's plate'); [c.blob((x, 1.6, z), r, 's plate') for x, z, r in ((-8, 9, 2.4), (-5, 10, 1.7), (10, 8, 2.2), (13, 9, 1.4))]; return cut(c)
def pan_(light=False):
    c = canvas(52, 50, 14); c.hull((0, 2.4, 0), drum(2.4, 11, 22, 13), 's iron'); c.tube([(12, 3.4, 0), (25, 5, 3)], [1.5], 's iron'); c.hull((-2, 12, 0), drum(8, 3.8, 18, 3), 's plate'); [c.hull((-2, y, 0), drum(1.2, 3.9 - .04 * y, 18), 's green') for y in (8, 14)]; c.hull((-2, 22, 0), drum(2, 2.6, 14), 's lamp'); c.blob((-2, 25, 0), (3.4, 2.4, 3.4), 's tin'); return cut(c)
def drain(light=True):
    """The dark drain with its whirl. The tall house beside it shines when everything is over."""
    c = canvas(60, 44, 24); [c.tube([(r * np.cos(a + r), .6, r * np.sin(a + r) * .9) for a in np.linspace(0, 5, 22)], [.8], 's plate') for r in (7, 11, 15)]; c.hull((0, .4, 0), drum(.5, 4.4, 18), 's dark')
    if light: c.hull((17, 10, -7), drum(10, 3, 16, 2.2), 's plate'); [c.hull((17, y, -7), drum(1.2, 3 - .03 * y, 16), 's green') for y in (6, 12)]; c.hull((17, 21.4, -7), drum(1.6, 2.2, 14), 's lamp'); c.blob((17, 24, -7), (2.8, 2, 2.8), 's tin')
    return cut(c)
def leg_():
    """A table leg with a small sign on it. It goes up further than anybody can see."""
    c = canvas(34, 74, 4); c.hull((0, 34, 0), drum(34, 5, 20, 6.4), 's wood'); [c.hull((0, y, 0), drum(1.4, 6.6, 20), 's shoe') for y in (6, 58)]; c.hull((0, 20, 6), slab(4.4, 2.6, .5, .3), 's card'); c.tube([(-3, 20.6, 6.8), (3, 20.6, 6.8)], [.4], 's dark'); return cut(c)
def fields():
    c = canvas(58, 36, 22); [c.hull((x, .6, z), slab(7.4, .6, 5, .3), m, R=rot('y', 6)) for x, z, m in ((-14, -4, 's bread'), (2, -6, 's leaf'), (17, -3, 's bread'), (-9, 8, 's leaf'), (8, 7, 's bread'))]; hut(c, 0, 0, 0, 4, 5, 3.4, 's plum', 3); [c.blob((x, 2, z), r, 's bread') for x, z, r in ((-15, -4, 2.4), (-9, -3, 1.6), (16, -3, 2.6), (9, 8, 2), (20, 0, 1.5))]; return cut(c)
def thimble_(): c = canvas(24, 26, 12); c.hull((0, 7, 0), drum(6, 5.4, 18, 4), 's tin'); c.blob((0, 13, 0), (4, 2.2, 4), 's tin'); c.hull((0, 1.4, 0), drum(1, 6, 18), 's gold'); c.hull((0, 5, 5), slab(1.6, 2.6, .6, .3), 's lamp'); return cut(c)
def basket(bright=True):
    """A sewing basket as a castle, with a light in every window."""
    c = canvas(70, 62, 14); c.hull((0, 11, 0), drum(11, 16, 24, 18), 's bread'); [c.hull((0, y, 0), drum(1.1, 16.4 + .1 * y, 24), 's wood') for y in (4, 11, 21)]; c.tube([(-17, 22, 0), (-14, 40, 0), (0, 46, 0), (14, 40, 0), (17, 22, 0)], [1.4], 's wood')
    [c.hull((17 * np.sin(a), y, 17 * np.cos(a)), slab(1.5, 2, .8, .1), 's lamp' if bright else 's dark', R=rot('y', np.degrees(a))) for a in (-.9, -.45, 0, .45, .9) for y in (8, 15)]
    for x, h, m in ((-9, 10, 's plum'), (0, 14, 's green'), (9, 9, 's box')): c.hull((x, 22 + h / 2, 0), drum(h / 2, 3.6, 16), m); c.hull((x, 22 + h, 0), drum(.8, 4.6, 16), 's card'); c.tube([(x, 22 + h, 0), (x, 30 + h, 0)], [.5], 's tin'); c.blob((x, 30 + h, 0), 1.2, 's gold')
    return cut(c)
def pins_(): c = canvas(34, 40, 6); [(c.tube([(x, 0, 0), (x * 1.1, h, 0)], [.7], 's tin'), c.blob((x * 1.1, h, 0), 2, m)) for x, h, m in ((-10, 24, 's gold'), (-6, 28, 's plum'), (6, 28, 's green'), (10, 24, 's gold'))]; c.hull((0, 24, 0), slab(8, 1.4, 1.2, .3), 's wood'); c.hull((0, 9, -1), slab(4.4, 9, .8, .2), 's plum'); return cut(c)
def reel(): c = canvas(24, 26, 14); c.hull((0, 1.2, 0), drum(1.2, 6, 18), 's wood'); c.hull((0, 7, 0), drum(4.6, 4.4, 18), 's green'); c.hull((0, 12.8, 0), drum(1.2, 6, 18), 's wood'); c.tube([(4, 6, 2), (9, 1, 5), (14, .6, 2)], [.5], 's green'); return cut(c)
def shoe_(): c = canvas(48, 46, 14); c.blob((-8, 6, 0), (9, 6, 6.4), 's shoe'); c.hull((5, 12, 0), slab(6.4, 12, 6, 2.4), 's shoe'); c.hull((-1, 1, 0), slab(15, 1.2, 6.4, .8), 's dark'); [c.hull((x, y, 6.2), slab(1.2, 1.4, .3, .1), 's lamp') for x, y in ((3, 9), (8, 9), (5, 16))]; c.tube([(5, 24, 0), (5, 37, 0)], [.6], 's wood'); c.poly([(5, 37, 0), (14, 34, 0), (5, 30, 0)], 's gold', normal=(0, 0, 1)); return cut(c)
def fluff(): c = canvas(56, 30, 14); [c.tube([(x, 0, z), (x + .8, 6 + (x * 7 + z) % 4, z), (x + 2.4, 8 + (x * 7 + z) % 4, z)], [1.3, 1, .5], 's wool') for z in (-6, 0, 6) for x in range(-22, 23, 4)]; c.blob((-4, 9, 2), (6, 5, 5), 's iron'); c.blob((-8, 13, 3), (1.4, 4, 1), 's iron'); c.blob((-6, 13.4, 3), (1.4, 4, 1), 's iron'); return cut(c)


AXLE = (108, 128)                                                              # above the ladle
FINDS = {}


def wheel(turn):
    """A leaf that turns in the warm air from the crack."""
    c = Canvas(28, 28, 14, 14, yaw=12, pitch=6)
    for i in range(3): q = np.radians(turn + 120 * i); d = np.array([np.cos(q), np.sin(q), 0]); c.tube([(0, 0, 0), d * 4], [.5], 's wood'); c.blob(d * 6.4, (2.6, 2.6, .8), 's leaf')
    c.blob((0, 0, 1), 1.5, 's head'); return c.finish(MATS, front=1)[0]


def paint(open_way=True, step=1, lit=False, bright=None):
    yy, xx = np.mgrid[0:LAND, 0:W].astype(float); s = Map(); n, fine, broad = (noise(LAND, W, *q) for q in ((40, 4, 71), (6, 2, 19), (90, 3, 37))); pick = lambda pal, v: np.array([rgb(c) for c in pal], float)[np.clip(np.asarray(v).astype(int), 0, len(pal) - 1)] / 255
    bright = (step < 5 and not lit) if bright is None else bright; k3 = lambda a, b: b if lit else a
    # the back of the stove: iron, and the floor in front of it
    s.a[:] = pick(k3(('1c2040', '242a4e', '2e365e', '3a436e'), ('a06c5c', 'bc8468', 'd49c74', 'e8b888')), 1.6 + 2.2 * (broad - .5) + .7 * (fine - .5)); s.a[(xx % 64 < 1) & (yy < 120)] = rgb(k3('141730', '80504c')) / 255; [s.a.__setitem__((np.hypot(xx % 64 - x, yy % 22 - 11) < 1.2) & (yy < 120), rgb(k3('4c5682', 'f0cc9c')) / 255) for x in (5, 59)]
    top = 138 + 5 * np.sin(xx / 30) + 4 * np.sin(xx / 13); m = yy > top; s.a[m] = pick(k3(('34344c', '44435c', '56536c', '6c667c', '847a8c'), ('8c6c4c', 'a88858', 'c4a468', 'dcc080', 'f0d8a0')), 2.1 + 1.8 * (broad - .5) + 1.6 * (n - .5) + .8 * (fine - .5))[m]; s.a[m & (yy < top + 1.4)] = rgb(k3('9c90a0', 'fce8b8')) / 255
    # the grey sea, right; the fields, middle; the wool, above on the right
    def field(cx, cy, a, b, pal, rim, seed): e = ((xx - cx) / a) ** 2 + ((yy - cy) / b) ** 2 + .5 * (n - .5) + .16 * np.sin(xx / 7 + seed) * np.sin(yy / 6); q = e < 1; s.a[q] = pick(pal, len(pal) * .5 + 1.6 * (broad - .5) + 1.2 * (fine - .5) + .6 * np.sin(yy / 1.7 + 2 * np.sin(xx / 15)))[q]; s.a[(e >= 1) & (e < 1.08)] = rgb(rim) / 255; return q
    if step > 1: field(262, 104, 74, 36, k3(('4c5c7c', '5c7090', '7088a4', '88a0b8'), ('4c90a8', '64acbc', '88c8cc', 'b0e0dc')), k3('a8bcd0', 'fcf4d8'), 0)
    if step > 2: field(160, 104, 38, 24, k3(('5c4c48', '745c50', '8c7058', 'a88868'), ('b08c4c', 'ccac5c', 'e0c878', 'f0e09c')), k3('302c40', '8c6440'), 2)
    if step > 3: field(98, 98, 56, 38, k3(('4c4058', '5c4c68', '705c7c', '887090'), ('a8785c', 'c49470', 'dcb088', 'f0cca4')), k3('28243c', '8c5c4c'), 4)
    if step > 4: field(240, 52, 60, 22, k3(('5c3868', '74487c', '8c5c94', 'a878ac'), ('8c5c98', 'a878b0', 'c498c4', 'dcbcd8')), k3('2c2040', '6c4478'), 6)
    # the old sun
    e = np.hypot((xx - 76) / 46, (yy - 26) / 22); q = e < 1; s.a[q] = pick(k3(('0c0e20', '14172c', '1c2038'), ('f8a030', 'fcc848', 'ffe888')), k3(1.2, 3.2 - 2.4 * e) + .8 * (fine - .5))[q]; [s.a.__setitem__(np.abs(e - r) < .035, rgb(k3('3c4468', 'fff8d8')) / 255) for r in (.98, .7, .42)]; s.a[np.hypot(xx - 76, yy - 26) < 2.6] = rgb(k3('08091a', 'c86c20')) / 255
    seg = lambda p: np.min(np.hypot(xx[..., None] - p[::3, 0], yy[..., None] - p[::3, 1]), -1)
    stops = ORDER[:ORDER.index(UNTIL[step]) + 1]; path = curve([PLACES[q] for q in stops]); d = seg(path); m = d < 2.6; e = (d >= 2.6) & (d < 3.8); s.a[e] = s.a[e] * .5 + rgb('1c1830') / 255 * .5; L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(path, axis=0).T))]); k = np.argmin(np.hypot(xx[..., None] - path[::2, 0], yy[..., None] - path[::2, 1]), -1) * 2; s.a[m] = pick(('c8a070', 'e4c090', 'f8dcac'), 1.2 + 1.1 * (fine - .5))[m]; s.a[m & (L[k] % 6 < 1.2)] = rgb('94704c') / 255
    at = lambda q, f, dy=-2, k=.3: (PLACES[q][0], PLACES[q][1] + dy, f(), k)
    T = [at('stoveflap', flap), at('freshbox', freshbox), at('ticket_ladle', ladle), at('sootport', port), at('warm_crack', crack), at('match', lambda: street(15 if lit else 5)), at('kick', school)]
    if step > 1: T += [at('photo', photo_), at('plates', isles), at('pan', pan_), at('whirl', lambda: drain(step > 2), 4)]
    if step > 2: T += [at('names', leg_), at('crumbs', fields, 2), (130, 84, leg_(), .3)]
    if step > 3: T += [at('thimble', thimble_), at('pins', pins_), (96, 92, basket(bright), .3), at('thread', reel), at('ribbons', thimble_)]
    if step > 4: T += [at('shoe', shoe_), at('rug', fluff, 2)]
    for x, y, t, k in sorted(T, key=lambda t: t[1]): s.put(t, x, y, k)
    if not lit:
        G = [(26, 164, 14, .4), (68, 164, 20, .3), (150, 156, 26, .4), (186, 146, 16, .4), (222, 154, 26, .34), (272, 146, 24, .32)] + ([(290, 100, 22, .22), (252, 66, 20, .4)] if step > 1 else []) + ([(238, 82, 18, .4)] if step > 2 else []) + ([(96, 74, 38, .5)] if step > 3 and bright else []) + ([(198, 44, 18, .36)] if step > 4 else []); [s.glow(x, y, r, 'ffb850', k) for x, y, r, k in G]
    else: s.glow(76, 26, 120, 'ffe090', .42)
    if step < 5:                                                                                                        # what has not been told yet lies in soot
        w = 14 * (n - .5) + 10 * (broad - .5); c = {1: (yy + w - 128), 2: np.maximum(yy + w - 128, xx + w - 196), 3: np.maximum(np.maximum(yy + w - 128, np.minimum(xx + w - 126, yy + w - 64)), -99), 4: yy + w - 60 + 0 * xx}[step]; c = np.maximum(c, 60 - 60 * np.hypot((xx - 76) / 52, (yy - 26) / 27)) if step else c
        if step == 4: c = np.maximum(c, 170 - xx + w)
        if step in (2, 3): c = np.where(yy < 62 + w * .4, np.minimum(c, yy + w - 60) if step == 2 else c, c); c = np.maximum(c, 60 - 60 * np.hypot((xx - 76) / 52, (yy - 26) / 27))
        fog = np.clip(-c / 16, 0, 1); band = pick(('12142a', '181b34', '20233e', '282c4a'), 1.9 + 1.8 * (broad - .5) + 1.5 * (n - .5)); k = (np.round(fog * 4) / 4 * .92)[..., None]; s.a = s.a * (1 - k) + band * k
    return s.a


if __name__ == '__main__':
    from PIL import Image; from concurrent.futures import ProcessPoolExecutor
    import functools
    with ProcessPoolExecutor(4) as ex: a = list(ex.map(functools.partial(paint, True), (1, 2, 3, 4, 5))) + [paint(True, 5, True)]
    a = np.concatenate([np.concatenate(a[:2], 1), np.concatenate(a[2:4], 1), np.concatenate(a[4:], 1)]); Image.fromarray(np.uint8(np.clip(a, 0, 1) * 255)).resize((1920, a.shape[0] * 3), 0).save('/tmp/v.png')
