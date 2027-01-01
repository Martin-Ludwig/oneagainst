"""Paints Hush Mountain: python3 art/scene_peak.py [place] [layer]

slope   a quiet slope, and all the bells on it wear socks
cable   in the last gondola, an old cabin of wood above the abyss
huts    on the ridge: a hut as large as a cupboard, and a telescope
ridge   the same ridge at night, with the table on its skis, all the lanterns, and the third hut"""
import sys
import numpy as np
import raster
import scene_low as low
from clock import disc, drum
from mountain import HUSH, cap
from raster import bezier, crag, hexc, lerp, rot, slab
from scene import C, W, blur, clamp, noise, over, ramp, save
from scene_august import snowed
from scene_even import box
from scene_low import H, XX, YY, finish, glow, sky

low.SCRIPT = 'scene_peak.py'
low.SEA = {k: v for k, v in HUSH.items() if k not in low.SEA} | low.SEA
EYE = np.eye(3)


# ---------------------------------------------------------------- what is far away

def mount(img, x, top, wide, lit, shade, seed, foot=230, haze=None, lean=0.):
    """A mountain: one side in the light, the other in the shade, and the edge between them runs down in steps."""
    n = noise(H, W, 34, 4, seed); one = noise(1, W, 18, 3, seed + 1)[0][None, :]; t = clamp((YY - top) / (foot - top)); edge = np.abs(XX - x) / wide; h = top + (foot - top) * edge ** .86 + 15 * (one - .5) * np.minimum(1, edge * 6)
    m = low.soft(YY - h, 1.2) * (YY < H); ridge = x + lean * t * wide + 34 * t * (noise(H, 1, 30, 3, seed + 2) - .5) * 2; side = clamp((ridge - XX) / 3 + .5); gully = clamp((noise(H, W, 15, 3, seed + 3) + .3 * np.sin((XX - x) / (9 + 10 * t) + 3 * n) - .62) * 6) * clamp(t * 3)
    col = C(shade) * (1 - side[..., None]) + C(lit) * side[..., None]; col = col * (1 - .16 * gully[..., None] * side[..., None]) + C(lit) * .20 * (gully * (1 - side))[..., None]
    if haze: k = clamp((t - .35) * 1.3)[..., None] * .85; col = col * (1 - k) + C(haze) * k
    img[:] = over(img, col, m)


def ground_(img, base, amp, seed, lit, shade, wide=120, tilt=0.):
    """A long back of snow."""
    n = noise(1, W, wide, 2, seed)[0][None, :]; h = base - amp * n + tilt * (XX - 360) / 360; v = clamp((YY - h) / 40); img[:] = over(img, C(lit) * (1 - v[..., None]) + C(shade) * v[..., None], low.soft(YY - h, 1.4)); return h[0]


def pines(img, h, xs, col, lite, s=1.):
    for i, x in enumerate(xs):
        y = h[int(np.clip(x, 0, W - 1))] + 3; k = s * (.8 + .4 * ((i * 7) % 5) / 5); t = (y - YY) / (34 * k); w = (1 - t) * 9 * k * (.55 + .45 * ((t * 4) % 1 < .55)); m = (t > 0) & (t < 1) & (np.abs(XX - x) < w); img[m] = C(col); m &= (XX < x - w * .1) & ((t * 4) % 1 < .3); img[m] = C(lite)


def cabin(img, x, y, k, col, lamp='ffd880'):
    """A gondola far away on its rope."""
    box(img, x - 11 * k, y, x + 11 * k, y + 14 * k, col); box(img, x - 12.5 * k, y - 2 * k, x + 12.5 * k, y, col); box(img, x - .8 * k, y - 12 * k, x + .8 * k, y, col); box(img, x - 8 * k, y + 3 * k, x + 8 * k, y + 8 * k, lamp)


def far_slope():
    img = sky((0, '6c94cc'), (.3, '94b4dc'), (.55, 'c4d0e8'), (.72, 'f0dce0'), (1, 'c8d0e8')); glow(img, 560, 60, 150, 'fff4d8', .22)
    mount(img, 610, 96, 230, 'd0d8ec', 'a4b8dc', 12, haze='d8dcec'); mount(img, 60, 112, 210, 'd0d8ec', 'a4b8dc', 5, haze='d8dcec'); mount(img, 392, 22, 300, 'f0f0f8', '8ca4d4', 3, haze='ccd8ec', lean=-.12)
    x, y = 372, 92; box(img, x - 5, y - 6, x + 5, y + 2, '50588c'); img[(YY > y - 11 + np.abs(XX - x) * .8) & (YY < y - 5) & (np.abs(XX - x) < 7)] = C('f8f8ff'); box(img, x - 2, y - 4, x + 2, y - 1, 'ffdc78'); glow(img, x, y - 2, 13, 'ffe08c', .5)                       # the single light up there
    h = ground_(img, 214, 34, 8, 'e0e8f6', 'b0c4e4', 150, 6); pines(img, h, (46, 70, 90, 124, 150, 560, 590, 612, 648, 676, 700), '5c7ca4', 'd8e4f4', 1.05); ground_(img, 232, 18, 9, 'd4e0f2', 'a8bcdc', 90); finish(img, 'slope', .6, .13)


def far_cable():
    """The cabin from inside: boards, brass, and windows all along, for whoever rides wants to see where they would fall."""
    out = sky((0, '5c84c4'), (.3, '90b4dc'), (.52, 'd0dcec'), (.62, 'f4e4e0'), (1, 'b8c8e4')); mount(out, 180, 70, 190, 'e8ecf8', '94acd8', 7, 210, 'd8e0f0'); mount(out, 470, 96, 230, 'dce4f4', '9cb0d8', 9, 214, 'd8e0f0', .1); mount(out, 660, 60, 150, 'e8ecf8', '94acd8', 4, 214, 'd8e0f0')
    n = noise(H, W, 46, 4, 6); m = clamp((n - .40 + (YY - 150) / 90) * 5); out = over(out, C('e4ecf8') * (.82 + .24 * n[..., None]), m)                                       # below them only clouds
    y = 34 + .10 * (XX - 100); out[np.abs(YY - y) < 1.3] = C('48507c'); cabin(out, 268, 34 + .10 * 168 + 12, 1.1, '6c5c80')
    f = noise(H, W, 5, 2, 8); g = noise(H, W, 40, 3, 4); col = np.floor(XX / 24); wall = ramp(clamp(.52 + .10 * np.sin(col * 5) + .16 * (g - .5) + .10 * (f - .5) - .10 * (YY / H)), [(0, '4c3044'), (.5, '8c5c50'), (1, 'c4946c')]); wall[XX % 24 < 1.6] *= .72; img = wall
    for x0, x1 in ((22, 166), (190, 334), (386, 530), (554, 698)):
        c = np.maximum(np.abs(XX - (x0 + x1) / 2) - (x1 - x0) / 2 + 16, 0) ** 2 + np.maximum(np.abs(YY - 98) - 62 + 16, 0) ** 2; img[c < 22 ** 2] = C('5c3844'); img[(c < 20 ** 2) & (YY < 98)] = C('a8785c'); q = c < 16 ** 2; img[q] = out[q]
        sn = q & (YY > 151 + 4 * np.sin(XX / 11) - 5 * np.exp(-((XX - x0 - 24) / 18) ** 2)); img[sn] = C('f0f4fc'); img[q & (np.abs((XX - x0) * .7 + YY - 128) < 5) & (YY < 120)] += .10; box(img, x0 - 5, 160, x1 + 5, 167, 'b88860'); box(img, x0 - 5, 166, x1 + 5, 169, '4c3040')
    for x in (178, 360, 542): box(img, x - 7, 0, x + 7, H, '5c3844'); box(img, x - 7, 0, x - 4, H, '9c6c5c')
    box(img, 0, 14, W, 24, '4c3040'); box(img, 0, 14, W, 17, 'a07860'); box(img, 0, 28, W, 31, 'd8b060'); [box(img, x - 2, 20, x + 2, 30, 'b08848') for x in range(40, 720, 80)]                                         # a rail of brass to hold on to
    for x0, x1 in ((40, 316), (404, 680)): box(img, x0, 182, x1, 196, '9c4c6c' if False else '2c7480'); box(img, x0, 182, x1, 185, '5cb0ac'); box(img, x0, 204, x1, 214, '245c6c'); box(img, x0, 201, x1, 204, '60b8b0'); [box(img, x, 214, x + 6, 232, '4c3040') for x in (x0 + 10, x1 - 16)]
    for x in (122, 148): d = np.hypot((XX - x) / 9, (YY - 202) / 2.4); img[d < 1] = C('1c4c5c')                                                        # two dents in the seat
    finish(img, 'cable', .55, .12)


def far_huts():
    img = sky((0, '40509c'), (.28, '7478bc'), (.5, 'c094c0'), (.64, 'f4b8b0'), (.74, 'ffe0b8'), (1, 'b0a4d0')); glow(img, 170, 196, 130, 'ffe8b0', .30); low.stars(img, 34, 56, 5)
    mount(img, 96, 120, 180, 'e8c4d0', '9488c0', 6, 226, 'e4bccc'); mount(img, 520, 134, 200, 'e0c0d0', '9488c0', 8, 226, 'e4bccc'); mount(img, 676, 84, 170, 'f0d0d4', '8c84c0', 4, 226, 'dcb8cc')
    n = noise(H, W, 52, 4, 15); top = 198 - 26 * (n[150:151] - .4); m = low.soft(YY - top, 4); lit = clamp(1 - (YY - top) / 26); img = over(img, C('a898cc') * (1 - lit[..., None]) + C('fcdcd0') * lit[..., None], m); r = np.random.default_rng(4)                       # a sea of clouds
    for i in range(16): x, y = r.uniform(20, 700), r.uniform(206, 224); abs(x - 360) > 60 and (glow(img, x, y, 7, 'ffe49c', .6), box(img, x - 1.5, y - 1.5, x + 1.5, y + 1.5, 'fff4c8'))                                             # in every place that one knows there is a light on
    finish(img, 'huts', .6, .12)


def far_ridge():
    img = sky((0, '141c4c'), (.3, '24346c'), (.55, '405490'), (.72, '7480b4'), (1, '5464a0')); low.stars(img, 150, 170, 9); d = np.hypot(XX - 118, YY - 58); glow(img, 118, 58, 60, 'c8d8ff', .34); img[d < 19] = C('f4f0dc'); img[np.hypot(XX - 112, YY - 53) < 4] = C('d8d4d0'); img[np.hypot(XX - 125, YY - 65) < 3] = C('d8d4d0')
    mount(img, 640, 74, 220, '98a8d8', '4c5c9c', 5, 230, '6c7cb0'); mount(img, 30, 118, 190, '8c9ccc', '4c5c9c', 8, 230, '6c7cb0'); n = noise(H, W, 50, 4, 15); top = 200 - 22 * (n[150:151] - .4); img = over(img, C('5868a4') + .16 * clamp(1 - (YY - top) / 18)[..., None], low.soft(YY - top, 4)); h = ground_(img, 216, 12, 7, '98a8d8', '6878b4', 170, -8)
    # the third hut stands right behind them, in the middle, and its window is dark
    x, y = 352, 210; box(img, x - 40, y - 62, x + 40, y + 8, '4c3c5c'); [box(img, x - 40, y - 62 + 11 * i, x + 40, y - 60 + 11 * i, '3c2c50') for i in range(1, 7)]; m = (YY > y - 104 + np.abs(XX - x) * .74) & (YY < y - 56) & (np.abs(XX - x) < 54); img[m] = C('b8c8ec'); img[m & (YY > y - 92 + np.abs(XX - x) * .74)] = C('8898cc'); m = (YY > y - 82 + np.abs(XX - x) * .74) & (YY < y - 58) & (np.abs(XX - x) < 36); img[m] = C('4c3c5c')
    box(img, x - 16, y - 44, x + 16, y + 8, '2c2444'); box(img, x - 13, y - 41, x + 13, y + 8, '745468'); box(img, x - 1, y - 41, x + 1, y + 8, '5c4058'); box(img, x + 7, y - 20, x + 10, y - 16, 'e8c060'); box(img, x + 22, y - 40, x + 35, y - 26, '1c1c3c'); box(img, x - 50, y + 4, x + 50, y + 12, 'a8b8e4'); box(img, x + 26, y - 122, x + 36, y - 82, '4c3c5c'); box(img, x + 24, y - 126, x + 38, y - 120, 'b8c8ec')
    finish(img, 'ridge', .6, .10)


# ---------------------------------------------------------------- what stands there

def drift(c, x, y, z, rx, ry, rz, seed=1): c.blob((x, y, z), (rx, ry, rz), 'snowm'); g = np.random.default_rng(seed); [c.blob((x + g.uniform(-.7, .7) * rx, y - .2 * ry, z + g.uniform(.1, .5) * rz), (rx * .42, ry * .7, rz * .5), 'snowm', new=False) for _ in range(3)]


def sock(c, x, y, z, k, a, b, toe=1):
    """A bell that wears a sock: striped, a little too large, with its toe hanging to one side."""
    mats = (a, b)
    for i in range(6): t = i / 5; r = k * (6 + 5.2 * t ** 1.5); c.blob((x, y - k * 3 * i, z), (r, k * 2.6, r), mats[i % 2])
    c.blob((x, y - k * 17.4, z), (k * 12.6, k * 1.9, k * 12.6), a); c.tube(bezier([(x, y + k, z), (x + toe * 3 * k, y + 6 * k, z), (x + toe * 9 * k, y + 5 * k, z + 2), (x + toe * 11 * k, y - 1 * k, z + 3)], 9), [k * 4.4, k * 3.6, k * 3], b); c.blob((x + toe * 11 * k, y - 2 * k, z + 3), k * 3.4, a)


def belfry(seed):
    """A small roof on two beams with a bell below it."""
    def paint(c):
        for x in (-22, 22): c.hull((x, 25, 0), slab(3, 27, 3.4, .6), 'planks'); drift(c, x, 1, 4, 10, 4, 7, seed)
        c.hull((0, 45, 0), slab(23, 2.4, 3, .4), 'planks2'); sock(c, 0, 38, 2, 1.05, *(('teal', 'creamw'), ('mustard', 'plum'), ('plum', 'creamw'))[seed % 3], 1 if seed % 2 else -1)
        for s in (-1, 1): R = rot('z', -30 * s); c.hull((s * 15, 58, 0), slab(19, 1.8, 12, .4), 'planks2', R=R); c.blob((s * 14, 62, 0), (18, 4.4, 12.6), 'snowm', R=R, new=s < 0)
    return 84, 76, 18, 9, paint, None


def fir(seed):
    def paint(c):
        c.tube([(0, 0, 0), (0, 16, 0)], [3.4], 'planks2'); g = np.random.default_rng(seed)
        for i in range(5):
            y, r = 14 + 15 * i, 25 - 4.4 * i; c.hull((0, y + 5, 0), drum(8, r, 9, r * .28), 'firm', R=rot('y', 20 * i)); [c.blob((r * .62 * np.cos(a), y + 3.4, r * .62 * np.sin(a)), (r * .36, 3.4, r * .34), 'snowm', new=k == 0) for k, a in enumerate(np.arange(5) * 1.257 + g.uniform(0, 1))]
        c.blob((0, 90, 0), (4, 6, 4), 'snowm')
    return 60, 98, 20, 8, paint, None


def dug(seed):
    """Where somebody was saved: a hole, a heap beside it, and the shovel."""
    def paint(c): drift(c, -12, 5, 0, 24, 13, 13, seed); c.blob((22, 1, 6), (13, 1.6, 8), 'icedp'); c.tube([(-10, 10, 2), (4, 52, -4)], [1.5], 'planks'); c.tube([(0, 53, -4), (9, 51, -4)], [1.5], 'planks'); c.hull((-13, 9, 3), slab(6.6, 8, 1.4, 1.6), 'metalp', R=rot('z', -18))
    return 80, 60, 16, 10, paint, None


def stone(seed):
    def paint(c): c.hull((0, 9, 0), crag(seed, 21, 13, 12, 18, .16), 'stone'); c.blob((-1, 20, 0), (17, 4.6, 10), 'snowm'); drift(c, 14, 2, 8, 15, 5, 8, seed)
    return 64, 30, 18, 10, paint, None


def seat(seed):
    """A bench out of the cabin, seen from its end, with a pair of skis against it."""
    def paint(c):
        c.hull((0, 18, 0), slab(26, 3.4, 11, 1.6), 'teal'); c.hull((0, 36, -10), slab(26, 13, 2.6, 1.6), 'teal'); [c.mark((x, y, -7), -1, 2) for x in np.arange(-24, 24, .5) for y in (32, 40)]; [c.hull((x, 7, 0), slab(2, 8, 9, .4), 'planks2') for x in (-22, 22)]; c.tube([(-27, 50, -10), (27, 50, -10)], [1.4], 'brass')
        if seed == 1: [(c.hull((17 + 6 * i, 40, 13), slab(1.8, 38, 1, .4), 'mustard', R=rot('z', -7)), c.tube([(21.6 + 6 * i, 76, 13), (22.6 + 6 * i, 82, 15), (22.6 + 6 * i, 85, 19)], [1.8, 1.2], 'mustard')) for i in (0, 1)]
        else: c.hull((4, 27, 0), slab(11, 6.4, 7, 1.6), 'leather'); c.tube([(-2, 33, 0), (-1, 37, 0), (8, 37, 0), (9, 33, 0)], [1.2], 'leather'); c.hull((4, 27, 7.4), slab(2, 1.6, .5, .2), 'brass')
    return 76, 92, 20, 9, paint, None


def tickets(seed=1):
    """The box for the tickets, and a brass bell that nobody rings any more."""
    def paint(c): c.hull((0, 20, 0), slab(3, 20, 3, .5), 'planks2'); c.hull((0, 46, 0), slab(12, 12, 9, 1.4), 'enamel'); c.hull((0, 53, 9), slab(7, 1.2, .6, .2), 'soot'); c.hull((0, 44, 9.2), slab(6, 4, .5, .3), 'creamw'); c.hull((0, 59, 0), slab(13.4, 1.6, 10.4, .5), 'brass'); c.hull((0, 2, 0), slab(9, 2, 8, .6), 'planks')
    return 36, 64, 22, 9, paint, None


def tub(seed=1):
    """A bucket with two fish, for from here one can fish as well."""
    def paint(c): c.hull((0, 9, 0), drum(9, 9, 18, 12), 'metalp'); c.tube([(12 * np.cos(a), 18, 12 * np.sin(a)) for a in np.linspace(0, 6.283, 25)], [1.3], 'metalp'); [(c.tube(bezier([(x, 14, 0), (x + b * .4, 22, 2), (x + b, 27, 2)], 7), [4, 3.4, 1.6], 'teal'), c.tube([(x + b - 3, 32, 2), (x + b, 27, 2), (x + b + 4, 31, 2)], [1.4], 'teal')) for x, b in ((-4, -4), (4, 6))]
    return 40, 38, 18, 10, paint, None


def heap(seed):
    def paint(c): drift(c, 0, 3, 0, 26, 11, 13, seed); drift(c, 16, 2, 7, 16, 7, 9, seed + 1)
    return 70, 20, 18, 10, paint, None


def hut(seed, lit=1):
    """As large as a cupboard: room for one, and a tin."""
    def paint(c):
        c.hull((0, 30, 0), slab(23, 30, 18, .6), 'planks'); [c.mark((x, y, 18.4), -2, 2) for y in range(8, 60, 9) for x in np.arange(-22.6, 22.7, .5)]; [c.mark((23.4, y, z), -2, 2) for y in range(8, 60, 9) for z in np.arange(-17, 17, .5)]
        c.hull((-6, 23, 18.6), slab(10, 23, 1, .5), 'planks2'); c.hull((-6, 23, 19.6), slab(8.4, 21, .6, .4), 'enamel'); c.blob((-.4, 22, 21), 1.6, 'brass'); c.hull((13, 36, 18.6), slab(6, 7, .8, .4), 'creamw'); c.hull((13, 36, 19.2), slab(4.6, 5.6, .6, .2), 'spark' if lit else 'night'); c.tube([(13, 30, 20.2), (13, 42, 20.2)], [.7], 'creamw')
        for s in (-1, 1): R = rot('z', -36 * s); c.hull((s * 13.6, 68, 0), slab(19, 1.8, 24, .4), 'planks2', R=R); c.blob((s * 13, 73, 0), (19, 5, 25), 'snowm', R=R, new=s < 0); c.hull((s * 11, 62, 17), slab(8, 5, .8, .3), 'planks', R=EYE)
        c.tube([(12, 72, -8), (12, 94, -8)], [3.4], 'stone'); c.blob((12, 95, -8), (5, 2.4, 5), 'snowm'); drift(c, -20, 2, 16, 14, 5, 9, 3); drift(c, 22, 2, 14, 17, 6, 10, 4)
        if seed == 2: [c.tube([(-19 + 5 * i, 12, 19 + 2 * i), (-19 + 5 * i, 3, 20 + 2 * i), (-23 + 5 * i, 2.4, 24 + 2 * i)], [2.6, 2.6, 2.4], 'leather') for i in (0, 1)]                              # one pair of boots, for there is only one
    return 84, 104, 24, 9, paint, None


def telescope(seed=1):
    def paint(c):
        P = np.array([0, 38, 0]); [c.tube([P, (x, 0, z)], [1.8, 1.5], 'planks') for x, z in ((-13, 8), (13, 9), (1, -13))]; c.blob(P, 4, 'brass'); a, b = np.array([20., 34, -2]), np.array([-28., 60, 6]); d = b - a
        for t0, t1, r, m in ((0, .34, 3.2, 'brass'), (.28, .66, 4.4, 'enamel'), (.6, 1, 6, 'enamel')): c.tube([a + d * t0, a + d * t1], [r], m)
        for t, r in ((.02, 4), (.32, 5), (.63, 6.4), (.98, 7)): c.tube([a + d * t, a + d * (t + .03)], [r], 'brass')
        c.blob(a + d * .8 + (0, 7, 0), (8, 2.4, 5), 'snowm', R=rot('z', -28)); drift(c, 4, 1, 6, 16, 4, 8, 6)
    return 74, 74, 20, 9, paint, None


def rail(seed):
    """A fence along the edge, with snow on every beam."""
    def paint(c):
        for x in (-28, 0, 28): c.hull((x, 14, 0), slab(2.4, 15, 2.4, .5), 'planks'); c.blob((x, 30, 0), (4, 2.4, 3.6), 'snowm')
        for y in (12, 23): c.hull((0, y, 1), slab(31, 1.6, 1.4, .3), 'planks2'); c.blob((-10, y + 2.4, 1), (17, 1.6, 2.4), 'snowm')
        drift(c, 12, 1, 5, 20, 4, 7, seed)
    return 74, 36, 16, 8, paint, None


def skied(seed=1):
    """The round table, on two skis so that it can come along, with a lantern in the middle and room for all of them."""
    def paint(c):
        for z in (-12, 12): c.tube([(-34, 9, z), (-31, 3, z), (-24, 1.4, z), (30, 1.4, z)], [2.2], 'mustard'); [c.tube([(x, 2, z), (x * .5, 24, z * .5)], [2.2], 'planks2') for x in (-15, 15)]
        c.hull((0, 28, 0), drum(2.6, 34, 30), 'planks'); c.hull((0, 31, 0), drum(.8, 34.6, 30), 'creamw'); [c.hull((x, 34, z), drum(2, 2.4, 14, 3.4), m) for x, z, m in ((-22, 8, 'teal'), (-6, 20, 'plum'), (16, 16, 'mustard'), (25, -4, 'teal'))]; c.tube([(34 * np.cos(a), 29, 34 * np.sin(a)) for a in np.linspace(0, 6.283, 41)], [1], 'planks2')
        lamp(c, 2, 32, -2, 1.1)
    return 80, 62, 22, 14, paint, None


def lamp(c, x, y, z, k=1.):
    q = lambda a, b, d=0.: (x + a * k, y + b * k, z + d * k); c.hull(q(0, 1.6), drum(1.6 * k, 6 * k, 14), 'metalp'); c.blob(q(0, 9), (4.6 * k, 6 * k, 4.6 * k), 'lampy'); [c.tube([q(5.4 * np.cos(a), 3, 5.4 * np.sin(a)), q(5.4 * np.cos(a), 15, 5.4 * np.sin(a))], [.7 * k], 'metalp') for a in (.6, 2.2, 3.8, 5.4)]; c.hull(q(0, 17), drum(2 * k, 6.4 * k, 14, 2.4 * k), 'metalp'); c.tube([q(-3, 19), q(-3.4, 24), q(3.4, 24), q(3, 19)], [.8 * k], 'metalp')


def lanterns(seed):
    """Three lanterns that somebody has put down in the snow."""
    def paint(c): [(drift(c, x, 0, z + 2, 9 * k, 3, 6, seed), lamp(c, x, 1, z, k)) for x, z, k in (((-15, -4, 1.1), (4, 4, 1.35), (20, -2, .95)) if seed % 2 else ((-10, 2, 1.3), (12, -3, 1.1)))]
    return 66, 40, 18, 9, paint, None


low.PLACES |= {
    'slope': ('94acd8', 'bccce8', '2c3c68', 'b0c0e0', [(fir, 34, .98, 1), (belfry, 150, .60, 1), (belfry, 252, .34, 2), (belfry, 474, .36, 3), (dug, 566, .56, 1), (belfry, 650, .74, 5), (fir, 722, .94, 2)]),
    'cable': ('a88c98', 'c8b8c8', '34283c', 'b4a4b0', [(seat, 40, .92, 2), (tickets, 138, .60), (heap, 210, .40, 3), (tub, 520, .52), (heap, 600, .56, 2), (seat, 690, .90, 1)]),
    'huts': ('9c90c8', 'ccb0cc', '2c2850', 'b4a4cc', [(rail, 34, .84, 1), (stone, 140, .60, 6), (telescope, 322, .46), (rail, 480, .34, 2), (hut, 626, .90, 1), (rail, 712, .70, 3)]),
    'ridge': ('5868a8', '7484bc', '141c40', '6c7cb0', [(lanterns, 40, .92, 1), (lanterns, 150, .56, 2), (lanterns, 318, .36, 3), (lanterns, 500, .40, 2), (skied, 640, .72), (lanterns, 716, .98, 1)]),
}


# ---------------------------------------------------------------- floors

def floor_slope(g): return snowed(g, ('88a4d4', '9cb4de', 'b0c4e8', 'c4d4ee', 'd8e2f4'), ((-24, 9, 0), (60, -8, 0)), 2)
def floor_huts(g): return snowed(g, ('8478b8', '9c8cc4', 'b4a0cc', 'ccb4d4', 'e4ccdc'), ((-60, 9, 0),), 4)
def floor_ridge(g):
    u, v = g['u'], g['v']; img = snowed(g, ('4c5c9c', '5c6cac', '7080bc', '8494cc', '9cacdc'), ((40, 9, 0),), 6)
    for a, b in ((-104, 176), (-66, 240), (72, 230), (108, 172), (-150, 120), (150, 120)): img += (np.exp(-(((u - a) / 26) ** 2 + ((v - b) / 30) ** 2)) * .34)[..., None] * C('ffc870')              # the light of the lanterns in the snow
    for x in (-86, -62): m = np.abs(u - x - 5 * np.sin(v / 90)) < 1.9; img[m] = C('44549a')                                                      # the two tracks of the table
    return img


def floor_cable(g):
    pick, u, v = g['pick'], g['u'], g['v']; row = np.floor(u / 15); t = np.random.default_rng(3).random((90, 60)); col = np.floor(v / 130 + .37 * (row % 3)); q = t[row.astype(int) % 90, col.astype(int) % 60]; img = pick(.30 + .26 * q + .22 * (g['fine'] - .5) + .24 * g['pool'], '4c3044', '6c4850', '8c6458', 'ac8468', 'c8a480'); img[np.abs(u / 15 - row) < .055] = C('3c2840')
    sn = noise(g['h'] * 3, g['w'], 44, 4, 13)[::3] + .16 * clamp(np.abs(u) / 200) - .14 * g['pool']; m = sn > .60; img[m] = pick(.5 + .7 * (g['fine'] - .3), 'a8b8dc', 'ccd8ee', 'e4ecf8')[m]; return img


def banks(s, r, a, b):
    for x, rx, ry in ((6, 108, 66), (714, 112, 72), (116, 62, 28), (606, 66, 32)): s.heap(x, 206, rx, ry, [(0, a), (.55, b), (1, 'e4ecfc')], int(x))


low.FLOORS |= dict(slope=floor_slope, cable=floor_cable, huts=floor_huts, ridge=floor_ridge)
low.FRONTS |= dict.fromkeys(('slope', 'cable', 'huts', 'ridge'), banks)
low.NEAR |= dict(slope=('6484c0', 'a8c0e4'), cable=('4c3448', '8c6860'), huts=('5c54a0', 'a494cc'), ridge=('2c3878', '6474b4'))
low.RAYS |= dict(slope=('fffce8', 140, -20, 80, 11), cable=('fff4dc', 88, -24, 36, 9), huts=('ffe0b0', 30, 10, 14, 9), ridge=('d0e0ff', 30, -20, 26, 10))
SHADE = dict(slope='7088bc', cable='7c5c64', huts='7468ac', ridge='4c5c98'); ALL = tuple(SHADE)


@raster.fine(2)                                                                 # its pixels are those of the screen
def mid(place):
    """As in scene_low, but what gives light keeps its colour in the mist and has a glow round it."""
    keep = low.depth.misty

    def warm(img, *a):
        out = keep(img, *a); q = img[..., :3].astype(int); lit = (img[..., 3] > 0) & (q[..., 0] > 244) & (q[..., 1] > 176) & (q[..., 0] - q[..., 2] > 60) & (q[..., 2] < 190); out[lit, :3] = img[lit, :3]; lit.any() or None
        g = clamp(low.gf(lit.astype(float), 5 * raster.FINE) * 1.5) * (img[..., 3] > 0) * ~lit; out[..., :3] = np.clip(out[..., :3] + g[..., None] * np.array([120, 84, 24]), 0, 255); return out
    low.depth.misty = warm if place in ('ridge', 'huts') else keep
    try: low.mid(place)
    finally: low.depth.misty = keep


def ground(place): keep = low.PLACES[place]; low.PLACES[place] = (*keep[:2], SHADE[place], *keep[3:]); low.ground(place); low.PLACES[place] = keep


if __name__ == '__main__':
    a = sys.argv[1:]
    for p in [x for x in a if x in ALL] or ALL:
        for t in [x for x in a if x not in ALL] or ['far', 'mid', 'ground', 'near', 'rays']: globals()['far_' + p]() if t == 'far' else ground(p) if t == 'ground' else mid(p) if t == 'mid' else getattr(low, t)(p)
