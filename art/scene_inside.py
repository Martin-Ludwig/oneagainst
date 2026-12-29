"""Paints the house of Aunt Winter from inside: python3 art/scene_inside.py [place] [layer]

carpet     a corridor that does not end: a thick carpet, a lamp at every door, and in the alcoves friends are asleep
costumes   the dressing room: rails full of coats, and a mirror that has been turned round
porch      the last room before the outside: wet umbrellas, boots, and a door with frosted panes. porch_home_far: after the finale there is a gap
halfopen   the front door from inside. halfopen_far to halfopen_4_far are the five steps from shut to open"""
import os, shutil, sys
import numpy as np
import scene_low as low
from clock import disc, drum
from inside import HOUSE
from minihopper import small
from raster import bezier, hexc, lerp, rot, slab
from scene import C, W, blur, clamp, noise, over, ramp, save
from scene_bottle import paste
from scene_even import box
from scene_low import H, XX, YY, finish, glow
from scene_train import lampw
from scene_harbour import lit                        # light stays warm, however far away it stands

low.SCRIPT = 'scene_inside.py'
low.SEA = {k: v for k, v in HOUSE.items() if k not in low.SEA} | low.SEA
FOOT = 232


def rbox(img, x0, y0, x1, y1, r, col, only=None):
    m = np.maximum(np.abs(XX - (x0 + x1) / 2) - (x1 - x0) / 2 + r, 0) ** 2 + np.maximum(np.abs(YY - (y0 + y1) / 2) - (y1 - y0) / 2 + r, 0) ** 2 < r * r; m = m if only is None else m & only; img[m] = C(col) if isinstance(col, str) else col[m]; return m


def arch(x, top, w, foot=FOOT): return (np.abs(XX - x) < w) & (YY < foot) & ((YY > top + w) | (np.hypot(XX - x, YY - top - w) < w))


def paper(stops, wood, rail=158, stripe=30, seed=3, sprig=True):
    """Wallpaper with broad stripes and a small sprig, and below it panels of wood."""
    n, f = noise(H, W, 60, 3, seed), noise(H, W, 5, 2, 8); s = np.abs((XX / stripe) % 1 - .5) * 2 < .5; img = ramp(clamp(.62 - .24 * (YY / H) + .09 * (n - .5) + .05 * (f - .5) + .07 * s), stops)
    if sprig: row = np.floor(YY / 26); u, v = (XX + stripe / 2 * (row % 2)) % stripe - stripe / 2, YY % 26 - 13; m = (np.hypot(u, v * .8) < 2.2) | ((np.abs(u - .5 * v) < .8) & (v > 0) & (v < 6)); img[m & (YY < rail)] *= 1.10
    m = YY > rail; p = np.floor(XX / 48); img[m] = ramp(clamp(.55 + .06 * np.sin(p * 4) + .10 * (f - .5) - .14 * (YY - rail) / 70), wood)[m]; e = m & (XX % 48 < 2); img[e] *= .72; e = m & (XX % 48 > 8) & (XX % 48 < 42) & (YY > rail + 13) & (YY < 226) & ((XX % 48 < 10) | (XX % 48 > 40) | (YY < rail + 15) | (YY > 224)); img[e] *= .82
    box(img, 0, rail - 3, W, rail + 2, 'e0c090'); box(img, 0, rail + 2, W, rail + 4, '3c2838'); return img


def person(m, an, i, k=1, **kw):
    """A figure of the game as a small picture of the distance. One pixel of it is two here, for the picture is halved afterwards."""
    M = __import__(m); a = M.draw(M.frames()[an][i] | kw)[0]; ox, foot = M.OX, M.H - M.OY; a = np.kron(a, np.ones((2, 2, 1), np.uint8)) if k == 1 else np.kron(a[::2, ::2], np.ones((2, 2, 1), np.uint8)) if k == .5 else a; q = 2 * k if k in (1, .5) else 1; return a, ox * q, foot * q


def alcove(img, x, w, blanket, light, face, hair, hat=None, turned=1):
    """A bed that has been let into the wall. Whoever lies in it has a blanket up to the chin, and is asleep."""
    m = rbox(img, x - w - 5, 80, x + w + 5, 226, 16, 'a87850'); rbox(img, x - w - 3, 82, x + w + 3, 226, 14, '6c4438'); m = rbox(img, x - w, 86, x + w, 206, 12, '3c2c4c'); g = np.exp(-(((XX - x) / (w * .8)) ** 2 + ((YY - 104) / 50) ** 2)); img[m] = (img + .20 * g[..., None] * C('ffc880'))[m]; lampw(img, x + turned * w * .62, 96, .7)
    box(img, x - w, 176, x + w, 206, 'e8d8c4'); hx_ = x - turned * w * .52; q = (np.hypot((XX - hx_) / 25, (YY - 172) / 11) < 1) & m; img[q] = C('fff4e0'); img[q & (YY > 174)] = C('d8c4b8')
    h = np.hypot((XX - hx_) / 12, (YY - 162) / 11.4) < 1; img[np.hypot((XX - hx_ + turned * 1.5) / 14, (YY - 159) / 12.4) < 1] = C(hair); img[h & (YY > 156)] = C(face); [img.__setitem__((np.abs(YY - 163 - .10 * (XX - hx_ - d) ** 2 * -1) < .9) & (np.abs(XX - hx_ - d) < 3), C('3c2838')) for d in (-4.6, 4.6)]
    if hat: t = (YY - 138) / 16; n_ = (t > 0) & (t < 1.1) & (np.abs(XX - hx_ - turned * 10 * (1 - t)) < 2 + 11 * t); img[n_] = C(hat); img[np.hypot(XX - hx_ - turned * 11, YY - 138) < 3.4] = C('fff4e0'); box(img, hx_ - 13, 152, hx_ + 13, 156, 'fff4e0')
    u = (XX - (hx_ - turned * -8)) * turned; top = 170 - 13 * np.sin(clamp(u / (w * 1.4)) * np.pi) ** .8; b = m & (YY > top) & (u > 0) ; img[b] = C(blanket); c = b & ((np.floor((XX - x) / 11) + np.floor((YY - top) / 11)) % 2 < 1); img[c] = C(light); e = b & (YY < top + 3); img[e] = C('fff4dc'); img[b & (YY > 196)] *= .85
    box(img, x - w - 4, 206, x + w + 4, 212, 'c89464'); box(img, x - w - 4, 212, x + w + 4, 226, '8c5c44'); [box(img, x + d - 14, 216, x + d + 14, 223, '6c4438') for d in (-w * .5, w * .5)]


def door_(img, x, w, top, col, lite, sign=True, foot=FOOT):
    rbox(img, x - w - 5, top - 5, x + w + 5, foot + 20, 4, '6c4438'); box(img, x - w, top, x + w, foot, col); [(box(img, x + s * w * .5 - w * .32, y0, x + s * w * .5 + w * .32, y1, lite), box(img, x + s * w * .5 - w * .32 + 2, y0 + 2, x + s * w * .5 + w * .32 - 2, y1 - 2, col, 1.10)) for s in (-1, 1) for y0, y1 in ((top + 34, top + 78), (top + 86, foot - 8))]; m = np.hypot(XX - x - w * .82, YY - top - 82) < 3.4; img[m] = C('fcd878')
    if sign: rbox(img, x - w * .7, top + 10, x + w * .7, top + 26, 3, 'fff0d0'); [box(img, x + d, top + 15, x + d + 3, top + 21, '7c5058') for d in np.arange(-w * .5, w * .5, 5)]


def far_carpet():
    WALL = [(0, '3c2c44'), (.4, '7c5458'), (.7, 'b4846c'), (1, 'e4bc8c')]; WOOD = [(0, '34243c'), (.5, '745050'), (1, 'b08468')]; img = paper(WALL, WOOD); box(img, 0, 8, W, 14, 'e0c090'); box(img, 0, 14, W, 16, '4c3440')
    alcove(img, 92, 62, '6c5090', '8c70ac', 'e8b890', '3c3458', '5478a8', 1); alcove(img, 628, 62, '3c7c78', '5c9c90', 'f0c8a8', 'c8c0d0', None, -1)
    door_(img, 206, 24, 74, '5c7c84', '7c9c9c'); door_(img, 514, 24, 74, '846484', 'a484a0')
    # in the middle the corridor goes on, and on, and on
    for i in range(9):
        s = .74 ** i; w, top = 78 * s, 142 - 118 * s; foot = 146 + 88 * s; m = arch(360, top, w, foot); img[m] = C(('6c4438', 'c89468')[i % 2]) * (.9 if i % 2 == 0 else 1.); q = arch(360, top + 5 * s, w - 5 * s, foot); t = .72 ** i
        img[q] = (ramp(clamp(.66 - .20 * (YY / H) + .16 * (1 - t) + .06 * (np.abs(XX - 360) / (w + 1e-6) > .8)), WALL))[q]
        for d in (-1, 1): lx, ly = 360 + d * (w - 13 * s), 146 - 40 * s; m = (np.abs(XX - lx) < 4.6 * s) & (np.abs(YY - ly) < 6 * s); img[m] = C('fff0b0'); glow(img, lx, ly, 26 * s + 3, 'ffc060', .30)
    v = clamp((YY - 146) / 88); m = (YY > 147) & (np.abs(XX - 360) < 73 * v + 1); img[m] = C('8c5c50') * (.8 + .3 * v[m][:, None]); m = (YY > 147) & (np.abs(XX - 360) < 46 * v + .6); d = 1 / (v + .03); img[m] = C('7c5c98'); img[m & (d * 5.2 % 1 < .16)] = C('e8c478'); e = m & (np.abs(XX - 360) > 39 * v); img[e] = C('e8c478'); glow(img, 360, 144, 30, 'ffe4a0', .5)
    for x in (160, 252, 468, 560): lampw(img, x, 66, 1)
    finish(img, 'carpet', .5, .10)


def garment(img, x, y, k, kind, col, seed=0):
    """Something on a hanger, in the size of the rail it hangs on."""
    a, b, c_ = (C(q) for q in col); h = dict(coat=92, gown=108, jacket=64, cloak=100)[kind] * k; v = (YY - y) / h; u = (XX - x) / (17 * k); w = dict(coat=.80 + .34 * v, gown=np.where(v < .4, .78 - .5 * v, .58 + 1.5 * (v - .4)), jacket=.86 + .06 * v, cloak=.62 + .74 * v)[kind]; sh = clamp(1 - (v / .10)) * .55
    m = (v > 0) & (v < 1 + .02 * np.sin(u * 9 + seed)) & (np.abs(u) < w - sh); f = .5 + .5 * np.sin(u * 8 + 2 * v + seed); img[m] = (a * (1 - f[..., None]) + b * f[..., None])[m]; img[m & (np.abs(u) > w - sh - .12)] = a * .72
    if kind != 'cloak': s = (v > .03) & (v < .62) & (np.abs(np.abs(u) - .92 - .22 * v) < .20); img[s] = (b * .8 + a * .2); img[s & (v > .54)] = c_
    if kind in ('coat', 'jacket'): img[m & (np.abs(u) < .05)] = a * .6; [img.__setitem__(np.hypot(XX - x - 5 * k, YY - y - h * q) < 2.2 * k, c_) for q in (.26, .42, .58)]
    if kind == 'gown': img[m & (np.abs(v - .40) < .03)] = c_; img[m & (v > .94)] = c_
    if kind == 'cloak': img[(np.hypot((XX - x) / (11 * k), (YY - y - 9 * k) / (11 * k)) < 1)] = a * .7; img[m & (np.abs(u) < .04)] = a * .5
    img[(np.abs(XX - x) < 1.1 * k) & (YY > y - 9 * k) & (YY < y + 1)] = C('d8c8b8')


COLS = (('4c3464', '7c5c94', 'e8c878'), ('2c4c5c', '4c7c8c', 'e8dcc0'), ('7c5828', 'b48c48', '4c3c5c'), ('6c4468', 'a07498', 'f0e0c8'), ('344468', '5c74a0', 'e8c878'), ('4c5c48', '7c8c6c', 'f0e0c8'), ('6c4c3c', 'a07c60', 'e8c878'))


def far_costumes():
    WALL = [(0, '241c38'), (.4, '4c3858'), (.7, '7c5c7c'), (1, 'ac88a0')]; WOOD = [(0, '241c34'), (.5, '543c54'), (1, '886880')]; img = paper(WALL, WOOD, 170, 36, 5); r = np.random.default_rng(8); KIND = ('coat', 'gown', 'jacket', 'cloak')
    m = YY < 180; dim = img * .8; img[m] = dim[m]
    for x0, x1, y, k, st in ((-10, 252, 46, .72, 19), (468, 730, 46, .72, 19), (-10, 224, 86, 1.12, 30), (496, 730, 86, 1.12, 30)):
        [garment(img, x + r.uniform(-2, 2), y + 9 * k, k, KIND[r.integers(3)], COLS[r.integers(7)], i) for i, x in enumerate(np.arange(x0 + 8, x1, st)) if not (k > 1 and 178 < x < 224)]; box(img, x0, y - 3 * k, x1, y + 1 * k, 'e0b868'); box(img, x0, y + 1 * k, x1, y + 2.4 * k, '7c5430'); k < 1 and img.__setitem__(m & (XX > x0) & (XX < x1) & (YY > 36) & (YY < 140), (img * .78 + C('4c3858') * .10)[m & (XX > x0) & (XX < x1) & (YY > 36) & (YY < 140)])
    garment(img, 200, 96, 1.12, 'cloak', ('1c5848', '348c6c', 'fff8ec'), 2); q = np.hypot((XX - 200) / 9, (YY - 108) / 11) < 1; img[q] = C('f8f4ec'); [img.__setitem__(np.hypot((XX - 200 - d) / 2, (YY - 107) / 2.6) < 1, C('241c34')) for d in (-3.6, 3.6)]                                # that one has a mask
    # a tall mirror, and one sees only its back
    [box(img, x, 60, x + 7, FOOT, '6c4438') for x in (300, 413)]; [box(img, x - 10, 224, x + 17, FOOT, '54342c') for x in (300, 413)]; rbox(img, 312, 34, 408, 216, 44, '8c5c44'); mm = rbox(img, 317, 39, 403, 211, 40, 'a87858'); [img.__setitem__(mm & (np.abs((XX - 317) % 22) < 1.4), C('80543c'))]
    for s in (-1, 1): img[mm & (np.abs((YY - 125) - s * (XX - 360) * 1.7) < 5)] = C('c49470'); 
    img[mm & (np.abs(YY - 125) < 5)] = C('c49470'); [img.__setitem__(np.hypot(XX - x, YY - 125) < 5, C('e8c070')) for x in (309, 411)]; rbox(img, 342, 88, 378, 108, 2, 'f0e0c0'); [box(img, 347, y, x1, y + 1.6, '7c5068') for y, x1 in ((93, 372), (97, 366), (101, 370))]
    [lampw(img, x, 28, 1.1) for x in (276, 444)]; glow(img, 360, 60, 150, 'ffc890', .14); finish(img, 'costumes', .5, .16)


def snowlight(img, m, day=1.):
    """What is outside: snow, a pale sky, and a hill."""
    sky = ramp(clamp((YY - 40) / 190), [(0, '7898d0'), (.5, 'b8ccf0'), (.72, 'fce8d4'), (1, 'e8f0fc')]); h = 176 + 7 * np.sin(XX / 23); q = YY > h; sky[q] = ramp(clamp((YY - h) / 50), [(0, 'ffffff'), (1, 'c4d4f0')])[q]; r = np.random.default_rng(3)
    for _ in range(60): x, y, s = r.uniform(250, 470), r.uniform(30, 220), r.uniform(1.2, 2.4); sky[np.hypot(XX - x, YY - y) < s] = C('ffffff')
    img[m] = sky[m]


def far_porch(gap=False):
    WALL = [(0, '24304c'), (.4, '3c5070'), (.7, '6480a0'), (1, '94b0c4')]; WOOD = [(0, '20283c'), (.5, '48587c'), (1, '7c90ac')]; img = paper(WALL, WOOD, 150, 30, 7, False); box(img, 0, 8, W, 13, 'c4d0d8'); T = (YY > 154) & ((XX % 24 < 1.6) | (YY % 19 < 1.6)); img[T] *= .8
    # rows of hooks with what is still wet
    for x0 in (26, 500):
        box(img, x0, 58, x0 + 194, 68, '8c6450'); box(img, x0, 58, x0 + 194, 60, 'b88c6c')
        for i, (kind, col) in enumerate((('coat', COLS[1]), ('umb', '388c98'), ('coat', COLS[2]), ('umb', 'b088a8'), ('jacket', COLS[4])) if x0 < 300 else (('umb', 'dcb044'), ('coat', COLS[5]), ('umb', '5c7ca8'), ('jacket', COLS[3]), ('umb', '388c98'))):
            x = x0 + 20 + i * 38
            if kind != 'umb': garment(img, x, 74, .84, kind, col, i)
            else: t = (YY - 84) / 82; img[(np.abs(XX - x) < 1.3) & (YY > 66) & (YY < 172)] = C('5c4038'); m = (t > 0) & (t < 1) & (np.abs(XX - x) < 8 * np.sin(np.pi * clamp(t) ** .7) + 1.4); img[m] = C(col) * (.84 + .3 * (np.sin((XX - x) * 1.1)[..., None] > 0))[m]; box(img, x - 5, 122, x + 5, 125, 'e8dcc8'); [img.__setitem__(np.hypot(XX - x, (YY - y) * .7) < 1.7, C('c8ecfc')) for y in (178, 192)]
        box(img, x0 - 4, 206, x0 + 198, 211, '8c6450'); [(rbox(img, x0 + 12 + 32 * i, 188, x0 + 22 + 32 * i, 206, 2, c_), rbox(img, x0 + 12 + 32 * i, 198, x0 + 30 + 32 * i, 206, 3, c_), box(img, x0 + 11 + 32 * i, 187, x0 + 23 + 32 * i, 190, 'e8e0d0')) for i, c_ in enumerate(('386878', '7c5c94', '386878', 'b48c48', '5c7ca8', '7c5c94'))]
    lampw(img, 246, 62, 1); lampw(img, 474, 62, 1)
    # two leaves with panes that are frosted, and behind them it is bright
    rbox(img, 268, 30, 452, 250, 8, '3c2c38'); rbox(img, 272, 34, 448, 250, 6, 'a87c60'); box(img, 280, 42, 440, 240, '5c3c3c'); snowlight(img, (XX > 280) & (XX < 440) & (YY > 42) & (YY < 236)) if gap else None
    for s in (-1, 1):
        a, b = (282, 359) if s < 0 else (361 + 24 * gap, 438); box(img, a, 42, b, 240, '7c5444'); w = b - a; ix, iy = XX[YY.astype(int)[0:1] * 0], None
        for y0, y1 in ((50, 96), (102, 148)): m = (XX > a + 8) & (XX < b - 8) & (YY > y0) & (YY < y1); fr = noise(H, W, 14, 3, 5); e = np.minimum(np.minimum(XX - a - 8, b - 8 - XX), np.minimum(YY - y0, y1 - YY)); img[m] = ramp(clamp(.35 + .06 * e + .4 * (fr - .5)), [(0, 'ffffff'), (.5, 'd4e4f4'), (1, 'a8c4e4')])[m]; img[m & (np.abs(XX - (a + b) / 2) < 1.6)] = C('7c5444')
        box(img, a + 8, 158, b - 8, 228, '6c4438'); box(img, a + 11, 161, b - 11, 225, '8c6450'); img[np.hypot(XX - (b - 5 if s < 0 else a + 5), YY - 153) < 3.4] = C('fcd878')
    glow(img, 360, 96, 120, 'd8e8ff', .22)
    if gap: glow(img, 373, 150, 90, 'ffffff', .30); small(img, XX, YY, C, 372, 230, 2, False)
    finish(img, 'porch', .5, .12)


def tram(img, x, y, k=1.):
    """The last tram of Neon Alley, as far as it fits into the hall. It has stopped beside the umbrellas."""
    a, b = x - 66 * k, x + 90 * k; rbox(img, a, y - 118 * k, b, y - 10 * k, 13 * k, '14485c'); rbox(img, a + 2, y - 116 * k, b, y - 12 * k, 12 * k, 'e0b830'); box(img, a + 2, y - 62 * k, b, y - 12 * k, '207484'); box(img, a, y - 65 * k, b, y - 60 * k, '98fce0'); rbox(img, a + 8 * k, y - 126 * k, b, y - 114 * k, 4 * k, '14485c')
    rbox(img, a + 7 * k, y - 104 * k, a + 48 * k, y - 68 * k, 7 * k, '18243c'); rbox(img, a + 9 * k, y - 102 * k, a + 46 * k, y - 70 * k, 6 * k, 'ffe4a0'); [(rbox(img, a + (58 + 34 * i) * k, y - 104 * k, a + (86 + 34 * i) * k, y - 68 * k, 5 * k, '18243c'), rbox(img, a + (60 + 34 * i) * k, y - 102 * k, a + (84 + 34 * i) * k, y - 70 * k, 4 * k, 'ffd890')) for i in range(3)]
    m = np.hypot(XX - a - 16 * k, YY - y + 38 * k) < 8 * k; img[m] = C('fff8d0'); glow(img, a + 16 * k, y - 38 * k, 34 * k, 'fff0a0', .5); box(img, a - 4 * k, y - 20 * k, b, y - 12 * k, '18243c'); [img.__setitem__(np.hypot(XX - a - d * k, YY - y + 8 * k) < 8 * k, C('283048')) for d in (30, 62, 104)]; rbox(img, a + 12 * k, y - 125 * k, a + 48 * k, y - 114 * k, 3 * k, '98fce0'); [box(img, a + d * k, y - 122 * k, a + (d + 5) * k, y - 117 * k, '14485c') for d in (18, 26, 34)]


def far_halfopen(step=0):
    WALL = [(0, '2c2444'), (.4, '5c4868'), (.7, '94748c'), (1, 'd0a8a8')]; WOOD = [(0, '28203c'), (.5, '644c60'), (1, '9c7c80')]; img = paper(WALL, WOOD, 162, 34, 9); box(img, 0, 8, W, 14, 'e0c090'); k_ = step / 4
    # a mat for everybody's feet, a row of keys, and the clock has stopped at bedtime
    m = np.hypot(XX - 224, YY - 62) < 21; img[m] = C('8c5c44'); m = np.hypot(XX - 224, YY - 62) < 17; img[m] = C('fff4dc'); box(img, 223, 49, 225, 63, '3c2838'); img[(np.abs((YY - 62) + (XX - 224) * .5) < 1) & (XX > 224) & (XX < 235)] = C('3c2838'); box(img, 478, 58, 520, 64, '8c6450'); [(box(img, x, 64, x + 2, 82, 'e8c060'), img.__setitem__(np.abs(np.hypot(XX - x - 1, YY - 70) - 4) < 1.4, C('e8c060')), box(img, x, 78, x + 6, 81, 'e8c060')) for x in (484, 498)]; box(img, 512, 62, 515, 67, 'e8c060')
    # the bed on the left, and whoever has never slept so well
    box(img, 26, 120, 34, 232, '8c5c44'); box(img, 178, 160, 186, 232, '8c5c44'); rbox(img, 22, 112, 38, 128, 6, 'c89464'); rbox(img, 174, 152, 190, 166, 6, 'c89464'); box(img, 30, 196, 182, 214, '8c5c44'); box(img, 30, 184, 182, 198, 'e8d8d0'); q = np.hypot((XX - 64) / 34, (YY - 172) / 16) < 1; img[q] = C('fff8f0'); img[q & (YY > 176)] = C('d8c8d4')
    paste(img, person('hush', 'down', 3, .5), 92, 196); u = clamp((XX - 84) / 96); top = 176 - 20 * np.sin(np.pi * u) ** .6; b = (XX > 84) & (XX < 180) & (YY > top) & (YY < 206 + 3 * np.sin(XX / 7)); img[b] = C('8c6ca8'); img[b & ((np.floor(XX / 13) + np.floor((YY - top) / 13)) % 2 < 1)] = C('ac90c4'); img[b & (YY < top + 4)] = C('fff4dc'); lampw(img, 60, 78, .8)
    tram(img, 590, 236, .94)
    # the house door: thick, with a wreath, and it opens to the inside
    rbox(img, 280, 22, 440, 260, 78, '4c3440'); rbox(img, 285, 27, 435, 260, 74, 'c89c74'); rbox(img, 292, 34, 428, 260, 68, '6c4844'); hole = arch(360, 38, 64, 240); img[hole] = C('241c34'); snowlight(img, hole) if step else None
    gap = (0, 14, 44, 80, 112)[step]; x1 = 296 + gap; fore = (424 - x1) / 128; X = 424 - (424 - XX) / max(fore, .1); leaf = (np.abs(X - 360) < 64) & (YY < 240) & ((YY > 102) | (np.hypot(X - 360, YY - 102) < 64)) & (XX > x1); base = ramp(clamp(.62 - .3 * (YY / H) - .3 * k_ * (1 - fore) + .05 * np.sin(X * 1.4)), [(0, '14404c'), (.5, '28707c'), (1, '58a4a4')]); img[leaf] = base[leaf]
    for y0, y1 in ((88, 142), (152, 228)):
        for c in (332, 388): p = leaf & (np.abs(X - c) < 20) & (YY > y0) & (YY < y1); img[p] *= .80; p = leaf & (np.abs(X - c) < 17) & (YY > y0 + 3) & (YY < y1 - 3); img[p] = base[p] * 1.10
    d = np.hypot((X - 360) * 1., YY - 74); w_ = leaf & (np.abs(d - 17) < 6); img[w_] = (C('4c8c5c') * (.8 + .5 * noise(H, W, 5, 2, 4)[..., None]))[w_]; img[leaf & (np.hypot(X - 360, YY - 93) < 5)] = C('f0c860'); img[leaf & (np.hypot(X - 308, YY - 148) < 5)] = C('fcd878'); e = leaf & (np.abs(X - 360) > 60.5); img[e] *= .7
    if step: ed = (XX <= x1) & (XX > x1 - 3 - 5 * k_) & hole; img[ed] = C('a4d8d0'); glow(img, (x1 + 296) / 2, 140, 40 + 90 * k_, 'f4f8ff', .16 + .16 * k_); r = np.random.default_rng(6); [img.__setitem__(np.hypot(XX - r.uniform(280, x1 + 30 * k_), YY - r.uniform(70, 232)) < r.uniform(1.2, 2.6), C('ffffff')) for _ in range(9 * step)]
    if step == 4: small(img, XX, YY, C, 330, 236, 2)
    glow(img, 224, 110, 70, 'ffc890', .10); finish(img, 'halfopen', .5, .12)


# ---------------------------------------------------------------- what stands there

def standing(seed=1):
    """A lamp with a shade like a skirt."""
    def paint(c): c.hull((0, 1.6, 0), drum(1.6, 10, 20), 'gold'); c.tube([(0, 0, 0), (0, 50, 0)], [2], 'gold'); c.hull((0, 58, 0), drum(9, 16, 24, 9), 'glowy'); [c.tube([(16 * np.sin(a), 49.6, 16 * np.cos(a)), (16 * np.sin(a), 45, 16 * np.cos(a))], [1.2, .7], 'pinc') for a in np.arange(0, 6.2, .35)]; c.tube([(16.4 * np.sin(a), 49.6, 16.4 * np.cos(a)) for a in np.linspace(0, 6.283, 25)], [1.3], 'pinc')
    return 46, 76, 18, 10, paint, None


def pillows(seed=1):
    def paint(c): [c.hull((x, y, z), slab(w, 5, 11, 5), m, R=rot('z', a)) for x, y, z, w, m, a in ((0, 6, 0, 19, 'velvet', 0), (3, 16, -1, 16, 'mustard', 5), (-4, 25, 0, 13, 'uphol', -7))[:2 + seed % 2]]; c.hull((25, 9, 6), slab(10, 9, 4, 4), 'terra', R=rot('z', -24)) if seed % 2 else None
    return 76, 44, 20, 10, paint, None


def napper(seed=1):
    """One more friend who is asleep on the carpet. Only a hat and a nose look out."""
    def paint(c): c.new(); [c.blob((x, 6 + 5 * np.sin((x + 26) / 60 * 3.1), 0), (8, 8, 12), 'mustard' if (i // 2) % 2 else 'terra', new=i % 2 == 0) for i, x in enumerate(range(-22, 33, 5))]; c.hull((-34, 5, 0), slab(12, 4.4, 10, 4), 'creamw'); c.blob((-33, 13, 1), (8.6, 7.6, 8), 'skint'); c.blob((-31, 17, 0), (9, 6, 8.6), 'livery'); c.tube([(-29, 20, 0), (-20, 27, 0), (-13, 22, 2)], [6, 4, 2], 'livery'); c.blob((-12, 20, 3), 3, 'creamw'); [c.tube([(x, 13.6, 8.6), (x + 3, 13, 8.4)], [.7], 'tar') for x in (-39, -33)]
    return 92, 34, 16, 12, paint, None


def rail_(seed=1):
    """A small rail on wheels with a few costumes that are not hers."""
    def paint(c):
        [c.tube([(x, 3, z), (x, 7, 0), (x, 66, 0)], [1.8], 'gold') for x in (-32, 32) for z in (-9, 9)]; c.tube([(-34, 66, 0), (34, 66, 0)], [1.8], 'gold'); [c.blob((x, 2, z), 2.6, 'tar') for x in (-32, 32) for z in (-9, 9)]
        for i, m in enumerate((('mauve', 'petrol', 'pinc'), ('livery', 'mauve', 'uphol'))[seed % 2]): x = -19 + 19 * i; c.tube([(x, 66, 0), (x, 61, 0)], [1.1], 'silver'); c.new(); [c.blob((x, y, 0), (np.interp(y, (16, 34, 50, 58), (10, 7, 8.4, 6)), 3, 7), m, new=False) for y in np.arange(16, 60, .8)]; [c.tube([(x + 6 * s, 57, 1), (x + 9 * s, 46, 2), (x + 8.6 * s, 36, 3)], [3, 2.6], m) for s in (-1, 1)]; c.tube([(x - 9.4, 15, 4), (x + 9.4, 15, 4)], [1.7], 'linen_')
    return 86, 78, 22, 9, paint, None


def hats(seed=1):
    """Boxes with hats, and one hat that did not want to go in."""
    def paint(c): [(c.hull((x, y + h, z), drum(h, r, 24), m), c.hull((x, y + 2 * h, z), drum(1.8, r + 1.4, 24), 'linen_')) for x, y, z, r, h, m in ((0, 0, 0, 17, 8, 'mauve'), (3, 19, 0, 13, 6, 'uphol'), (30, 0, 4, 11, 7, 'pinc'))]; c.hull((2, 34, 0), drum(1, 12, 22), 'velvet'); c.hull((2, 40, 0), drum(5, 7.4, 20, 6), 'velvet'); c.hull((2, 36.4, 0), drum(1.4, 7.8, 20), 'pinc')
    return 80, 54, 18, 11, paint, None


def bucket(seed=1):
    """A stand for umbrellas that is only a stand."""
    def paint(c): c.blob((0, .6, 3), (24, 1.4, 13), 'water'); c.hull((0, 18, 0), drum(17, 12, 24, 14), 'china_'); [c.tube([(14.4 * np.sin(a), 35, 14.4 * np.cos(a)) for a in np.linspace(0, 6.283, 25)], [1.4], 'gold')]; [(c.tube([(x, 34, 0), (x + t, 50, 0)], [4.4, 2.6], m), c.tube([(x + t, 50, 0), (x + 1.4 * t, 60, 0), (x + 1.4 * t + 4, 65, 0), (x + 1.4 * t + 8, 60, 0)], [1.5], 'planks')) for x, t, m in ((-6, -5, 'petrol'), (5, 4, 'mustard'))]
    return 60, 74, 20, 10, paint, None


def boots_(seed=1):
    def paint(c): [(c.tube([(x, 19, 0), (x, 5, 0)], [6, 5.4], m), c.blob((x - 4, 4, 2), (9, 4.4, 5.6), m), c.hull((x, 20, 0), drum(1.6, 7, 16), 'linen_')) for x, m in ((-20, 'petrol'), (-6, 'petrol'), (14, 'velvet'), (27, 'velvet'))]
    return 74, 30, 20, 11, paint, None


def mat_(seed=1):
    """A mat with a worn edge."""
    def paint(c): c.hull((0, 1.4, 0), slab(36, 1.4, 17, .6), 'mat_'); [c.tube([(s * 36, 1.6, z), (s * 41, 1.2, z)], [.9, .5], 'mat_') for s in (-1, 1) for z in range(-15, 16, 4)]; [c.mark((x, 3, 6 * np.sin(x / 5)), -2, 4) for x in np.arange(-24, 25, .5)]
    return 92, 12, 10, 18, paint, None


low.PLACES |= {
    'carpet': ('b89078', 'd0ac8c', '34243c', '906c68', [(standing, 10, 1.02), (pillows, 128, .62, 1), (napper, 262, .42), (pillows, 470, .40, 2), (napper, 594, .62), (standing, 694, 1.0)]),
    'costumes': ('886c94', 'a88ca8', '241c38', '6c5478', [(rail_, 40, .98, 1), (hats, 150, .58, 1), (hats, 478, .42, 2), (rail_, 606, .70, 2), (hats, 706, .98, 1)]),
    'porch': ('7088a8', '94acc0', '1c2840', '6480a0', [(bucket, 32, 1.02), (boots_, 134, .58), (mat_, 360, .34), (boots_, 520, .46), (bucket, 610, .64), (boots_, 704, 1.0)]),
    'halfopen': ('947c98', 'b49cac', '28203c', '74607c', [(standing, 8, .98), (boots_, 206, .44), (mat_, 360, .36), (bucket, 480, .44), (pillows, 700, .98, 1)])}


def rug(planks, mid, line, edge):
    """Boards, and along the middle a carpet with a pattern that is calm where one stands."""
    def go(g):
        u, v, pick = g['u'], g['v'], g['pick']; t = np.random.default_rng(3).random((90, 60)); row = np.floor(u / 14); img = pick(.36 + .18 * t[row.astype(int) % 90, np.floor(v / 120 + .4 * (row % 3)).astype(int) % 60] + .20 * (g['fine'] - .5) + .22 * g['pool'], *planks); img[np.abs(u / 14 - row) < .05] *= .6
        m = np.abs(v - 146) < 70; img[m] = pick(.42 + .26 * (g['fine'] - .5) + .28 * g['pool'], *mid)[m]; e = m & (np.abs(np.abs(v - 146) - 61) < 4); img[e] = C(line); e = m & (np.abs(np.abs(v - 146) - 50) < 1.6); img[e] = C(edge); a, b = (u + 400) % 64 - 32, (v - 146); q = m & (np.abs(np.hypot(a, b * .6) - 11) < 1.4) & (np.abs(b) < 46); img[q] = C(edge) * .9; return img
    return go


def tiled(g):
    """Tiles, and on them the puddles of everybody who has come in."""
    t, a, b, row, col = g['tiles'](24, 24); pick = g['pick']; img = pick(.40 + .14 * ((row + col) % 2) + .14 * (t - .5) + .16 * (g['fine'] - .5) + .22 * g['pool'], '2c3c5c', '48608c', '6884a8', '8ca8c0', 'b4ccd8'); img[np.minimum(a, b) < .7] = C('34486c'); wet = g['big'] + .3 * g['mid_'] > .80; img[wet] = img[wet] * .60 + C('a8d0f0') * .36; return img


WARM = ('34243c', '543c4c', '7c5858', 'a07864', 'c49c7c'); DARK = ('201830', '382840', '584058', '7c5c70', 'a08090')
low.FLOORS |= dict(carpet=rug(WARM, ('342850', '4c3c70', '685490', '8870a8', 'a890c0'), 'd8b068', 'b498c4'), costumes=rug(DARK, ('20303c', '2c4c54', '40686c', '5c8884', '80a89c'), 'c8a468', '88b0a4'), porch=tiled, halfopen=rug(DARK, ('342850', '4c3c70', '685490', '8870a8', 'a890c0'), 'd8b068', 'b498c4'))


def banks(cols):
    def go(s, r, a, b): [s.heap(x, 206, rx, ry, [(0, cols[0]), (.55, cols[1]), (1, cols[2])], int(x)) for x, rx, ry in ((0, 104, 54), (720, 108, 58))]
    return go


FRONT = dict(carpet=('2c1c30', '5c4050', 'a07c70'), costumes=('1c142c', '40304c', '7c6480'), porch=('182438', '3c5470', '88a4b8'), halfopen=('241c34', '4c3c58', '8c748c'))
low.FRONTS |= {k: banks(v) for k, v in FRONT.items()}; low.NEAR |= {k: v[:2] for k, v in FRONT.items()}
low.RAYS |= dict(carpet=('ffd8a0', 84, 20, 44, 9), costumes=('ffd0b0', 84, 20, 44, 9), porch=('d0e4ff', 60, 60, 130, 9), halfopen=('e8f0ff', 60, 60, 130, 9)); SHADE = dict(carpet='4c3850', costumes='34284c', porch='344c6c', halfopen='40345c'); ALL = tuple(SHADE)


def ground(place): keep = low.PLACES[place]; low.PLACES[place] = (*keep[:2], SHADE[place], *keep[3:]); low.ground(place); low.PLACES[place] = keep


def far(place):
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')
    for i in {'porch': (1, 0), 'halfopen': (4, 3, 2, 1, 0)}.get(place, (0,)): fn = globals()['far_' + place]; fn(i) if place in ('porch', 'halfopen') else fn(); i and shutil.move(f'{here}/{place}_far.png', f"{here}/{place}_{'home' if place == 'porch' else i}_far.png")


if __name__ == '__main__':
    a = sys.argv[1:]
    for p in [x for x in a if x in ALL] or ALL:
        for t in [x for x in a if x not in ALL] or ['far', 'mid', 'ground', 'near', 'rays']: far(p) if t == 'far' else ground(p) if t == 'ground' else getattr(low, t)(p)
