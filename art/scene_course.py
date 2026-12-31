"""Paints the places of the fifty-eighth act: python3 art/scene_course.py [place] [layer]

tasteless        a market in the morning. Every stall is full, every colour is a little grey, and in every pile one piece is missing
larder           a shelf as long as a street, and on every cushion under every glass bell lies a best piece
somebodytoeatit  the back door of the larder in the evening, with crates that are paid for
Further skies: tasteless_fresh_far and larder_fresh_far, once the taste is back."""
import sys
import numpy as np
import scene_spoon as sp
from scene_twelve import *

low.SCRIPT = 'scene_course.py'
low.SEA = low.SEA | {'mwoo': (R('54382c', '8c6444', 'bc9468', 'e4c89c'), .05, .08), 'mapp': (R('4c5c3c', '88986c', 'b8c494', 'e4e8c4'), .4, .03), 'mstr': (R('2c5860', '54888c', '90bcb4', 'c8e4d8'), .1, .04), 'mcre': (R('a89c90', 'dcd4c4', 'f8f4e8'), .05, .03), 'mvel': (R('3c3464', '645890', '9c8cc0', 'd0c4e4'), .1, .04), 'mgls': (R('5c8898', '9cc8d0', 'dcf4f4', 'ffffff'), 1., .0)}


def grey(img, k): l = (img @ np.array([.3, .59, .11]))[..., None]; img[:] = clamp(l * np.array([1.02, 1., .97]) * k + img * (1 - k))


def pile(img, x, y, n, c, r=6.2, gap=True, leaf=None):
    """Fruit in rows, seen from the front. In the upper row the best one is missing, and a receipt lies in the hole."""
    for j in range(3):
        m = n - j
        for i in range(m):
            u, v = x + (i - (m - 1) / 2) * r * 1.9, y - j * r * 1.5
            if gap and j == 1 and i == m // 2: img[el(u, v, r, r * .9)] = C('342838'); box(img, u - 3.4, v - 3, u + 4, v + 4, 'fff8e4'); box(img, u - 2, v - 1, u + 2.6, v, '8c8494'); box(img, u - 2, v + 1.4, u + 1.6, v + 2.4, '8c8494'); continue
            img[el(u, v, r + 1, r + .6)] = C('342838'); img[el(u, v, r, r - .4)] = C(c); img[el(u - 1.8, v - 2, 2, 1.6)] = clamp(C(c) * 1.35); leaf and img.__setitem__(el(u + 1, v - r, 2.6, 1.4), C(leaf))


def stall_(img, x, foot, w, a, goods, gap=True):
    """A stall with a striped awning and a full display."""
    for s in (-1, 1): box(img, x + s * w * .46 - 3, foot - 96, x + s * w * .46 + 3, foot, INK); box(img, x + s * w * .46 - 1.6, foot - 95, x + s * w * .46 + 1.6, foot, '8c6444')
    box(img, x - w * .46, foot - 70, x + w * .46, foot - 40, '5c4c54'); q = quad(x - w * .5, foot - 40, x + w * .5, foot); box(img, x - w / 2 - 2, foot - 42, x + w / 2 + 2, foot + 1, INK); box(img, x - w / 2, foot - 40, x + w / 2, foot, 'a87c54'); box(img, x - w / 2, foot - 40, x + w / 2, foot - 36, 'dcb07c'); [box(img, u, foot - 36, u + 1.4, foot, '7c5438') for u in np.arange(x - w / 2 + 12, x + w / 2, 13)]
    k = len(goods); [pile(img, x + (i - (k - 1) / 2) * w / k, foot - 45, 4 if w / k > 40 else 3, *g_, gap=gap) for i, g_ in enumerate(goods)]
    y0, y1 = foot - 116, foot - 90; t = clamp((YY - y0) / (y1 - y0)); h = w * (.46 + .08 * t); m = lambda g: (np.abs(XX - x) < h + g) & (YY > y0 - g) & (YY < y1 + g); n = 9; u = (XX - x + h) / (2 * h) * n; img[m(2)] = C(INK); s_ = (np.floor(u) % 2 == 0); c1, c2 = C(a), C('fff4e0'); img[m(0) & s_] = c1; img[m(0) & ~s_] = c2; img[m(0) & (YY < y0 + 5)] *= 1.1; b = (np.abs(XX - x) < w * .54) & (YY >= y1) & (YY < y1 + 5 + 4 * np.sqrt(clamp(1 - (2 * ((XX - x + w * .54) / (w * 1.08) * n % 1) - 1) ** 2))); u2 = np.floor((XX - x + w * .54) / (w * 1.08) * n) % 2 == 0; img[b & u2] = c1 * .86; img[b & ~u2] = c2 * .88; clamp(img)


GOODS = {'apple': ('9cb45c', 6.2), 'onion': ('d0a068', 6), 'cabbage': ('84b088', 7), 'plum': ('8c78b0', 5.4), 'pear': ('d4c468', 6), 'rad': ('d890a8', 5.2)}


def far_tasteless(kind=''):
    img = np.zeros((H, W, 3)); n = noise(H, W, 90, 4, 195); img[:] = ramp(clamp(YY / 190 + .12 * (n - .5)), [(0, '88b8d0'), (.6, 'c4dce0'), (1, 'fff0d4')])
    for x, y, r in ((120, 30, 24), (156, 36, 18), (560, 26, 22), (596, 32, 17)): img[el(x, y, r * 1.6, r * .5)] = C('fffdf4')
    for i, (x, w, h, s) in enumerate(((44, 90, 96, 1), (170, 78, 82, -1), (300, 84, 100, 1), (470, 86, 92, -1), (604, 82, 78, 1), (724, 92, 100, -1))): house_(img, x, 196, w, h - 26, *WALLS[(i + 2) % 5], side=s)
    img[:] = img * .74 + C('d8e4dc') * .26; g_ = lambda *k: [GOODS[q] for q in k]; f = kind != 'fresh'; stall_(img, 96, 204, 158, '4c9c98', g_('apple', 'onion', 'cabbage'), f); stall_(img, 672, 204, 158, '5c84b8', g_('pear', 'rad', 'onion'), f); stall_(img, 300, 196, 96, 'd89c50', g_('plum', 'apple'), f); stall_(img, 474, 196, 96, '8c74b0', g_('cabbage', 'pear'), f)
    box(img, 0, 203, W, 216, 'b8a48c'); box(img, 0, 203, W, 205, 'e8d8bc'); grey(img, .06 if not f else .52); finish(img, 'tasteless', .45, .10)


def bell_(img, x, foot, k, what, lit=1.):
    """A cushion, on it a best piece, over it a glass bell."""
    e = lambda a, b, c, d, col: img.__setitem__(el(x + a * k, foot + b * k, c * k, d * k), C(col) * lit); e(0, -4, 17, 6, INK); e(0, -4.6, 15.4, 4.8, '8c78b8'); e(0, -6, 12, 2.6, 'b4a4d8'); [e(s * 15, -4, 2, 2, 'f0c868') for s in (-1, 1)]
    c, r = what; e(0, -14, r + 1.2, r + 1.2, INK); e(0, -14, r, r, c); img[el(x - r * .3 * k, foot - (14 + r * .35) * k, r * .36 * k, r * .3 * k)] = clamp(C(c) * 1.4) * lit
    m = lambda g: (np.abs(XX - x) < (17 + g) * k) & (YY < foot - 1 * k) & (((XX - x) / ((17 + g) * k)) ** 2 + np.minimum(0, (YY - foot + 20 * k) / ((17 + g) * k)) ** 2 < 1); q = m(1.2) & ~m(0); img[q] = C('d8f0f4') * lit; img[m(0)] = img[m(0)] * .84 + C('d8f4f8') * .15 * lit; img[(np.abs(XX - x + 11 * k) < 1.3 * k) & (YY > foot - 24 * k) & (YY < foot - 9 * k)] = C('ffffff') * lit; e(0, -39, 3, 3, 'f0c868')


def far_larder(kind=''):
    img = np.zeros((H, W, 3)); n = noise(H, W, 80, 4, 196); img[:] = ramp(clamp(YY / 215 * .6 + .4 * n), [(0, '2c2440'), (.6, '443454'), (1, '584464')]); r = np.random.default_rng(5); col = [('a8b868', 7), ('dcac70', 7), ('dcb478', 8), ('90b45c', 5), ('b87c98', 6), ('9c84c0', 6), ('e4d078', 7), ('c08c60', 8)]
    for y, h in ((62, 58), (130, 62), (200, 64)):
        box(img, 0, y - h + 4, W, y, '34284c'); box(img, 0, y, W, y + 8, INK); box(img, 0, y + 1, W, y + 6, 'a07450'); box(img, 0, y + 1, W, y + 2.6, 'e0b480')
        for i, x in enumerate(np.arange(30 + 14 * (y == 130), W, 56)): bell_(img, x, y, 1.12 if y > 190 else 1., col[int(r.integers(8))], .92); box(img, x - 9, y + 1.6, x + 9, y + 6, 'fff4d8'); box(img, x - 6, y + 3.4, x + 5, y + 4.4, '8c7484')
    for x in (2, 226, 450, 674): box(img, x - 5, 0, x + 5, 208, INK); box(img, x - 3.4, 0, x + 3.4, 208, '8c6044'); box(img, x - 3.4, 0, x - 1.6, 208, 'c8945c')
    glow(img, 384, 100, 300, 'ffe0a8', .20); box(img, 0, 206, W, 216, '5c4454'); box(img, 0, 206, W, 208, 'a87c74'); grey(img, .04 if kind == 'fresh' else .36); finish(img, 'larder', .45, .10)


def far_somebodytoeatit():
    img = np.zeros((H, W, 3)); n = noise(H, W, 90, 4, 197); img[:] = ramp(clamp(YY / 200 + .1 * (n - .5)), [(0, '40407c'), (.6, '9870a0'), (1, 'f0b498')]); m = YY > 34; r = np.floor(YY / 12); q = ramp(clamp(YY / 215 + .3 * (n - .5)), [(0, '6c5470'), (1, '94707c')]); q[(YY % 12 < 1) | ((XX + 13 * (r % 2)) % 26 < 1)] *= .84; img[m] = q[m]; box(img, 0, 30, W, 38, INK); box(img, 0, 31, W, 36, 'b88c88')
    # the open back door, light falls out, and through it one sees the long shelf
    box(img, 290, 48, 478, 206, INK); box(img, 295, 53, 473, 206, 'b07c50'); box(img, 295, 53, 473, 57, 'e4b880'); box(img, 306, 64, 462, 206, '5c4058'); glow(img, 384, 140, 120, 'ffe0a0', .8); [(box(img, 306, y, 462, y + 4, 'a87850'), [bell_(img, x, y, .62, w) for x, w in zip((326, 356, 412, 442), (('a8b868', 7), ('dcac70', 7), ('90b45c', 5), ('b87c98', 6)))]) for y in (104, 146, 188)]
    for a, b in ((254, 294), (474, 514)): box(img, a, 50, b, 208, INK); box(img, a + 3, 53, b - 3, 206, '8c5c44'); [box(img, u, 53, u + 1.4, 206, '644038') for u in np.arange(a + 11, b - 3, 9)]; [box(img, a + 3, y, b - 3, y + 5, 'c08c60') for y in (76, 170)]
    beam(img, 210, 70, 210, 86, 1.4, INK, INK); [glow(img, x, 96, 90, 'ffd890', .5) or box(img, x - 8, 84, x + 8, 108, INK) or box(img, x - 6, 87, x + 6, 105, 'ffe8a8') for x in (210, 558)]; beam(img, 558, 70, 558, 86, 1.4, INK, INK)
    for x, y, w, h in ((30, 205, 72, 48), (104, 205, 58, 40), (48, 157, 64, 40), (600, 205, 70, 46), (672, 205, 74, 52), (628, 159, 60, 38)):
        box(img, x - 2, y - h - 2, x + w + 2, y + 1, INK); box(img, x, y - h, x + w, y, 'b08458'); [box(img, x, y - h + j, x + w, y - h + j + 1.4, '785440') for j in np.arange(10, h, 11)]; box(img, x, y - h, x + 5, y, 'd8ac78'); box(img, x + w - 5, y - h, x + w, y, '906848'); box(img, x + w * .34, y - h * .62, x + w * .7, y - h * .26, 'fff4dc'); box(img, x + w * .40, y - h * .50, x + w * .64, y - h * .46, '8c8494'); box(img, x + w * .40, y - h * .38, x + w * .56, y - h * .34, '8c8494')
    box(img, 0, 205, W, 216, '84687c'); box(img, 0, 205, W, 207, 'd0a8a0'); grey(img, .22); finish(img, 'somebodytoeatit', .45, .10)


def crate_(seed=1):
    """A crate of apples that taste of Tuesday."""
    def paint(c):
        c.hull((0, 9, 0), slab(18, 9, 11, .8), 'mwoo'); [c.hull((0, y, 11.4), slab(18.6, 2.2, .8, .3), 'mcre' if y == 9 else 'mwoo') for y in (3.4, 9, 14.8)]
        r = np.random.default_rng(seed); [c.blob((x + r.uniform(-1, 1), 20 + (abs(z) < 3) * 3, z), 5.4, 'mapp') for x in (-11, 0, 11) for z in (-5, 0, 5)]
    return 58, 48, 29, 10, paint, None


def sacks(seed=1):
    def paint(c): [(c.blob((x, h, z), (10, h, 9), 'mcre'), c.tube([(x, 2 * h - 1, z), (x + 1, 2 * h + 4, z)], [3, 5], 'mcre'), c.tube([(x + 3.4 * np.cos(a), 2 * h - .4, z + 3.4 * np.sin(a)) for a in np.linspace(0, 6.283, 12)], [.9], 'mwoo')) for x, z, h in ((-9, -2, 12), (9, 2, 9.4))]
    return 60, 48, 30, 10, paint, None


def cushions(seed=1):
    """Cushions on a pile, and the topmost one has a glass bell."""
    def paint(c): [(c.blob((x, y, 0), (18, 4.6, 13), m), [c.blob((x + 17 * s, y, 8), 2, 'tbra') for s in (-1, 1)]) for x, y, m in ((0, 5, 'mvel'), (1.4, 13, 'mstr'), (-1, 21, 'mvel'))]; c.blob((0, 30, 0), 6, 'mapp'); c.hull((0, 31, 0), drum(5, 11, 26), 'mgls'); c.blob((0, 36, 0), (11, 11, 11), 'mgls', new=False); c.blob((0, 48.6, 0), 2.6, 'tbra')
    return 56, 64, 28, 10, paint, None


low.PLACES |= {'tasteless': ('b0b4a8', 'fff4dc', '44404c', 'b8a48c', [(crate_, 8, 1.4, 1), (sacks, 186, .74, 1), (crate_, 610, .74, 2), (sacks, 716, 1.3, 2)]), 'larder': ('7c6888', 'fce4bc', '241c34', '5c4454', [(cushions, 8, 1.4, 1), (cushions, 716, 1.3, 2)]), 'somebodytoeatit': ('a08098', 'ffe0b8', '2c2438', '84687c', [(crate_, 8, 1.4, 1), (sacks, 716, 1.35, 1)])}
low.FLOORS |= dict(tasteless=slabs('645c5c', '94887c', 'aca090', 'c4b8a4', 'e4dcc8'), larder=wide('281c30', '4c3848', '685058', '84686c', 'b4948c'), somebodytoeatit=slabs('3c3044', '64506c', '7c6480', '987c94', 'c4a4b0'))
q0 = {'tasteless': ('443c44', '74685c', 'a89c84'), 'larder': ('241c34', '4c3850', '846878'), 'somebodytoeatit': ('2c2438', '54405c', '907490')}
low.FRONTS |= {p: (lambda s, r, a, b, q=q: [s.heap(x, 212, 104, 38, [(0, q[0]), (.55, q[1]), (1, q[2])], int(x)) for x in (0, 720)]) for p, q in q0.items()}; low.NEAR |= {p: q[:2] for p, q in q0.items()}; low.RAYS |= dict(tasteless=('fff4d0', 600, 5, 70, 5), larder=('ffe0b0', 384, 4, 60, 5), somebodytoeatit=('ffd8a0', 384, 5, 70, 5))
sp.ALL = ALL = ('tasteless', 'larder', 'somebodytoeatit'); sp.SHADE = {**sp.SHADE, **{p: q[0] for p, q in q0.items()}}; sp.MORE = {**sp.MORE, 'tasteless': {'fresh': 'fresh'}, 'larder': {'fresh': 'fresh'}, 'somebodytoeatit': {}}; sp.far_tasteless, sp.far_larder, sp.far_somebodytoeatit = far_tasteless, far_larder, far_somebodytoeatit


if __name__ == '__main__':
    n = [a for a in sys.argv[1:] if a in ALL] or ALL; t_ = [a for a in sys.argv[1:] if a not in ALL] or ['far', 'mid', 'ground', 'near', 'rays']
    for q in n:
        for t in t_: far(q) if t == 'far' else ground(q) if t == 'ground' else getattr(low, t)(q)
