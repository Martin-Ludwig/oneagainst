"""Paints the place of the thirty-fifth act: python3 art/scene_piggy.py [place] [layer]

nursery   a room in a gutter, not wider than a bed and a half. On every toy hangs what it cost. _home_far: they live here now, and one lamp burns"""
import os, shutil, sys
import numpy as np
import scene_low as low
from raster import hexc, rot, slab
from clock import disc, drum
from minihopper import small
from scene import C, W, clamp, noise, ramp
from scene_bill import R, words
from scene_chair import seg_
from scene_even import box
from scene_inside import rbox
from scene_low import H, XX, YY, finish, glow, sky

low.SCRIPT = 'scene_piggy.py'
low.SEA = low.SEA | {'toyb': (R('1c4058', '2c6c84', '54a0b0', '98d0d0', 'd8f4ec'), .15, .03), 'toyy': (R('8c5820', 'd09838', 'f4cc64', 'fcecac'), .15, .03), 'toyg': (R('2c5038', '4c8454', '80b46c', 'c0dc98'), .12, .03), 'toyp': (R('4c2c64', '7c5098', 'ac84c4', 'dcc0ec'), .12, .03), 'toyw': (R('9c8474', 'd4bca0', 'f4e4c8', 'fffaf0'), .08, .02), 'toyo': (R('5c3024', '945438', 'c88454', 'ecb880'), .1, .03)}
def tag(c, x, y, z=12.): c.tube([(x, y + 7, z - 1), (x + 3, y + 2, z)], [.5], 'toyy'); c.hull((x + 5, y, z), slab(5.6, 3.6, .7, .5), 'toyw', R=rot('z', -10)); [c.mark((x + 3 + 3 * i, y + d, z + 1.2), hexc('4c3c5c'), 6) for i in (0, 1) for d in np.arange(-1.6, 1.7, .4)]


def ptag(img, x, y, k=1.):
    q = (np.abs(XX - x) < 9 * k) & (np.abs(YY - y) < 5 * k); img[(np.abs(XX - x) < 10 * k) & (np.abs(YY - y) < 6 * k)] = C('5c4454'); img[q] = C('fff8e4'); [box(img, x - 4 * k + i * 5 * k, y - 3 * k, x - 2 * k + i * 5 * k, y + 3 * k, '7c6890') for i in (0, 1)]


def far_nursery(home=False):
    """The roof comes down on both sides, and between them there is wallpaper with small eggs on it."""
    n, f = noise(H, W, 70, 3, 5) - .5, noise(H, W, 5, 2, 8) - .5; img = ramp(clamp(.56 + .16 * n + .05 * f - YY / 1400), [(0, '7c9c90'), (.5, 'a8c4ac'), (1, 'd4e0bc')]); s_ = (np.floor(XX / 30) % 2 == 0); img[s_] *= .955; u, v = (XX % 60) - 30, ((YY + 18 * (np.floor(XX / 60) % 2)) % 44) - 22; img[np.hypot(u / 3.4, v / 4.6) < 1] = C('f4ecc8')
    box(img, 0, 206, W, 224, 'c8a888'); box(img, 0, 206, W, 209, 'ecd4b0'); box(img, 0, 224, W, H, '8c6458')
    for s in (-1, 1):                                             # the slanting roof with its beams
        d = (XX - 372) * s; edge = 170 + YY * .78; m = d > edge; img[m] = ramp(clamp(.5 + .16 * n + .10 * np.sin((d - YY * .78) / 7)), [(0, '6c4850'), (.6, '9c705c'), (1, 'c89c78')])[m]; q = np.abs(d - edge) < 6; img[q] = C('5c3c48'); img[np.abs(d - edge + 1) < 3] = C('c49870')
    # the window: round, and as large as a plate
    x, y = 372, 62; glow(img, x, y, 110, 'ffe8a8' if not home else '8c98e0', .30); img[np.hypot(XX - x, YY - y) < 38] = C('5c3c48'); img[np.hypot(XX - x, YY - y) < 35] = C('d8ac74'); w = np.hypot(XX - x, YY - y) < 28; img[w] = (ramp(YY / 100, [(0, 'fce098'), (1, 'fcf4d0')]) if not home else ramp(YY / 100, [(0, '1c2460'), (1, '5464a8')]))[w]
    if home: box(img, x + 6, y - 16, x + 12, y - 10, 'fff0b0'); glow(img, x + 9, y - 13, 12, 'ffe090', .5)
    else: q = w & (np.hypot((XX - x + 14) / 22, (YY - y + 18) / 10) < 1); img[q] = C('d4b848')
    box(img, x - 1.6, y - 30, x + 1.6, y + 30, 'b08458'); box(img, x - 30, y - 1.6, x + 30, y + 1.6, 'b08458'); box(img, x - 44, y + 36, x + 44, y + 43, 'c89868'); box(img, x - 44, y + 36, x + 44, y + 38.4, 'f0cc98')
    # a shelf on the left with toys in a row, each with its number
    box(img, 116, 126, 304, 133, '9c6c50'); box(img, 116, 126, 304, 128.4, 'dcac7c')
    b = lambda x0, y0, x1, y1, c, hi=None: (box(img, x0, y0, x1, y1, c), hi and box(img, x0, y0, x1, y0 + 3, hi))
    b(126, 104, 146, 126, '5c8cac', '9cc4d4'); b(130, 88, 142, 104, 'd8a850', 'f8dc90'); [img.__setitem__(np.hypot(XX - a, YY - 112) < r, C(c)) for a, r, c in ((170, 14, '8c68a4'), (166, 5, 'c8a8dc'))]; q = (np.abs(XX - 206) < 16) & (YY > 100) & (YY < 126); img[q] = C('c88c5c'); img[np.hypot((XX - 206) / 16, (YY - 100) / 5) < 1] = C('f4dcac')
    for k in range(4): r_ = 11 - 2.4 * k; b(246 - r_, 118 - 9 * k, 246 + r_, 126 - 9 * k, ('5c9c74', 'd8a850', '7c5c9c', '5c8cac')[k], ('98c89c', 'f8dc90', 'b494cc', '9cc4d4')[k])
    img[np.hypot(XX - 284, YY - 102) < 9] = C('b48458'); img[np.hypot((XX - 284) / 9, (YY - 118) / 10) < 1] = C('b48458'); [img.__setitem__(np.hypot(XX - 284 - a, YY - 94) < 4, C('946440')) for a in (-7, 7)]
    [ptag(img, a, 138, .8) for a in (136, 170, 206, 246, 284)]
    # the doll's house on the right, and in it sits somebody and reads the paper
    x0, y0 = 470, 108; m = (np.abs(XX - x0 - 56) < (YY - y0 + 46) * 1.5) & (YY > y0 - 46) & (YY < y0 + 2) & (np.abs(XX - x0 - 56) < 66); img[m] = C('5c7ca8'); img[m & (YY < y0 - 38 + np.abs(XX - x0 - 56) * .66 + 3)] = C('94b4d4'); box(img, x0, y0, x0 + 112, y0 + 100, '6c4848'); box(img, x0 + 4, y0 + 4, x0 + 108, y0 + 96, 'f4dcb4')
    for i in (0, 1):
        for j in (0, 1): a, b_ = x0 + 8 + 52 * i, y0 + 8 + 46 * j; box(img, a, b_, a + 45, b_ + 40, ('c8a0b4', 'a4c4b8', 'e0c48c', '9cacd0')[i + 2 * j]); box(img, a, b_ + 35, a + 45, b_ + 40, '946850')
    box(img, x0 + 14, y0 + 30, x0 + 40, y0 + 43, 'fff4e0'); box(img, x0 + 14, y0 + 24, x0 + 18, y0 + 43, '7c5444'); box(img, x0 + 66, y0 + 26, x0 + 70, y0 + 43, '7c5444'); box(img, x0 + 66, y0 + 26, x0 + 96, y0 + 29, '946850'); box(img, x0 + 92, y0 + 26, x0 + 96, y0 + 43, '7c5444')
    small(img, XX, YY, C, x0 + 28, y0 + 89, 2.2, False); box(img, x0 + 2, y0 + 70, x0 + 15, y0 + 86, 'fffcf0'); [box(img, x0 + 4, y0 + 72 + 4 * i, x0 + 13, y0 + 73.6 + 4 * i, '8c8498') for i in range(4)]; ptag(img, x0 + 98, y0 + 110, 1.)
    if home: img[:] = img * .56 + np.array([.10, .08, .16]) * .44; glow(img, 372, 178, 230, 'ffc068', .46); glow(img, 372, 178, 90, 'ffe0a0', .26)
    finish(img, 'nursery', .4, .06)


# ---------------------------------------------------------------- what stands there

def horse(seed=1):
    """A rocking horse. Eleven coins, and only on Sundays."""
    def paint(c): c.tube([(28 * np.sin(a), 30 - 28 * np.cos(a), z) for a in np.linspace(-1.15, 1.15, 15) for z in (8,)], [2.4], 'toyo'); c.tube([(28 * np.sin(a), 30 - 28 * np.cos(a), -8) for a in np.linspace(-1.15, 1.15, 15)], [2.4], 'toyo'); [c.tube([(x, 26, z), (x * 1.3, 6, z)], [3.4, 2.8], 'toyw') for x in (-12, 12) for z in (-6, 6)]; c.blob((0, 31, 0), (18, 9, 8.4), 'toyw'); c.tube([(-13, 34, 0), (-20, 48, 0)], [7, 5.6], 'toyw', new=False); c.blob((-25, 49, 0), (9, 5.4, 5.4), 'toyw'); c.tube([(-13, 54, 0), (-9, 44, 0), (-6, 37, 0)], [3.4], 'toyo'); c.tube([(17, 34, 0), (25, 28, 0), (25, 19, 0)], [3, 1.6], 'toyo'); c.hull((0, 39, 0), slab(8, 2.4, 9, 1.4), 'toyb'); c.mark((-24, 51, 5.6), hexc('241c34'), 6); c.mark((-24.5, 51, 5.6), hexc('241c34'), 6); tag(c, 4, 18, 13)
    return 76, 66, -16, 12, paint, None


def blocks(seed=1):
    def paint(c): [c.hull((x, y, z), slab(9, 9, 9, 1), m, R=rot('y', a)) for x, y, z, m, a in ((-12, 9, 0, 'toyb', 12), (10, 9, 2, 'toyy', -14), (-2, 27, 0, 'toyp', 24), (0, 45, 0, 'toyg', -6))[:3 + seed % 2]]; tag(c, 10, 12, 14)
    return 56, 62, 20, 14, paint, None


def drum_(seed=1):
    def paint(c): c.hull((0, 14, 0), drum(12, 17, 24), 'toyb'); [c.hull((0, y, 0), drum(2, 18, 24), 'toyy') for y in (3, 25)]; c.hull((0, 27.6, 0), drum(.8, 16, 24), 'toyw'); [c.tube([(18 * np.sin(a), 25, 18 * np.cos(a)), (18 * np.sin(a + .26), 4, 18 * np.cos(a + .26))], [.8], 'toyw') for a in np.linspace(-1.4, 1.2, 6)]; [c.tube([(-14, 30, 4 + 6 * i), (12, 34, 4 - 4 * i)], [1.4], 'toyo') for i in (0, 1)]; tag(c, 6, 10, 19)
    return 52, 48, 18, 14, paint, None


def ball(seed=1):
    def paint(c): c.blob((0, 15, 0), 15, 'toyp'); c.tube([(15 * np.cos(a) * .96, 15 + 15 * np.sin(a), 15 * np.cos(a) * .3) for a in np.linspace(0, 6.283, 30)], [1.6], 'toyy', new=False); tag(c, 2, 10, 15)
    return 42, 40, 14, 12, paint, None


low.PLACES |= {'nursery': ('b4c4a8', 'dce0c0', '4c3c4c', '8c7068', [(blocks, 124, .56, 2), (drum_, 256, .36), (ball, 474, .36), (horse, 606, .72), (blocks, 706, 1.25, 1)])}


def boards(g):
    """Boards, and a round rug that has been brushed every Sunday."""
    v = np.floor(g['v'] / 9); edge = np.abs((g['v'] / 9) % 1 - .5); img = g['pick'](.44 + .16 * (np.sin(v * 7.7) * .5) + .16 * (g['fine'] - .5) + .14 * (g['mid_'] - .5) + .10 * g['pool'], '5c3c48', '7c5450', 'a4745c', 'c8986c', 'e4bc8c'); img[edge > .46] = C('4c3440'); d = np.hypot((g['xx'] - g['w'] / 2) / 150, (g['yy'] - g['line'] - 4) / 44); r = d < 1; ringed = np.floor(d * 7).astype(int) % 2
    img[r] = np.where(ringed[..., None] == 0, C('8c78a8'), C('c4b4d0'))[r] * (.94 + .16 * (g['fine'] - .5))[..., None][r]; img[(d >= 1) & (d < 1.04)] = C('6c5484'); return img


low.FLOORS |= dict(nursery=boards); low.FRONTS |= dict(nursery=lambda s, r, a, b: [s.heap(x, 210, 104, 40, [(0, '4c3458'), (.55, '7c5c90'), (1, 'b89cc8')], int(x)) for x in (0, 720)]); low.NEAR |= dict(nursery=('4c3458', '7c5c90')); low.RAYS |= dict(nursery=('fff4c0', 90, 4, 74, 6))
ALL = ('nursery',); SHADE = dict(nursery='4c3450')


def ground(place): keep = low.PLACES[place]; low.PLACES[place] = (*keep[:2], SHADE[place], *keep[3:]); low.ground(place); low.PLACES[place] = keep


def far(place): here = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets'); far_nursery(True); shutil.move(f'{here}/{place}_far.png', f'{here}/{place}_home_far.png'); far_nursery()


if __name__ == '__main__':
    a = sys.argv[1:]
    for p in [x for x in a if x in ALL] or ALL:
        for t in [x for x in a if x not in ALL] or ['far', 'mid', 'ground', 'near', 'rays']: far(p) if t == 'far' else ground(p) if t == 'ground' else getattr(low, t)(p)
