"""Paints the places inside and on top of Number 44: python3 art/scene_house.py [place] [layer]

parlour  a staircase, a tea table, and wallpaper with hills, because nobody in here has ever seen the real ones
back     the back stairs: narrow, with washing on lines and shelves up to the ceiling
ridge    the roof in the fog

The room may tilt by four degrees. The lamp and the picture frames are no part of it, they hang from their nails and stay
upright, or swing beyond: see lamp and frame. The figures, the ring and all that is written stay straight as well."""
import sys
import numpy as np
import scene_low as low
from clock import drum
from guffaw import FAIR, facing, ring, stamp
from number44 import MATS as HOUSE
from raster import Canvas, bezier, hexc, lerp, rot, slab
from scene import C, W, blur, clamp, noise, over, ramp, save
from scene_low import H, XX, YY, finish, glow, sky, soft

low.SEA = low.SEA | FAIR | {k: HOUSE[k] for k in ('tiles', 'trim', 'door', 'shutter', 'warm', 'pane', 'stone', 'tea', 'flower', 'green', 'plaster', 'boards', 'blank', 'sock')}
low.SCRIPT = 'scene_house.py'
BASE_Y = 228                                                                       # where the wall ends and the floor begins


# ---------------------------------------------------------------- what hangs and therefore shows how the house stands

def lamp(swing=0., k=1., bare=False):
    """The lamp of the room with its flex. Its nail is the last row but none: hang it there. swing in degrees, to the left when positive."""
    w, h = 150, 74; c = Canvas(w, h, w / 2, 4, yaw=0, pitch=-10); o = np.array([0, 66., 0]); T = rot('z', -swing); g = lambda x, y, z=0.: o + T @ np.array([x, y, z], float); y = -(30 if not bare else 34) * k
    c.tube([g(0, 0), g(0, y)], [.8], 'black'); c.blob(g(0, 0), 2.4, 'gold')
    if bare: c.hull(g(0, y - 1), drum(2, 2.2, 10), 'gold', R=T); c.blob(g(0, y - 7), (4, 5, 4), 'warm')
    else:
        c.hull(g(0, y - 2), drum(1.6, 3.4, 12), 'gold', R=T); c.hull(g(0, y - 9), drum(6, 17, 20, 6), 'mustard', R=T); c.blob(g(0, y - 15), (6.4, 5, 6.4), 'warm')
        for i in range(20): a = i * .314; c.tube([g(17 * np.cos(a), y - 15, 17 * np.sin(a)), g(17 * np.cos(a), y - 18.4, 17 * np.sin(a))], [.8, .5], 'cream', new=i == 0)
    return c.finish(low.SEA, front=1)[0], w / 2, h - 66 - 4


VIEWS = {   # what the lodgers have hung up: hills from a book, their own house, and an empty frame
    'hills': lambda u, v: [(v > -9, 'a8d0e0'), (np.hypot(u - 6, v + 3) < 2.4, 'fff0b0'), (v > 1 - 3 * np.cos(u * .22 + 1), '8cb8a0'), (v > 4 - 2.6 * np.cos(u * .3 - 1), '5c9478'), (v > 7 - 1.2 * np.cos(u * .5), '3c6c60')],
    'house': lambda u, v: [(v > -20, 'e8dcc4'), (v > 7, 'b4a47c'), ((abs(u) < 4) & (v > -5) & (v < 8), 'fcf0d0'), ((abs(u) < 5.4 - (v < -5) * (-5 - v) * 1.) & (v <= -5) & (v > -10), '80649c'), ((abs(u) < 1.2) & (v > 4) & (v < 8), 'a06cb4'), ((abs(abs(u) - 2) < .8) & (abs(v + 1) < 1.2), '54446c')],
    'tea': lambda u, v: [(v > -20, '54446c'), (((u / 5) ** 2 + ((v - 3) / 4) ** 2 < 1), '98d8c4'), ((abs(v - 7.4) < .9) & (abs(u) < 8), 'fcf0d0'), ((abs(u - 1.4 * np.sin(v * .8)) < .7) & (v < -3) & (v > -9), 'c4b4cc')],
}


def frame(view='hills', swing=0., w=15., h=11.):
    """A picture on its cord. It turns around its nail."""
    W_, H_ = 84, 70; c = Canvas(W_, H_, W_ / 2, 4, yaw=0, pitch=0); o = np.array([0, 60., 0]); T = rot('z', -swing); g = lambda x, y, z=0.: o + T @ np.array([x, y, z], float); m = -9 - h
    for s in (-1, 1): c.tube([g(0, 0), g(s * w * .7, -9)], [.5], 'cream')
    c.blob(o + (0, 0, 1), 1.5, 'gold'); c.hull(g(0, m), slab(w + 2.4, h + 2.4, 1.6, .8), 'gold', R=T); c.hull(g(0, m, 1), slab(w, h, 1.4), 'suit', R=T)
    u, v = np.meshgrid(np.arange(-w + .2, w, .5), np.arange(-h + .2, h, .5)); col = np.zeros(u.shape + (3,), int); f = w / 11
    for ok, t in VIEWS[view](u / f, v / f): col[np.broadcast_to(ok, u.shape)] = hexc(t)
    for i in np.ndindex(u.shape): c.mark(g(u[i], m - v[i], 2.6), tuple(col[i]), 2)
    return c.finish(low.SEA, front=1)[0], W_ / 2, H_ - 64


# ---------------------------------------------------------------- the walls

def paper(img, on, top, tone, deep, lite, step=46, rise=30, seed=1):
    """Wallpaper: hills behind hills, a tree here and there, and the same small sun."""
    row = np.floor((YY - top) / rise); x = XX + (row % 2) * step / 2; q = (YY - top) % rise; i = (x % step) - step / 2; big = rise * .80 - 13 * np.cos(np.clip(i / step * 2, -1, 1) * np.pi / 2) ** 1.4; small = rise * .98 - 9 * np.cos(np.clip((np.abs(i) - step / 2) / step * 3, -1, 1) * np.pi / 2)
    img[on] = C(tone); shade = noise(H, W, 60, 3, seed)[..., None]; m = on & (q > big); img[m] = (C(deep) * .55 + C(tone) * .45); m = on & (np.abs(q - big) < .9); img[m] = C(lite); m = on & (q > small); img[m] = C(deep) * .8 + C(tone) * .2; m = on & (np.abs(q - small) < .7); img[m] = C(deep) * .6 + C(lite) * .4
    m = on & (np.hypot(i - 11, q - 5) < 2.4); img[m] = C(lite); m = on & (np.abs(i + 3) < 2.6 - .45 * np.abs(q - big + 5)) & (q < big) & (q > big - 9); img[m] = C(deep)
    seam = on & (XX % 92 < 1); img[seam] = img[seam] * .93; img[on] = (img * (.93 + .14 * shade))[on]


def panels(img, on, y0, y1, wood, dark, lite, wide=44):
    v = (YY - y0) / (y1 - y0); u = (XX % wide) / wide; grain = noise(H, W * 1, 7, 3, 5) - .5; img[on] = (C(wood) * (1.04 - .20 * v + .10 * grain)[..., None])[on]
    box = on & (np.abs(u - .5) < .36) & (v > .24) & (v < .82); edge = box & ((np.abs(u - .5) > .33) | (v < .28) | (v > .78)); img[box] = (C(wood) * .92 + .03 * grain[..., None])[box]; img[edge & ((u < .5) & (np.abs(u - .5) > .33) | (v < .28))] = C(dark); img[edge & ((u > .5) & (np.abs(u - .5) > .33) | (v > .78))] = C(lite)
    for a, b, k in ((0, .07, lite), (.07, .11, dark), (.90, .92, lite), (.92, 1, dark)): m = on & (v >= a) & (v < b); img[m] = C(k)


def pane(img, x, y, w, h, frame_, light='fffcf4', shade='c4d0dc', open_=False, sill=True):
    """A window. Behind it there is only fog, so it is white, with nothing in it."""
    m = (np.abs(XX - x) < w + 7) & (np.abs(YY - y) < h + 7); img[m] = C(frame_) * .72; m = (np.abs(XX - x) < w + 5) & (np.abs(YY - y) < h + 5); img[m] = C(frame_); m = (np.abs(XX - x) < w) & (np.abs(YY - y) < h); n = noise(H, W, 40, 3, 7); img[m] = (C(shade) + (C(light) - C(shade)) * clamp(.35 + 1.1 * (n - .3) + .3 * (y - YY) / h)[..., None])[m]
    bar = m & ((np.abs(XX - x) < 2) | (np.abs(YY - y + h * .2) < 2)); img[bar] = C(frame_) * .9
    if sill: m = (np.abs(XX - x) < w + 11) & (np.abs(YY - y - h - 8) < 4); img[m] = C(frame_); m = (np.abs(XX - x) < w + 11) & (np.abs(YY - y - h - 11) < 1.6); img[m] = C(frame_) * .6
    img += (np.exp(-(((XX - x) / (w * 3)) ** 2 + ((YY - y - 14) / (h * 2)) ** 2)) * .13)[..., None] * C('e8f0fc')


def curtain(img, x, y, w, h, col, dark, side):
    e = w * (.55 - .25 * np.sin(clamp((YY - y + h) / (2 * h)) * 3.1)); u = (XX - x) * side + w + 8; m = (u > 0) & (u < e + 6) & (np.abs(YY - y) < h + 9); f = .5 + .5 * np.sin(u * .95 + YY * .02); img[m] = (C(dark) + (C(col) - C(dark)) * (.25 + .75 * f)[..., None])[m]


def far_parlour():
    img = np.zeros((H, W, 3)); on = YY < 172; paper(img, on, -14, '7cac9c', '5c8c84', 'b4d4b8'); m = YY < 14; img[m] = C('ece0d0'); m = (YY > 14) & (YY < 18); img[m] = C('8c7c90'); m = (YY >= 18) & (YY < 21); img[m] = C('5c8478')
    panels(img, YY >= 172, 172, BASE_Y, '8c6c74', '5c4458', 'b8948c')
    pane(img, 108, 96, 34, 44, 'f0e4d4'); [curtain(img, 108, 96, 34, 44, 'dcc484', 'a4844c', s) for s in (-1, 1)]; m = (np.abs(YY - 42) < 2.2) & (np.abs(XX - 108) < 52); img[m] = C('6c4c54')
    # the staircase goes up at the right side and takes the wallpaper along
    x0, sw, sh = 566, 17, 17; k = np.floor((XX - x0) / sw); top = BASE_Y - (k + 1) * sh; side = (XX > x0) & (YY > top); v = noise(H, W, 9, 3, 11) - .5; img[side] = (C('a4847c') * (1 + .12 * v)[..., None])[side]; m = side & (YY < top + 3); img[m] = C('ecd0a8'); m = side & (YY >= top + 3) & (YY < top + 5); img[m] = C('6c4c58'); m = side & ((XX - x0) % sw < 1.4) & (YY < top + sh + 4); img[m] = C('6c4c58')
    slope = BASE_Y - (XX - x0) * sh / sw; m = side & (YY > slope + 26); img[m] = C('8c6c70'); m = side & (np.abs(YY - slope - 26) < 1.6); img[m] = C('c8a894'); m = side & (YY > slope + 36) & (XX > x0 + 56) & (XX < x0 + 104) & (YY > 150); img[m] = C('74586c'); e = m & ((XX < x0 + 58) | (XX > x0 + 102)); img[e] = C('54405c'); img[np.hypot(XX - x0 - 64, YY - 192) < 2.6] = C('f0c050')   # a cupboard below, and it is a kind one
    for x in np.arange(x0 + 8, W, 17): t = BASE_Y - (np.floor((x - x0) / sw) + 1) * sh; m = (np.abs(XX - x) < 1.6 + .9 * np.sin((YY - t) * .22) ** 2) & (YY < t) & (YY > t - 40); img[m] = C('e8d8c8') * .95
    rail = slope - 17 - 38; m = (np.abs(YY - rail) < 3.6) & (XX > x0 - 4); img[m] = C('8c5c54'); m = (np.abs(YY - rail + 2.2) < 1.2) & (XX > x0 - 4); img[m] = C('cc9c7c'); m = (np.abs(XX - x0 + 2) < 5) & (YY > BASE_Y - 62) & (YY < BASE_Y); img[m] = C('8c5c54'); m = (np.abs(XX - x0 + 4) < 1.4) & (YY > BASE_Y - 62) & (YY < BASE_Y); img[m] = C('c09478'); m = np.hypot(XX - x0 + 2, YY - BASE_Y + 67) < 7; img[m] = C('c09478')
    m = YY >= BASE_Y; img[m] = C('6c5468'); glow(img, 360, 96, 150, 'ffe0a0', .16); finish(img, 'parlour', .5, .10)


def far_back():
    img = np.zeros((H, W, 3)); n = noise(H, W, 8, 3, 3) - .5; b = np.floor(XX / 26); t = np.random.default_rng(4).random(60)[b.astype(int)]; img[:] = C('8c8ca8') * (.90 + .16 * t + .10 * n)[..., None]; m = XX % 26 < 1.6; img[m] = C('5c5c80'); m = (XX % 26 >= 1.6) & (XX % 26 < 3); img[m] = C('b0b0c4'); m = YY < 10; img[m] = C('4c4468')
    for x in (150, 560): m = np.abs(XX - x) < 7; img[m] = (C('74607c') * (1 + .2 * n)[..., None])[m]; m = np.abs(XX - x + 6) < 1.4; img[m] = C('a890a4')
    m = np.abs(YY - 20) < 7; img[m] = C('74607c'); m = np.abs(YY - 14) < 1.4; img[m] = C('a890a4')
    pane(img, 352, 100, 22, 34, 'c8c0c8', sill=True); r = np.random.default_rng(9)
    for x0, x1, ys in ((0, 143, (84, 128, 172, 214)), (568, 720, (76, 122, 168, 212))):                                       # shelves: jars, tins, folded sheets, and a boot
        for y in ys:
            m = (XX > x0) & (XX < x1) & (np.abs(YY - y) < 3); img[m] = C('6c5068'); m = (XX > x0) & (XX < x1) & (np.abs(YY - y + 2.4) < 1); img[m] = C('b49894'); m = (XX > x0) & (XX < x1) & (YY > y + 3) & (YY < y + 9); img[m] = img[m] * .72; x = x0 + 6
            while x < x1 - 14:
                k, w, h = r.integers(0, 4), r.uniform(5, 9), r.uniform(12, 24); col = C(('7cac9c', 'd8b870', 'b8a4c0', '6c88a8', 'd8d0c4')[r.integers(0, 5)]); c = x + w; f = y - 3
                if k == 0: m = (np.abs(XX - c) < w) & (YY > f - h) & (YY < f); img[m] = (col * (1.05 - .4 * clamp((XX - c + w) / (2 * w)))[..., None])[m]; m = (np.abs(XX - c) < w * .8) & (np.abs(YY - f + h) < 2.4); img[m] = C('e0d8cc')
                elif k == 1: m = (np.abs(XX - c) < w) & (YY > f - h * .8) & (YY < f); img[m] = (col * (1.05 - .4 * clamp((XX - c + w) / (2 * w)))[..., None])[m]; m = m & (np.abs(YY - f + h * .4) < 3); img[m] = C('f0e8d8')
                elif k == 2: w *= 1.6; c = x + w; m = (np.abs(XX - c) < w) & (YY > f - h * .7) & (YY < f); img[m] = np.where((YY[..., None] - f) % 5 < 1.4, col * .7, col * 1.04)[m]
                else: m = (((XX - c) / w) ** 2 + ((YY - f + w * .9) / (w * .9)) ** 2 < 1); img[m] = (col * (1.1 - .4 * clamp((XX - c + w) / (2 * w)))[..., None])[m]; m = (np.abs(XX - c) < w * .4) & (YY > f - w * 2.3) & (YY < f - w * 1.6); img[m] = col * .8
                x += 2 * w + r.uniform(1, 7)
    m = YY >= BASE_Y - 8; img[m] = C('54486c'); m = np.abs(YY - BASE_Y + 9) < 1.5; img[m] = C('a890a4'); m = YY >= BASE_Y; img[m] = C('4c4060'); glow(img, 352, 100, 150, 'e0ecff', .10); finish(img, 'back', .5, .10)


def far_ridge():
    """The fog. It is bright, for the light behind it is good, and it hides everything the house stands in front of."""
    img = sky((0, 'a8b0cc'), (.4, 'ccd0dc'), (.7, 'e8e4e0'), (1, 'd8d0d8'))
    for i, (y, a, s, k) in enumerate(((70, 26, 130, .4), (120, 30, 100, .5), (170, 22, 80, .55), (212, 14, 60, .6))): n = noise(H * 2, W, s, 4, 60 + i)[::2]; e = y - a * (n[60:61] - .5) * 3; lit = clamp(1 - (YY - e) / 30); img = over(img, C('c4c4d4') + (C('fcf8f0') - C('c4c4d4')) * lit[..., None], soft(YY - e, 14) * k)
    for x, y, s in ((96, 188, 1.), (640, 178, 1.2)):                                                                                # the tips of two trees that are only just there
        for d, h in ((0, 40), (-16, 28), (15, 24)): m = (np.abs(XX - x - d * s) < (YY - y + h * s) * .26) & (YY > y - h * s); img = over(img, np.broadcast_to(C('a4acc4'), img.shape), m * .34)
    finish(img, 'ridge', 1.2, .10)


# ---------------------------------------------------------------- what stands in the rooms

def cup(c, o, s=1., mat='mint', full=True): o = np.array(o, float); c.hull(o + (0, .3 * s, 0), drum(.3 * s, 2.6 * s, 14), 'white'); c.hull(o + (0, 2 * s, 0), drum(1.5 * s, 1.7 * s, 12, 2.1 * s), mat); c.hull(o + (0, 3.5 * s, 0), drum(.1, 1.6 * s, 12), 'tea' if full else 'white'); ring(c, o + (2.4 * s, 2 * s, 0), (1, 0, 0), (0, 1, 0), 1. * s, .4 * s, mat, 9)


def pot(c, o, s=1., mat='mint'):
    o = np.array(o, float); g = lambda x, y, z=0.: o + np.array([x, y, z]) * s
    c.blob(g(0, 3.2), (4.2 * s, 3.4 * s, 4 * s), mat); c.hull(g(0, 6.4), drum(.4 * s, 2.4 * s, 12), 'cream'); c.blob(g(0, 7.6), .9 * s, 'gold'); c.tube(bezier([g(-3.6, 2.6), g(-6, 3), g(-6, 5.6), g(-7.6, 6.4)], 9), [1.3 * s, .8 * s], mat); ring(c, g(4.6, 3.6), (1, 0, 0), (0, 1, 0), 2 * s, .6 * s, mat, 11); [c.blob(g(-1.6 + 1.6 * i, 3.4, 3.8), .6 * s, 'flower') for i in range(3)]


def chair(c, o, T, mat='shutter'):
    g = lambda x, y, z=0.: np.array(o, float) + T @ np.array([x, y, z], float)
    for x in (-3.6, 3.6): c.tube([g(x, 0, 3.4), g(x, 8, 3)], [.8], 'bake'); c.tube([g(x, 0, -3.6), g(x, 9, -3), g(x, 21, -4.6)], [.9], 'bake')
    c.hull(g(0, 8.6), slab(5, 1., 4.6, .5), 'bake', R=T); c.hull(g(0, 10), slab(4.4, .8, 4, .6), mat, R=T); [c.tube([g(-3.6, y, -3.4 - .1 * (y - 8)), g(3.6, y, -3.4 - .1 * (y - 8))], [.9], 'bake') for y in (14, 17.4, 20.6)]


def table(seed):
    """Tea is ready. It is always ready in here."""
    def paint(c):
        chair(c, (-19, 0, -3), rot('y', 78)); chair(c, (19, 0, -3), rot('y', -78), 'mustard')
        c.tube([(0, 0, 0), (0, 14, 0)], [2, 1.6], 'bake'); [c.tube([(0, 5, 0), (7 * np.cos(a), .8, 7 * np.sin(a))], [1.6, 1.1], 'bake') for a in (.6, 2.7, 4.8)]; c.hull((0, 14.6, 0), drum(.8, 14, 26), 'bake'); c.hull((0, 15.6, 0), drum(.5, 14.6, 26), 'white')
        for i in range(20):
            a = i * .314; p = lambda t, y, r=14.8: (r * np.cos(t), y, r * np.sin(t)); c.poly([p(a, 16), p(a + .314, 16), p(a + .314, 11.6 - 1.4 * (i % 2)), p(a, 11.6 - 1.4 * (1 - i % 2))], 'white' if i % 2 else 'cream', normal=(np.cos(a), .1, np.sin(a)))
        pot(c, (-1, 16, 0), 1.); cup(c, (-9, 16, 3)); cup(c, (8, 16, 5), mat='mustard'); cup(c, (7, 16, -5)); c.hull((1, 16.6, 8), drum(.4, 3.6, 14), 'tin'); [c.blob((1 + x, 17.8, 8 + z), 1.2, 'custard') for x, z in ((-1.4, 0), (1.4, .4), (0, -1.4))]
    return 60, 34, 14, 12, paint, None


def plant(seed):
    def paint(c):
        g = np.random.default_rng(seed); c.hull((0, 6, 0), drum(6, 5.4, 14, 7), 'mustard'); c.hull((0, 11.6, 0), drum(1., 7.8, 14), 'mustard'); c.hull((0, 12, 0), drum(.8, 6.4, 14), 'bake')
        for i in range(13): a = i * 2.4; r = 9 + 7 * g.random(); h = 19 + 20 * g.random(); m = bezier([(0, 12, 0), (r * .2 * np.cos(a), h, r * .2 * np.sin(a)), (r * .8 * np.cos(a), h + 4, r * .8 * np.sin(a)), (r * 1.3 * np.cos(a), h - 6, r * 1.3 * np.sin(a))], 9); c.tube(m, [.9, 2.4, 2.2, .4], 'green')
    return 40, 48, 20, 10, paint, None


def clock_(seed):
    """A tall clock. It leans on the wall by itself, also when the floor is straight."""
    def paint(c):
        c.hull((0, 3, 0), slab(9, 3, 6, .6), 'bake'); c.hull((0, 26, 0), slab(7, 21, 5, .4), 'bake'); c.hull((0, 25, 5), slab(4.6, 16, .6), 'black'); c.tube([(0, 40, 5.8), (1, 19, 5.8)], [.6], 'gold'); c.hull((1, 17, 6), [((np.cos(a), np.sin(a), 0), 2.9) for a in np.arange(14) * .449] + [((0, 0, s), .6) for s in (-1, 1)], 'gold')
        c.hull((0, 55, 0), slab(9, 9, 6, 1), 'bake'); c.hull((0, 65, 0), slab(10.4, 1.4, 7, .6), 'bake'); [c.blob((x, 68, 3), 1.8, 'gold') for x in (-8, 0, 8)]; c.hull((0, 55, 6.2), [((np.cos(a), np.sin(a), 0), 6.6) for a in np.arange(18) * .349] + [((0, 0, s), .5) for s in (-1, 1)], 'cream'); c.tube([(0, 55, 7.4), (2.4, 58, 7.4)], [.6], 'black'); c.tube([(0, 55, 7.4), (-1.6, 50.6, 7.4)], [.5], 'black')
    return 30, 74, 20, 8, paint, None


def stand(seed):
    """Umbrellas, and one butterfly net."""
    def paint(c):
        c.hull((0, 7, 0), drum(7, 5, 12, 5.6), 'shutter'); [c.hull((0, y, 0), drum(.6, 5.9, 12), 'gold') for y in (2, 12.4)]
        for i, (x, z, m) in enumerate(((-3, 1, 'plume'), (1, -2, 'mustard'), (3, 2, 'door'))): t = np.array([x * 2.2, 27 + 2 * i, z * 1.6]); c.tube([(x * .4, 4, z * .4), lerp(np.array([x * .4, 4, z * .4]), t, .8)], [.7, 2.], m); c.tube(bezier([t, t + (0, 5, 0), t + (4, 6, 0), t + (4, 2, 0)], 9), [.8], 'bake')
    return 28, 40, 20, 9, paint, None


def linen(seed):
    """Washing on a line: socks in pairs, but never two of one kind."""
    def paint(c):
        w = 74; y = lambda x: 86 - 7 * (1 - (x / w) ** 2); [c.tube([(s * w, 0, 0), (s * w, 90, 0)], [1.6], 'bake') for s in (-1, 1)]; c.tube([(x, y(x), 0) for x in np.linspace(-w, w, 41)], [.6], 'cream'); g = np.random.default_rng(seed); x = -w + 7
        while x < w - 14:
            k, u = int(g.integers(0, 4)), g.uniform(-2, 2); m = ('white', 'mint', 'butter', 'dust2', 'glass')[int(g.integers(0, 5))]
            if k == 0:
                for d in (0, 7): m = ('mint', 'butter', 'dust2', 'white')[int(g.integers(0, 4))]; c.tube([(x + 3 + d, y(x) - 1, 0), (x + 3 + d, y(x) - 11, 0), (x + 7 + d, y(x) - 13, 0)], [1.9], m)
                n = 16
            else:
                n, h = (0, 16, 22, 13)[k], (0, 18, 26, 14)[k]; N = 7
                for i in range(N): a, b = x + n * i / N, x + n * (i + 1) / N; f = .8 * np.sin(i * 1.6 + seed); c.poly([(a, y(a), f), (b, y(b), -f), (b, y(b) - h + np.sin(i + 1), -f * 2 + u), (a, y(a) - h + np.sin(i), f * 2 + u)], m, normal=(.3 * np.sin(i * 1.6), .1, 1), new=i == 0)
                if k == 1: [c.poly([(x + (n if s > 0 else 0), y(x) - 1, 0), (x + (n if s > 0 else 0) + 6 * s, y(x) - 9, 0), (x + (n if s > 0 else 0) + 2 * s, y(x) - 11, 0), (x + (n if s > 0 else 0), y(x) - 7, 0)], m, normal=(0, .1, 1), new=False) for s in (-1, 1)]
            for e in (x + 1, x + n - 1): c.tube([(e, y(e) + 2, .8), (e, y(e) - 2, .8)], [.8], 'bake')
            x += n + g.uniform(3, 7)
    return 164, 94, 6, 6, paint, None


def basket(seed):
    def paint(c):
        c.hull((0, 6, 0), drum(6, 9, 16, 11), 'custard'); [ring(c, (0, y, 0), (1, 0, 0), (0, 0, 1), 9.2 + y * .17, .7, 'bake', 25) for y in (1, 6, 11.6)]; g = np.random.default_rng(seed); [c.blob((g.uniform(-6, 6), 12.6 + g.uniform(0, 3), g.uniform(-5, 5)), (4, 2.4, 3.6), ('white', 'mint', 'dust2', 'butter')[i % 4]) for i in range(8)]
    return 30, 26, 20, 11, paint, None


def steps(seed):
    """The back stairs themselves: steep, and each step holds something that somebody will put away later."""
    def paint(c):
        for i in range(6): c.hull((-14 + 7 * i, 4 + 4 * i, 0), slab(3.8, 4 + 4 * i, 11), 'faded'); c.hull((-14 + 7 * i, 8.4 + 8 * i, 0), slab(4.4, .8, 11.6), 'bake')
        [c.tube([(-16, 26, z), (24, 70, z)], [1.3], 'bake') for z in (11,)]; [c.tube([(-16 + 14 * i, 9 + 15 * i, 11), (-16 + 14 * i, 26 + 15.4 * i, 11)], [.9], 'cream') for i in range(3)]; c.hull((-7, 19, 2), slab(2.6, 2.2, 3.4, .5), 'mint'); cup(c, (7, 33, -2), 1.1, 'mustard')
    return 54, 74, 16, 8, paint, None


def stack(seed):
    """A chimney on the ridge."""
    def paint(c):
        n = 1 + seed % 3; w = 5 + 4.4 * n; h = 26 + 7 * (seed % 2); c.hull((0, h / 2, 0), slab(w, h / 2, 6, .4), 'stone')
        for j, y in enumerate(np.arange(3, h, 4)): [c.mark((x, y + e, 6.1), -1, 2) for x in np.arange(-w, w, 1) for e in (0,)]; [c.mark((x, y + e, 6.1), -1, 2) for x in np.arange(-w + 3 + 3 * (j % 2), w, 7) for e in (1, 2, 3)]
        c.hull((0, h + 1, 0), slab(w + 1.6, 1.4, 7.4, .4), 'trim')
        for i in range(n): x = (i - (n - 1) / 2) * 8; c.hull((x, h + 6, 0), drum(4, 2.8, 12, 2.4), 'blank'); c.hull((x, h + 10.4, 0), drum(.7, 3.2, 12), 'blank')
    return 46, 50, 20, 8, paint, None


def dormer(seed):
    """A window in the roof with a light in it. Somebody is making tea."""
    def paint(c):
        c.hull((0, 12, 0), slab(11, 12, 10), 'plaster'); t = 14
        for s in (-1, 1): c.poly([(0, 38, 13), (0, 38, -12), (15 * s, 22, -12), (15 * s, 22, 13)], 'tiles', normal=(.7 * s, .7, .2)); c.tube([(0, 38, 13), (15 * s, 22, 13)], [1.2], 'trim')
        c.poly([(-12, 23, 10.4), (12, 23, 10.4), (0, 36, 10.4)], 'plaster', normal=(0, 0, 1)); c.hull((0, 13, 10.4), slab(7.6, 8.4, .8), 'trim'); c.hull((0, 13, 11), slab(6, 6.8, .7), 'warm'); c.tube([(0, 6.4, 12), (0, 19.6, 12)], [.6], 'trim'); c.tube([(-6, 14, 12), (6, 14, 12)], [.6], 'trim'); c.hull((0, 4, 12.6), slab(8.6, 1, 2.4), 'trim'); pot(c, (2, 5, 13), .7)
    return 40, 44, 22, 9, paint, None


def vane(seed):
    def paint(c):
        c.tube([(0, 0, 0), (0, 44, 0)], [1.1, .7], 'black'); c.hull((0, 1, 0), slab(5, 2, 5, .6), 'stone'); F = facing(c); g = lambda x, y: (0, 44, 0) + F @ np.array([x, y, 0.]); c.tube([g(-12, 0), g(12, 0)], [.7], 'gold'); c.poly([g(12, -3), g(17, 0), g(12, 3)], 'gold'); c.poly([g(-12, 0), g(-17, 4), g(-17, -4)], 'gold')
        for a, b, w, h in ((0, 6, 3.4, 5),): c.poly([g(a - w, 1), g(a + w, 1), g(a + w, 1 + 2 * h), g(a - w, 1 + 2 * h)], 'gold'); c.poly([g(a - w - 1.6, 11), g(a + w + 1.6, 11), g(a, 16)], 'gold')          # a small house that shows where the wind comes from
    return 40, 64, 10, 6, paint, None


low.PLACES |= {
    'parlour': ('d8c8b8', 'b8a8b8', '2c2444', 'c0b4c8', [(clock_, 262, .42, 1), (table, 344, .40, 1), (stand, 520, .46, 1), (plant, 24, .96, 3), (plant, 700, .98, 5)]),
    'back': ('b8b4cc', '9c98b8', '28203c', 'b4acc8', [(linen, 352, .52, 5), (steps, 676, .80, 1), (basket, 250, .46, 2), (basket, 40, .92, 4)]),
    'ridge': ('e4e0e0', 'd8dce8', '5c5478', 'c4bcd4', [(dormer, 640, .74, 1), (stack, 60, .80, 1), (stack, 214, .34, 2), (vane, 330, .36, 1), (stack, 520, .30, 3)]),
}


# ---------------------------------------------------------------- floors

def floor_parlour(g):
    """Boards, and a runner that lies across them. Its stripes show the tilt as well."""
    pick, u, v = g['pick'], g['u'], g['v']; b = np.floor((u + 400) / 17); t = np.random.default_rng(3).random(80)[b.astype(int) % 80]; e = (u + 400) % 17; joint = (np.abs((v + 60 * t) % 70) < 1.6); img = pick(.24 + .26 * t + .20 * (g['fine'] - .5) + .24 * g['pool'], '6c4c54', '84605c', '9c746a', 'b48c78', 'c8a48c'); img[(e < .9) | joint] = C('543c4c')
    m = np.abs(v - 146) < 44; q = (v - 146) / 44; w = pick(.42 + .22 * (g['fine'] - .5) + .22 * g['pool'], '446c70', '588480', '70a094', '88b4a4'); img[m] = w[m]
    for a, col in ((.90, 'e4c884'), (.72, '3c5c68'), (.62, 'e4c884')): k = m & (np.abs(np.abs(q) - a) < .05); img[k] = C(col)
    k = m & (np.abs(q) < .5) & ((np.abs((u % 40) - 20) / 9 + np.abs(q) / .38) < 1); img[k] = pick(.5 + .2 * g['pool'], 'b08c5c', 'd0ac70', 'e4c884')[k]; return img


def floor_back(g):
    pick, u, v = g['pick'], g['u'], g['v']; row = np.floor(v / 24); a = u / 24 + .0 * row; col = np.floor(a); q = ((row + col) % 2 == 0); img = pick(np.where(q, .62, .22) + .16 * (g['fine'] - .5) + .22 * g['pool'], '4c4464', '645c80', '8480a0', 'a4a0b8', 'c4c0cc'); m = (np.minimum(a - col, 1 - a + col) * 24 < .8) | (np.minimum(v / 24 - row, 1 - v / 24 + row) * 24 < .8); img[m] = C('443c5c'); return img


def floor_ridge(g):
    """Tiles, row behind row, each with a round edge, and moss where nobody treads."""
    pick, u, v = g['pick'], g['u'], g['v']; deep = 15; row = np.floor(v / deep); a = u / 16 + .5 * (row % 2); col = np.floor(a); f = (a - col - .5) * 2; r = v / deep - row; t = np.random.default_rng(3).random((600, 90))[row.astype(int) % 600, (col.astype(int) + 45) % 90]; lip = r > .10 + .34 * f ** 2
    img = pick(.22 + .30 * t + .24 * r + .24 * g['pool'] + .14 * (g['fine'] - .5), '3c2c5c', '54407c', '705894', '9078b0', 'b09ccc'); img[~lip] = pick(.3 + .2 * g['pool'], '2c2048', '3c2c5c', '54407c')[~lip]; k = lip & (r < .22 + .34 * f ** 2); img[k] = pick(.5 + .3 * g['pool'], '8c78b0', 'ac98c8', 'ccbcdc')[k]
    m = (g['mid_'] > .66) & (np.abs(u) > 70); img[m] = img[m] * .5 + C('6c9c78') * .5; return img


low.FLOORS |= {'parlour': floor_parlour, 'back': floor_back, 'ridge': floor_ridge}


def front_room(s, r, a, b):                                                                              # the backs of two armchairs
    for x, w, h in ((-6, 84, 78), (728, 90, 84)): m = (np.abs(s.xx - x) < w) & (s.yy > 200 - h + 22 * (np.abs(s.xx - x) / w) ** 6); s.put(m, ramp(clamp((s.yy - 200 + h) / h), [(0, b), (1, a)]))


def front_ridge(s, r, a, b):
    for i in range(70):                                                                                  # fog that comes over the eaves
        x = r.random() * W; e = abs(x - W / 2) / (W / 2); R_ = 14 + 34 * e ** 2; s.put(np.hypot(s.xx - x, (s.yy - 206) * 1.2) < R_, C(b))


low.FRONTS |= {'parlour': front_room, 'back': front_room, 'ridge': front_ridge}
low.NEAR |= {'parlour': ('342848', '5c4c70'), 'back': ('2c2444', '54486c'), 'ridge': ('d8d4e0', 'f0ecec')}
low.RAYS |= {'parlour': ('f0f0ff', 40, -10, 30, 7), 'back': ('e8f0ff', 156, 0, 60, 9), 'ridge': ('ffffff', 60, -16, 40, 10)}


def ground(place):
    keep = low.PLACES[place]; low.PLACES[place] = (*keep[:2], dict(parlour='6c5468', back='4c4060', ridge='d8d4dc')[place], *keep[3:]); low.ground(place); low.PLACES[place] = keep


ALL = ('parlour', 'back', 'ridge')
if __name__ == '__main__':
    a = sys.argv[1:]
    for p in [x for x in a if x in ALL] or ALL:
        for t in [x for x in a if x not in ALL] or ['far', 'mid', 'ground', 'near', 'rays']:
            if t == 'far': globals()['far_' + p]()
            elif t == 'ground': ground(p)
            else: getattr(low, t)(p)
