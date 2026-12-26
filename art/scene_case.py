"""Paints the layers of the places of the fourth act with the tools of Low Tide: python3 art/scene_case.py [place] [layer]

square   the first meadow, but a square of it is gone and graph paper shows beneath
alley    the grey town: no red at all, not in the signs and not in the lights
office   a room without an end, full of cabinets, just before closing time
ring     the clearing where it all began, in the evening: the ship above it, and everybody in a queue
"""
import sys
import numpy as np
import scene_low as low
import ship
from clock import drum
from paper import DESK, feather
from raster import bezier, crag, hexc, rot, slab
from scene import C, W, clamp, noise, over, ramp
from scene_low import H, XX, YY, finish, glow, put, sky, soft
from tide import leaf

low.SEA = DESK
low.SCRIPT = 'scene_case.py'
GRAPH, LINE = 'e4ecf0', '8cb4d8'


def paper(u, v, size, cell=1.):
    """Graph paper: a thin line around every square and a thick one around every fifth."""
    a, b = np.abs((u / size + .5) % 1 - .5) * size, np.abs((v / size + .5) % 1 - .5) * size; m = np.minimum(a, b) < .5 * cell
    five = np.minimum(np.abs((u / size / 5 + .5) % 1 - .5), np.abs((v / size / 5 + .5) % 1 - .5)) * size * 5 < .8 * cell
    return np.where(five[..., None], C('5c8cc0'), np.where(m[..., None], C(LINE), C(GRAPH)))


# ---------------------------------------------------------------- what is far away

DAY, EVENING = ((0, '3c78bc'), (.3, '78b4dc'), (.55, 'c0e4e8'), (.74, 'f8f4d0'), (1, 'a8d088')), ((0, '2c3470'), (.26, '6c5c9c'), (.48, 'd08c94'), (.66, 'ffc88c'), (1, 'a88c78'))


def far_square(name='square'):
    img = sky(*(DAY if name == 'square' else EVENING)); glow(img, 150, 90, 150, 'fff8d8', .22 if name == 'square' else .06)
    cl = noise(H * 2, W, 100, 5, 21)[::2]; img = over(img, np.broadcast_to(C('ffffff'), img.shape), clamp((cl - .52) * 6) * np.interp(YY, [0, 60, 150, 190], [.3, .8, .7, 0]))
    for x0, y0, a, n in ((548, 22, 6, 5), (612, 96, -5, 3)):                                                     # a piece of the sky is packed already
        u, v = (XX - x0) * np.cos(np.radians(a)) + (YY - y0) * np.sin(np.radians(a)), -(XX - x0) * np.sin(np.radians(a)) + (YY - y0) * np.cos(np.radians(a)); m = (u > 0) & (u < n * 14) & (v > 0) & (v < n * 11)
        img[m] = (paper(u, v, 7) * .86 + C('78a8d0') * .10)[m]; edge = m & ((v < 2) | (u < 2)); img[edge] = C('5c88b4')
        fold = (u - v > n * 14 - 12) & m; img[fold] = C('a8d4ec'); img[fold & (u - v < n * 14 - 10)] = C('5c88b4')
    for base, k, col, hi, seed in ((196, 26, '5c9c84', '94c890', 5), (212, 20, '4c9054', 'a4d060', 6), (228, 13, '3c7c3c', '94c848', 7)):          # hills like a quilt
        h = noise(H, W, 120, 3, seed)[0:1] * k * 2 - k; top = base + h; q = YY - top; lit = clamp(1 - q / 40); v = XX + q * (1.1 if seed % 2 else -.9); u = np.sqrt(q.clip(0) + 1) * 26
        t = noise(H, W, 7, 2, seed); field = ((np.floor(v / 46) + np.floor(u / 44)) % 2) * .16; c = ramp(clamp(lit * .8 + field + .24 * (t - .5)), [(0, col), (1, hi)]); r = np.random.default_rng(seed + 40)
        for _ in range(5 if seed < 7 else 4):                                                                    # the fields that are missing
            i, j = np.floor(r.uniform(-1, 17)), r.integers(1, 4); m = (np.floor(v / 46) == i) & (np.floor(u / 44) == j); c = np.where(m[..., None], paper(v, u, 46 / 6, .9) * .92, c); c = np.where((m & (((v / 46) % 1 < .04) | ((u / 44) % 1 < .05)))[..., None], C('4c7060'), c)
        img = over(img, c, soft(q))
        for _ in range(9):                                                                                       # trees with a tag each
            x = r.uniform(0, W); f = top[0, int(x)] + r.uniform(3, 12); s = .5 + (seed - 5) * .24
            if 260 < x < 470 and seed > 5: continue
            img[(np.abs(XX - x) < 1.6 * s) & (YY < f) & (YY > f - 12 * s)] = C('6c5040'); d = ((XX - x) / (8 * s)) ** 2 + ((YY - f + 17 * s) / (10 * s)) ** 2 + (t - .5) * .7; m = d < 1; img[m] = ramp(clamp(.5 + (x - XX) / 20 / s * -1 + (f - 17 * s - YY) / 22 / s), [(0, '2c6044'), (.6, '5ca04c'), (1, 'b8dc6c')])[m]
            img[(np.abs(XX - x - 4 * s) < 2.4 * s) & (np.abs(YY - f + 7 * s) < 1.6 * s)] = C('fffcf0')
    if name == 'ring':
        img[180:] *= C('d8a0a0') * 1.02; glow(img, 350, 196, 220, 'ffb060', .20); im = ship.finish(ship.ship(ship.ALL, turn=ship.TURN, legs=False, name=True))[:ship.ROW + 4]; x, y = 352 - 150, 158 - ship.ROW        # as high as on the very first evening
        for j in range(im.shape[0]):
            if not 0 <= y + j < H: continue
            row = im[j].astype(float) / 255; w = min(row.shape[0], W - x); a = row[:w, 3:] * .92; img[y + j, x:x + w] = img[y + j, x:x + w] * (1 - a) + (row[:w, :3] * C('e8c0c0') * .86 + C('6c5080') * .10) * a
    finish(img, name)


def far_ring(): far_square('ring')


def far_alley():
    img = sky((0, '3c4048'), (.3, '686c74'), (.55, 'a4a4a8'), (.72, 'dcd8d4'), (1, '74747c')); glow(img, 366, 176, 170, 'fffcf4', .26)
    cl = noise(H * 3, W, 120, 5, 31)[::3]; img = over(img, np.broadcast_to(C('c8c8cc'), img.shape), clamp((cl - .5) * 5) * np.interp(YY, [0, 60, 160, 200], [.3, .5, .4, 0])); r = np.random.default_rng(14)
    for row, (n, col, base, tall, haze) in enumerate(((22, 'a8a8b0', 236, 86, 0), (14, '80828c', 240, 122, 0), (10, '585a68', 250, 160, 0))):     # houses in the mist
        for i in range(n):
            x = (i + r.uniform(.2, .8)) * W / n; w = W / n * r.uniform(.40, .56); t = tall * r.uniform(.6, 1.1) * (.55 + .8 * abs(x - 360) / 360)
            top = base - t; m = (np.abs(XX - x) < w) & (YY > top); c = C(col); side = (XX - x) / w; img[m] = (c * (1.03 + .10 * side[..., None]))[m]
            kind = r.integers(0, 3)
            if kind == 0: g = (YY > top - w * .7 + np.abs(XX - x) * .7) & (YY <= top) & (np.abs(XX - x) < w * 1.05); img[g] = c * .86
            if kind == 1: img[(np.abs(XX - x) < w * 1.06) & (np.abs(YY - top) < 2.4)] = c * .82; img[(np.abs(XX - x - w * .4) < 3) & (YY < top) & (YY > top - 14)] = c * .8
            if kind == 2: img[(np.abs(XX - x) < 1.2) & (YY < top) & (YY > top - 22)] = c * .8; img[(np.abs(XX - x - 3) < 4) & (np.abs(YY - top + 18) < .8) | (np.abs(XX - x - 2) < 3) & (np.abs(YY - top + 13) < .8)] = c * .8
            gx, gy = 9 + 2 * row, 12 + 3 * row; px, py = (XX - x + w) % gx, (YY - top - 6) % gy; win = m & (px > 3) & (px < gx - 2) & (py > 2) & (py < gy - 4) & (YY < base - 14) & (np.abs(XX - x) < w - 3); lit = r.random((60, 60))[(((YY - top - 6) // gy).astype(int)) % 60, (((XX - x + w) // gx).astype(int)) % 60] > .74
            img[win] = c * .78; img[win & lit] = C('f8f4ec') * (.86 + .05 * row)
            if row and r.random() < .8 and abs(x - 360) > 60:                                                    # signs that nobody can read any more, freshly painted
                sy = top + r.uniform(22, 44); sw = w * r.uniform(.5, .8); s = (np.abs(XX - x) < sw) & (np.abs(YY - sy) < 7 + 2 * row); img[s] = C('c8c8cc') * (.8 + .1 * row); img[s & (np.abs(np.abs(XX - x) - sw) < 1.4)] = c * .6
                for k in range(3): dx = x + r.uniform(-.9, .9) * sw; L = r.uniform(5, 20); img[(np.abs(XX - dx) < 1.3) & (YY > sy + 6) & (YY < sy + 8 + L)] = C('d8d8dc') * (.8 + .1 * row)
    for x, y, d in ((250, 118, 1), (486, 130, -1)):                                                              # two at work on a cradle
        c = C('4c4e5c'); img[(np.abs(XX - x) < 17) & (np.abs(YY - y) < 1.8)] = c
        for q in (-15, 15): img[(np.abs(XX - x - q) < .7) & (YY < y) & (YY > y - 62)] = c * 1.4
        img[(np.abs(XX - x) < 3) & (YY < y) & (YY > y - 11)] = c; img[(np.hypot(XX - x, YY - y + 13) < 3)] = c; img[(np.abs(YY - y + 9 + (XX - x) * d * .5) < 1) & ((XX - x) * d > 0) & ((XX - x) * d < 10)] = c; img[(np.abs(XX - x + 9 * d) < 3.4) & (YY < y) & (YY > y - 6)] = C('f0f0f0')
    finish(img, 'alley')


def far_office():
    vx, vy = 360., 176.; u, v = XX - vx, YY - vy; e = np.maximum(np.abs(u) / 1.62, np.where(v < 0, -v * 1.18, v * 1.9)); z = 1 / np.maximum(e, 3); side = np.abs(u) / 1.62 >= np.where(v < 0, -v * 1.18, v * 1.9); up = ~side & (v < 0)
    img = np.zeros((H, W, 3)); dep = 420 * z; near_ = clamp(1 - dep / 34)[..., None] ** .6; mist = C('c8d4a4')
    y = v * z * 1.2 + .5; wall = side; col = np.floor(dep * 1.3); f = (dep * 1.3) % 1                             # the walls are cabinets as far as one can see
    r = np.random.default_rng(6).random((200, 12)); row = np.floor((y + .55) * 5.4); g = ((y + .55) * 5.4) % 1; tone = r[col.astype(int) % 200, row.astype(int) % 12]
    c = ramp(clamp(.34 + .3 * tone + .26 * (g < .16) - .2 * (g > .9)), [(0, '183c3c'), (.5, '2c6458'), (1, '64a484')]); c = np.where(((f < .06) | (g > .95))[..., None], C('10282c'), c); knob = (np.abs(f - .5) < .16) & (np.abs(g - .5) < .09); c = np.where(knob[..., None], C('f0c868'), c); tag = (np.abs(f - .5) < .22) & (np.abs(g - .24) < .09); c = np.where(tag[..., None], C('f0ecd8'), c)
    img = np.where(wall[..., None], c, img)
    q = u * z * 1.2; ce = ramp(clamp(.5 + .1 * np.sign(np.sin(dep * 4)) + .1 * np.sign(np.sin(q * 26))), [(0, '20443c'), (1, '3c6c58')]); lamp = (np.abs(dep * .9 % 1 - .5) < .2) & (np.abs(q) < .22); ce = np.where(lamp[..., None], C('fffce0'), ce); img = np.where(up[..., None], ce, img)
    img = np.where((~side & (v >= 0))[..., None], C('7c8464'), img); img = img * near_ + mist * (1 - near_); glow(img, vx, vy, 90, 'fff8c8', .30)
    cx, cy, R0 = 360, 84, 31; d = np.hypot(XX - cx, YY - cy)                                                      # just before closing time, and it has been for years
    for rad, col in ((R0 + 4, '14302c'), (R0 + 2.6, 'd8a040'), (R0, '6c3c20'), (R0 - 1.6, 'fcf4d8')): img[d < rad] = C(col)
    a = np.arctan2(XX - cx, cy - YY); tick = (np.abs((a / (np.pi / 6) + .5) % 1 - .5) * (np.pi / 6) * d < 1.1) & (d < R0 - 4) & (d > R0 - 9); img[tick] = C('4c3c44')
    for ang, L, w in ((-.105, R0 - 9, 1.2), (2.6, R0 - 15, 1.8)): dx, dy = np.sin(ang), -np.cos(ang); t = (XX - cx) * dx + (YY - cy) * dy; img[(np.abs((XX - cx) * dy - (YY - cy) * dx) < w) & (t > -3) & (t < L)] = C('2c1c2c')
    img[d < 2.4] = C('c83040'); finish(img, 'office', .8, .16)


# ---------------------------------------------------------------- what stands around

def tagged(c, at, s=1.): x, y, z = at; c.tube([at, (x + 3 * s, y - 4 * s, z + 1)], [.5], 'bark'); feather(c, (x + 3 * s, y - 4 * s, z + 1.4), (x + 4 * s, y - 12 * s, z + 1.4), 3 * s, 'paper', side=(1, 0, 0))


def oak(seed, tall):
    """A tree of the first meadow, tied up for the journey."""
    def paint(c):
        r = np.random.default_rng(seed); c.tube([(0, 0, 0), (2, tall * .3, 0), (0, tall * .6, 0)], [7, 5, 4], 'bark')
        for i in range(5): t = i * 1.26; c.tube([(0, 7, 0), (10 * np.cos(t), 0, 10 * np.sin(t))], [3.6, 1], 'bark')
        for i in range(26): a, q = i * 2.4, np.sqrt((i + .5) / 26); y = tall * .72 + r.uniform(-14, 16); c.blob((q * 25 * np.cos(a), y - q * 6, q * 17 * np.sin(a)), r.uniform(7, 10), 'leaf')
        for y, w in ((tall * .82, 27), (tall * .62, 29)): c.tube([(w * np.cos(a), y + 3 * np.cos(a * 2), w * .78 * np.sin(a)) for a in np.linspace(-.3, 3.44, 13)], [1.2], 'yellow')
        tagged(c, (13, tall * .56, 21), 1.3)
    return 76, tall + 22, 22, 8, paint, None


def rolls(n):
    """Meadow by the yard."""
    def paint(c):
        for i, (x, y) in enumerate(((-11, 9), (10, 9), (0, 26))[:n]):
            c.hull((x, y, 0), drum(24, 9.4, 16), 'leaf', R=rot('x', 90)); c.hull((x, y, 24.4), drum(.6, 8.6, 16), 'bark', R=rot('x', 90))
            c.tube([(x + (7.6 - .62 * a) * np.cos(a), y + (7.6 - .62 * a) * np.sin(a), 25.4) for a in np.linspace(0, 11, 34)], [1], 'fresh')
            for z in (-12, 10): c.tube([(x + 9.8 * np.cos(a), y + 9.8 * np.sin(a), z) for a in np.linspace(-.4, 3.5, 11)], [1], 'red')
    return 62, 44, 34, 10, paint, None


def luggage(seed):
    def paint(c):
        for i, (x, y, w, h, m) in enumerate(((-9, 0, 15, 12, 'wood'), (15, 0, 9, 9, 'stamp'), (-7, 24, 11, 8, 'green'), (15, 18, 7, 5, 'yellow'))):
            R0 = rot('y', (6, -14, 12, 8)[i] + seed * 5); at = lambda *p: np.array([x, y, 0]) + R0 @ np.array(p, float); c.hull(at(0, h, 0), slab(w, h, 6.4, 1.6), m, R=R0)
            for s in (-1, 1): c.hull(at(s * w * .55, h, 6.6), slab(1.2, h + .4, .5, .1), 'brass', R=R0)
            c.tube([at(-4, 2 * h, 0), at(-3, 2 * h + 4, 0), at(3, 2 * h + 4, 0), at(4, 2 * h, 0)], [1.1], 'bark')
        tagged(c, (8, 36, 7))
    return 60, 48, 22, 9, paint, None


def tripod():
    """It measures what is left."""
    def paint(c):
        for t in (0, 2.1, 4.2): c.tube([(12 * np.cos(t), 0, 12 * np.sin(t)), (0, 36, 0)], [1.4], 'wood')
        c.hull((0, 38, 0), drum(2, 4.4, 10), 'brass'); c.hull((0, 44, 0), slab(4, 4.6, 4, 1), 'yellow'); c.tube([(-9, 44, 0), (10, 45, 0)], [2.2, 3], 'black'); c.hull((11, 45, 0), drum(.8, 3.4, 10), 'white', R=rot('z', 84))
    return 40, 54, 20, 8, paint, None


def stakes():
    def paint(c):
        for x in (-22, 0, 22): c.tube([(x, 0, 0), (x, 24, 0)], [1.5], 'wood'); c.blob((x, 24, 0), 2, 'red')
        for x in (-22, 0): c.tube([(x, 20, 0), (x + 11, 17, 0), (x + 22, 20, 0)], [.7], 'white')
        feather(c, (11, 17, 1), (11, 8, 1), 3.4, 'paper', side=(1, 0, 0))
    return 60, 32, 18, 8, paint, None


def lights(tall):
    """A light with two lamps, both grey."""
    def paint(c):
        c.hull((0, 2, 0), drum(2, 6.4, 12, 5), 'black'); c.tube([(0, 2, 0), (0, tall, 0)], [2.2, 1.8], 'gray'); c.hull((0, tall + 13, 0), slab(8, 15, 5, 1.6), 'gray'); c.hull((0, tall + 28.6, 0), slab(9.4, 1.2, 6.4, .5), 'black')
        for i, y in enumerate((20, 6)): c.blob((0, tall + y, 5), (5, 5, 1.6), 'white' if i == 0 else 'black'); c.tube([(5.6 * np.cos(a), tall + y + 5.4 * np.sin(a), 7.4) for a in np.linspace(.1, 3.04, 9)], [1.1], 'black')
    return 34, tall + 34, 22, 7, paint, None


def towers(seed):
    """Buckets, one on top of the other."""
    def paint(c):
        for i, (x, y) in enumerate(((-14, 0), (2, 0), (18, 0), (-7, 15), (9, 15), (1, 30))[:6 - seed % 2]):
            c.hull((x, y + 6.6, (i % 2) * 3), drum(6.4, 6.4, 12, 7.4), 'gray'); c.hull((x, y + 13.2, (i % 2) * 3), drum(.7, 7.8, 12), 'white' if i % 2 else 'old')
            for k in range(3): a = 1 + k * .7 + i; c.tube([(x + 7.4 * np.cos(a), y + 13, (i % 2) * 3 + 7.4 * abs(np.sin(a))), (x + 7 * np.cos(a), y + 8 - 2 * k, (i % 2) * 3 + 7.2 * abs(np.sin(a)))], [1.3, .7], 'white')
    return 62, 50, 22, 9, paint, None


def ladder(tall):
    def paint(c):
        for s in (-1, 1): c.tube([(-9, 0, 7 * s), (0, tall, 5 * s)], [1.6], 'wood'); c.tube([(11, 0, 7 * s), (0, tall, 5 * s)], [1.3], 'gray')
        for i in range(1, 8): t = i / 8; c.tube([(-9 + 9 * t, tall * t, -7 + 2 * t), (-9 + 9 * t, tall * t, 7 - 2 * t)], [1.2], 'wood')
        c.hull((0, tall + 1, 0), slab(6, 1, 8, .4), 'gray'); c.hull((0, tall + 7, 0), drum(5, 4.4, 12, 5.2), 'gray'); c.hull((0, tall + 12, 0), drum(.6, 5.4, 12), 'white')
    return 40, tall + 18, 48, 8, paint, None


def shop(seed):
    """A shop front in every shade of nothing."""
    def paint(c):
        c.hull((0, 38, -6), slab(40, 38, 8, 1), 'gray'); c.hull((0, 60, 3), slab(35, 9, 1.6, .8), 'white'); c.hull((-14, 25, 2.6), slab(19, 17, 1, .4), 'black'); c.hull((-14, 25, 3.4), slab(17, 15, .6, .2), 'white'); c.hull((22, 21, 2.6), slab(9, 21, 1, .4), 'black'); c.blob((28, 20, 4), 1.4, 'gray')
        for i in range(7): x = -36 + 12 * i; c.hull((x, 48, 9), slab(6, 1.4, 7, .3), 'white' if i % 2 else 'gray', R=rot('x', 26))
        for x, L in ((-24, 12), (-4, 18), (12, 8), (30, 15)): c.tube([(x, 52, 5), (x, 52 - L, 5)], [1.6, .9], 'white')
    return 92, 80, 20, 6, paint, None


def lamp_grey():
    def paint(c): c.hull((0, 2, 0), drum(2, 5, 10, 3), 'black'); c.tube([(0, 0, 0), (0, 62, 0)], [1.8, 1.3], 'gray'); c.tube(bezier([(0, 62, 0), (0, 72, 0), (12, 74, 0), (13, 66, 0)], 9), [1.2], 'gray'); c.hull((13, 63, 0), drum(2.4, 5.4, 12, 2), 'black'); c.blob((13, 59.6, 0), (4, 2.8, 4), 'white')
    return 34, 76, 24, 7, paint, (120, 120, 120)


def cabinets(n):
    def paint(c):
        for i in range(n):
            x = (i - (n - 1) / 2) * 21; tall = 34 + 7 * ((i * 2 + n) % 3); c.hull((x, tall, 0), slab(10, tall, 9, .8), 'green'); k = int(tall // 9)
            for j in range(k):
                y = tall * 2 * (j + .5) / k; out = 7 if (i + j * 2 + n) % 5 == 0 else 0; c.hull((x, y, 9 + out), slab(8.6, tall / k - 1.4, .8 + out * .1, .4), 'green'); c.hull((x, y + 2.4, 10.2 + out), slab(3.4, 1.6, .4, .1), 'paper'); c.tube([(x - 2.6, y - 2.6, 11 + out), (x + 2.6, y - 2.6, 11 + out)], [1], 'brass')
                if out: [feather(c, (x - 6 + 4 * q, y + 3, 11), (x - 6 + 4 * q, y + 11 - q % 2 * 2, 11), 2.4, 'paper', side=(1, 0, 0)) for q in range(4)]
            if (i + n) % 2: c.hull((x, tall * 2 + 3, 0), slab(6, 2.6, 6, .5), 'old'); c.hull((x + 1, tall * 2 + 8, 0), slab(5, 2.2, 5, .5), 'paper', R=rot('y', 14))
    return 21 * n + 8, 104, 20, 7, paint, None


def plant(tag=0):
    """All of them are the same plant."""
    def paint(c):
        c.hull((0, 7, 0), drum(7, 6.4, 14, 9), 'wood'); c.hull((0, 14.6, 0), drum(1.6, 10, 14), 'wood'); c.hull((0, 16, 0), drum(.6, 8.6, 14), 'bark')
        for i in range(15): a = i * 2.4; r = 8 + 6 * (i % 3); up = 40 - 9 * (i % 3); m = np.array([r * .45 * np.cos(a), 16 + up * .7, r * .45 * np.sin(a)]); leaf(c, (0, 16, 0), m, 3, 'leaf' if i % 2 else 'fresh', (.7, .5, .5)); leaf(c, m, (r * 1.3 * np.cos(a), 14 + up * (.98 - .2 * (i % 2)), r * 1.3 * np.sin(a)), 3.2, 'leaf' if i % 2 else 'fresh', (.7, .5, .5))
        if tag: c.hull((0, 7, 9.4), slab(6, 3, .5, .2), 'paper')
    return 44, 60, 22, 9, paint, None


def waiting(kind, facing=1, thing=None):
    """Somebody in the queue who looks at the ring. Some have brought something for the way."""
    def paint(c):
        coat, hat = (('red', 'cream'), ('navy', 'gold'), ('leaf', 'red'), ('coral', 'cream'), ('gold', 'navy'))[kind]; small = (1, 1.1, .74, 1.04, .9)[kind]; f = lambda x, *v: np.array((x * facing, *v), float) * small
        for s in (-1, 1): c.tube([f(0, 9, 3 * s), f(0, 1.4, 3.4 * s)], [2.6, 2.4], 'dark')
        c.tube([f(0, 8, 0), f(0, 22, 0)], [7, 5.4], coat); c.blob(f(1, 29, 0), 5.8 * small, 'skin')
        if kind != 4: c.hull(f(.4, 32.6, 0), drum(.8, 8 * small, 14), hat); c.hull(f(.4, 36, 0), drum(3 * small, 5.4 * small, 14, 4.2 * small), hat)
        else: c.blob(f(-1, 32, 0), (5.6, 4.4, 5.8), 'bark')
        for s in (-1, 1): c.dot(f(6.2, 29.4, 2.2 * s), 1, 2, hexc('1c1230')); c.tube([f(0, 20, 5 * s), f(5, 14, 6 * s), f(8, 13, 2 * s)], [2.2, 1.8], coat)
        if thing == 'number': c.hull(f(10, 15, 0), slab(3.4, 4.6, .5, .2), 'paper', R=rot('y', 60))
        if thing == 'cake': c.hull(f(11, 13, 0), drum(2.4, 5, 12), 'cream'); c.hull(f(11, 16, 0), drum(.8, 5.2, 12), 'red')
    return 34, 44, 24, 8, paint, None


def called():
    """The board has arrived at the number."""
    def paint(c):
        for x in (-20, 20): c.tube([(x, 0, 0), (x, 30, 0)], [1.8], 'black')
        c.hull((0, 42, 0), slab(29, 14, 2.6, 1), 'black'); c.hull((0, 42, 2.8), slab(26, 11, .5, .2), 'green')
        for i, n in enumerate('400'):
            for j, line in enumerate({'4': ('101', '101', '111', '001', '001'), '0': ('111', '101', '101', '101', '111')}[n]):
                for k, on in enumerate(line):
                    if on == '1': c.hull((-13 + 11 * i + 2.8 * k, 48 - 3 * j, 3.6), slab(1.3, 1.4, .5, .1), 'spark')
    return 72, 64, 36, 6, paint, None


def tower(seed):
    """Work that is waiting."""
    def paint(c):
        r = np.random.default_rng(seed); y = 0
        for i in range(13): h = r.uniform(1.6, 3); c.hull((r.uniform(-2, 2) + i * .2, y + h, r.uniform(-1, 1)), slab(11, h, 8.6, .4), ('paper', 'old', 'paper', 'stamp', 'paper', 'green')[int(r.integers(0, 6))], R=rot('y', r.uniform(-12, 12))); y += 2 * h
    return 36, 74, 24, 9, paint, None


def bureau():
    """A desk with a lamp, and somebody was here a moment ago."""
    def paint(c):
        for x in (-24, 20): c.hull((x, 11, 0), slab(8, 11, 12, .8), 'wood'); [c.hull((x, 5 + 8 * i, 12.4), slab(6.4, 3, .5, .2), 'wood') or c.blob((x, 5 + 8 * i, 13.6), 1.2, 'brass') for i in range(2)]
        c.hull((-2, 24, 0), slab(36, 1.8, 14, .6), 'wood'); c.hull((-20, 27.6, 1), slab(8, 2, 6, .3), 'paper', R=rot('y', 8)); c.hull((-19, 31.4, 1), slab(8, 1.8, 6, .3), 'old', R=rot('y', -10))
        c.hull((16, 27, 0), drum(1.2, 5, 12), 'brass'); c.tube([(16, 27, 0), (14, 40, 0), (8, 44, 0)], [1.1], 'brass'); c.hull((5, 42, 2), drum(3.4, 6, 12, 2.6), 'green', R=rot('z', -24)); c.blob((3.6, 39.4, 2), 2.6, 'spark'); c.hull((-3, 27, 6), drum(1.6, 2, 10), 'white')
    return 76, 52, 22, 10, paint, (150, 120, 60)


low.PLACES |= {   # near and far air, darkest tone, tone in the shade, then what stands where
    'square': ('5c9c7c', 'b8dca8', '14302c', 'a8c0b0', [(oak, 24, .95, 1, 104), (oak, 700, .88, 2, 98), (oak, 136, .46, 3, 92), (oak, 520, .40, 4, 88), (rolls, 118, .60, 3), (rolls, 566, .52, 2), (rolls, 230, .34, 1), (luggage, 632, .70, 1), (luggage, 178, .42, 2), (tripod, 488, .44), (tripod, 84, .74), (stakes, 300, .30), (stakes, 430, .32), (stakes, 594, .62), (rolls, 380, .26, 2)]),
    'ring': ('7c5c70', 'e8ac90', '20203c', 'c8a4a8', [(oak, 24, .95, 1, 104), (oak, 700, .88, 2, 98), (called, 566, .54)] + [(waiting, x, k, i, f, t) for x, k, i, f, t in (
        (78, .66, 1, 1, None), (118, .60, 3, 1, 'number'), (152, .55, 2, 1, None), (184, .51, 0, 1, 'cake'), (214, .47, 4, 1, 'number'), (240, .44, 1, 1, None), (264, .41, 2, 1, None), (286, .39, 3, 1, None), (307, .37, 0, 1, None), (327, .35, 4, 1, None), (346, .33, 1, 1, None),
        (366, .33, 3, -1, None), (386, .35, 2, -1, None), (407, .37, 1, -1, None), (429, .39, 0, -1, None), (453, .41, 4, -1, None), (479, .44, 3, -1, 'cake'), (504, .47, 2, -1, None), (628, .60, 1, -1, 'number'), (670, .66, 0, -1, None))]),
    'alley': ('787a88', 'c8c8cc', '20222c', 'b8b8c4', [(shop, 40, .80, 1), (shop, 690, .74, 2), (lights, 146, .62, 44), (lights, 566, .56, 44), (lights, 250, .36, 40), (lights, 470, .34, 40), (towers, 104, .76, 1), (towers, 616, .68, 2), (towers, 200, .42, 3), (ladder, 640, .52, 66), (ladder, 70, .54, 70), (lamp_grey, 180, .50), (lamp_grey, 526, .46), (towers, 420, .30, 2), (lights, 330, .28, 38)]),
    'office': ('3c6c5c', 'b4c090', '0c2020', 'b0b8a0', [(cabinets, 30, .92, 3), (cabinets, 698, .88, 3), (cabinets, 150, .50, 3), (cabinets, 566, .48, 4), (plant, 100, .74), (plant, 624, .72, 1), (plant, 206, .48), (plant, 502, .46), (plant, 262, .34), (plant, 450, .33), (bureau, 610, .54), (bureau, 96, .52), (tower, 170, .66, 1), (tower, 552, .62, 2), (tower, 300, .30, 3), (tower, 412, .29, 4)]),
}


# ---------------------------------------------------------------- the ground: g holds what low.ground has measured

def floor_square(g):
    pick, u, v, d = g['pick'], g['u'], g['v'], g['d']; img = pick(.20 + .46 * g['fine'] + .3 * (g['big'] - .5) + .26 * g['pool'], '1c4830', '2c6438', '448440', '6ca444', '9cc854', 'd0e478')
    for (i, j) in ((-3, 2), (1, 3), (-1, 5), (3, 2), (-5, 4), (0, 7), (4, 5), (-2, 9), (5, 9), (2, 1)):          # what is gone, and a dark edge where the earth was cut
        x0, y0 = i * 34, j * 52; m = (u > x0) & (u < x0 + 34) & (v > y0) & (v < y0 + 52); s = paper(u, v / 1.5, 34 / 6, np.clip(d * .55, .7, 3)) * (.80 + .16 * g['pool'][..., None]); img[m] = s[m]
        rim = m & ((v > y0 + 52 - 5) | (u < x0 + 1.6)); img[rim] = C('6c4830'); img[m & (v > y0 + 52 - 5) & (v < y0 + 52 - 2.6)] = C('a87848')
    return img


def floor_alley(g):
    pick, u, v = g['pick'], g['u'], g['v']; t, a, b, *_ = g['tiles'](24, 30, .5); img = pick(.20 + .3 * t + .3 * (g['fine'] - .5) + .2 * (g['big'] - .5) + .30 * g['pool'], '383a44', '50525c', '6c6e78', '8c8e96', 'b0b0b4'); img[np.minimum(a, b) < .8] = C('30323c')
    k = (np.abs(u) < 90) & (np.abs(v - 90) < 24) & ((u // 11) % 2 == 0); img[k] = pick(.5 + .5 * g['fine'], '8c8e96', 'a4a4a8', 'bcbcbe')[k]                                                  # a crossing
    wet = noise(g['h'] * 3, g['w'], 50, 3, 61)[::3] > .61; img[wet] = img[wet] * .5 + C('e8e8e4') * .42; r = np.random.default_rng(5)
    for _ in range(26): x, y, q = r.uniform(-120, 120), r.uniform(40, 420), r.uniform(1.6, 5); m = ((u - x) / q) ** 2 + ((v - y) / q / 1.4) ** 2 < 1; img[m] = C('ecece8')
    return img


def floor_office(g):
    pick, u, v = g['pick'], g['u'], g['v']; t, a, b, row, col = g['tiles'](27, 38); dark = (row + col) % 2 == 0; light_ = .3 + .24 * t + .24 * (g['fine'] - .5) + .34 * g['pool']
    img = np.where(dark[..., None], pick(light_, '1c3c38', '2c5048', '3c6858', '5c8c70', '84ac84'), pick(light_, '6c7058', '8c9070', 'acac84', 'ccc89c', 'ece4b8')); img[np.minimum(a, b) < .6] = C('183430')
    r = np.random.default_rng(8)
    for _ in range(9):                                                                                             # sheets that nobody has picked up
        x, y, q = r.uniform(-90, 90), r.uniform(40, 330), r.uniform(0, 3); p, s = (u - x) * np.cos(q) + (v - y) * np.sin(q) * .7, -(u - x) * np.sin(q) + (v - y) * np.cos(q) * .7; m = (np.abs(p) < 5) & (np.abs(s) < 7.4); img[m] = C('f8f4e4'); img[m & (np.abs(s % 3.6 - 1.8) < .5) & (np.abs(p) < 3.6)] = C('a0b0c4')
    return img


def floor_ring(g):
    """The first meadow in the evening, and the ring is mown into it."""
    pick, u, v = g['pick'], g['u'], g['v']; img = pick(.14 + .44 * g['fine'] + .3 * (g['big'] - .5) + .22 * g['pool'], '1c3034', '2c4838', '405c40', '5c7444', '84904c', 'b8ac5c')
    q = np.hypot((g['xx'] - g['w'] / 2) / 128, (g['yy'] - g['line'] - 3) / 21); m = np.abs(q - 1) < .07; img[m] = pick(.45 + .5 * g['fine'], 'b8803c', 'f0b850', 'ffe090')[m]; img[q < .93] = img[q < .93] * .92
    return img


low.FLOORS |= {'ring': floor_ring, 'square': floor_square, 'alley': floor_alley, 'office': floor_office}


# ---------------------------------------------------------------- in front of the lens, and the light

def front_square(s, r, a, b):
    for i in range(260):
        x = r.random() * W; e = abs(x - W / 2) / (W / 2)
        if r.random() > .06 + .9 * e ** 2: continue
        L = 20 + 70 * e ** 2.2 + 26 * r.random(); lean = r.normal(0, 14) + (W / 2 - x) * .05; t = clamp((200 - s.yy) / L); wd = (1.8 + 2.4 * r.random()) * (1 - t) + .4; s.put((np.abs(s.xx - x - lean * t * t - 3 * np.sin(t * 7 + i)) < wd) & (200 - s.yy < L), C(a) * (1 - .4 * r.random()) + C(b) * .4 * r.random())


def front_alley(s, r, a, b):
    for x, rx, ry in ((10, 60, 96), (72, 44, 58), (712, 66, 104), (640, 46, 60)): s.block(x - rx * .7, 204 - ry, x + rx * .7, 204, [(0, a), (.6, b), (1, 'b0b0b4')]); s.block(x - rx * .78, 200 - ry, x + rx * .78, 209 - ry, [(0, b), (1, 'd8d8d8')])


def front_office(s, r, a, b):
    for x, rx, ry in ((6, 84, 100), (718, 88, 108)): s.block(x - rx, 204 - ry, x + rx, 204, [(0, a), (.6, b), (1, '4c7c68')])
    for x in (104, 612):
        for i in range(9): q = (i - 4) * 13; t = clamp((204 - s.yy) / (70 - abs(q) * .5)); s.put((np.abs(s.xx - x - q * t ** 1.4) < 6 * np.sin(t * np.pi * .94 + .1)) & (s.yy > 134 + abs(q) * .5), C(a) * .8 + C(b) * .3 * (i % 2))


low.FRONTS |= {'ring': front_square, 'square': front_square, 'alley': front_alley, 'office': front_office}
low.NEAR |= {'ring': ('1c2038', '4c4c50'), 'square': ('143c28', '3c7c3c'), 'alley': ('20222c', '50525e'), 'office': ('0c2424', '245048')}
low.RAYS |= {'ring': ('ffc080', 90, -30, 50, 10), 'square': ('fff8d0', 20, -20, 30, 9), 'alley': ('ffffff', 92, 20, 40, 14), 'office': ('fff4b8', 90, -10, 62, 8)}

if __name__ == '__main__':
    mine = ('square', 'alley', 'office', 'ring'); far = {'ring': far_ring, 'square': far_square, 'alley': far_alley, 'office': far_office}
    for p in [a for a in sys.argv[1:] if a in mine] or mine:
        for t in [a for a in sys.argv[1:] if a not in mine] or ['far', 'mid', 'ground', 'near', 'rays']: far[p]() if t == 'far' else getattr(low, t)(p)
