"""Paints the places of Evenfield, where nobody has disagreed for a year: python3 art/scene_even.py [place] [layer]

evenplot      the garden that belongs to two people: two gates, and somebody has mown a strip     evenplot_wild   where nobody has
evenstreet    the street with the hedge in its middle. Whatever stands on one side stands on the other one as well
evenback      the same street behind the houses
evenhall      the parliament with its hundred seats. evenhall_votes_far is the same with all hands up
evenrail      the parliament from the balcony, evenrail_votes_far as above
evenbed       in front of the second gate: the bed between both houses, late in the day"""
import sys
import numpy as np
import scene_house as house, scene_low as low
from clock import drum
from evenfield import EVEN, clipped, flower
from guffaw import facing, ring
from hopper import KINDS
from picnic import R
from raster import Canvas, bezier, hexc, lerp, rot, slab
from scene import C, W, blur, clamp, noise, over, ramp
from scene_low import H, XX, YY, finish, glow, sky, soft

HOP = KINDS['hopper']['mats']
low.SEA = low.SEA | EVEN | {'slate': (R('30385c', '505c84', '7c8cac', 'b0c0d0', 'e4f0f0'), .2, .04), 'wall': (R('8c7c88', 'c0aca0', 'e8d8bc', 'fcf4dc', 'ffffff'), .1, .04), 'hop': HOP['body'], 'hopleg': HOP['leg'], 'hopeye': HOP['eye'], 'plum': (R('2c1c44', '4c3470', '7c5ca4', 'b494d0', 'e8d8f8'), .1, .04), 'lampy': (R('e8a858', 'f8c878', 'ffe4a0', 'fffce0'), 'glow'), 'iron2': (R('1c2438', '34405c', '586884', '90a4b4', 'd4e4e8'), .6, .03)}
low.SCRIPT = 'scene_even.py'
BASE_Y = 228


# ---------------------------------------------------------------- what is far away

def box(img, x0, y0, x1, y1, col, k=1.):
    m = (XX >= x0) & (XX < x1) & (YY >= y0) & (YY < y1); img[m] = img[m] * (1 - k) + C(col) * k


def cottage(img, x, y, s, door, haze=0., hc='dce4e8'):
    """One house, as all of them are here: a door exactly in the middle, and a window on each side of it."""
    c = lambda q: C(q) * (1 - haze) + C(hc) * haze; b = lambda x0, y0, x1, y1, q: box(img, x + x0 * s, y + y0 * s, x + x1 * s, y + y1 * s, '%02x%02x%02x' % tuple(int(v * 255) for v in clamp(c(q))))
    b(-30, -34, 30, 0, 'f4ead0'); b(-30, -34, -26, 0, 'fffaf0'); b(24, -34, 30, 0, 'd4c4b4'); b(-30, -4, 30, 0, 'a8a0b0')
    t = (YY - (y - 62 * s)) / (29 * s); m = (t > 0) & (t < 1) & (np.abs(XX - x) < (12 + 24 * t) * s); row = np.floor(t * 6); img[m] = (c('7c8cac') * (.88 + .16 * ((np.floor((XX - x) / (5 * s) + .5 * (row % 2)) % 2)))[..., None] * np.where(XX < x, 1.08, .92)[..., None])[m]; m &= (t * 6 % 1 < .16); img[m] = c('58688c')
    b(-36.4, -34, 36.4, -31.6, 'fcf4dc'); b(-13, -64, 13, -61, '58688c')
    for d in (-1, 1): b(d * 8 - 3, -73, d * 8 + 3, -62, 'c4b0a4'); b(d * 8 - 4, -74, d * 8 + 4, -71.6, 'f4ead0')                                       # two chimneys
    b(-7, -24, 7, 0, 'fcf4dc'); b(-5.4, -22.4, 5.4, 0, door); b(-.5, -22.4, .5, 0, '3c4460'); b(1.8, -11, 3, -9.6, 'fcdc6c')
    for d in (-1, 1): b(d * 18 - 7, -26, d * 18 + 7, -10, 'fcf4dc'); b(d * 18 - 5.4, -24.4, d * 18 + 5.4, -11.6, 'ffe4a0'); b(d * 18 - .5, -24.4, d * 18 + .5, -11.6, 'fcf4dc'); b(d * 18 - 5.4, -24.4, d * 18 - 3, -11.6, 'c8b4dc'); b(d * 18 + 3, -24.4, d * 18 + 5.4, -11.6, 'c8b4dc'); b(d * 18 - 8, -10, d * 18 + 8, -7.4, '50a868')


def evenhills(img, base, amp, wide, col, lite, seed, speck=True):
    """Hills like waves in a book: every one as high as its neighbor."""
    top = base - amp * np.abs(np.cos((XX - 360) / wide * np.pi)) ** .8; m = YY > top; v = clamp(1 - (YY - top) / (amp * 1.6)); n = noise(H, W, 7, 3, seed); img[m] = ((C(col) + (C(lite) - C(col)) * (v * .9)[..., None]) * (.94 + .14 * n)[..., None])[m]
    if speck: k = m & ((XX + 6 * np.sin(YY / 9)) % 17 < 1.2) & (YY - top > 3); img[k] = img[k] * .93


def trees(img, y, step, r, col, lite, phase=0.):
    """A row of round trees that have been cut to the same size."""
    for x in np.arange(phase, W + 30, step): x = 360 + (x - 360); d = np.hypot(XX - x, YY - y + r); m = d < r; img[m] = C(col); m = np.hypot(XX - x + r * .3, YY - y + r * 1.3) < r * .62; img[m & (d < r)] = C(lite); box(img, x - 1, y - 1, x + 1, y + r * .8, '7c5c50')


def far_evenplot(name='evenplot'):
    img = sky((0, '94b8dc'), (.35, 'bcd4e4'), (.62, 'f0e4d4'), (.8, 'fcf0d0'), (1, 'e4dcc4')); r = np.random.default_rng(3)
    for i, (x, y, s) in enumerate(((120, 60, 1.), (600, 60, 1.), (360, 38, .8))):                                                                  # even the clouds are in good order
        for d, h in ((-26, 9), (-10, 15), (8, 17), (24, 11)): m = (np.hypot((XX - x - d * s) / (18 * s), (YY - y) / (h * s)) < 1) & (YY < y + 3); img[m] = C('fffaf0') if h > 10 else C('f4ecec')
    evenhills(img, 178, 26, 120, 'a4c4b4', 'd4e4c4', 4); trees(img, 178, 30, 6, '88b0a0', 'b4d4b4'); evenhills(img, 200, 18, 90, '88b498', 'bcd8a8', 5)
    for x, d in ((142, '3c8480'), (578, 'c89c40')): cottage(img, x, 206, 1.2, d, .16)
    evenhills(img, 218, 8, 60, '6ca080', '9cc890', 6); glow(img, 360, 120, 190, 'fff0c0', .16); finish(img, name, .8, .20)


def far_evenplot_wild(): far_evenplot('evenplot_wild')


def hedge(img):
    """Cut with a ruler, and higher than any reason for it. One sees its end, and above it how far it goes on."""
    n = noise(H, W, 3, 2, 9); lump = noise(H, W, 9, 3, 19); x = np.abs(XX - 360) + 5 * (lump - .5) + 3 * (n - .5); t = clamp((YY - 122) / 14); m = (YY > 122) & (YY <= 136) & (x < 8 + 26 * t); img[m] = ((C('6cb488') + (C('b4d8c0') - C('6cb488')) * (1 - t)[..., None]) * (.9 + .2 * n)[..., None])[m]
    m = (YY > 136) & (x < 34); v = (YY - 136) / 92; img[m] = ((C('58a080') + (C('347c64') - C('58a080')) * v[..., None]) * np.where(XX < 330, 1.14, 1.)[..., None] * (.66 + .30 * n + .42 * np.floor(lump * 7) / 7)[..., None])[m]; m = (np.abs(YY - 137) < 1.4) & (x < 35); img[m] = C('b0dcac'); r = np.random.default_rng(3)
    for i in range(170): a, b = r.uniform(-32, 32), r.uniform(141, 226); q = (np.abs(XX - 360 - a) < 1.6) & (np.abs(YY - b) < .8); img[q] = C(('7cbc90', '2c6c5c')[i % 2])
    for i in range(13): a, b = r.uniform(-28, 28), r.uniform(146, 212); q = np.hypot(XX - 360 - a, YY - b); img[q < 2.6] = C('fcf4f4'); img[q < 1] = C('f0c850')


def far_evenstreet(back=False):
    """Both sides of the street. The right half of the picture is the left one, turned round, down to the last leaf."""
    img = sky((0, '9cc0e0'), (.4, 'cce0e8'), (.75, 'f8ecd4'), (1, 'ecdcc4')); evenhills(img, 190, 20, 120, 'b0ccc0', 'd8e8cc', 4); trees(img, 190, 24, 5, '94bcac', 'c0dcc0')
    for i, (x, y, s, h) in enumerate(((302, 197, .5, .5), (262, 202, .72, .36), (206, 209, 1.02, .2), (120, 219, 1.55, .08))):
        for q, d in ((x, '3c8480'), (720 - x, '3c8480')): cottage(img, q, y, s, d if not back else '7c5ca4', h)
        box(img, 0, y - 2, 330, y + 3, 'dcd0b8', .4)
    img[:, 360:] = img[:, :360][:, ::-1]; hedge(img)
    if back:
        for s in (-1, 1):
            for j in range(9): x = 360 + s * (90 + 24 * j); y = 146 + 9 * np.cos((j - 4) / 2.6); box(img, x - 7, y, x + 7, y + 17, ('fffaf0', 'c8b4dc', 'b4e4d0')[j % 3], .85)
            m = (np.abs(YY - 146 - 9 * np.cos((np.abs(XX - 360) - 186) / 62)) < .8) & (np.abs(XX - 360 - s * 186) < 112); img[m] = C('6c7088')
    glow(img, 360, 110, 150, 'fff4c8', .2); finish(img, 'evenback' if back else 'evenstreet', .8, .22)


def far_evenback(): far_evenstreet(True)


def far_evenhall(name='evenhall', up=False, rail=False):
    """A hundred seats in half circles around one lectern, and on every seat somebody who agrees."""
    n = noise(H, W, 50, 3, 7)[..., None]; img = (C('5c4c84') * (.86 + .24 * n)) * np.interp(YY, [0, 200], [.8, 1.1])[..., None]; r = np.random.default_rng(5)
    for x in range(-20, 760, 74):                                                                                                                  # tall windows with round tops, and between them curtains
        d = np.where(YY < 52, np.hypot(XX - x - 37, YY - 52), np.abs(XX - x - 37)); m = (d < 21) & (YY < 100); img[m] = C('fcecc8'); m = (d < 17) & (YY < 97); img[m] = ramp(YY / 100, [(0, 'a4c8e0'), (1, 'fff4d0')])[m]; m = (d < 17) & (YY < 97) & ((np.abs(XX - x - 37) < 1) | (np.abs(YY - 52) < 1) | (np.abs(YY - 76) < 1)); img[m] = C('fcecc8')
        for s in (-1, 1): e = x + 37 + s * 29; m = (np.abs(XX - e) < 8 + 3 * np.cos(YY / 14)) & (YY > 16) & (YY < 104); img[m] = ((C('3c8480') * (.8 + .3 * np.sin(XX[..., None] * 1.3)))[m]); m &= np.abs(YY - 72) < 2; img[m] = C('e4ac30')
    box(img, 0, 8, 720, 16, 'e4ac30'); box(img, 0, 16, 720, 18, '8c5c40'); box(img, 0, 100, 720, 104, 'c8a060')
    m = YY > 104; img[m] = (C('6c4c60') * (.9 + .2 * n))[m]
    for row in range(6):                                                                                                                           # the tiers bend towards the middle
        y0 = 118 + 17 * row; s = .62 + .075 * row; k = int(17 - row); step = 47 * s + 9; bend = lambda x: y0 - 12 + 24 * np.exp(-((x - 360) / 260) ** 2); b = bend(XX); m = (YY > b + 4) & (YY < b + 24); img[m] = C(('7c5460', '8c6068')[row % 2]); m = np.abs(YY - b - 4) < 1.4; img[m] = C('d8a878')
        for i in range(-k // 2, k // 2 + 1):
            x = 360 + (i + .5 * (row % 2)) * step; y = bend(x); c0 = ('b8acd8', 'a8ccc4', 'ecd8a8')[(i * 5 + row * 2) % 3]; q = np.hypot((XX - x) / (13 * s), (YY - y + 3 * s) / (13 * s)); m = (q < 1) & (YY < y + 4); img[m] = C('4c3c6c'); m = (q < .82) & (YY < y + 4); img[m] = C('8470b0')                                # the back of a seat
            hd = np.hypot((XX - x) / (6.4 * s), (YY - y + 6 * s) / (6.8 * s)); m = hd < 1; img[m] = C(c0); m = (hd < 1) & (YY > y - 5 * s) & (np.abs(np.abs(XX - x) - 2.2 * s) < .9); img[m] = C('3c3458')
            if up: X = x + 6.6 * s; Y = y - 24 * s; m = (np.abs(XX - X) < 1.7 * s) & (YY > Y) & (YY < y); img[m] = C(c0) * .9; m = np.hypot((XX - X) / (4.4 * s), (YY - Y) / (4.4 * s)) < 1; img[m] = C('fffaf0'); [box(img, X + d * s - 1.1 * s, Y - 9.4 * s, X + d * s + 1.1 * s, Y - 2 * s, 'fffaf0') for d in (-2.9, 0, 2.9)]
            else: m = (np.hypot((XX - x - 5 * s) / (3.4 * s), (YY - y - 3 * s) / (2.4 * s)) < 1); img[m] = C('fffaf0')
    if rail:
        for x in (150, 570): glow(img, x, 60, 70, 'ffe0a0', .3)
    m = YY >= BASE_Y - 6; img[m] = C('54405c'); glow(img, 360, 60, 210, 'ffe8b8', .18); finish(img, name, .8, .34 if not up else .22)


def far_evenhall_votes(): far_evenhall('evenhall_votes', True)
def far_evenrail(): far_evenhall('evenrail', False, True)
def far_evenrail_votes(): far_evenhall('evenrail_votes', True, True)


def far_evenbed():
    img = sky((0, '7c8cc0'), (.3, 'b0a8cc'), (.55, 'f0c4b0'), (.75, 'fce0ac'), (1, 'e8c8a0')); evenhills(img, 182, 24, 120, '9ca4a8', 'd8c4a4', 4); trees(img, 182, 30, 6, '8898a0', 'b8b49c'); evenhills(img, 204, 16, 90, '7ca094', 'c0c090', 5)
    for x in (96, 624): cottage(img, x, 214, 1.9, '3c8480' if x < 360 else 'c89c40', .06)
    m = np.hypot(XX - 360, YY - 150) < 17; img[m] = C('fff4c8'); glow(img, 360, 150, 130, 'ffd890', .4); evenhills(img, 220, 6, 60, '6c9480', 'a4b884', 6); finish(img, 'evenbed', .8, .20)


# ---------------------------------------------------------------- what stands there

def pickets(n, mat, seed=1, sag=0.):
    """A fence. Each has painted half of it, and both have used the same brush."""
    def paint(c):
        g = np.random.default_rng(seed); w = 8 * n
        for y in (7, 17): c.hull((0, y, -1), slab(w, 1.3, .8), mat); c.tube([(-w, y + 1.2, -.4), (w, y + 1.2, -.4)], [.4], 'bloom')
        for i in range(2 * n): x = -w + 4 + 8 * i; h = 23 + g.uniform(-.8, .8); T = rot('z', g.uniform(-1.6, 1.6) + sag * (i == n)); c.hull((x, h / 2, .8), slab(2.7, h / 2, .9), mat, R=T); c.poly([(x - 2.7, h, 1.4), (x + 2.7, h, 1.4), (x, h + 4, 1.4)], mat, normal=(0, .3, 1)); [c.mark((x + d, y, 2), 'trunk' and hexc('5c4c54'), 2) for d in (0,) for y in (7, 17)]
        [clipped(c, (g.uniform(-w, w), 2, 3), (4, 3 + g.uniform(0, 3), 3), 'box2', i, n=8) for i in range(n)]
    return 16 * n + 10, 34, 12, 8, paint, None


def gate(mat, word=True):
    """One of the two gates: an arch with roses that nobody has cut back, and a sign that says yours."""
    def paint(c):
        for s in (-1, 1): c.hull((17 * s, 26, 0), slab(2.6, 26, 2.6, .6), mat); c.blob((17 * s, 54, 0), 3.4, 'honey')
        L = [(17 * np.cos(a), 48 + 17 * np.sin(a), 0) for a in np.linspace(0, np.pi, 17)]; c.tube(L, [2.4], mat); g = np.random.default_rng(4)
        for i in range(24): a = i / 23 * np.pi; clipped(c, (19 * np.cos(a) + g.normal(0, 1), 49 + 19 * np.sin(a) + g.normal(0, 1), 1), g.uniform(3.4, 5.2), ('box2', 'tea', 'box')[i % 3], i, n=5); i % 3 == 0 and flower(c, np.array([20 * np.cos(a), 50 + 20 * np.sin(a), 5.]), 1.7, 'lilac' if i % 2 else 'bloom')
        for x in range(-12, 13, 6): c.hull((x, 15 - .04 * x * x + 2, 0), slab(2.3, 15 - .04 * x * x, .9), mat)
        for y in (8, 24): c.hull((0, y, 1.4), slab(14, 1.4, .7), mat)
        c.tube([(-13, 8, 2.4), (13, 24, 2.4)], [1.2], mat); c.blob((11, 18, 3), 1.7, 'honey')
        if word: c.hull((0, 35, 2), slab(10, 4.4, .8, .6), 'bloom'); [c.mark((x, y, 3.2), hexc('3c3458'), 3) for x, y in ((-7, 37), (-5, 37), (-6, 36), (-6, 35), (-6, 34), (-3, 36), (-2, 36), (-3, 35), (-2, 34), (-3, 34), (-1, 35), (1, 36), (1, 35), (1, 34), (2, 34), (3, 34), (3, 35), (3, 36), (5, 36), (5, 35), (5, 34), (6, 36), (8, 36), (8, 35), (7, 34))]; [c.tube([(x, 39, 1.6), (x * .9, 45, 1)], [.4], 'steel') for x in (-8, 8)]
    return 54, 78, 16, 8, paint, None


def between():
    """The small one with the long legs. It sits exactly in the middle and belongs to neither."""
    def paint(c):
        c.hull((0, 12, 0), slab(3, 12, 3, .6), 'trunk'); c.hull((0, 25, 0), slab(4.4, 1.2, 4.4, .5), 'trunk'); o = np.array([0, 31., 1]); g = lambda x, y, z=0.: o + np.array([x, y, z]) * 1.3
        c.blob(g(1.4, 0), (4.4, 3.8, 3.6), 'hop'); c.blob(g(-3, 3.4), (3.6, 3.6, 3.4), 'hop'); [c.tube([g(2, 0, 3 * s), g(6.4, 6.4, 4 * s), g(5, -3.4, 4 * s)], [1.5, 1, .8], 'hopleg') for s in (-1, 1)]; [c.tube([g(-4, 6, s), g(-7, 11, 2 * s), g(-12, 12, 3 * s)], [.6], 'hopleg') for s in (-1, 1)]; c.blob(g(-4.6, 4, 2.6), 1.3, 'hopeye'); c.tube([g(-1, -2, 3), g(-3, -3.4, 4)], [.8], 'hopleg')
    return 44, 58, 18, 6, paint, None


def thicket(seed, tall=40, wide=1.):
    """What grows when two people are each too polite to cut it."""
    def paint(c):
        g = np.random.default_rng(seed)
        for i in range(9): h = g.uniform(.3, .8); clipped(c, (g.uniform(-18, 18) * wide, tall * h * .7, g.uniform(-5, 7)), (g.uniform(8, 13), g.uniform(8, 12), 9), ('box', 'box2', 'tea', 'box2')[i % 4], seed + i, n=30, wild=.8)
        for i in range(12): x = g.uniform(-22, 22) * wide; h = tall * g.uniform(.8, 1.25); b = g.uniform(-9, 9); L = [(x, 4, 8), (x + b * .3, h * .6, 8), (x + b, h, 8)]; c.tube(L, [1.1, .6], 'tea'); i % 2 and flower(c, np.array(L[-1]) + (0, 0, 1), g.uniform(1.4, 2.4), ('lilac', 'bloom', 'honey')[i % 3])
    return int(60 * wide) + 16, int(tall * 1.3) + 14, 18, 8, paint, None


def turnips(n, seed):
    """A row of turnips. Every second one has a label of the other neighbor."""
    def paint(c):
        g = np.random.default_rng(seed); c.hull((0, 1.4, 0), slab(9 * n + 4, 1.6, 9, 1), 'soil')
        for i in range(n):
            x = -9 * n + 9 + 18 * i; r = g.uniform(5.6, 7); c.blob((x, 5, 2), (r, r, r), 'bloom'); c.blob((x, 7, 2), (r * 1.02, r * .72, r * 1.02), 'lilac')
            for j in range(5): a = np.radians(90 + 26 * (j - 2)); L = [(x, 11, 2), (x + 6 * np.cos(a), 11 + 8 * np.sin(a), 2), (x + 13 * np.cos(a), 11 + 14 * np.sin(a), 2 + j % 2)]; c.tube(L, [1.1, 2.6, 1.4], ('box2', 'tea')[j % 2])
            c.tube([(x + 6, 1, 9), (x + 6, 9, 9)], [.6], 'trunk'); c.hull((x + 6, 11, 9.6), slab(3.4, 2.4, .5, .3), ('mintp', 'creamp')[i % 2])
    return 18 * n + 18, 40, 16, 8, paint, None


def sunflowers(seed):
    def paint(c):
        g = np.random.default_rng(seed)
        for i in range(4):
            x, h = -15 + 10 * i, g.uniform(44, 62); q = np.array([x + g.uniform(-4, 4), h, 2.]); c.tube([(x, 0, 0), (x + 1, h * .5, 0), q], [1.5, 1.1], 'tea'); [c.poly([(x, h * k, 1), (x + 9 * s, h * k + 6, 2), (x + 11 * s, h * k + 1, 2), (x + 5 * s, h * k - 3, 2)], 'box2') for k, s in ((.3, 1), (.45, -1), (.62, 1))]; F = facing(c)
            c.new(); [c.blob(q + F @ np.array([7 * np.cos(a), 7 * np.sin(a), 0]), (2.6, 2.6, 1.4), 'honey', new=False) for a in np.arange(11) * .571]; c.blob(q + F[:, 2] * 1.6, (5, 5, 2.4), 'trunk', R=F); [c.mark(q + F @ np.array([dx, dy, 4.]), 1.6, 3) for dx, dy in ((-2, 1), (1, 2), (2, -1), (-1, -2), (0, 0))]
    return 66, 80, 14, 8, paint, None


def barrow(mat):
    """A wheelbarrow. Its owner did not want to leave it on the wrong side, so it stands on the line."""
    def paint(c):
        c.hull((-2, 13, 0), slab(14, 6.4, 9, 2.4), mat); c.hull((-2, 19, 0), slab(13, 1, 8), 'soil'); [c.tube([(10, 11, 8 * s), (26, 17, 8 * s)], [1.4], 'trunk') for s in (-1, 1)]; [c.tube([(8, 9, 7 * s), (10, 0, 7 * s)], [1.3], 'steel') for s in (-1, 1)]; ring(c, np.array([-17, 7., 0]), (1, 0, 0), (0, 1, 0), 6, 1.6, 'iron2', 21); c.blob((-17, 7, 0), 1.8, 'steel'); [c.tube([(-17, 7, s * 2), (-8, 10, s * 6)], [1.1], 'steel') for s in (-1, 1)]
        for i, x in enumerate((-9, -2, 5)): c.blob((x, 22, 2), 4.6, 'bloom'); c.blob((x, 24, 2), (4.7, 3, 4.7), 'lilac'); [c.tube([(x, 26, 2), (x + d, 33, 2)], [1, 1.7], 'box2') for d in (-4, 0, 4)]
    return 62, 46, 24, 6, paint, None


def doorstep(seed, back=False):
    """A door with everything that belongs to it. The one on the other side of the hedge is the same one."""
    def paint(c):
        c.hull((0, 40, -8), slab(27, 40, 3, .6), 'wall'); c.hull((0, 78, -7), slab(30, 3, 7, .6), 'slate'); [c.hull((0, 82 + 3 * i, -8 - i), slab(29 - i, 1.7, 6, .4), 'slate') for i in range(4)]; c.hull((0, 2, 2), slab(15, 2, 8, .6), 'iron2' if back else 'stone')
        c.hull((0, 31, -4.6), slab(13, 27, 1, .6), 'creamp'); c.hull((0, 30, -3.6), slab(11, 25, 1, .4), 'mintp' if not back else 'plum'); [c.hull((x, y, -2.4), slab(3.6, h, .6, .3), 'mint' if not back else 'lilac') for x in (-5, 5) for y, h in ((17, 8), (40, 9))]; c.blob((8, 29, -1.6), 1.5, 'honey')
        if not back:
            c.hull((0, 56, 0), slab(17, 1.4, 6), 'slate'); c.hull((0, 58.6, -1), slab(15, 1.4, 5), 'slate'); c.hull((0, 5, 7), slab(9, .7, 4), 'honey'); [c.tube([(17 * s, 50, -3), (17 * s, 53, 2)], [.8], 'iron2') for s in (-1, 1)]; [c.blob((17 * s, 47, 2), (2.6, 3.4, 2.6), 'lampy') for s in (-1, 1)]; c.hull((14.6, 32, -4), slab(1.6, 2.4, .8), 'honey')
        for s in (-1, 1): c.hull((21 * s, 6, 3), drum(6, 4.6, 14, 6), 'creamp'); clipped(c, (21 * s, 18, 3), 8, 'box2', 3, n=26); clipped(c, (21 * s, 30, 3), 5.4, 'box2', 4, n=14); clipped(c, (21 * s, 38, 3), 3.4, 'tea2', 5, n=8)
        if back: c.hull((-2, 11, 8), drum(8, 6, 14, 6.6), 'steel'); c.hull((-2, 20, 8), drum(1, 7.6, 16), 'steel'); c.blob((-2, 22, 8), 1.4, 'steel'); c.tube([(9, 4, 8), (13, 42, 0)], [.9], 'trunk'); c.hull((9.4, 5, 8), slab(4, 3, 2.4, .8), 'honey')
    return 76, 102, 20, 8, paint, (90, 70, 30) if not back else None


def letterbox_():
    """Whoever gets a letter here gets it twice."""
    def paint(c): c.tube([(0, 0, 0), (0, 22, 0)], [1.8], 'trunk'); c.hull((0, 28, 0), slab(8, 6, 6, 2), 'mintp'); c.tube([(-5, 30, 6.4), (5, 30, 6.4)], [.9], 'berry'); c.hull((0, 25, 6.4), slab(4, 1.6, .4), 'honey'); c.hull((5, 35, 0), slab(.6, 4, .6), 'honey'); c.hull((-1, 33.4, 5), slab(4.6, 2.6, .4), 'bloom', R=rot('z', 8)); clipped(c, (0, 3, 3), (6, 4, 5), 'tea', 6, n=9)
    return 28, 48, 12, 6, paint, None


def lantern():
    def paint(c): c.hull((0, 2, 0), drum(2, 4.6, 12, 3), 'iron2'); c.tube([(0, 2, 0), (0, 54, 0)], [1.7, 1.2], 'iron2'); c.hull((0, 55, 0), drum(1, 4, 12), 'iron2'); c.blob((0, 61, 0), (4.4, 5.4, 4.4), 'lampy'); c.hull((0, 67, 0), drum(1.6, 5.6, 12, 1), 'iron2'); c.blob((0, 70, 0), 1.3, 'honey'); [c.tube([(0, 46, 0), (8 * s, 48, 0)], [.8], 'iron2') for s in (-1, 1)]; [(c.hull((8 * s, 42, 0), drum(2, 4, 12, 4.6), 'trunk'), clipped(c, (8 * s, 45, 0), (5, 3, 4), 'box2', 8, n=8), flower(c, np.array([8. * s, 47, 4]), 1.6, 'lilac')) for s in (-1, 1)]
    return 36, 80, 18, 6, paint, (130, 100, 50)


def linen(seed):
    """Washing. The neighbor has hung up the same shirts in the same order, by accident."""
    def paint(c):
        for s in (-1, 1): c.tube([(30 * s, 0, 0), (30 * s, 50, 0)], [1.4], 'trunk'); c.tube([(30 * s - 5, 48, 0), (30 * s + 5, 48, 0)], [1.1], 'trunk')
        L = bezier([(-30, 48, 0), (0, 41, 0), (30, 48, 0)], 13); c.tube(L, [.5], 'bloom')
        for i, (x, m, w, h) in enumerate(((-20, 'bloom', 6, 9), (-6, 'lilac', 5, 10), (7, 'mintp', 6, 8), (20, 'honey', 4, 10))): y = 46 - 3.2 * (1 - (x / 30) ** 2); c.hull((x, y - h, 0), slab(w, h, .7, .3), m, R=rot('y', 8)); [c.hull((x + d * w * 1.1, y - 4, 0), slab(3.4, 2.4, .7), m, R=rot('z', -28 * d)) for d in (-1, 1)] if i % 2 == 0 else None; [c.tube([(x + d * w * .7, y + 1.4, 1), (x + d * w * .7, y - 1.6, 1)], [.6], 'trunk') for d in (-1, 1)]
    return 80, 60, 14, 6, paint, None


def column():
    """A column of the hall, with a curtain tied around it."""
    def paint(c):
        c.hull((0, 4, 0), slab(12, 4, 11, 1), 'stone'); c.hull((0, 72, 0), drum(66, 8, 20, 7.2), 'wall'); [c.hull((0, y, 0), drum(1.6, 9.6, 20), 'honey') for y in (9, 134)]; [c.tube([(7.4 * np.sin(a), 12, 7.4 * np.cos(a)), (6.8 * np.sin(a), 132, 6.8 * np.cos(a))], [.6], 'bloom') for a in np.arange(-1.2, 1.3, .4)]
        for i in range(6): x = -13 + 2.4 * i; c.tube([(x - 6, 136, 6), (x + 3, 70, 9), (x + 4 + .5 * i, 62, 10), (x - 5 + i, 12, 9)], [3, 2.6, 2, 3.4], ('mintp', 'mint')[i % 2])
        c.tube([(-14, 66, 12), (-4, 63, 13), (7, 66, 8)], [1.7], 'honey'); [c.tube([(-6 + 3 * s, 62, 13), (-6 + 4 * s, 52, 14)], [1.1, 1.8], 'honey') for s in (0, 1)]
    return 58, 150, 18, 8, paint, None


def urn():
    """The ballot box. It is full, and all of it is yes."""
    def paint(c):
        c.hull((0, 9, 0), slab(9, 9, 8, .8), 'trunk'); c.hull((0, 19, 0), slab(11, 1.4, 10, .5), 'honey'); c.hull((0, 30, 0), slab(8.6, 9.6, 7.6, .8), 'mintp'); c.hull((0, 40, 0), slab(9.6, 1.4, 8.6, .4), 'honey'); c.tube([(-4, 41.6, 1), (4, 41.6, 1)], [.8], 'berry'); c.hull((1, 45, 1), slab(4, 4.4, .4), 'bloom', R=rot('z', 10)); c.hull((0, 30, 7.8), slab(4.4, 4.4, .4), 'creamp')
        for a, b in (((-2.4, 30), (-.6, 28)), ((-.6, 28), (2.6, 32.6))): c.tube([(*a, 8.8), (*b, 8.8)], [.8], 'mint')
        g = np.random.default_rng(3); [c.hull((g.uniform(-14, 14), .8 + .3 * i, g.uniform(8, 14)), slab(3.6, .4, 2.6), 'bloom', R=rot('y', g.uniform(-50, 50))) for i in range(7)]
    return 40, 60, 16, 8, paint, None


def ropes(n=3):
    def paint(c):
        for i in range(n): x = (i - (n - 1) / 2) * 24; c.hull((x, 1.4, 0), drum(1.4, 5, 14, 3.6), 'honey'); c.tube([(x, 2, 0), (x, 25, 0)], [1.3], 'honey'); c.blob((x, 27, 0), 2.4, 'honey'); i < n - 1 and c.tube(bezier([(x, 23, 0), (x + 12, 13, 1), (x + 24, 23, 0)], 11), [1.9], 'plum')
    return 24 * n + 10, 38, 12, 6, paint, None


def rail():
    """The balustrade of the balcony, seen from inside."""
    def paint(c):
        c.hull((0, 3, 0), slab(44, 3, 5, .6), 'stone'); c.hull((0, 35, 0), slab(45, 2.6, 6, 1), 'wall'); [(c.hull((x, 12, 0), drum(6, 2, 12, 4), 'wall'), c.hull((x, 25, 0), drum(8, 4, 12, 2), 'wall'), c.hull((x, 18.6, 0), drum(1, 4.6, 12), 'honey')) for x in range(-36, 37, 12)]; c.hull((0, 25, 6), slab(16, 12, .5), 'mintp'); c.tube([(-16, 13, 6.6), (0, 11, 6.8), (16, 13, 6.6)], [1.4], 'honey'); ring(c, np.array([0, 26., 7]), (1, 0, 0), (0, 1, 0), 6, .9, 'honey', 21); [c.tube([(-6 * s, 26, 7.2), (-1 * s, 26, 7.4)], [1.5], 'creamp') for s in (-1, 1)]
    return 100, 50, 14, 6, paint, None


def seats(n, seed):
    """The first row, empty: whoever sat here is fighting now."""
    def paint(c):
        for i in range(n): x = (i - (n - 1) / 2) * 25; c.hull((x, 9, 0), slab(9, 3, 9, 1.4), 'plum'); c.hull((x, 24, -8), slab(9.4, 13, 2.4, 3), 'plum'); c.hull((x, 24, -5.8), slab(7, 10.6, 1.2, 2.4), 'lilac'); [c.hull((x + 10.6 * s, 14, 0), slab(1.6, 8, 8, .8), 'trunk') for s in (-1, 1)]; [c.tube([(x + 8 * s, 6, 7), (x + 8 * s, 0, 7)], [1.2], 'trunk') for s in (-1, 1)]; [c.blob((x + dx, dy, -4.4), .9, 'honey') for dx in (-3, 3) for dy in (20, 28)]
        c.hull((-6, 13, 2), slab(4, .5, 3), 'bloom', R=rot('y', 20))
    return 25 * n + 14, 50, 18, 8, paint, None


def dug(seed, side=1):
    """The bed. Half of it is dug over, up to exactly the middle."""
    def paint(c):
        g = np.random.default_rng(seed); c.hull((0, 2, 0), slab(40, 2.4, 12, 1), 'soil'); [c.tube([(-38, 4.4, z), (38, 4.4, z)], [2], 'soil') for z in (-8, -2, 4, 10)]; [clipped(c, (x, 9, z), (4, 4.4, 4), 'box2', i, n=7, wild=.5) for i, (x, z) in enumerate(((-30, 4), (-18, -2), (-6, 6), (7, -1), (20, 5), (32, 0)))]
        for x in (-41, 41): c.tube([(x, 0, 11), (x, 14, 11)], [1], 'trunk')
        c.tube([(-41, 11, 11), (0, 9.6, 12), (41, 11, 11)], [.5], 'bloom'); c.tube([(27, 3, 12), (33, 40, 6)], [1.3], 'trunk'); c.tube([(30.6, 40, 6), (35.6, 40.6, 6)], [1.4], 'trunk'); c.hull((26.4, 4, 12), slab(4, 5, .8, 1), 'steel', R=rot('z', -9))
    return 100, 54, 18, 8, paint, None


def even(*L): return [q for fn, x, k, *a in L for q in ((fn, x, k, *a), (fn, 720 - x, k, *a))]                                    # the same thing on both sides


GARDEN = [(pickets, 208, .34, 7, 'mintp', 2), (pickets, 512, .34, 7, 'creamp', 2), (pickets, 60, .34, 5, 'mintp', 3), (pickets, 660, .34, 5, 'creamp', 3), (gate, 299, .36, 'mintp'), (gate, 421, .36, 'creamp'), (between, 360, .36)]
low.PLACES |= {
    'evenplot': ('e8ecd8', 'dce4e0', '34504c', 'c0ccc4', GARDEN + even((sunflowers, 78, .5, 2), (thicket, 140, .42, 3, 34), (thicket, 30, .94, 5, 42)) + [(turnips, 360, .24, 4, 2), (barrow, 640, .72, 'mintp'), (turnips, 92, .74, 3, 6)]),
    'evenplot_wild': ('dce4d0', 'd4e0dc', '2c4844', 'b4c4bc', GARDEN + even((sunflowers, 104, .5, 2), (thicket, 160, .42, 3, 46, 1.2), (thicket, 226, .39, 13, 30), (thicket, 40, .94, 5, 62, 1.2), (sunflowers, 14, .8, 7)) + [(thicket, 360, .28, 9, 40, 1.2), (barrow, 610, .62, 'mintp'), (turnips, 108, .72, 3, 6)]),
    'evenstreet': ('f0ecdc', 'e0e8e8', '3c5054', 'c8d0cc', even((doorstep, 64, .56, 1), (doorstep, 158, .36, 1), (letterbox_, 116, .60), (lantern, 262, .40), (lantern, 20, .92))),
    'evenback': ('e4e4e0', 'd8e0e8', '384860', 'c0c8d0', even((doorstep, 60, .56, 1, True), (doorstep, 168, .36, 1, True), (linen, 122, .60, 1), (thicket, 18, .94, 5, 30))),
    'evenhall': ('d8c4d0', 'a894b8', '2c2044', 'b0a0c0', even((column, 26, .90), (column, 128, .46), (seats, 214, .40, 2, 1), (ropes, 86, .70, 2)) + [(urn, 360, .40)]),
    'evenrail': ('d0bcd0', 'a08cb4', '281c40', 'a898bc', even((column, 20, .92), (rail, 100, .40), (rail, 200, .40), (rail, 300, .40), (seats, 70, .72, 2, 1))),
    'evenbed': ('f4dcc0', 'e0c8c4', '3c4058', 'd0b8b0', even((pickets, 120, .36, 7, 'mintp', 2), (sunflowers, 60, .52, 2), (thicket, 24, .94, 5, 40), (lantern, 218, .42)) + [(dug, 360, .40, 2)]),
}
for i, (fn, x, k, *a) in enumerate(low.PLACES['evenbed'][4]):
    if fn is pickets and x > 360: low.PLACES['evenbed'][4][i] = (fn, x, k, 7, 'creamp', 2)


# ---------------------------------------------------------------- floors

def grass(g, cs, path=None, mown=None, blooms=120):
    pick, u, v = g['pick'], g['u'], g['v']; blade = noise(g['h'], g['w'] * 3, 3, 2, 91)[:, ::3]; val = .12 + .42 * blade + .22 * g['fine'] + .24 * g['pool'] + .3 * (g['big'] - .5)
    if mown: s = np.abs(v - 152) < mown; val = np.where(s, .42 + .22 * (np.floor((u + 600) / 34) % 2) + .16 * blade + .16 * g['pool'], val)
    img = pick(val, *cs); r = np.random.default_rng(6)
    for i in range(blooms):
        x, y = r.uniform(-240, 240), 26 + 230 * r.random() ** 1.5; q = np.hypot(u - x, (v - y) * .7) < 1.5
        if not mown or abs(y - 152) > mown: img[q] = C(('f4e08c', 'f8f4ec', 'c8b4dc')[i % 3])
    return img


GREEN = ('346858', '4c8868', '6ca474', '90bc7c', 'b4d490', 'd8e8ac')


def middle(g, img, col='fcf4dc'):
    """The line in the exact middle. Both sides end at it, and nobody steps on it."""
    m = (np.abs(g['u']) < 1.1) & (np.floor(g['v'] / 5) % 3 < 2); img[m] = img[m] * .45 + C(col) * .55; return img


def floor_plot(g): return middle(g, grass(g, GREEN, mown=42))
def floor_wild(g):
    img = grass(g, GREEN, blooms=260); u, v = g['u'], g['v']; r = np.random.default_rng(3)
    for i in range(60): x, y = r.uniform(-250, 250), 128 + 170 * r.random(); d = np.hypot(u - x, (v - y) * .8) / r.uniform(4, 9); m = d < 1; img[m] = g['pick'](.3 + .6 * (1 - d) * g['fine'] + .2, '2c5c50', '40785c', '5c9868', '84b474')[m]
    return middle(g, img)


def floor_street(g, back=False):
    """Two pavements and two gutters, one the mirror of the other."""
    pick, u, v = g['pick'], np.abs(g['u']), g['v']; row = np.floor(v / 13); a = u / 21 + .5 * (row % 2); col = np.floor(a); t = np.random.default_rng(4).random((200, 60))[row.astype(int) % 200, col.astype(int) % 60]; e = np.minimum(np.minimum(a - col, 1 - a + col) * 21, np.minimum(v / 13 - row, 1 - v / 13 + row) * 13); img = pick(.26 + .30 * t + .22 * (g['fine'] - .5) + .26 * g['pool'], *(('8c8494', 'a89ca0', 'c4b4ac', 'dccab8', 'f0e0c8') if not back else ('7c7c90', '9494a4', 'acacb4', 'c4c4c4', 'dcdcd4'))); img[e < .9] = C('78707c')
    m = u < 34; img[m] = grass(g, GREEN, blooms=0)[m]; m = np.abs(u - 36) < 2.4; img[m] = C('f4e8d0'); m = np.abs(u - 39.4) < 1; img[m] = C('6c6474'); return middle(g, img)


def floor_hall(g, up=False):
    pick, u, v = g['pick'], g['u'], g['v']; row, col = np.floor(v / 26), np.floor(u / 26 + 200.5); q = (row + col) % 2; img = pick(np.where(q > 0, .60, .24) + .16 * (g['fine'] - .5) + .24 * g['pool'], '4c3c60', '685480', '8c78a0', 'b4a0bc', 'd8c8d4'); a = u / 26 + 200.5; m = (np.minimum(a - col, 1 - a + col) * 26 < .8) | (np.minimum(v / 26 - row, 1 - v / 26 + row) * 26 < .8); img[m] = C('443458')
    k = np.abs(v - 152) < 46 if not up else np.abs(v - 152) < 34; w = pick(.42 + .24 * (g['fine'] - .5) + .26 * g['pool'], '28605c', '34786c', '4c9484', '6cb09c'); img[k] = w[k]; e = np.abs(np.abs(v - 152) - (40 if not up else 28)) < 1.8; img[e] = C('e4b850')
    k &= (np.abs((u + 400) % 44 - 22) / 7 + np.abs(v - 152) / 9) < 1; img[k] = C('9cd0b8'); return middle(g, img, 'e4ccf0')


def floor_bed(g):
    img = grass(g, ('4c6c64', '68886c', '8ca474', 'b0bc7c', 'd4d08c', 'f0e4a8'), blooms=60); u, v = g['u'], g['v']; k = np.abs(v - 160) < 52; e = np.floor((v - 108) / 8.6); w = g['pick'](.24 + .34 * np.abs(np.sin((v - 108) / 8.6 * np.pi)) + .26 * g['fine'] + .22 * g['pool'], '3c2838', '5c4044', '7c5c50', 'a07c60', 'c8a074'); wob = 4 * np.sin(u / 23) + 3 * np.sin(u / 9); k = np.abs(v - 160 + wob * .5) < 52; img[k] = w[k]; return middle(g, img)


low.FLOORS |= dict(evenplot=floor_plot, evenplot_wild=floor_wild, evenstreet=floor_street, evenback=lambda g: floor_street(g, True), evenhall=floor_hall, evenrail=lambda g: floor_hall(g, True), evenbed=floor_bed)


def front_room(s, r, a, b):                                                                                                                  # the backs of the seats behind the camera
    for x, w, h in ((30, 74, 70), (690, 74, 70)): m = (np.abs(s.xx - x) < w) & (s.yy > 200 - h + 26 * (np.abs(s.xx - x) / w) ** 4); s.put(m, ramp(clamp((s.yy - 200 + h) / h), [(0, b), (1, a)]))


low.FRONTS |= {p: house.front_garden for p in ('evenplot', 'evenplot_wild', 'evenstreet', 'evenback', 'evenbed')} | dict(evenhall=front_room, evenrail=front_room)
low.NEAR |= dict(evenplot=('2c5c4c', '6ca070'), evenplot_wild=('24504c', '5c9470'), evenstreet=('2c5c54', '6c9c80'), evenback=('2c5058', '60907c'), evenhall=('2c2048', '5c4880'), evenrail=('281c44', '54427c'), evenbed=('38485c', '7c8468'))
low.RAYS |= dict(evenplot=('fff8d8', 90, -30, 50, 11), evenplot_wild=('f8ffe0', 90, -30, 50, 11), evenstreet=('fff8dc', 90, -40, 50, 11), evenback=('f4f4ff', 90, -40, 50, 11), evenhall=('ffe8c0', 90, -30, 40, 13), evenrail=('ffe8c0', 90, -30, 40, 13), evenbed=('ffdca0', 90, 10, 20, 18))
SHADE = dict(evenplot='6c9474', evenplot_wild='5c8870', evenstreet='9c9094', evenback='8c8c98', evenhall='5c4c74', evenrail='54446c', evenbed='8c7c70')
ALL = tuple(SHADE)


def ground(place): keep = low.PLACES[place]; low.PLACES[place] = (*keep[:2], SHADE[place], *keep[3:]); low.ground(place); low.PLACES[place] = keep


if __name__ == '__main__':
    a = sys.argv[1:]
    for p in [x for x in a if x in ALL] or ALL:
        for t in [x for x in a if x not in ALL] or ['far', 'mid', 'ground', 'near', 'rays']:
            if t == 'far': globals()['far_' + p](); f'far_{p}_votes' in globals() and globals()[f'far_{p}_votes']()
            elif t == 'ground': ground(p)
            else: getattr(low, t)(p)
