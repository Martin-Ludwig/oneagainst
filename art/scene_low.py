"""Paints the layers of the five places on Low Tide, where a sea used to be: python3 art/scene_low.py [place] [layer]

moss     the forest on the sea floor: green light from above, as if there was still water
quarry   empty harbours in steps down a slope, clean and bright in the evening
lake     the last water, frozen, below the northern lights
mast     a deck above the clouds, with the masts of an old fleet around it
bath     the lowest place of all: wet sand, boats on stilts and a lighthouse far away
"""
import sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import xbr
import raster
from scipy.ndimage import gaussian_filter as gf
import clock, depth
from clock import R, disc, drum
from depth import HORIZON, write
from raster import Canvas, bezier, crag, hexc, rot, slab
from scene import C, W, blur, clamp, noise, over, ramp, save
from scene_cinder import Sheet
from tide import SEA as BASE, leaf, ring

SEA = BASE | {'deepleaf': (R('0c3830', '1c5c44', '3c8854', '78b464'), .1, .1)}
SCRIPT = 'scene_low.py'                         # scene_case.py paints with these tools too and fills the tables with its own places
FLOORS, FRONTS = {}, {}

G0, GH, H = 216, 270, 300                       # where the ground begins, how high its picture is, and that of the sky
YY, XX = np.mgrid[0:H, 0:W].astype(float)


def sky(*stops): return ramp(YY / H, list(stops))


def put(img, m, col): img[m] = col if np.ndim(col) == 1 else col[m]


def soft(edge, w=1.5): return clamp(edge / w)


def stars(img, n, low, seed=3):
    r = np.random.default_rng(seed)
    for _ in range(n): x, y = r.uniform(0, W), r.uniform(0, low); img[(abs(XX - x) < 1.1) & (abs(YY - y) < 1.1)] += .7 * (1 - y / low) * r.uniform(.4, 1)


def ship(img, x, y, s, col, tilt=0., masts=2, sail=None):
    """The outline of an old ship with its keel at y, s times as large."""
    a = np.radians(tilt); u = ((XX - x) * np.cos(a) + (YY - y) * np.sin(a)) / s; v = (-(XX - x) * np.sin(a) + (YY - y) * np.cos(a)) / s; rise = 5 * np.abs(u / 30) ** 2.4
    hull = (v < 0) & (v > -13 - rise) & (np.abs(u) < 30 - (v + 13).clip(0) * .8 * (u > 0) + 0 * v) & (np.abs(u) < 22 - v * .7); m = hull.copy()
    for i in range(masts):
        q = (i - (masts - 1) / 2) * 20; top = -52 + 7 * abs(i - (masts - 1) / 2); m |= (np.abs(u - q) < .9) & (v < -12) & (v > top) | (np.abs(v - top - 10) < .7) & (np.abs(u - q) < 9) | (np.abs(v - top - 22) < .7) & (np.abs(u - q) < 11)
        if sail is not None: w = (v > top + 10) & (v < top + 21) & (np.abs(u - q) < 9 + 1.6 * np.sin((v - top - 10) / 11 * np.pi)); img[w] = sail
    img[m] = col; rim = hull & (v < -11.6 - rise); img[rim] = col * 1.6 + .04


def lighthouse(img, x, foot, s, col, lamp):
    t = (foot - YY) / s; w = 4.6 - t * .05; m = (np.abs(XX - x) < w * s) & (t > 0) & (t < 44); stripe = (t // 9 % 2 == 0); img[m] = np.where(stripe[..., None], col, col * .62 + C('a04040') * .3)[m]
    img[(np.abs(XX - x) < 6 * s) & (np.abs(t - 45) < 1.2)] = col * .5; img[(np.abs(XX - x) < 3 * s) & (t >= 46) & (t < 52)] = lamp; img[(np.abs(XX - x) < (4.6 - (t - 52) * .8) * s) & (t >= 52) & (t < 57)] = col * .5


def glow(img, x, y, r, col, k): img += (np.exp(-(((XX - x) / r) ** 2 + ((YY - y) / r) ** 2)) * k)[..., None] * C(col)


def finish(img, name, soften=.8, calm=.22):
    img = img * (1 - calm * np.exp(-(((XX - 360) / 200) ** 2 + ((YY - 180) / 90) ** 2)))[..., None]     # a rest behind the fighters
    img = blur(clamp(img), soften); img = np.concatenate([np.repeat(img[:1], 20, 0), img]); save(name + '_far', clamp(img), np.ones(img.shape[:2]), scale=2, quant=5, colours=160)


# ---------------------------------------------------------------- what is far away

def far_moss():
    img = sky((0, '0c3040'), (.25, '1c5c5c'), (.5, '4c9474'), (.68, 'a8cc84'), (.76, 'e4e8a0'), (1, '3c7050')); glow(img, 400, 170, 150, 'ffffb0', .22); r = np.random.default_rng(5)
    for row, (n, col, base, wide, haze) in enumerate(((17, '6ca47c', 236, 5, .5), (11, '3c7c68', 246, 9, .3), (8, '1c5450', 262, 15, .1))):       # trunks in the mist, one row before the other
        for i in range(n):
            x = (i + r.uniform(.1, .9)) * W / n; w = wide * r.uniform(.6, 1.2); lean = r.normal(0, .06)
            if row == 2 and 230 < x < 520: continue
            c = x + lean * (base - YY) + 3 * np.sin(YY / 31 + i); ww = w * (1 + 1.6 * clamp((YY - base + 40) / 60) ** 2 + .9 * clamp((70 - YY) / 90)); m = np.abs(XX - c) < ww
            v = clamp(.5 + .4 * (XX - c) / ww + .3 * (noise(H, W, 9, 2, i) - .5)); img = np.where((m & (YY < base + 20))[..., None], C(col) * (.75 + .5 * v[..., None]), img)
        tuft = noise(H, W, 46 - 8 * row, 4, 30 + row); roof = clamp((tuft - .34 - (YY - 16 - 16 * (2 - row)) / 150) * 9); v = clamp(.4 + 6 * (tuft - np.roll(tuft, (-5, 5), (0, 1)))); img = over(img, C(col) * (.7 + .7 * v[..., None]), roof)
        if row == 0: ship(img, 214, 238, 1.5, C('4c8c74'), -13, 2); ship(img, 540, 240, 1.1, C('5c9878'), 9, 2)
    for x0, y0, x1, y1 in ((120, 60, 250, 74), (470, 52, 610, 82)):                                                                                # nets between the crowns
        t = clamp((XX - x0) / (x1 - x0)); s = y0 + (y1 - y0) * t + 40 * np.sin(t * np.pi); m = (XX > x0) & (XX < x1) & (YY < s) & (YY > s - 26 * np.sin(t * np.pi)); g = ((XX + YY) % 9 < 1.4) | ((XX - YY) % 9 < 1.4) | (np.abs(YY - s) < 1.4); img = over(img, np.broadcast_to(C('1c4c48'), img.shape), (m & g) * .7)
    finish(img, 'moss')


def far_quarry():
    img = sky((0, '384c8c'), (.25, '7c74a8'), (.48, 'dc9c94'), (.64, 'fccc94'), (.74, 'fff0b8'), (1, 'c89470')); glow(img, 520, 196, 110, 'fff0a0', .3)
    cl = noise(H * 3, W, 110, 5, 12)[::3]; img = over(img, np.broadcast_to(C('ffdcb0'), img.shape), clamp((cl - .54) * 5) * np.interp(YY, [10, 60, 160, 190], [.1, .5, .5, 0]))
    for base, col, seed in ((206, 'c08c94', 3), (218, '9c7484', 4)): h = noise(H, W, 70, 3, seed)[0:1] * 34 - 14; img = over(img, C(col) * (1 + .1 * noise(H, W, 20, 2, seed)[..., None]), soft(YY - base + h + 6))
    for x, s in ((130, .95), (592, 1.1), (438, .55)):                                                                                              # cranes that wait for the sea
        col = C('5c4c6c') * (1.3 - .3 * s); f = 190; img[(np.abs(XX - x) < 2.4 * s) & (YY < f) & (YY > f - 92 * s)] = col; d = -1 if x > 300 else 1; t = (XX - x) * d / s
        arm = np.abs(YY - (f - 88 * s) + t * .24 * s) < 1.8 * s; img[arm & (t > -16) & (t < 58)] = col; img[(np.abs(t - 54) < .7) & (YY > f - 98 * s) & (YY < f - 52 * s)] = col; img[(np.abs(t + 13) < 6) & (np.abs(YY - f + 78 * s) < 6 * s)] = col
    side = 34 * np.abs((XX - 360) / 360) ** 1.4
    for row in range(5):                                                                                                                           # basins like empty swimming baths, step by step down to the middle
        top = 174 + row * 12 + .6 * row ** 2 - side * (1.5 - .25 * row); hgt = 14 + 2 * row; wide = 62 + 15 * row; k = row / 4; u = (XX + 31 * row) % wide / wide; q = YY - top; wall = (q > 0) & (YY < 246); lip = wall & (q < 2)
        inside = (u > .1) & (u < .9) & (q > 3) & (q < hgt); img[wall] = C('dcae94') * (1 - .22 * k); tile = (XX % 6 < 1) | (np.floor(q) % 5 == 0); img[inside] = np.where(tile[..., None], C('98c4c0'), C('6ca4b0') * (1 - .16 * k) + .10 * u[..., None])[inside]; img[lip] = C('fff0cc') * (1 - .06 * k)
        lad = inside & (np.abs(u - .24) < .04) & ((np.abs(np.abs(u - .24) - .032) < .011) | (np.floor(q) % 4 == 1)); img[lad] = C('6c5468')
    finish(img, 'quarry')


def far_lake():
    img = sky((0, '08102c'), (.3, '102450'), (.55, '205078'), (.7, '6ca4b8'), (.76, 'b8dce0'), (1, '3c6c98')); stars(img, 150, 170)
    for k, (y, a, col) in enumerate(((66, 26, '40f0b0'), (96, 20, '50c8f0'), (48, 22, 'b070f0'))):                                                 # the northern lights
        c = y + a * np.sin(XX / 74 + k * 2) + 7 * np.sin(XX / 23 + k); d = c - YY; v = np.where(d > 0, np.exp(-d / 34), np.exp(d / 5)) * (.6 + .4 * np.sin(XX / 5.5 + 3 * np.sin(XX / 31 + k))) * (.6 + .4 * np.sin(XX / 120 + k)); img += .55 * v[..., None] * C(col)
    peak = np.min([224 - 74 * q + np.abs(XX - a) * s + 5 * np.sin(XX / 7 + a) for a, q, s in ((30, .9, .7), (110, .6, .9), (190, .35, .8), (560, .5, .9), (640, 1, .75), (712, .7, .8), (470, .25, .8))], 0)
    v = clamp(.45 + 1.4 * (noise(H, W, 26, 3, 8) - .5) + .25 * np.sign(np.sin(XX / 13 + YY / 24))); img = over(img, ramp(v, [(0, '28487c'), (.5, '5488b4'), (1, 'c8ecf4')]), soft(YY - peak)); r = np.random.default_rng(2)
    ship(img, 250, 226, .8, C('38547c'), 6, 2, C('88b0c8')); ship(img, 505, 228, 1.1, C('2c4870'), -9, 3, C('7ca4c4')); ship(img, 372, 224, .45, C('4c6c90'), 0, 2)
    m = YY > 222; f = np.flipud(img)[(H - 222 * 2):] if False else img[np.clip(444 - YY.astype(int), 0, H - 1), XX.astype(int)]; img[m] = (f * .62 + C('60a0c0') * .30)[m]; img = over(img, np.broadcast_to(C('d8f4f8'), img.shape), np.exp(-((YY - 222) / 5) ** 2) * .6)
    finish(img, 'lake')


def far_mast():
    img = sky((0, '141430'), (.3, '2c2c58'), (.52, '54508c'), (.66, '9484a8'), (.74, 'ecc09c'), (1, '3c3c68')); glow(img, 180, 214, 120, 'ffb070', .3)
    big = noise(H * 2, W, 130, 5, 31)[::2]; v = clamp(.45 + 7 * (big - np.roll(big, (6, -5), (0, 1)))); img = over(img, ramp(v, [(0, '1c1c40'), (.5, '3c3c6c'), (1, '7c78a8')]), clamp((big - .44) * 6) * np.interp(YY, [0, 90, 150], [1, .8, 0])); r = np.random.default_rng(9)
    for x, y0, seed in ((92, 60, 1), (604, 40, 2), (520, 74, 5)):                                                                                  # lightning on its way to work
        q = np.random.default_rng(seed); px, py = x, y0
        while py < 206:
            nx, ny = px + q.normal(0, 9), py + 11; t = clamp((YY - py) / (ny - py)); d = np.abs(XX - px - (nx - px) * t); s = (YY >= py) & (YY < ny); img += (np.exp(-(d / 7) ** 2) * s * .3)[..., None] * C('b0a0ff'); img[s & (d < 1.1)] = C('fff4c0'); px, py = nx, ny
    for x, top, s in ((52, 66, 1.3), (150, 118, .8), (246, 142, .6), (430, 138, .6), (548, 104, .9), (664, 58, 1.4), (340, 158, .45)):              # the masts of the fleet
        c = C('4c4470') * (1.35 - .35 * s) ; img[(np.abs(XX - x) < 2.2 * s) & (YY > top)] = c
        for i, w in enumerate((17, 23, 28)):
            y = top + (14 + 26 * i) * s; img[(np.abs(YY - y) < 1.1 * s) & (np.abs(XX - x) < w * s)] = c
            if (int(x) + i) % 3: u = (XX - x) / (w * s); m = (YY > y) & (YY < y + 20 * s + 3 * s * np.cos(u * 3)) & (np.abs(u) < .88) & (noise(H, W, 9, 2, i + int(x)) > .36); img[m] = (C('8c80a4') * (1.1 - .3 * s) + .10 * u[..., None])[m]
        img[(np.abs(YY - top - 5 * s) < 3 * s) & (np.abs(XX - x) < 5 * s)] = c * .8
    for y, h, k, seed in ((198, 26, 'c8a8b8', 14), (212, 22, '8c80ac', 15), (226, 18, '5c5890', 16)):                                                  # clouds as far as one can see, and all of them below
        n = noise(H, W, 44, 4, seed); top = y - h * (n[150:151] - .4) * 2; lit = clamp(1 - (YY - top) / 22); img = over(img, C(k) * (.72 + .5 * lit[..., None]) + .10 * (n[..., None] - .5), soft(YY - top, 3))
    finish(img, 'mast')


def far_bath():
    img = sky((0, '1c2454'), (.26, '4c4484'), (.48, 'a86c94'), (.62, 'f0a088'), (.72, 'ffe0a0'), (1, '9c7c80')); stars(img, 60, 100); glow(img, 118, 150, 90, 'fff0a8', .25)
    cl = noise(H * 3, W, 110, 5, 52)[::3]; img = over(img, np.broadcast_to(C('ffb8a0'), img.shape), clamp((cl - .53) * 5) * np.interp(YY, [10, 70, 150, 185], [.1, .5, .6, 0]))
    for base, col, seed, a in ((204, '8c6c94', 7, 24), (216, 'a8808c', 8, 16)): h = noise(H, W, 90, 3, seed)[0:1]; up = np.abs(XX - 360) / 360 * a; img = over(img, C(col) * (1 + .16 * (noise(H, W, 14, 3, seed)[..., None] - .5)), soft(YY - base + (h - .5) * 14 + up))
    lighthouse(img, 118, 190, 1.05, C('f0dcd0') * .86, C('fffbd0')); ang = np.arctan2(YY - 139, XX - 118); beam = np.exp(-((ang + .06) / .05) ** 2) * (XX > 120) * np.exp(-(XX - 118) / 300); img += .3 * beam[..., None] * C('fff0b0')
    for x, s in ((206, .6), (272, .45), (470, .5), (560, .75), (654, .9)):                                                                       # boats that stand on stilts in the grass
        f = 218 + 4 * s; col = C('5c4468') * (1.2 - .2 * s); ship(img, x, f - 13 * s, .8 * s, col, 0, 1)
        for d in (-12, -4, 4, 12): img[(np.abs(XX - x - d * s) < 1) & (YY > f - 15 * s) & (YY < f + 3)] = col
    r = np.random.default_rng(4); img = over(img, ramp(noise(H, W, 30, 3, 3), [(0, '84647c'), (1, 'd8a890')]), soft(YY - 222, 3))
    finish(img, 'bath')


# ---------------------------------------------------------------- what stands around: one canvas for each thing

def thing(fn, a):
    x, k, *rest = a; big = k * 1.5; w, h, yaw, pitch, paint, extra = fn(*rest); w, h = int(w * big) + 14, int(h * big) + 14
    c = Canvas(w, h, w / 2, 5, yaw=yaw if x < 320 else -yaw, pitch=pitch); c.world = np.eye(3) * big; c.stretched = True; paint(c); c.cut(h - 4); return x, k, c.finish(SEA, front=1, ember=extra)[0], w / 2, h - 5


def post(c, a, b, r, mat='wood'): c.tube([a, b], [r, r * .8], mat)


def tree(seed, tall, anchor=0):
    def paint(c):
        r = np.random.default_rng(seed); pts = bezier([(0, 0, 0), (r.normal(0, 4), tall * .4, 0), (r.normal(0, 8), tall * .75, 0), (r.normal(0, 6), tall, 0)], 9); c.tube(pts, [9, 6.4, 5.4, 4.6], 'bark')
        for i in range(6): t = i * 1.05; c.tube([(0, 12, 0), (10 * np.cos(t), 4, 10 * np.sin(t)), (20 * np.cos(t), 0, 18 * np.sin(t))], [5, 3.4, 1], 'bark')
        for i in range(30): q = pts[-1] + np.array([r.uniform(-34, 34), r.uniform(-16, 8), r.uniform(-14, 14)]); q[1] -= abs(q[0]) * .35; c.blob(q, r.uniform(6, 10), 'deepleaf')
        if anchor: q = np.array([9, tall * .36, 7]); c.tube([q + (0, 9, 0), q + (0, -9, 0)], [1.4], 'dark'); c.tube(bezier([q + (-7, -4, 0), q + (-5, -12, 0), q + (5, -12, 0), q + (7, -4, 0)], 9), [1, 1.7, 1], 'dark'); c.tube([q + (-4, 6, 0), q + (4, 6, 0)], [1.1], 'dark')
    return 90, tall + 26, 24, 8, paint, None


def wreck():
    def paint(c):
        for i in range(8):
            t = i / 7; y = 4 + 26 * t; 
            for s in (-1, 1): c.tube([(-22, y, 11 * s * (.7 + .3 * t)), (6, y + 1, 12 * s * (.7 + .3 * t)), (30 + 8 * t, y + 5 * t, 0)], [2.3], 'bark' if i % 3 else 'wood', new=True)
        c.tube([(32, 2, 0), (42, 38, 0), (52, 48, 0)], [2.4, 2, 1], 'wood'); c.tube([(-6, 20, 0), (-10, 72, 0)], [2.4, 1.6], 'wood'); c.tube([(-9, 58, -14), (-9, 58, 14)], [1.4], 'wood')
        for x, y, z in ((-14, 33, 6), (4, 31, 9), (20, 34, 5), (-20, 30, -4), (12, 30, 10)): c.blob((x, y, z), 5.4, 'leaf')
        for i in range(4): c.tube([(-8 + 6 * i, 30, 12), (-8 + 6 * i, 18 - 3 * (i % 2), 13)], [1.4, .5], 'fresh')
    return 116, 78, 30, 9, paint, None


def coral(seed):
    def paint(c):
        r = np.random.default_rng(seed)
        for i in range(7): x, h, z = r.uniform(-12, 12), r.uniform(16, 32), r.uniform(-6, 6); p = [(x * .4, 0, z * .5), (x * .9, h * .5, z), (x * 1.2, h, z)]; c.tube(p, [2.6, 2], 'coral' if i % 3 else 'cream'); c.blob(p[-1], 2.8, 'coral' if i % 3 else 'cream', new=False)
    return 40, 36, 20, 10, paint, None


def crane(tall):
    def paint(c):
        for x, z in ((-7, -7), (-7, 7), (7, -7), (7, 7)): post(c, (x, 0, z), (x * .5, tall, z * .5), 1.8, 'red')
        for i in range(5): y = tall * i / 5; q = 7 - 3.5 * i / 5; c.tube([(-q, y, q), (q, y + tall / 5, q)], [1.1], 'red')
        c.hull((0, tall + 5, 0), slab(8, 5, 8, 1), 'cream'); c.tube([(-22, tall + 11, 0), (0, tall + 11, 0), (52, tall + 24, 0)], [2.4, 2.4, 1.7], 'red'); c.tube([(0, tall + 28, 0), (0, tall + 10, 0)], [1.8], 'red'); c.tube([(0, tall + 28, 0), (52, tall + 24, 0)], [.8], 'dark'); c.hull((-20, tall + 7, 0), slab(6, 5, 5, 1), 'dark')
        c.tube([(48, tall + 23, 0), (48, tall - 14, 0)], [.7], 'dark'); c.hull((48, tall - 21, 0), slab(7, 5.4, 6, 1), 'stone')
    return 112, tall + 34, 20, 8, paint, None


def blocks(seed):
    def paint(c):
        for i, (x, y, z, r) in enumerate(((-13, 8, 0, 9), (8, 7, 4, 8.4), (-4, 23, 0, 7.4), (24, 5, 2, 5.4))): c.hull((x, y, z), slab(r, r * .86, r * .9, 1.6), ('stone', 'sand', 'stone', 'dark')[i], R=rot('y', 14 * i - seed * 9))
        c.hull((-4, 31, 0), slab(8, .8, 6, .3), 'leaf')
    return 76, 36, 24, 9, paint, None


def buoyed(sign):
    def paint(c):
        post(c, (0, 0, 0), (0, 38, 0), 1.7)
        if sign: c.hull((1, 30, 0), slab(1.2, 7, 14, .6), 'cream'); [c.tube([(2.6, 33 - 4 * i, -9), (2.6, 33 - 4 * i, 9 - 5 * (i == 2))], [.8], 'navy') for i in range(3)]
        else: [c.blob((2, 27 + 8 * np.cos(t * .2618), 8 * np.sin(t * .2618)), 2.7, 'red' if (t // 3) % 2 else 'white', new=t % 3 == 0) for t in range(24)]
    return 40, 42, 48, 7, paint, None


def floe(seed):
    def paint(c):
        r = np.random.default_rng(seed)
        for i in range(6): x, z, h = r.uniform(-20, 20), r.uniform(-9, 9), r.uniform(16, 42) * (1 - abs(i - 2.5) * .12); R0 = rot('z', -x * .8 + r.normal(0, 5)); w = r.uniform(5, 8); c.hull((x, h * .42, z), [(rot('y', a) @ np.array([1, .22, 0]), w) for a in np.arange(5) * 72 + r.uniform(0, 70)] + [((0, 1, 0), h * .58), ((0, -1, 0), h * .5)], 'ice' if i % 2 else 'deep', R=R0)
        for i in range(4): c.blob((r.uniform(-24, 24), 1, r.uniform(2, 10)), (9, 4, 6), 'snow')
    return 72, 50, 24, 9, paint, None


def iced():
    def paint(c):
        for i in range(7):
            t = i / 6; y = 2 + 24 * t
            for s in (-1, 1): c.tube([(-30, y + 3, 12 * s * (.7 + .3 * t)), (4, y, 13 * s * (.7 + .3 * t)), (30 + 9 * t, y + 6 * t, 0)], [2.7], 'navy' if i != 5 else 'cream')
        for x, h in ((-18, 74), (10, 86)):
            c.tube([(x, 24, 0), (x - 3, h, 0)], [2.2, 1.4], 'wood'); c.tube([(x - 2, h - 14, -17), (x - 2, h - 14, 17)], [1.4], 'wood')
            for j in range(5): z = -14 + 7 * j; c.tube([(x - 2, h - 15, z), (x - 6, h - 28, z), (x - 2, h - 40 + 4 * (j % 2), z)], [2.6, 3.4, 2], 'ice' if j % 2 else 'deep', new=j % 2 == 0)
        for i in range(9): c.tube([(-28 + 7 * i, 27, 12), (-28 + 7 * i, 18 - 4 * (i % 2), 13)], [1.7, .4], 'ice')
        for i in range(7): c.blob((-36 + 12 * i, 1, 13), (8, 4, 5), 'snow')
    return 116, 92, 26, 8, paint, None


def hole():
    def paint(c):
        for i in range(12): t = i * .5236; c.blob((15 * np.cos(t), 1.4, 11 * np.sin(t)), (4.6, 2.8, 4), 'snow')
        c.hull((0, .4, 0), drum(.6, 13, 16), 'deep'); c.hull((22, 9, -3), slab(6, 1, 6, .3), 'red'); c.hull((28, 16, -3), slab(1, 8, 6, .3), 'red')
        for x, z in ((17, -8), (17, 2), (27, -8), (27, 2)): post(c, (x, 0, z), (x, 9, z), .9)
        c.tube([(16, 12, 0), (0, 25, 0)], [1.1, .6], 'wood'); c.tube([(0, 25, 0), (0, 2, 0)], [.4], 'white')
    return 74, 30, 22, 14, paint, None


def mast(tall, sail):
    def paint(c):
        c.tube([(0, 0, 0), (0, tall, 0)], [3.6, 2.2], 'wood'); 
        for y, w in ((tall * .9, 17), (tall * .55, 23)):
            c.tube([(0, y, -w), (0, y, w)], [1.7], 'wood')
            if sail: [c.tube([(1, y - 1, z), (6, y - 13, z), (1, y - 26 + 3 * (j % 2), z * .95)], [2.6, 3.4, 2.2], 'cream' if j % 3 else 'red', new=j % 3 == 0) for j, z in enumerate(np.linspace(-w * .85, w * .85, int(w / 2.6)))]
        for s in (-1, 1): c.tube([(-1, tall * .92, 2 * s), (-14, 0, 19 * s)], [.7], 'dark')
        c.hull((0, tall * .97, 0), drum(4, 6, 12, 7.4), 'wood')
    return 62, tall + 10, 52, 7, paint, None


def cargo():
    def paint(c):
        for x, z in ((-13, 0), (2, 5)):
            c.hull((x, 6, z), drum(6, 6.2, 12, 7.4), 'wood'); c.hull((x, 18, z), drum(6, 7.4, 12, 6.2), 'wood', new=False)
            for y in (5, 19): c.hull((x, y, z), drum(1, 7.6, 12), 'steel')
        c.hull((18, 7, 0), slab(8, 7, 7, .8), 'sand'); [ring(c, np.array([18, 16 + 2.4 * i, 0]), (1, 0, 0), (0, 0, 1), 6 - .6 * i, 1.4, 'cream', 15) for i in range(2)]
    return 62, 28, 24, 9, paint, None


def lampost():
    def paint(c): post(c, (0, 0, 0), (0, 40, 0), 1.7); c.tube([(0, 40, 0), (9, 42, 0)], [1.2], 'wood'); c.tube([(9, 42, 0), (9, 37, 0)], [.6], 'dark'); c.blob((9, 32, 0), (3.6, 4.4, 3.6), 'spark'); c.hull((9, 37, 0), drum(1, 4.4, 10, 1.6), 'gold'); c.hull((9, 27.4, 0), drum(.9, 3.6, 10), 'gold')
    return 32, 46, 30, 8, paint, (150, 90, 40)


def stilts():
    def paint(c):
        for x in (-20, 0, 18):
            for z in (-6, 6): post(c, (x, 0, z), (x * .9, 24, z), 1.5)
        for i in range(6):
            t = i / 5; y = 22 + 13 * t
            for s in (-1, 1): c.tube([(-24 - 2 * t, y + 1, 9 * s * (.5 + .5 * t)), (2, y, 10 * s * (.5 + .5 * t)), (24 + 8 * t, y + 4 * t, 0)], [2.1], ('navy', 'white', 'red')[min(i // 2, 2)])
        c.hull((-9, 41, 0), slab(8, 6, 6, 1), 'cream'); c.blob((-1, 42, 2), 2, 'spark'); c.hull((-9, 48, 0), slab(9.4, 1.2, 7, .4), 'red'); post(c, (8, 36, 0), (8, 66, 0), 1.3); c.tube([(8, 64, 0), (18, 60, 0), (8, 56, 0)], [1.4, 1, 1.4], 'red')
    return 78, 70, 28, 8, paint, (120, 80, 50)


def buckets():
    def paint(c):
        for i, (x, y, z, m) in enumerate(((-11, 0, 0, 'red'), (3, 0, 4, 'navy'), (16, 0, 0, 'gold'), (-4, 11, 1, 'cream'))): c.hull((x, y + 5, z), drum(5, 4.8, 12, 6.4), m); c.hull((x, y + 10, z), drum(.7, 5.8, 12), 'ice' if i != 3 else 'dark'); c.tube([(x - 6, y + 10, z + 1), (x - 4, y + 5, z + 6), (x + 4, y + 5, z + 6), (x + 6, y + 10, z + 1)], [.7], 'white')
    return 52, 26, 24, 10, paint, None


def townsman(kind):
    """Somebody with a bucket and, of course, a hat."""
    def paint(c):
        coat, hat = (('navy', 'gold'), ('red', 'navy'), ('leaf', 'cream'), ('coral', 'dark'))[kind]; small = (1, 1.1, .74, 1.04)[kind]; f = lambda *v: np.array(v, float) * small
        for s in (-1, 1): c.tube([f(0, 9, 3 * s), f(0, 1.4, 3.4 * s)], [2.6, 2.4], 'dark')
        c.tube([f(0, 8, 0), f(0, 22, 0)], [7, 5.4], coat); c.blob(f(1, 29, 0), 5.8 * small, 'skin'); c.hull(f(.4, 32.6, 0), drum(.8, 9 * small, 14), hat); c.hull(f(.4, 36, 0), drum(3 * small, 6 * small, 14, 4.6 * small), hat)
        for s in (-1, 1): c.dot(f(6.2, 29.4, 2.2 * s), 1, 2, hexc('1c1230'))
        for s in (-1, 1): c.tube([f(0, 20, 5 * s), f(6, 14, 6 * s), f(9, 14, 3 * s)], [2.2, 1.8], coat)
        c.hull(f(10, 9, 0), drum(4 * small, 3.6 * small, 12, 4.8 * small), 'cream'); c.hull(f(10, 13, 0), drum(.5, 4.2 * small, 12), 'ice')
    return 34, 42, 24, 8, paint, None


PLACES = {   # near and far air, darkest tone, tone in the shade, then what stands where
    'moss': ('2c6c5c', '84b484', '0c2830', 'a8c8b0', [(tree, 26, .95, 1, 116, 1), (tree, 704, .9, 2, 112), (tree, 120, .62, 3, 104), (tree, 566, .60, 4, 108, 1), (tree, 214, .36, 5, 92), (tree, 468, .34, 6, 96), (wreck, 630, .52), (wreck, 60, .44), (coral, 172, .46, 3), (coral, 520, .48, 6), (coral, 330, .28, 9)]),
    'quarry': ('8c7088', 'e8b098', '2c2440', 'c8b0b8', [(crane, 40, .80, 78), (crane, 640, .55, 72), (blocks, 676, .86, 1), (blocks, 130, .5, 2), (blocks, 540, .40, 3), (buoyed, 184, .46, 0), (buoyed, 482, .44, 1), (buoyed, 108, .66, 1), (buoyed, 592, .66, 0), (blocks, 300, .28, 4)]),
    'lake': ('284c7c', '7cb0c8', '101c40', '98b8d8', [(iced, 70, .62), (iced, 640, .50), (floe, 14, .92, 1), (floe, 700, .9, 2), (floe, 176, .42, 3), (floe, 500, .40, 4), (floe, 380, .28, 5), (hole, 560, .56), (lampost, 142, .58), (floe, 254, .32, 7)]),
    'mast': ('3c3868', '9484ac', '14142c', '9898c0', [(mast, 44, .84, 130, 1), (mast, 660, .80, 126, 1), (mast, 156, .48, 112, 0), (mast, 540, .46, 116, 1), (cargo, 110, .72), (cargo, 604, .62), (lampost, 196, .44), (lampost, 470, .44), (cargo, 420, .32)]),
    'bath': ('8c5c78', 'e0a090', '2c1c3c', 'b8a0b0', [(stilts, 40, .86), (stilts, 662, .72), (stilts, 548, .42), (townsman, 146, .50, 0), (townsman, 178, .48, 1), (townsman, 206, .47, 2), (townsman, 470, .48, 3), (townsman, 502, .50, 0), (townsman, 238, .45, 3), (townsman, 584, .56, 2), (buckets, 112, .62), (buckets, 620, .64), (townsman, 440, .46, 1)]),
}


@raster.fine(2)                                                                 # its pixels are those of the screen
def mid(place):
    near, away, dark, shade, all_ = PLACES[place]
    with ProcessPoolExecutor(3) as ex: done = [j.result() for j in [ex.submit(thing, fn, a) for fn, *a in all_]]
    write(place, [(x, k, k, False, depth.misty(img, k, C(near), C(away), C(dark), C(shade), .80, .62), ox, oy) for x, k, img, ox, oy in done], SCRIPT)


# ---------------------------------------------------------------- the ground

def ground(place):
    w, h = W // 2, GH // 2; yh = (HORIZON - G0) / 2; yy, xx = np.mgrid[0:h, 0:w].astype(float); d = 40 / (yy - yh); u, v = (xx - w / 2) * d, d * 112; line = (290 - G0) / 2
    fine, mid_, big = noise(h, w, 5, 3, 43), noise(h, w, 18, 3, 46), noise(h, w, 60, 3, 44); pool = np.exp(-(((xx - w / 2) / 125) ** 2 + ((yy - line + 4) / 24) ** 2)); r = np.random.default_rng(8)
    pick = lambda val, *cs: np.array([C(c) for c in cs])[np.clip((clamp(val) * len(cs)).astype(int), 0, len(cs) - 1)]

    def tiles(size, deep, shift=0.):
        row = np.floor(v / deep); a = u / size + shift * (row % 2); col = np.floor(a); return r.random((500, 300))[row.astype(int) % 500, (col.astype(int) + 150) % 300], np.minimum(a - col, 1 - a + col) * size / d, np.minimum(v / deep - row, 1 - v / deep + row) * deep / d * 1.4, row, col
    if place in FLOORS: img = FLOORS[place](locals())
    elif place == 'moss':
        img = pick(.18 + .5 * fine + .3 * (big - .5) + .24 * pool, '14342c', '1c4c38', '2c6844', '448450', '70a45c', 'a8c874'); sand = clamp((mid_ - .56) * 7); s = pick(.3 + .5 * fine + .2 * pool, '3c4434', '5c5c40', '84784c', 'b49c64'); img = np.where(sand[..., None] > .5, s, img)
        for i in range(7): c = -70 + 24 * i + 8 * np.sin(v / 40 + i * 2) + v * .05 * (i - 3); q = np.abs(u - c) / (2.8 + np.sin(i)); m = q < 1; img[m] = pick(.35 + .5 * (1 - q) + .2 * fine, '20241c', '3c3828', '5c5038', '84704c')[m]     # roots
    elif place == 'quarry':
        t, a, b, *_ = tiles(26, 22, .5); img = pick(.24 + .34 * t + .26 * (fine - .5) + .2 * (big - .5) + .24 * pool, '5c4c60', '7c6870', 'a48c84', 'c8ac94', 'e4ccac'); img[(np.minimum(a, b) < .8)] = C('4c3c54'); edge = (np.minimum(a, b) >= .8) & (np.minimum(a, b) < 1.7) & (d < 6); img[edge] = img[edge] * 1.12 + .02
        k = np.abs(v - 150) < 7; img[k] = pick(np.where((u // 13) % 2 == 0, .9, .1), '9c3c44', 'f0e0c8')[k]                                          # a stripe along the edge of the basin
    elif place == 'lake':
        img = pick(.42 + .6 * (noise(h * 3, w, 70, 3, 44)[::3] - .5) + .26 * (mid_ - .5) + .3 * pool, '1c3c6c', '2c5888', '4478a4', '6c9cc0', '9cc4dc', 'd0ecf4')
        for i, (cx, cy, n) in enumerate(((-40, 210, 7), (62, 330, 6), (10, 120, 5), (-90, 420, 6), (110, 180, 6))):                               # cracks run from where something fell
            for j in range(n):
                g = np.random.default_rng(i * 9 + j); t = g.uniform(0, 6.28); L = g.uniform(30, 90); along = (u - cx) * np.cos(t) + (v - cy) * np.sin(t); off = -(u - cx) * np.sin(t) + (v - cy) * np.cos(t) - 4 * np.sin(along / 9 + j); m = (along > 0) & (along < L) & (np.abs(off) < .7 * d * .9); img[m] = C('e0f8ff')
        snow = noise(h * 3, w, 50, 4, 48)[::3] + .25 * clamp((yy - 74) / 40); img[(snow > .63)] = pick(.5 + .5 * fine, 'a8c8e0', 'd4e8f4', 'f4ffff')[(snow > .63)]
    elif place == 'mast':
        t, a, b, row, col = tiles(15, 150, .0); a2 = (v / 150 + t * 3) % 1; img = pick(.22 + .34 * t + .3 * (noise(h, w, 4, 2, 5) - .5) + .24 * pool + .14 * np.sin(v / 3 + t * 20) * .5, '241c34', '3c2c44', '5c4454', '846460', 'ac8870'); img[a < .8] = C('181428'); nails = (np.abs((v % 150) - 6) < 2.6) & (np.abs(a - 3.4) < 1) & (d < 5); img[nails] = C('b0a0a0')
        wet = noise(h * 3, w, 50, 3, 61)[::3] > .60; img[wet] = img[wet] * .62 + C('8c88c0') * .32
    else:
        img = pick(.26 + .42 * fine + .3 * (big - .5) + .24 * pool + .1 * np.sin(v / 7 + 3 * mid_), '5c4058', '7c5868', 'a07878', 'c49c88', 'e4c4a0'); wet = noise(h * 3, w, 56, 4, 71)[::3] + .08 * pool; m = wet > .57; img[m] = (pick(clamp((yy - yh) / 60), 'f0b898', 'dca098', 'c88c98', 'a47c98', '7c6898', '645c90', '4c5088') * .9)[m]; img[(wet > .555) & (wet <= .57)] = C('4c3450')
    img = xbr.double(img); Y, X = np.mgrid[0:GH, 0:W].astype(float); Y += G0; near, away, dark = (C(c) for c in PLACES[place][:3])
    for fn, x, k, *_ in PLACES[place][4]:                                                                                                          # everything has a shadow
        foot = HORIZON + 78 * k; m = np.exp(-(((X - x - 26 * k) / (54 * k)) ** 2 + ((Y - foot) / (7 * k + 1)) ** 2) * 1.6); img *= (1 - .42 * m)[..., None]
    shade = np.interp(Y, [226, 300, 326, 350, 480], [1, 1, .66, .32, .12])[..., None]; img = clamp(img * (shade + (1 - shade) * dark * .8) + (1 - shade) * dark * .3)
    img = over(img, np.broadcast_to(away, img.shape), np.interp(Y, [222, 266], [.6, 0]))
    s = np.interp(Y, [226, 278, 296], [.6, .5, 0])[..., None]; img = img * (1 - s) + blur(img, 2.8) * s                  # calm behind the fighters
    focus = np.interp(Y, [226, 312, 330, 350, 480], [0, 0, .8, 2, 4]); lv = [img] + [blur(img, k) for k in (1.2, 2.6, 5, 9)]
    save(place + '_ground', clamp(sum(l * clamp(1 - np.abs(focus - i))[..., None] for i, l in enumerate(lv))), clamp((Y - 226) / 3), quant=4, colours=200)


# ---------------------------------------------------------------- in front of the lens, and the light

NEAR = {'moss': ('0c2c28', '2c5c40'), 'quarry': ('2c2038', '6c5060'), 'lake': ('10244c', '4c7ca4'), 'mast': ('100c20', '3c3050'), 'bath': ('2c1c38', '6c4c5c')}
# color, where the light comes from, the first angle and the step to the next
RAYS = {'moss': ('e8ffb0', 96, -30, 50, 11), 'quarry': ('ffe0a0', 176, 18, 130, 7), 'lake': ('90ffe0', 90, -40, 40, 13), 'mast': ('ffc090', 4, 40, -20, 8), 'bath': ('fff0b0', 20, 30, -14, 8)}


def near(place):
    s = Sheet(200); r = np.random.default_rng(12); a, b = NEAR[place]
    if place in FRONTS: FRONTS[place](s, r, a, b)
    elif place in ('moss', 'bath'):                                                                                                                  # weed that grows on both sides
        for i in range(260):
            x = r.random() * W; e = abs(x - W / 2) / (W / 2)
            if r.random() > .06 + .9 * e ** 2: continue
            L = 24 + 84 * e ** 2.2 + 26 * r.random(); lean = r.normal(0, 14) + (W / 2 - x) * .05; t = clamp((200 - s.yy) / L); wd = (1.8 + 2.6 * r.random()) * (1 - t) + .4; s.put((np.abs(s.xx - x - lean * t * t - 3 * np.sin(t * 7 + i)) < wd) & (200 - s.yy < L), C(a) * (1 - .4 * r.random()) + C(b) * .3 * r.random())
    elif place == 'mast':                                                                                                                          # the rail, and ropes down to it
        for x in (-4, 60, 126, 594, 660, 726): s.post(x, 7, 96 + abs(x - 360) * -.06, 200, [(0, a), (.6, b), (1, '8c7088')])
        for y0 in (112, 150): s.put((np.abs(s.yy - y0 - 14 * ((s.xx - 360) / 360) ** 2 * -1) < 4) & (np.abs(s.xx - 360) > 226), ramp(clamp((s.yy - y0) / 30 + .5), [(0, b), (1, a)]))
    else:
        for x, rx, ry in ((14, 96, 74), (708, 104, 82), (118, 60, 34), (604, 66, 38)): s.heap(x, 204, rx, ry, [(0, a), (.6, b), (1, 'a8a0b4' if place == 'quarry' else 'b0dcec')], int(x))
    al = gf(s.al, 4.2); save(place + '_near', clamp(blur(s.img * s.al[..., None], 4.2) / np.maximum(al, .02)[..., None]), clamp(al * 1.05), scale=4)


def rays(place):
    h, w = 90, 180; yy, xx = np.mgrid[0:h, 0:w].astype(float); v = np.zeros((h, w)); col, sx, sy, first, step = RAYS[place]
    ang = np.degrees(np.arctan2(yy - sy, xx - sx)); r = np.random.default_rng(3)
    for i in range(8): a0 = first + i * step; v += r.uniform(.4, 1) * np.exp(-((ang - a0) / r.uniform(1.6, 3.4)) ** 2)
    v *= np.exp(-np.hypot(xx - sx, yy - sy) / 110) * clamp((h - yy) / 34); save(place + '_rays', np.broadcast_to(C(col), (h, w, 3)) * 1., clamp(gf(v, 1.1) * .55))


if __name__ == '__main__':
    places = [a for a in sys.argv[1:] if a in PLACES] or list(PLACES)
    for p in places:
        for t in [a for a in sys.argv[1:] if a not in PLACES] or ['far', 'mid', 'ground', 'near', 'rays']: globals()['far_' + p]() if t == 'far' else globals()[t](p)
