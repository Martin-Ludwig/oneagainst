"""The map Seven Courses, painted by art/map.py: a menu card on a table cloth. Every place is a small drawing on the card.

paint(open_way, step). step: how many courses are finished, 0 to 4 (acts 58 to 61). A finished course has colour, the one that comes next stands there in grey, and what nobody has ordered yet lies under a silver cover."""
import numpy as np
import map as green
from map_backstage import *
import map_backstage as mb
from map_backstage import MATS
import map_littledoor
from map_littledoor import cottage

MATS |= {'c silver': (R('4c5470', '8c98b0', 'ccd4e4', 'ffffff'), .6), 'c apple': (R('4c7434', '88b044', 'c4dc78', 'f0f8b8'), .3), 'c sea': (R('1c5c80', '3c94b8', '84ccdc', 'd4f4f4'), .4), 'c lemon': (R('a87c1c', 'e8bc38', 'fce484', 'fffbd4'), .3), 'c ice': (R('5c8cb8', '9cc8e4', 'd4f0fc', 'ffffff'), .5), 'c brown': (R('643c28', 'a06c40', 'd4a068', 'f8d8a4'), .1)}
PLACES = dict(breadboard=(26, 172), backtable=(68, 174), word=(108, 166), tasteless=(150, 168), cushion=(186, 154), larder=(226, 166), somebodytoeatit=(270, 158), spoon=(305, 146), queueup=(292, 110), bowl=(252, 86), lowwater=(218, 102), bench=(180, 90), saltworks=(146, 104), catchoftheday=(102, 76), pinch=(108, 118), icebox=(72, 106))
COURSE = {1: ('breadboard', 'backtable', 'word', 'tasteless', 'cushion', 'larder', 'somebodytoeatit'), 2: ('spoon', 'queueup', 'bowl'), 3: ('lowwater', 'bench', 'saltworks', 'catchoftheday'), 4: ('pinch', 'icebox')}; ORDER = list(PLACES)


def cover():
    c = canvas(56, 40, 10); c.hull((0, 1, 0), drum(1.2, 20, 32), 'c silver'); c.blob((0, 3, 0), (16, 15, 16), 'c silver'); c.blob((0, 19.4, 0), 2.6, 'b sun'); return cut(c)


def stall(c, x, z, m, goods, k=1.):
    [c.tube([(x + 8 * s, 0, z + q), (x + 8 * s, 19, z + q)], [.8], 'b wood') for s in (-1, 1) for q in (-3, 3)]; c.hull((x, 4, z), slab(9, 4, 4.6, .4), 'c brown'); [c.blob((x - 6 + 4 * i, 9.6, z + 2), 2.2, goods) for i in range(4) if i != 2]
    for i in range(6): c.hull((x - 8.5 + 3.4 * i, 20, z + 1), slab(1.8, 1.4, 6.4, .3), m if i % 2 == 0 else 'b white', R=rot('x', 22))


def market():
    c = canvas(72, 50, 12); stall(c, -13, -4, 'b teal', 'c apple'); stall(c, 13, -4, 'd lidg', 'd lid'); c.hull((2, 3, 10), slab(5, 3, 4, .4), 'b wood'); [c.blob((2 + 3 * i, 7, 10), 2.2, 'c apple') for i in (-1, 0, 1)]; return cut(c)


def bellshelf():
    c = canvas(76, 58, 12)
    for y in (3, 22, 41): c.hull((0, y, 0), slab(26, 1.2, 6, .3), 'b wood'); [(c.blob((x, y + 3, 1), (5, 2, 4), 'd lid'), c.blob((x, y + 7, 1), 2.8, m), c.hull((x, y + 7.4, 1), drum(5.4, 5.2, 20), 'd glas') if i % 2 else c.blob((x, y + 13, 1), 1.2, 'b sun')) for i, (x, m) in enumerate(zip((-17, 0, 17), ('c apple', 'c brown', 'c lemon')))]
    [c.hull((27 * s, 24, 0), slab(1.4, 25, 6, .3), 'b wood') for s in (-1, 1)]; return cut(c)


def backdoor():
    c = canvas(68, 60, 12); c.hull((0, 20, -5), slab(22, 20, 4, .4), 'b teal'); c.hull((0, 42, -4), slab(25, 2, 6.4, .4), 'b wood'); c.hull((-2, 14, 0), slab(7.4, 14, .8, .3), 'b lamp'); c.hull((9.6, 14, 3), slab(4, 14, .8, .3), 'b wood', R=rot('y', 40)); [c.hull((x, h, 6), slab(4.4, h, 4, .3), 'c brown') for x, h in ((-17, 4), (19, 5))]; c.hull((-17, 11, 6), slab(3.4, 3, 3.4, .3), 'c brown'); return cut(c)


def potdeck():
    c = canvas(72, 76, 12); c.hull((0, 1.4, 0), drum(1.4, 27, 36), 'b wood'); c.tube([(-10, 0, -8), (-10, 58, -8)], [1.8, 1.2], 'c brown'); c.hull((0, 46, -8), slab(14, .9, .9, .2), 'c brown'); c.hull((2, 34, -7.4), slab(11, 11, .5, .4), 'b white'); c.hull((4, 9, 2), drum(6, 9, 30), 'b dark'); c.hull((4, 15.4, 2), drum(.8, 9.8, 30), 'b sun'); c.tube([(6, 15, 2), (13, 26, 2)], [1.], 'c brown')
    for i in range(7): a = 2.6 + i * .55; c.hull((21 * np.cos(a), 4.6, 21 * np.sin(a)), drum(1.8, 3, 14), ('d lid', 'b teal', 'c lemon')[i % 3])
    return cut(c)


def boat(c, x, z, y, m, a=0): R_ = rot('y', a); [c.hull((x, y + j, z), slab(9 + j, 1.6, 4 + j * .6, .8), m if j < 2 else 'b white', R=R_) for j in (0, 2)]; c.tube([(x, y, z), (x, y + 17, z)], [.8], 'c brown'); c.hull((x + 3.6, y + 11, z), slab(3.4, 4, .3, .2), 'b white', R=R_)


def harbour(up=False):
    c = canvas(76, 50, 12); c.hull((0, 1, 0), drum(1.2, 29, 36), 'c sea'); [boat(c, x, z, 5 if up else 1, m, a) for x, z, m, a in ((-13, -6, 'd lid', 12), (13, -4, 'b teal', -14), (0, 11, 'd lidg', 4))]; return cut(c)


def shaker():
    """A white tower that looks like a salt cellar."""
    c = canvas(64, 76, 12); c.hull((0, 1, 0), drum(1.2, 24, 34), 'c lemon'); [c.hull((0, 4 + 5 * i, 0), drum(3, 13 - i * .8, 26), 'b white') for i in range(8)]; c.hull((0, 44, 0), drum(3, 8.4, 26), 'c silver'); c.blob((0, 47, 0), (8.4, 6, 8.4), 'c silver'); [c.blob((x, 51, z), 1, 'b dark') for x, z in ((-3, 4), (0, 5), (3, 4))]; c.tube([(12, 34, 0), (19, 32, 0), (19, 18, 0), (13, 15, 0)], [1.6], 'c silver'); c.hull((-1, 6, 13), slab(3, 5, .8, .3), 'b teal'); [c.blob((x, 3, z), (5, 4, 4), 'b white') for x, z in ((-17, 7), (15, 10))]; return cut(c)


def fishsign():
    """Water with a lamp over it, and nobody knows what hangs on the lamp."""
    c = canvas(72, 60, 12); c.hull((0, 1, 0), drum(1.2, 27, 36), 'c sea'); c.blob((-3, 1, 0), (17, 11, 9), 'b teal'); c.tube([(-6, 11, 0), (-4, 32, 0), (8, 38, 0), (17, 33, 0)], [1.2, .9], 'b teal'); c.blob((18, 30, 0), 4.6, 'b lamp'); [c.blob((-13 + 11 * q, 7, 8), 1.8, 'b white') for q in (0, 1)]; c.hull((16, 2, 0), slab(4, .8, 3, .3), 'c sea'); return cut(c)


def icehouse():
    c = canvas(64, 58, 12); c.hull((0, 1, 0), drum(1.6, 25, 34), 'b white'); c.hull((0, 18, -4), slab(15, 17, 9, 1.4), 'c ice'); c.hull((0, 36, -4), slab(17, 2, 11, .8), 'b white'); c.hull((-2, 16, 5.4), slab(10, 13, .8, .6), 'b white'); c.hull((-2, 16, 6.4), slab(8, 11, .5, .4), 'c ice'); c.tube([(6, 20, 7.4), (6, 12, 7.4)], [1.2], 'c silver'); [c.hull((x, 32 - h, 6), drum(h, 1.2, 8), 'c ice') for x, h in ((-12, 3), (12, 4))]; [c.blob((x, 3, z), (6, 4, 5), 'b white') for x, z in ((-17, 9), (17, 8))]; return cut(c)


def board_():
    c = canvas(56, 34, 10); c.hull((0, 2, 0), slab(17, 1.6, 10, .8), 'c brown'); c.blob((-3, 8, 0), (9, 6, 6), 'c brown'); c.hull((9, 6, 2), slab(1, 5, 5, .8), 'b lamp', R=rot('z', -14)); return cut(c)


def table_(): c = canvas(56, 40, 10); c.hull((0, 11, 0), drum(1.2, 13, 30), 'b white'); c.tube([(0, 0, 0), (0, 11, 0)], [2.4, 1.6], 'c brown'); [(c.hull((18 * s, 7, 0), drum(.9, 4.6, 18), 'd lid'), c.tube([(18 * s, 0, 0), (18 * s, 7, 0)], [1.2], 'c brown'), c.hull((21.4 * s, 13, 0), slab(.8, 7, 4, .4), 'd lid')) for s in (-1, 1)]; c.hull((0, 13, 0), drum(1, 4, 20), 'c lemon'); return cut(c)


THINGS = {'breadboard': board_, 'backtable': table_, 'tasteless': market, 'larder': bellshelf, 'somebodytoeatit': backdoor, 'queueup': potdeck, 'lowwater': harbour, 'saltworks': shaker, 'catchoftheday': fishsign, 'icebox': icehouse}; WASH = {1: 'fcd0a4', 2: 'd0e4a4', 3: 'a8dce4', 4: 'fcec9c'}


AXLE = (297, 62)                                                               # in the free corner of the card
FINDS = {}                                                                     # nothing lies by the road


def wheel(turn):
    """A paper flag on a cocktail stick that goes round, the kind that marks a good dish."""
    c = Canvas(28, 28, 14, 14, yaw=12, pitch=6)
    for i in range(4):
        q = np.radians(turn) + i * np.pi / 2; d, k = np.array([np.cos(q), np.sin(q), 0]), np.array([-np.sin(q), np.cos(q), 0])
        c.poly([d * 1.2 - k * .8, d * 7.6 - k * .6, d * 6 + k * 3.6], ('d lid', 'c lemon')[i % 2], normal=(.2, .5 - .2 * (i % 2), .8), new=True)
    c.blob((0, 0, 1), 1.6, 'b sun'); return c.finish(MATS, front=1)[0]


def paint(open_way=True, step=0):
    yy, xx = np.mgrid[0:LAND, 0:W].astype(float); s = Map(); n, fine, broad = (noise(LAND, W, *q) for q in ((40, 4, 291), (6, 2, 239), (90, 3, 257))); c8 = lambda c: rgb(c) / 255
    # the cloth, checked, and on it the card
    q = (np.floor(xx / 9) + np.floor(yy / 9)) % 2; s.a[:] = np.where(q[..., None] > 0, c8('3c7480'), c8('4c8890')) * (.94 + .12 * fine[..., None])
    box = lambda x0, y0, x1, y1, c: s.a.__setitem__((xx >= x0) & (xx < x1) & (yy >= y0) & (yy < y1), c8(c)); top = 34
    box(5, top - 4, W - 1, LAND, '1c3c4c'); box(3, top - 6, W - 3, LAND, '3c2c34'); box(5, top - 4, W - 5, LAND, 'f8ecd0'); m = (xx >= 5) & (xx < W - 5) & (yy >= top - 4); s.a[m] = s.a[m] * (.95 + .08 * broad[m] + .03 * fine[m])[:, None]
    # one wash of colour for each finished course
    d = np.stack([min_(xx, yy, [PLACES[p] for p in ps]) for ps in COURSE.values()]); own = d.argmin(0) + 1; near = np.sort(d, 0)
    for k, c in WASH.items():
        if k <= step: w = np.clip((34 + 10 * (n - .5) - d[k - 1]) / 5, 0, 1) * (own == k) * m * .85; s.a[:] = s.a * (1 - w[..., None]) + c8(c) * w[..., None]
    gold = 'c89438' if step else '9c948c'; [box(*q, gold) for q in ((9, top, W - 9, top + 1.4), (9, top, 10.4, LAND), (W - 10.4, top, W - 9, LAND))]; [box(*q, gold) for q in ((12, top + 3, W - 12, top + 3.8), (12, top + 3, 12.8, LAND), (W - 12.8, top + 3, W - 12, LAND))]
    # a fork and a knife over the card, an ornament where the headline stands on other cards
    for u in (0, 1): s.a[(np.hypot((xx - 160 + 15 * (2 * u - 1)) / 11, (yy - top - 10) / 3.4) < 1) & (np.hypot((xx - 160 + 15 * (2 * u - 1)) / 9, (yy - top - 9) / 2.4) > 1)] = c8(gold)
    s.a[np.abs(xx - 160) + np.abs(yy - top - 10) < 4.4] = c8(gold)
    # the way is a dotted line, as between a dish and its price
    path = curve([PLACES[q] for q in ORDER]); L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(path, axis=0).T))]); idx = [int(np.argmin(np.hypot(path[:, 0] - PLACES[p][0], path[:, 1] - PLACES[p][1]))) for p in ORDER]; last = COURSE[min(step + 1, 4)][-1]; end = idx[ORDER.index(last)]
    dd = np.hypot(xx[..., None] - path[::2, 0], yy[..., None] - path[::2, 1]); k = dd.argmin(-1) * 2; dm = dd.min(-1); dot = L[k] % 7 < 4.4; s.a[(dm < 2.7) & dot] = c8('8c7468'); on = (dm < 1.7) & dot; s.a[on & (k <= end)] = c8('fffdf0'); s.a[on & (k > end)] = c8('d8ccb8')
    cours = {p: k for k, ps in COURSE.items() for p in ps}; T = []
    for p, f in THINGS.items():
        x, y = PLACES[p]; x -= 9 * (p == 'queueup'); ready = cours[p] <= step + 1; T.append((x, y - 2, (harbour(True) if p == 'lowwater' and step >= 3 else f()) if ready else cover(), dict(larder=.26, somebodytoeatit=.28, queueup=.28).get(p, .32) if ready else .33, cours[p]))
    for x, y, t, z, k in sorted(T, key=lambda t: t[1]):
        b = s.a.copy(); s.put(t, x, y, z)
        if k > step: ch = np.abs(s.a - b).sum(-1) > 1e-4; g = (s.a @ np.array([.3, .59, .11]))[..., None] * np.array([1.02, 1., .96]); s.a[ch] = (g * .88 + s.a * .12)[ch]
    return s.a


def min_(xx, yy, P): return np.min([np.hypot(xx - x, (yy - y + 8) * 1.1) for x, y in P], 0)


if __name__ == '__main__':
    from PIL import Image
    a = [paint(True, i) for i in (0, 1, 3, 4)]; a = np.concatenate([np.concatenate(a[:2], 1), np.concatenate(a[2:], 1)]); Image.fromarray(np.uint8(np.clip(a, 0, 1) * 255)).resize((1280, a.shape[0] * 2), 0).save('/tmp/v.png')
