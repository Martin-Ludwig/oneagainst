"""The map Under the Old Sun, painted by art/map.py: what lies on the other side of the rug, and the way up to the sun.

paint(open_way, step, lit). step 1: the drawer, up to the edge where the coach stands (act 47), 2: the bare floor under the broom (act 48), 3: the oven, up to the hob (act 49). Whatever comes later lies in soot. lit: afterwards the sun is on."""
import numpy as np
import map as green
from clock import disc, drum
from map import LAND, MATS, W, Map, canvas, curve, done as cut, rgb
from map_stove import R, freshbox, hut, shoe_
from raster import Canvas, rot, slab
from scene import noise

MATS |= {'o oak': (R('4c3034', '7c5444', 'b0845c', 'dcb488'), .05), 'o brass': (R('5c3814', 'a4701c', 'e0b044', 'fce89c'), .6), 'o tin': (R('3c4664', '7480a0', 'b4c0d4', 'f0f4fc'), .6), 'o cell': (R('1c2c5c', '34508c', '6484bc', 'a4c4ec'), .3), 'o band': (R('8c400c', 'd07c24', 'f4b050', 'fce4a4'), .2), 'o teal': (R('14484c', '247c7c', '54b8ac', 'a8ecd4'), .2), 'o cloth': (R('5c1420', 'a42430', 'dc4844', 'f88870'), .1), 'o bris': (R('6c5030', 'a88448', 'd8b870', 'f4e0a4'), .05), 'o coal': (R('10101f', '20213a', '383a56', '5c5f7c'), .15), 'o fire': (R('d86818', 'f89830', 'ffc454', 'fff0a0'), 'glow'), 'o skin': (R('84503c', 'b87c58', 'e4b088', 'fcdcb8'), .1), 'o sugar': (R('8090bc', 'b8c8e8', 'e8f0fc', 'ffffff'), .4)}
PLACES = dict(rugedge=(26, 172), fallenbox=(68, 174), bandbow=(108, 166), bands=(150, 168), lonelock=(186, 154), keys=(226, 166), coach=(270, 158), redthread=(305, 146), floor=(292, 110), window=(252, 86), ovendoor=(218, 102), handprint=(180, 90), flue=(146, 104), hob=(102, 82))
UNTIL = {1: 'coach', 2: 'floor', 3: 'hob'}; ORDER = list(PLACES)


def wool(): c = canvas(40, 26, 14); [c.tube([(x, 0, z), (x + .8, 6 + (x * 7 + z) % 4, z), (x + 2, 8 + (x * 7 + z) % 4, z)], [1.3, 1, .5], 's wool') for z in (-6, 0, 6) for x in range(-14, 11, 4)]; [c.tube([(x, .4, z), (x + 6, .4, z)], [.7], 's plum') for x, z in ((11, -6), (12, -2), (11, 2), (12, 6))]; return cut(c)
def bow_(): c = canvas(28, 24, 10); [c.tube([(0, 7, 0), (s * 5, 13, 0), (s * 10, 11, 0), (s * 9, 5, 0), (0, 7, 0)], [1.3], 'o band') for s in (-1, 1)]; [c.tube([(0, 7, 1), (s * 4, 0, 2)], [1.2, 1], 'o band') for s in (-1, 1)]; c.blob((0, 7, 1), 2.2, 'o band'); return cut(c)
def town():
    """The front of the drawer: batteries, corks and pegs, and a band across the way."""
    c = canvas(70, 48, 14); [c.hull((x, h, z), drum(h, 4, 16), 'o cell') for x, z, h in ((-20, -5, 8), (20, -6, 9))]; [c.hull((x, 2 * h, z), drum(2, 4.2, 16), 'o band') for x, z, h in ((-20, -5, 8), (20, -6, 9))]; hut(c, -9, 0, -7, 4, 10, 3, 'o oak', 5); hut(c, 9, 0, -7, 4.4, 7, 3.4, 'o teal', 2); c.hull((0, 8, -7), drum(2.6, 7, 22), 'o brass', R=rot('x', 86)); c.hull((0, 8, -4), drum(.6, 3.4, 16), 'o cell', R=rot('x', 86))
    for x, m in ((-26, 'o teal'), (4, 's plum'), (28, 'o teal')): c.tube([(x, 0, 6), (x, 13, 6)], [.8], 'o tin'); c.blob((x, 14, 6), 2.2, m)
    c.tube([(-26, 10, 6), (-11, 8.4, 6), (4, 11, 6), (16, 8.6, 6), (28, 10, 6)], [1], 'o band'); return cut(c)
def lock_(): c = canvas(26, 34, 8); c.hull((0, 7, 0), slab(8, 7, 3, 1.4), 'o brass'); c.tube([(-5, 13, 0), (-5, 21, 0), (0, 25, 0), (5, 21, 0), (5, 13, 0)], [1.6], 'o tin'); c.blob((0, 8.4, 3), 1.8, 's dark'); c.hull((0, 5, 3), slab(.8, 2.6, .4, .1), 's dark'); return cut(c)
def grove():
    """The back of the drawer: keys as trees."""
    c = canvas(62, 56, 12)
    for x, z, h, m in ((-20, -3, 26, 'o brass'), (-9, 3, 20, 'o tin'), (2, -5, 32, 'o brass'), (12, 4, 22, 's shoe'), (21, -3, 28, 'o tin')): c.tube([(x, 0, z), (x, h, z)], [1.3], m); c.tube([(x + 5 * np.cos(a), h + 5 + 5 * np.sin(a), z) for a in np.linspace(0, 6.283, 17)], [1.5], m); [c.hull((x + 3, y, z), slab(3, 1.1, 1, .3), m) for y in (3, 7)]
    return cut(c)
def coach_():
    """The coach on the edge, and the small door behind it."""
    c = canvas(58, 46, 12); c.hull((14, 11, -8), slab(8, 11, 1, .3), 's wood'); c.hull((14, 10, -7), slab(6, 9.4, .6, .2), 's lamp'); c.blob((18, 10, -6), 1, 'o brass')
    c.hull((-8, 11, 2), drum(6, 9, 22, 8), 'o sugar'); c.hull((-8, 18, 2), drum(1, 10, 22), 'o cell'); c.blob((-8, 19, 2), (9, 4, 9), 'o sugar'); c.blob((-8, 24, 2), 1.8, 'o brass'); c.hull((-9, 11, 11), slab(3, 3.4, .6, .2), 's plum'); [c.hull((x, 4, 9), drum(1, 4, 16), 'o brass', R=rot('x', 86)) for x in (-15, -1)]; return cut(c)
def redthread_(): c = canvas(30, 26, 14); c.tube([(-10, .8, 2), (-4, .8, -3), (3, .8, 2), (0, .8, 6), (-4, .8, 3), (4, .8, -2), (11, .8, 1)], [1.2], 'o cloth'); c.tube([(6, 0, -5), (6, 12, -5)], [.6], 's wood'); c.hull((6, 13, -5), slab(4.4, 2.6, .5, .2), 's card'); return cut(c)
def broomfield():
    """Bare boards, a track swept clean, and the head of the broom."""
    c = canvas(62, 60, 14); c.hull((4, 12, 0), slab(17, 3, 6, 1), 'o oak'); [c.tube([(4 + x, 10, z), (4 + 1.25 * x, 0, z * 1.3)], [1.2, .8], 'o bris') for z in (-4, 0, 4) for x in range(-15, 16, 3)]; c.tube([(4, 15, 0), (13, 44, -4)], [2.2], 's wood'); [c.blob((x, 1.4, z), r, 's iron') for x, z, r in ((-20, 6, 3), (-17, 8, 2), (-22, 9, 1.6))]; return cut(c)
def window_(lit=False): c = canvas(30, 34, 6); c.hull((0, 14, 0), slab(10, 10, 1.4, .6), 'o oak'); c.hull((0, 14, 1.4), slab(8, 8, .5, .2), 's lamp' if lit else 's box'); c.hull((0, 14, 2), slab(.6, 8, .4, .1), 'o oak'); c.hull((0, 14, 2), slab(8, .6, .4, .1), 'o oak'); return cut(c)
def oven(lit=False):
    """The oven door with its slits, and two matches on guard."""
    c = canvas(60, 50, 10); c.hull((0, 16, -4), slab(19, 16, 3, 1), 'o coal'); c.hull((0, 14, -.6), slab(14, 10, .6, .3), 's iron'); [c.hull((0, y, .4), slab(9, 1, .4, .2), 'o fire' if lit else 's dark') for y in (11, 14.6, 18)]; c.tube([(-13, 27, 1), (13, 27, 1)], [1.2], 'o brass')
    for x in (-19, 19): c.tube([(x, 0, 6), (x, 15, 6)], [1.4], 's wood'); c.blob((x, 17, 6), (2.6, 3.2, 2.6), 's head')
    return cut(c)
def hand_(): c = canvas(26, 32, 6); c.hull((0, 14, 0), slab(9, 12, 1, .5), 's iron'); c.blob((0, 10, 1.4), (4, 4.4, .8), 'o coal'); [c.tube([(x * .7, 12, 1.4), (x * 1.3, 19 - .3 * abs(x), 1.4)], [1.2], 'o coal') for x in (-4, -1.4, 1.4, 4)]; c.tube([(3, 9, 1.4), (7, 12, 1.4)], [1.2], 'o coal'); return cut(c)
def flue_():
    """The chimney: a pipe with a bend, and soot that looks out of it."""
    c = canvas(48, 66, 10); c.hull((4, 20, 0), drum(20, 7, 22), 's iron'); [c.hull((4, y, 0), drum(1.3, 8, 22), 'o coal') for y in (3, 22, 39)]; c.tube([(4, 38, 0), (2, 48, 0), (-12, 51, 0)], [6.6], 's iron'); c.hull((4, 9, 6.8), slab(3.4, 4.6, .8, .4), 's dark'); [c.blob((x, y, z), r, 'o coal') for x, y, z, r in ((-9, 3, 5, 3.4), (-13, 2, 8, 2.2), (15, 2, 6, 2.6))]; [c.blob((-9 + dx, 4, 8), .8, 's lamp') for dx in (-1.2, 1.2)]; return cut(c)
def hob_(lit=False):
    """The hob from its rim: a round black plate as large as a sky, and a crank that is still missing."""
    c = canvas(78, 58, 36); c.hull((0, 2, 0), drum(2, 28, 40), 's iron'); c.hull((0, 4.6, 0), drum(.8, 24, 40), 'o fire' if lit else 'o coal'); [c.tube([(r * np.cos(a), 5.8, r * np.sin(a)) for a in np.linspace(0, 6.283, 41)], [.8], 'o band' if lit else 's iron') for r in (9, 16, 22)]; return cut(c)


AXLE = (108, 146)                                                              # the tape measure of the drawer beside the bow
FINDS = {}


def wheel(turn):
    """A small brass wheel that turns when somebody walks by."""
    c = Canvas(28, 28, 14, 14, yaw=12, pitch=6); c.tube([(6.4 * np.cos(a), 6.4 * np.sin(a), 0) for a in np.linspace(0, 6.283, 21)], [1.1], 'o brass')
    for i in range(6): q = np.radians(turn + 60 * i); d = np.array([np.cos(q), np.sin(q), 0]); c.tube([d * 1.4, d * 8.6], [.9], 'o brass')
    c.blob((0, 0, 1), 1.9, 'o teal'); return c.finish(MATS, front=1)[0]


def paint(open_way=True, step=1, lit=False):
    yy, xx = np.mgrid[0:LAND, 0:W].astype(float); s = Map(); n, fine, broad = (noise(LAND, W, *q) for q in ((40, 4, 81), (6, 2, 29), (90, 3, 47))); pick = lambda pal, v: np.array([rgb(c) for c in pal], float)[np.clip(np.asarray(v).astype(int), 0, len(pal) - 1)] / 255; k3 = lambda a, b: b if lit else a
    # the kitchen behind it: a wall in the dusk
    s.a[:] = pick(k3(('242440', '2e2e4e', '3a3a5e', '4a4870'), ('c08870', 'd49c7c', 'e4b490', 'f4cca8')), 1.6 + 2.2 * (broad - .5) + .6 * (fine - .5))
    # the stove: its front goes up on the left, the top of it is a plain with the sun
    e = 236 + 3 * np.sin(yy / 9); q = (xx < e) & (yy < 126); s.a[q] = pick(k3(('181b34', '202442', '2a3056', '363d68'), ('7c4c50', '94605c', 'ac7868', 'c89078')), 1.7 + 1.8 * (broad - .5) + .7 * (fine - .5))[q]; s.a[q & (yy > 122)] = rgb(k3('0c0e20', '4c2c34')) / 255; s.a[(np.abs(xx - e) < 1.6) & (yy < 126)] = rgb(k3('5c6890', 'fcdcac')) / 255; [s.a.__setitem__(np.hypot(xx - x, yy - y) < 1.5, rgb(k3('5c6890', 'fcdcac')) / 255) for y in range(10, 122, 18) for x in (228,)]
    q = (yy < 74 + 2 * np.sin(xx / 16)) & (xx < 234); s.a[q] = pick(k3(('20243f', '2a2f50', '363c62', '464d78'), ('b87c58', 'd0986c', 'e8b884', 'fcd8a4')), 1.8 + 1.6 * (broad - .5) + 1. * (n - .5) + .6 * (fine - .5))[q]; s.a[(np.abs(yy - 74 - 2 * np.sin(xx / 16)) < 1.2) & (xx < 234)] = rgb(k3('7480ac', 'fff0c4')) / 255
    # the drawer: its floor of boards, a front edge, and the boards of the kitchen floor on the right
    top = 136 + 3 * np.sin(xx / 40); q = yy > top; b = np.floor(yy / 11); s.a[q] = pick(k3(('443440', '584450', '6e5660', '886c70', 'a4888a'), ('94684c', 'b08460', 'cca478', 'e4c090', 'f8dcac')), 1.8 + .9 * np.sin(b * 2.4) + 1.2 * (broad - .5) + .8 * (fine - .5) + .4 * np.sin(xx / 5 + 3 * np.sin(yy / 5 + b)))[q]; s.a[q & (yy % 11 < 1)] = rgb(k3('2c2030', '7c543c')) / 255; s.a[q & (yy < top + 2)] = rgb(k3('b89c98', 'fce8b8')) / 255
    q = (xx > 238) & (yy > 96 + 3 * np.sin(xx / 20)) & (yy < 136 + 3 * np.sin(xx / 40)); s.a[q] = pick(k3(('4c4048', '5c4c50', '70605c', '88746c'), ('b08c5c', 'c8a470', 'e0c08c', 'f4d8a8')), 1.6 + .8 * np.sin(np.floor((xx + yy * .7) / 15) * 1.9) + 1.2 * (broad - .5) + .7 * (fine - .5))[q]; s.a[q & ((xx + yy * .7) % 15 < 1)] = rgb(k3('2c2030', '7c543c')) / 255; s.a[q & (yy < 98 + 3 * np.sin(xx / 20))] = rgb(k3('9c8888', 'fcecc4')) / 255
    # wool at the lower left
    e = ((xx + 2) / 62) ** 2 + ((yy - 178) / 26) ** 2 + .3 * (n - .5); q = e < 1; s.a[q] = pick(k3(('5c3868', '74487c', '8c5c94', 'a878ac'), ('8c5c98', 'a878b0', 'c498c4', 'dcbcd8')), 1.8 + 1.4 * (broad - .5) + 1.2 * (fine - .5))[q]; s.a[(e >= 1) & (e < 1.12)] = rgb(k3('2c2040', '6c4478')) / 255
    # the way
    seg = lambda p: np.min(np.hypot(xx[..., None] - p[::3, 0], yy[..., None] - p[::3, 1]), -1); stops = ORDER[:ORDER.index(UNTIL[step]) + 1]; path = curve([PLACES[q] for q in stops]); d = seg(path); m = d < 2.6; e = (d >= 2.6) & (d < 3.8); s.a[e] = s.a[e] * .5 + rgb('1c1830') / 255 * .5; L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(path, axis=0).T))]); k = np.argmin(np.hypot(xx[..., None] - path[::2, 0], yy[..., None] - path[::2, 1]), -1) * 2; s.a[m] = pick(('c8a070', 'e4c090', 'f8dcac'), 1.2 + 1.1 * (fine - .5))[m]; s.a[m & (L[k] % 6 < 1.2)] = rgb('94704c') / 255
    at = lambda q, f, dy=-2, k=.3: (PLACES[q][0], PLACES[q][1] + dy, f(), k); T = [at('rugedge', wool), at('fallenbox', freshbox), at('bandbow', bow_), at('bands', town, -4), at('lonelock', lock_), at('keys', grove), at('coach', coach_)]; stove = lambda q, f, dy=-2: at(q, f, dy, .3)
    T += [stove('hob', lambda: hob_(lit), 0)] + ([at('redthread', redthread_), at('floor', broomfield)] if step > 1 else []) + ([at('window', lambda: window_(lit)), at('ovendoor', lambda: oven(lit)), at('handprint', hand_), at('flue', flue_)] if step > 2 else [])
    for x, y, t, k in sorted(T, key=lambda t: t[1]): s.put(t, x, y, k)
    if lit: s.glow(102, 78, 60, 'fff0a8', .34); s.glow(102, 78, 170, 'ffe090', .20)
    else: [s.glow(x, y, r, 'ffb850', k) for x, y, r, k in [(68, 164, 20, .34), (150, 154, 30, .34), (276, 146, 20, .4)] + ([(218, 92, 24, .20), (182, 158, 1, .1)] if step > 2 else [])]
    if step < 3:                                                               # soot over what has not been told: up on the right, and the whole stove but for its sun
        w = 14 * (n - .5) + 10 * (broad - .5); hide = yy + w - (128 if step == 1 else 84); hide = np.where(xx + w < 236, yy + w - 124, hide); hide = np.maximum(hide, 40 - 40 * np.hypot((xx - 102) / 44, (yy - 80) / 20)); fog = np.clip(-hide / 16, 0, 1); band = pick(('12142a', '181b34', '20233e', '282c4a'), 1.9 + 1.8 * (broad - .5) + 1.5 * (n - .5)); k = (np.round(fog * 4) / 4 * .92)[..., None]; s.a = s.a * (1 - k) + band * k
    return s.a


if __name__ == '__main__':
    from PIL import Image
    a = [paint(True, i) for i in (1, 2, 3)] + [paint(True, 3, True)]; a = np.concatenate([np.concatenate(a[:2], 1), np.concatenate(a[2:], 1)]); Image.fromarray(np.uint8(np.clip(a, 0, 1) * 255)).resize((1920, a.shape[0] * 3), 0).save('/tmp/v.png')
