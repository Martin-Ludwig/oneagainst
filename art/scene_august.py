"""Paints the layers of the places of Whitecap, a seaside resort under years of snow: python3 art/scene_august.py [place] [layer]

doors    doors of every colour in a row as far as the horizon, and behind none of them is there a house
market   stalls under hoods of snow in the afternoon; orange is the only strong colour
july     the bath as it was left on the last day of July: a slide, frozen towels, a ball in the middle of its flight, and one house of glass with summer in it
thaw     the market again, wet and golden

The snow is never white but a light blue. White is left to those who stand on it.
"""
import sys
import numpy as np
import scene_low as low
import snowfolk
from clock import disc, drum
from raster import bezier, crag, rot, slab
from scene import C, W, clamp, noise, over, ramp, save
from scene_low import H, XX, YY, finish, glow, sky, soft
from snow import WINTER, cap, carrot, hexc, line

low.SEA = WINTER | {'snow': WINTER['snow']}
low.SCRIPT = 'scene_august.py'


def hills(img, base, amp, seed, lit, shade, wide=90):
    h = noise(H, W, wide, 3, seed)[0:1]; top = base - (h - .5) * amp * 2; g = np.gradient(gauss(top[0]))[None]; k = clamp(.55 - g * 1.6 + .25 * (noise(H, W, 30, 3, seed + 1) - .5) - (YY - top) / 90)[..., None]; return over(img, C(shade) * (1 - k) + C(lit) * k, soft(YY - top)), top[0]


def gauss(v): return np.convolve(np.pad(v, 9, 'edge'), np.ones(19) / 19, 'valid')


def snowcap(img, x, y, w, h, tone='f4faff', shade='a8c0e0'):
    t = (XX - x) / w; top = y - h * np.sqrt(np.clip(1 - t ** 2, 0, 1)); m = (np.abs(t) < 1) & (YY > top) & (YY < y + 1.2 + .8 * np.sin(XX / 2.6)); img[m] = C(tone); img[m & (YY > y - h * .25)] = C(shade)


def shade_(img, x, y, w, h, k=.72):
    """A blue shadow lies to the right of everything."""
    q = ((XX - x - w * .5) / w) ** 2 + ((YY - y) / h) ** 2 < 1; img[q] = img[q] * k + C('7090d0') * (1 - k) * .7


# ---------------------------------------------------------------- what is far away

DOORS = ('e8b040', '3ca8b0', 'e884a8', '58a868', '7c74c0', 'e8dcc8', '4c78c0')


def door(img, x, y, h, col, haze, hc):
    """A door in its frame. h: how high it is."""
    w = h * .25; mix = lambda c: C(c) * (1 - haze) + hc * haze; shade_(img, x + w, y, h * .5, h * .07)
    img[(np.abs(XX - x) < w * 1.34) & (YY < y) & (YY > y - h * 1.08)] = mix('f0ece4'); img[(XX > x + w) & (XX < x + w * 1.34) & (YY < y) & (YY > y - h * 1.08)] = mix('a8a8c0')
    m = (np.abs(XX - x) < w) & (YY < y) & (YY > y - h * .98); img[m] = mix(col)
    if h > 13:
        for a in (.28, .70): p = (np.abs(np.abs(XX - x) - w * .48) < w * .30) & (np.abs(YY - y + h * a) < h * .15); img[p] = mix(col) * .78
        img[np.hypot(XX - x + w * .72, YY - y + h * .46) < max(h * .035, .8)] = mix('fff0a8')
    img[(np.abs(XX - x) < w * 1.7) & (YY >= y - 1) & (YY < y + h * .05)] = mix('8090b8'); snowcap(img, x, y - h * 1.06, w * 1.6, h * .16)


def far_doors():
    img = sky((0, '5c90d0'), (.3, '94c0e8'), (.52, 'd4e4f0'), (.66, 'ffe4c8'), (.72, 'fff0dc'), (1, 'b4cce8')); glow(img, 560, 176, 150, 'fff0c0', .30); hc = C('ecE4e4')
    cl = noise(H * 3, W, 120, 5, 21)[::3]; img = over(img, np.broadcast_to(C('fff4ec'), img.shape), clamp((cl - .55) * 5) * np.interp(YY, [10, 50, 130, 176], [.2, .7, .5, 0]))
    m = (YY > 190) & (YY < 200); img[m] = ramp(clamp((YY - 190) / 10), [(0, 'b4d4e8'), (1, 'd8e8f0')])[m]                                       # a sea that has stopped
    img, _ = hills(img, 194, 13, 4, 'f4f0f0', 'a8c0e0', 110)
    for x, s in ((96, .8), (150, .55), (610, .7), (572, .5), (664, .9)):                                                                        # sunshades with white caps on the slopes
        y = 192 + 4 * s; img[(np.abs(XX - x) < .9 * s + .3) & (YY < y) & (YY > y - 22 * s)] = C('8c7c94'); t = np.abs(XX - x) / (13 * s); r = (t < 1) & (YY > y - 30 * s + 7 * s * t ** 2) & (YY < y - 20 * s); img[r] = np.where((np.floor((XX - x) / (4.4 * s)) % 2 == 0)[..., None], C('5cb8c0'), C('f0e8dc'))[r]; snowcap(img, x, y - 25 * s, 10 * s, 6 * s)
    img, _ = hills(img, 206, 9, 9, 'e8f0fa', '98b4dc', 80)
    road = np.abs(XX - 368 - 26 * np.sin((YY - 196) / 21)) < 2 + (YY - 198).clip(0) * 1.1; q = road & (YY > 199); img[q] = (img * .86 + C('8cacd8') * .10)[q]        # the road between them, trodden every day
    n = 11
    for i in range(n):                                                                                                                                # far doors first
        t = i / (n - 1); z = t ** 1.55; h = 8 + 74 * z; y = 199 + 28 * z; xc = 368 + 20 * np.sin(t * 5) * (1 - t); hz = (1 - t) * .34
        door(img, xc - (9 + 330 * z), y, h, DOORS[i % 7], hz, hc)
        door(img, xc + (12 + 316 * z), y + 1, h * .96, DOORS[(i * 3 + 2) % 7], hz, hc)
    finish(img, 'doors', .6, .22)


def stall(img, x, y, s, k, warm=0., kind=0, haze=.3, hc=None):
    """A stall of the market from far: a counter, a hood of cloth in stripes, snow on it, and a lamp."""
    mix = lambda c: (C(c) * (1 - haze) + hc * haze) * (1 + .1 * warm); w = 30 * s; top = y - 38 * s; shade_(img, x + w * .5, y, w, 3.4 * s); inside = (np.abs(XX - x) < w * .92) & (YY < y) & (YY > top); img[inside] = mix('50507c'); img += (np.exp(-(((XX - x) / (w * .8)) ** 2 + ((YY - y + 22 * s) / (13 * s)) ** 2)) * inside * .42)[..., None] * C('ffc880')
    for a in (-1, 1): img[(np.abs(XX - x - a * w * .92) < 1.4 * s) & (YY < y) & (YY > top)] = mix('745c74')
    c = (np.abs(XX - x) < w) & (YY < y) & (YY > y - 14 * s); img[c] = mix('8c7484'); img[c & (np.floor(XX / (6 * s)) % 2 == 0)] = mix('7c647c'); img[(np.abs(XX - x) < w * 1.05) & (np.abs(YY - y + 14.6 * s) < 1.3 * s)] = mix('c0a8a4')
    r = np.random.default_rng(k)
    for i in range(int(12)):                                                                                                                      # noses, sorted by size
        a = x + (i / 11 * 2 - 1) * w * .82; L = (3 + 4 * (i % 4) / 3) * s; m = (np.abs(XX - a) < 1.7 * s * (YY - y + 15 * s + L * 2) / (L * 2)) & (YY < y - 15 * s) & (YY > y - 15 * s - L * 2); img[m] = mix('f08838' if i % 2 else 'e07028')
    h = np.abs(XX - x) / (w * 1.18); rf = (h < 1) & (YY > top - 9 * s + 5 * s * h) & (YY < top + 5 * s + 1.6 * s * np.abs(np.sin((XX - x) / (3.2 * s)))); img[rf] = np.where((np.floor((XX - x) / (7 * s)) % 2 == 0)[..., None], mix(('8c9cc4', 'a494bc', '84a8b8')[kind % 3]), mix('e0dce4'))[rf]; snowcap(img, x, top - 3 * s, w * 1.12, 10 * s, 'f8f8fc' if not warm else 'fff4d8', 'b0b8dc' if not warm else 'dcb8a8')


def chain(img, x0, y0, x1, y1, sag, on=1., n=9):
    t = clamp((XX - x0) / (x1 - x0)); y = y0 + (y1 - y0) * t + sag * 4 * t * (1 - t); img[(np.abs(YY - y) < .7) & (XX > x0) & (XX < x1)] = C('50507c')
    for i in range(1, n): u = i / n; a, b = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u + sag * 4 * u * (1 - u) + 3; glow(img, a, b, 10, 'ffd890', .34 * on); img[np.hypot(XX - a, YY - b) < 2.2] = C('fff0b8')


def far_market(gold=False):
    if not gold: img = sky((0, '5c6cb0'), (.32, '949ccc'), (.55, 'd4c0d8'), (.7, 'fcdcc8'), (1, 'a8b8dc')); hc = C('d8d0e4')
    else: img = sky((0, '4c9cd4'), (.3, '9cd0e8'), (.52, 'ffecb8'), (.68, 'ffd880'), (1, 'e4c098')); hc = C('ffe4b0')
    if gold: glow(img, 360, 168, 230, 'ffe898', .40)
    cl = noise(H * 3, W, 120, 5, 33)[::3]; img = over(img, np.broadcast_to(C('f0e0f0' if not gold else 'fffce8'), img.shape), clamp((cl - .53) * 5) * np.interp(YY, [10, 60, 140, 180], [.3, .7, .5, 0]))
    img, _ = hills(img, 192, 18, 14, 'f0ecf4' if not gold else 'fff0c8', 'a4b0dc' if not gold else 'd8b8a0', 100)
    for x, h, w in ((286, 46, 26), (322, 60, 22), (412, 54, 24), (452, 42, 28), (240, 36, 26), (498, 34, 26)):                                         # houses of the resort at the end of the street: rounded gables under thick hats
        y = 200; col = (C('9ca0c8') if not gold else C('e8b890')) * .72 + hc * .28; m = (np.abs(XX - x) < w / 2) & (YY < y) & (YY > y - h + np.abs(XX - x) * .7); img[m] = col; snowcap(img, x, y - h + 6, w * .62, 11, 'f8f8fc' if not gold else 'fff4d8', 'b8bce0' if not gold else 'e4c0a8')
        for i in (-1, 1):
            for j in range(int(h // 18)): p = (np.abs(XX - x - i * w * .22) < 2) & (np.abs(YY - y + 10 + 14 * j) < 3); img[p] = C('ffdca0')
    for i, (x, y, s) in enumerate(((304, 206, .42), (424, 206, .42), (262, 211, .60), (466, 211, .60), (200, 218, .9), (528, 218, .9), (112, 230, 1.42), (618, 230, 1.42))): stall(img, x, y, s, i, 1. * gold, i // 2 + i % 2, .42 - .05 * (i // 2), hc)
    chain(img, 60, 92, 300, 150, 10, 1 - .5 * gold); chain(img, 430, 150, 670, 92, 10, 1 - .5 * gold)
    if gold:                                                                                                                                        # what was hard drips from every roof
        r = np.random.default_rng(6)
        for _ in range(110): x = r.uniform(60, 664); y = r.uniform(150, 224); 
        for x, y, s in ((112, 176, 1.42), (618, 176, 1.42), (200, 184, .9), (528, 184, .9)):
            for i in range(9): a = x + (i / 8 * 2 - 1) * 33 * s; L = r.uniform(3, 9) * s; img[(np.abs(XX - a) < .9) & (YY > y + 4 * s) & (YY < y + 4 * s + L)] = C('f0ffff'); img[np.hypot(XX - a, YY - y - 10 * s - L * 1.6) < 1.1] = C('ffffff')
    finish(img, 'thaw' if gold else 'market', .7, .12)


def far_thaw(): far_market(True)


def far_july():
    img = sky((0, '3c88b8'), (.3, '78bcd8'), (.54, 'bce4ec'), (.7, 'e8f4f0'), (1, 'a4c8e0')); d = np.hypot(XX - 150, YY - 62); glow(img, 150, 62, 90, 'fffce0', .34); img[d < 15] = C('fffce8')                 # a sun that has stopped being warm
    cl = noise(H * 3, W, 130, 5, 41)[::3]; img = over(img, np.broadcast_to(C('ffffff'), img.shape), clamp((cl - .57) * 5) * np.interp(YY, [10, 60, 130, 170], [.2, .5, .4, 0]))
    m = (YY > 176) & (YY < 204); img[m] = ramp(clamp((YY - 176) / 28), [(0, '88c4d8'), (1, 'c4e8f0')])[m]
    for k, (y, a) in enumerate(((184, 5), (192, 7), (200, 9))):                                                                                       # waves that stand still
        t = y - a * np.abs(np.sin(XX / (17 + 5 * k) + k * 2)) ** .7; img[(YY > t) & (YY < t + 1.6)] = C('ffffff'); q = (YY >= t + 1.6) & (YY < y + 2); img[q] = (C('6cb0d0') * (1 + .10 * k))[None]
    img, _ = hills(img, 208, 8, 18, 'f0f8fc', 'a0c4e0', 120)
    gx, gy = 366, 210                                                                                                                              # the house of glass: summer is still in there
    glow(img, gx, gy - 34, 86, 'c8f8a0', .34); w = 50; hgt = 34; dome = ((XX - gx) / w) ** 2 + ((YY - gy + hgt) / 32) ** 2 < 1; body = (np.abs(XX - gx) < w) & (YY < gy) & (YY > gy - hgt) | dome & (YY <= gy - hgt)
    leaf = noise(H, W, 11, 3, 5); img[body] = ramp(clamp(leaf * 1.1 - .1 + (gy - YY) / 260), [(0, '286c50'), (.45, '4ca858'), (.75, '98d868'), (1, 'f0f8a8')])[body]
    tr = np.abs(XX - gx + 6 - 7 * np.sin((gy - YY) / 30)) < 2.4; img[tr & body & (YY > gy - 40)] = C('8c6440')
    for a in np.linspace(-2.9, -.2, 7): u, v = XX - gx + 6 - 7 * np.sin(40 / 30), YY - gy + 40; al = u * np.cos(a) + v * np.sin(a) * 1.0; of = -u * np.sin(a) + v * np.cos(a) - .024 * al ** 2; img[body & (al > 0) & (al < 27) & (np.abs(of) < 2.8 * (1 - al / 30))] = C('2c7c4c')       # a tired palm
    for r, c in ((9, 'e8b040'), (5, 'f0ece4')): img[body & (np.hypot((XX - gx - 27) / 1.3, (YY - gy + 3)) < r)] = C(c)
    fr = body & ((np.abs((XX - gx) % 12.5 - 6.2) < .8) | (np.abs((YY - gy) % 17) < 1)); img[fr] = C('e8f8f4'); rim = dome & ~(((XX - gx) / (w - 2.4)) ** 2 + ((YY - gy + hgt) / 29.6) ** 2 < 1) & (YY <= gy - hgt); img[rim] = C('f8ffff'); snowcap(img, gx, gy - hgt - 25, 27, 8, 'ffffff', 'b8dcec'); snowcap(img, gx - 34, gy - 1, 24, 6); snowcap(img, gx + 38, gy - 1, 22, 7)
    hx, hy = gx + 13, gy - 7; img[(np.hypot(XX - hx, YY - hy) < 3.8)] = C('f4d8a0'); [img.__setitem__((np.hypot((XX - hx - s), (YY - hy + 6) / 3.4) < 1.1), C('f4d8a0')) for s in (-1.8, 1.8)]; img[np.hypot(XX - hx + 2, YY - hy) < .9] = C('302848')       # somebody very small is in there
    for i, (x, col) in enumerate(((36, '3ca8b0'), (74, 'e8b040'), (110, 'e884a8'), (144, '3ca8b0'))):                       # bathing huts
        s = 1.0 - .10 * (i % 4); y = 214; w = 15 * s; h = 44 * s; shade_(img, x + w, y, w, 2.6); m = (np.abs(XX - x) < w) & (YY < y) & (YY > y - h + np.abs(XX - x) * .7); img[m] = np.where((np.floor((XX - x + 90) / (5 * s)) % 2 == 0)[..., None], C(col) * .8 + C('d8e8f0') * .2, C('f0f0ec'))[m]; img[(np.abs(XX - x) < w * .42) & (YY < y) & (YY > y - h * .58)] = C('685c84')
        t = np.abs(XX - x) / (w * 1.25); r = (t < 1) & (YY > y - h - 5 * s + 12 * s * t) & (YY < y - h + 3 * s + 11.6 * s * t); img[r] = C('f8fcff')
    x0 = 566                                                                                                                                         # the slide, and it ends in a drift
    for a in (-6, 6): img[(np.abs(XX - x0 - a) < 1.3) & (YY < 212) & (YY > 142)] = C('8478a0')
    img[(np.abs(XX - x0) < 6) & (YY < 212) & (YY > 144) & (np.floor(YY) % 7 < 1.4)] = C('8478a0'); t = clamp((XX - x0) / 92); y = 142 + 62 * t ** 1.0 + 7 * np.sin(t * 9.4); m = (XX > x0 - 8) & (XX < x0 + 90); img[m & (np.abs(YY - y) < 4)] = C('f0b848'); img[m & (np.abs(YY - y + 2.6) < 1.6)] = C('fce0a0'); [img.__setitem__((np.abs(XX - x0 - u) < 1.1) & (YY > 142 + 62 * u / 92 + 9) & (YY < 212), C('8478a0')) for u in (34, 64)]; snowcap(img, x0 + 92, 211, 32, 15); snowcap(img, x0 + 2, 141, 12, 5)
    finish(img, 'july', .7, .12)


# ---------------------------------------------------------------- what stands around

def sill(seed, mat, tall=74):
    """A door without a house. Each has a step, a mat, a slot for letters, and somebody has swept."""
    def paint(c):
        w = tall * .24; c.hull((0, 2, 4), slab(w + 8, 2, 13, .8), 'stone'); [c.hull((s * (w + 2.6), tall / 2 + 3, 0), slab(2.8, tall / 2, 3.4, .6), 'cream') for s in (-1, 1)]; c.hull((0, tall + 5.4, 0), slab(w + 7, 3, 4.6, .8), 'cream')
        c.hull((0, tall / 2 + 3, 0), slab(w, tall / 2, 1.8, .3), mat)
        for y, h in ((.74, .17), (.28, .19)):
            for s in (-1, 1): c.hull((s * w * .46, 4 + tall * y, 2.2), slab(w * .33, tall * h, .7, .5), mat); c.tube([(s * w * .46 - w * .3, 4 + tall * (y - h) + 1, 3.2), (s * w * .46 + w * .3, 4 + tall * (y - h) + 1, 3.2)], [.5], mat)
        c.hull((0, 4 + tall * .5, 2.6), slab(5, 1.5, .6, .3), 'brass'); c.blob((w * .78, tall * .46, 3.4), 2, 'brass'); c.hull((0, tall * .9 + 2, 2.6), slab(3, 2.6, .5, .6), 'brass')
        c.hull((0, 4.4, 13), slab(w * .8, .6, 6, .2), ('edge', 'coat', 'green')[seed % 3]); [c.tube([(-w * .8 + i * w * .16, 5.2, 19), (-w * .8 + i * w * .16, 4, 21)], [.5], 'cream') for i in range(11)]
        r = np.random.default_rng(seed); c.hull((0, tall + 11, 0), crag(seed, w + 8, 6, 7.4, 26, .08), 'snow'); [c.tube([(x, tall + 4, 4.6), (x, tall + 4 - l, 4.8)], [1.2, .3], 'ice') for x, l in zip(r.uniform(-w, w, 5), r.uniform(4, 11, 5))]
        c.hull((-w - 10, 4, 4), crag(seed + 3, 10, 7, 9, 20, .1), 'snow'); c.hull((w + 11, 3, 2), crag(seed + 5, 8, 5.4, 8, 20, .1), 'snow')
        if seed % 2: c.tube([(w + 8, tall * .74, 1), (w + 13, tall * .78, 2), (w + 13, tall * .70, 2)], [.9], 'soot'); c.hull((w + 13, tall * .64, 2), slab(2.6, 4, 2.6, .6), 'brass'); c.blob((w + 13, tall * .64, 4.6), 2, 'air')
        else: c.blob((w + 6, 7.4, 12), (3.4, 3.4, 3.4), 'coral'); c.hull((w + 6, 14, 12), crag(2, 5, 4.6, 5, 16, .1), 'snow')
    return tall * .5 + 50, tall + 24, 24, 9, paint, (150, 110, 60) if seed % 2 else None


def folk(who, k=1., wave=1., yaw=0, thaw=0):
    def paint(c): snowfolk.body(c, (0, 0, 0), rot('y', -90 + 34 + yaw), who, k, wave, thaw=bool(thaw))
    return 62 * k + 10, 74 * k + 14, 22, 9, paint, None


def sledge():
    """The post comes on runners. The parcels have been waiting for somebody to sign."""
    def paint(c):
        for z in (-9, 9): c.tube([(-26, 2, z), (22, 2, z), (30, 6, z), (31, 13, z)], [1.5], 'wood'); [c.tube([(x, 2, z), (x, 9, z)], [1.3], 'wood') for x in (-18, 0, 16)]
        c.hull((-2, 10, 0), slab(24, 1.4, 11, .4), 'wood')
        for x, w, h, m in ((-14, 10, 9, 'brown'), (9, 9, 6, 'crate'), (-10, 6, 5, 'brown')): y = 11.4 if x != -10 else 30; c.hull((x, y + h, 0), slab(w, h, 8, .7), m, R=rot('y', x)); c.hull((x, y + h, 0), slab(w + .3, h + .3, 1, .2), 'aqua', R=rot('y', x)); c.hull((x, y + h, 0), slab(1, h + .4, 8.4, .2), 'aqua', R=rot('y', x))
        c.hull((9, 25, 0), crag(3, 10, 3.6, 8, 18, .1), 'snow'); c.tube(bezier([(31, 13, 0), (44, 8, 4), (50, 1, 8)], 9), [.7], 'edge')
    return 92, 52, 22, 9, paint, None


def booth(seed):
    """A stall. Noses lie on it in crates, sorted by how cold one is."""
    def paint(c):
        for x in (-30, 30):
            for z in (-11, 11): c.tube([(x, 0, z), (x, 62, z)], [1.7], 'wood')
        c.hull((0, 11, 2), slab(29, 11, 11, .8), 'wood'); [c.mark((x, y, 13.4), -1) for x in np.arange(-28, 29, 7) for y in np.arange(1, 22, .7)]; c.hull((0, 23, 3), slab(32, 1.4, 14, .5), 'edge')
        for i, x in enumerate((-20, 0, 20)):
            c.hull((x, 27, 5), slab(9, 3.4, 9, .5), 'crate', R=rot('x', 16)); [carrot(c, (x - 6 + 4 * j, 32 - 1.2 * n, -1 + 6 * n), (x - 6 + 4 * j + .6, 29 - 1.6 * n, 7 + 6 * n + 2 * i), 1.5 + .4 * i, n == 0) for n in range(2) for j in range(4)]; c.hull((x, 22, 17.6), slab(4.6, 3, .4, .3), 'paper'); line(c, (x - 3, 22.4, 18.4), (x + 3, 22.4, 18.4), hexc('504878'))
        m = ('wool', 'shawl', 'apron')[seed % 3]
        for i in range(9): x = -32 + 8 * i; c.poly([(x - 4, 66, -4), (x + 4, 66, -4), (x + 4, 55, 21), (x - 4, 55, 21)], m if i % 2 else 'cream', normal=(0, .8, .6)); c.tube([(x - 3, 55, 21), (x, 51, 21.6), (x + 3, 55, 21)], [1.6], m if i % 2 else 'cream')
        c.hull((0, 68, 4), crag(seed + 2, 36, 7, 15, 30, .06), 'snow'); [c.tube([(x, 52, 21), (x, 52 - l, 21)], [1.1, .3], 'ice') for x, l in ((-25, 6), (-9, 9), (6, 5), (24, 8))]
        c.tube([(16, 55, 14), (16, 49, 14)], [.5], 'soot'); c.hull((16, 45, 14), slab(3, 4, 3, .8), 'brass'); c.blob((16, 45, 17), 2.6, 'air')
        c.hull((-37, 5, 8), crag(seed + 7, 9, 7, 9, 20, .1), 'snow')
    return 98, 84, 26, 9, paint, (150, 96, 50)


def barrow():
    def paint(c):
        c.hull((22, 7, 0), disc(1.6, 7, 16), 'soot'); c.hull((22, 7, 0), disc(2, 3, 12), 'brass')
        for z in (-8, 8): c.tube([(22, 7, z * .5), (-10, 13, z), (-34, 20, z)], [1.5], 'wood'); c.tube([(-12, 13, z), (-15, 0, z)], [1.4], 'wood')
        c.hull((0, 18, 0), slab(17, 6, 11, 2), 'aqua'); r = np.random.default_rng(1); [carrot(c, (r.uniform(-13, 13), 25 + r.uniform(0, 6), r.uniform(-7, 7)), (r.uniform(-16, 16), 26 + r.uniform(0, 7), r.uniform(-2, 14)), 2.4) for _ in range(13)]
    return 82, 46, 24, 10, paint, None


def lamp(lit=1):
    """A street lamp, a little bowed under its hat of snow."""
    def paint(c):
        c.hull((0, 3, 0), drum(3, 6, 12, 4), 'soot'); c.tube(bezier([(0, 4, 0), (0, 40, 0), (0, 62, 0), (10, 66, 0), (16, 62, 0)], 13), [2, 1.6, 1.4], 'soot'); [c.tube([(0, y, 0), (0, y + 1.6, 0)], [3], 'brass') for y in (16, 38)]
        c.hull((16, 58, 0), drum(1.4, 6.6, 12, 3), 'soot'); c.hull((16, 51, 0), drum(5.6, 3.6, 8, 5.4), 'air' if lit else 'ice'); c.hull((16, 44.6, 0), drum(.8, 4.4, 10), 'soot'); c.hull((16, 62, 0), crag(5, 8, 5, 8, 20, .08), 'snow'); c.hull((-2, 2, 6), crag(8, 9, 4, 6, 18, .1), 'snow')
        c.poly([(1.6, 34, 2), (13, 34, 2), (13, 26, 2.4), (7, 23, 2.4), (1.6, 26, 2)], 'wool'); carrot(c, (5, 31, 3), (10, 27, 3.4), 1.4)
    return 50, 78, 22, 8, paint, (170, 110, 60)


def drift(seed, what=0):
    """Snow, and something of the summer looks out of it: a sand castle, a bucket, a rubber ring."""
    def paint(c):
        for x, y, z, r in ((-14, 4, 0, 17), (9, 6, -3, 19), (26, 2, 3, 11)): c.hull((x, y, z), crag(seed + 40 + int(x), r, r * .62, r * .8, 28, .07), 'snow')
        if what == 1: K = rot('y', 20) @ rot('z', -24); c.hull((-6, 17, 8), drum(6.4, 5, 14, 7), 'candy', R=K); c.hull((-6, 23, 8), drum(.8, 7.6, 14), 'cream', R=K)
        elif what == 2: [c.tube([np.array([2, 15, 10]) + rot('x', -30) @ np.array([11 * np.cos(a), 11 * np.sin(a), 0]) for a in np.linspace(i * .785, i * .785 + .8, 5)], [4], 'sun' if i % 2 else 'cream', new=True) for i in range(8)]
        elif what == 3: [c.hull((x, 14 + h, 7), drum(h, 4.4, 10, 3.6), 'sand') for x, h in ((-10, 5), (0, 8), (10, 5))]; c.hull((0, 13, 7), slab(14, 4, 4, .6), 'sand'); c.tube([(0, 30, 7), (0, 39, 7)], [.6], 'wood'); c.poly([(0, 39, 7), (8, 36.6, 7), (0, 34, 7)], 'aqua')
    return 88, 46, 22, 10, paint, None


def shade(seed):
    """A sunshade with a deck chair, and the towel on it could be used as a shelf."""
    def paint(c):
        c.tube([(0, 0, 0), (-3, 60, 0)], [1.8, 1.5], 'wood'); n = 10; top = np.array([-3.4, 68, 0]); rim = [np.array([-3 + 32 * np.cos(a), 52 - 5 * np.cos(a), 30 * np.sin(a)]) for a in np.arange(n) * 2 * np.pi / n]
        for i in range(n): a = (i + .5) * 2 * np.pi / n; c.poly([top, rim[i], rim[(i + 1) % n]], ('candy', 'aqua', 'sun')[seed % 3] if i % 2 else 'cream', normal=(np.cos(a), 1, np.sin(a)))
        c.hull((-3, 65, 0), crag(seed, 22, 9, 20, 26, .07), 'snow'); c.tube([(-3.4, 70, 0), (-3.6, 79, 0)], [1.2], 'wood')
        for z in (4, 18): c.tube([(12, 0, z), (34, 22, z)], [1.3], 'wood'); c.tube([(38, 0, z), (14, 12, z)], [1.3], 'wood')
        for i in range(7): a, b = np.array([13 + 3.2 * i, 9 - abs(i - 2) * 1.4 + 1.9 * i, 11.]), None; c.hull(a, slab(2, .8, 7.4, .3), 'aqua' if i % 2 else 'cream', R=rot('z', 24))
        c.hull((42, 7, 14), slab(1.4, 8, 6.4, .3), 'candy', R=rot('z', 8)); [c.hull((43.8 + .1 * y, 7 + y, 14), slab(.4, .9, 6.5, .1), 'cream', R=rot('z', 8)) for y in (-4, 0, 4)]; c.hull((24, 3, 22), crag(3, 14, 4, 6, 18, .1), 'snow')
    return 96, 84, 24, 9, paint, None


def caught():
    """A ball in the middle of its flight, and the splash below it, all one piece of ice."""
    def paint(c):
        r = np.random.default_rng(4)
        for i in range(9): a = i * .7; R0 = rot('z', -20 * np.cos(a)) @ rot('x', 20 * np.sin(a)); h = r.uniform(12, 24); c.hull((9 * np.cos(a), h * .4, 7 * np.sin(a)), [(rot('y', t) @ np.array([1, .2, 0]), 4) for t in np.arange(5) * 72] + [((0, 1, 0), h * .6), ((0, -1, 0), h * .5)], 'ice' if i % 2 else 'deep', R=R0)
        c.tube(bezier([(0, 10, 0), (4, 30, 0), (-2, 44, 0), (3, 56, 0)], 9), [5, 3, 2.4, 4], 'ice'); o = np.array([4, 66, 0]); T = rot('z', 24)
        for i in range(6): c.tube([o + T @ (11 * np.array([np.cos(b) * np.cos(a), np.sin(b), np.cos(b) * np.sin(a)])) for a in (np.pi * i / 3,) for b in np.linspace(-1.5, 1.5, 9)], [1, 6, 1], ('candy', 'cream', 'sun', 'cream', 'aqua', 'cream')[i])
        [c.blob((x, y, 6), 1.5, 'ice') for x, y in ((-10, 40), (14, 44), (-12, 58), (18, 58))]
    return 60, 84, 20, 8, paint, None


def ladder():
    """The way into the pool, in case it ever comes back."""
    def paint(c):
        for z in (-8, 8): c.tube([(-12, 2, z), (-12, 30, z), (-6, 36, z), (2, 32, z), (3, 0, z)], [1.7], 'hoop')
        [c.tube([(3, y, -8), (3, y, 8)], [1.5], 'hoop') for y in (6, 14, 22)]; c.hull((-18, 1, 0), slab(18, 3, 16, .6), 'stone'); [c.hull((x, 4.3, z), slab(3.4, .4, 3.4, .1), 'aqua' if (i + j) % 2 else 'cream') for i, x in enumerate((-31, -23, -15)) for j, z in enumerate((-10, -3, 4, 11))]; c.hull((-12, 38, 8), crag(2, 4, 2, 2, 12, .1), 'snow'); c.hull((14, 1, 0), crag(6, 14, 4, 14, 20, .1), 'snow')
    return 74, 48, 50, 10, paint, None


def puddled(seed):
    """What is left of a drift when nobody holds it any more: the first green looks out."""
    def paint(c):
        c.blob((0, .4, 6), (26, 1, 10), 'wave'); c.hull((-8, 3, -2), crag(seed, 15, 8, 10, 24, .08), 'snow'); r = np.random.default_rng(seed)
        for i in range(12): x, z = r.uniform(-2, 26), r.uniform(-6, 5); h = r.uniform(7, 14); c.tube([(x, 0, z), (x + r.normal(0, 2), h, z)], [1, .3], 'green'); i % 3 == 0 and c.blob((x, h + 1, z), (2, 2.4, 2), ('shawl', 'white', 'sun')[i % 2])
    return 66, 30, 22, 12, paint, None


low.PLACES |= {   # near and far air, darkest tone, tone in the shade, then what stands where
    'doors': ('88a8d8', 'dce8f4', '24305c', 'b0c4e8', [(sill, 34, .92, 1, 'aqua', 84), (sill, 690, .90, 2, 'candy', 84), (sill, 132, .58, 3, 'post', 78), (sill, 588, .56, 5, 'green', 76), (folk, 100, .74, 1, .8, 1., 10), (sledge, 632, .68), (sill, 206, .38, 4, 'coat', 70), (sill, 520, .37, 7, 'sun', 70), (folk, 168, .46, 2, .74, .8), (drift, 560, .46, 4, 0), (sill, 262, .27, 6, 'candy', 64), (sill, 466, .27, 9, 'aqua', 64), (drift, 60, .54, 3, 1)]),
    'market': ('8c98cc', 'dcd4e8', '28285c', 'b8b8e0', [(booth, 40, .88, 1), (booth, 686, .86, 2), (booth, 138, .52, 3), (booth, 584, .50, 4), (barrow, 116, .74), (lamp, 622, .66), (folk, 650, .76, 3, .84, .3, -8), (lamp, 206, .44), (folk, 180, .50, 0, .74, .2), (folk, 534, .46, 4, .70, .6), (booth, 238, .32, 5), (booth, 490, .31, 6), (lamp, 452, .28), (lamp, 276, .27)]),
    'july': ('80b4d4', 'd4ecf0', '1c3860', 'b0d4e8', [(shade, 40, .90, 1), (shade, 676, .88, 2), (drift, 116, .72, 5, 3), (ladder, 628, .66), (caught, 170, .52), (shade, 108, .48, 3), (drift, 574, .52, 6, 2), (shade, 624, .44, 4), (drift, 216, .36, 7, 1), (shade, 252, .30, 5), (drift, 540, .36, 8, 0)]),
    'thaw': ('b89c98', 'fce8c4', '3c2c54', 'e8ccb8', [(booth, 40, .88, 1), (booth, 686, .86, 2), (booth, 138, .52, 3), (barrow, 100, .74), (puddled, 690, .66, 3), (lamp, 206, .44, 0), (folk, 516, .74, 7, .56, .3, 0, 1), (folk, 548, .84, 2, .42, 1., 0, 1), (folk, 584, .76, 4, .66, .2, 0, 1), (folk, 616, .88, 5, .38, .9, 0, 1), (folk, 648, .80, 0, .56, .5, 0, 1), (folk, 486, .60, 3, .46, .1, 0, 1), (folk, 562, .62, 1, .62, 0, 0, 1), (puddled, 176, .56, 4), (booth, 238, .32, 5), (booth, 490, .31, 6)]),
}


# ---------------------------------------------------------------- the ground: g holds what low.ground has measured

def snowed(g, cs, tracks=(), seed=0):
    """Trodden snow with a blue bloom, wind on it, and footprints that lead somewhere."""
    pick, u, v = g['pick'], g['u'], g['v']; h, w = g['h'], g['w']; wind = noise(h * 4, w, 64, 4, 44 + seed)[::4]; rip = .5 + .5 * np.sin(v / 9 + 5 * wind + u / 40); val = .40 + .50 * (wind - .5) + .22 * (g['fine'] - .5) + .10 * rip + .30 * g['pool']; img = pick(val, *cs)
    for x0, sway, n in tracks:
        k = np.floor(v / 17); c = x0 + sway * np.sin(v / 60) + 4.4 * np.where(k % 2 == 0, 1, -1); q = ((u - c) / 2.7) ** 2 + ((v % 17 - 8) / 6) ** 2; m = (q < 1) & (g['d'] < 5.4); img[m] = C(cs[0]) * .86; m = (q >= 1) & (q < 1.7) & (v % 17 > 9) & (g['d'] < 4); img[m] = C(cs[-1])
    return img


def silver(g, img, x0, a=16, k=1.):
    """The trail of the one who was here before them."""
    u, v = g['u'], g['v']; c = x0 + a * np.sin(v / 52); q = np.abs(u - c) / 3.; m = q < 1; img[m] = g['pick'](.5 + .5 * np.sin(v / 5 + 3 * g['fine']) * (1 - q * .4), 'a0b4d4', 'c4d4ec', 'e8f4ff', 'ffffff')[m] * k


def floor_doors(g):
    img = snowed(g, ('6c88c0', '809cd0', '94b0de', 'a8c0e8', 'c0d4f2'), ((-24, 7, 0), (52, -6, 0))); silver(g, img, -58, 10); v, u = g['v'], g['u']
    for x in (-150, 118): m = (np.abs(u - x) < 26) & (np.abs(v - 150) < 14); img[m] = C('d0e0f6') * .96                                           # swept, just in case
    return img


def floor_market(g):
    pick, u, v = g['pick'], g['u'], g['v']; img = snowed(g, ('7480bc', '8c98cc', 'a4acdc', 'b8c0e8', 'ccd4f0'), ((-66, 9, 0), (30, 8, 0), (74, -9, 0)), 3); t, a, b, *_ = g['tiles'](19, 17, .5); bare = noise(g['h'] * 3, g['w'], 50, 4, 9)[::3] - .10 * g['pool']
    m = bare > .60; st = pick(.3 + .4 * t + .3 * (g['fine'] - .5), '50507c', '686894', '8484ac', 'a0a0c0'); st[np.minimum(a, b) < 1.2] = C('444470'); img[m] = st[m]; img[(bare > .59) & (bare <= .602)] = C('dce4f8'); r = np.random.default_rng(3)
    for _ in range(16): x, y = r.choice((-1, 1)) * r.uniform(60, 190), r.uniform(60, 330); q = np.hypot((u - x) / 2.8, (v - y) / 6); img[q < 1] = C('e88838')
    return img


def floor_july(g):
    pick, u, v = g['pick'], g['u'], g['v']; img = snowed(g, ('6ca0c8', '88b8d8', 'a0cce4', 'b8dcec', 'd0ecf4'), ((-70, 8, 0),), 5); t, a, b, *_ = g['tiles'](12, 13); w = noise(g['h'] * 3, g['w'], 60, 4, 19)[::3]
    m = (np.abs(v - 180 - 10 * (w - .5)) < 26); ti = pick(.35 + .3 * t, '3c90b0', '54acc4', '74c4d4', '9cdce4'); ti[np.minimum(a, b) < .8] = C('d8f0f0'); m = m & (w < .60); img[m] = ti[m]; e = np.abs(np.abs(v - 180 - 10 * (w - .5)) - 28) < 2.6; img[e] = C('e8f8fc')        # the edge of the pool with its tiles
    ice = noise(g['h'] * 3, g['w'], 40, 3, 29)[::3] > .61; k = ice & ~m; img[k] = (img * .5 + C('d8f8ff') * .42)[k]; return img


def floor_thaw(g):
    pick, u, v = g['pick'], g['u'], g['v']; t, a, b, *_ = g['tiles'](19, 17, .5); img = pick(.26 + .36 * t + .3 * (g['fine'] - .5) + .34 * g['pool'], '6c4c64', '8c6870', 'ac8880', 'c8a48c', 'e4c49c'); img[np.minimum(a, b) < 1.2] = C('5c4058')
    wet = noise(g['h'] * 3, g['w'], 56, 4, 71)[::3] + .03 * g['pool']; m = wet > .54; img[m] = img[m] * .3 + pick(clamp((g['yy'] - g['yh']) / 70), 'fff0b8', 'ffdc98', 'f0c494', 'a8b8c8', '7ca8d0')[m] * .7; img[(wet > .534) & (wet <= .542)] = C('fff8dc')
    sn = noise(g['h'] * 3, g['w'], 48, 4, 13)[::3] + .16 * clamp(np.abs(u) / 190) - .16 * g['pool']; m = sn > .62; img[m] = pick(.5 + .7 * (g['fine'] - .3), 'c0a8c0', 'e0ccd0', 'f4e8e0')[m]; return img


low.FLOORS |= {'doors': floor_doors, 'market': floor_market, 'july': floor_july, 'thaw': floor_thaw}


def front(s, r, a, b):
    for x, rx, ry in ((6, 104, 70), (714, 110, 76), (112, 64, 30), (606, 70, 34)): s.heap(x, 206, rx, ry, [(0, a), (.55, b), (1, 'f0f8ff')], int(x))
    for x, d in ((60, 1), (664, -1)): s.put((np.abs(s.xx - x - d * (s.yy - 150) * .14) < 4) & (s.yy > 92), C(a) * .8)


low.FRONTS |= dict.fromkeys(('doors', 'market', 'july', 'thaw'), front)
low.NEAR |= {'doors': ('4c6cac', '98b8e4'), 'market': ('484c8c', '9098cc'), 'july': ('2c6c98', '88c0dc'), 'thaw': ('74506c', 'd8a888')}
low.RAYS |= {'doors': ('fff0d0', 150, -10, 92, 11), 'market': ('ffdcb0', 90, -16, 46, 12), 'july': ('ffffff', 30, -10, 30, 13), 'thaw': ('ffe8a0', 90, -14, 40, 14)}
FAR = dict(doors=far_doors, market=far_market, july=far_july, thaw=far_thaw)

if __name__ == '__main__':
    for p in [a for a in sys.argv[1:] if a in FAR] or FAR:
        for t in [a for a in sys.argv[1:] if a not in FAR] or ['far', 'mid', 'ground', 'near', 'rays']: FAR[p]() if t == 'far' else getattr(low, t)(p)
