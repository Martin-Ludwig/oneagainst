"""Paints the places of the thirty-seventh act: python3 art/scene_jail.py [place] [layer]

outerdoors   a cube of doors on a meadow, and people on blankets who have been waiting since lunch. _empty_far: they have gone home, it is night and one door stands open
innercell    a round room, its wall is nothing but locks. _open_far: a door stands open in it, behind it lies the meadow"""
import os, shutil, sys
import numpy as np
import scene_low as low
from raster import hexc, rot, slab
from clock import disc, drum
from scene import C, W, clamp, noise, ramp
from scene_bill import R, person
from scene_even import box
from scene_inside import rbox
from scene_low import H, XX, YY, finish, glow, sky

low.SCRIPT = 'scene_jail.py'
low.SEA = low.SEA | {'grassj': (R('244c3c', '3c7450', '70a45c', 'b4d47c'), .05, .08), 'clothj': (R('8c7c94', 'd0c4c8', 'fcf0e0', 'ffffff'), .05, .04), 'stripj': (R('8c4c20', 'd08038', 'f4b868'), .05, .04), 'wickj': (R('54342c', '8c6040', 'c89c60', 'ecd09c'), .1, .08), 'brassj': (R('5c3414', '9c6420', 'dca038', 'fcd870', 'fffad0'), .5, .05), 'ironj': (R('1c2438', '384460', '64748c', 'a4b4c8', 'dce8f0'), .4, .04), 'tealj': (R('1c4c58', '2c7480', '5ca8a8', 'a4dcd0'), .1, .03), 'plumj': (R('4c2c64', '7c5098', 'ac84c4', 'dcc0ec'), .1, .03)}
el = lambda x, y, a, b: np.hypot((XX - x) / a, (YY - y) / b) < 1
DOORS = (('1c4c58', '3c8088', '74b4ac'), ('4c2c64', '7c5498', 'b08cc8'), ('8c4c20', 'c88040', 'f0b870'), ('8c7c64', 'd0bc98', 'f4e8c8'), ('24485c', '4c7ca4', '8cb8d4'), ('3c5c34', '6c9450', 'a8c878'), ('4c3038', '805448', 'b88868'))


def door(img, x, y, w, h, c, r, only=None, lit=False, slant=0.):
    """One door out of the wall of doors. slant: how much it narrows with the perspective."""
    a, b, d = c; kind = int(r.integers(4)); m = lambda g: (np.abs(XX - x) < w / 2 + g) & (np.abs(YY - y - slant * (XX - x)) < h / 2 + g) & (True if only is None else only); img[m(1.6)] = C('2c2440'); img[m(0)] = C(b if not lit else 'ffe8a0'); q = m(0) & (XX < x - w / 2 + 2); img[q] = C(d)
    if lit: glow(img, x, y, h, 'ffd880', .3); return
    Y = YY - y - slant * (XX - x)
    for yy, hh in {0: ((-h * .22, h * .16), (h * .2, h * .18)), 1: ((0, h * .36),), 2: ((-h * .28, h * .09), (0, h * .09), (h * .28, h * .09)), 3: ((-h * .24, h * .12),)}[kind]: q = m(0) & (np.abs(XX - x) < w * .3) & (np.abs(Y - yy) < hh); img[q] = C(a); img[q & (np.abs(Y - yy) < hh - 1.4) & (np.abs(XX - x) < w * .3 - 1.2)] = C(b if kind != 3 else 'a8d0d8')
    img[m(0) & (np.hypot(XX - x - w * .36, Y - 1) < 1.7)] = C('fcd870')


def cube(img, x0, x1, y0, y1, side=74, night=False):
    """The front, and the side that looks to the left."""
    r = np.random.default_rng(12); box(img, x0, y0, x1, y1, '5c6480'); cw, ch = (x1 - x0) / 8, (y1 - y0) / 5
    for j in range(5):
        for i in range(8): door(img, x0 + cw * (i + .5), y0 + ch * (j + .5), cw * .76, ch * .84, DOORS[int(r.integers(7))], r, lit=night and (i, j) == (6, 4))
    s = (XX < x0) & (XX > x0 - side) & (YY > y0 + (x0 - XX) * .16) & (YY < y1 - (x0 - XX) * .06); img[s] = C('3c4460')
    for i in range(3):
        for j in range(5): u = (i + .5) / 3; x = x0 - side * u; hh = (y1 - y0) - side * u * .22; door(img, x, y0 + side * u * .16 + hh * (j + .5) / 5, side / 3 * .72, hh / 5 * .82, tuple(DOORS[int(r.integers(7))][k] for k in (0, 0, 1)), r, only=s, slant=-(.16 - .22 * (j + .5) / 5))
    img[(np.abs(XX - x0) < 1.4) & (YY > y0) & (YY < y1)] = C('d0d8e4'); t = (YY > y0 - 7) & (YY < y0) & (XX > x0 - side * (YY - y0 + 7) / 7 * 0 - 2) & (XX < x1); img[t] = C('d8dce8'); img[t & (YY > y0 - 2)] = C('8c94ac')


def far_outerdoors(empty=False):
    n, f = noise(H, W, 90, 3, 5) - .5, noise(H, W, 6, 2, 8) - .5
    img = sky((0, '1c2458'), (.5, '3c5088'), (1, '7484ac')) if empty else sky((0, '6cb0d8'), (.5, 'a8d8e4'), (1, 'f4f4d8'))
    if empty: r = np.random.default_rng(3); [img.__setitem__((np.abs(XX - x) < 1) & (np.abs(YY - y) < 1), C('dce0fc')) for x, y in zip(r.integers(4, 716, 60), r.integers(4, 120, 60))]
    else:
        for x, y, a, b in ((96, 40, 60, 12), (150, 50, 44, 10), (250, 26, 40, 9)): q = np.hypot((XX - x) / a, (YY - y) / b) + .3 * f < 1; img[q] = C('fcfcf4')
    for y0, amp, sc, c0, c1 in ((168, 9, 80, '5c9c8c', '9cc8a4'), (190, 7, 54, '4c8c5c', '90c070')): t = y0 + amp * np.sin(XX / sc + y0); q = YY > t; img[q] = ramp(clamp(1 - (YY - t) / 40 + .4 * n), [(0, c0), (1, c1)])[q]; img[q & (YY < t + 1.6)] = C('dcecA4')
    cube(img, 356, 640, 8, 204, 84, empty); img[(YY > 200) & (YY < 212) & (XX > 262) & (XX < 650)] *= np.array([.62, .70, .66])
    if not empty:                                                     # they have brought blankets, and one has a flag
        for i, (x, y, k) in enumerate(((36, 212, 1.05), (92, 206, .9), (150, 210, 1.), (214, 204, .85), (676, 210, 1.), (330, 213, .95), (442, 215, 1.05), (566, 214, 1.))):
            q = el(x, y, 30 * k, 5 * k); img[q] = C(('f4e4c0', 'c4a4d8', '8cc4c4', 'f0b870', 'c4a4d8', 'f4e4c0', 'c4a4d8', '8cc4c4')[i]); img[q & (np.floor((XX + YY) / 7) % 2 == 0)] = C('fcfaf0')
            for d, co in ((-11, i), (9, i + 2)): c = ('4c7ca4', '7c5498', 'c88040', '4c8c5c', '805448')[co % 5]; person(img, x + d * k, y, k * .72, c, ('f0c8a0', 'b47c58', 'd8b090')[(i + co) % 3], ('fce498', None, '7c5498', None)[(i + co) % 4])
        img[(np.abs(XX - 60) < 1) & (YY > 164) & (YY < 208)] = C('805448'); q = (XX > 61) & (XX < 82) & (np.abs(YY - 171 - 1.6 * np.sin(XX / 4)) < 6); img[q] = C('f0b870')
    else: img[:] = img * .74 + np.array([.05, .06, .16]) * .26; glow(img, 356 + 284 / 8 * 6.5, 184, 90, 'ffd880', .5)
    finish(img, 'outerdoors', .45, .07)


def far_innercell(open_=False):
    """A wall that goes round. Locks of every size sit in it like stones."""
    n, f = noise(H, W, 80, 3, 5) - .5, noise(H, W, 5, 2, 8) - .5; img = ramp(clamp(.40 + .2 * n + .06 * f - np.abs(XX - 372) / 1100), [(0, '1c2844'), (.5, '34486c'), (1, '6c84a4')]); r = np.random.default_rng(9)
    for j in range(7):
        for i in range(17):
            a = (i - 8 + .5 * (j % 2)) * .176; x, y = 372 + 390 * np.sin(a), 18 + 31 * j - 10 * np.cos(a) + 6; k = np.cos(a); w = (13 + 3 * r.random()) * k; h = 12
            if open_ and abs(x - 372) < 46 and y > 60: r.integers(5); continue
            c = (('6c4818', 'b07c28', 'ecc058'), ('48546c', '7c8ca8', 'c4d0dc'), ('3c5c64', '5c9090', 'a0ccc4'), ('5c4470', '8c70a4', 'c4a8d4'), ('7c5038', 'b47c54', 'e4b88c'))[int(r.integers(5))]; top = (np.abs(np.hypot((XX - x) / (w * .62), (YY - y + h * .8) / (h * .72)) - 1) < .26) & (YY < y - h * .5); img[top] = C('a8b4c8'); img[top & (XX < x)] = C('dce4ec')
            m = (np.abs(XX - x) < w) & (np.abs(YY - y) < h * .72); img[(np.abs(XX - x) < w + 1.4) & (np.abs(YY - y) < h * .72 + 1.4)] = C('1c2038'); img[m] = C(c[1]); img[m & (YY < y - h * .40)] = C(c[2]); img[m & (YY > y + h * .46)] = C(c[0]); img[np.hypot((XX - x) / k, YY - y + 1) < 2.7] = C('1c2038'); img[(np.abs(XX - x) < 1.1) & (YY > y) & (YY < y + 5)] = C('1c2038')
    img[:] = img * .84 + C('54688c') * .16
    if open_:
        x = 372; rbox(img, x - 42, 66, x + 42, 214, 20, '1c2038'); rbox(img, x - 39, 69, x + 39, 214, 18, 'b07c28'); q = rbox(img, x - 33, 75, x + 33, 214, 14, 'a8d8e4'); img[q] = ramp(clamp((YY - 75) / 140), [(0, '8ccce4'), (.5, 'd8f0e4'), (.56, 'a4cc74'), (1, '5c9c5c')])[q]; [img.__setitem__(q & el(a, b, 9, 4), C(c)) for a, b, c in ((356, 170, 'f4e4c0'), (386, 178, 'c4a4d8'))]; [person(img, a, b, .5, c, 'f0c8a0') for a, b, c in ((354, 170, '7c5498'), (386, 178, 'c88040'))]; m = (XX > x + 33) & (XX < x + 78) & (np.abs(YY - 146 - .16 * (XX - x - 33)) < 72 + .1 * (XX - x - 33)); img[m] = C('805448'); img[m & (XX > x + 72)] = C('4c3038'); glow(img, x, 150, 200, 'e4f8dc', .42)
    else: rbox(img, 336, 60, 408, 214, 20, '1c2038'); rbox(img, 339, 63, 405, 214, 18, '6c4818'); rbox(img, 344, 68, 400, 214, 15, '805448'); [box(img, 344, y, 400, y + 8, '5c6884') for y in (92, 134, 176)]; [box(img, 344, y, 400, y + 2, 'c4d0dc') for y in (92, 134, 176)]; [img.__setitem__(el(a, y + 4, 2, 2), C('ecf4fc')) for a in (350, 394) for y in (92, 134, 176)]; box(img, 398, 80, 401, 212, 'e4f8dc'); glow(img, 402, 150, 40, 'd8f8e0', .34)
    box(img, 0, 214, W, 218, '1c2038'); box(img, 0, 218, W, H, '2c3450'); [glow(img, x, 40, 90, 'ffd890', .25) for x in (160, 584)]; finish(img, 'innercell', .45, .08)


# ---------------------------------------------------------------- what stands there

def picnic(seed=1):
    """A blanket with a basket and a cake on which something has been written for six years."""
    def paint(c): c.hull((0, .8, 0), slab(30, .8, 15), 'clothj'); [c.hull((x, 1.8, 0), slab(3, .4, 15), 'stripj') for x in (-20, -7, 7, 20)]; c.hull((-13, 8, 0), drum(7, 8, 18, 10), 'wickj'); c.tube([(-23, 15, 0), (-13, 27, 0), (-3, 15, 0)], [1.6], 'wickj'); c.hull((13, 6, 3), drum(4, 9, 20), 'clothj'); c.hull((13, 10.6, 3), drum(1, 9.4, 20), 'plumj'); c.hull((13, 2.4, 3), drum(.8, 12, 20), 'ironj')
    return 70, 46, 14, 22, paint, None


def frame_door(seed=1):
    """A door that has been left over. It stands on the meadow and leads to the meadow."""
    def paint(c): [c.hull((x, 32, 0), slab(3, 32, 4, 1), 'ironj') for x in (-18, 18)]; c.hull((0, 64, 0), slab(21, 3, 4, 1), 'ironj'); c.hull((0, 31, 0), slab(15, 30, 2, 1), 'tealj' if seed % 2 else 'plumj'); [c.hull((0, y, 2.4), slab(9, 10, .6, 1), 'plumj' if seed % 2 else 'tealj') for y in (18, 44)]; c.blob((11, 31, 4), 2.4, 'brassj')
    return 54, 78, 22, 10, paint, None


def lockpile(seed=1):
    """Locks that she has taken off again, because they were not good enough."""
    def paint(c):
        r = np.random.default_rng(seed)
        for i, (x, y, z) in enumerate(((-14, 8, 4), (4, 8, 7), (19, 7, 2), (-6, 21, 1), (10, 20, 2), (2, 33, 0))[:4 + seed % 3]): Q = rot('z', r.uniform(-30, 30)); q = lambda *v: np.array([x, y, z]) + Q @ np.array(v, float); c.tube([q(-4, 3, 0), q(-4, 10, 0), q(0, 13, 0), q(4, 10, 0), q(4, 3, 0)], [1.6], 'ironj'); c.hull(q(0, -1, 0), slab(7.4, 6.4, 3.6, 1.4), ('brassj', 'tealj', 'plumj')[int(r.integers(3))], R=Q)
    return 62, 62, 16, 10, paint, None


def stool(seed=1):
    def paint(c): [c.tube([(x * .7, 24, z * .7), (x, 0, z)], [2], 'wickj') for x in (-9, 9) for z in (-8, 8)]; c.hull((0, 26, 0), drum(2.6, 11, 18), 'wickj'); c.hull((0, 32, 0), drum(4, 4.6, 16), 'clothj'); c.tube([(4, 34, 0), (8, 33, 0), (4.6, 30, 0)], [1], 'clothj')
    return 34, 46, 20, 12, paint, None


low.PLACES |= {'outerdoors': ('9cc4a4', 'cce0b4', '244438', '5c8c64', [(picnic, 4, 1.25), (frame_door, 150, .5, 2), (picnic, 268, .36), (frame_door, 616, .66, 1), (picnic, 716, 1.25)]),
               'innercell': ('54688c', '8ca4bc', '1c2438', '48587c', [(lockpile, 6, 1.3, 2), (stool, 142, .5), (lockpile, 262, .34, 1), (lockpile, 612, .7, 2), (stool, 716, 1.3)])}


def meadow(g):
    img = g['pick'](.50 + .22 * (g['mid_'] - .5) + .24 * (g['fine'] - .5) + .16 * g['pool'], '244c3c', '3c7450', '64a058', '94c470', 'cce494'); r = np.random.default_rng(4)
    for x, y, c in zip(r.integers(0, g['w'], 90), r.integers(int(g['line']) - 30, img.shape[0], 90), r.integers(0, 3, 90)): q = np.hypot(g['xx'] - x, (g['yy'] - y) * 1.6) < 2.2; img[q] = C(('fcf4d0', 'f4d878', 'd8b4f0')[c])
    return img


def slabs(g):
    """Round slabs, one ring in the other, and in the middle a keyhole."""
    d = np.hypot((g['xx'] - g['w'] / 2) / 1., (g['yy'] - g['line'] - 6) * 3.4); a = np.arctan2((g['yy'] - g['line'] - 6) * 3.4, g['xx'] - g['w'] / 2); i = np.floor(d / 46); s = np.floor(a * (4 + 2 * i) / np.pi + .5 * (i % 2)); k = (np.sin(i * 7.3 + s * 3.9) * .5); img = g['pick'](.42 + .16 * k + .12 * (g['fine'] - .5) + .14 * (g['mid_'] - .5) + .12 * g['pool'], '1c2438', '34405c', '586884', '8c9cb4', 'c4d0dc'); e = (np.abs((d / 46) % 1 - .5) > .47) | ((np.abs((a * (4 + 2 * i) / np.pi + .5 * (i % 2)) % 1 - .5) > .485) & (d > 46)); img[e] = C('1c2438')
    return img


low.FLOORS |= dict(outerdoors=meadow, innercell=slabs); low.FRONTS |= {p: (lambda s, r, a, b, q=q: [s.heap(x, 212, 104, 38, [(0, q[0]), (.55, q[1]), (1, q[2])], int(x)) for x in (0, 720)]) for p, q in dict(outerdoors=('1c3c34', '3c6c4c', '84b46c'), innercell=('1c2438', '34486c', '6c84a4')).items()}; low.NEAR |= dict(outerdoors=('1c3c34', '3c6c4c'), innercell=('1c2438', '34486c')); low.RAYS |= dict(outerdoors=('fcfce0', 90, 4, 74, 6), innercell=('d8f0e8', 84, 4, 70, 5))
ALL = ('outerdoors', 'innercell'); SHADE = dict(outerdoors='1c3830', innercell='141c34'); MORE = dict(outerdoors='empty', innercell='open')


def ground(place): keep = low.PLACES[place]; low.PLACES[place] = (*keep[:2], SHADE[place], *keep[3:]); low.ground(place); low.PLACES[place] = keep


def far(place): here = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets'); globals()[f'far_{place}'](True); shutil.move(f'{here}/{place}_far.png', f'{here}/{place}_{MORE[place]}_far.png'); globals()[f'far_{place}']()


if __name__ == '__main__':
    a = sys.argv[1:]
    for p in [x for x in a if x in ALL] or ALL:
        for t in [x for x in a if x not in ALL] or ['far', 'mid', 'ground', 'near', 'rays']: far(p) if t == 'far' else ground(p) if t == 'ground' else getattr(low, t)(p)
