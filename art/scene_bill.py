"""Paints the places of the thirty-fourth act: python3 art/scene_bill.py [place] [layer]

drop        the ground below a tree that nobody has ever seen the top of. Cutlery falls from it and stays where it lands
ledger      a narrow street. Every wall is an account, and none of them is closed
appraisal   the pan of a scale high up in the tree. Behind it hangs the ship on its anchor chain, and the friends pull. _1_far and _2_far: the ship is higher, _empty_far: it is gone"""
import os, shutil, sys
import numpy as np
import scene_low as low
import scene_moor as moor
from raster import hexc, rot, slab
from clock import disc, drum
from scene import C, W, clamp, noise, ramp
from scene_chair import seg_
from scene_even import box
from scene_inside import rbox
from scene_low import H, XX, YY, finish, glow, sky

R = lambda *c: [hexc(x) for x in c]
low.SCRIPT = 'scene_bill.py'
low.SEA = low.SEA | {'silv': (R('4c5878', '8494b0', 'c0ccdc', 'f0f4fc', 'ffffff'), .45, .10), 'golda': (R('7c4820', 'bc7c28', 'ecb840', 'fce488', 'fffce0'), .40, .10), 'bark': (R('2c2030', '4c3438', '745040', '9c7450', 'c49c6c'), .08, .03), 'book': (R('3c2438', '683448', '945060', 'bc7c78'), .1, .03), 'bookb': (R('1c3044', '2c5064', '487c88', '80b0b0'), .1, .03),
                     'leafp': (R('9c8468', 'd0b890', 'f0dcb4', 'fcf4dc'), .05, .02), 'velvet': (R('3c1c48', '603068', '8c4c8c', 'b87cb0'), .08, .03), 'mossy': (R('1c3834', '30584c', '548054', '88ac64'), .05, .02), 'inkp': (R('141828', '243048', '3c5070', '7c98b8'), .5, .10)}
FONT = {c: [int(b) for b in g] for c, g in {'0': '75557', '1': '26227', '2': '71747', '3': '71717', '4': '55711', '5': '74717', '6': '74757', '7': '71122', '8': '75757', '9': '75717', '+': '02720', '-': '00700', ',': '00024', '=': '07070', ' ': '00000', '%': '51245', 'x': '05250'}.items()}


def words(img, text, x, y, k, col, a=1., only=None, slope=0.):
    """Numbers on a wall, made of squares of k. slope: how far the line falls per unit, for a wall that is seen from the side."""
    for i, ch in enumerate(text):
        for j, row in enumerate(FONT[ch]):
            for b in range(3):
                if row >> (2 - b) & 1:
                    px = x + (i * 4 + b) * k; py = y + j * k + slope * (px - x); m = (XX >= px) & (XX < px + k) & (YY >= py) & (YY < py + k); m = m if only is None else m & only; img[m] = img[m] * (1 - a) + C(col) * a


def fork(img, x, y, L, a, col='c4d0e0', lit='fcfeff', spoon=False):
    """A fork or a spoon in the air, seen from the side. a: 0 falls straight down."""
    a = np.radians(a); u, v = ((XX - x) * np.cos(a) + (YY - y) * np.sin(a)) / L, (-(XX - x) * np.sin(a) + (YY - y) * np.cos(a)) / L; m = (np.abs(u) < .045 + .03 * (v < -.3)) & (v > -.5) & (v < .2)
    if spoon: m |= np.hypot(u / .15, (v - .34) / .2) < 1
    else: m |= (np.abs(u) < .13) & (v > .14) & (v < .26) | (v >= .24) & (v < .5) & (np.abs(np.abs(u) - .1) < .032) | (v >= .24) & (v < .5) & (np.abs(u) < .03)
    img[m] = C(col); img[m & (u < -.005)] = C(lit)


def far_drop():
    """The trunk is as wide as a street, and its roots are hills. High up something shines, and from there it falls."""
    img = sky((0, 'fce49c'), (.16, 'e8c878'), (.42, '94ac84'), (.66, '5c8c84'), (1, '3c6464')); n, f = noise(H, W, 80, 3, 5) - .5, noise(H, W, 6, 2, 8) - .5
    # other trees, far away and pale
    for x, w in ((40, 15), (112, 9), (628, 11), (694, 18)): m = np.abs(XX - x - 5 * np.sin(YY / 40 + x)) < w * (1 + .5 * clamp((YY - 170) / 60)); img[m] = img[m] * .45 + C('6c9084') * .55
    # the trunk: it takes the middle, and its roots run out to both sides
    d = np.abs(XX - 372 - 10 * np.sin(YY / 90)); half = 118 + 26 * np.exp(-YY / 34) + 150 * clamp((YY - 120) / 116) ** 2.4; m = d < half; u = (XX - 372) / half
    groove = np.sin(u * 15 + .6 * np.sin(YY / 30) + n * 3); t = clamp(.56 - .34 * u - .10 * (YY / H) + .10 * groove + .10 * n); img[m] = ramp(t, [(0, '3c3444'), (.35, '64504c'), (.65, '8c7058'), (1, 'c8a470')])[m]; img[m & (groove > .93)] *= .80; img[m & (d > half - 3) & (u < 0)] = C('ecc884')
    # stairs of small lit windows run round it, for somebody lives in there
    for i in range(9): x, y = 268 + 25 * i, 150 - 13 * i; q = np.abs(XX - x) < 15; img[q & (np.abs(YY - y - 14) < 2.4)] = C('54404c'); img[q & (np.abs(YY - y - 12) < .9)] = C('e4bc80')
    for x, y in ((292, 112), (352, 74), (446, 92), (420, 36), (318, 40)): glow(img, x, y, 20, 'ffd070', .28); rbox(img, x - 6.5, y - 8, x + 6.5, y + 8, 6, '4c3844'); rbox(img, x - 4.4, y - 6, x + 4.4, y + 6.4, 4, 'ffdc84')
    # what shines up there: the lowest branches, and on them the first of the nests
    for x, y, w in ((120, -4, 150), (600, 0, 150), (372, -16, 210)): e = np.hypot((XX - x) / w, (YY - y + 5 * np.sin(XX / 9)) / 34) < 1; img[e] = ramp(clamp(.8 - (YY - y) / 40 + f * .5), [(0, '4c7450'), (.5, '7c9c50'), (1, 'd8cc64')])[e]
    glow(img, 372, -20, 240, 'ffe490', .34)
    # hills of roots with moss
    for y0, amp, sc, c0, c1 in ((206, 10, 70, '2c5450', '6c9464'), (226, 6, 52, '24443c', '587c54')): top = y0 + amp * np.sin(XX / sc + y0); q = YY > top; img[q] = ramp(clamp(1 - (YY - top) / 26 + .3 * n), [(0, c0), (1, c1)])[q]; img[q & (YY < top + 1.6)] = C('a4bc74')
    for x, y, L, a, sp in ((66, 62, 34, 12, 0), (168, 118, 26, -16, 1), (214, 40, 22, 22, 0), (522, 58, 26, -10, 1), (574, 128, 34, 14, 0), (662, 78, 28, -22, 1), (486, 22, 18, 8, 0), (120, 172, 22, 30, 0), (640, 176, 24, -8, 0)): img[(np.abs(XX - x) < 1) & (YY < y - L * .9) & (YY > y - L * 1.9)] = C('f4f0d0'); fork(img, x, y, L * 1.45, a, spoon=sp)
    finish(img, 'drop', .4, .10)


def far_ledger():
    """Two rows of houses, and between them just so much sky that one can see where the money lives."""
    r = np.random.default_rng(5); img = sky((0, 'f8d078'), (.5, 'fce8ac'), (1, 'fcf0c8')); n, f = noise(H, W, 60, 3, 5) - .5, noise(H, W, 5, 2, 8) - .5; vx, vy = 372., 168.
    # the tree at the end of the street
    box(img, 356, 60, 388, 230, 'b48c58'); [img.__setitem__(np.hypot((XX - x) / a, (YY - y) / b) < 1, C(c)) for x, y, a, b, c in ((372, 56, 46, 26, 'c4b050'), (350, 40, 30, 20, 'dcc45c'), (396, 34, 34, 22, 'e8d470'))]; glow(img, 372, 30, 90, 'fff0a0', .3)
    for s in (-1, 1):
        dx = (XX - vx) * s; z = 330 / np.maximum(dx, 1)                                          # depth along the street: 1 beside the viewer
        m = (dx > 34) & (YY > vy - (vy + 40) / z * .96) & (YY < vy + 74 / z + 8); k = np.floor(z * 1.25); tone = r.random(40)[np.minimum(k, 39).astype(int)]; base = ramp(clamp(.86 - .06 * z + .10 * n + .2 * (tone - .5)), [(0, '7c5c5c'), (.4, 'a88470'), (.75, 'd8b890'), (1, 'f0dcb4')])
        img[m] = (base * (1. if s < 0 else .86))[m]; e = m & (np.abs(z * 1.25 - np.round(z * 1.25)) < .012 * z); img[e] = C('5c4450')
        # the account: long sums in rows that all run to the end of the street
        for i in range(7):
            v0 = -118 + 30 * i; row = np.abs((YY - vy) * z * 1. - v0) < 9; q = m & row; cell = (12 / z ** .0) ; a = np.log(np.maximum(dx, 1)) * 26; col = np.floor(a); g = np.floor(((YY - vy) * z - v0 + 9) / 18 * 5).clip(0, 4).astype(int); b = np.floor((a - col) * 4).astype(int)
            code = r.integers(0, 10, 400); hole = r.random(400) < .22; lut = np.array([[FONT[str(d)][j] >> (2 - t) & 1 if t < 3 else 0 for t in range(4)] for d in range(10) for j in range(5)]).reshape(10, 5, 4); ci = col.astype(int) % 400; bb = b if s > 0 else 2 - b; ink = (lut[code[ci], g, np.clip(bb, 0, 3)] == 1) & (b < 3) & ~hole[ci]; img[q & ink] = C('54405c' if (i + (s > 0)) % 3 else '9c5c34')
        # sills with lamps
        for zz in (1.35, 2.3, 4.2): x = vx + s * 330 / zz; y = vy - 108 / zz; w = 15 / zz; glow(img, x, y, 60 / zz, 'ffd880', .3); img[(np.abs(XX - x) < w * .8) & (np.abs(YY - y) < w * 1.3)] = C('3c3044'); img[(np.abs(XX - x) < w * .52) & (np.abs(YY - y) < w)] = C('ffb648'); img[(np.abs(XX - x) < w * .3) & (np.abs(YY - y) < w * .6)] = C('fff0a8')
    # washing lines with bills instead of washing
    for y0, dip, a, b in ((26, 16, 96, 640), (74, 10, 212, 526)):
        t = (XX - a) / (b - a); y = y0 + dip * 4 * t * (1 - t); q = (t > 0) & (t < 1); img[q & (np.abs(YY - y) < 1)] = C('64485c'); p = np.arange(.08, .95, .115 if y0 < 50 else .16)
        for i, tt in enumerate(p): x = a + tt * (b - a); yy = y0 + dip * 4 * tt * (1 - tt); w, h_ = (13, 30 + 12 * (i % 3)) if y0 < 50 else (8, 18 + 7 * (i % 2)); box(img, x - w, yy, x + w, yy + h_, 'fcf8e8'); box(img, x + w - 2, yy, x + w, yy + h_, 'd4c4a4'); [box(img, x - w * .7, yy + j, x + w * (.1 + .5 * ((i + j) % 2)), yy + j + 1.8, '8c7890') for j in range(6, h_ - 4, 6)]
    q = YY > 230; img[q] = C('a88470'); finish(img, 'ledger', .3, .10)


def person(img, x, y, k, coat, head, hat=None, lean=0.):
    """One of those who pull, as small as a thumb: a coat, a head, a hat."""
    m = (np.abs(XX - x - lean * (y - YY)) < 5.4 * k + 2.2 * k * clamp((YY - y + 20 * k) / (20 * k))) & (YY > y - 19 * k) & (YY < y); img[m] = C(coat); hx = x + lean * 24 * k; img[np.hypot(XX - hx, YY - y + 24 * k) < 5.6 * k] = C(head)
    if hat: img[(np.hypot((XX - hx) / 7.4, (YY - y + 28 * k) / 4.4) < k)] = C(hat)


def chain(img, p, q, sag, step=11.):
    p, q = np.array(p, float), np.array(q, float); N = max(int(np.hypot(*(q - p)) / step), 2); pts = [p + (q - p) * t + np.array([0, sag * 4 * t * (1 - t)]) for t in np.linspace(0, 1, N + 1)]
    for i, (a, b) in enumerate(zip(pts, pts[1:])):
        c = (a + b) / 2; an = np.arctan2(*(b - a)[::-1]); u, v = (XX - c[0]) * np.cos(an) + (YY - c[1]) * np.sin(an), -(XX - c[0]) * np.sin(an) + (YY - c[1]) * np.cos(an)
        if i % 2: m = (np.abs(u) < step * .62) & (np.abs(v) < 1.6); img[m] = C('5c6484'); img[m & (v < -.2)] = C('c4ccdc')
        else: e = np.hypot(u / (step * .66), v / (step * .40)); m = (e < 1.1) & (e > .56); img[m] = C('6c7494'); img[m & (v < 0)] = C('d8dce8')


def far_appraisal(step=0):
    """High up in the crown. The ship hangs there on its own anchor chain, and those who live in it hold on."""
    img = sky((0, 'fcc868'), (.4, 'fce49c'), (.7, 'fcf0cc'), (1, 'f4dca8')); n, f = noise(H, W, 70, 3, 5) - .5, noise(H, W, 6, 2, 8) - .5
    for x, y, a, b in ((90, 120, 90, 16), (300, 92, 120, 14), (560, 150, 140, 18), (420, 186, 180, 16)): e = np.hypot((XX - x) / a, (YY - y - 3 * np.sin(XX / 13)) / b) < 1; img[e] = img[e] * .4 + C('fffcf0') * .6
    # branches with nests, and in every nest something that shines
    for x0, y0, x1, y1, w in ((720, 40, 470, 78, 13), (720, 190, 610, 176, 11), (0, 66, 120, 92, 12)): d = seg_((x0, y0), (x1, y1)); t = clamp(((XX - x0) * (x1 - x0)) / (x1 - x0) ** 2); m = d < w * (1 - .6 * t); img[m] = C('9c7048'); img[m & (YY < y0 + (y1 - y0) * t - w * .3 * (1 - .6 * t))] = C('dcac6c')
    for x, y, k in ((650, 34, 1.1), (520, 60, .8), (662, 172, .9), (44, 58, .9)):
        glow(img, x, y - 8 * k, 40 * k, 'fff4b0', .3); [box(img, x + a * k - 3 * k, y - (20 - abs(a) * .5) * k, x + a * k + 3 * k, y, c) for a, c in ((-14, 'c4d0e0'), (-4, 'f0c04c'), (7, 'ecf0f8'), (16, 'f0c04c'))]; e = (np.hypot((XX - x) / 32, (YY - y) / 17) < k) & (YY > y - 3 * k); img[e] = ramp(clamp(.5 + .4 * np.sin(XX * .5 + YY * .8) * .5 - (YY - y) / 40), [(0, '6c4840'), (.5, 'a07850'), (1, 'd8b078')])[e]
    # leaves
    for x, y, a, b in ((640, 2, 150, 26), (40, 6, 130, 30), (704, 98, 50, 22), (330, -12, 170, 20)): e = np.hypot((XX - x) / a, (YY - y + 4 * np.sin(XX / 8)) / b) < 1; img[e] = ramp(clamp(.75 - (YY - y) / 50 + f * .6), [(0, 'a08c34'), (.5, 'd0b444'), (1, 'f8e478')])[e]
    # the ship and its chain, which goes on to where nobody looks
    if step == 3: q = YY > 226; img[q] = ramp(clamp((YY - 226) / 12), [(0, 'fce088'), (.3, 'dca03c'), (1, 'a86c2c')])[q]; finish(img, 'appraisal', .4, .05); return                       # and there it hung
    y = (112, 88, 64)[step]; im = moor.ours(); moor.paste(img, im, 178, y, 222, (2, 5, 8)[step], .06); chain(img, (206, y - 38), (420, -14), 8, 13)
    # those who pull. The rope runs from the ship down to them, and the railing hides their feet
    foot = 232; chain(img, (244, y + 26), (292, foot - 17), -4, 9); q = (np.abs(YY - foot + 16) < 1.8) & (XX > 290) & (XX < 412); img[q] = C('7c8098')
    for x, k, c, h_, hat in ((398, 1.15, '7c5a94', 'f0c8a0', '4c3c5c'), (374, .95, '5c9c84', 'ecb48c', 'e0b048'), (349, 1.3, 'b08464', 'f0c8a4', '6c4838'), (324, 1., 'e8e4f8', 'f0c8a4', 'd8a478'), (302, 1.1, '4c6ca0', 'e8b48c', 'f4f0e8')): person(img, x, foot + 3, k, c, h_, hat, .26)
    q = YY > 226; img[q] = ramp(clamp((YY - 226) / 12), [(0, 'fce088'), (.3, 'dca03c'), (1, 'a86c2c')])[q]; finish(img, 'appraisal', .4, .05)


# ---------------------------------------------------------------- what stands there

def fork_(seed=1):
    """A fork as tall as a child. It came down head first."""
    def paint(c): Q = rot('z', (-9, 12)[seed % 2]); T = lambda x, y, z=0: Q @ np.array([x, y, z], float); [c.tube([T(x, -4), T(x, 15)], [1.8], 'silv') for x in (-7, 0, 7)]; c.hull(T(0, 18), slab(9, 4, 2, 1), 'silv', R=Q); c.tube([T(0, 20), T(0, 52), T(0, 62)], [2.4, 2, 3.8], 'silv'); c.blob((0, 0, 3), (15, 4.4, 8), 'mossy')
    return 56, 76, 18, 12, paint, None


def spoon_(seed=1):
    def paint(c): Q = rot('z', 14); T = lambda x, y, z=0: Q @ np.array([x, y, z], float); c.blob(T(0, 6), (8.6, 12, 3), 'silv', R=Q); c.tube([T(0, 16), T(0, 44), T(0, 54)], [2.4, 2, 3.6], 'silv'); c.blob((-1, 0, 4), (14, 5, 8), 'mossy')
    return 56, 66, 18, 12, paint, None


def root(seed=1):
    """The end of a root that has looked out of the ground."""
    def paint(c): c.tube([(-26, -2, 0), (-16, 15, 0), (0, 22, 0), (15, 14, 0), (25, -2, 0)], [9, 8, 7, 6], 'bark'); c.blob((-4, 28, 1), (13, 3.6, 6), 'mossy'); c.blob((-22, 1, 5), (12, 5, 8), 'mossy')
    return 84, 44, 16, 12, paint, None


def tray(seed=1):
    """A crate for what has come down today, sorted."""
    def paint(c): c.hull((0, 9, 0), slab(19, 8, 12, 1), 'planks'); [c.hull((0, y, 12.6), slab(20, 1.6, .8, .3), 'planks2') for y in (4, 14)]; [c.tube([(x, 15, z), (x + d, 32 + (x % 3) * 2, z)], [1.7], 'silv') for x, z, d in ((-12, 0, -3), (-5, 3, 1), (3, -2, 0), (10, 2, 4))]; c.blob((-5.4, 36, 3), (4.4, 6, 1.8), 'silv'); c.blob((14, 34, 2), (4.4, 6, 1.8), 'silv')
    return 56, 54, 22, 14, paint, None


def books(seed=1):
    """A pile of ledgers. The lowest one is still open."""
    def paint(c):
        for i, (m, w, a) in enumerate((('book', 19, 6), ('bookb', 17, -8), ('book', 18, 3), ('bookb', 15, 14))[:4 - seed % 2]): Q = rot('y', a); c.hull((0, 5 + 9 * i, 0), slab(w, 4.2, 13, .8), m, R=Q); c.hull((1.6, 5 + 9 * i, 1), slab(w - .6, 2.8, 12.6, .3), 'leafp', R=Q)
    return 54, 52, 20, 16, paint, None


def abacus(seed=1):
    def paint(c): [c.hull((x, 24, 0), slab(2.4, 24, 3, .8), 'planks2') for x in (-19, 19)]; [c.hull((0, y, 0), slab(21, 2.4, 3, .8), 'planks2') for y in (4, 45)]; [c.tube([(-18, y, 0), (18, y, 0)], [1], 'silv') for y in (14, 25, 36)]; [c.blob((x, y, 0), 4.4, m) for y, xs, m in ((14, (-13, -4, 5, 13), 'golda'), (25, (-13, -4, 13), 'velvet'), (36, (-13, 4, 13), 'bookb')) for x in xs]
    return 54, 60, 20, 10, paint, None


def ink(seed=1):
    """A pot of ink, and a feather that has written every wall here."""
    def paint(c): c.hull((0, 10, 0), drum(10, 13, 16, 9), 'inkp'); c.hull((0, 21, 0), drum(2, 8.4, 16), 'golda'); c.tube([(1, 20, 0), (10, 44, 0), (22, 62, 0)], [1.4, .8], 'leafp'); [c.blob((8 + 2.4 * i, 36 + 5.2 * i, 0), (5.4 - .5 * i, 5, 1.6), 'leafp', R=rot('z', -28)) for i in range(5)]
    return 66, 80, 18, 12, paint, None


def post_(seed=1):
    """A post of the railing with a ball on it."""
    def paint(c): c.hull((0, 3, 0), slab(9, 3, 9, 1), 'golda'); c.hull((0, 21, 0), drum(16, 4.4, 14), 'velvet'); c.hull((0, 38, 0), drum(2, 7, 16), 'golda'); c.blob((0, 46, 0), 6.6, 'golda')
    return 36, 62, 16, 12, paint, None


def weights(seed=1):
    """What things are weighed against: three weights with handles."""
    def paint(c): [(c.hull((x, h_, z), drum(h_, r_, 18, r_ - 1.5), 'golda'), c.hull((x, 2 * h_ + 1.6, z), drum(1.6, r_ * .35, 12), 'golda'), c.blob((x, 2 * h_ + 5, z), r_ * .42, 'golda')) for x, z, h_, r_ in ((-13, 0, 11, 12), (9, 1, 7.4, 8.6), (23, 5, 4.6, 5.6))]
    return 70, 48, 18, 14, paint, None


def case_(seed=1):
    """A case of glass on a cushion, and it is still empty."""
    def paint(c): c.hull((0, 8, 0), slab(15, 8, 11, 1), 'planks2'); c.hull((0, 18, 0), slab(12, 2.4, 8.4, 1.4), 'velvet'); [c.tube([(x, 17, z), (x, 44, z)], [1.3], 'golda') for x in (-13, 13) for z in (-9, 9)]; c.hull((0, 45, 0), slab(15, 1.8, 11, .8), 'golda'); c.blob((0, 50, 0), 3.4, 'golda')
    return 48, 66, 20, 14, paint, None


low.PLACES |= {'drop': ('8cac84', 'c8c884', '24403c', '4c7058', [(root, 20, 1.15, 1), (fork_, 124, .56, 2), (spoon_, 250, .36), (tray, 486, .42), (fork_, 604, .62, 1), (root, 704, 1.0, 2)]),
               'ledger': ('d8b48c', 'f4dcb0', '4c3444', '94705c', [(books, 20, 1.2, 2), (ink, 122, .56), (books, 262, .34, 1), (abacus, 482, .40), (books, 606, .56, 2), (abacus, 702, 1.1)]),
               'appraisal': ('f0cc7c', 'fcecb8', '5c3848', 'b47c4c', [(post_, 14, 1.25), (weights, 128, .54), (post_, 256, .42), (post_, 470, .42), (case_, 604, .60), (post_, 706, 1.25)])}


def moss_(g):
    """Moss, and in it the tips of everything that has fallen before."""
    img = g['pick'](.20 + .46 * g['fine'] * .6 + .3 * (g['big'] - .5) + .20 + .22 * g['pool'], '1c3c38', '2c5848', '447850', '6c9c58', '9cbc68', 'd0d480'); r = np.random.default_rng(4)
    for x, y in zip(r.uniform(0, g['w'], 70), r.uniform(4, g['h'], 70)):
        k = .5 + y / g['h'] * 1.5; a = r.uniform(-.7, .7); dx, dy = g['xx'] - x, (g['yy'] - y) * 2; u, v = dx * np.cos(a) + dy * np.sin(a), -dx * np.sin(a) + dy * np.cos(a); m = (np.abs(v) < .9 * k) & (np.abs(u) < 7 * k) | (np.hypot((u - 8 * k) / 3.4, v / 2.2) < k)
        if abs(x - g['w'] / 2) > 60 or y > g['line'] + 24: img[m] = C('8ca4a4'); img[m & (v < 0)] = C('dce8dc')
    return img


def slabs_(g):
    """Every stone of the street has a number, so that one can pay for each step."""
    t, e, *_ = g['tiles'](34, 11, .5); img = g['pick'](.40 + .26 * (t - .5) + .20 * (g['mid_'] - .5) + .10 * (g['fine'] - .5) + .18 * g['pool'], '6c4c54', '8c6860', 'b08c74', 'd0b08c', 'ecd4a8'); img[e < 1.1] = C('5c4050'); return img


def pan_(g):
    """The pan of the scale: gold, and turned on a lathe."""
    d = np.hypot((g['xx'] - g['w'] / 2) / 1.0, (g['yy'] - g['line']) * 3.1); s = np.sin(d / 5.2); img = g['pick'](.52 + .11 * s + .14 * (g['mid_'] - .5) + .22 * g['pool'] - .10 * clamp((d - 150) / 60), '8c5828', 'b87c30', 'dca440', 'f4cc64', 'fce894', 'fffad4')
    for r_ in (62, 150): img[np.abs(d - r_) < 1.5] = C('a06828'); img[np.abs(d - r_ - 2) < 1] = C('fff4b8')
    return img


low.FLOORS |= dict(drop=moss_, ledger=slabs_, appraisal=pan_)
def f_(*c): return lambda s, r, a, b: [s.heap(x, 210, rx, ry, [(0, c[0]), (.55, c[1]), (1, c[2])], int(x)) for x, rx, ry in ((0, 104, 40), (720, 104, 42))]
low.FRONTS |= dict(drop=f_('1c3834', '30584c', '6c9458'), ledger=f_('3c2838', '6c4850', 'a87c6c'), appraisal=f_('4c2848', '744068', 'b07c9c')); low.NEAR |= dict(drop=('1c3834', '30584c'), ledger=('3c2838', '6c4850'), appraisal=('4c2848', '744068')); low.RAYS |= dict(drop=('ffe89c', 100, -10, 60, 8), ledger=('fff0b8', 90, -10, 60, 8), appraisal=('fff4c0', 130, -8, 80, 8))
ALL = ('drop', 'ledger', 'appraisal'); SHADE = dict(drop='1c3438', ledger='4c3444', appraisal='7c4c38')


def ground(place): keep = low.PLACES[place]; low.PLACES[place] = (*keep[:2], SHADE[place], *keep[3:]); low.ground(place); low.PLACES[place] = keep


def far(place):
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets'); fn = globals()['far_' + place]
    if place == 'appraisal':
        for i, n in ((1, '1'), (2, '2'), (3, 'empty')): fn(i); shutil.move(f'{here}/{place}_far.png', f'{here}/{place}_{n}_far.png')
    fn()


if __name__ == '__main__':
    a = sys.argv[1:]
    for p in [x for x in a if x in ALL] or ALL:
        for t in [x for x in a if x not in ALL] or ['far', 'mid', 'ground', 'near', 'rays']: far(p) if t == 'far' else ground(p) if t == 'ground' else getattr(low, t)(p)
