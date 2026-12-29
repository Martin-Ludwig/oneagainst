"""Paints Tall Order: python3 art/scene_giant.py [layer]

tallorder        a village in the crook of a very large arm. The street runs up the sleeve to the church. He is asleep, and his head is the hill behind the houses
tallorder_far, he is awake, the church stands
tallorder_down_far, he has waved, and the church lies on its side
tallorder_half_far, the village puts it up again with two ropes"""
import os, shutil, sys
import numpy as np
import scene_low as low
from minihopper import small
from clock import drum
from giant import GIANT
from raster import bezier, hexc, lerp, rot, slab
from scene import C, W, blur, clamp, noise, over, ramp, save
from scene_even import box
from scene_low import H, XX, YY, finish, glow, sky
from scene_peak import ground_, mount

low.SCRIPT = 'scene_giant.py'
low.SEA = {k: v for k, v in GIANT.items() if k not in low.SEA} | low.SEA
SLEEVE = lambda x: 178 - 74 / (1 + np.exp((x - 176) / 26.)) + 5 * np.sin(x / 60)      # the upper edge of his sleeve: from the shoulder on the left down to the forearm


def knit(img, m, depth, seed=3):
    """Wool as thick as a road: rows of stitches that look like a small v, and light on its upper edge."""
    n = noise(H, W, 60, 3, seed) - .5; u = XX / 7; v = (YY - SLEEVE(XX)) / 5.4; st = np.abs((u % 1) - .5); row = (v + st * 1.5) % 1; val = clamp(.80 - depth / 74 + .16 * n + .16 * (row - .5) - .22 * (st > .42)); img[m] = ramp(val, [(0, '1c4038'), (.4, '34705c'), (.7, '5c9c74'), (1, 'a4d0a0')])[m]
    for y in (22, 28): q = m & (np.abs(depth - y - 1.2 * np.sin(XX / 5.6)) < 2); img[q] = ramp(val, [(0, 'a08c78'), (1, 'fff4dc')])[q]


def house(img, x, w, h, col, roof, chimney=False, y=None):
    y = SLEEVE(np.array(float(x))) + 5 if y is None else y; box(img, x - w, y - h, x + w, y, col); m = (XX > x + w * .35) & (XX < x + w) & (YY > y - h) & (YY < y); img[m] *= .84
    r = (YY > y - h - w * .9 + np.abs(XX - x) * .72) & (YY < y - h + 2) & (np.abs(XX - x) < w + 4); img[r] = C(roof); s = r & (YY < y - h - w * .9 + np.abs(XX - x) * .72 + 5); img[s] = C('f8f8ff'); box(img, x - w * .55, y - h * .62, x - w * .55 + 6, y - h * .62 + 7, 'ffd878'); box(img, x + w * .05, y - h * .5, x + w * .05 + 7, y, '5c3c38')
    if chimney: box(img, x + w * .3, y - h - w * .9 - 5, x + w * .3 + 7, y - h - w * .3, '8c5c50'); [img.__setitem__(np.hypot((XX - x - w * .4 - 4 - 4 * i) / (4 + 1.6 * i), (YY - y + h + w * .9 + 12 + 9 * i) / (3.6 + i)) < 1, C('ffffff') * .75 + .2) for i in range(3)]


def church(img, x, state='up'):
    """The church at the upper end of the street. It is new: the last one he has waved over."""
    y = float(SLEEVE(np.array(float(x)))) + 6; a = np.radians({'up': 0, 'down': 112, 'half': 48}[state]); px = x + (30 if state != 'up' else 0); y += 6 * (state != 'up')
    X = -((XX - px) * np.cos(a) + (YY - y) * np.sin(a) + (px - x)); Y = -(XX - px) * np.sin(a) + (YY - y) * np.cos(a)                                                # the tower stands on the right, and towards that side it falls
    q = lambda x0, y0, x1, y1, c: img.__setitem__((X > x0) & (X < x1) & (Y > y0) & (Y < y1), C(c)); edge = lambda m: img.__setitem__(m, C('4c4870'))
    edge((X > -30) & (X < 28) & (Y > -36) & (Y < 1)); q(-28, -34, 26, 0, 'f4e8d8'); r = (Y > -54 + np.abs(X - 6) * .9) & (Y < -32) & (np.abs(X - 6) < 25); img[r] = C('6c7cb4'); img[r & (Y < -49 + np.abs(X - 6) * .9)] = C('ffffff'); edge((X > -31) & (X < -9) & (Y > -68) & (Y < 1)); q(-29, -66, -11, 0, 'fffaf0'); q(-16, -66, -11, 0, 'd8ccd4')
    r = (Y > -92 + np.abs(X + 20) * 2.) & (Y < -65) & (np.abs(X + 20) < 14); img[r] = C('6c7cb4'); img[r & (X < -20)] = C('90a0d0'); q(-24, -58, -16, -46, '4c4870'); img[np.hypot(X + 20, Y + 51) < 3] = C('f8d060'); q(-23, -14, -16, 0, '7c5040'); [q(x0, -24, x0 + 6, -11, '94b8e4') for x0 in (-4, 6, 16)]; q(-21, -99, -19, -90, 'f0c850')
    if state == 'half':
        x0, y0 = px + (20 - px + x) * np.cos(a) + 66 * np.sin(a), y + (20 - px + x) * np.sin(a) - 66 * np.cos(a)
        for x1, y1 in ((x - 48, y - 12), (x - 60, y - 8)): t = clamp(((XX - x0) * (x1 - x0) + (YY - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2)); img[np.hypot(XX - x0 - t * (x1 - x0), YY - y0 - t * (y1 - y0)) < 1.1] = C('6c4c38')
        for i, c in enumerate(('f0c050', '5c9cc4', 'c878a8', 'fcf0dc')): X0 = x - 38 - 9 * i; Y0 = float(SLEEVE(np.array(X0))) + 2; img[np.hypot((XX - X0) / 4, (YY - Y0 + 5) / 7) < 1] = C(c); img[np.hypot(XX - X0, YY - Y0 + 14) < 3.4] = C('e8b490')


def head(img, awake):
    """The hill behind the houses: a woollen cap with snow on it, and below it he sleeps. Or he looks at you."""
    x, y = 354, 158; n = noise(H, W, 40, 3, 9) - .5
    for s in (-1, 1): d = np.hypot((XX - x - 122 * s) / 17, (YY - y + 26) / 23); img[d < 1] = ramp(clamp(1 - d), [(0, 'b87468'), (1, 'f0b8a0')])[d < 1]
    d = np.hypot((XX - x) / 122, (YY - y) / 104); m = d < 1; img[m] = ramp(clamp(.92 - .36 * d + .12 * n - .10 * (XX - x) / 122), [(0, '8c5058'), (.4, 'd09484'), (.75, 'f4c4a4'), (1, 'ffe4c8')])[m]
    c = (np.hypot((XX - x) / 126, (YY - y - 2) / 124) < 1) & (YY < 86 + 8 * ((XX - x) / 122) ** 2); st = np.abs((XX / 9 % 1) - .5); img[c] = ramp(clamp(.8 - .4 * np.abs((XX - x + 40) / 150) + .3 * ((YY / 7 + st * 1.6) % 1 - .5) + .1 * n), [(0, '24406c'), (.5, '4478a8'), (1, '94c4dc')])[c]; b = np.abs(YY - 84 - 8 * ((XX - x) / 122) ** 2) < 9; b &= np.abs(XX - x) < 126; img[b] = ramp(clamp(.8 - (YY - 78 - 8 * ((XX - x) / 122) ** 2) / 22 - .14 * ((XX % 9) < 2)), [(0, 'a49090'), (1, 'fffaf0')])[b]
    sn = c & (YY < 44 + 9 * n * 4 + 10 * np.sin(XX / 17) * .4 + .0016 * (XX - x) ** 2); img[sn] = C('f8faff'); p = np.hypot((XX - x - 4) / 19, (YY - 28) / 15) < 1; img[p] = ramp(clamp(.9 - (YY - 14) / 40), [(0, 'c8b8c0'), (1, 'ffffff')])[p]
    for s in (-1, 1):
        ex, ey = x + 46 * s, 117
        if awake: q = np.hypot((XX - ex) / 23, (YY - ey) / 15); img[q < 1.09] = C('6c3c48'); img[q < 1] = C('fffaf4'); r = np.hypot(XX - ex + 4, YY - ey - 1); img[(r < 12.4) & (q < 1)] = C('5c8c5c'); img[(r < 11) & (q < 1)] = C('88b870'); img[(r < 6.6) & (q < 1)] = C('241c2c'); img[np.hypot(XX - ex + 7.6, YY - ey + 3.6) < 3] = C('ffffff'); lid = (q < 1.06) & (YY < ey - 9); img[lid] = C('d89c88')
        else:
            t = (XX - ex) / 23; m = (np.abs(t) < 1) & (np.abs(YY - ey - 7 * (1 - t ** 2)) < 1.8); img[m] = C('6c3c48')
            for q in (-.7, -.25, .25, .7): img[(np.abs(XX - ex - 23 * q - (YY - ey) * q * .5) < 1.1) & (YY > ey + 7 * (1 - q * q)) & (YY < ey + 7 * (1 - q * q) + 5)] = C('6c3c48')
        br = np.abs(YY - (96 if awake else 101) - 5 * ((XX - ex) / 24) ** 2 - s * (XX - ex) * .06) < 3.4; br &= np.abs(XX - ex) < 25; img[br] = C('8c5838')
        k = np.exp(-(((XX - x - 74 * s) / 24) ** 2 + ((YY - 146) / 13) ** 2)); img[:] = img * (1 - .34 * k[..., None]) + C('f08c80') * .34 * k[..., None]
    d = np.hypot((XX - x) / 24, (YY - 146) / 19); img[(d < 1.07) & (YY > 140)] = C('a86458'); m = d < 1; img[m] = ramp(clamp(1.1 - .7 * d - (YY - 140) / 60), [(0, 'c47c6c'), (.6, 'f4b498'), (1, 'ffe8d0')])[m]
    small(img, XX, YY, C, x - 2, 130, 2)                                     # and on his nose stands somebody small


def far_(awake, state):
    img = sky((0, '5c9cd8'), (.3, '94c4ec'), (.55, 'c8e0f4'), (.72, 'fce8d4'), (1, 'd0dcf0')); glow(img, 640, 60, 160, 'fff4d0', .30); mount(img, 610, 84, 190, 'e4ecf8', 'a4bce4', 4, 214, 'dce8f4'); mount(img, 70, 60, 230, 'e8f0fa', 'a4bce4', 7, 214, 'dce8f4')
    for x, y, r in ((250, 34, 26), (560, 44, 30), (690, 26, 24)):
        for dx, k in ((-1, .7), (0, 1.), (1, .62)): m = np.hypot((XX - x - dx * r) / (r * k * 1.2), (YY - y) / (r * k * .5)) < 1; img[m] = img[m] * .25 + .74
    head(img, awake); y = SLEEVE(XX); m = YY > y; knit(img, m, YY - y); e = np.abs(YY - y) < 1.6; img[e] = C('c4e4b8'); sn = (YY > y - 3) & (YY < y + 4 + 6 * noise(1, W, 24, 3, 6)[0][None, :]) & (noise(1, W, 50, 2, 8)[0][None, :] > .44); img[sn] = C('f8faff')
    road = np.abs(YY - y - 12 - 3 * np.sin(XX / 40)) < 4.4; img[road] = ramp(clamp(.6 + .5 * (noise(H, W, 6, 2, 3) - .5)), [(0, 'b09468'), (1, 'f0dcb0')])[road]
    church(img, 104, state)
    for q in ((206, 12, 18, 'f0d8b0', '5c7cac'), (238, 13, 18, 'd8a490', '8c5c6c'), (268, 10, 14, 'f0e4cc', '5c8c84'), (524, 12, 17, 'f0d8b0', '5c7cac'), (616, 13, 19, 'e0b0a0', '8c5c6c'), (656, 11, 15, 'f0e4cc', '5c8c84'), (696, 14, 21, 'e4c08c', '5c7cac')): house(img, *q)
    house(img, 568, 22, 27, 'f4d090', '94603c', True); box(img, 555, 176, 581, 183, 'c8783c'); box(img, 555, 176, 581, 178, 'fff0d0')                       # the bakery
    finish(img, 'tallorder', .55, .12)


def far():
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')
    for name, awake, state in (('sleeps', False, 'up'), ('down', True, 'down'), ('half', True, 'half')): far_(awake, state); shutil.move(f'{here}/tallorder_far.png', f'{here}/tallorder_{name}_far.png')
    far_(True, 'up')


# ---------------------------------------------------------------- what stands there

def button(seed=1):
    """A button of his cuff, as large as a table. The children sit on it."""
    def paint(c): c.hull((0, 14, 0), drum(4, 21, 30, 19), 'mustard', R=rot('x', 62)); c.hull((0, 16, 3), drum(3.6, 14, 28), 'gold', R=rot('x', 62)); [c.blob((x, 17 + y, 8 - y * .4), 2.6, 'leather') for x in (-4.6, 4.6) for y in (-3, 4)]; c.blob((0, 1, 6), (25, 4, 8), 'snowm')
    return 58, 46, 18, 10, paint, None


def cart(seed=1):
    """Loaves on a cart."""
    def paint(c): c.hull((0, 15, 0), slab(22, 2, 11, 1), 'planks'); [c.hull((0, 20, z), slab(22, 3, 1), 'planks2') for z in (-11, 11)]; [c.blob((x, 23 + (i % 2) * 3, z), (6.4, 4.6, 5), 'crust') for i, (x, z) in enumerate(((-14, 0), (-4, 4), (6, -2), (15, 3), (0, -6)))]; c.hull((-8, 8, 13), drum(1.4, 8, 18), 'planks2', R=rot('x', 90)); c.hull((-8, 8, 14.6), drum(.6, 2, 10), 'gold', R=rot('x', 90)); c.tube([(20, 15, 8), (36, 9, 8)], [1.6], 'planks'); c.tube([(20, 13, 8), (20, 0, 8)], [1.4], 'planks')
    return 80, 44, 20, 12, paint, None


def tub(seed=1):
    """All the butter of the village."""
    def paint(c): c.hull((0, 9, 0), drum(9, 14, 24, 15.4), 'planks'); [c.hull((0, y, 0), drum(1, 15.4 + .06 * y, 24), 'gold') for y in (4, 14)]; c.blob((0, 19, 0), (13.6, 8, 13), 'butter'); c.tube([(5, 22, 6), (15, 36, 9)], [1.4], 'planks2')
    return 48, 48, 18, 12, paint, None


def ladder(seed=1, small=False):
    """In the evening one climbs up here and whispers good night. The second ladder is for somebody small."""
    def paint(c):
        for x0, w, h in ((0, 7, 76),) + (((22, 4, 34),) if small else ()): [c.tube([(x0 + s * w, 0, 5), (x0 + s * w * .8, h, -5)], [1.7], 'planks') for s in (-1, 1)]; [c.tube([(x0 - w, y, 5 - y * .12), (x0 + w, y, 5 - y * .12)], [1.2], 'planks2') for y in np.arange(7, h - 3, 9)]
    return 74, 86, 10, 8, paint, None


low.PLACES |= {'tallorder': ('9cc0dc', 'c0d8ec', '244c50', '94b8c8', [(tub, 28, .92), (cart, 128, .56), (button, 262, .42), (button, 478, .40), (tub, 566, .5), (ladder, 640, .74), (cart, 706, .96)])}


def wool(g):
    """The ground is his sleeve: stitches as large as doormats, and snow in the hollows."""
    u, v, pick = g['u'], g['v'], g['pick']; a = u / 15; st = np.abs(a % 1 - .5); b = v / 26 + st * 1.1; val = .52 + .34 * g['pool'] + .24 * (b % 1 - .5) - .26 * (st > .43) + .12 * (g['fine'] - .5); img = pick(val, '1c4038', '2c5c4c', '3c7858', '589468', '80b480'); q = np.floor(b).astype(int) % 9 == 4; img[q] = pick(val, '8c8070', 'b0a48c', 'd4c8ac', 'f0e4cc')[q]
    s = g['mid_'] + .2 * (g['fine'] - .5) + .1 * (b % 1); m = s > .70; img[m] = pick(.5 + .4 * g['pool'] + .2 * (g['fine'] - .5), 'a4bcdc', 'd0e0f0', 'f4f8ff')[m]; return img


def banks(s, r, a, b):
    for x, rx, ry in ((0, 104, 54), (720, 108, 58)): s.heap(x, 206, rx, ry, [(0, '4c74a4'), (.55, 'a4c0dc'), (1, 'f0f6ff')], int(x))


low.FLOORS |= dict(tallorder=wool); low.FRONTS |= dict(tallorder=banks); low.NEAR |= dict(tallorder=('3c6494', 'a4c0dc')); low.RAYS |= dict(tallorder=('fff4d0', 84, 20, 44, 9))


def ground(place): keep = low.PLACES[place]; low.PLACES[place] = (*keep[:2], '4c7468', *keep[3:]); low.ground(place); low.PLACES[place] = keep


if __name__ == '__main__':
    for t in sys.argv[1:] or ['far', 'mid', 'ground', 'near', 'rays']: far() if t == 'far' else ground('tallorder') if t == 'ground' else getattr(low, t)('tallorder')
