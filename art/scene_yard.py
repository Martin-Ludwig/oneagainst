"""Paints the Casting Yard: python3 art/scene_yard.py [place] [layer]

slag_heap     what went wrong lies in heaps before the works
pattern_loft  up under the roof stands a wooden pattern of everything that was ever cast
cooling_yard  sand in which things cool, in the evening
furnace       the large furnace, and both ships in their moulds. furnace_lava is the light of the channels: without it they are empty"""
import sys
import numpy as np
from PIL import Image
import scene_low as low, scene_moor as moor
from clock import drum
from raster import bezier, hexc, lerp, rot, slab
from scene import C, W, blur, clamp, noise, over, ramp, save
from scene_even import box
from scene_low import H, XX, YY, finish, glow, sky
from yard import YARD, curl, spike

low.SCRIPT = 'scene_yard.py'
low.SEA = {k: v for k, v in YARD.items() if k not in low.SEA} | low.SEA


# ---------------------------------------------------------------- what is far away

def heap_(img, x, y, rx, ry, col, lite, seed, hot=0):
    """A heap of slag as one sees it from afar: a steep cone with a ragged edge."""
    n = noise(1, W, 13, 3, seed)[0]; top = y - ry * clamp(1 - np.abs(XX - x) / rx) ** .8 * (.86 + .3 * n[None, :]); m = (YY > top) & (YY < H) & (np.abs(XX - x) < rx); f = noise(H, W, 8, 2, seed + 1); img[m] = (C(col) * (1 - .5 * clamp((x + rx * .1 - XX) / rx + .4 * (f - .4)))[..., None] + C(lite) * .5 * clamp((x + rx * .1 - XX) / rx + .4 * (f - .4))[..., None])[m]
    r = np.random.default_rng(seed)
    for _ in range(hot): a, b = x + r.uniform(-.6, .6) * rx, y - r.uniform(.05, .45) * ry; img[(np.abs(XX - a) < 3) & (np.abs(YY - b) < 1.2)] = C('fcb050')


def works(img, x, y, col, k=1., lamps=True):
    """The works: a saw-toothed roof, and three chimneys of which one smokes."""
    for i in range(4): a = x + 46 * i * k; m = (XX >= a) & (XX < a + 46 * k) & (YY > y - 26 * k - (1 - (XX - a) / (46 * k)) * 20 * k) & (YY < H); img[m] = C(col)
    for dx, h_, w_ in ((20, 96, 7), (66, 120, 8), (150, 84, 6)): box(img, x + (dx - w_) * k, y - h_ * k, x + (dx + w_) * k, y, col); box(img, x + (dx - w_ - 2) * k, y - h_ * k, x + (dx + w_ + 2) * k, y - (h_ - 5) * k, col)
    if lamps: [box(img, x + (8 + 23 * i) * k, y - 16 * k, x + (15 + 23 * i) * k, y - 6 * k, 'fcc870') for i in range(8) if i not in (2, 5)]


def smoke(img, x, y, col, k=.5, n=6):
    for i in range(n): d = np.hypot((XX - x - 15 * i - 3 * i * i) / (15 + 8 * i), (YY - y + 9 * i) / (7 + 3.2 * i)); m = clamp((1 - d) * 3) * k * (1 - .1 * i); img[:] = img * (1 - m[..., None]) + C(col) * m[..., None]


def far_slag_heap():
    img = sky((0, '6c7cac'), (.3, '9c9cbc'), (.55, 'dcb8b0'), (.72, 'f8d8a8'), (1, 'c8a8a0')); glow(img, 340, 180, 150, 'fff0c0', .3); smoke(img, 236, 68, 'b8a4b4', .6); works(img, 170, 200, '8c7c98'); heap_(img, 620, 216, 170, 110, '9c8498', 'c4a8a8', 3); heap_(img, 60, 216, 160, 96, '9c8498', 'c4a8a8', 5); heap_(img, 470, 224, 130, 60, '7c6480', 'ac8c90', 8, 3); heap_(img, 700, 230, 120, 90, '6c5470', '9c7c84', 9, 4); heap_(img, 20, 230, 120, 74, '6c5470', '9c7c84', 11, 4); finish(img, 'slag_heap', .5, .10)


def far_pattern_loft():
    """Boards, beams and shelves, and one large window through which one sees that it is day."""
    n, f = noise(H, W, 50, 3, 4), noise(H, W, 5, 2, 8); row = np.floor(XX / 30); img = ramp(clamp(.42 + .10 * np.sin(row * 7) + .20 * (n - .5) + .12 * (f - .5) + .16 * (YY / H)), [(0, '4c3444'), (.5, '8c6858'), (1, 'c49c74')]); img[(XX % 30 < 2)] *= .7
    d = np.hypot((XX - 360) / 1.1, YY - 92); img[d < 78] = C('5c3c3c'); s = ramp(YY / 200, [(0, '7cb0dc'), (.7, 'f4e4c4'), (1, 'ecc8a8')]); img[d < 70] = s[d < 70]; m = (d < 70) & ((np.abs(XX - 360) < 3) | (np.abs(YY - 92) < 3)); img[m] = C('5c3c3c'); glow(img, 360, 110, 190, 'ffe8b0', .28)
    rr = np.random.default_rng(6)
    for x0, x1 in ((0, 236), (484, 720)):                                     # shelves full of wooden shapes: wheels, bells, cups, doors
        for j, y in enumerate((58, 112, 166)):
            x = x0 + 12
            while x < x1 - 26:
                w_ = int(rr.integers(8, 15)) * 2; k = int(rr.integers(0, 5)); hh = int(rr.integers(10, 19)) * 2; c, l = ('b88458', 'e0b47c') if rr.random() > .4 else ('9c6c50', 'c8986c'); X, Y = XX - x - w_ / 2, y - YY
                m = {0: np.hypot(X, Y - w_ / 2) < w_ / 2, 1: (np.abs(X) < w_ / 2) & (Y < hh), 2: (np.abs(X) < w_ / 2 * clamp(1.15 - Y / hh * .7) ** .7) & (Y < hh), 3: (np.abs(X) < w_ / 2) & (Y < hh * .6) | (np.abs(X) < w_ / 5) & (Y < hh), 4: (np.abs(X) < w_ * .32) & (Y < hh)}[k] & (Y > 0); img[m] = C(c); m2 = m & (X < -w_ * .12); img[m2] = C(l); k == 0 and img.__setitem__(np.hypot(X, Y - w_ / 2) < w_ * .16, C('5c3c3c')); x += w_ + int(rr.integers(4, 10))
            box(img, x0, y, x1, y + 6, '6c4840'); box(img, x0, y, x1, y + 2, 'c0906c'); box(img, x0, y + 6, x1, y + 12, '4c3040', .5)
    for x in (0, 236, 474, 708): box(img, x, 0, x + 12, H, '5c3c3c'); box(img, x, 0, x + 3, H, '946850')
    for s_ in (-1, 1): m = (np.abs(YY - 4 - np.abs(XX - 360) * .0 - (np.abs(XX - 360)) * .16) < 7) & (s_ * (XX - 360) > 0); img[m] = C('5c3c3c'); m = (np.abs(YY - 0 - np.abs(XX - 360) * .16) < 2) & (s_ * (XX - 360) > 0); img[m] = C('946850')
    finish(img, 'pattern_loft', .7, .16)


def far_cooling_yard():
    img = sky((0, '2c3c70'), (.3, '50609c'), (.55, '9484b0'), (.72, 'dca8a8'), (.82, 'f4c8a0'), (1, '8c7c9c')); low.stars(img, 40, 70, 5); works(img, 40, 196, '5c5c8c'); smoke(img, 106, 74, '8c84ac', .5)
    m = YY > 176; n = noise(H, W, 9, 2, 4); br = (np.floor(YY / 10) + np.floor((XX + 12 * (np.floor(YY / 10) % 2)) / 24)); img[m] = ramp(clamp(.4 + .14 * np.sin(br * 5) + .3 * (n - .5)), [(0, '5c5480'), (1, '94849c')])[m]; img[(YY > 176) & ((YY % 10 < 1.5) | ((XX + 12 * (np.floor(YY / 10) % 2)) % 24 < 1.5))] = C('50487c'); box(img, 0, 172, W, 178, 'ac9cac')
    box(img, 296, 100, 424, H, '4c4878'); d = np.hypot(XX - 360, (YY - 130) * 1.1); s = ramp(YY / H, [(0, '9484b0'), (.7, 'f4c8a0'), (1, 'f8dcb0')]); g = ((d < 48) & (YY < 130)) | ((np.abs(XX - 360) < 48) & (YY >= 130)); img[g] = s[g]; img[((d < 54) & (d >= 48) & (YY < 130))] = C('ac9cac'); box(img, 290, 94, 430, 102, 'ac9cac')                                    # the gate, and through it one sees where they would come from
    for x in (316, 338, 360, 382, 404): m = (np.abs(XX - x) < 2) & g; img[m] = C('4c4878')
    [glow(img, x, 118, 40, 'ffd890', .5) for x in (282, 438)]; [box(img, x - 6, 108, x + 6, 126, 'ffe8a8') for x in (282, 438)]; finish(img, 'cooling_yard', .5, .12)


def ship_in(img, im, x, y, wide, tilt): moor.paste(img, im, x, y, wide, tilt, .04)


def hall(ships=True):
    """The hall. In the middle the furnace, to the left our ship and to the right the white one, both up to their bellies in sand. Without ships there is room for what stills need."""
    n, f = noise(H, W, 60, 3, 4), noise(H, W, 6, 2, 8); r = np.hypot((XX - 360) / 1.5, YY - 150); img = ramp(clamp(.92 - r / 330 + .14 * (n - .5) + .06 * (f - .5)), [(0, '3c2c50'), (.4, '74506c'), (.7, 'b87c6c'), (1, 'f4c488')])
    for x in (8, 128, 236, 484, 592, 712): box(img, x - 7, 0, x + 7, H, '5c4060'); box(img, x - 7, 0, x - 3, H, '9c6c70')
    for y in (18, 34): box(img, 0, y, W, y + 5, '5c4060')
    for x in range(0, W, 32): m = np.abs(YY - 26 - 8 * np.sign(np.sin(XX * np.pi / 32)) * (1 - np.abs((XX % 32) / 16 - 1) * 2) * .9) < 1.6; img[m] = C('5c4060'); break
    m = (np.abs(XX - 360) < 84 - (YY - 40) * -.16) & (YY > 40); img[m] = ramp(clamp(.62 - np.abs(XX - 344) / 150 + .3 * (f - .5)), [(0, '3c2c48'), (.5, '6c5068'), (1, 'a88488')])[m]                                       # the furnace: a broad tower with a round mouth
    for y in (52, 92, 214): box(img, 262 if y > 60 else 268, y, 458 if y > 60 else 452, y + 9, '4c3850'); [box(img, x, y + 3, x + 4, y + 6, 'd8a868') for x in range(274, 450, 18)]
    box(img, 318, 0, 402, 44, '5c4460'); box(img, 318, 0, 330, 44, '8c6c78'); d = np.hypot((XX - 360), (YY - 156) * 1.05); img[d < 52] = C('3c2840'); q = d < 45; img[q] = ramp(clamp(1 - d / 50 + .3 * (n - .4)), [(0, 'f08030'), (.4, 'ffb848'), (.8, 'ffe890'), (1, 'fffbe0')])[q]; glow(img, 360, 156, 120, 'ffb050', .34)
    if not ships: return img
    ship_in(img, moor.ours(), 142, 142, 264, -3); ship_in(img, moor.hers(), 580, 138, 282, 3)
    for x, w_ in ((142, 132), (580, 138)):                                    # the moulds: a frame of iron round a bed of sand
        n2 = noise(H, W, 7, 2, 3); m = (np.abs(XX - x) < w_) & (YY > 172 + 4 * np.sin(XX / 14)); img[m] = ramp(clamp(.7 - (YY - 170) / 90 + .3 * (n2 - .5)), [(0, '84604c'), (1, 'e4bc88')])[m]; box(img, x - w_ - 6, 192, x + w_ + 6, 236, '4c3850'); box(img, x - w_ - 6, 192, x + w_ + 6, 197, '9c7c84'); [box(img, a, 206, a + 5, 211, 'c8a078') for a in range(x - w_ + 6, x + w_ - 4, 26)]
    return img


def far_furnace(): finish(hall(), 'furnace', .5, .10)


# ---------------------------------------------------------------- what stands there

def lump(seed, k=1.):
    """Slag as it breaks out of a ladle: flat plates that lie across each other, with sharp edges, and between them it still glows."""
    def paint(c):
        r = np.random.default_rng(seed); c.hull((0, 9, -1), slab(19, 9, 9, 5), 'hot', R=rot('z', 4))
        for x, y, z, w_, h_, t in ((-14, 7, 3, 13, 7, 14), (13, 6, 4, 14, 6, -10), (-3, 17, 1, 14, 6, -18), (9, 21, -2, 10, 7, 24), (-8, 27, -3, 8, 6, 36), (1, 5, 9, 10, 5, 6)): q = r.uniform(-6, 6); c.hull((x, y, z), slab(w_, h_, 8, 3.4), ('slag', 'slag2')[int(abs(q)) % 2], R=rot('z', t + q) @ rot('y', 12 * np.sign(x)))
        for x, y, X, Y in ((-6, 30, -14, 44), (8, 26, 17, 38), (-20, 9, -29, 18)): spike(c, (x, y, -3), (X, Y, -4), 4.6, 'slag')
    return 66, 50, 14, 8, paint, None


def spoons(seed):
    """A bucket of bent spoons. They were not wrong, only early."""
    def paint(c):
        c.hull((0, 9, 0), drum(9, 9, 18, 11.6), 'castm'); c.tube([(11.6 * np.cos(a), 18, 11.6 * np.sin(a)) for a in np.linspace(0, 6.283, 25)], [1.2], 'steel')
        for i, (x, l, b) in enumerate(((-7, 17, -9), (-2, 22, 6), (3, 19, -5), (7, 15, 9))): P = [(x, 14, 0), (x + b * .2, 14 + l * .6, 1), (x + b, 14 + l, 2)]; c.tube(P, [1.1], 'steel'); c.blob(np.array(P[-1]) + (b * .24, 3, 0), (3.4, 4.8, 1.4), 'blade', R=rot('z', -b * 4))
    return 44, 48, 16, 10, paint, None


def shovel(seed):
    def paint(c): c.tube([(-6, 14, 0), (8, 60, -4)], [1.7], 'pine'); c.tube([(4, 61, -4), (12, 59, -4)], [1.6], 'pine'); c.hull((-8.6, 8, 0), slab(8, 9, 1.4, 2), 'castm', R=rot('z', -16)); [c.blob((x, 3, z), (10, 6, 8), m) for x, z, m in ((-14, 4, 'slag'), (0, 6, 'slag2'), (12, 2, 'slag'))]
    return 48, 68, 16, 9, paint, None


def wagon(seed):
    """A tipping wagon that nobody has pushed for years."""
    def paint(c):
        [(c.blob((x, 6, z), (6, 6, 2), 'castm'), c.blob((x, 6, z + 2), (2, 2, 1), 'brass')) for x in (-14, 14) for z in (-9, 11)]; c.hull((0, 11, 0), slab(23, 2, 10, .6), 'slag2'); c.poly([(-26, 36, 13), (26, 36, 13), (16, 14, 11), (-16, 14, 11)], 'castm', normal=(0, 0, 1)); c.poly([(26, 36, 13), (26, 36, -13), (16, 14, -11), (16, 14, 11)], 'castm', normal=(1, 0, 0)); c.tube([(-26, 36, 13), (26, 36, 13), (26, 36, -13), (-26, 36, -13), (-26, 36, 13)], [1.7], 'steel'); [c.blob((x, 37, z), s, m) for x, z, s, m in ((-14, 2, 9, 'slag'), (2, 0, 11, 'slag2'), (15, 2, 8, 'slag'))]; [c.mark((x, 25, 13.6), -2, 2) for x in np.arange(-19, 20, 6)]
    return 72, 56, 18, 10, paint, None


def rack(seed):
    """Shelves of wood with patterns in them: a wheel, a bell, a cup, a spoon."""
    def paint(c):
        [c.hull((x, 43, 0), slab(2, 43, 9, .3), 'trunk') for x in (-27, 27)]; [c.hull((0, y, 0), slab(27, 1.6, 9, .3), 'pine') for y in (4, 30, 56, 84)]; r = np.random.default_rng(seed)
        for j, y in enumerate((6, 32, 58)):
            for i, x in enumerate((-17, 0, 17)):
                k = (seed * 2 + j * 3 + i * 2) % 5; m = ('pine', 'shave', 'clay')[(i + j + seed) % 3]
                if k == 0: c.hull((x, y + 8, 2), drum(2.4, 8, 18), m, R=rot('x', 90)); c.hull((x, y + 8, 4.6), drum(.8, 2.6, 12), 'trunk', R=rot('x', 90))
                elif k == 1: c.hull((x, y + 8, 2), drum(8, 8, 18, 4), m); c.blob((x, y + 17, 2), 2, m)
                elif k == 2: c.hull((x, y + 5, 2), drum(5, 5, 16, 7), m); c.tube([(x + 6, y + 8, 2), (x + 11, y + 6, 2), (x + 5, y + 2, 2)], [1.2], m)
                elif k == 3: c.tube([(x - 5, y + 2, 3), (x + 3, y + 13, 1)], [1.5], m); c.blob((x + 5, y + 16, 1), (4, 5, 1.6), m, R=rot('z', -35))
                else: c.hull((x, y + 9, 1), slab(6, 9, 2, .5), m); c.blob((x + 3.6, y + 8, 3.6), 1, 'brass')
    return 70, 94, 16, 7, paint, None


def bench(seed):
    """A workbench with a plane on it and shavings all round."""
    def paint(c):
        c.hull((0, 24, 0), slab(29, 2.4, 12, .5), 'pine'); [c.hull((x, 11, z), slab(2.4, 11, 2.4, .4), 'trunk') for x in (-24, 24) for z in (-8, 9)]; c.hull((0, 7, 0), slab(23, 1.2, 9, .3), 'trunk'); c.hull((-7, 29.4, 2), slab(12, 3, 4.6, .8), 'leather'); c.tube([(-15, 32, 2), (-17, 37, 2), (-13, 38, 2)], [1.8], 'leather'); c.poly([(-5, 31, 5), (-1, 39, 5), (-1, 39, -1), (-5, 31, -1)], 'steel'); curl(c, np.array([4., 27, 6]), np.eye(3), 4.4); curl(c, np.array([14., 27, 3]), np.eye(3), 5, a0=1); curl(c, np.array([-16., 0, 12]), np.eye(3), 5, a0=2); curl(c, np.array([10., 0, 13]), np.eye(3), 6)
    return 72, 48, 20, 12, paint, None


def rib(seed):
    """Two ribs of a ship, made of wood. Something large was meant to become of them."""
    def paint(c): [c.tube(bezier([(-8 + 12 * i, 0, 6 * i), (-32 + 12 * i, 34, 6 * i), (-20 + 12 * i, 78, 6 * i), (14 + 12 * i, 92, 6 * i)], 19), [3.8, 3.2], ('pine', 'trunk')[i]) for i in (1, 0)]; [c.tube([a, b], [1.5], 'pine') for a, b in (((-21, 24, 0), (-9, 24, 8)), ((-22, 48, 0), (-10, 48, 8)), ((-10, 78, 0), (2, 78, 8)))]
    return 76, 102, 14, 6, paint, None


def bags(seed):
    def paint(c): [(c.hull((x, y, z), slab(14, 6.4, 9, 5), ('sackc', 'sackc2')[(i + seed) % 2]), c.tube([(x - 9, y - 4, z + 9), (x - 9, y + 4, z + 9)], [.8], 'hemp')) for i, (x, y, z) in enumerate(((-15, 6, 0), (15, 6, 1), (0, 18, 0), (-28, 6, -3) if seed % 2 else (28, 6, -3)))]
    return 88, 32, 14, 9, paint, None


def trough(seed):
    """A mould of iron full of sand, with the hollow of a bell in it."""
    def paint(c): c.hull((0, 8, 0), slab(26, 8, 15, .8), 'castm'); c.hull((0, 16, 0), slab(23, 1, 12.4, .4), 'sackc'); c.blob((0, 17.4, 0), (11, .7, 8), 'sackc2'); [c.tube([(x, 9, 15), (x, 15, 17), (x + 6 * np.sign(x), 15, 15)], [1.3], 'brass') for x in (-17, 17)]; [c.mark((x, 4, 15.4), 2, 2) for x in np.arange(-22, 23, 5.5)]
    return 66, 30, 18, 14, paint, None


def rake(seed):
    def paint(c): c.tube([(-10, 0, 3), (5, 62, -4)], [1.6], 'pine'); c.tube([(-4, 62, -4), (15, 60, -4)], [1.8], 'pine'); [c.tube([(x, 61.4 - .1 * x, -4), (x + .6, 69 - .1 * x, -4)], [1.], 'trunk') for x in (-3, 1, 5, 9, 13)]
    return 40, 72, 14, 8, paint, None


def anvil(seed):
    """An anvil on a block of wood, and the hammer that somebody left behind."""
    def paint(c):
        c.hull((0, 12, 0), drum(12, 13, 20, 12), 'trunk'); [c.tube([(13 * np.cos(a), y, 13 * np.sin(a)) for a in np.linspace(0, 6.283, 25)], [1.4], 'castm') for y in (6, 19)]
        c.hull((0, 27, 0), slab(11, 3, 7, .8), 'castm'); c.hull((0, 34, 0), slab(6, 5, 5, .8), 'castm'); c.hull((1, 43, 0), slab(17, 5, 7, .8), 'castm'); c.tube([(-14, 44, 0), (-31, 47, 0)], [6, 1.4], 'castm'); c.tube([(-8, 50, 3), (15, 52, -2)], [1.6], 'pine'); c.hull((-10, 51.6, 3), slab(3.4, 3.4, 6, .7), 'steel')
    return 72, 60, 18, 10, paint, None


def ingots(seed):
    """Bars of iron, stacked crosswise and still warm at their ends."""
    def paint(c):
        for j in range(4):
            for i in (-1, 0, 1):
                if j == 3 and i == 1: continue
                if j % 2: c.hull((11 * i, 5 + 9 * j, 0), slab(4.6, 4, 15, 1), 'castm')
                else: c.hull((0, 5 + 9 * j, 10 * i), slab(20, 4, 4.2, 1), 'castm'); c.hull((-19, 5 + 9 * j, 10 * i), slab(1.6, 3, 3.2, .8), 'hot' if (i + j) % 2 else 'castm')
    return 60, 50, 20, 12, paint, None


low.PLACES |= {
    'slag_heap': ('a898b0', 'ccb8bc', '342840', 'b8a4b4', [(lump, 40, .96, 1), (wagon, 164, .62, 1), (lump, 268, .30, 4), (lump, 462, .34, 5), (spoons, 566, .72, 1), (shovel, 622, .60, 1), (lump, 690, .96, 2)]),
    'pattern_loft': ('a89098', 'ccb8a8', '3c2838', 'b8a4a4', [(rack, 40, .92, 1), (rib, 150, .60, 1), (bench, 606, .74, 1), (rack, 696, .92, 2)]),
    'cooling_yard': ('8488b4', 'b0a4c0', '2c2848', 'a498bc', [(ingots, 36, .96, 1), (bags, 132, .64, 1), (trough, 252, .36, 1), (trough, 476, .36, 2), (rake, 588, .66, 1), (bags, 640, .80, 2), (anvil, 706, .92, 1)]),
    'furnace': ('a07c84', 'd0a898', '342438', 'b8989c', [(anvil, 30, 1., 1), (ingots, 116, .52, 1), (trough, 644, .62, 1), (bags, 712, .92, 1)]),
}


# ---------------------------------------------------------------- floors

def floor_slag(g):
    """Gravel of slag, and between the heaps a way that many carts have worn."""
    pick, u, v = g['pick'], g['u'], g['v']; a, b = np.floor(u / 7 + .5 * (np.floor(v / 9) % 2)), np.floor(v / 9); t = np.random.default_rng(3).random((400, 400))[b.astype(int) % 400, a.astype(int) % 400]; way = np.exp(-((v - 122) / 46) ** 2); img = pick(.18 + .20 * t + .22 * (g['mid_'] - .4) + .40 * way * (.8 + .4 * g['fine']) + .12 * g['pool'], '4c3c54', '6c5468', '8c7078', 'b0908c', 'd4b4a0', 'ecd0b0')
    for k in (100, 146): m = np.abs(v - k - 3 * np.sin(u / 40)) < 3.4; img[m] = img[m] * .86
    m = (t > .985) & (way < .4); img[m] = C('fca848'); return img


def floor_boards(g):
    pick, u, v = g['pick'], g['u'], g['v']; row = np.floor(v / 21); t = np.random.default_rng(3).random((60, 90)); col = np.floor(u / 120 + .37 * (row % 3)); q = t[row.astype(int) % 60, col.astype(int) % 90]; gr = noise(v.shape[0] * 3, v.shape[1], 7, 3, 8)[::3]; img = pick(.36 + .22 * q + .28 * (gr - .5) + .22 * g['pool'], '6c4840', '8c6048', 'b08058', 'd0a470', 'ecc890'); e = np.minimum(v % 21, 21 - v % 21); img[e < 1] = C('543438'); x = (u / 120 + .37 * (row % 3)) % 1; img[np.minimum(x, 1 - x) * 120 < .9] = C('543438')
    r = np.random.default_rng(9)
    for _ in range(46): a, b, s = r.uniform(-260, 260), r.choice((r.uniform(70, 90), r.uniform(156, 250))), r.uniform(2.4, 4.6); d = np.hypot(u - a, (v - b) * .7); img[(np.abs(d - s) < .9) & (u - a > -s * .5)] = C('fce4a8')
    return img


def floor_sand(g):
    """Raked sand. At the back there are hollows, each the size of a ship that has not come home."""
    pick, u, v = g['pick'], g['u'], g['v']; w = np.sin((v + 5 * np.sin(u / 60)) / 3.2); img = pick(.50 + .12 * w + .14 * (g['fine'] - .5) + .16 * (g['big'] - .5) + .16 * g['pool'], '6c6084', '8c7c98', 'b09ca8', 'd0bcb4', 'ecdcc4')
    for i in range(7):
        a = (i - 3) * 118; d = np.hypot((u - a) / 46, (v - 224) / 26); m = d < 1; img[m] = pick(.34 + .3 * clamp((v - 224) / 40 + .5) + .1 * (g['fine'] - .5), '5c5480', '7c7094', 'a490a8')[m]; img[(np.abs(d - 1.04) < .06) & (v > 224)] = C('ecdcc4')
    return img


CHANNEL = ((-250, 96), (-120, 96), (-70, 150), (70, 150), (120, 96), (250, 96))
def runs(u, v):
    """How far it is to the nearest channel: from the furnace straight forward, then to both sides, and along the front."""
    d = np.full(u.shape, 1e9); S = [((0, 420), (0, 176)), ((0, 176), (-150, 176)), ((0, 176), (150, 176)), ((-150, 176), (-300, 260)), ((150, 176), (300, 260)), ((-150, 176), (-190, 84)), ((150, 176), (190, 84)), ((-190, 84), (190, 84))]
    for a, b in S: p, q = np.array(a, float), np.array(b, float); e = q - p; t = clamp(((u - p[0]) * e[0] + (v - p[1]) * e[1]) / (e @ e)); d = np.minimum(d, np.hypot(u - p[0] - t * e[0], v - p[1] - t * e[1]))
    return d


def floor_hall(g):
    pick, u, v = g['pick'], g['u'], g['v']; row = np.floor(v / 30); a = u / 44 + .5 * (row % 2); t = np.random.default_rng(3).random((60, 90))[row.astype(int) % 60, np.floor(a).astype(int) % 90]; img = pick(.34 + .22 * t + .22 * (g['fine'] - .5) + .26 * g['pool'], '4c3850', '6c5060', '907070', 'b8948c', 'dcbca0'); x, y = np.minimum(a % 1, 1 - a % 1) * 44, np.minimum(v % 30, 30 - v % 30); img[(x < .9) | (y < 1.2)] = C('443048'); d = runs(u, v); img[d < 9] = C('a08484'); img[d < 6.4] = C('30203c'); m = d < 5; img[m] = pick(.4 + .5 * (g['fine'] - .3), '3c2840', '4c3448', '5c4050')[m]; return img


def lava():
    """The light that runs in the channels. It is a layer of its own, so that the game can let it in."""
    h, w = low.GH // 2, W // 2; yh = (low.HORIZON - low.G0) / 2; yy, xx = np.mgrid[0:h, 0:w].astype(float); d = 40 / (yy - yh); d = np.where(yy > yh + 1, d, 40.); u, v = (xx - w / 2) * d, d * 112; q = runs(u, v); f = noise(h, w, 6, 3, 4); q = np.where((yy > yh + 3) & (yy < 60), q, 99); img = ramp(clamp(1 - q / 7 + .5 * (f - .5)), [(0, 'f07828'), (.4, 'ffac40'), (.8, 'ffe080'), (1, 'fff8d0')]); al = np.where(q < 5.2, 1., .50 * np.exp(-((q - 5) / 9) ** 2)); al = np.where(q > 40, 0, al); img[q >= 5.2] = C('ff9838')
    save('furnace_lava', clamp(np.kron(img, np.ones((2, 2, 1)))), np.kron(al, np.ones((2, 2))), quant=8)


def heaps(s, r, a, b):
    for x, rx, ry in ((10, 104, 66), (712, 112, 72), (118, 60, 30), (606, 64, 32)): s.heap(x, 206, rx, ry, [(0, a), (.6, b), (1, 'c0a4a0')], int(x))


low.FLOORS |= dict(slag_heap=floor_slag, pattern_loft=floor_boards, cooling_yard=floor_sand, furnace=floor_hall)
low.FRONTS |= dict.fromkeys(('slag_heap', 'pattern_loft', 'cooling_yard', 'furnace'), heaps)
low.NEAR |= dict(slag_heap=('3c2c44', '6c5464'), pattern_loft=('5c3c40', 'a07860'), cooling_yard=('3c3860', '6c6488'), furnace=('3c2840', '745064'))
low.RAYS |= dict(slag_heap=('ffe8b8', 90, -30, 50, 11), pattern_loft=('fff0c0', 88, -24, 36, 9), cooling_yard=('ffd8a0', 90, -30, 50, 11), furnace=('ffc070', 90, -40, 44, 11))
SHADE = dict(slag_heap='7c6880', pattern_loft='7c5c5c', cooling_yard='6c6490', furnace='745464'); ALL = tuple(SHADE)


def ground(place): keep = low.PLACES[place]; low.PLACES[place] = (*keep[:2], SHADE[place], *keep[3:]); low.ground(place); low.PLACES[place] = keep


if __name__ == '__main__':
    a = sys.argv[1:]
    for p in [x for x in a if x in ALL] or ALL:
        for t in [x for x in a if x not in ALL] or ['far', 'mid', 'ground', 'near', 'rays']: globals()['far_' + p]() if t == 'far' else ground(p) if t == 'ground' else getattr(low, t)(p)
        p == 'furnace' and lava()
