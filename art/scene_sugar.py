"""Paints Sugarloaf, the nicest town there is, or so everybody says: python3 art/scene_sugar.py [place] [layer]

avenue     Compliment Avenue on its flower side: every house as pretty as the next one, and all of them the same
shouting   the same street on the side where they clap: open windows, banners and horns
shelves    the back kitchen with all the prizes the cake has won
ovens      the back kitchen where it is baked
baking     the market with everybody on it, and everybody has a fork"""
import sys
import numpy as np
import scene_even as even, scene_house as house, scene_low as low, scene_pass
from clock import drum
from raster import bezier, hexc, lerp, rot, slab
from scene import C, W, blur, clamp, noise, ramp
from scene_even import box
from scene_low import H, XX, YY, finish, glow, sky
from sugarloaf import SUGAR, bow

low.SCRIPT = 'scene_sugar.py'
low.SEA = SUGAR | low.SEA
Y0 = 226                                                        # where the houses stand


# ---------------------------------------------------------------- what is far away

WALLS = ('f8ecd0', 'd8ecdc', 'e4dcf0')


def tri(img, x, y, w, h, col, lite=None):
    """A gable: its point is at x, y - h."""
    m = (YY < y) & (YY > y - h) & (np.abs(XX - x) < w * (YY - y + h) / h); img[m] = C(col)
    if lite: m &= (np.abs(XX - x) > w * (YY - y + h) / h - 4); img[m] = C(lite)


def home(img, x, w=88, top=104, wall='f8ecd0', roof='7c90b8', lean=0., open_=False, seed=0, trim='ffffff', kind=0):
    """A house in which nothing is out of place. lean: how far it is from that, once the town may be itself. open_: whether they look out."""
    q = XX - lean * (Y0 - YY); X = lambda a, b, y, z: (q > a) & (q < b) & (YY > y) & (YY < z); s = (.95 + .06 * noise(H, W, 6, 2, 3 + seed))[..., None]; m = X(x - w / 2, x + w / 2, top, Y0); img[m] = (C(wall) * s)[m]; m = X(x + w / 2 - 9, x + w / 2, top, Y0); img[m] = img[m] * .88
    y = top; g = 46; k = w / 2 + 7
    m = (YY < y + 4) & (YY > y - g) & (np.abs(q - x) < k * (YY - y + g) / (g + 4)); img[m] = (C(roof) * (.94 + .12 * (np.floor(YY / 6) % 2))[..., None])[m]; e = m & (np.abs(q - x) > k * (YY - y + g) / (g + 4) - 5); img[e] = C(trim)
    m = np.hypot(q - x, YY - y + 14) < 9; img[m] = C(trim); m = np.hypot(q - x, YY - y + 14) < 6; img[m] = C('8cb8d4'); m = X(x + w * .24, x + w * .24 + 9, y - 44, y - 16) & ~((np.abs(q - x) < k * (YY - y + g) / (g + 4))); img[m] = C('c8a890')
    for i, dx in enumerate((-.24, .24)):                                                                      # two windows, and below each of them the same flowers
        a = x + dx * w; m = X(a - 11, a + 11, y + 14, y + 46); img[m] = C(trim); m = X(a - 8.6, a + 8.6, y + 16.5, y + 43.5); img[m] = C('ffe8b0') if open_ else C('9cc4dc')
        if open_: scene_pass.crowd(img, [(a, y + 52, .86)], seed * 7 + i); [img.__setitem__(X(a + d * 15 - 5, a + d * 15 + 5, y + 15, y + 45), C('74a89c')) for d in (-1, 1)]
        else: m = X(a - 8.6, a + 8.6, y + 16.5, y + 43.5) & ((np.abs(q - a) < 1.2) | (np.abs(YY - y - 29) < 1.2)); img[m] = C(trim)
        m = X(a - 13, a + 13, y + 45, y + 52); img[m] = C('a87c58'); [img.__setitem__(np.hypot(q - a - d, YY - y - 44) < 4.2, C(('f8d868', 'c8a8ec', 'ffffff')[(j + i * (lean != 0)) % 3])) for j, d in enumerate((-10, -5, 0, 5, 10))]
    m = X(x - 11, x + 11, Y0 - 42, Y0); img[m] = C(trim); m = X(x - 8.4, x + 8.4, Y0 - 39.5, Y0); img[m] = C('6c5498'); img[np.hypot(q - x - 5, YY - Y0 + 20) < 1.7] = C('fce08c'); m = (np.abs(np.hypot(q - x, YY - Y0 + 28) - 5) < 1.9); img[m] = C('8cc49c')                    # a wreath on every door


def garland(img, x0, x1, y, sag=22, seed=0, cols=('f8d868', 'a8d8cc', 'ffffff', 'c4a8ec')):
    """Flags on a string, all the same distance apart."""
    n = int((x1 - x0) / 15); t = (XX - x0) / (x1 - x0); c = y + sag * 4 * t * (1 - t); on = (t > 0) & (t < 1); img[on & (np.abs(YY - c) < 1.2)] = C('8c7898')
    for i in range(n): a = (i + .5) / n; X = x0 + a * (x1 - x0); Y = y + sag * 4 * a * (1 - a); m = (YY > Y) & (YY < Y + 13) & (np.abs(XX - X) < 5.4 * (1 - (YY - Y) / 13)); img[m] = C(cols[(i + seed) % len(cols)])


def loaf(img, x, k=1.):
    """The hill behind the town, as white and as steep as a loaf of sugar."""
    d = np.abs(XX - x) / k; top = 34 + 172 * (1 - np.exp(-(d / 74) ** 2)); m = (YY > 214 - (214 - top) * k) & (YY < 226); u = (XX - x) / (90 * k); img[m] = (C('fcf8fc') * (1 - .16 * clamp(u + .2))[..., None] + .02 * noise(H, W, 30, 3, 4)[..., None])[m]; e = m & (YY > 176); img[e] = (C('fcf8fc') * .55 + C('c8dcc8') * .45 * np.ones(3))[None]


def street(img, open_=False, lean=0., mixed=False):
    r = np.random.default_rng(4)
    for i in range(9): x = -4 + 92 * i; home(img, x, 88 if not mixed else 78 + 9 * (i % 3), 116 if not mixed else 104 + 12 * ((i * 2) % 3), WALLS[i % 3], '8898c0' if not mixed else ('8898c0', 'c8946c', '74a89c')[i % 3], lean=lean * (-1) ** i * (.6 + .5 * (i % 3)), open_=open_ if not mixed else i % 2, seed=i)
    m = YY >= Y0; img[m] = C('e4d8c4'); m = np.abs(YY - Y0) < 2; img[m] = C('b8a498')


def town_sky(img=None): return sky((0, '94c4e8'), (.4, 'c8e4f0'), (.7, 'fcf4e0'), (1, 'f4e4cc'))


def cloud(img, x, y, s):
    for d, h in ((-30, 8), (-12, 14), (8, 17), (26, 10)): m = (np.hypot((XX - x - d * s) / (19 * s), (YY - y) / (h * s)) < 1) & (YY < y + 3); img[m] = C('ffffff')


def far_avenue(name='avenue', lean=0., mixed=False):
    img = town_sky(); [cloud(img, x, 52, .9) for x in (120, 600)]; loaf(img, 360, 1.); street(img, lean=lean, mixed=mixed)
    for i in range(4): garland(img, -40 + 200 * i, 160 + 200 * i, 72 + (7 * (-1) ** i if mixed else 0), 24, i)
    glow(img, 360, 90, 220, 'fff8e0', .10); finish(img, name, .7, .30)


def far_shouting():
    img = sky((0, '7ca4dc'), (.4, 'b4c8ec'), (.7, 'fce4c4'), (1, 'f4d8b4')); loaf(img, 560, .9); street(img, open_=True)
    for i in range(4): garland(img, -90 + 200 * i, 110 + 200 * i, 58, 30, i + 2)
    for x, c in ((88, 'f8d868'), (272, 'c4a8ec'), (456, 'a8d8cc'), (640, 'f8d868')):                          # banners between the houses, and on each one a hand that claps
        box(img, x - 15, 96, x + 15, 190, '6c5498'); box(img, x - 12, 96, x + 12, 186, c); [img.__setitem__(np.hypot((XX - x - d) / 4.6, (YY - 132) / 10) < 1, C('ffffff')) for d in (-5.5, 5.5)]; box(img, x - 9, 146, x + 9, 150, '6c5498'); box(img, x - 6, 156, x + 6, 160, '6c5498')
    r = np.random.default_rng(6)
    for _ in range(110): x, y, a = r.uniform(0, W), r.uniform(8, 210), r.integers(4); box(img, x, y, x + 4, y + 4, ('f8d868', 'a8d8cc', 'ffffff', 'c4a8ec')[a])
    scene_pass.crowd(img, [(20 + 27 * i + r.uniform(-4, 4), 226, 1.15) for i in range(27)], 9); finish(img, 'shouting', .7, .34)


def tiles(img, y0, y1, col, line, size=20):
    m = (YY >= y0) & (YY < y1); img[m] = (C(col) * (.95 + .08 * noise(H, W, 40, 3, 6))[..., None])[m]; g = m & (((XX % size) < 1.8) | (((YY - y0) % size) < 1.8)); img[g] = C(line)


def cup(img, x, y, s, col='f0c040', lite='fff0a0', dark='a87420'):
    """A prize. All of them say the same."""
    X, Y = (XX - x) / s, (YY - y) / s; m = (np.abs(X) < 7) & (Y < 0) & (Y > -4); img[m] = C(dark); m = (np.abs(X) < 1.8) & (Y < -3) & (Y > -10); img[m] = C(col); m = (Y < -9) & (Y > -24) & (np.abs(X) < 8.4 - 3.6 * clamp((Y + 16) / 7) ** 2); img[m] = C(col); m &= X < -3.4; img[m] = C(lite); m = (np.abs(np.hypot((np.abs(X) - 9) / 1, (Y + 18)) - 3.6) < 1.1) & (np.abs(X) > 8); img[m] = C(col)


def rosette(img, x, y, s, col, core='fff4d0'):
    X, Y = (XX - x) / s, (YY - y) / s
    for d in (-1, 1): m = (Y > 2) & (Y < 21) & (np.abs(X - d * (2 + Y * .22)) < 3); img[m] = C(col) * .84
    a = np.arctan2(Y, X); m = np.hypot(X, Y) < 9.4 + 1.2 * np.cos(a * 10); img[m] = C(col); m = np.hypot(X, Y) < 5.4; img[m] = C(core)


def far_shelves():
    img = np.zeros((H, W, 3)); tiles(img, 0, Y0, 'dce4e4', 'b8c8d0', 22); r = np.random.default_rng(3)
    for i in range(3):                                                                                       # there is hardly any room left for flour
        for y in (74, 132, 190):
            x0, x1 = 14 + 240 * i, 214 + 240 * i; box(img, x0, y - 48, x1, y, 'a4b4c4'); box(img, x0 - 5, y, x1 + 5, y + 7, 'b07c50'); box(img, x0 - 5, y, x1 + 5, y + 2, 'e0b480')
            for j in range(6):
                x = x0 + 18 + 33 * j; t = (i * 5 + j * 3 + y) % 7
                if t < 4: cup(img, x, y, 1.05 + .25 * (t % 2), *((('f0c040', 'fff0a0', 'a87420'), ('d8dce8', 'ffffff', '8890a8'))[t % 2]))
                elif t < 6: rosette(img, x, y - 27, 1.15, ('b494e4', '74b8ac')[t - 4])
                else: box(img, x - 10, y - 30, x + 10, y, 'f4ecdc'); box(img, x - 10, y - 20, x + 10, y - 13, '74a0c0')                      # and this is the flour
    box(img, 232, 0, 236, Y0, 'b07c50', .5); m = YY >= Y0 - 4; img[m] = C('8c98a8'); m = (YY >= Y0 - 8) & (YY < Y0 - 3); img[m] = C('b07c50'); glow(img, 360, 40, 200, 'fff4d0', .12); finish(img, 'shelves', 1.1, .58)


def far_ovens():
    img = np.zeros((H, W, 3)); n = noise(H, W, 50, 3, 7)[..., None]; row = np.floor(YY / 13); u = XX + 13 * (row % 2); t = np.random.default_rng(2).random((40, 60))[row.astype(int) % 40, (u // 26).astype(int) % 60][..., None]; img[:] = C('b48868') * (.82 + .16 * t + .14 * (n - .5)); m = ((YY % 13) < 1.6) | ((u % 26) < 1.6); img[m] = C('8c6050')
    for x, r in ((120, 50), (360, 58), (600, 50)):
        d = np.where(YY > 150, np.abs(XX - x), np.hypot(XX - x, YY - 150)); on = YY < 204; m = (d < r + 15) & on; img[m] = C('dcc0a0'); m &= ((np.arctan2(YY - 150, XX - x) * 5.4) % 1 < .07) & (YY < 150); img[m] = C('a88468'); m = (d < r) & on; k = clamp(d / r)[..., None]; img[m] = (C('fff0a0') * (1 - k) + C('c86424') * k)[m]; m = (d < r) & (YY > 186) & on; img[m] = C('5c3030'); box(img, x - r - 20, 204, x + r + 20, 212, 'ecd4b0')
        for i in range(3): a = x - r * .5 + r * .5 * i; m = (np.abs(XX - a) < 11) & (YY > 168) & (YY < 188); img[m] = C(('f8e0a0', 'c8e4dc', 'e4d4f4')[i]); m = (np.hypot((XX - a) / 11, (YY - 168) / 5) < 1); img[m] = C('fffcf4')                      # three layers are always in there
        glow(img, x, 160, 74, 'ffb860', .26)
    for i, x in enumerate((226, 254, 466, 494)): box(img, x - 1, 40, x + 1, 74, '5c4440'); m = np.hypot(XX - x, YY - 86) < 13; img[m] = C('98a4b8'); m = np.hypot(XX - x + 2, YY - 84) < 8; img[m] = C('c8d0dc')
    box(img, 0, 34, W, 41, '6c4434'); r = np.random.default_rng(5)
    for i in range(26): x, y, q = r.uniform(0, W), r.uniform(60, 215), r.uniform(3, 7); d = np.hypot(XX - x, YY - y); m = d < q; img[m] = img[m] * .55 + C('e4fcfc') * .45; m = np.abs(d - q) < 1; img[m] = C('ecffff'); m = np.hypot(XX - x + q * .4, YY - y + q * .4) < 1.3; img[m] = C('ffffff')                                 # soap, everywhere
    m = YY >= Y0 - 6; img[m] = C('7c5850'); finish(img, 'ovens', .8, .36)


def forks(img, pts, seed=1):
    """Everybody has brought one, and holds it up."""
    r = np.random.default_rng(seed)
    for x, y, k in pts:
        x = x + 7 * k; top = y - 33 * k + r.uniform(-3, 3); box(img, x - 1.1, top, x + 1.1, y - 8 * k, '5c6888'); box(img, x - 4 * k, top - 3, x + 4 * k, top, '5c6888'); [box(img, x + d * k - .9, top - 12 * k, x + d * k + .9, top, '5c6888') for d in (-3.4, 0, 3.4)]


def far_baking(name='baking', lean=0., mixed=False):
    img = town_sky(); [cloud(img, x, 46, 1.) for x in (90, 640)]; loaf(img, 360, 1.05); street(img, lean=lean, mixed=mixed); r = np.random.default_rng(8)
    for i in range(6): garland(img, 360 + (-1) ** i * 0, (-60, 40, 160, 560, 680, 780)[i], 40, 16, i) if i > 2 else garland(img, (-60, 40, 160)[i], 360, 40, 16, i)
    box(img, 357, 18, 363, Y0, 'f4e8d0'); m = np.hypot(XX - 360, YY - 18) < 8; img[m] = C('f0c040')
    for y, k, n, sd in ((224, 1.0, 26, 3), (232, 1.24, 21, 4)):
        P = [(W * (i + .5) / n + r.uniform(-5, 5), y, k) for i in range(n)]; P = [p for p in P if abs(p[0] - 360) > (0 if k < 1.1 else 60)]; forks(img, P, sd); scene_pass.crowd(img, P, sd)
    finish(img, name, .7, .30)


# ---------------------------------------------------------------- what stands there

def tub(seed):
    """Flowers, cut to a ball. There is one in front of every door."""
    def paint(c):
        c.hull((0, 8, 0), drum(8, 8.4, 16, 11), 'creamp'); c.hull((0, 15.6, 0), drum(1.4, 12.4, 18), 'mintp'); c.tube([(0, 16, 0), (0, 32, 0)], [1.8], 'trunk'); c.blob((0, 42, 0), 13.4, 'box2'); g = np.random.default_rng(seed)
        for i in range(16): a, b = g.uniform(-1.5, 1.5), g.uniform(-1, 1.2); c.blob((13 * np.sin(a) * np.cos(b), 42 + 13 * np.sin(b), 13 * np.cos(a) * np.cos(b)), 2.6, ('honey', 'bloom', 'lilac')[i % 3])
    return 32, 60, 20, 9, paint, None


def lamp(seed):
    def paint(c):
        c.hull((0, 2, 0), drum(2, 5, 12, 4), 'mintp'); c.tube([(0, 3, 0), (0, 62, 0)], [1.7], 'mintp')
        for s in (-1, 1): c.tube(bezier([(0, 56, 0), (8 * s, 64, 0), (15 * s, 60, 0), (15 * s, 54, 0)], 9), [1.2], 'mintp'); c.blob((15 * s, 48, 0), (5, 5.6, 5), 'pane' if 'pane' in low.SEA else 'spark'); c.hull((15 * s, 54, 0), drum(1, 5.4, 12, 2), 'gold')
        c.blob((0, 65, 0), 3, 'gold'); bow(c, np.array([0, 38., 2.4]), np.eye(3), 1., 'lilac')
    return 44, 72, 14, 8, paint, (90, 70, 40)


def statue(seed):
    """A statue of everybody. Its face is smooth, so that nobody minds."""
    def paint(c):
        c.hull((0, 8, 0), slab(17, 8, 12, 1), 'white'); c.hull((0, 17, 0), slab(19, 1.4, 14, .5), 'gold'); c.hull((0, 8, 12.4), slab(10, 3.6, .5), 'gold')
        for x, h in ((-8, 0), (8, 0)): c.hull((x, 30 + h, 0), drum(12, 7, 16, 5.4), 'white'); c.blob((x, 48 + h, 0), 6.4, 'white'); c.tube([(x, 40, 0), (x + np.sign(x) * 9, 46, 2), (x + np.sign(x) * 12, 56, 2)], [2.6, 2.2], 'white')
        c.tube([(-6, 39, 5), (0, 36, 8), (6, 39, 5)], [2.4], 'white')
    return 60, 66, 18, 8, paint, None


def horn(seed):
    """It is for those who clap too quietly."""
    def paint(c):
        c.tube([(-7, 0, 6), (0, 30, 0), (7, 0, 6)], [1.6], 'trunk'); c.tube([(0, 0, -9), (0, 30, 0)], [1.6], 'trunk'); a, b = np.array([-12, 31, -6.]), np.array([13, 40, 14.])
        for i in range(16): t = i / 15; c.blob(lerp(a, b, t), 2.8 + 12 * t ** 2.2, 'gold', new=i == 0)
        c.blob(b + (4.4, 1.6, 6.4), (11, 11.6, 9), 'plum'); c.blob(a, 3.4, 'lilac'); bow(c, np.array([-2, 30., 5]), np.eye(3), .9, 'lilac')
    return 62, 58, 18, 8, paint, None


def board(seed):
    """A stand with an order as large as a wheel."""
    def paint(c):
        c.tube([(-9, 0, 5), (0, 44, 0), (9, 0, 5)], [1.6], 'trunk'); m = ('lilac', 'mintp', 'honey')[seed % 3]; [c.tube([(2.4 * s, 34, 6), (7 * s, 10, 8)], [3.4, 3.8], m) for s in (-1, 1)]; c.new(); [c.blob((13 * np.cos(a), 40 + 13 * np.sin(a), 6), (4.6, 4.6, 2.4), m, new=False) for a in np.arange(12) * .5236]; c.hull((0, 40, 7), [((0, 0, 1), 2), ((0, 0, -1), 2)] + [((np.cos(a), np.sin(a), 0), 10.6) for a in np.arange(18) * .349], 'bloom'); c.blob((0, 40, 9.4), (4.6, 4.6, 1.4), 'gold')
    return 46, 62, 14, 8, paint, None


def flour(seed):
    def paint(c):
        for x, z, r in ((-11, 0, 10.4), (10, 3, 9)): c.hull((x, r, z), slab(r * .92, r, r * .8, 4), 'bloom'); c.tube([(x, 2 * r - 1, z), (x, 2 * r + 4, z)], [3.4, 5.4], 'bloom', new=False); c.hull((x, r, z + r * .8 + .3), slab(5, 4, .5, .5), 'water')
        c.hull((26, 4, 6), drum(4, 6, 14, 7), 'trunk'); c.blob((26, 8.6, 6), (6, 2.6, 6), 'bloom')
    return 74, 34, 18, 10, paint, None


def prizes(seed):
    """Cups that have found no place on a shelf any more."""
    def paint(c):
        g = np.random.default_rng(seed); c.hull((0, 7, 0), slab(20, 7, 10, .8), 'trunk')
        for i, (x, z, s, y) in enumerate(((-12, 1, 1., 14), (2, -2, 1.3, 14), (14, 2, .9, 14), (-25, 8, 1., 0), (25, 9, 1.1, 0))):
            m = ('gold', 'steel')[(i + seed) % 2]; p = lambda a, b, d=0.: (x + a * s, y + b * s, z + d * s); c.hull(p(0, 1.6), drum(1.6 * s, 4.6 * s, 12), 'plum'); c.tube([p(0, 3), p(0, 8)], [1.4 * s], m); c.hull(p(0, 14), drum(6 * s, 3 * s, 14, 6.6 * s), m); [c.tube([p(6 * q, 18), p(10 * q, 16), p(8 * q, 10), p(4.4 * q, 9)], [1 * s], m) for q in (-1, 1)]
    return 74, 48, 16, 9, paint, None


def cakes(seed):
    """What did not fit into the oven waits here, under glass."""
    def paint(c):
        c.hull((0, 22, 0), slab(26, 1.6, 12, .6), 'trunk'); [c.tube([(22 * s, 21, z), (22 * s, 0, z)], [1.8], 'trunk') for s in (-1, 1) for z in (-8, 8)]; c.hull((0, 8, 0), slab(23, 1.2, 10, .4), 'trunk')
        for x, a, b in ((-12, 'soapy', 'icing'), (13, 'stale', 'lilac')): c.hull((x, 25, 1), drum(1, 9.4, 18), 'icing'); c.hull((x, 30, 1), drum(4, 7.4, 18), a); c.hull((x, 34.6, 1), drum(1.2, 8.2, 18), b); c.blob((x, 37.4, 1), 2, 'cherry')
        [c.hull((x, 13, 2), slab(6, 4, 6, .8), 'creamp') for x in (-12, 4)]; [c.blob((x, y, 10), r, 'soapy') for x, y, r in ((22, 30, 2.6), (26, 36, 1.8), (-25, 32, 2.2))]
    return 66, 50, 16, 10, paint, None


def shovel(seed):
    """Long shovels, for the back of the oven, and wood for the front."""
    def paint(c):
        for i, (x, l) in enumerate(((-12, 62), (-5, 70), (3, 64))): c.tube([(x, 0, 6), (x * .7, l, -4)], [1.3], 'trunk'); c.hull((x * .7, l + 6, -4.6), slab(6, 8, .9, 2), 'steel' if i == 1 else 'honey')
        [c.tube([(10 + 7 * (i % 3) + 3.5 * (i // 3), 3 + 6 * (i // 3), -8), (10 + 7 * (i % 3) + 3.5 * (i // 3), 3 + 6 * (i // 3), 9)], [3.2], 'trunk') for i in range(5)]
    return 60, 84, 24, 9, paint, None


def feast(seed):
    """A long table for everybody. The forks are already out."""
    def paint(c):
        c.hull((0, 19, 0), slab(36, 1.4, 13, .6), 'bloom'); c.hull((0, 13, 13), slab(36, 6, .6, .3), 'bloom'); [c.tube([(31 * s, 18, 6), (31 * s, 0, 6)], [2], 'trunk') for s in (-1, 1)]
        for x in (-24, -8, 8, 24): c.hull((x, 21, 4), drum(.6, 5.4, 16), 'water'); c.tube([(x + 7, 21.4, 0), (x + 7, 21.4, 9)], [.7], 'steel')
        for x in (-30, -15, 0, 15, 30): c.blob((x, 12, 13.6), (3, 3, 1), 'lilac')
    return 86, 34, 14, 12, paint, None


def bigfork(seed):
    """A fork as tall as a house, for a cake as tall as a house."""
    def paint(c):
        c.hull((0, 3, 0), slab(9, 3, 7, 1), 'trunk'); c.tube([(0, 4, 0), (0, 56, 0)], [2.4, 1.9], 'steel'); c.tube(bezier([(-9, 72, 0), (-9, 60, 0), (0, 54, 0), (9, 60, 0), (9, 72, 0)], 15), [2.2], 'steel'); [c.tube([(x, 60, 0), (x, 88, 0)], [1.9, 1.2], 'steel') for x in (-9, -3, 3, 9)]; bow(c, np.array([0, 44., 3]), np.eye(3), 1.3, 'lilac')
    return 34, 94, 16, 7, paint, None


low.PLACES |= {
    'avenue': ('ecdcd0', 'e0e8ec', '4c4868', 'd4ccd0', [(tub, 34, .92, 1), (lamp, 112, .74, 1), (tub, 196, .46, 2), (statue, 606, .62, 1), (tub, 520, .46, 3), (tub, 694, .92, 4), (lamp, 300, .36, 2)]),
    'shouting': ('ecd4c4', 'dcd8ec', '4c4064', 'd0c4cc', [(horn, 48, .92, 1), (board, 132, .60, 0), (lamp, 206, .44, 1), (board, 548, .50, 1), (horn, 640, .70, 2), (board, 706, .94, 2), (tub, 330, .36, 3)]),
    'shelves': ('d8d0c8', 'c8d0d8', '3c3450', 'c4c0c8', [(prizes, 60, .86, 1), (flour, 176, .50, 1), (cakes, 560, .56, 1), (prizes, 684, .92, 2), (flour, 420, .36, 2)]),
    'ovens': ('d8a888', 'c89c84', '3c2434', 'd0a890', [(shovel, 40, .90, 1), (cakes, 164, .54, 2), (flour, 560, .50, 1), (shovel, 690, .88, 2), (prizes, 316, .34, 1)]),
    'baking': ('ecdccc', 'e0e4e8', '4c4464', 'd4c8cc', [(bigfork, 30, .56, 1), (feast, 168, .52, 1), (bigfork, 262, .40, 2), (feast, 566, .56, 2), (bigfork, 672, .86, 3), (tub, 470, .38, 1)]),
}


# ---------------------------------------------------------------- floors

def floor_street(g, party=False):
    """Paving in two pale tones. They wash it every morning."""
    pick, u, v = g['pick'], g['u'], g['v']; row = np.floor(v / 26); a = u / 34 + .5 * (row % 2); t = np.random.default_rng(3).random((200, 200))[row.astype(int) % 200, np.floor(a).astype(int) % 200]; img = pick(.42 + .22 * t + .12 * (g['fine'] - .5) + .24 * g['pool'], 'b09c98', 'c8b4a4', 'dcccb4', 'ecdfc4', 'f8f0dc'); e = np.minimum(np.minimum(a % 1, 1 - a % 1) * 34, np.minimum(v % 26, 26 - v % 26)); img[e < .8] = C('a08c90')
    m = np.abs(v - 60) < 4; img[m] = C('f4ecdc')
    if party:
        r = np.random.default_rng(9)
        for i in range(190): x, y = r.uniform(-260, 260), 50 + 300 * r.random() ** 1.4; m = (np.abs(u - x) < 1.8) & (np.abs(v - y) < 2.6); img[m] = C(('f8d868', 'a8d8cc', 'ffffff', 'c4a8ec')[i % 4])
    return img


def floor_kitchen(g, warm=False):
    pick, u, v = g['pick'], g['u'], g['v']; a, b = np.floor(u / 24), np.floor(v / 24); q = (a + b) % 2 == 0; img = pick(np.where(q, .74, .34) + .12 * (g['fine'] - .5) + .16 * g['pool'], *(('6c4448', '946058', 'b88468', 'dcb48c', 'f0d8b0') if warm else ('5c6480', '8490a4', 'acb8c0', 'd8dcd8', 'f4f0e4'))); m = np.minimum(u / 24 - a, 1 - u / 24 + a) * 24 < .6; img[m] = C('5c4450' if warm else '5c6480'); r = np.random.default_rng(4)
    for i in range(7): x, y, k = r.uniform(-160, 160), r.uniform(80, 330), r.uniform(9, 22); d = np.hypot((u - x) / k, (v - y) / (k * 1.2)) + .5 * (g['fine'] - .5); m = d < 1; img[m] = img[m] * .45 + C('fcf8f0') * .55                                                                                            # flour
    for i in range(26): x, y, k = r.uniform(-200, 200), r.uniform(70, 360), r.uniform(1.6, 4); d = np.hypot(u - x, v - y) / k; m = np.abs(d - 1) < .3; img[m] = C('e0fcfc')
    return img


low.FLOORS |= dict(avenue=floor_street, shouting=lambda g: floor_street(g, True), shelves=floor_kitchen, ovens=lambda g: floor_kitchen(g, True), baking=floor_street)
low.FRONTS |= {p: house.front_garden for p in ('avenue', 'shouting', 'baking')} | {p: house.front_room for p in ('shelves', 'ovens')}
low.NEAR |= dict(avenue=('5c607c', '94a08c'), shouting=('5c5478', 'a88ca0'), shelves=('34304c', '64607c'), ovens=('3c2430', '7c4c40'), baking=('5c607c', '94a08c'))
low.RAYS |= dict(avenue=('fff8e0', 90, -30, 50, 11), shouting=('fff0d0', 30, -30, 30, 10), shelves=('f4f8ff', 60, -30, 40, 12), ovens=('ffc880', 90, 60, 30, 10), baking=('fff8e0', 90, -30, 50, 11))
SHADE = dict(avenue='b0a4a0', shouting='a89c9c', shelves='7c8494', ovens='7c5850', baking='b0a4a0')
ALL = tuple(SHADE)


def ground(place): keep = low.PLACES[place]; low.PLACES[place] = (*keep[:2], SHADE[place], *keep[3:]); low.ground(place); low.PLACES[place] = keep


if __name__ == '__main__':
    a = sys.argv[1:]
    for p in [x for x in a if x in ALL] or ALL:
        for t in [x for x in a if x not in ALL] or ['far', 'mid', 'ground', 'near', 'rays']:
            if t == 'far': globals()['far_' + p]()
            elif t == 'ground': ground(p)
            else: getattr(low, t)(p)
