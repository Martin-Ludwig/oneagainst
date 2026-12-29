"""The maps of Three Ships, painted by art/map.py: three ships that lie beside each other in the clouds, tied together with two gangways.

paint(open_way, done): 0 the twenty-first act, the two ships on the right are veiled. 1 afterwards, a light burns in cabin 117. 2 the corridor is through, 3 all is done.
corridor(long): the inside of the middle ship at night, for the twenty-second act: one corridor and four doors. long: it is folded three times so that nobody arrives.
concord(over): the inside of the white ship for the twenty-third act: one table for everybody. over: many small ones."""
import numpy as np
import agreeable, map as green, needle, ship
from map import LAND, MATS, W, Map, canvas, curve, done as cut, drum, rgb
from map_even import shrunk, veil
from raster import Canvas, hexc, rot, slab
from scene import noise
from threeships import SHIPS

MATS |= {k: v for k, v in SHIPS.items() if k not in MATS} | {'sh ' + k: SHIPS[k] for k in ('gold', 'maple', 'gown', 'linen', 'cushion', 'plaid', 'swan', 'china', 'ink', 'wine', 'pencil', 'fleece')}
PLACES = dict(ship=(58, 158), deck=(66, 62), lecture=(120, 34), bow=(204, 56), corridor=(112, 158), concord=(244, 142))
WAY = ['ship', 'deck', 'lecture', 'bow', 'corridor', 'concord']
BEND = {('ship', 'deck'): [(92, 132), (88, 92)], ('deck', 'lecture'): [(92, 44)], ('lecture', 'bow'): [(166, 38)], ('bow', 'corridor'): [(180, 104), (146, 128)], ('corridor', 'concord'): [(150, 172), (190, 164)]}
FLOOR = {'corridor': dict(riva=(48, 48), tau=(272, 48), emil=(48, 150), wardrobe=(272, 150), pillow=(160, 98)), 'concord': dict(cloakroom=(50, 84), table=(150, 122), head=(262, 60))}


def clouds(s, cols=('5c9cd0', '7cb4dc', 'a0cce8', 'c4e0f0'), white=('b4c8e0', 'dce8f0', 'f4f8f8', 'ffffff'), seed=31, high=.53):
    yy, xx = np.mgrid[0:LAND, 0:W].astype(float); pick = lambda pal, v: np.array([rgb(c) for c in pal], float)[np.clip(np.asarray(v).astype(int), 0, len(pal) - 1)] / 255; n, f = noise(LAND, W, 74, 4, seed), noise(LAND, W, 5, 2, 9); s.a[:] = pick(cols, 3.4 * yy / LAND + 1.2 * (f - .5) + .4)
    m = n > high; s.a[m] = pick(white, 1.6 + (n - np.roll(n, -5, 0)) * 26 + (f - .5))[m]; return pick


def gangway(s, a, b, sag=8, dim=1.):
    """Boards on two ropes."""
    t = np.linspace(0, 1, 60); P = np.array([a]) * (1 - t)[:, None] + np.array([b]) * t[:, None]; P[:, 1] += sag * np.sin(np.pi * t); yy, xx = np.mgrid[0:LAND, 0:W]; d = np.array([np.hypot(xx - x, (yy - y) * 1.1) for x, y in P]); D, i = d.min(0), d.argmin(0)
    s.a[D < 4.4] = rgb('3c2c44') / 255; m = D < 3.2; s.a[m] = np.where((i % 5 < 1)[..., None], rgb('8c5c3c') / 255, rgb('d8a868') / 255)[m] * dim; [s.a.__setitem__((min(max(int(y) - 7, 0), LAND - 1), int(x)), rgb('fff0c8') / 255) for x, y in P]


AXLE = (286, 36)                                                                 # the steering wheel of the white ship, up in the sky
FINDS = {}                                                                       # nothing by the road is looked at on the map


def wheel(turn):
    """A steering wheel that turns in the wind, for the white ship up in the clouds."""
    c = Canvas(28, 28, 14, 14, yaw=14, pitch=8)
    for i in range(8):
        a = np.radians(turn + 45 * i); d = np.array([np.cos(a), np.sin(a), 0])
        c.tube([(0, 0, 0), d * 11], [.5], 'bark')
    c.blob((0, 0, 1), 1.6, 'brass'); return c.finish(MATS, front=1)[0]


def way(): p = [PLACES['ship']]; [p.extend(BEND.get(k, []) + [PLACES[k[1]]]) for k in zip(WAY, WAY[1:])]; return curve(p)


def paint(open_way=True, done=0):
    yy, xx = np.mgrid[0:LAND, 0:W].astype(float); s = Map(); clouds(s)
    third = needle.picture(lit=(7,) if done else (), wind=.6)[0]; mine = ship.finish(ship.ship(ship.ALL, turn=0, words=False, legs=False)); hers = agreeable.finish(agreeable.agreeable(lean=0., legs=False, eyes=.6 if done > 1 else .3, open_=False))
    s.put(shrunk(third, needle.OX, needle.H - needle.OY, 2), 110, 104, 0)
    if done: [s.a.__setitem__(np.hypot(xx - 107.5, yy - 71) < r, rgb(c) / 255) for r, c in ((5, 'e8903c'), (3.6, 'ffd860'), (1.8, 'fffbe0'))]
    gangway(s, (84, 128), (92, 86), 0); gangway(s, (112, 168), (186, 152), 9)
    s.put(shrunk(mine, 150, 162, 3), 62, 188, 0); s.put(shrunk(hers, agreeable.OX, agreeable.H - agreeable.OY, 3), 246, 190, 0)
    n = noise(LAND, W, 40, 4, 8); m = (n - .5) * 40 + yy > 184; s.a[m] = np.where(((n - np.roll(n, -4, 0)) > 0)[..., None], rgb('ffffff') / 255, rgb('dce8f0') / 255)[m]                           # in front of the keels lie clouds
    if done > 2: return s.a
    far = lambda x, y, r, w: np.clip((r - np.hypot((xx - x) / w, yy - y)) / 14 + .5 + 1.4 * (n - .5), 0, 1)
    clear = np.maximum(far(110, 60, 52, 2.5), far(60, 158, 42, 1.3)); done and (clear := np.maximum(clear, far(120, 158, 42, 1.8))); done > 1 and (clear := np.ones_like(xx))
    return veil(s.a, clear)


# ---------------------------------------------------------------- the middle ship by night

def door(m, lit=True, sign=None):
    c = canvas(30, 34, 0); c.hull((0, 11, -1), slab(8, 11.4, 1), 'sh gold'); c.hull((0, 10.4, .4), slab(6.4, 10.4, .8), m); c.hull((0, 15, 1.6), slab(2.6, 2.6, .4, 1), 'lamp' if lit else 'sh ink'); c.blob((4.6, 9, 1.8), 1, 'sh gold')
    if sign == 'case': c.hull((10.6, 2.6, 3), slab(3, 2.6, 1.6), 'sh maple')
    if sign == 'notes': [c.hull((-10 + 2 * i, 2 + 4 * i, 2), slab(2.4, 1.7, .4), 'sh linen', R=rot('z', 12 - 20 * i)) for i in range(2)]
    if sign == 'slip': [c.blob((-10 + 4 * i, 1.6, 3), (2.4, 1.6, 1.6), 'sh plaid') for i in range(2)]
    return cut(c)


def wardrobe(): c = canvas(36, 42, 0); c.hull((0, 15, 0), slab(10.4, 15, 4), 'sh plaid'); c.hull((0, 31, 0), slab(12, 1.2, 5), 'sh maple'); [c.hull((s * 5.2, 15, 4.4), slab(4.4, 13, .4), 'sh cushion') for s in (-1, 1)]; [c.blob((s * 1.6, 15, 5), .9, 'sh gold') for s in (-1, 1)]; return cut(c)
def pillow(): c = canvas(36, 24, 0); c.blob((0, 6, 0), (11, 6, 6), 'sh fleece'); [c.tube([(s * 9, 9 * (q > 0) + 2, 0), (s * 13, 11 * (q > 0), 0)], [2.4, .6], 'sh fleece') for s in (-1, 1) for q in (0, 1)]; [c.tube([(s * 3 - 1.4, 6.4, 6), (s * 3 + 1.4, 6.4, 6)], [.5], 'sh ink') for s in (-1, 1)]; return cut(c)
def lampion(): c = canvas(12, 20, 0); c.tube([(0, 0, 0), (0, 10, 0)], [.7], 'sh gold'); c.blob((0, 12, 0), 2.6, 'lamp'); return cut(c)


def corridor(long=True, done=0):
    """long: whoever wants to get from one door to the other one walks past everything first."""
    yy, xx = np.mgrid[0:LAND, 0:W].astype(float); s = Map(); n, f = noise(LAND, W, 50, 3, 12), noise(LAND, W, 5, 2, 4); pick = lambda pal, v: np.array([rgb(c) for c in pal], float)[np.clip(np.asarray(v).astype(int), 0, len(pal) - 1)] / 255
    s.a[:] = pick(('141430', '1a1a3c', '222450', '2c3060'), 1.4 + 2 * (n - .5) + (f - .5)); m = (xx % 46 < 1) | ((yy + 12) % 40 < 1); s.a[m] = rgb('34386c') / 255; s.a[(xx % 46 > 1) & (xx % 46 < 4) & ((yy + 12) % 40 > 1) & ((yy + 12) % 40 < 4)] = rgb('5c6090') / 255
    F = FLOOR['corridor']; P = [(48, 62), (262, 62), (290, 82), (262, 108), (60, 108), (30, 136), (60, 164), (272, 164)] if long else [(48, 118), (272, 118)]
    t = np.linspace(0, 1, 420); P = np.array(P, float); L = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; Q = np.stack([np.interp(t * L[-1], L, P[:, i]) for i in (0, 1)], 1)
    D = np.full((LAND, W), 99.); I = np.zeros((LAND, W))
    for i, (x, y) in enumerate(Q): d = np.hypot(xx - x, (yy - y) * 1.15); q = d < D; D[q] = d[q]; I[q] = i
    for r, c in ((19, '0c0c20'), (17.4, 'b88c58'), (16, '3c3454')): s.a[D < r] = rgb(c) / 255
    m = D < 16; s.a[m] = pick(('4c4060', '5c4c68', '6c5c74'), 1.4 + 1.2 * (f - .5) - 1.4 * (I * L[-1] / 420 % 11 < 1))[m]; m = D < 9.4; s.a[m] = pick(('1c5c64', '28787c', '3c9490'), 1.4 + 1.4 * (f - .5))[m]; m = (D > 7.4) & (D < 8.6); s.a[m] = rgb('c8b080') / 255
    at = F if long else dict(riva=(48, 108), tau=(200, 108), emil=(124, 108), wardrobe=(272, 108), pillow=(162, 124))
    T = [(*at['riva'], door('sh plaid', True, 'case')), (*at['tau'], door('sh maple', True, 'slip')), (*at['emil'], door('sh linen', False, 'notes')), (*at['wardrobe'], wardrobe())]
    if not done: T.append((at['pillow'][0], at['pillow'][1] + 12, pillow()))
    T += [(x, y, lampion()) for x, y in (((118, 48), (206, 48), (112, 94), (214, 94), (120, 150), (206, 150)) if long else ((86, 104), (162, 104), (238, 104)))]
    for x, y, q in sorted(T, key=lambda q: q[1]): s.put(q, x, y, .3)
    for x, y, q in T:
        if q[0].shape[1] == 12: s.glow(x, y - 12, 26, 'ffc070', .5)
    for k in ('riva', 'tau'): s.glow(at[k][0], at[k][1] + 2, 16, 'ffd890', .7)
    return s.a


# ---------------------------------------------------------------- the white ship from inside

def guest(i): c = canvas(12, 16, 20); c.hull((0, 2.8, 0), drum(2.8, 2.2, 10, 1.5), ('sh cushion', 'sh ink', 'sh maple', 'sh linen')[i % 4]); c.blob((0, 7, 0), 2, 'e skin'); c.hull((0, 4.4, 1.8), slab(1.2, 1.2, .4), 'sh china'); return cut(c)
MATS['e skin'] = ([hexc(q) for q in ('8c5c4c', 'c89070', 'f0c8a0')], 0)
def small_table(i): c = canvas(30, 22, 10 * i); c.tube([(0, 0, 0), (0, 5, 0)], [1.2], 'sh gold'); c.hull((0, 5.6, 0), drum(.8, 7.4, 20), 'sh linen'); [c.hull((3.8 * np.cos(a + i), 6.8, 3.8 * np.sin(a + i)), drum(.4, 1.7, 10), 'sh china') for a in (0, 2.1, 4.2)]; i % 2 or c.tube([(0, 6, 0), (0, 10, 0)], [.6], 'lamp'); return cut(c)
def throne(): c = canvas(34, 44, -14); c.hull((0, 6, 0), slab(8, 6, 6, 1), 'sh cushion'); c.hull((0, 20, -5), slab(8, 14, 1.8, 4), 'sh cushion'); c.tube([(-9, 5, -5), (-9, 32, -5), (0, 38, -5), (9, 32, -5), (9, 5, -5)], [1.2], 'sh gold'); return cut(c)


def cloak():
    """The cloakroom, and what the guests have handed in."""
    c = canvas(70, 44, 16); c.hull((0, 6, 2), slab(24, 6, 4), 'sh gown'); c.hull((0, 12.6, 2), slab(25.4, .8, 5), 'sh gold'); [c.tube([(s * 23, 0, -6), (s * 23, 32, -6)], [1], 'sh gold') for s in (-1, 1)]; c.tube([(-23, 32, -6), (23, 32, -6)], [.9], 'sh gold'); c.hull((0, 16, -8), slab(23, 16, .6), 'sh ink')
    for i, m in enumerate(('sh cushion', 'sh swan', 'sh ink', 'sh maple', 'sh plaid', 'sh china')): c.hull((-18 + 7.2 * i, 23, -5), slab(2.4, 6, 1), m)
    return cut(c)


def concord(over=False):
    yy, xx = np.mgrid[0:LAND, 0:W].astype(float); s = Map(); n, f = noise(LAND, W, 60, 3, 12), noise(LAND, W, 5, 2, 4); pick = lambda pal, v: np.array([rgb(c) for c in pal], float)[np.clip(np.asarray(v).astype(int), 0, len(pal) - 1)] / 255
    s.a[:] = pick(('6c5c88', '7c6c98', '8c7ca8', 'a08cb8'), 1.6 + 2 * (n - .5) + (f - .5)); a, b = (xx + 2 * yy) / 30 % 1 - .5, (xx - 2 * yy) / 30 % 1 - .5; s.a[np.minimum(np.abs(a), np.abs(b)) > .47] = rgb('b8a4bc') / 255; m = (np.abs(a) < .08) & (np.abs(b) < .08); s.a[m] = rgb('e0c078') / 255
    m = yy < 34; s.a[m] = pick(('9c8c98', 'b4a4a8', 'c8b8b4'), 1.4 + 2 * (n - .5))[m]; s.a[(yy > 31) & (yy < 35)] = rgb('f0dca8') / 255; s.a[(yy >= 35) & (yy < 38)] = rgb('54446c') / 255
    for i, x in enumerate((40, 106, 172, 238, 300)):                                                      # round windows. Behind them lie the others, once everything is over
        d = np.hypot(xx - x, yy - 16); s.a[d < 13] = rgb('f4e4bc') / 255; m = d < 11; s.a[m] = pick(('3c4c84', '5c74ac', '94a8cc') if not over else ('7cb4dc', 'a8d4ec', 'dcf0f4'), yy / 11)[m]
    if over:
        for im, x in ((shrunk(ship.finish(ship.ship(ship.ALL, turn=0, words=False, legs=False)), 150, 162, 14), 106), (shrunk(needle.picture()[0], needle.OX, needle.H - needle.OY, 20), 172)): s.put(im, x, 22, 0)
    T = [(52, 92, cloak()), (276, 78, throne())]
    if not over:
        A, B = np.array([84., 176.]), np.array([258., 74.]); d = B - A; L = np.hypot(*d); u = d / L; v = np.array([-u[1], u[0]]); al, ac = (xx - A[0]) * u[0] + (yy - A[1]) * u[1], (xx - A[0]) * v[0] + (yy - A[1]) * v[1]; on = (al > 0) & (al < L)
        m = on & (np.abs(ac) < 15); s.a[np.roll(m, 9, 0)] *= .62; w = on & (np.abs(ac - 4) < 14); s.a[np.roll(m, 6, 0)] = rgb('b0a4b8') / 255; s.a[m] = pick(('ece0dc', 'f8f0e8', 'fffcf4'), 1.4 + 1.6 * (f - .5))[m]; m = on & (np.abs(np.abs(ac) - 13) < 1); s.a[m] = rgb('e0b860') / 255
        for i in range(13):
            p = A + u * (9 + 15 * i)
            for q in (-7, 7): x, y = p + v * q; m = np.hypot(xx - x, (yy - y) * 1.3) < 4; s.a[m] = rgb('b8acc0') / 255; m = np.hypot(xx - x, (yy - y) * 1.3) < 3; s.a[m] = rgb('ffffff') / 255
            if i % 3 == 1: x, y = p; s.a[int(y) - 6:int(y), int(x):int(x) + 2] = rgb('d89c3c') / 255; s.a[int(y) - 9:int(y) - 6, int(x):int(x) + 2] = rgb('fff0a0') / 255
            for j, q in enumerate((-21, 21)): x, y = p + v * q; T.append((x, y + 4, guest(i * 2 + j)))
    else:
        for i, (x, y) in enumerate(((110, 124), (164, 100), (150, 156), (212, 128), (96, 170), (216, 176), (268, 150), (222, 82))):
            T.append((x, y, small_table(i)))
            for j in range(3): a = 2.1 * j + i; T.append((x + 17 * np.cos(a), y + 9 * np.sin(a) + 1, guest(i * 3 + j)))
        [(s.a.__setitem__(np.hypot(xx - x, (yy - y) * 1.2) < 1.6, rgb(c) / 255)) for x, y, c in ((186, 144, 'f0c878'), (130, 142, 'ffffff'), (244, 108, 'f0c878'))]
    for x, y, q in sorted(T, key=lambda q: q[1]): s.put(q, x, y, .3)
    return s.a
