"""Paints the layers of Checkered Hill: python3 art/scene_picnic.py [layer]

hill     a tablecloth on a hill with a very wide view. A town of ants stands on it: the town hall is a corner of cheese,
         the streets are laid with crumbs, and in the middle there is an old stain of plum jam

The other road leads through tall grass at the edge of the cloth (hill_tall_ground), hill_drift are the blades in front of whoever fights there."""
import sys
import numpy as np
import picnic
import scene_low as low
from clock import drum
from picnic import PICNIC, basket, beaker, biscuit, crumb, facing, jar, ring
from raster import Canvas, bezier, crag, rot, slab
from scene import C, W, blur, clamp, noise, over, ramp, save
from scene_low import H, XX, YY, finish, glow, sky, soft
from snow import WINTER

low.SEA = WINTER | PICNIC
low.SCRIPT = 'scene_picnic.py'


def far_hill():
    """Everything one can see from up here. That is what the old king calls his kingdom."""
    img = sky((0, '5c9cdc'), (.3, '8cc4ec'), (.55, 'c8e8f0'), (.66, 'fcf4dc'), (.74, 'ffecc8'), (1, '9cc494')); glow(img, 560, 60, 150, 'fff4c8', .22)
    for y, k, s, seed in ((44, 1., 60, 3), (92, .8, 40, 4), (130, .55, 24, 5)):                                              # clouds in heaps, flat below
        n = noise(H, W, s * 2, 4, seed)[40:41]; d = noise(H, W, s * .5, 3, seed + 9); top = y - (n - .46).clip(0) * s * 5 - (d - .5) * s * .3; m = (YY > top) & (YY < y + (d - .5) * 3) & (n > .47); lit = clamp((y - YY) / (s * .8) + (d - .5)); img = over(img, ramp(lit, [(0, 'b8cce4'), (.4, 'e8f0f4'), (1, 'fffcf0')]), m * k * .9)
    r = np.random.default_rng(3)
    for j, (base, amp, col, lite) in enumerate(((172, 16, '90b4d0', 'a4c4d8'), (184, 14, '84b8b4', 'a0ccb8'), (197, 13, '78b48c', 'a0d090'), (212, 11, '64a868', '9ccc70'))):
        e = base - amp * (noise(H, W, 90 - 12 * j, 2, 20 + j)[0:1] - .3) * 2; m = YY > e; q = noise(H, W, 34, 3, 30 + j); img[m] = (C(col) + (C(lite) - C(col)) * clamp(1 - (YY - e) / 14 + (q - .5))[..., None])[m]
        if j:                                                                                                               # fields, hedges and small woods
            f = np.floor((XX + (YY - e) * (2 - .4 * j)) / (26 + 8 * j)) + 7 * np.floor((YY - e) / (6 + 2 * j)); h = (np.sin(f * 12.9) * 43758.5) % 1
            for lo, hi, c in ((0, .16, 'f0d888'), (.16, .28, 'c4dc80'), (.8, .9, 'd8c8e0')): k = m & (h > lo) & (h < hi) & (YY - e > 2); img[k] = img[k] * .45 + C(c) * (.55 - .02 * j)
            for i in range(26 + 6 * j):
                x = r.uniform(0, W); y = np.interp(x, np.arange(W), e[0]) + r.uniform(1, 14); s = r.uniform(1.4, 2.6) * (.7 + .3 * j); d = np.hypot((XX - x) / 1.2, YY - y + s); img[d < s] = C('4c8c6c') * (1.24 - .1 * j); img[(d < s) & (YY < y - s * 1.2)] = C('80b880') * (1.16 - .06 * j)
    t = np.linspace(0, 1, 400)                                                                                              # a river that takes its time
    for x, y, w in zip(430 + 70 * np.sin(t * 7) * t + 40 * t, 186 + 38 * t, .8 + 5 * t ** 1.6): m = (np.abs(XX - x) < w * 2.4) & (np.abs(YY - y) < .7); img[m] = C('b8e4f4')
    for x, y, s in ((250, 192, 1.), (262, 194, 1.2), (275, 192, .9), (505, 200, 1.1), (520, 203, 1.4)):                       # and villages
        q = (np.abs(XX - x) < 4 * s) & (YY < y) & (YY > y - 5 * s); img[q] = C('f4e8d8'); q = (np.abs(XX - x) < 5.4 * s - (y - 5 * s - YY)) & (YY <= y - 5 * s) & (YY > y - 9.6 * s); img[q] = C('c49074')
    img[(np.abs(XX - 262) < 1.2) & (YY < 186) & (YY > 172)] = C('e8dcd0'); x, y = 612, 182                                      # a windmill
    img[(np.abs(XX - x) < 3 + (YY - 166) * .12) & (YY > 164) & (YY < y)] = C('f4e8d8'); [img.__setitem__((np.abs((XX - x) * np.sin(a) - (YY - 165) * np.cos(a)) < 1.) & (np.abs((XX - x) * np.cos(a) + (YY - 165) * np.sin(a)) < 13), C('b89c8c')) for a in (.5, 2.07)]
    m = YY > 222 + 3 * np.sin(XX / 60); img[m] = C('8cc068'); finish(img, 'hill', .5, .03)


# ---------------------------------------------------------------- what stands on the cloth

def window(c, F, p, w=1.5, h=2.2, lit=True):
    n = F[:, 2]; c.hull(p, slab(w + .7, h + .7, .5), 'loaf', R=F); c.hull(p + n * .4, slab(w, h, .5), 'air' if lit else 'ant', R=F)


def townhall(seed):
    """The town hall: a corner of cheese with doors gnawed into it, a clock made from a slice of carrot and a paper flag."""
    def paint(c):
        P = [((0, -1, 0), 0), ((0, 1, 0), 46), ((0, 0, 1), 19), ((-.42, 0, -.9), 17), ((.72, 0, -.7), 26), ((-1, 0, 0), 34)]; c.hull((0, 0, 0), P, 'cheese'); c.hull((-1, 47.4, 0), [((0, -1, 0), 1.8), ((0, 1, 0), 1.8)] + [(v, d + 1) for v, d in P[2:]], 'butter')
        g = np.random.default_rng(seed); n = c.toward(1)
        for x, y, r in ((-24, 12, 4), (-27, 34, 3), (13, 38, 4.4), (24, 17, 3.4), (3, 20, 2.4), (-8, 40, 2.2), (-13, 26, 3.2)): c.hull((x, y, 18.7), [((0, 0, 1), .5), ((0, 0, -1), .5)] + [((np.cos(a), np.sin(a), 0), r) for a in np.arange(14) * .4488], 'crust'); c.hull((x + .5, y - .7, 19), [((0, 0, 1), .4), ((0, 0, -1), .5)] + [((np.cos(a), np.sin(a), 0), r - 1) for a in np.arange(14) * .4488], 'loaf')
        c.hull((-6, 7, 19), slab(6, 7, .8), 'crust'); [c.blob((-6, 14, 19), (6, 5, .8), 'crust', new=False)]; c.hull((-6, 6.4, 19.6), slab(4.6, 6.4, .6), 'ant'); c.blob((-6, 13, 19.5), (4.6, 4, .7), 'ant', new=False); [c.hull((-6, 1 + 1.6 * i, 26 - 2 * i), slab(9 - i, .9, 2), 'crumb') for i in range(3)]             # door and steps
        for x, y in ((-18, 19), (6, 11), (14, 24), (14, 11), (24, 29), (-20, 42), (0, 31)): window(c, np.eye(3), np.array([x, y, 19.]), 1.6, 2.4)
        c.hull((-6, 34, 19.4), [((0, 0, 1), 1.2), ((0, 0, -1), 1)] + [((np.cos(a), np.sin(a), 0), 6) for a in np.arange(16) * .3927], 'carrot'); c.tube([(-6, 34, 21), (-6, 38, 21)], [.6], 'ant'); c.tube([(-6, 34, 21), (-3, 32.6, 21)], [.6], 'ant')
        c.tube([(-26, 48, 4), (-26, 84, 4)], [1, .8], 'butter'); [c.poly([(-26 + 5 * i, 82 - i, 4 + 1.5 * np.sin(i)), (-21 + 5 * i, 81 - i, 4 + 1.5 * np.sin(i + 1)), (-21 + 5 * i, 70 + i, 4 + 1.5 * np.sin(i + 1)), (-26 + 5 * i, 69 + i, 4 + 1.5 * np.sin(i))], ('mint', 'white')[i % 2], normal=(.3 * np.cos(i * 2), .3, 1), new=i == 0) for i in range(4)]
        for i in range(7): crumb(c, (-32 + 11 * i, 2, 26 + 2 * (i % 2)), (3, 2.6, 3), seed + i)
        for i in range(8): c.blob((-28 + 8 * i, 50.4, 14), (1.5, 1.5, 1.5), 'butter')
    return 104, 112, 24, 10, paint, None


def house(seed):
    """A house that was a crumb of bread, with a chimney of clove and a light in it."""
    def paint(c):
        s = seed % 3; h = 13 + 3 * s; crumb(c, (0, h, 0), (14 + 2 * s, h + 3, 13), seed); F = facing(c); n = F[:, 2]; o = np.array([0, 0, 0.]) + n * (15 + s)
        c.hull(o + (0, 5.4, 0), slab(3.8, 5.6, .8), 'loaf', R=F); c.hull(o + (0, 4.6, 0) + n * .5, slab(2.6, 4.4, .6), 'ant', R=F); [window(c, F, o + F[:, 0] * x + (0, y, 0) - n * d) for x, y, d in ((-8, 13, 1.6), (8, 15, 1.6), (1, 21 + 2 * s, 2))][:2 + s]
        c.tube([(4, 2 * h, -2), (4, 2 * h + 9, -2)], [1.8, 2.2], 'crust'); c.blob((4, 2 * h + 10, -2), 2.6, 'crust'); c.hull(o + F[:, 0] * -10 + (0, 1.8, 0) + n * 2, slab(3, 1.8, 1.4), 'butter', R=F); [c.blob(o + F[:, 0] * (-12 + 2 * i) + (0, 4.4, 0) + n * 2, 1.4, ('grass', 'sun', 'shawl')[i % 3]) for i in range(3)]
    return 52, 52, 24, 9, paint, None


def tower(seed):
    """Three biscuits on top of each other and a thimble on them: from here somebody watches for shoes."""
    def paint(c):
        for i in range(5): y = 4 + 7.4 * i; c.hull((.6 * np.sin(i * 2 + seed), y, 0), drum(3, 13 - .8 * i, 22), 'butter'); c.hull((.6 * np.sin(i * 2 + seed), y + 3.6, 0), drum(.8, 12 - .8 * i, 22), 'jam' if i % 2 else 'white'); [c.blob((.6 * np.sin(i * 2 + seed) + (13 - .8 * i) * np.cos(a), y, (13 - .8 * i) * np.sin(a)), (1.4, 2.6, 1.4), 'crust', new=False) for a in np.arange(20) * .31416]
        c.hull((0, 44, 0), drum(6, 8.4, 18, 7), 'glass'); c.blob((0, 50, 0), (7, 4, 7), 'glass', new=False); ring(c, (0, 39, 0), (1, 0, 0), (0, 0, 1), 8.8, 1, 'glass'); F = facing(c); n = F[:, 2]; [window(c, F, n * 8.4 + F[:, 0] * x + (0, 45, 0), 1.2, 1.8) for x in (-3, 3)]; [c.mark(n * 9 + F[:, 0] * x + (0, 49 + y, 0), -1.4, 4) for x in np.arange(-6, 7, 2) for y in (0, 2)]
        c.tube([(0, 53, 0), (0, 64, 0)], [.7], 'butter'); c.poly([(0, 64, 0), (9, 61, 1), (0, 58, 0)], 'mint', normal=(0, .3, 1))
        for i in range(8): c.tube([n * (15 - .4 * i) + F[:, 0] * -2.4 + (0, 4.4 * i, 0), n * (15 - .4 * i) + F[:, 0] * 2.4 + (0, 4.4 * i, 0)], [.5], 'butter')
        for s in (-1, 1): c.tube([n * 15.6 + F[:, 0] * 2.4 * s, n * 12.6 + F[:, 0] * 2.4 * s + (0, 34, 0)], [.6], 'butter')
    return 46, 72, 24, 8, paint, None


def left(kind):
    """What the picnic has left behind, as large as a church."""
    def paint(c):
        F = facing(c)
        if kind == 'basket': basket(c, (0, 0, 0), rot('y', 20))
        if kind == 'jar': jar(c, (0, 0, 0), np.eye(3))
        if kind == 'cup': beaker(c, 0, 0, 0, 24, 18); n = F[:, 2]; c.hull(n * 16.6 + (0, 5, 0), slab(3, 5, .8), 'loaf', R=F); [window(c, F, n * 15.4 + F[:, 0] * x + (0, 15, 0)) for x in (-6, 6)]; c.tube([(0, 24, 0), (0, 30, 0)], [1.6], 'crust')
        if kind == 'biscuit': biscuit(c, (0, -3, 0), rot('z', 18)); [crumb(c, F[:, 0] * x + F[:, 2] * 7 + (0, 2.4, 0), (4, 3.4, 4), i) for i, x in enumerate((-15, -7, 14))]
        if kind == 'fork':
            q = lambda x, y, z=0.: np.array([x, y, z]); c.tube([q(0, 0), q(2, 30), q(3, 52)], [2.2, 1.7, 1.6], 'glass'); c.blob(q(3.4, 57), (6, 7, 2), 'glass', new=False); [c.tube([q(3.4 + x, 58), q(3.4 + x * 1.04, 78)], [1.2, .9], 'glass', new=False) for x in (-4.8, -1.6, 1.6, 4.8)]
            for i in range(9): c.poly([q(2.4 - 3 * i, 46 - .5 * i, 1 + np.sin(i)), q(-.6 - 3 * i, 45.5 - .5 * i, 1 + np.sin(i + 1)), q(-.6 - 3 * i, 34 + .6 * i, 1 + np.sin(i + 1)), q(2.4 - 3 * i, 33.4 + .6 * i, 1 + np.sin(i))], 'cloth' if i // 2 % 2 else 'white', normal=(.3 * np.cos(i), .3, 1), new=i == 0)              # a napkin for a flag
    w, h = dict(basket=(76, 66), jar=(44, 46), cup=(60, 36), biscuit=(52, 42), fork=(60, 84))[kind]; return w, h, 24, 9, paint, None


def sign(seed):
    def paint(c):
        F = facing(c); c.tube([(-7, 0, 0), (-7, 21, 0)], [1.1], 'butter'); c.tube([(7, 0, 0), (7, 21, 0)], [1.1], 'butter'); c.hull((0, 17, 1.4), slab(13, 5, .8), 'white'); c.hull((0, 17, 1.2), slab(13.8, 5.8, .7), 'loaf')
        for y, a in ((19, 10), (15.4, 7)): [c.mark((x, y, 2.4), -2.4, 3) for x in np.arange(-a, a, .8) if int(x * 1.7) % 4]
        [crumb(c, (x, 1.6, 4), (3, 2.4, 3), i + seed) for i, x in enumerate((-13, -4, 5, 12))]
    return 36, 28, 18, 8, paint, None


def heaps(seed):
    """Crumbs, ready to be laid in a street, and a daisy."""
    def paint(c):
        r = np.random.default_rng(seed); [crumb(c, (x, y, z), (s, s * .8, s), seed + i, crust=i % 3 == 0) for i, (x, y, z, s) in enumerate(((-12, 5, 0, 6.4), (0, 5, 3, 6), (-6, 12, 0, 5.4), (11, 3.6, 2, 4.6), (18, 2.4, 6, 3)))]
        if seed % 2: c.tube([(22, 0, -2), (24, 14, -2), (22, 25, 0)], [1, .8], 'grass'); [c.blob((22 + 5 * np.cos(a), 26 + 3 * np.sin(a), 1 + 3 * np.sin(a)), (3, 1.4, 1.8), 'white') for a in np.arange(9) * .698]; c.blob((22, 26.6, 2), (2.6, 2, 2.4), 'sun')
        else: c.tube([(-18, 8, 8), (-6, 1.4, 12)], [.8], 'butter'); c.tube([(20, 10, 6), (6, 1.2, 12)], [.8], 'butter')
    return 58, 32, 22, 9, paint, None


def tuft(seed):
    def paint(c):
        r = np.random.default_rng(seed)
        for i in range(16): x, l = r.uniform(-13, 13), r.uniform(26, 52); c.tube(bezier([(x, 0, r.uniform(-4, 4)), (x + r.normal(0, 3), l * .6, 0), (x + r.normal(0, 13), l, r.uniform(-3, 3))], 7), [1.7, 1.3, .3], 'grass')
        for i in range(3): x = r.uniform(-14, 14); y = r.uniform(24, 40); c.tube([(x * .4, 0, 3), (x, y, 4)], [.8], 'grass'); [c.blob((x + 3.6 * np.cos(a), y + 3.6 * np.sin(a), 5), (1.9, 1.9, 1.2), 'shawl' if seed % 2 else 'white') for a in np.arange(6) * 1.047]; c.blob((x, y, 6), 1.9, 'sun')
    return 54, 58, 10, 8, paint, None


low.PLACES |= {   # near and far air, darkest tone, tone in the shade, then what stands where
    'hill': ('fce8d8', 'e8f0ec', '7c5078', 'e4b4c4', [(left, 676, 1.02, 'basket'), (townhall, 356, .44, 1), (house, 40, .96, 1), (house, 598, .74, 2), (tower, 212, .46, 1), (heaps, 116, .66, 1), (left, 552, .50, 'cup'), (heaps, 640, .60, 4), (sign, 240, .50, 1), (left, 658, .46, 'fork'), (house, 262, .36, 3), (house, 482, .34, 4), (left, 512, .36, 'biscuit'), (house, 236, .30, 6), (house, 566, .32, 7), (left, 286, .26, 'jar'), (tuft, 20, .50, 1), (tuft, 700, .52, 2), (house, 450, .22, 5), (house, 160, .52, 8)]),
}
low.PLACES |= {'hill_tall': low.PLACES['hill']}


def floor_hill(g):
    """Linen: squares of pale pink on white, a fold here and there, a street of crumbs and the old stain."""
    pick, u, v = g['pick'], g['u'], g['v']; f = 5 * (noise(g['h'] * 3, g['w'], 90, 3, 5)[::3] - .5); a, b = np.floor((u + f) / 30).astype(int) % 2, np.floor((v + f) / 24).astype(int) % 2; k = a + b; thread = (np.floor(u * 1.4) + np.floor(v * 1.4)) % 2
    fold = np.exp(-(((u + .5 * v + 150) / 5) ** 2)) + np.exp(-(((u - .3 * v - 210) / 6) ** 2)); t = .60 + .15 * (g['fine'] - .5) + .10 * g['pool'] - .22 * fold; img = np.where((k == 2)[..., None], pick(t, 'c4849c', 'd898a8', 'ecb0ba', 'f4c0c6', 'f8ccce'), np.where((k == 1)[..., None], pick(t, 'd4a4b0', 'e8bcc4', 'f4d0d2', 'fadcda', 'fce4e0'), pick(t, 'd8c0c4', 'ecd8d8', 'f8ece4', 'fcf4ea', 'fffaf0'))); img = img * (1 - .025 * thread)[..., None]
    s = noise(g['h'] * 3, g['w'], 34, 4, 61)[::3]; d = np.hypot((u + 96) / 44, (v - 62) / 15) + .5 * (s - .5); m = d < 1; img[m] = img[m] * .50 + C('6c4080') * .42; e = (d > .90) & (d < 1); img[e] = img[e] * .7 + C('402050') * .20                                     # it has soaked in long ago and is darker at its edge
    q = np.abs(u - 4 - 9 * np.sin(v / 34)); n, n2 = noise(g['h'] * 3, g['w'], 4, 2, 71)[::3], noise(g['h'] * 3, g['w'], 3, 2, 72)[::3]; m = (q < 15) & (n > .30 + .022 * (q - 6).clip(0)); img[m] = pick(.3 + .9 * (n2 - .2), 'd4b890', 'e4cca4', 'f4e2bc', 'fff4d8')[m]; m = (np.abs(q - 15.4) < 1.6) & (n2 > .38); img[m] = C('c4a47c')        # Main Street, all the way up to the town hall
    r = np.random.default_rng(8); far = np.zeros(u.shape, bool)
    for i in range(120): x, y, z = r.uniform(-260, 260), 26 + 230 * r.random() ** 1.6, r.uniform(1, 2.6); q = np.hypot(u - x, (v - y) * .8) < z; img[q] = C(('e8c07c', 'fce0a8', 'c89048')[i % 3]); q = np.hypot(u - x - 1, (v - y - 2) * .8) < z * .6
    return img


def floor_tall(g):
    """Where the cloth ends: grass, higher than the heroes would like."""
    img = floor_hill(g); pick, u, v = g['pick'], g['u'], g['v']; n = noise(g['h'] * 3, g['w'], 5, 3, 81)[::3]; s = noise(g['h'] * 3, g['w'], 60, 3, 82)[::3]; edge = 190 + 60 * (s - .5) * 2 + 30 * (n - .5); m = v < edge; w = noise(g['h'], g['w'] * 6, 9, 3, 83)[:, ::6]
    img[m] = pick(.2 + .8 * w + .25 * g['pool'] - .1, '2c7c4c', '4ca458', '78c45c', 'a4dc70', 'c8ec88')[m]; k = m & (v > edge - 9); img[k] = C('2c5c48'); return img


low.FLOORS |= {'hill': floor_hill, 'hill_tall': floor_tall}


def front(s, r, a, b):
    for x, rx, ry in ((6, 96, 54), (714, 104, 60), (108, 50, 20), (610, 58, 24)): s.heap(x, 206, rx, ry, [(0, a), (.6, b), (1, 'd0ec88')], int(x))


low.FRONTS |= {'hill': front}
low.NEAR |= {'hill': ('1c4c40', '4c9450')}
low.RAYS |= {'hill': ('fff4d0', 560, -16, 46, 11)}


def drift():
    """Blades that stand in front of whoever fights in the tall grass: high at the sides, low where one has to see."""
    h = 120; a = np.zeros((h, W, 4)); r = np.random.default_rng(12); Y, X = np.mgrid[0:h, 0:W].astype(float); order = []
    for i in range(330): x = r.uniform(-6, W + 6); calm = 1 - .62 * np.exp(-(((x - 360) / 190) ** 4)); order.append((r.random(), x, r.uniform(34, 104) * calm))
    for q, x, l in sorted(order):
        lean = r.normal(0, .22) * l; t = np.clip((h - Y) / l, 0, 1); mid = x + lean * t ** 2; w = (2.6 + 1.6 * q) * (1 - t ** 1.8) + .15; m = (np.abs(X - mid) < w) & (h - Y < l); tone = np.where(X < mid, C('5ca450') * (.62 + .38 * q), C('9cd060') * (.62 + .38 * q))[...] if False else np.where((X < mid)[..., None], C('4c9450'), C('8cc858')) * (.55 + .45 * q); a[m, :3] = (tone * (.62 + .5 * t)[..., None])[m]; a[m, 3] = 1
        if r.random() < .10 and l > 50: d = np.hypot(X - x - lean, (Y - h + l) * 1.2); a[d < 5.4] = (*C('fff4f0'), 1); a[d < 2] = (*C('fcd050'), 1)
    a[..., 3] *= np.interp(np.arange(h), [h - 34, h - 2], [1, 0])[:, None]                                             # its foot fades into the ground
    save('hill_drift', clamp(a[..., :3]), a[..., 3], scale=2, quant=5, colours=64)


def ground(place):
    """The cloth stays pale up to the edge of the picture: red belongs to the scarf."""
    keep = low.PLACES[place]; low.PLACES[place] = (*keep[:2], 'bcb0bc' if place == 'hill' else '587c68', *keep[3:]); low.ground(place); low.PLACES[place] = keep


if __name__ == '__main__':
    for t in [a for a in sys.argv[1:]] or ['far', 'mid', 'ground', 'near', 'rays', 'drift']:
        if t == 'far': far_hill()
        elif t == 'drift': drift()
        elif t == 'ground': ground('hill'); ground('hill_tall')
        else: getattr(low, t)('hill')
