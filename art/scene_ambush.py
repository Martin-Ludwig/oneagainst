"""Paints the place in front of the gate of Highbough: python3 art/scene_ambush.py [layer]

The trees with the houses stand on the left, a lamp in every window, because nobody sleeps tonight. On the right the road
comes down from the graveyard, and its fog comes along. ambush_wall is what the helpers stand behind."""
import sys
import numpy as np
import raster
from PIL import Image
import map as chart
import scene_low as low
from clock import drum
from raster import Canvas, bezier, hexc, rot, slab
from scene import C, W, blur, clamp, noise, over, ramp, save
from scene_low import H, XX, YY, finish, glow, sky, soft, stars
from village import MATS

low.SEA = low.SEA | MATS
low.SCRIPT = 'scene_ambush.py'


def far():
    img = sky((0, '10143c'), (.3, '232a62'), (.52, '4a4684'), (.66, '8a6898'), (.75, 'c08c98'), (1, '3c4868')); top = img[:5].copy(); stars(img, 170, 170, 5); img[:5] = top                    # the first rows are drawn out to the top
    glow(img, 610, 210, 170, '58c8b0', .26); glow(img, 120, 200, 200, 'ffa860', .20)
    for base, amp, col, lite, seed in ((206, 20, '44487c', '585c90', 3), (220, 16, '34406c', '48587c', 4)):
        e = base - amp * (noise(H, W, 90, 3, seed)[0:1] - .4) * 2; img = over(img, C(lite) + (C(col) - C(lite)) * clamp((YY - e) / 20)[..., None], soft(YY - e))
    r = np.random.default_rng(7)
    for x, s in ((520, .7), (548, .6), (574, .9), (604, .8), (632, 1.1), (664, .9), (694, 1.2), (590, .5), (652, .6)):               # stones and crosses on the hill they come from
        f = 210 + 4 * np.sin(x); a = r.normal(0, .12); u = (XX - x) + a * (YY - f); m = (np.abs(u) < 5 * s) & (YY < f + 6) & (YY > f - 13 * s) | (u ** 2 + (YY - f + 13 * s) ** 2 < (5 * s) ** 2)
        if int(x) % 3 == 0: m = (np.abs(u) < 1.5 * s) & (YY < f + 6) & (YY > f - 20 * s) | (np.abs(u) < 5 * s) & (np.abs(YY - f + 14 * s) < 1.5 * s)
        img[m] = C('5c7c94'); img[m & (u < -2.6 * s)] = C('84b0b4')
    for x, wide, top in ((30, 30, 20), (150, 22, 60), (258, 13, 110), (470, 10, 130)):                                              # the trees, with a house in each crown
        far_ = clamp((wide - 10) / 22); col = C('54507c') * (1 - far_) + C('30284c') * far_; w = wide * (1 + 1.6 * clamp((YY - 190) / 60) ** 2); v = .8 + .4 * noise(H, W, 7, 3, int(x)); m = (np.abs(XX - x - 3 * np.sin(YY / 40 + x)) < w * .55) & (YY > top) & (YY < 250); img[m] = (col * v[..., None])[m]
    for x, y, rx, ry, s in ((40, 6, 150, 46, 1), (160, 34, 90, 30, 2), (262, 88, 56, 22, 3), (470, 112, 40, 18, 4)):
        n = noise(H, W, 26, 4, 60 + s); q = ((XX - x) / rx) ** 2 + ((YY - y) / ry) ** 2 + (n - .5) * 1.5; v = clamp(.35 + 5 * (n - np.roll(n, (-4, 4), (0, 1))) + .3 * (y - YY) / ry); img = over(img, ramp(v, [(0, '182c44'), (.5, '2c5058'), (1, '5c8c70')]) * (.8 + .1 * s), clamp((1 - q) * 8))
    for x, y, s in ((98, 116, 1.25), (200, 134, .9), (284, 152, .6), (452, 160, .5)):                                               # houses, bridges and somebody awake in each
        b = C('4c3c58'); img[(np.abs(XX - x) < 27 * s) & (np.abs(YY - y - 2) < 3 * s)] = b * .8; w = (np.abs(XX - x) < 18 * s) & (YY < y) & (YY > y - 21 * s); img[w] = (b * (1.2 + .5 * ((XX - x) / (18 * s)))[..., None])[w]
        d = (YY < y - 20 * s) & (YY > y - 38 * s) & (np.abs(XX - x) < 25 * s - (y - 20 * s - YY) * .75); img[d] = C('3c7060') * (1 if s > .7 else 1.2)
        for q in (-8, 7): m = (np.abs(XX - x - q * s) < 3.6 * s) & (np.abs(YY - y + 11 * s) < 4.6 * s); img[m] = C('ffdc88')
        glow(img, x, y - 10 * s, 34 * s, 'ffb050', .34)
    for x0, y0, x1, y1 in ((126, 118, 180, 134), (218, 136, 268, 152)):
        t = (XX - x0) / (x1 - x0); y = y0 + (y1 - y0) * t + 22 * t * (1 - t); m = (t > 0) & (t < 1) & ((np.abs(YY - y) < 2) | (np.abs(YY - y + 9) < .8) | (XX % 9 < 1.4) & (YY < y) & (YY > y - 9)); img[m] = C('4c4060')
    fog = noise(H, W * 2, 80, 4, 21)[:, ::2]; img = over(img, np.broadcast_to(C('88c8c0'), img.shape), clamp((fog - .36) * 2.4) * np.exp(-((YY - 222) / 17) ** 2) * clamp((XX - 330) / 200) * .75)
    finish(img, 'ambush', .7, .16)


# ---------------------------------------------------------------- what stands around

def trunk(seed, tall):
    """One of the trees that carry the village, with a ladder that somebody has pulled up halfway."""
    def paint(c):
        r = np.random.default_rng(seed); c.tube([(0, 0, 0), (1, tall * .4, 0), (-2, tall, 0)], [17, 13, 11.6], 'bark')
        for i in range(7): t = i * .9; c.tube([(0, 14, 0), (16 * np.cos(t), 5, 15 * np.sin(t)), (31 * np.cos(t), 0, 25 * np.sin(t))], [8, 5, 1.6], 'bark')
        for s in (-1, 1): c.tube([(15, 34, 5 * s + 2), (13, tall, 5 * s + 2)], [1.2], 'wall')
        for y in range(40, tall, 9): c.tube([(14.6, y, -4), (14.6, y, 8)], [1], 'wall')
    return 78, tall + 4, 24, 7, paint, None


def torch(seed):
    def paint(c): c.tube([(0, 0, 0), (0, 32, 0)], [1.8, 1.5], 'bark'); c.hull((0, 34, 0), drum(3, 2.6, 10, 4), 'iron'); c.blob((0, 40, 0), (3.8, 6, 3.8), 'fire'); c.blob((.6, 45, 0), (2, 4, 2), 'fire')
    return 26, 52, 24, 8, paint, (150, 90, 40)


def sacks(seed):
    """Flour, apples and whatever else is worth an ambush."""
    def paint(c):
        for i, (x, y, z, q) in enumerate(((-13, 7, 0, 8.6), (3, 7, 4, 9), (-5, 19, 1, 7.6))): c.blob((x, y, z), (q, q * .95, q * .8), 'flour' if i != 1 else 'linen'); c.blob((x, y + q, z), (2.6, 2.4, 2.4), 'flour' if i != 1 else 'linen', new=False)
        c.hull((20, 6, 0), slab(8, 6, 7), 'bark'); [c.blob((15 + 5 * (i % 3), 13, -3 + 5 * (i // 3)), 3, 'roof' if (i + seed) % 3 else 'green') for i in range(6)]
    return 64, 34, 22, 9, paint, None


def heap(seed):
    """Pillows that somebody has dropped on the way."""
    def paint(c):
        for i, (x, y, z, a) in enumerate(((-13, 5, 0, 6), (10, 5, 3, -8), (-1, 13, 0, 10), (25, 4, 4, -30))[:3 + seed % 2]):
            m = ('linen', 'blue', 'flour', 'linen')[(i + seed) % 4]; Q = rot('z', a); g = lambda u, v: np.array([x, y, z]) + Q @ np.array([u * 12., v * 6., 0]); c.blob((x, y, z), (11, 5.6, 8), m, R=Q); [c.tube([g(.6 * s, .5 * t), g(1.04 * s, .96 * t)], [2.2, .7], m, new=False) for s in (-1, 1) for t in (-1, 1)]
    return 76, 26, 22, 12, paint, None


def grave(seed):
    def paint(c):
        if seed % 2: c.hull((0, 14, 0), slab(9, 14, 3, 2), 'stone', R=rot('z', 7)); c.blob((-2, 28, 0), (8.4, 4, 3), 'stone', new=False); [c.dot((x, 19 - 5 * k, 4), 6 - 2 * k, 1, hexc('342c4c')) for k, x in ((0, -1), (1, 0))]
        else: c.tube([(0, 0, 0), (2, 32, 0)], [2.4], 'stone'); c.tube([(-9, 22, 0), (12, 23, 0)], [2.2], 'stone')
        c.blob((0, 1, 2), (15, 4, 8), 'green')
    return 44, 40, 22, 9, paint, None


def fence(n):
    def paint(c):
        for i in range(n): x = 13 * (i - (n - 1) / 2); c.hull((x, 11, 0), slab(1.8, 11 + i % 2, 1.8), 'bark', R=rot('z', (i * 37 % 9) - 4))
        for y in (8, 16): c.tube([(-7 * n, y, 2), (7 * n, y + 1, 2)], [1.3], 'wall')
    return 15 * n + 8, 28, 20, 8, paint, None


low.PLACES |= {'ambush': ('4c4c7c', '7c7ca4', '181838', '9c98c4', [(trunk, -6, 1.0, 1, 150), (trunk, 178, .34, 2, 130), (torch, 330, .40, 1), (torch, 636, .62, 2), (sacks, 60, .92, 1), (heap, 560, .50, 1), (heap, 672, .82, 2), (heap, 440, .30, 3),
    (grave, 600, .40, 1), (grave, 520, .30, 2), (grave, 700, .52, 3), (grave, 478, .24, 5), (fence, 250, .30, 6), (fence, 390, .27, 5)])}


def floor(g):
    """Grass at night, and the road that everybody comes along."""
    pick, u, v, fine, mid, big, pool = (g[k] for k in ('pick', 'u', 'v', 'fine', 'mid_', 'big', 'pool')); img = pick(.20 + .5 * fine + .3 * (big - .5) + .24 * pool, '182c40', '20404c', '2c5854', '447458', '6c9464')
    road = np.abs(v - 118 - .10 * u - 12 * np.sin(u / 46)) + 20 * (mid - .5); m = road < 34; img[m] = pick(.26 + .5 * fine + .3 * (big - .5) + .26 * pool, '3c3450', '5c4c60', '80686c', 'a48c7c', 'c8ac90')[m]; e = (road >= 34) & (road < 38); img[e] = img[e] * .72
    lamp = np.exp(-(((u + 130) / 90) ** 2 + ((v - 120) / 90) ** 2)); return img + lamp[..., None] * C('402810') * .8


low.FLOORS |= {'ambush': floor}
low.NEAR |= {'ambush': ('14203c', '2c4858')}
low.RAYS |= {'ambush': ('ffc880', 10, -4, 4, 9)}
low.FRONTS |= {'ambush': lambda s, r, a, b: [s.heap(x, 206, rx, ry, [(0, a), (.6, b), (1, '5c8c70')], int(x)) for x, rx, ry in ((2, 92, 44), (716, 96, 52), (108, 46, 16), (622, 54, 20))]}


@raster.fine(2)
def wall():
    """Planks, a table and a cart on its side: built in one night. The people look over it."""
    w, h = 172, 60; c = Canvas(w, h, w / 2, 3, yaw=-8, pitch=8); r = np.random.default_rng(3)
    for i, x in enumerate(range(-76, 80, 12)):
        t = 33 + r.uniform(-5, 5) + 7 * (i == 6); c.hull((x, t / 2, 0), slab(5.6, t / 2, 2.2, .8), 'bark' if i % 3 else 'wall', R=rot('z', r.normal(0, 2.4)))
        c.hull((x, t, 0), [((.7, .7, 0), 3.4), ((-.7, .7, 0), 3.4), ((0, -1, 0), 4), ((0, 0, 1), 2.2), ((0, 0, -1), 2.2)], 'bark' if i % 3 else 'wall', new=False)
    for y, a in ((11, 1.6), (25, -1.2)): c.hull((0, y, 4), slab(78, 2.6, 1.4), 'wall', R=rot('z', a))
    for x in (-64, -26, 12, 52): c.dot((x, 11 + x * .028, 6), 2, 2, hexc('241c34')); c.dot((x, 25 - x * .02, 6), 2, 2, hexc('241c34'))
    P = [((np.cos(a), np.sin(a), 0), 15) for a in np.arange(14) * .4488]; c.hull((56, 15, 7), P + [((0, 0, 1), 1.6), ((0, 0, -1), 1.6)], 'bark'); c.hull((56, 15, 7.6), [(n, 11.6) for n, _ in P] + [((0, 0, 1), 1.4), ((0, 0, -1), 1.6)], 'leather'); [c.tube([(56, 15, 9), (56 + 13 * np.cos(a), 15 + 13 * np.sin(a), 9)], [1.3], 'wall') for a in np.arange(8) * .7854]; c.blob((56, 15, 10), 3, 'iron')
    c.hull((-50, 13, 7), slab(17, 11, 1.4), 'roof'); c.hull((-50, 13, 8), slab(13, 7.6, 1), 'linen')                                    # the sign of an inn
    img = c.finish(MATS, front=1)[0]; im = Image.fromarray(np.asarray(img)); path = f'{chart.ART}/../assets/ambush_wall.png'; im.quantize(120, dither=Image.Dither.NONE).save(path, optimize=True)


if __name__ == '__main__':
    for t in sys.argv[1:] or ['far', 'mid', 'ground', 'near', 'rays', 'wall']:
        if t in ('far', 'wall'): globals()[t]()
        else: getattr(low, t)('ambush')
