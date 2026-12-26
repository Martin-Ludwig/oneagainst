"""Paints the layers of the two places on the rounds: python3 art/scene_rounds.py [place] [layer]

corner   the yard of a bakery with two doors and two signs, in blue rain at dusk; the light of both doors lies on the stones
caves    a hall of violet stone with pipes like an organ; crystal grows at its sides only, so the middle belongs to whoever sings there

Every road is there twice. The muddy one is another floor (corner_mud_ground), the dark one only another light: tint the layers with DARK."""
import sys
import numpy as np
import scene_low as low
from cavern import CAVE, crystal
from clock import disc, drum
from oven import MATS as BAKERY
from raster import bezier, crag, rot, slab
from scene import C, W, clamp, noise, over, ramp, save
from scene_august import gauss
from scene_low import H, XX, YY, finish, glow, sky, soft
from snow import hexc, line

low.SEA = BAKERY | CAVE
low.SCRIPT = 'scene_rounds.py'
DARK = (.50, .48, .66)      # the caves without lamps


# ---------------------------------------------------------------- what is far away

def roofs(img, base, seed, col, roof, haze, hc, big=1., gap=None):
    r = np.random.default_rng(seed); x = -10.
    while x < W + 20:
        w = r.uniform(26, 44) * big; h = r.uniform(24, 46) * big; c, d = C(col) * (1 - haze) + hc * haze, C(roof) * (1 - haze) + hc * haze
        if not gap or abs(x + w / 2 - gap[0]) > gap[1]:
            m = (XX > x) & (XX < x + w) & (YY < base) & (YY > base - h); img[m] = c; t = np.abs(XX - x - w / 2) / (w * .60); q = (t < 1) & (YY > base - h - 20 * big * (1 - t)) & (YY < base - h + 2); img[q] = d; img[q & (np.floor((YY + 2 * np.floor(XX / 4) % 2) / 3) % 2 == 0)] = d * .93
            if r.random() < .6: a = x + w * .72; img[(np.abs(XX - a) < 2.4 * big) & (YY < base - h - 4) & (YY > base - h - 20 * big)] = d * .85
            for i in range(int(r.integers(1, 4))): a, b = x + w * r.uniform(.2, .8), base - h * r.uniform(.3, .8); img[(np.abs(XX - a) < 1.8 * big) & (np.abs(YY - b) < 2.8 * big)] = C('ffd890') if r.random() < .6 else c * .8
        x += w + r.uniform(-2, 5)


def bakery(img, x, y, s):
    """One house with two of everything, except for the oven: two doors, two signs, two lamps, and one chimney."""
    w, h = 92 * s, 66 * s; wall = C('9c90a8'); m = (np.abs(XX - x) < w) & (YY < y) & (YY > y - h); br = noise(H, W, 7, 2, 12); img[m] = (wall * (.90 + .18 * br)[..., None])[m]
    for a in np.linspace(-1, 1, 9): img[(np.abs(XX - x - a * w) < 1.6 * s) & (YY < y) & (YY > y - h)] = C('64546c')                                   # timber
    for b in (0, .52, 1.): img[(np.abs(XX - x) < w) & (np.abs(YY - y + h * b) < 1.7 * s)] = C('64546c')
    t = np.abs(XX - x) / (w * 1.10); q = (t < 1) & (YY < y - h + 3 * s) & (YY > y - h - 40 * s * np.minimum(1, (1 - t) * 3)); tile = np.floor((XX + 4 * (np.floor(YY / 4) % 2)) / 8) * 7 + np.floor(YY / 4) * 13; img[q] = (C('5c5480') * (.86 + .22 * (np.sin(tile * 12.9) * .5 + .5))[..., None])[q]; img[q & (YY % 4 < 1)] *= .86
    c = (np.abs(XX - x - 12 * s) < 8 * s) & (YY < y - h - 28 * s) & (YY > y - h - 62 * s); img[c] = C('74647c'); img[(np.abs(XX - x - 12 * s) < 10 * s) & (np.abs(YY - y + h + 62 * s) < 2.4 * s)] = C('8c7c90')
    for i in range(5): glow(img, x + 14 * s + 7 * i, y - h - 70 * s - 9 * i, 9 + 4 * i, 'c8c8dc', .15)                                                 # the new one is at work
    for k, d in enumerate((-1, 1)):
        dx = x + d * 46 * s; glow(img, dx, y - 20 * s, 60 * s, 'ffb860', .36); door = (np.abs(XX - dx) < 12 * s) & (YY < y) & (YY > y - 40 * s) & ((np.hypot(XX - dx, YY - y + 28 * s) < 12.4 * s) | (YY > y - 28 * s)); img[door] = ramp(clamp((y - YY) / (40 * s)), [(0, 'ffc870'), (.6, 'ffe8a8'), (1, 'fff4c8')])[door]
        rim = (np.abs(XX - dx) < 15 * s) & (YY < y) & (YY > y - 44 * s) & ((np.hypot(XX - dx, YY - y + 28 * s) < 15.4 * s) | (YY > y - 28 * s)) & ~door; img[rim] = C('5c4860')
        hx = dx - d * 4 * s                                                                                                                              # a baker in each, with a tall hat
        for (cx, cy, rx, ry) in ((hx, y - 9 * s, 6.4 * s, 10 * s), (hx, y - 21 * s, 4.4 * s, 4.6 * s), (hx, y - 28.6 * s, 5.4 * s, 4 * s)): img[door & (((XX - cx) / rx) ** 2 + ((YY - cy) / ry) ** 2 < 1)] = C('8c5c5c')
        sx = dx + d * 24 * s; img[(np.abs(YY - y + 50 * s) < 1.2) & (XX > min(dx + d * 14 * s, sx + d * 6)) & (XX < max(dx + d * 14 * s, sx + d * 6))] = C('4c3c58'); e = ((XX - sx) / (10 * s)) ** 2 + ((YY - y + 41 * s) / (6.6 * s)) ** 2; img[e < 1.3] = C('5c3c50'); img[e < 1] = C('e8b468' if k else 'dca070'); [img.__setitem__((e < .8) & (np.abs(XX - sx - j * 5 * s + (YY - y + 41 * s) * .4) < .9), C('8c5848')) for j in (-1, 0, 1)]
    wx = (np.abs(XX - x) < 17 * s) & (np.abs(YY - y + 27 * s) < 11 * s); img[wx] = C('f4c888'); img[wx & ((np.abs((XX - x) % (11.3 * s) - 5.6 * s) < .8) | (np.abs(YY - y + 27 * s) < .8))] = C('705870'); [img.__setitem__(((XX - x - a * s) / (4.6 * s)) ** 2 + ((YY - y + 19 * s) / (3 * s)) ** 2 < 1, C('b8784c')) for a in (-11, -2, 8)]


def far_corner():
    img = sky((0, '3c4878'), (.3, '586898'), (.52, '8088b0'), (.68, 'b0a4b8'), (1, '707ca4')); hc = C('8c94b8'); cl = noise(H * 3, W, 120, 5, 61)[::3]; img = over(img, np.broadcast_to(C('4c5884'), img.shape), clamp((cl - .44) * 4) * np.interp(YY, [0, 60, 130, 190], [.8, .7, .3, 0]))
    roofs(img, 186, 5, '707ca8', '5c6898', .55, hc, .8); roofs(img, 200, 8, '6c7098', '50588c', .28, hc, 1.15, (360, 104)); bakery(img, 360, 216, 1.0)
    for x, h in ((96, 74), (624, 80), (40, 60), (690, 64)):                                                                                             # poplars that drip
        y = 222; t = clamp((y - YY) / h); m = (np.abs(XX - x) < 9 * np.sin(np.pi * np.clip(t, .02, 1) ** .7) + 1.4 * (noise(H, W, 6, 2, int(x)) - .5) * 5) & (YY < y) & (YY > y - h); img[m] = (C('3c5474') * (.8 + .5 * noise(H, W, 8, 2, 7))[..., None])[m]
    r = np.random.default_rng(9)
    for _ in range(190): x, y, l = r.uniform(0, W), r.uniform(-10, 214), r.uniform(9, 22); m = (np.abs(XX - x + (YY - y) * .22) < .6) & (YY > y) & (YY < y + l); img[m] = img[m] * .74 + C('c4d4f0') * .26
    finish(img, 'corner', .6, .16)


def pipes(img, xs, top, base, col, haze, hc, w=9, seed=1):
    """Stone that has dripped for so long that it stands there like the pipes of an organ."""
    r = np.random.default_rng(seed)
    for x in xs:
        a = w * r.uniform(.7, 1.3); b = top + r.uniform(-14, 26); t = clamp((base - YY) / (base - b)); wd = a * (.72 + .30 * np.abs(2 * t - 1) ** 1.6 + .05 * np.sin(YY / 5 + x)); u = (XX - x) / wd; m = (np.abs(u) < 1) & (YY < base); c = C(col) * (1 - haze) + hc * haze; img[m] = (c * (.78 + .34 * np.sqrt(np.clip(1 - (u + .35) ** 2, 0, 1)) + .05 * np.sin(YY / 3.4 + x))[..., None])[m]


def far_caves():
    n = noise(H, W, 70, 4, 5); img = ramp(YY / H, [(0, '1c1840'), (.3, '342c64'), (.62, '54509c'), (.72, '5c6cac'), (1, '3c3c78')]); hc = C('5460a4'); glow(img, 360, 176, 170, '7cb8d8', .30); img *= (.86 + .28 * n)[..., None]
    pipes(img, np.arange(150, 580, 23), -40, 205, '544c90', .60, hc, 8, 2); m = (np.abs(XX - 360) < 118 + 14 * np.sin(YY / 17)) & (YY < 214) & (YY > 66 + 24 * np.sin(XX / 21)); img[m] = (ramp(clamp((YY - 60) / 150), [(0, '4c4890'), (.6, '5c74b4'), (1, '78a8c8')]) * (.92 + .14 * n)[..., None])[m]         # the hall goes on behind them, quiet and a little lighter
    pipes(img, (228, 252, 468, 494), -30, 212, '4c4488', .42, hc, 11, 3); pipes(img, (150, 176, 204, 520, 548, 574), -30, 218, '443c7c', .26, hc, 14, 4)
    for i in range(46): r = np.random.default_rng(i + 60); x = r.uniform(0, W); l = r.uniform(16, 78) * (.35 + abs(x - 360) / 360); w = l * r.uniform(.10, .18) + 2; t = clamp(YY / l); m = (np.abs(XX - x) < w * (1 - t) ** .8) & (YY < l); img[m] = (C('2c2658') * (.9 + .35 * clamp((x - XX) / w))[..., None])[m]          # from above
    q = (YY > 208) & (YY < 217) & (np.abs(XX - 360) < 200); img[q] = ramp(clamp((YY - 208) / 9), [(0, 'a4e0e0'), (1, '5c9cb8')])[q]                                                                            # water that lies still, one can hear it
    for x, y, s in ((186, 214, 1.), (560, 216, 1.1), (112, 218, 1.4), (640, 220, 1.5), (236, 212, .6), (500, 212, .62)):
        glow(img, x, y - 14 * s, 34 * s, '60e0d0', .30)
        for d, l in ((-.5, 17), (-.2, 27), (.12, 32), (.4, 21), (.7, 12)): u = (XX - x) - d * (y - YY); t = (y - YY) / (l * s); m = (np.abs(u) < 3 * s * np.minimum(1, (1 - t) * 3)) & (t > 0) & (t < 1); img[m] = np.where((u < 0)[..., None], C('a4f0e0'), C('3ca0a8'))[m]
    finish(img, 'caves', .8, .06)


# ---------------------------------------------------------------- what stands around

def sacks(seed):
    """Flour under a tarpaulin, and next to it the sacks that did not fit under."""
    def paint(c):
        r = np.random.default_rng(seed); c.hull((0, 2, 0), slab(30, 2, 14, .5), 'wood')
        for x, y, z in ((-17, 13, 0), (1, 13, 3), (18, 12, 0), (-8, 29, 0), (10, 28, 1)):
            c.blob((x, y, z), (10.4, 10, 9), 'cloth'); c.hull((x, y - 2, z), slab(9.4, 7.6, 8.4, 4), 'cloth', new=False); [c.tube([(x + 3 * np.cos(a), y + 9, z + 3 * np.sin(a)), (x + 4.6 * np.cos(a), y + 13, z + 4.6 * np.sin(a))], [1.8, 1.4], 'cloth', new=i == 0) for i, a in enumerate(np.arange(6) * 1.05)]; c.tube([(x + 3.6 * np.cos(a), y + 9.4, z + 3.6 * np.sin(a)) for a in np.linspace(0, 6.283, 11)], [.9], 'brown'); [c.mark((x + a, y + b, z + 9), -2) for a, b in ((-3, 0), (-2, 2), (0, 3), (2, 2), (3, 0), (0, 0), (0, -2), (0, -4))]
        c.poly([(-32, 33, 13), (30, 36, 13), (26, 44, -8), (-26, 42, -8)], 'aqua', normal=(0, .9, .4)); c.poly([(-32, 33, 13), (30, 36, 13), (31, 25, 15), (12, 30, 15), (-10, 24, 15), (-33, 22, 15)], 'aqua', normal=(0, .2, 1), new=False)
    return 72, 56, 22, 9, paint, None


def woodpile(seed):
    def paint(c):
        for i in range(5):
            for j in range(6 - (i > 3)): z = 9; x = -25 + 10 * j + 5 * (i % 2); y = 6 + 9 * i; c.hull((x, y, 0), [((0, 0, s), 13) for s in (-1, 1)] + [((np.cos(a), np.sin(a), 0), 4.9) for a in np.arange(9) * .698], 'brown', R=rot('z', 13 * (i + j))); c.hull((x, y, 12.6), [((0, 0, s), .9) for s in (-1, 1)] + [((np.cos(a), np.sin(a), 0), 4) for a in np.arange(9) * .698], 'cloth'); [c.mark((x + 2.2 * np.cos(a), y + 2.2 * np.sin(a), 13.6), -1) for a in np.arange(8) * .785]
        for x in (-33, 32): c.tube([(x, 0, 8), (x, 58, 8)], [1.7], 'wood')
        for i in range(8): c.hull((-31 + 9 * i, 58 - .3 * i, 2), slab(4.2, 1.2, 18, .3), 'wood' if i % 2 else 'edge', R=rot('x', 12))
        c.hull((38, 6, 12), drum(6, 9, 14, 8), 'wood'); c.tube([(38, 12, 12), (30, 30, 15)], [1.3], 'edge'); c.hull((28, 34, 15.6), slab(1.6, 4, 6, .6), 'steel', R=rot('z', 22))                                            # a block, and the axe in it
    return 84, 72, 24, 9, paint, None


def barrel(seed):
    """The rain that runs off the roof, and one duck that found it."""
    def paint(c):
        c.hull((0, 15, 0), drum(15, 13, 16, 12), 'wood'); [c.hull((0, y, 0), drum(1.4, 13.9, 18), 'soot') for y in (5, 24)]; [c.tube([(13.4 * np.cos(a), 1, 13.4 * np.sin(a)), (13 * np.cos(a), 29, 13 * np.sin(a))], [.5], 'brown') for a in np.arange(0, 3.2, .45)]; c.hull((0, 30, 0), drum(.8, 11.6, 16), 'wave' if 'wave' in low.SEA else 'aqua')
        c.tube([(-16, 74, -10), (-16, 44, -8), (-7, 38, -2)], [2.4], 'copper'); c.tube([(-7, 38, -2), (-4, 31, 0)], [1.8, 1.2], 'ice'); c.blob((5, 34, 3), (5, 3.6, 3.8), 'sun'); c.blob((8.6, 38.6, 4), 3, 'sun'); c.hull((11.6, 38, 4.6), slab(1.8, .8, 1.4, .3), 'carrot'); c.dot((9.6, 39.6, 7), 1, 2, hexc('201830'))
        for x, z in ((20, 6), (27, -2)): c.hull((x, 5, z), drum(5, 5, 12, 6.6), 'coral'); [c.tube([(x, 9, z), (x + 5 * np.cos(a), 17, z + 5 * np.sin(a))], [1.8, .6], 'green', new=i == 0) for i, a in enumerate(np.arange(5) * 1.26)]                                       # two pots, of course
    return 60, 80, 26, 9, paint, None


def cart():
    """The bread goes out on two wheels, under a cloth."""
    def paint(c):
        for z in (-13, 13): c.tube([np.array([2 + 12 * np.cos(a), 13 + 12 * np.sin(a), z]) for a in np.linspace(0, 6.283, 25)], [1.6], 'soot'); [c.tube([(2, 13, z), (2 + 11 * np.cos(a), 13 + 11 * np.sin(a), z)], [.8], 'wood') for a in np.arange(8) * .785]; c.blob((2, 13, z), 2.6, 'brass')
        c.hull((0, 22, 0), slab(26, 6, 10, .8), 'wood'); [c.mark((x, y, 10.6), -1) for y in (19, 23) for x in range(-25, 26)]; [c.tube([(26, 22, z), (44, 27, z), (52, 25, z)], [1.4], 'wood') for z in (-7, 7)]; c.tube([(-24, 16, 6), (-26, 0, 6)], [1.4], 'wood')
        r = np.random.default_rng(3)
        for i in range(9): x = -20 + 5 * i; c.blob((x, 30 + 2 * (i % 2), 2 + 3 * (i % 3)), (6.4, 4.4, 4.6), 'crust', R=rot('y', 40 * i)); [c.tube([(x - 1 + 2 * k, 34 + 2 * (i % 2), 0 + 3 * (i % 3)), (x + 1 + 2 * k, 34 + 2 * (i % 2), 5 + 3 * (i % 3))], [.6], 'cream') for k in (-1, 1)]
        c.poly([(-27, 40, -10), (0, 42, -10), (-2, 38, 11), (-28, 35, 11)], 'apron', normal=(0, 1, .5)); c.poly([(-28, 35, 11), (-2, 38, 11), (-5, 28, 12.4), (-28, 24, 12.4)], 'apron', normal=(0, .2, 1), new=False)
    return 96, 56, 32, 9, paint, None


def signs():
    """Two signs on one post, and both point to the same door."""
    def paint(c):
        c.tube([(0, 0, 0), (1, 66, 0)], [2.4, 2], 'wood'); c.hull((0, 2, 0), crag(4, 9, 4, 8, 18, .1), 'stone')
        for y, a, m in ((56, 6, 'cream'), (42, -5, 'sun')): K = rot('z', a); o = np.array([10, y, 3]); c.hull(o, slab(16, 5.4, 1.2, .5) + [((.8, .6, 0), 15), ((.8, -.6, 0), 15)], m, R=K); c.blob(o + K @ np.array([-5, 0, 2]), (5, 3, 1.4), 'crust', R=K); line(c, o + K @ np.array([3, 1, 2]), o + K @ np.array([10, 1, 2]), hexc('604058')); line(c, o + K @ np.array([3, -1.6, 2]), o + K @ np.array([8, -1.6, 2]), hexc('604058'))
        c.hull((1, 70, 0), drum(1, 7, 10, 1), 'soot'); c.hull((1, 66, 0), drum(3.4, 3, 8), 'air')
    return 62, 80, 20, 8, paint, (170, 110, 50)


def aprons():
    """Two aprons on one line, and it rains."""
    def paint(c):
        for x in (-34, 34): c.tube([(x, 0, 0), (x, 58, 0)], [1.7], 'wood')
        c.tube([(x, 56 - 5 * (1 - (x / 34) ** 2), 0) for x in np.linspace(-34, 34, 15)], [.6], 'cream')
        for x, m in ((-14, 'apron'), (14, 'wool')):
            y = 50.4; c.poly([(x - 6, y, 1), (x + 6, y, 1), (x + 11, y - 14, 2), (x + 10, y - 32, 1), (x - 10, y - 32, 1), (x - 11, y - 14, 2)], m, normal=(.1, .1, 1)); c.hull((x, y - 20, 2.4), slab(5, 4, .5, .2), m); [c.tube([(x + s * 6, y - 1, 1), (x + s * 6, y + 4, 1)], [1.1], 'wood') for s in (-1, 1)]; [c.blob((x + s * 6, y - 37, 1), .9, 'ice') for s in (-1, 0, 1)]
    return 80, 66, 18, 8, paint, None


def cluster(seed, tall=60):
    """Crystal, and the smaller ones lean on the larger."""
    def paint(c):
        r = np.random.default_rng(seed); c.hull((0, 4, 0), crag(seed, 24, 9, 16, 24, .12), 'rock')
        for i in range(9): x = r.uniform(-17, 17); l = tall * (1 - abs(x) / 26) * r.uniform(.6, 1.); K = rot('z', -x * 1.5 + r.normal(0, 5)) @ rot('x', r.uniform(-8, 18)); crystal(c, (x, 4, r.uniform(-8, 9)), K, l, 3 + l * .07, ('crystal', 'crystal2')[i % 2])
    return 74, tall + 16, 30, 9, paint, (60, 170, 160)


def spire(seed, tall):
    """Stone from below, one ring of lime for every hundred years."""
    def paint(c):
        r = np.random.default_rng(seed); y = 0; w = tall * .24
        while y < tall: h = r.uniform(5, 9); k = 1 - (y / tall) ** 1.2; c.hull((r.normal(0, .7), y + h * .5, 0), drum(h * .6, max(w * k + 2, 2), 13, max(w * k, 1.4)), 'rock', R=rot('y', 20 * y)); y += h
        c.hull((w, 4, 6), crag(seed + 1, w * .8, 6, 8, 18, .12), 'rock'); c.hull((-w * .9, 3, 8), crag(seed + 2, w * .6, 4, 7, 18, .12), 'rock')
    return tall * .72 + 24, tall + 10, 22, 9, paint, None


def chimes():
    """What the bats have hung up, and every night one of them is out of tune."""
    def paint(c):
        for x in (-28, 28): c.tube([(x, 0, 0), (x * .92, 56, 0)], [1.8, 1.4], 'wood'); c.hull((x, 2, 0), crag(6, 7, 4, 7, 16, .1), 'rock')
        c.tube([(-32, 55, 0), (32, 57, 0)], [1.7], 'wood')
        for i in range(8): x = -23 + 6.4 * i; l = 12 + 3.6 * i; c.tube([(x, 55, 0), (x, 49, 0)], [.5], 'cream'); K = rot('z', 180 + (6 if i == 5 else 0)); crystal(c, (x, 49, 0), K, l, 2.2, ('crystal', 'crystal2')[i % 2])
        c.tube([(33, 30, 4), (33, 44, 4)], [.8], 'wood'); c.blob((33, 45, 4), 2.6, 'cream')
    return 78, 66, 18, 9, paint, (50, 140, 130)


def lamppost(seed):
    """Somebody has put lamps along the path and asks for quiet."""
    def paint(c):
        c.tube([(0, 0, 0), (0, 44, 0), (8, 50, 0)], [1.8, 1.4], 'wood'); c.tube([(8, 50, 0), (8, 45, 0)], [.6], 'soot'); c.hull((8, 43, 0), drum(1, 5, 10, 2), 'brass'); c.hull((8, 37, 0), drum(5, 3.8, 8, 4.4), 'air'); c.hull((8, 31, 0), drum(1, 4.6, 10), 'brass'); c.hull((0, 2, 2), crag(seed, 9, 4, 7, 16, .1), 'rock')
        c.hull((-8, 25, 2), slab(8, 6, 1, .3), 'cloth', R=rot('z', 5)); c.blob((-10, 26, 3.4), (2, 3, .8), 'brown'); c.tube([(-5, 21, 3.4), (-5, 27, 3.4)], [1], 'brown')                                             # a finger on two lips, as far as one can carve
    return 46, 60, 20, 8, paint, (190, 120, 50)


def sorted_(seed):
    """Pebbles, sorted by size, and after them the silence, sorted by size too."""
    def paint(c):
        x = -26
        for i in range(6): s = 9 - 1.35 * i; c.hull((x, s * .7, 2), crag(seed + i, s, s * .72, s, 18, .1), 'rock'); i < 3 and c.hull((x, s * 1.75, 2), crag(seed + i + 9, s * .7, s * .5, s * .7, 18, .1), 'dusk'); x += s * 2 + 1
    return 70, 26, 20, 8, paint, None


low.PLACES |= {   # near and far air, darkest tone, tone in the shade, then what stands where
    'corner': ('6c7cac', 'a4a8c8', '1c2448', '8c94c0', [(barrel, 50, .90, 1), (woodpile, 682, .88, 2), (cart, 126, .66), (sacks, 612, .62, 3), (signs, 196, .48), (sacks, 90, .46, 5), (aprons, 560, .42), (barrel, 640, .42, 2), (signs, 508, .30), (woodpile, 236, .30, 4)]),
    'caves': ('4c4c8c', '6880b0', '14102c', '6c68a8', [(cluster, 34, .92, 1, 82), (cluster, 690, .90, 2, 88), (spire, 104, .74, 3, 78), (lamppost, 634, .68, 4), (chimes, 146, .54), (cluster, 588, .52, 5, 58), (sorted_, 684, .60, 6), (spire, 208, .42, 7, 88), (spire, 530, .40, 8, 96), (cluster, 232, .32, 9, 48), (lamppost, 176, .36, 2), (cluster, 494, .28, 11, 42)]),
}


# ---------------------------------------------------------------- the ground: g holds what low.ground has measured

def floor_corner(g, mud=False):
    pick, u, v = g['pick'], g['u'], g['v']; t, a, b, row, col = g['tiles'](11, 12, .5); img = pick(.22 + .42 * t + .24 * (g['fine'] - .5) + .24 * g['pool'], '3c4468', '505880', '6c7498', '8c90b0', 'acb0c8'); img[np.minimum(a, b) < 1.1] = C('343a5c'); w = noise(g['h'] * 3, g['w'], 44, 4, 23)[::3]
    m = w > .55; ref = pick(clamp((g['yy'] - g['yh']) / 80), 'a4a8c4', '8490b8', '6478a8', '4c6498'); img[m] = img[m] * .35 + ref[m] * .65; img[(w > .543) & (w <= .55)] = C('a8b4d0')
    for x in (-52, 52): k = np.exp(-(((u - x) / 20) ** 2)) * np.interp(g['yy'], [g['yh'], g['yh'] + 14, g['yh'] + 90], [.9, .55, .0]) * (.55 + .45 * m); img = img + k[..., None] * C('ffb050') * .62                    # both doors shine out into the yard
    r = np.random.default_rng(5)
    for _ in range(26): x, y = r.uniform(-150, 150), r.uniform(60, 330); q = np.hypot((u - x) / 7, (v - y) / 16); img[(np.abs(q - 1) < .10) | (np.abs(q - .5) < .10)] = C('c0d0ec')                                # rings of rain
    if mud:
        q = noise(g['h'] * 3, g['w'], 62, 4, 41)[::3] + .16 * g['pool']; m = q > .47; z = pick(.35 + .5 * (g['mid_'] - .5) + .4 * (g['fine'] - .4), '3c2c34', '543c3c', '745448', '94705c', 'b89478'); img[m] = z[m]; img[(q > .455) & (q <= .47)] = C('a48874')
        for x0 in (-46, 40): c = x0 + 8 * np.sin(v / 70); [img.__setitem__(m & (np.abs(u - c - d) < 3), C('4c3438')) for d in (-9, 9)]; [img.__setitem__(m & (np.abs(u - c - d - 3.4) < .8), C('b89478')) for d in (-9, 9)]                         # the wheels of the van went through here
        w2 = noise(g['h'] * 3, g['w'], 30, 3, 77)[::3] > .64; img[m & w2] = (img * .3 + ref * .6)[m & w2]
    return img


def floor_caves(g):
    pick, u, v = g['pick'], g['u'], g['v']; big = noise(g['h'] * 3, g['w'], 66, 4, 31)[::3]; img = pick(.30 + .5 * (big - .5) + .30 * (g['mid_'] - .5) + .22 * (g['fine'] - .5) + .34 * g['pool'], '2c2858', '3c3870', '504c8c', '6864a4', '8480bc'); q = big + .3 * (g['mid_'] - .5); img[np.abs((q * 9) % 1 - .5) < .05] = C('343064')
    p = noise(g['h'] * 3, g['w'], 54, 4, 91)[::3] + .12 * clamp(np.abs(u) / 160) - .14 * g['pool']; m = p > .60; img[m] = pick(clamp((g['yy'] - g['yh']) / 80), '9ce4e0', '6cc0cc', '4c94b4', '3c6c9c')[m]; img[(p > .588) & (p <= .60)] = C('8c94c8')                                    # water with crystal in it
    path = np.abs(u - 14 * np.sin(v / 80)) < 26; img[path & ~m] = img[path & ~m] * 1.08 + .015; return img


low.FLOORS |= {'corner': floor_corner, 'caves': floor_caves, 'corner_mud': lambda g: floor_corner(g, True)}
low.PLACES['corner_mud'] = low.PLACES['corner']


def front(s, r, a, b):
    for x, rx, ry in ((6, 100, 66), (714, 106, 72), (110, 58, 28), (608, 64, 32)): s.heap(x, 206, rx, ry, [(0, a), (.6, b), (1, '8ce0d8' if a == '1c1844' else 'b0b8dc')], int(x))


low.FRONTS |= dict.fromkeys(('corner', 'caves'), front)
low.NEAR |= {'corner': ('28305c', '5c6898'), 'caves': ('1c1844', '4c4888')}
low.RAYS |= {'corner': ('ffc880', 90, 96, -160, 20), 'caves': ('90e8e0', 90, -16, 46, 12)}
FAR = dict(corner=far_corner, caves=far_caves)

if __name__ == '__main__':
    for p in [a for a in sys.argv[1:] if a in FAR] or FAR:
        for t in [a for a in sys.argv[1:] if a not in FAR] or ['far', 'mid', 'ground', 'near', 'rays']: FAR[p]() if t == 'far' else getattr(low, t)(p)
        if p == 'corner' and not set(sys.argv[1:]) & {'far', 'mid', 'near', 'rays'}: low.ground('corner_mud')
