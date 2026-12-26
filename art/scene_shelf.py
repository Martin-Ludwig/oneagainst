"""Paints The Quiet Shelf, the bottom of the sea in front of Low Tide: python3 art/scene_shelf.py [place] [layer]

It is blue, slow and very peaceful. Seagrass stands in rows like people who wait for something, and empty shells lie on the
sand, the smallest like a button and the largest like a boat.

shelf        the first four fights, deep and blue            shelf_low      the same a second before the pull: the grass lies down
shelf_lit    from the fifth on, with a lantern on a stone    shelf_lit_low
shelf_top    the Undertow: light from above                  shelf_top_low

Only the middle layer of the _low places is painted. <place>_pull_ground is the sand with stripes on it."""
import sys
import numpy as np
import scene_low as low
from clock import drum
from raster import bezier, crag, hexc, rot, slab
from scene import C, W, blur, clamp, noise, over, ramp
from scene_low import H, XX, YY, finish, glow
from snow import R

low.SCRIPT = 'scene_shelf.py'
low.SEA = {**low.SEA,
    'blade': (R('0c2c3c', '18505c', '2c8078', '5cb490', 'a8e4b4'), .15, .06), 'blade2': (R('10304c', '1c4c68', '307888', '58a8a4', '98dcc4'), .15, .06), 'tipped': (R('2c5c5c', '509480', '94cc94', 'd4f0b0'), .15, .05),
    'husk': (R('141c30', '283854', '44607c', '7090a0', 'b4ccc8'), .5, .05), 'husk2': (R('2c2434', '54444c', '846c60', 'b49c7c', 'e4d4a8'), .4, .05), 'husk3': (R('241c3c', '443864', '6c5c90', 'a090b8', 'd8d0e4'), .5, .05), 'gaze': (R('2c5ca4', '58a0dc', 'c0f0ff'), .9, .1), 'hollow': (R('0c1020', '141c30', '202c44'), .1, 0),
    'reef': (R('2c2c50', '484c74', '6c7498', '98a4b8', 'ccd8dc'), .1, .06), 'fan': (R('4c3468', '7c5494', 'b080bc', 'd8b0d8', 'f4e0f0'), .1, .06), 'peach': (R('8c5c5c', 'c48c74', 'ecbc94', 'fce4c0'), .1, .06), 'hop': (R('2c3424', '4c6026', '86982a', 'c4c63e', 'f6ee88'), .3, .04), 'hopleg': (R('4c2418', '80401e', 'bc6c26', 'e8a03c'), .3, .04), 'warm': (R('ffc860', 'ffe8a0', 'fffbe0'), 'glow')}
LAMP = 346
STATES = ('shelf', 'shelf_lit', 'shelf_top')


# ---------------------------------------------------------------- what is far away

def rows(img, base, tall, step, col, lite, seed, lie=0.):
    """Seagrass in a row, one bunch beside the other, all of the same height."""
    r = np.random.default_rng(seed)
    for x in np.arange(-10, W + 20, step):
        for j in range(5):
            h = tall * r.uniform(.78, 1.08); x0 = x + r.normal(0, step * .16); lean = r.normal(0, h * .10) + 4; t = clamp((base - YY) / h); m = (np.abs(XX - x0 - lean * t * t - 1.6 * np.sin(t * 5 + x)) < (1.5 + tall / 60) * (1 - t) ** .6 + .3) & (YY < base + 2) & (YY > base - h); img[m] = (C(col) * (1 - t[..., None]) + C(lite) * t[..., None])[m] * r.uniform(.88, 1.1)


def far(place='shelf'):
    deep = dict(shelf=[(0, '14407c'), (.3, '185090'), (.55, '2470a8'), (.72, '4498b8'), (.78, '6cb8c4'), (1, '2c6890')], shelf_lit=[(0, '1c5c9c'), (.3, '2474b0'), (.55, '3c98c4'), (.72, '70c0cc'), (.78, 'a0dcd4'), (1, '4888a4')], shelf_top=[(0, 'a8ece8'), (.10, '6cd0dc'), (.3, '44a8cc'), (.55, '58bcd8'), (.72, '94dce0'), (.78, 'c4f4e8'), (1, '60a8b8')])[place]
    img = low.sky(*deep); k = STATES.index(place); far_ = {0: ('3484b0', '4c9cb8'), 1: ('58acc8', '80c8d0'), 2: ('80d0dc', 'a8e4e4')}[k]; near = {0: ('246c94', '3c8ca0'), 1: ('3c8cac', '5cacb4'), 2: ('58aec0', '80ccc8')}[k]
    # the way up: light in broad bands, and the surface itself once she is there
    for i, (x, w, a) in enumerate(((90, 30, .30), (210, 44, .16), (330, 26, .22), (430, 60, -.10), (560, 34, -.22), (660, 26, -.30))): u = np.abs(XX - x - a * YY) / (w * (1 + YY / 220)); img += (np.exp(-u ** 2 * 1.6) * (.05 + .035 * k + .02 * (k == 2)) * np.interp(YY, [0, 170, 226], [1, .5, 0]))[..., None] * C('d0fff4')
    if k == 2:
        for i in range(9): y = 6 + 4.6 * i + .4 * i * i; m = np.abs(YY - y - 2.4 * np.sin(XX / (15 + 3 * i) + i * 2) - 1.4 * np.sin(XX / 7 + i)) < 1.6 - .13 * i; img[m & (noise(H, W, 18, 2, 30 + i) > .42)] = C('ffffff')
        glow(img, 372, 2, 60, 'fffce0', .35); m = np.hypot((XX - 372) / 1.5, YY - 8 - 2 * np.sin(XX / 5)) < 18; img[m] = C('fffff0')
    # the slope of the shelf, with the hull of a boat above, whose keel has got a ring of light
    for base, amp, seed, col in ((196, 40, 3, far_[0]), (208, 26, 8, near[0])):
        n = noise(H * 3, W, 120, 4, seed)[H:H + 1] - .5; side = np.abs(XX - 360) / 360; top = base - amp * side ** 1.6 * 1.7 - n * 30; m = YY > top; v = clamp(1 - (YY - top) / 40)[..., None]; g = noise(H, W, 9, 3, seed)[..., None] - .5; img = over(img, C(col) * (.80 + .26 * v + .22 * g), low.soft(YY - top, 2))
    low.ship(img, 594, 196, 1.15, C(near[0]) * .82, 12, 2)
    m = (YY > 74) & (YY < 86); x0 = 176; hull = (np.hypot((XX - x0) / 34, (YY - 68) / 13) < 1) & (YY > 68); k == 0 and img.__setitem__(hull, C('0c2c60'))              # somebody's rowing boat was up here a moment ago
    r = np.random.default_rng(5 + k)
    for i in range(3):                                                                                                               # jellyfish that are just passing through
        x, y, s = ((128, 96, 1.2), (520, 66, .9), (636, 116, 1.4))[i]; d = np.hypot((XX - x) / (11 * s), (YY - y) / (9 * s)); m = (d < 1) & (YY < y + 2); img[m] = (img * .45 + C('dcecfc') * .5)[m]; e = (np.abs(d - 1) < .12) & (YY < y + 2); img[e] = C('f0fcff')
        for j in range(5): q = x + (j - 2) * 4.2 * s; m = (np.abs(XX - q - 2 * np.sin((YY - y) / 6 + j)) < .7) & (YY >= y + 1) & (YY < y + (14 + 5 * (j % 2)) * s); img[m] = (img * .5 + C('d0e8fc') * .45)[m]
    for i in range(26): x, y, s = r.uniform(0, W), r.uniform(10, 190), r.uniform(1, 2.6); d = np.hypot(XX - x, YY - y); m = np.abs(d - s) < .6; img[m] = (img * .4 + C('e8fcff') * .55)[m]
    for i in range(14): x = 300 + 11 * i + 5 * np.sin(i * 2.2); y = 126 + 9 * np.sin(i * 1.7); m = (np.hypot((XX - x) / 3.6, (YY - y) / 1.5) < 1) | ((XX > x + 2.6) & (XX < x + 6) & (np.abs(YY - y) < (XX - x - 2) * .5)); img[m] = C(near[0]) * .8
    # and the rows
    rows(img, 214, 30, 15, far_[0], far_[1], 11); rows(img, 222, 44, 23, near[0], near[1], 12)
    if k == 1: glow(img, 344, 196, 90, 'ffd080', .30)
    finish(img, place, .7, .14)


# ---------------------------------------------------------------- what stands there

def grass(seed, lie=0, guest=False):
    """A bunch of blades. When the current is about to pull, it lies down before anything else has noticed."""
    def paint(c):
        r = np.random.default_rng(seed)
        for i in range(13):
            x, z, h = r.normal(0, 7), r.uniform(-6, 7), r.uniform(44, 74); b = r.uniform(-15, 17) + x * .7; w = r.uniform(1.5, 2.3); m = ('blade', 'blade2')[i % 2]; s = 3 * np.sin(i)
            P = [(x, 0, z), (x + 5, 7, z), (x + 24 + .1 * h, 13 + .5 * i, z), (x + h * .86, 8 + .9 * i, z + s)] if lie else [(x, 0, z), (x + s, h * .4, z), (x + b - s, h * .75, z), (x + b, h, z)]
            L = bezier(P, 13); c.tube(L, [w * .8, w, w * .75, .4], m); c.tube(L[-4:], [w * .55, .6], 'tipped', new=False)
        for i in range(5): c.hull((r.uniform(-12, 12), 1, r.uniform(4, 9)), crag(int(r.integers(99)), 4, 2.4, 3), 'reef')
        if guest: clinger(c, (4, 21, 12) if not lie else (22, 15, 12), lie)
    return (176 if lie else 92), 80, 20, 8, paint, None


def clinger(c, o, lie):
    """The small one with the long legs. It holds on with both hands, and therefore it does not wave."""
    T = rot('z', -64 if lie else 0); g = lambda x, y, z=0.: np.array(o, float) + T @ np.array([x, y, z], float)
    c.tube([g(4, -14), g(4, 20)], [1.5], 'tipped'); c.blob(g(-2, 0), (3.6, 5.4, 3.4), 'hop', R=T); c.blob(g(0, 7), (4, 3.8, 3.8), 'hop', R=T); c.tube([g(-1, 2, 2), g(4, 3, 2)], [1.1], 'hopleg'); c.tube([g(-1, 0, 2), g(4, -1, 2)], [1.1], 'hopleg')
    c.tube([g(-3, -3, 2), g(-9, -1, 3), g(-4, -8, 3)], [1.4, 1], 'hopleg'); [c.tube([g(-1, 10, z), g(-6, 15, z)], [.6], 'hopleg') for z in (-1.4, 1.4)]; c.dot(g(2, 8, 3.4), 1, 1, hexc('1c1230'))


def shell(size, mat='husk', turn=0, seed=1, dent=False):
    """An empty shell of Old Cobalt: a helmet that has got a stick, and at the front the slit through which she has left."""
    def paint(c): husk(c, (22 * size, 7 * size, 0), size, mat, turn, dent)
    return int(104 * size) + 12, int(52 * size) + 10, 28, 18, paint, None


def husk(c, o, S, mat='husk', turn=0, dent=False, tail=True, empty=True, sting=0.):
    """The armour of a horseshoe crab: a helmet, a smaller plate with teeth on its rim, and a long stick. empty: the slit in front is open."""
    T = rot('y', turn); g = lambda x, y, z=0.: np.array(o, float) + T @ np.array([x, y, z], float) * S; n, m = 34, 9

    def rim(q): x, z = np.cos(q), np.sin(q); return (21 * x if x > 0 else 13 * x - 9 * abs(z) ** 3, 21 * z * (1 - .06 * max(-x, 0)))       # round in front, two horns behind
    P = [[(lambda a, b, y: g(a, y, b))(rim(q)[0] * np.cos(e) - 1.5 * np.sin(e), rim(q)[1] * np.cos(e), 2 + 21 * np.sin(e)) for q in np.linspace(-np.pi, np.pi, n + 1)] for e in np.linspace(0, np.pi / 2, m + 1)]; c.new()
    for i in range(m):
        for k in range(n): a, b, d, e = P[i][k], P[i][k + 1], P[i + 1][k + 1], P[i + 1][k]; N = ((a + b + d + e) / 4 - g(-1, 1)) * (1, .8, 1); N = N / np.linalg.norm(N); c.poly([a, b, d], mat, normal=N, new=False); c.poly([a, d, e], mat, normal=N, new=False)
    q = np.linspace(-2.9, 2.9, 27); c.tube([g(rim(a)[0], 1.8, rim(a)[1]) for a in q], [1.7 * S], mat)                         # the thick rim
    c.tube([g(16, 13), g(4, 23.4), g(-9, 19)], [.9 * S, 1.5 * S, 1.1 * S], mat); [c.tube([g(13, 11.6, 9.4 * s), g(2, 18.4, 11.8 * s), g(-10, 13, 12.6 * s)], [.8 * S, 1.5 * S, .9 * S], mat) for s in (-1, 1)]      # three ridges
    for s in (-1, 1): c.blob(g(4, 16.6, 14.4 * s), 2.2 * S, 'hollow' if empty else 'gaze')
    hinge = [g(-11, 14 * np.sqrt(max(0, 1 - (z / 14.4) ** 2)) + 1, z) for z in np.linspace(-14, 14, 13)]; c.tube(hinge, [1.6 * S], 'hollow')
    c.new(); R0 = [(-11, 14.4, 13), (-17, 14.8, 12), (-24, 11.6, 9), (-31, 6.4, 5)]
    for (x0, w0, h0), (x1, w1, h1) in zip(R0, R0[1:]):
        for z0, z1 in zip(np.linspace(-1, 1, 9), np.linspace(-1, 1, 9)[1:]):
            f = lambda x, w, h, z: g(x, 1.4 + h * np.sqrt(max(0, 1 - z * z)), w * z); a, b, d, e = f(x0, w0, h0, z0), f(x0, w0, h0, z1), f(x1, w1, h1, z1), f(x1, w1, h1, z0); N = T @ np.array([-.25, 1., (z0 + z1) * .8]); N /= np.linalg.norm(N); c.poly([a, b, d], mat, normal=N, new=False); c.poly([a, d, e], mat, normal=N, new=False)
    for x, w, h in R0[1:]: c.tube([g(x, 1.6 + h * np.sqrt(max(0, 1 - z * z)), w * z) for z in np.linspace(-1, 1, 11)], [.9 * S], mat)
    for i in range(5): t = i / 4; [c.tube([g(-15 - 4 * i, 2.4, (14.6 - 7.4 * t) * s), g(-20 - 4.2 * i, 1.8, (19.6 - 8 * t) * s)], [1.3 * S, .4 * S], mat) for s in (-1, 1)]
    if tail: c.tube([g(-31, 4), g(-46, 6 + 10 * sting), g(-68, 3 + 34 * sting)], [2.1 * S, 1.5 * S, .5 * S], mat)
    if empty: c.tube([g(20.4 * np.cos(a), 3.6, 19.6 * np.sin(a)) for a in np.linspace(-.9, .9, 11)], [1.5 * S], 'hollow')       # it has split in front: this is where one walks out
    if dent: [c.blob(g(3 + dx, 21.6 - dy, 6 + dz), (r * S, 1.4 * S, r * .8 * S), 'hollow') for dx, dy, dz, r in ((0, 0, 0, 4.2),)]; c.tube([g(7, 21.6, 1), g(11, 18, 5), g(9, 17, 10)], [.7 * S], 'hollow')


def reef(seed, lie=0):
    """Stones with fans and cushions on them."""
    def paint(c):
        r = np.random.default_rng(seed)
        for i in range(7): x = -20 + 6.6 * i; c.hull((x, 4 + 7 * np.sin((i + .5) * .45), r.uniform(-5, 4)), crag(int(r.integers(99)), 8, r.uniform(7, 12), 7), 'reef')
        for i in range(3):
            x = -13 + 13 * i + r.uniform(-2, 2); h = r.uniform(13, 20); q = 7 if lie else 0
            for a in np.linspace(-.9, .9, 7): b = a + (.75 if lie else 0); c.tube([(x, 12, 5), (x + h * .55 * np.sin(b), 12 + h * .6 * np.cos(b), 6), (x + h * np.sin(b * 1.05), 12 + h * np.cos(b * 1.05), 6)], [1.4, 1, .8], 'fan', new=a == -.9)
        for i in range(9): c.blob((r.uniform(-22, 22), r.uniform(2, 11), 11), (2.4, 1.8, 2), ('peach', 'fan', 'tipped')[i % 3])
    return 72, 48, 20, 8, paint, None


def lamp(size):
    """Her lantern. It stands on a stone, for somebody has thought of whoever comes after her."""
    def paint(c):
        S = size; y = 12 * S; post = lambda a: [(5 * S * np.cos(a), y, 5 * S * np.sin(a)), (5 * S * np.cos(a), y + 13 * S, 5 * S * np.sin(a))]
        c.hull((0, 5 * S, 0), crag(5, 12 * S, 7 * S, 9 * S), 'reef'); c.hull((8 * S, 2 * S, 4 * S), crag(8, 7 * S, 4 * S, 6 * S), 'reef'); c.hull((0, y, 0), drum(1, 5.4 * S, 14), 'gold')
        c.blob((0, y + 7 * S, 0), (4 * S, 5.4 * S, 4 * S), 'warm'); [c.tube(post(a), [.7], 'gold') for a in np.arange(5) * 1.257 + .3]
        c.hull((0, y + 14.6 * S, 0), drum(1.8, 5.8 * S, 14, 2 * S), 'gold'); c.tube([(-4 * S, y + 16 * S, 0), (0, y + 23 * S, 0), (4 * S, y + 16 * S, 0)], [.8], 'gold')
    return 34, 40, 17, 10, paint, (150, 110, 50)


def anchor(seed):
    """Whoever let it down went for a swim."""
    def paint(c):
        T = rot('z', 24); g = lambda x, y, z=0.: T @ np.array([x, y, z], float) + (0, 5, 0); c.tube([g(0, 0), g(0, 40)], [2.4], 'dark'); c.tube([g(-9, 33), g(9, 33)], [1.8], 'dark'); c.tube(bezier([g(-16, 12), g(-12, -4), g(0, -5), g(12, -4), g(16, 12)], 13), [1.4, 2.6, 1.4], 'dark'); c.tube([g(3.4 * np.cos(a), 44 + 3.4 * np.sin(a)) for a in np.linspace(0, 6.3, 13)], [1.2], 'dark')
        for i in range(9): c.tube([g(-1 - 3.4 * i, 47 - 5.6 * i + .28 * i * i), g(-3 - 3.4 * i, 43 - 5.6 * i + .28 * i * i)], [1.7, 1.5], 'dark' if i % 2 else 'stone')
        r = np.random.default_rng(seed); [c.blob(g(r.uniform(-2, 2), r.uniform(4, 34), 2.6), 1.6, ('peach', 'tipped', 'fan')[i % 3]) for i in range(7)]
        for i in range(5): c.hull((-12 + 6 * i, 1, 5), crag(i, 5, 3, 4), 'reef')
    return 62, 62, 20, 8, paint, None


def stands(lit, lie):
    return [(shell, 34, .98, 1.15, 'husk', -20), (grass, 20, .74, 1, lie), (grass, 128, .72, 2, lie), (reef, 676, .96, 1, lie), (grass, 716, .74, 3, lie), (anchor, 566, .60, 2), (grass, 640, .62, 2, lie), (shell, 168, .56, .62, 'husk3', 12, 1, True),
        (grass, 70, .50, 5, lie), (grass, 212, .44, 12, lie), (grass, 290, .46, 6, lie, True), (grass, 500, .44, 7, lie), (shell, 566, .42, .8, 'husk2', -24), (reef, 640, .44, 5, lie), (grass, 132, .38, 8, lie), (shell, 244, .40, .42, 'husk2', 20), (shell, 386, .40, .28, 'husk', -10), (shell, 332, .37, .18, 'husk3', 16), (grass, 598, .34, 9, lie), (grass, 440, .32, 10, lie), (grass, 262, .30, 11, lie)] + ([(lamp, LAMP, .84, .72)] if lit == 1 else [])


AIR = dict(shelf=('2c74a4', '58a8c0', '0c2450', '6c9cc4'), shelf_lit=('5ca8c4', '98d4d4', '18406c', '94bccc'), shelf_top=('90d8dc', 'c8f4e8', '2c6c8c', 'b0dce0'))
for i, p in enumerate(STATES): low.PLACES[p] = (*AIR[p], stands(i, 0)); low.PLACES[p + '_low'] = (*AIR[p], stands(i, 1))


# ---------------------------------------------------------------- the ground, in front, and the light

PULL = False


def floor(g, place):
    """Fine sand in ripples. PULL: a second before the current comes, stripes run over it, all the same way."""
    u, v, pick = g['u'], g['v'], g['pick']; k = STATES.index(place); cs = (('1c4878', '2c6494', '447ca8', '6498b8', '90b8c4'), ('3c7090', '5890a4', '80acb0', 'acc8b8', 'd8dcbc'), ('5c98a4', '84b4b0', 'b0ccb8', 'd8e0c0', 'f8f4d0'))[k]
    img = pick(.36 + .30 * (g['fine'] - .5) + .22 * (g['mid_'] - .5) + .24 * g['pool'] + .10 * np.sin(v / 5 + 2.4 * np.sin(u / 26) + 5 * g['mid_']), *cs)
    n = np.abs(np.sin(u / 21 + 2.2 * np.sin(v / 27)) + np.sin(v / 19 + 2 * np.sin(u / 33 + 1))); m = n < (.07, .09, .15)[k]; img[m] = img[m] * .72 + C('d8fff0') * (.12, .18, .30)[k]                                     # the net of light from above
    r = np.random.default_rng(7)
    for i in range(34): x, y, s = r.uniform(-230, 230), 40 + 210 * r.random() ** 1.4, r.uniform(1.4, 3); q = np.hypot((u - x) / s, (v - y) / s * .8); m = q < 1; img[m] = C(('d8e8ec', 'c8b0d4', 'f0d8b4')[i % 3]) * (.72 + .14 * k); m = (q >= 1) & (q < 1.35); img[m] *= .7                      # shells like buttons
    if k == 1: w = np.exp(-(((u + 8) / 80) ** 2 + ((v - 230) / 80) ** 2))[..., None]; img = img * (1 + .3 * w) + C('ffc070') * .20 * w
    if PULL:
        for i in range(26):
            y = 34 + 9.6 * i; x0 = r.uniform(-260, 0); L = r.uniform(110, 260); q = (u - x0) / L; m = (np.abs(v - y - 5 * np.sin(u / 60 + i)) < (1.5 + .012 * y) * np.clip(1 - np.abs(2 * q - 1), 0, 1) ** .5) & (q > 0) & (q < 1); img[m] = C(cs[4]) * 1.12 if i % 3 else C(cs[0]) * .8
    return img


for p in STATES: low.FLOORS[p] = (lambda p: lambda g: floor(g, p))(p)


def front(s, r, a, b):
    """Grass right in front of the lens, on both sides."""
    for i in range(230):
        x = r.random() * W; e = abs(x - W / 2) / (W / 2)
        if r.random() > .02 + .95 * e ** 3: continue
        L = 30 + 104 * e ** 3 + 24 * r.random(); lean = r.normal(0, 10) + 8; t = clamp((200 - s.yy) / L); wd = (2.4 + 3 * r.random()) * (1 - t) ** .7 + .5; s.put((np.abs(s.xx - x - lean * t * t - 4 * np.sin(t * 5 + i)) < wd) & (200 - s.yy < L), C(a) * (1 - .4 * r.random()) + C(b) * .35 * r.random())


for p, n in zip(STATES, (('0c2c54', '2c7088'), ('184c70', '4c98a0'), ('28708c', '7cc4bc'))): low.FRONTS[p] = front; low.NEAR[p] = n
low.RAYS |= dict(shelf=('b0f0ff', 60, -40, 50, 10), shelf_lit=('d0fff0', 60, -40, 50, 10), shelf_top=('fcffe0', 92, -40, 40, 13))


def ground(place):
    """Twice: as it lies there, and with the stripes of the current."""
    global PULL; keep = low.PLACES[place]
    for PULL, name in ((True, place + '_pull'), (False, place)): low.PLACES[name] = keep; low.FLOORS[name] = low.FLOORS[place]; low.ground(name)


def light(img):
    """The lantern is lit: its glass is the brightest spot of the layer, and a warm ring lies around it."""
    a = img.astype(np.float32) / 255; h, w = a.shape[:2]; yy, xx = np.mgrid[0:h, 0:w]; al = a[..., 3]; col = a[..., :3]
    brass = (al > .5) & (col[..., 0] > col[..., 2] * 1.05); y, x = (np.nonzero(brass)[0].mean() + 1, np.nonzero(brass)[1].mean()); q = np.hypot(xx - x, yy - y)
    col[brass] = clamp(col[brass] * (1.5, 1.3, 1)); glass = (((xx - x) / 3.2) ** 2 + ((yy - y) / 4.6) ** 2 < 1) & (al > .5); col[glass] = C('ffdc88'); col[((xx - x) / 1.8) ** 2 + ((yy - y - 1) / 2.8) ** 2 < 1] = C('fffce8')
    k = np.round(.6 * np.exp(-(q / 14) ** 2) * 9) / 9 * ~glass * (q < w / 2 - 1) * (yy > 0); out = k + al * (1 - k); a[..., :3] = (C('ffc468') * k[..., None] + col * (al * (1 - k))[..., None]) / np.maximum(out, 1e-6)[..., None]; a[..., 3] = out; return (clamp(a) * 255).astype(np.uint8)


def mid(place):
    write = low.write; low.write = lambda n, L, script: write(n, [(*t[:4], light(t[4]), *t[5:]) if t[0] == LAMP else t for t in L], script)
    try: low.mid(place); low.mid(place + '_low')
    finally: low.write = write


if __name__ == '__main__':
    a = sys.argv[1:]
    for p in [x for x in a if x in STATES] or STATES:
        for t in [x for x in a if x not in STATES] or ['far', 'mid', 'ground', 'near', 'rays']: far(p) if t == 'far' else ground(p) if t == 'ground' else mid(p) if t == 'mid' else getattr(low, t)(p)
