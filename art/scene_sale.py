"""Paints the places of the forty-first act: python3 art/scene_sale.py [place] [layer]

longreceipt   a street of paper that hangs from the crown down to the ground. _torn_far: after three runs it is covered in torn price tags
counting      a high room full of towers of coins and of books. _ship_far: after the end somebody has drawn a ship on the small desk
notforsale    the roof: chairs, a bench with all of the friends, a desk, a heap of treasure. _slid_far: the treasure has slid off, and it is evening. _empty_far: before anybody came"""
import os, shutil, sys
import numpy as np
import scene_low as low
from raster import hexc, rot, slab
from clock import disc, drum
from scene import C, W, clamp, noise, ramp
from scene_bill import R
from scene_even import box
from scene_inside import rbox
from scene_low import H, XX, YY, finish, glow, sky

low.SCRIPT = 'scene_sale.py'
low.SEA = low.SEA | {'papers': (R('a08c74', 'd0bc98', 'f0e0bc', 'fcf6e0', 'ffffff'), .05, .05), 'inks': (R('3c4c84', '5c6ca0', '8c9cc8'), .05, .03), 'coins': (R('5c3414', '9c6420', 'dca038', 'fcd870', 'fffad0'), 1., .03), 'coppers': (R('54281c', '94502c', 'd08850', 'f4bc88'), .8, .03), 'woods': (R('3c2028', '6c4038', 'a06c4c', 'd4a070', 'f4d4a0'), .2, .05), 'books': (R('1c4450', '2c7078', '5ca4a0', 'a4d8cc'), .1, .04), 'bookp': (R('3c2454', '6c4888', 'a07cb8', 'd4b4e0'), .1, .04), 'silvs': (R('343c58', '64708c', 'a4b0c8', 'dce4f0', 'ffffff'), 1.2, .03)}
el = lambda x, y, a, b: np.hypot((XX - x) / a, (YY - y) / b) < 1
def quad(x0, y0, x1, y1): return (XX > x0) & (XX < x1) & (YY > y0) & (YY < y1)


def crown(img, r, evening=False):
    """Leaves of the great tree, in golden air."""
    f = noise(H, W, 9, 2, 8) - .5
    for x, y, a, b in ((30, 4, 130, 40), (190, -8, 110, 30), (470, -6, 150, 34), (690, 8, 120, 46), (6, 150, 60, 50), (716, 160, 50, 60)): q = np.hypot((XX - x) / a, (YY - y) / b) + .7 * f < 1; img[q] = C('8c7438' if not evening else '4c4464'); img[q & (YY < y + b * .25 + 30 * f)] = C('c8a844' if not evening else '6c5c80')


def far_longreceipt(torn=False):
    n = noise(H, W, 100, 3, 5) - .5; img = sky((0, 'fcd070'), (.5, 'fce8a8'), (1, 'fcf4d4')); r = np.random.default_rng(5)
    for x, w, c in ((96, 34, 'd8b468'), (560, 48, 'd4ac60'), (668, 26, 'dcbc74')): t = np.abs(XX - x - 14 * np.sin(YY / 60 + x)) < w * (.7 + YY / 500); img[t] = C(c)                               # boughs far behind
    crown(img, r)
    # the paper: it comes down from above in long folds, and the last length is the street
    lines = [(262, 460, 0, 40), (300, 520, 40, 86), (236, 470, 86, 132), (270, 560, 132, 180)]
    for i, (x0, x1, y0, y1) in enumerate(lines):
        k = clamp((YY - y0) / (y1 - y0)); a = x0 + (12 if i % 2 else -12) * k; b = x1 + (-10 if i % 2 else 14) * k; m = (XX > a) & (XX < b) & (YY > y0) & (YY < y1 + 2); img[m] = ramp(k if i % 2 else 1 - k, [(0, 'd8c494'), (.3, 'f0e0bc'), (1, 'fffaec')])[m]; img[m & (np.abs(XX - a) < 1.6)] = C('b89c6c'); img[m & (np.abs(XX - b) < 1.6)] = C('b89c6c'); img[m & (YY > y1 - 2)] = C('a88c60')
        for y in range(int(y0) + 8, int(y1) - 4, 9): u = r.uniform(.4, .66); q = m & (np.abs(YY - y) < 1.1) & (XX > a + 12) & (XX < a + (b - a) * u) & (np.sin(XX * .5 + y) > -.8); img[q] = C('8c8cac'); q = m & (np.abs(YY - y) < 1.4) & (XX > b - 26) & (XX < b - 12); img[q] = C('c8944c')
    m = YY > 178 + 6 * np.sin(XX / 90); k = clamp((YY - 178) / 40); img[m] = ramp(k, [(0, 'd8c494'), (.4, 'f4e8c8'), (1, 'e4d0a0')])[m]; [img.__setitem__(m & (np.abs(YY - y - 6 * np.sin(XX / 90)) < .9) & (np.sin(XX * .3 + y) > -.7) & (XX % 240 > 26) & (XX % 240 < 170), C('9c9cb4')) for y in (190, 200, 210)]
    q = quad(0, 0, 268, 180); img[q] = img[q] * .8 + C('fcecc0') * .2
    for x, y, k in ((588, 190, 1.), (632, 194, .8), (70, 190, .7)): box(img, x - 13 * k, y - 26 * k, x + 13 * k, y, 'c89c68'); img[el(x, y - 30 * k, 15 * k, 11 * k)] = C('8c9cb8'); img[el(x - 3 * k, y - 33 * k, 8 * k, 5 * k)] = C('dce4f0'); box(img, x - 15 * k, y - 27 * k, x + 15 * k, y - 24 * k, '64708c')      # helmets for sale
    if torn:
        for x, y, a in zip(r.integers(4, 716, 46), r.integers(182, 214, 46), r.uniform(-1, 1, 46)): u, v = (XX - x) * np.cos(a) + (YY - y) * np.sin(a), (YY - y) * np.cos(a) - (XX - x) * np.sin(a); q = (np.abs(u) < 6) & (np.abs(v) < 2.6); img[q] = C('ffffff'); img[q & (v > 1)] = C('b09468')
    finish(img, 'longreceipt', .45, .06)


def tower_(img, x, base, n, w, c, seed=0):
    r = np.random.default_rng(seed + int(x))
    for i in range(n): dx = r.uniform(-1.2, 1.2); y = base - 5 * i; box(img, x - w + dx, y - 5, x + w + dx, y, c[0]); box(img, x - w + dx, y - 4.4, x + w + dx, y - 1, c[1]); box(img, x - w + dx + 1, y - 4.4, x - w * .3 + dx, y - 2.6, c[2])
    img[el(x, base - 5 * n, w, 2.4)] = C(c[2])


GOLD, COPPER, SILVER = ('7c5020', 'c8903c', 'fcd870'), ('6c3828', 'b06c44', 'ecb084'), ('4c5878', '8c9cb8', 'dce4f0')
def far_counting(ship=False):
    n = noise(H, W, 90, 3, 5) - .5; img = ramp(clamp(.52 + .12 * n - YY / 600 + .2 * np.exp(-((XX - 400) / 170) ** 2)), [(0, '1c3444'), (.5, '34586c'), (1, '6c98a4')])
    # shelves of ledgers up to the ceiling
    r = np.random.default_rng(8)
    for x0, x1 in ((10, 250), (520, 712)):
        box(img, x0 - 5, 8, x1 + 5, 214, '3c2830')
        for y in range(44, 200, 38):
            box(img, x0, y - 34, x1, y, '24202c'); x = x0 + 2
            while x < x1 - 10: w, h = int(r.integers(8, 15)), int(r.integers(22, 32)); c = (('24485c', '3c6c80', '6c9cac'), ('4c3860', '6c5484', '9c84b0'), ('54503c', '7c7858', 'b0a880'), ('6c4c38', '987050', 'c8a078'))[int(r.integers(4))]; x_ = min(x + w, x1 - 2); box(img, x, y - h, x_, y, c[0]); box(img, x + 1, y - h, x_ - 1, y, c[1]); box(img, x + 1, y - h, x + 3, y, c[2]); box(img, x + 3, y - h * .7, x_ - 2, y - h * .7 + 3, 'dcc48c'); x += w + int(r.integers(0, 3))
            box(img, x0 - 5, y, x1 + 5, y + 4, '805848')
    q = quad(0, 8, 268, 214); img[q] = img[q] * .66 + C('446878') * .34
    # a high window, and dust that shines
    x = 392; a = (np.abs(XX - x) < 46) & (YY > 56) & (YY < 156) | el(x, 58, 46, 44); b = (np.abs(XX - x) < 41) & (YY > 58) & (YY < 152) | el(x, 59, 41, 39); img[a] = C('3c2830'); img[b] = ramp(clamp(YY / 150), [(0, 'fcd478'), (1, 'fcf4d0')])[b]; img[b & ((np.abs(XX - x) < 1.6) | (np.abs(YY - 72) < 1.4) | (np.abs(YY - 112) < 1.4))] = C('3c2830'); glow(img, x, 90, 150, 'ffe49c', .30)
    box(img, 0, 0, W, 8, '241c28'); box(img, 0, 208, W, 216, '3c2830')
    for x, k, w, c in ((288, 15, 13, GOLD), (316, 9, 12, COPPER), (470, 12, 13, SILVER), (500, 20, 13, GOLD), (640, 13, 14, COPPER), (672, 24, 14, GOLD), (704, 10, 13, SILVER), (24, 12, 13, GOLD), (54, 18, 13, SILVER)): tower_(img, x, 212, k, w, c)
    # a small chair in front of a big desk
    box(img, 356, 160, 446, 168, '5c3428'); box(img, 358, 160, 444, 164, 'c08860'); [box(img, u, 168, u + 6, 212, '7c5040') for u in (360, 436)]; box(img, 380, 188, 400, 192, 'b88460'); box(img, 380, 170, 383, 212, '8c5c44'); box(img, 397, 188, 400, 212, '8c5c44'); box(img, 404, 152, 432, 160, 'fcf4e4'); box(img, 404, 158, 432, 160, '3c7c84')
    if ship: q = quad(386, 169, 430, 184); img[q] = C('8c5c44'); [img.__setitem__(m, C('fcf4e4')) for m in ((np.abs(np.hypot((XX - 408) / 15, (YY - 177) / 5) - 1) < .16), quad(397, 171, 399, 175))]
    finish(img, 'counting', .45, .06)


def far_notforsale(kind=''):
    ev = kind == 'slid'; n = noise(H, W, 100, 3, 5) - .5; img = sky((0, '3c3c78'), (.5, 'a4749c'), (1, 'f4b89c')) if ev else sky((0, '5c9cd0'), (.45, 'a8d4e4'), (1, 'fcecc4')); r = np.random.default_rng(3)
    if not ev: [img.__setitem__(np.hypot((XX - x) / a, (YY - y) / b) + .5 * (noise(H, W, 7, 2, 4) - .5) < 1, C('fcfaf0')) for x, y, a, b in ((250, 46, 58, 10), (430, 34, 70, 12), (560, 70, 44, 8))]
    for y0, c in ((150, 'c8b480' if not ev else '8c6c94'), (166, 'a89458' if not ev else '6c5480')): t = y0 + 8 * np.sin(XX / 46 + y0) + 5 * np.sin(XX / 17); img[YY > t] = C(c)                               # the crown, seen from above
    crown(img, r, ev)
    # the edge of the roof: tiles, a rail, garlands of blank tags
    box(img, 0, 186, W, 216, '4c3450'); [box(img, x + 12 * (j % 2), 188 + 9 * j, x + 22 + 12 * (j % 2), 196 + 9 * j, ('7c5474', '8c6484')[(x // 24 + j) % 2]) for j in range(3) for x in range(-12, W, 24)]
    box(img, 0, 176, W, 180, 'd8a03c'); box(img, 0, 176, W, 178, 'fce494'); [box(img, x, 178, x + 3, 188, '9c6420') for x in range(6, W, 28)]
    for x0 in (0, 240, 480): u = (XX - x0) / 240; yy = 22 + 46 * (1 - (2 * u - 1) ** 2); q = (u > 0) & (u < 1) & (np.abs(YY - yy) < 1); img[q] = C('9c7c50'); [(box(img, x0 + 240 * t - 5, 22 + 46 * (1 - (2 * t - 1) ** 2), x0 + 240 * t + 5, 22 + 46 * (1 - (2 * t - 1) ** 2) + 13, 'fffaf0')) for t in (.14, .3, .46, .62, .78, .92)]
    [box(img, x - 3, 14, x + 3, 188, '7c5040') for x in (1, 240, 480, 719)]
    if kind != 'empty':
        # all of the friends on one bench, a little in the haze
        keep = low.SCRIPT, low.SEA; sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'concept')); import story_bill as SB; low.SCRIPT, low.SEA = keep
        from PIL import Image
        one = 1. if img.max() <= 1.5 else 255.; keep_ = img.copy()
        for i, (im, _, _) in enumerate(SB.gang(True)):
            a = np.asarray(im[0]).astype(np.uint8); s = .56; a = np.asarray(Image.fromarray(a).resize((int(a.shape[1] * s), int(a.shape[0] * s)), Image.LANCZOS)).astype(float); x, y = 196 + 22 * i, 204; x0, y0 = int(x - im[1] * s), int(y - im[2] * s); yy = slice(max(0, -y0), a.shape[0]); xx = slice(max(0, -x0), min(a.shape[1], W - x0)); a = a[yy, xx]; m = a[..., 3] > 120; img[y0 + yy.start:y0 + yy.start + a.shape[0], x0 + xx.start:x0 + xx.start + a.shape[1]][m] = a[m][:, :3] / 255 * one
        d = np.abs(img - keep_).max(-1) > .004 * one; img[d] = img[d] * .56 + C('c4a8b0' if not ev else '8c7098') * .44
        box(img, 178, 196, 396, 203, '6c4840'); box(img, 178, 196, 396, 198, 'c49470'); [box(img, x, 203, x + 5, 214, '5c3c38') for x in (188, 284, 382)]
    # her desk, and what she has paid for
    x = 470; box(img, x - 40, 160, x + 40, 214, '3c2030'); box(img, x - 38, 162, x + 38, 214, '805048'); box(img, x - 44, 156, x + 44, 163, 'c08860'); box(img, x - 44, 156, x + 44, 158, 'f0c898'); box(img, x - 28, 172, x + 28, 204, '643c3c'); img[el(x, 188, 10, 10)] = C('d8a03c'); img[el(x, 188, 7, 7)] = C('fce494')
    if not ev:
        for i in range(90): t = r.random(); a = 610 + r.normal(0, 1) * 34 * (1 - t * .6); y = 212 - 78 * t * np.exp(-((a - 610) / 60) ** 2); c = GOLD if i % 3 else SILVER; img[el(a, y, 6.4, 4)] = C(c[0]); img[el(a, y - 1, 5.4, 3)] = C(c[1]); img[el(a - 1, y - 2, 3, 1.4)] = C(c[2])
        for a, y, w, h, c in ((580, 190, 24, 18, '3c8088'), (640, 186, 28, 22, '7c549c'), (612, 158, 20, 16, 'c08c54')): box(img, a - w / 2, y - h, a + w / 2, y, '3c2030'); box(img, a - w / 2 + 1, y - h + 1, a + w / 2 - 1, y, c); box(img, a - w / 2 + 1, y - h + 1, a + w / 2 - 1, y - h + 4, 'fce494')
        img[(np.abs(np.hypot((XX - 660) / 9, (YY - 160) / 12) - 1) < .22)] = C('dca038'); box(img, 656, 172, 664, 196, 'dca038'); box(img, 648, 194, 672, 200, 'fcd870')
    else: box(img, 566, 176, 652, 188, '4c3450'); box(img, 566, 176, 570, 192, 'd8a03c'); [img.__setitem__(el(a, 211, 6, 3), C('c8903c')) for a in (560, 596, 652)]; img[quad(576, 170, 648, 186)] = img[quad(576, 170, 648, 186)]; glow(img, 120, 150, 200, 'ffc080', .25)
    finish(img, 'notforsale', .45, .06)


# ---------------------------------------------------------------- what stands there

def rolls(seed=1):
    def paint(c): [c.hull((x, y, z), drum(l, 8, 20), 'papers', R=rot('z', 90 if q else 0)) for x, y, z, l, q in ((-9, 8, 5, 18, 1), (-6, 23, 3, 15, 1), (18, 18, -2, 18, 0))]; c.hull((18, 36.6, -2), drum(.6, 3, 14), 'woods'); c.poly([(-26, 0, 8), (-26, 1, 24), (4, 1, 24), (4, 0, 8)], 'papers', normal=(0, 1, 0)); [c.tube([(-22, 1.6, z), (-4, 1.6, z)], [.7], 'inks') for z in (13, 17, 21)]
    return 64, 50, 16, 18, paint, None


def tagpost(seed=1):
    def paint(c): c.tube([(0, 0, 0), (0, 58, 0)], [2.4], 'woods'); c.hull((2, 50, 2.6), slab(18, 9, 1.4, 1), 'papers', R=rot('z', -5)); [c.tube([(-10, 52 - 6 * i + (0 if i else 1), 4.4), (8 - 6 * i, 51 - 6 * i, 4.4)], [1], 'inks') for i in (0, 1)]; c.blob((0, 60, 0), 3.4, 'coins')
    return 56, 74, 14, 10, paint, None


def coins(seed=1):
    def paint(c):
        r = np.random.default_rng(seed)
        for x, z, n, m in ((-15, 2, 7, 'coins'), (4, 5, 4, 'coppers'), (17, -3, 10, 'coins')): [c.hull((x + r.uniform(-1, 1), 2.2 + 4.2 * i, z), drum(1.9, 10, 22), m) for i in range(n)]
        c.hull((-2, 1.6, 17), drum(1.4, 9.4, 22), 'silvs')
    return 64, 60, 16, 16, paint, None


def ledgers(seed=1):
    def paint(c): [(c.hull((dx, y, 0), slab(19, 4.4, 13, .8), m, R=rot('y', a)), c.hull((dx + .6, y, 0), slab(18.8, 3, 12.6, .3), 'papers', R=rot('y', a))) for y, dx, a, m in ((5, 0, 6, 'books'), (14.6, -2, -9, 'bookp'), (24, 1, 14, 'books'))]; c.tube([(6, 29, 0), (12, 46, -2)], [1.2, .6], 'silvs'); c.hull((5, 30, 0), drum(3, 5, 16), 'inks')
    return 58, 56, 16, 18, paint, None


def chairs(seed=1):
    def paint(c): [([c.tube([(x + a, 0, z), (x + a, 20 if z > 0 else 44, z)], [1.6], 'woods') for a in (-8, 8) for z in (-7, 7)], c.hull((x, 21, 0), slab(10, 1.8, 9, 1), 'bookp' if seed % 2 else 'books'), c.hull((x, 39, -7), slab(10, 5, 1.2, 1), 'woods')) for x in (-14, 12)]
    return 60, 58, 20, 12, paint, None


def treasure(seed=1):
    def paint(c): c.hull((-6, 10, 0), slab(18, 10, 11, 2), 'woods'); c.hull((-6, 21, 0), slab(18.6, 2, 11.6, 1), 'coins'); [c.blob((x, y, z), (4.4, 2, 4.4), 'coins') for x, y, z in ((-14, 25, 2), (-6, 26, 4), (2, 25, 0), (15, 2, 8), (22, 2, 2))]; c.hull((17, 12, 0), drum(8, 4, 20, 8), 'silvs'); c.hull((17, 3, 0), drum(1.4, 7, 20), 'silvs'); c.tube([(-10, 28, 0), (-10, 40, 0)], [1.6], 'coins'); c.blob((-10, 44, 0), (5, 6, 5), 'silvs')
    return 62, 58, 18, 14, paint, None


low.PLACES |= {'longreceipt': ('e0c890', 'fcf0cc', '6c4c44', 'b09468', [(rolls, 6, 1.35, 1), (tagpost, 158, .5, 1), (rolls, 612, .7, 2), (tagpost, 716, 1.2, 2)]),
               'counting': ('54808c', '9cc0c4', '1c3040', '4c5860', [(coins, 6, 1.4, 1), (ledgers, 170, .44, 1), (ledgers, 606, .74, 2), (coins, 716, 1.35, 2)]),
               'notforsale': ('c49ca0', 'ecc8b8', '3c2c50', '8c6880', [(chairs, 4, 1.35, 1), (treasure, 628, .7, 1), (treasure, 716, 1.2, 2)])}


def paper(g):
    """The street is the receipt itself: one walks over sums."""
    xx, yy, line = g['xx'], g['yy'], g['line']; d = np.maximum(yy - line + 14, 1); u = (xx - g['w'] / 2) / (14 + d * .52); v = np.log(d) * 6; img = g['pick'](.60 + .12 * (g['fine'] - .5) + .16 * (g['mid_'] - .5) + .14 * g['pool'], '8c7458', 'c0a880', 'e4d4ac', 'fcf0d0', 'fffcf0'); r = np.floor(v); w = np.sin(np.floor(u * 7) * 5.1 + r * 3.7); m = (np.abs(v % 1 - .5) < .10) & (u % 6 > .5) & (u % 6 < 3.2) & (w > -.6); img[m] = C('8488a8'); m = (np.abs(v % 1 - .5) < .14) & (u % 6 > 4.4) & (u % 6 < 5.2) & (w > -.4); img[m] = C('c08c4c'); img[np.abs(u % 6 - .1) < .03] = C('d8a8a0'); return img


def tiles(a, *c):
    def paint(g): xx, yy, line = g['xx'], g['yy'], g['line']; d = np.maximum(yy - line + 14, 1); v = np.log(d) * 4.6; i = np.floor(v); u = (xx - g['w'] / 2) / (16 + d * .5) + .5 * (i % 2); k = np.sin(i * 7.7 + np.floor(u) * 4.3) * .5; img = g['pick'](.48 + .16 * k + .12 * (g['fine'] - .5) + .14 * (g['mid_'] - .5) + .14 * g['pool'], *c); e = (np.abs(u % 1 - .5) > .475) | (np.abs(v % 1 - .5) > .455); img[e] = C(a); return img
    return paint


low.FLOORS |= dict(longreceipt=paper, counting=tiles('24384c', '24384c', '3c5868', '5c8088', '8cb0ac', 'c0d8c8'), notforsale=tiles('4c3458', '4c3458', '745078', '9c7494', 'c89cac', 'ecc8c0'))
F_ = dict(longreceipt=('8c7458', 'c8b084', 'fcf0d0'), counting=('1c3040', '3c5c70', '74a0a4'), notforsale=('3c2c50', '6c4c74', 'a47c98'))
low.FRONTS |= {p: (lambda s, r, a, b, q=q: [s.heap(x, 212, 104, 38, [(0, q[0]), (.55, q[1]), (1, q[2])], int(x)) for x in (0, 720)]) for p, q in F_.items()}; low.NEAR |= {p: q[:2] for p, q in F_.items()}; low.RAYS |= dict(longreceipt=('fffce0', 90, 4, 74, 6), counting=('ffecb0', 96, 4, 70, 6), notforsale=('fff0d0', 90, 4, 74, 6))
ALL = ('longreceipt', 'counting', 'notforsale'); SHADE = dict(longreceipt='6c4c4c', counting='142434', notforsale='342444'); MORE = dict(longreceipt=('torn',), counting=('ship',), notforsale=('slid', 'empty'))


def ground(place): keep = low.PLACES[place]; low.PLACES[place] = (*keep[:2], SHADE[place], *keep[3:]); low.ground(place); low.PLACES[place] = keep


def far(place):
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets'); fn = globals()[f'far_{place}']
    for k in MORE[place]: fn(k); shutil.move(f'{here}/{place}_far.png', f'{here}/{place}_{k}_far.png')
    fn()


if __name__ == '__main__':
    a = sys.argv[1:]
    for p in [x for x in a if x in ALL] or ALL:
        for t in [x for x in a if x not in ALL] or ['far', 'mid', 'ground', 'near', 'rays']: far(p) if t == 'far' else ground(p) if t == 'ground' else getattr(low, t)(p)
