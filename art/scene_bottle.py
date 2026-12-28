"""Paints the inside of the bottle: python3 art/scene_bottle.py [layer]

It lies on its side and is as large as a house: green glass, sand on the floor, and in the middle a ship that has been almost done for eleven years.
The far layer comes four times, as the ship grows during the fight: bottleneck_far, then _1, _2 and _3 with one, two and three more parts."""
import functools
import sys
import numpy as np
import scene_low as low
from bottle import BOTTLE
from clock import disc, drum
from raster import Canvas, bezier, hexc, lerp, rot, slab
from scene import C, W, blur, clamp, noise, over, ramp, save
from scene_low import H, XX, YY, glow

low.SCRIPT = 'scene_bottle.py'
R_ = lambda *c: [hexc(x) for x in c]
MATS = BOTTLE | {'hullw': (R_('54341f', '8c5c34', 'c08a50', 'e4b87c', 'f8dcac'), .1, .05), 'ribs': (R_('6c4830', 'a87c50', 'dcb47c', 'f8dcb0'), .05, .04), 'sail': (R_('8c94a4', 'c0c8cc', 'ece8d8', 'fffcf0', 'ffffff'), .05, .06), 'orange': (R_('78341c', 'b8582c', 'e88840', 'fcb870'), .3, .05), 'warm': (R_('c07828', 'f0b040', 'ffe08c', 'fff8d0'), .2, .3), 'steelw': (R_('303c5c', '5c6c8c', '94a8bc', 'd0dce4'), .8, .05)}
low.SEA = {k: v for k, v in MATS.items() if k not in low.SEA} | low.SEA


@functools.lru_cache(8)
def ship(stage=0, k=1., watch=True, dot=False):
    """The ship on its stand. He builds what went past eleven years ago, and he puts sails on it, for he likes sails.
    stage 0: the mast lies. 1: it stands, with a crow's nest. 2: the ropes and the sail. 3: the chimney, a light in the windows and the flag."""
    c = Canvas(int(270 * k), int(196 * k), int(132 * k), int(14 * k), yaw=-14, pitch=7); q = lambda x, y, z=0.: np.array([x, y, z], float) * k; s = k
    for x in (-52, 44): c.hull(q(x, 6), slab(5 * s, 7 * s, 22 * s, 1.4 * s), 'planks'); [c.tube([q(x, 9, z), q(x, 24, z * 1.15)], [2.6 * s], 'planks') for z in (-19, 19)]
    c.hull(q(-4, 1.6), slab(80 * s, 2 * s, 16 * s, 1 * s), 'planks2'); r = lambda x: 23 * np.sqrt(max(0, 1 - (np.abs(x + 2) / 104) ** 2.6))
    for i, x in enumerate(np.arange(-96, 58, 3.)): c.blob(q(x, 37), (2.9 * s, r(x) * s, (r(x) + 1) * s), 'hullw', new=i == 0)                                                      # planked as far as he has come
    for y in (24, 31, 38, 45, 52): c.tube([q(x, y, np.sqrt(max(0, (r(x) + 1) ** 2 * (1 - ((y - 37) / max(r(x), 1)) ** 2))) + .3) for x in np.linspace(-88, 56, 25) if abs(y - 37) < r(x)], [.7 * s], 'corkm')
    for x in range(62, 100, 7): c.tube([q(x, 37 + r(x) * np.cos(a), r(x) * np.sin(a)) for a in np.linspace(-3.0, 3.0, 19)], [1.9 * s], 'ribs')                                             # and there the bow is only ribs
    c.tube([q(56, 14), q(80, 18), q(103, 36), q(114, 54)], [2.6 * s, 2.2 * s], 'ribs'); [c.tube([q(56, 37 + 21 * sgn, 6), q(80, 37 + 17 * sgn, 6), q(102, 40 + 2 * sgn, 2)], [1.4 * s], 'ribs') for sgn in (-1, 1)]
    c.hull(q(-6, 59), slab(66 * s, 1.8 * s, 15 * s, .8 * s), 'planks'); [c.tube([q(x, 60, 14), q(x, 67, 14)], [1.1 * s], 'corkm') for x in range(-68, 60, 12)]; c.tube([q(-70, 68, 14), q(58, 68, 14)], [1.3 * s], 'corkm')
    for x in (-34, -10): c.hull(q(x, 40, 23), disc(1.4 * s, 9 * s, 24), 'gold', R=rot('x', 90) if False else np.eye(3)); c.hull(q(x, 40, 24.6), disc(1 * s, 6.6 * s, 22), 'warm' if stage > 2 else 'soot')                        # two round windows as on the real one
    c.hull(q(24, 38, 23.6), slab(8 * s, 13 * s, 1.2 * s, 1 * s), 'teal'); c.hull(q(24, 43, 24.8), slab(4.4 * s, 4.4 * s, .8 * s, .6 * s), 'warm' if stage > 2 else 'soot'); c.blob(q(29.4, 35, 25.6), 1.3 * s, 'gold')                    # the hatch
    if dot: c.tube([q(24, 26, 29), q(24, 31, 29)], [1.9 * s, 1.5 * s], 'firm'); c.blob(q(24, 33.4, 29), 1.8 * s, 'creamw'); c.hull(q(24, 35.2, 29), disc(.6 * s, 3.4 * s, 12), 'mint' if 'mint' in MATS else 'teal', R=rot('x', 90)); c.blob(q(24, 36.6, 29), (1.9 * s, 1.7 * s, 1.9 * s), 'teal')
    c.hull(q(-90, 66), slab(3 * s, 25 * s, 10 * s, 1 * s), 'orange', R=rot('z', 24)); c.tube([q(-100, 37), q(-108, 37)], [9 * s, 11 * s], 'steelw'); c.hull(q(-110, 37), disc(2 * s, 14 * s, 26), 'gold', R=rot('z', 90) if False else rot('y', 90))
    if stage < 1: c.tube([q(-66, 64, 19), q(60, 73, 19)], [2.6 * s, 1.8 * s], 'ribs'); c.hull(q(44, 74, 19), drum(4 * s, 6 * s, 14, 8 * s), 'planks', R=rot('z', -86))                                                          # the mast lies across the deck, with its nest
    else:
        c.tube([q(14, 60), q(14, 170)], [3 * s, 1.8 * s], 'ribs'); c.hull(q(14, 142), drum(4.4 * s, 8 * s, 16, 10.4 * s), 'planks'); c.tube([q(14 + 10.4 * np.cos(a), 147, 10.4 * np.sin(a)) for a in np.linspace(0, 6.283, 21)], [1.1 * s], 'gold'); c.tube([q(-24, 128), q(50, 128)], [1.7 * s], 'ribs'); c.tube([q(-28, 82), q(56, 82)], [1.8 * s], 'ribs')
        if watch: c.blob(q(14, 152, 3), (4.4 * s, 5.4 * s, 4 * s), 'firm'); c.blob(q(13, 158.6, 4), (3.8 * s, 3.4 * s, 3.4 * s), 'firm', new=False); [c.tube([q(12 + 3 * d, 161, 5), q(11 + 6 * d, 169, 4)], [.8 * s, .5 * s], 'firm') for d in (-1, 1)]; [c.dot(q(11.4 + 3 * d, 159.4, 8), 1, 2, hexc('181c34')) for d in (0, 1)]                   # the little Hopper keeps watch
    if stage > 1:
        for x in (-62, -48, 62, 76): c.tube([q(14, 138, 2), q(x, 64 - max(0, x - 58) * .3, 12)], [.9 * s], 'twine')
        n = 9
        for i in range(n): t = i / (n - 1); c.tube([q(14 + d * (36 + 4 * t), 126 - 42 * t, 3 + 13 * np.sin(np.pi * (.12 + .82 * t)) * (1 - (abs(d)) ** 2.4)) for d in np.linspace(-1, 1, 13)], [3.2 * s], 'sail', new=i == 0)
    if stage > 2:
        c.hull(q(-46, 66), drum(5 * s, 17 * s, 24, 12 * s), 'gold'); c.hull(q(-46, 73), drum(3 * s, 11 * s, 20, 5 * s), 'steelw'); c.tube([q(-46, 74), q(-46, 92)], [4.6 * s, 5 * s], 'steelw'); c.hull(q(-46, 93), drum(1.4 * s, 6.6 * s, 16), 'gold')                                    # the chimney that he liked so much
        c.hull(q(3, 176), slab(11 * s, 5 * s, .8 * s, .4 * s), 'mustard', R=rot('z', 6)); c.tube([q(14, 168), q(14, 183)], [1.2 * s], 'ribs')
        for y in (22, 29, 36, 43, 50): c.tube([q(56, y, 18), q(80, 37 + (y - 37) * .82, 13), q(103, 39 + (y - 37) * .2, 1)], [3.9 * s, 3.4 * s, 1.6 * s], 'hullw', new=y == 22)
    img = c.finish(MATS, front=1)[0]; return img, c.ox, c.h - c.oy


def paste(img, pic, x, y):
    a, ox, oy = pic; h, w = a.shape[:2]; x0, y0 = int(x - ox), int(y - oy); ys, xs = slice(max(0, y0), min(H, y0 + h)), slice(max(0, x0), min(W, x0 + w)); q = a[ys.start - y0:ys.stop - y0, xs.start - x0:xs.stop - x0] / 255.; m = q[..., 3:]; img[ys, xs] = img[ys, xs] * (1 - m) + q[..., :3] * m


def far(stage=0):
    """Glass all round: the bottom of the bottle on the left, the shoulders on the right, and through the neck comes the light."""
    n = noise(H, W, 60, 3, 4); g = noise(H, W, 26, 3, 8); t = YY / H; img = ramp(clamp(t + .05 * (n - .5)), [(0, '184c4c'), (.18, '2c7468'), (.42, '64ac94'), (.62, 'a4d8b8'), (.80, 'd8ecc4'), (1, 'b8d0a0')])
    # outside there is an evening in the snow, very dim: hills, and two firs
    out = 128 - 26 * noise(1, W, 120, 3, 3)[0][None, :]; m = low.soft(YY - out, 5) * .30; img = over(img, C('e0f0e0'), m)
    for x, h in ((66, 74), (100, 56), (668, 60)): f = (np.abs(XX - x) < (YY - 164 + h) * .26 * (.7 + .3 * (((YY + x) // 11) % 2))) & (YY < 168) & (YY > 164 - h); img[f] = img[f] * .82 + C('2c6c60') * .18
    # the bow of the glass: long lines that bend round the ends of the bottle
    cy, ry = 112, 150; e = lambda x, w: np.abs((XX - x) - w * np.sqrt(np.clip(1 - ((YY - cy) / ry) ** 2, 0, 1)))
    left = 44 - 40 * np.sqrt(np.clip(1 - ((YY - cy) / ry) ** 2, 0, 1)); m = clamp((left + 16 - XX) / 20)[..., None]; img = img * (1 - .55 * m) + C('123c40') * .55 * m; img[np.abs(XX - left - 18) < 2.2] = C('bcecd0'); img[np.abs(XX - left - 23) < 1.2] = C('2c6c64')
    for x in (150, 306, 500): b = np.abs(XX - (x - 26 * np.sqrt(np.clip(1 - ((YY - cy) / ry) ** 2, 0, 1)))) < .9; img[b] = img[b] * .9 + .06                                                                           # rings that the glassblower left
    for y0, y1, x0, x1, k in ((22, 30, 60, 470, .34), (36, 39, 90, 330, .24), (60, 63, 540, 640, .20)):
        y = y0 + 6 * ((XX - 330) / 330) ** 2; m = low.soft(YY - y, 1) * low.soft(y + (y1 - y0) - YY, 1) * clamp((XX - x0) / 16) * clamp((x1 - XX) / 16) * (np.abs(XX - x0 - (x1 - x0) * .72) > 9); img = over(img, C('f4fff0'), m * k * 2)                      # hard long lights
    # the shoulders and the neck, with the cork left out: that is the way in
    x0 = 560; s = clamp((XX - x0) / 90); top, bot = 6 + 74 * s * s * (3 - 2 * s), 236 - 84 * s * s * (3 - 2 * s); shell = (XX > x0) & ((YY < top) | (YY > bot)); img[shell] = (ramp(clamp(.2 + .5 * t + .2 * (n - .5)), [(0, '103438'), (.5, '1c5450'), (1, '347868')]))[shell]; rim = (XX > x0) & (np.minimum(np.abs(YY - top), np.abs(YY - bot)) < 2.2); img[rim] = C('c4f0d4')
    glow(img, 716, 116, 70, 'fff0c0', .50); d = np.hypot((XX - 704) / 15, (YY - 116) / 35); img[d < 1.25] = C('387c6c'); img[d < 1.08] = C('d0f4dc'); img[d < .94] = C('fff4d0'); f = (d < .94) & (YY > 128); img[f] = C('f0f4fc')
    # the lamp, on a hook in the glass, and lines with small sails drying on them
    glow(img, 360, 96, 150, 'fff0b8', .20); y = 34 + 14 * np.sin((XX - 60) / 170 * np.pi); q = (XX > 60) & (XX < 230); img[q & (np.abs(YY - y) < .9)] = C('7c6448')
    for i, x in enumerate((88, 120, 152, 186)): yy = 34 + 14 * np.sin((x - 60) / 170 * np.pi); m = (np.abs(XX - x) < 9 - (YY - yy) * .14) & (YY > yy) & (YY < yy + 20 + 4 * (i % 2)); img[m] = C(('f8f0dc', 'e8b860', 'f8f0dc', '8cc8b8')[i]); img[m & (XX > x + 4)] *= .88; img[m & (np.abs(YY - yy - 5) < .8)] *= .8
    # shelves on the left: jars, rolls of rope and all the ships he has not begun yet
    for y, x1 in ((150, 178), (196, 150)):
        low_ = (YY > y) & (YY < y + 5) & (XX > 34) & (XX < x1); img[low_] = C('8c6444'); img[low_ & (YY < y + 1.6)] = C('d8a870')
    for x, y, w, h, col, lid in ((52, 150, 8, 17, 'f0dca4', 'd8a848'), (74, 150, 7, 13, '4c9c94', '305c60'), (96, 150, 9, 20, 'c8e8d4', 'c48c58'), (124, 150, 11, 10, 'dcbc84', 'a88454'), (152, 150, 8, 22, 'd89850', 'f0d8a8'), (56, 196, 11, 11, 'dcbc84', 'a88454'), (84, 196, 8, 19, '8cc8b8', 'c48c58'), (114, 196, 15, 9, 'c8e8d4', 'c48c58')):
        m = (np.abs(XX - x) < w) & (YY < y) & (YY > y - h); img[m] = C(col); img[m & (XX > x + w * .4)] *= .82; img[m & (XX < x - w * .5)] = img[m & (XX < x - w * .5)] * .6 + .4; img[(np.abs(XX - x) < w + 1) & (YY < y - h + 2) & (YY > y - h - 3)] = C(lid)
    sand = 220 - 7 * noise(1, W, 60, 2, 5)[0][None, :] - 16 * clamp((np.abs(XX - 360) - 230) / 130); v = low.soft(YY - sand, 1.5); img = over(img, C('ecd49c') * (1 - .22 * g[..., None]), v)
    for i, k in ((0, 1),): x, y = 372, 229; img = img * (1 - .22 * np.exp(-(((XX - x) / 130) ** 2 + ((YY - y) / 8) ** 2)))[..., None]; paste(img, ship(stage, 1.12, stage > 0), x, y)
    img = blur(clamp(img), .5); img *= (1 - .06 * np.exp(-(((XX - 360) / 200) ** 2 + ((YY - 200) / 50) ** 2)))[..., None]; img = np.concatenate([np.repeat(img[:1], 20, 0), img]); save('bottleneck_far' + (f'_{stage}' if stage else ''), clamp(img), np.ones(img.shape[:2]), scale=2, quant=5, colours=180)


# ---------------------------------------------------------------- what stands there

def heap(c, x, z, rx, ry, seed=1): c.blob((x, 1, z), (rx, ry, rx * .6), 'corkm'); r = np.random.default_rng(seed); c.new(); [c.tube([(x + r.uniform(-.8, .8) * rx, ry * .8, z + r.uniform(0, .5) * rx), (x + r.uniform(-.8, .8) * rx + 3, ry * .8 + 2, z + r.uniform(0, .5) * rx)], [1.1], 'ribs', new=False) for _ in range(5)]


def ropes(seed):
    """Forty ropes to tie: a coil as high as a chair."""
    def paint(c): [c.tube([((17 - i % 2) * np.cos(a), 4 + 6 * i, (17 - i % 2) * np.sin(a)) for a in np.linspace(0, 6.283, 29)], [3.6], 'twine' if i % 2 else 'corkm') for i in range(3 + seed)]; c.tube(bezier([(16, 4, 6), (30, 4, 12), (34, 1.4, 14), (46, 1.4, 6)], 11), [2.6, 1.8], 'twine')
    return 78, 40, 18, 12, paint, None


def pegs(seed):
    """A clothes peg holds two planks together until the glue is dry."""
    def paint(c):
        c.hull((-6, 5, 0), slab(26, 4.4, 9, 1), 'planks'); c.hull((8, 14, 0), slab(22, 4.4, 8, 1), 'hullw'); R = rot('z', 16)
        for s in (-1, 1): c.hull((-6 + 4.6 * s, 27, 8), slab(3, 24, 3.4, 1), 'ribs', R=rot('z', 16 - 7 * s))
        c.tube([(-14, 24, 12), (2, 29, 12)], [1.8], 'nickel'); heap(c, 26, 10, 10, 4, seed)
    return 78, 60, 20, 10, paint, None


def jar(seed):
    def paint(c): c.hull((0, 15, 0), drum(14, 14, 22, 13), 'glassg'); c.hull((0, 28, 0), drum(2.4, 13, 22), 'glue'); [c.tube([(x, 28, 12), (x, 28 - l, 13.6)], [2, 2.4], 'glue') for x, l in ((-7, 8), (1, 14), (7, 6))]; c.tube([(3, 26, 0), (14, 52, -2)], [2.4, 1.6], 'teal'); c.blob((-12, .8, 10), (9, 1.4, 5), 'glue')
    return 50, 58, 20, 12, paint, None


def stool(seed):
    """Not larger than a cup. Whoever visits may sit down on it."""
    def paint(c): c.hull((0, 20, 0), drum(2.2, 14, 22, 15), 'planks'); [c.tube([(x, 18, z), (x * 1.35, 0, z * 1.35)], [2.4, 1.9], 'planks') for x, z in ((-8, 7), (8, 7), (0, -9))]; c.tube([(-9.4, 8, 8), (9.4, 8, 8)], [1.3], 'planks2')
    return 44, 28, 18, 11, paint, None


def horse(seed):
    """A trestle with a sail over it, and pins all along the hem."""
    def paint(c):
        for x in (-24, 24): [c.tube([(x, 34, 0), (x, 0, z)], [2.2], 'planks2') for z in (-11, 11)]
        c.tube([(-32, 36, 0), (32, 36, 0)], [2.8], 'planks'); [c.tube([(x, 38, 0), (x, 30, 6), (x, 14 + 2 * np.sin(x / 5), 9)], [3.2], 'sail', new=x == -18) for x in range(-18, 22, 4)]; [c.mark((x, 17 + 2 * np.sin(x / 5), 13), -2, 2) for x in np.arange(-18, 22, 2.)]
    return 80, 46, 18, 10, paint, None


low.PLACES |= {'bottleneck': ('88b498', 'b4d4b0', '24403c', 'b0c8a0', [(horse, 40, .92, 1), (stool, 132, .58, 1), (ropes, 214, .34, 1), (pegs, 520, .42, 2), (jar, 606, .62, 1), (ropes, 706, .94, 2)])}


def floor(g):
    u, v = g['u'], g['v']; pick = g['pick']; w = np.sin(v / 11 + 1.4 * np.sin(u / 60) + 3 * g['mid_']); img = pick(.40 + .13 * w + .24 * (g['fine'] - .5) + .16 * (g['big'] - .5) + .26 * g['pool'], 'a88858', 'c4a470', 'dcc08c', 'ecd8a8', 'f8ecc8')
    d = noise(g['h'] * 2, g['w'], 30, 3, 21)[::2]; m = (d > .66) & (np.abs(u) > 40); img[m] = pick(g['fine'][m], '94683c', 'b88850', 'd8ac70')                          # sawdust
    for a, b in ((-130, 24), (118, -30)): q = np.abs(u - a - b * np.sin(v / 70)) < 1.7; img[q] = pick(((v // 5) % 2)[q] * .9, '8c6c48', 'd8b880')                     # ends of rope
    return img


def banks(s, r, a, b):
    for x, rx, ry in ((0, 104, 54), (720, 108, 58), (112, 58, 22), (612, 60, 24)): s.heap(x, 206, rx, ry, [(0, 'a08050'), (.55, 'd8bc88'), (1, 'f8e8c0')], int(x))


low.FLOORS |= dict(bottleneck=floor); low.FRONTS |= dict(bottleneck=banks); low.NEAR |= dict(bottleneck=('2c5c50', '88c4a0')); low.RAYS |= dict(bottleneck=('fff4cc', 110, 20, 60, 11))
SHADE = 'a89060'


def ground(): keep = low.PLACES['bottleneck']; low.PLACES['bottleneck'] = (*keep[:2], SHADE, *keep[3:]); low.ground('bottleneck'); low.PLACES['bottleneck'] = keep


if __name__ == '__main__':
    for t in sys.argv[1:] or ['far', 'mid', 'ground', 'near', 'rays']: [far(i) for i in range(4)] if t == 'far' else ground() if t == 'ground' else getattr(low, t)('bottleneck')
