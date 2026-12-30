"""Paints the places of the thirty-third act: python3 art/scene_chair.py [place] [layer]

whitepage   nothing but white: no path, no sign, only the own track, which grows with the run (whitepage_far, _1_far, _2_far)
windows     the wall of a long house at night, and in every window there is a room that one knows
saynothing  a bench in the snow, a hatch in the sky with a ladder, and a round table on skis. _1_far and _2_far: one door in the sky is open, then both"""
import os, shutil, sys
import numpy as np
import scene_low as low
from raster import bezier, hexc, lerp, rot, slab
from clock import disc, drum
from minihopper import small
from scene import C, W, clamp, noise, ramp
from scene_even import box
from scene_inside import rbox
from scene_low import H, XX, YY, finish, glow, sky
from whiteside import QUIET
from mountain import HUSH

low.SCRIPT = 'scene_chair.py'
low.SEA = {k: v for k, v in (HUSH | QUIET).items() if k not in low.SEA} | low.SEA
FOOT = 236


def seg_(p, q): p, u = np.array(p, float), np.array(q, float) - p; k = clamp(((XX - p[0]) * u[0] + (YY - p[1]) * u[1]) / (u @ u)); return np.hypot(XX - p[0] - k * u[0], YY - p[1] - k * u[1])
def print_(img, x, y, k, a, col='8ca4d4'):
    a = np.radians(a); u, v = ((XX - x) * np.cos(a) + (YY - y) * np.sin(a) * 2) / k, (-(XX - x) * np.sin(a) + (YY - y) * np.cos(a) * 2) / k; m = (np.hypot(u / 2.4, (v + 2) / 4.4) < 1) | (np.hypot(u / 2, (v - 4.4) / 2.2) < 1); img[m] = C(col); img[m & (v < -4)] = C('6c88c4')


def far_whitepage(step=0):
    """White above and white below, and one hardly sees where one of them ends."""
    img = sky((0, 'dce4f4'), (.5, 'f0f4fc'), (.62, 'fafcff'), (1, 'f4f8ff')); n, f = noise(H, W, 110, 3, 5) - .5, noise(H, W, 7, 2, 8) - .5; img *= (1 + .03 * n)[..., None]
    for y0, amp, sc, c0, c1 in ((112, 12, 120, 'dfe7f6', 'eef3fc'), (142, 14, 90, 'd2dcf0', 'eaf0fb'), (178, 16, 140, 'c8d4ec', 'f0f5ff')):
        top = y0 + amp * np.sin(XX / sc + y0) + amp * .4 * np.sin(XX / 37 + y0); m = YY > top; img[m] = ramp(clamp(1 - (YY - top) / 44 + .2 * n), [(0, c0), (1, c1)])[m]; e = m & (YY < top + 1.6); img[e] = C('ffffff')
    glow(img, 360, 90, 260, 'fffaf0', .30)
    # behind them their own two rows of prints. With every third fight more of it can be seen
    P = np.array([(130, 232), (190, 214), (262, 204), (330, 206), (392, 196), (436, 180), (486, 170), (540, 164), (586, 152), (616, 140)], float); N = (9, 20, 34)[step]
    for i in range(N): t = i / 34 * (len(P) - 1.01); q = P[int(t)] + (P[int(t) + 1] - P[int(t)]) * (t % 1); d = P[int(t) + 1] - P[int(t)]; k = np.interp(q[1], (140, 232), (.46, 1.5)); s = (-1, 1)[i % 2]; print_(img, q[0] + s * 3 * k * .3, q[1] + s * 2.6 * k, k, 74 - np.degrees(np.arctan2(-d[1], d[0])) * .5)
    finish(img, 'whitepage', .3, .04)


ROOMS = ('kitchen', 'piano', 'anvil', 'lighthouse', 'bed', 'cake', 'shelf', 'tent', 'ring', 'tea', 'neon', 'boat')


def room(img, kind, x0, y0, x1, y1):
    """A room that one knows, as large as a stamp: three or four things in their own colors."""
    w = (XX > x0) & (XX < x1) & (YY > y0) & (YY < y1); X, Y = (XX - x0) / (x1 - x0) * 60, (YY - y0) / (y1 - y0) * 60
    wall, floor = dict(kitchen=('ecb468', '9c5c3c'), piano=('a8bc94', '8c6448'), anvil=('dc9058', '6c4438'), lighthouse=('5c80bc', 'b08c64'), bed=('d0a4b8', '8c5c68'), cake=('f4dce4', 'e8b868'), shelf=('c8a878', '7c543c'), tent=('d87c8c', '94485c'), ring=('706c94', '4470a0'), tea=('b8d0a8', '7c8460'), neon=('3c2464', '241844'), boat=('a4ccd8', '5488ac'))[kind]
    img[w] = (C(wall) * (1.12 - Y / 200)[..., None])[w]; img[w & (Y > 47)] = C(floor); b = lambda a, c, d, e, col: img.__setitem__(w & (X > a) & (X < d) & (Y > c) & (Y < e), C(col)); o = lambda a, c, r, col, q=1.: img.__setitem__(w & (np.hypot((X - a) / q, Y - c) < r), C(col))
    if kind == 'kitchen': b(6, 34, 50, 38, '7c4838'); b(9, 38, 12, 50, '7c4838'); b(44, 38, 47, 50, '7c4838'); o(20, 32, 5, '34a49c', 1.3); b(12, 26, 28, 30, wall); o(36, 32, 5, 'c04c58', 1.3); b(28, 26, 44, 30, wall); [o(x, 13, 4.4, 'c87840') for x in (16, 30)]; [b(x, 4, x + 1.6, 10, '5c3834') for x in (15, 29)]; b(49, 20, 51, 32, 'f4f0f8')
    if kind == 'piano': b(18, 22, 46, 47, '6c4038'); b(16, 34, 48, 38, 'fcf8ec'); b(18, 38, 46, 40, '442c30'); b(27, 26, 37, 33, 'f4ecd8'); o(24, 18, 3.4, '6ca070')
    if kind == 'anvil': b(22, 42, 40, 50, '7c4c34'); b(16, 31, 44, 37, '5c6480'); b(24, 37, 36, 42, '444c68'); o(48, 24, 8, 'ffcc58'); o(48, 25, 4, 'fff4c0')
    if kind == 'lighthouse': b(26, 20, 38, 50, 'f4ecf0'); b(26, 30, 38, 35, 'd07850'); b(28, 12, 36, 20, 'fff0a0'); b(25, 9, 39, 12, '5c4860'); [img.__setitem__(w & (np.abs(Y - 16) < np.abs(X - 32) * .24) & (X * s > 32 * s + 5), C('a0bce0')) for s in (-1, 1)]
    if kind == 'bed': b(10, 34, 50, 45, 'f4ecf4'); b(24, 33, 52, 46, '6c9cc8'); [b(x, 33, x + 3, 46, 'f0d088') for x in (30, 42)]; o(17, 33, 5, 'fffcff', 1.4); b(7, 26, 10, 50, '7c4c48'); b(52, 30, 55, 50, '7c4c48')
    if kind == 'cake': b(14, 32, 46, 38, 'fcd890'); b(14, 38, 46, 41, '9c4c98'); b(14, 41, 46, 47, 'fcd890'); b(13, 28, 47, 33, 'fffcff'); o(30, 25, 4, '9c4c98'); b(8, 47, 52, 50, 'd8e4f8')
    if kind == 'shelf': [b(8, y, 52, y + 2, '6c4434') for y in (20, 34, 47)]; [b(x, y - h_, x + 5, y, c) for x, y, h_, c in ((10, 20, 11, '5c8ca0'), (16, 20, 9, 'e8c878'), (23, 20, 12, 'a0607c'), (38, 20, 10, '7c9c74'), (12, 34, 10, 'e8d8c0'), (28, 34, 11, '8c6ca0'), (34, 34, 8, 'c87c50'), (18, 47, 10, '6c98a4'), (40, 47, 11, 'e0b860'))]
    if kind == 'tent': [img.__setitem__(w & (np.floor((X - 30) / (3 + Y * .16)) % 2 == 0) & (Y < 34), C('fcecd0'))]; o(30, 42, 6, 'f0b848'); b(22, 47, 38, 51, 'fce8b0')
    if kind == 'ring': o(38, 27, 11, 'b08040'); o(38, 27, 8.6, 'ecc060'); b(24, 12, 52, 15, 'b08064'); b(25, 15, 28, 48, '94685a'); b(48, 15, 51, 48, '94685a'); [o(x, 42, 4, '6c9cd0') for x in (10, 17)]
    if kind == 'tea': o(30, 39, 15, 'd8ac78', 1.) if False else b(14, 36, 46, 39, 'd8ac78'); b(28, 39, 32, 50, '94683c'); o(24, 33, 3.4, 'fcfcff', 1.3); o(37, 33, 3.4, 'fcfcff', 1.3); o(30, 14, 7, 'f8dc88'); b(29.4, 0, 30.6, 8, '5c4c3c')
    if kind == 'neon': [img.__setitem__(w & (np.abs(np.hypot(X - 24, Y - 24) - 11) < 1.6), C('ff70c8')), img.__setitem__(w & (np.abs(X - 44) < 1.4) & (Y > 12) & (Y < 40), C('5cf0e8')), img.__setitem__(w & (np.abs(Y - 40) < 1.4) & (X > 40) & (X < 52), C('5cf0e8'))]; b(4, 50, 60, 52, 'c860c8')
    if kind == 'boat': img[w & (Y > 36) & (np.sin(Y * 1.4 + np.sin(X / 4)) > .5)] = C('88c0dc'); img[w & (np.abs(X - 30) < 16 - (Y - 36) * .7) & (Y > 35) & (Y < 45)] = C('a86c44'); b(29, 12, 31, 36, '6c4838'); img[w & (X > 32) & (X < 32 + (Y - 13) * .7) & (Y > 13) & (Y < 32)] = C('fffcf0')
    img[w & (np.abs(X - 30) < 1.6) | w & (np.abs(Y - 23) < 1.4) & (np.abs(X - 30) < 30)] *= .0; q = w & ((np.abs(X - 30) < 1.6) | (np.abs(Y - 23) < 1.4)); img[q] = C('543c48'); img[w] = img[w] * .70 + C('6c5868') * .30


def far_windows():
    """In the cold there is a wall, and it goes on for ever. From every window light falls onto the snow."""
    n, f = noise(H, W, 70, 3, 4) - .5, noise(H, W, 5, 2, 8) - .5; row = np.floor(YY / 11); r = np.random.default_rng(3).random((40, 80)); col = np.floor((XX + 13 * (row % 2)) / 26); t = r[row.astype(int) % 40, col.astype(int) % 80]; img = ramp(clamp(.46 + .20 * (t - .5) + .14 * n + .06 * f), [(0, '1c2444'), (.5, '344068'), (1, '546490')]); img[(YY % 11 < 1.2) | ((XX + 13 * (row % 2)) % 26 < 1.2)] *= .74
    k = 0
    for j, (y0, h_) in enumerate(((14, 78), (124, 82))):
        for i in range(6):
            x0 = 26 + 116 * i + (14 if j else 0); x1 = x0 + 78; glow(img, (x0 + x1) / 2, y0 + h_ / 2, 84, 'ffc870' if ROOMS[k] != 'neon' else 'ff80d8', .26); box(img, x0 - 7, y0 - 7, x1 + 7, y0 + h_ + 7, '241c34'); box(img, x0 - 5, y0 - 5, x1 + 5, y0 + h_ + 5, '94685c'); box(img, x0 - 5, y0 - 5, x1 + 5, y0 - 2, 'c89c80'); room(img, ROOMS[(k * 5) % 12], x0, y0, x1, y0 + h_); box(img, x0 - 11, y0 + h_ + 5, x1 + 11, y0 + h_ + 11, '7c5450')
            q = (np.abs(XX - (x0 + x1) / 2) < 52) & (YY > y0 + h_ + .8 + 2 * np.sin(XX / 11)) & (YY < y0 + h_ + 7); img[q] = C('e8eefc'); img[q & (YY > y0 + h_ + 5)] = C('a8b8e0'); k += 1
    q = YY > 224 + 3 * np.sin(XX / 41); img[q] = C('a8b8e4'); img[q & (YY < 228 + 3 * np.sin(XX / 41))] = C('f0f4ff'); finish(img, 'windows', .4, .05)


def hatch_(img, x, y, a, b, open_, kind, edge='c4d0f0'):
    """A door in the sky. Shut it is only a round plate with rivets, open one sees what lies above it."""
    e = np.hypot((XX - x) / a, (YY - y) / b); img[e < 1.16] = C('28305c'); img[e < 1.10] = C(edge); img[e < 1.0] = C('5c6ca0' if not open_ else '141c40'); w = e < .94
    if not open_: img[w] = ramp(clamp(.6 - (YY - y) / b * .4), [(0, '44548c'), (1, '8c9cc8')])[w]; img[w & (np.abs(e - .62) < .04)] = C('384878'); [img.__setitem__(np.hypot(XX - x - a * 1.05 * np.cos(t), YY - y - b * 1.05 * np.sin(t)) < 1.7, C('f4e0a0')) for t in np.arange(8) * .785 + .3]; box(img, x - 5, y - 4, x + 5, y + 5, 'd8a84c'); box(img, x - 1, y - 1, x + 1, y + 3, '241c34'); return
    b_ = lambda p, q, r, s, col: img.__setitem__(w & (XX > x + p) & (XX < x + r) & (YY > y + q) & (YY < y + s), C(col))
    if kind == 'neon': img[w] = C('341c5c'); b_(-34, -2, -18, 30, '241444'); b_(-14, -12, 4, 30, '1c1038'); b_(9, -4, 30, 30, '2c1850'); [b_(p, q, p + 5, q + 4, c) for p, q, c in ((-31, 3, 'ff78cc'), (-23, 9, '68f0e8'), (-10, -7, '68f0e8'), (-2, 1, 'ffd868'), (13, 2, 'ff78cc'), (22, 8, '68f0e8'))]; img[w & (np.abs(np.hypot(XX - x + 5, (YY - y - 9)) - 6) < 1.4)] = C('ff78cc')
    else: img[w] = C('fcd49c'); [img.__setitem__(w & (np.hypot((XX - x - p) / 1.3, YY - y - q) < r), C(c)) for p, q, r, c in ((-26, 4, 13, '4c8c5c'), (-10, 10, 12, '6cac6c'), (24, 8, 13, '5c9c60'))]; b_(2, -8, 18, 16, '9c6444'); m = w & (YY > y - 17 + np.abs(XX - x - 10) * .8) & (YY < y - 6); img[m] = C('5c7ca4'); b_(13, -20, 17, -9, '6c4c4c'); b_(7, 1, 12, 7, 'fff0a8')
    glow(img, x, y + b, 90, 'ff98e0' if kind == 'neon' else 'ffdca0', .28)


def far_saynothing(step=0):
    """The end of the track: snow, a bench, and above it the sky with its doors."""
    img = sky((0, '1c2860'), (.34, '3c5098'), (.52, '8498d0'), (.62, 'd8dcf4'), (1, 'e8eefc')); n, f = noise(H, W, 80, 3, 5) - .5, noise(H, W, 7, 2, 8) - .5; r = np.random.default_rng(6)
    if step > 0: [img.__setitem__(np.abs(XX - x) + np.abs(YY - y) < q, C('fcf8ff')) for x, y, q in zip(r.uniform(0, W, 40 * step), r.uniform(0, 96, 40 * step), r.uniform(1.6, 3, 40 * step))]
    for y0, amp, sc, c0, c1 in ((126, 14, 110, '8c9cd0', 'c4d0f0'), (158, 18, 95, '9cb0dc', 'dce6fa'), (196, 10, 130, 'b0c0e8', 'f0f5ff')):
        top = y0 + amp * np.sin(XX / sc + y0 + 1) + amp * .3 * np.sin(XX / 31); m = YY > top; img[m] = ramp(clamp(1 - (YY - top) / 48 + .2 * n), [(0, c0), (1, c1)])[m]; img[m & (YY < top + 1.8)] = C('fcfeff')
        if y0 == 126:                                           # the round table on skis, and all of them in their socks. They wait behind the hill
            box(img, 128, 114, 212, 118, 'c8945c'); box(img, 128, 114, 212, 115.4, 'f0cc98'); [box(img, x, 118, x + 4, 132, '7c5040') for x in (146, 190)]; box(img, 134, 131, 206, 133.4, 'ecc050')
            for x, h_, c, hat in ((110, 30, '7cbca4', 'e0b048'), (138, 22, '9c70ac', 'f0e4d8'), (160, 19, 'e8e4f8', 'd8a478'), (182, 25, 'b08464', '6c4838'), (206, 31, 'd87898', 'f4a8c4'), (232, 28, 'e0a838', '4c6ca0')): y1 = 134 if not 130 < x < 210 else 116; y2 = y1 - h_; img[np.hypot((XX - x) / 9.4, (YY - y2 - 17) / 13) < 1] = C(c); img[(np.abs(XX - x) < 9) & (YY > y2 + 17) & (YY < y1)] = C(c); img[np.hypot(XX - x, YY - y2 - 5) < 6] = C('f0c098' if hat != 'f4a8c4' else 'c4d8f0'); img[(np.hypot((XX - x) / 7, (YY - y2) / 4.6) < 1)] = C(hat)
            m = (YY > top + 6) & (XX > 96) & (XX < 246); img[m] = C('b4c4ea')
    # the hatch from which she has climbed down, with its ladder
    hatch_(img, 566, 34, 44, 17, False, ''); [box(img, x, 50, x + 2.6, 188, '7c84b0') for x in (552, 577)]; [box(img, 552, y, 579, y + 2.6, 'b4bce0') for y in range(58, 186, 11)]
    hatch_(img, 96, 34, 40, 16, step > 0, 'neon'); hatch_(img, 318, 30, 40, 16, step > 1, 'highbough')
    # the bench. Below it sits somebody small who has been here for longest
    x, y = 392, 196; [box(img, x + a, y, x + a + 5, y + 21, '4c5478') for a in (6, 91)]; box(img, x, y - 4, x + 102, y + 3, 'b07c50'); box(img, x, y - 4, x + 102, y - 2, 'e4b480'); [box(img, x + a, y - 28, x + a + 4, y, '4c5478') for a in (8, 90)]; [box(img, x, y + a, x + 102, y + a + 7, 'b07c50') for a in (-29, -17)]; [box(img, x, y + a, x + 102, y + a + 1.6, 'e4b480') for a in (-29, -17)]; q = (XX > x - 2) & (XX < x + 104) & (np.abs(YY - y + 31 - 1.6 * np.sin(XX / 9)) < 3); img[q] = C('fcfeff'); small(img, XX, YY, C, x + 52, y + 21, 1.3, True)
    finish(img, 'saynothing', .4, .05)


# ---------------------------------------------------------------- what stands there

def heap_(seed=1):
    """Snow that nobody has stepped into."""
    def paint(c): r = np.random.default_rng(seed); c.new(); [c.blob((x, 2, z), (14 - abs(x) * .16, 8 + 5 * r.random() - abs(x) * .16, 11), 'snowm', new=False) for x in np.arange(-24, 25, 8) for z in (-4, 5)]
    return 84, 30, 18, 14, paint, None


def post__(seed=1):
    """A post without a sign. Somebody has rubbed it out."""
    def paint(c): c.hull((0, 24, 0), slab(3.6, 24, 3.6, 1), 'planks2'); c.hull((2, 43, 3.6), slab(19, 8, 1.6, 1), 'planks', R=rot('z', -4)); c.blob((2, 53, 2), (20, 3.6, 5), 'snowm'); c.blob((0, 1, 2), (14, 6, 10), 'snowm')
    return 54, 72, 20, 12, paint, None


def sill(seed=1):
    """A stool below a window, so that one can look in."""
    def paint(c): c.hull((0, 17, 0), slab(14, 2, 10, 1), 'planks'); [c.tube([(x, 16, z), (x * 1.14, 1, z * 1.14)], [2], 'planks2') for x in (-11, 11) for z in (-7, 7)]; c.blob((3, 20, 0), (10, 2.6, 7), 'snowm')
    return 46, 36, 20, 14, paint, None


def lamp__(seed=1):
    """A lantern in the snow."""
    def paint(c): c.hull((0, 2, 0), slab(8, 2, 8, 1), 'metalp'); c.hull((0, 13, 0), slab(6.4, 9, 6.4, .6), 'glowy'); [c.tube([(x, 4, z), (x, 22, z)], [1], 'metalp') for x in (-6.6, 6.6) for z in (-6.6, 6.6)]; c.hull((0, 25, 0), drum(3, 9.4, 4, 3), 'metalp'); c.tube([(4 * np.cos(a), 29 + 4 * np.sin(a), 0) for a in np.linspace(0, 6.283, 17)], [.9], 'metalp'); c.blob((0, .6, 2), (13, 3.4, 9), 'snowm')
    return 40, 46, 20, 12, paint, None


def pine(seed=1):
    """A small fir that carries more snow than branches."""
    def paint(c): c.hull((0, 7, 0), drum(7, 3, 10), 'planks2'); [(c.hull((0, 18 + 15 * i, 0), drum(7, 20 - 5 * i, 14, 7 - 2 * i), 'firm'), c.hull((0, 23 + 15 * i, 0), drum(4, 14 - 4 * i, 14, 6 - 2 * i), 'snowm')) for i in range(3)]; c.blob((0, 60, 0), (4, 5, 4), 'snowm')
    return 54, 76, 18, 12, paint, None


low.PLACES |= {'whitepage': ('dce6f8', 'f4f8ff', '8c9ccc', 'c0cce8', [(heap_, 24, 1.1, 1), (post__, 124, .5), (heap_, 262, .36, 2), (heap_, 480, .40, 3), (post__, 600, .42), (heap_, 700, 1.0, 4)]),
               'windows': ('8498c8', 'c8d4f0', '1c2444', '485c90', [(lamp__, 18, 1.0), (sill, 122, .5), (heap_, 262, .36, 2), (sill, 478, .38), (lamp__, 604, .5), (heap_, 700, 1.0, 5)]),
               'saynothing': ('b4c4ec', 'e8eefc', '3c4c84', '8ca0d4', [(pine, 16, 1.0), (heap_, 118, .52, 1), (lamp__, 236, .34), (heap_, 330, .30, 2), (pine, 604, .5), (pine, 704, 1.02)])}


def white_(g):
    """Snow without a single mark."""
    s = g['mid_'] * .4 + .6 * g['big']; return g['pick'](.74 + .30 * (s - .5) + .06 * (g['fine'] - .5), 'a4b4dc', 'c8d6f0', 'e2ebfa', 'f4f8ff', 'ffffff')


def lit_(g):
    """Snow at night, and on it the light of the windows, each a slanting square."""
    s = g['mid_'] * .4 + .6 * g['big']; img = g['pick'](.48 + .30 * (s - .5) + .06 * (g['fine'] - .5), '3c4c80', '5c70a8', '8498cc', 'a8b8e4', 'd0dcf8'); u = (g['xx'] - g['w'] / 2) - (g['yy'] - g['line']) * .3 * np.sign(g['xx'] - g['w'] / 2) * 0; e = np.abs((u + 58) % 116 - 58); m = (e < 32) & (g['yy'] > g['line'] - 30) & (g['yy'] < g['line'] + 24); img[m] = img[m] * .55 + C('ffdca0') * .45; q = m & (e < 2.4); img[q] = img[q] * .8; return img


low.FLOORS |= dict(whitepage=white_, windows=lit_, saynothing=lambda g: g['pick'](.62 + .34 * (g['mid_'] * .4 + .6 * g['big'] - .5) + .06 * (g['fine'] - .5), '7488c0', '9cb0e0', 'c4d2f2', 'e4ecfc', 'fcfeff'))
def f_(*c): return lambda s, r, a, b: [s.heap(x, 210, rx, ry, [(0, c[0]), (.55, c[1]), (1, c[2])], int(x)) for x, rx, ry in ((0, 104, 40), (720, 104, 42))]
low.FRONTS |= dict(whitepage=f_('a4b4dc', 'd0dcf4', 'ffffff'), windows=f_('2c3864', '5c70a8', 'a8b8e4'), saynothing=f_('6478b4', 'a4b8e4', 'f0f4ff')); low.NEAR |= dict(whitepage=('a4b4dc', 'd0dcf4'), windows=('2c3864', '5c70a8'), saynothing=('6478b4', 'a4b8e4')); low.RAYS |= dict(whitepage=('ffffff', 40, 60, 60, 5), windows=('ffdca0', 60, 116, 60, 6), saynothing=('dce8ff', 60, 90, 60, 6))
ALL = ('whitepage', 'windows', 'saynothing'); SHADE = dict(whitepage='8c9ccc', windows='34406c', saynothing='5c70ac')


def ground(place): keep = low.PLACES[place]; low.PLACES[place] = (*keep[:2], SHADE[place], *keep[3:]); low.ground(place); low.PLACES[place] = keep


def far(place):
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets'); fn = globals()['far_' + place]
    if place != 'windows':
        for i in (1, 2): fn(i); shutil.move(f'{here}/{place}_far.png', f'{here}/{place}_{i}_far.png')
    fn()


if __name__ == '__main__':
    a = sys.argv[1:]
    for p in [x for x in a if x in ALL] or ALL:
        for t in [x for x in a if x not in ALL] or ['far', 'mid', 'ground', 'near', 'rays']: far(p) if t == 'far' else ground(p) if t == 'ground' else getattr(low, t)(p)
    if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'stands_windows.go')):           # Go would build that name for Windows only
        root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); os.replace(f'{root}/stands_windows.go', f'{root}/stands_windows_wall.go')
