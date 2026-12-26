"""What Marrow Bay is made of. A coast lost its blue, and with it every colour that needs blue.

ALMOST is the colour that the town made up instead: a dull grey plum, and only where the light falls straight on it a shimmer of green, like rain.
No other place has it. PAPER is what nobody has painted yet: warm white and thin ink, never the cold blue shade of snow."""
import numpy as np
from raster import Canvas, hexc, rot, slab
from clock import drum

R = lambda *cs: [hexc(c) for c in cs]
ALMOST = R('36263a', '58425a', '765f76', '92808e', 'a79fa0', 'b2bfa8')
DEEP = R('261a2e', '40304a', '5a475c', '6e5c6e', '807a7e', '8e9c88')
PALE = R('6a526c', '8a748a', 'a8949f', 'beb2b6', 'cdcac2', 'd6e2c8')
PAPER = R('c8bca8', 'e4dac8', 'f6f0e2', 'fffcf4')
BLUE = R('142c84', '1c50c0', '2c80ec', '64b4fc', 'c0ecff')
BAY = dict(almost=(ALMOST, .16, .02), deep=(DEEP, .1, .02), pale=(PALE, .2, .02), paper=(PAPER, 0, .30), ink=(R('282430', '3c3644', '5c5464'), 0, .1), blue=(BLUE, .3, .1), lit=(R('d08838', 'f8bc58', 'ffe090', 'fff8d0'), 0, .3), pane=(R('70503c', 'b87c44', 'f0b45c'), 0, .1), timber=(R('3c3038', '64504c', '90786a', 'bca88c', 'dcd0b0'), .1, .05), tin=(R('544c58', '888088', 'bcb8b4', 'f0f0e4'), .4, .1), wet=(R('40304a', '6a526c', '806a82', '96828f', 'b0a4a8', 'd2dcc6'), .7, -.06), leaf=(R('2c3830', '4c5c44', '748460', 'a4b080'), .1, .05), rope=(R('7c6c58', 'b4a484', 'dccfae'), 0, .1))


def gable(c, x, y, z, w, d, h, mat, ends='pale'):
    """A saddle roof along x, whose rows of tiles can be counted."""
    n = np.hypot(d, h); f = [((0, -1, 0), 0), ((0, d / n, h / n), 0), ((0, d / n, -h / n), 0)]
    c.hull((x, y, z), [((0, -1, 0), 0), ((1, 0, 0), w), ((-1, 0, 0), w), ((0, d / n, h / n), d * h / n), ((0, d / n, -h / n), d * h / n)], mat)
    for j in range(1, int(h // 2.6) + 1):
        t = j * 2.6 / h
        for i in np.arange(-w + .4, w, .5): (int(i * 2 + 100 + (j % 2) * 3) % 6 != 0) and c.mark((x + i, y + h * (1 - t) + .3, z + d * t + .3), -1)


def window(c, x, y, z, w=2.4, h=3.2, on=True, shut='deep'):
    c.hull((x, y, z), slab(w + .8, h + .8, .5), 'pale'); c.hull((x, y, z + .5), slab(w, h, .3), 'lit' if on else 'deep'); c.hull((x, y, z + .9), slab(.35, h, .2), 'pale'); c.hull((x, y + h * .2, z + .9), slab(w, .35, .2), 'pale')
    for k in (-1, 1): c.hull((x + k * (w + 1.9), y, z + .4), slab(1.1, h + .3, .4), shut); [c.mark((x + k * (w + 1.9) + i, y + j, z + 1), -1) for i in (-.5, .3) for j in np.arange(-h + .6, h, 1.4)]
    c.hull((x, y - h - 1.2, z + 1), slab(w + 1.6, .5, 1), 'pale')


def drips(c, x0, x1, y, z, seed, n=6, long=9):
    """Paint that is always a little wet: it has run down and stopped."""
    r = np.random.default_rng(seed)
    for _ in range(n): x, l = r.uniform(x0, x1), r.uniform(2, long); c.tube([(x, y, z), (x, y - l, z + .1)], [.7, .5], 'wet'); c.blob((x, y - l, z + .2), (.9, 1.2, .5), 'wet', new=False)


def casa(c, x, y, z, w, h, d, mat='almost', roof='deep', seed=0, floors=2, door=True, on=.75):
    """A narrow house on the steps: plaster, timber, shutters, and a coat of paint that never dries."""
    r = np.random.default_rng(seed); c.hull((x, y + h, z), slab(w, h, d), mat); gable(c, x, y + 2 * h, z, w + 1.4, d + 1.6, min(d * .9, 11), roof); f = z + d + .3; step = 2 * h / floors
    for x0 in (-w + .6, w - .6): c.hull((x + x0, y + h, f), slab(.6, h, .3), 'timber')
    for i in range(floors): c.hull((x, y + step * i + .5, f), slab(w, .5, .4), 'timber' if i else 'deep')
    n = max(int(w // 7), 1)
    for i in range(floors):
        for j in range(n if i or not door else n - 1):
            u = x - w + (2 * w) * (j + .5 + (0 if i or not door else .9)) / n; window(c, u if n > 1 or i else x + w * .4, y + step * (i + .52), f, on=r.random() < on, shut=('deep', 'pale')[seed % 2])
    if door: u = x - w * .48; c.hull((u, y + 4.6, f), slab(3.4, 4.8, .5), 'pale'); c.hull((u, y + 4.2, f + .5), slab(2.6, 4.2, .4), 'timber'); c.blob((u + 1.6, y + 4, f + 1.1), .6, 'lit'); c.hull((u, y + .6, f + 2), slab(4, .7, 2.2), 'paper')
    drips(c, x - w + 2, x + w - 2, y + 2 * h - .5, f + .2, seed + 40, 5 + int(w // 3)); q = x + w * .45; c.hull((q, y + 2 * h + 7, z - d * .2), slab(1.8, 5, 1.8), 'deep'); c.hull((q, y + 2 * h + 12.4, z - d * .2), slab(2.4, .7, 2.4), 'timber')


def ladder(c, a, b, wide=2.4, mat='timber'):
    a, b = np.array(a, float), np.array(b, float); q = np.array([wide, 0, 0])
    for k in (-1, 1): c.tube([a + q * k, b + q * k], [.75], mat)
    n = int(np.linalg.norm(b - a) // 3.4); [c.tube([a + (b - a) * (i + .5) / n - q, a + (b - a) * (i + .5) / n + q], [.6], mat, new=False) for i in range(n)]


def bucket(c, x, y, z, s=1., full='wet'):
    c.hull((x, y + 3.4 * s, z), drum(3.4 * s, 2.9 * s, 12, 3.6 * s), 'tin'); c.hull((x, y + 6.8 * s, z), drum(.4 * s, 3.4 * s, 12), full); c.tube([(x - 3.6 * s, y + 6.4 * s, z), (x - 2 * s, y + 10 * s, z + 1), (x + 2 * s, y + 10 * s, z + 1), (x + 3.6 * s, y + 6.4 * s, z)], [.5 * s], 'ink'); c.tube([(x + 2.4 * s, y + 6.4 * s, z + 2.6 * s), (x + 2.6 * s, y + 3 * s, z + 3.2 * s)], [.8 * s, .5 * s], full)


def coast(kind):
    """What lies about at the coast: grass that a pen has drawn, an open tin, a shell, two pebbles."""
    c = Canvas(*((22, 18), (20, 17), (18, 12), (22, 10))[kind], (11, 10, 9, 11)[kind], 2, yaw=20, pitch=14)
    if kind == 0: [c.tube([(x, 0, 0), (x + l * .3, 7 + abs(l), 0), (x + l, 12 - abs(l) * .4, 0)], [1, .5], 'ink', new=False) for x, l in ((-4, -4), (-1.6, -1), (1.4, 1.6), (4, 4.6))]
    if kind == 1: c.hull((0, 5, 0), drum(5, 4.8, 14), 'tin'); c.hull((0, 4.6, 0), drum(2.6, 5.1, 14), 'paper'); c.hull((0, 10.2, 0), drum(.6, 4.2, 14), 'wet'); drips(c, -3, 3, 9.6, 5.2, 4, 2, 4)
    if kind == 2: [c.tube([(0, 1, 2), (6 * np.cos(a), 1 + 6 * np.sin(a), 0)], [1.1, 1.9], 'pale' if i % 2 else 'paper', new=i == 0) for i, a in enumerate(np.radians(30 + 30 * np.arange(5)))]
    if kind == 3: c.blob((-4, 2.2, 0), (4.6, 2.6, 3.4), 'almost'); c.blob((4.4, 1.6, 2), (3.4, 2, 2.6), 'pale')
    return c.finish(BAY, front=1)[0]


def sets(): return {'coast': [coast(i) for i in range(4)]}
