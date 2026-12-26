"""Paints the places of Yesterday: python3 art/scene_yesterday.py [place] [layer]

Somebody has put them up from memory, so they are as pretty as postcards. What gives them away: every cloud is the same cloud,
every wave the same wave, and behind each place shines a trail of silver.

lane     a street in August at four in the afternoon, with the whole view at its end    shady    its other side, below the plane trees
noon     the bay at noon, blue at last, with the fair on the pier                       wet      the same beach where the sea reaches
supper   the village square at supper time, with one round table                        kitchen  the yard behind it, where it steams
closing  in front of the post office at five to six (closing_six_far: the clock strikes, closing_dusk_far: it dissolves)"""
import sys
import numpy as np
import scene_house as house, scene_low as low, scene_post as mail
from clock import drum
from guffaw import ring
from raster import Canvas, bezier, rot, slab
from scene import C, W, blur, clamp, noise, over, ramp, save
from scene_low import H, XX, YY, finish, glow, sky, stars

low.SCRIPT = 'scene_yesterday.py'
BASE_Y = 228
TWICE = False                                   # from the second trip on there are two trails, and nobody says why
HOUR = {'closing': (5, 55), 'six': (6, 0)}


# ---------------------------------------------------------------- what is far away

def puff(img, x, y, s, lit, dim, k=1.):
    """The cloud. There is only one, and it is used again and again."""
    top = np.full(img.shape[:2], -1e3)
    for dx, dy, r in ((-34, 3, 13), (-19, -6, 18), (2, -13, 24), (23, -4, 17), (38, 4, 11), (-6, -26, 13), (12, -24, 12)): d = r * r - ((XX - x) / s - dx) ** 2 - ((YY - y) / s - dy) ** 2; top = np.maximum(top, d / r)
    base = (YY - y) / s < 9; m = clamp(top * s / 1.4) * base; h = clamp(.5 - ((YY - y) / s + 12) / 40 - ((XX - x) / s - 10) / 160 + clamp(top / 14) * .12); img[:] = over(img, ramp(h, [(0, dim), (.45, lit), (1, 'ffffff')]), m * k)


def hills(img, rows, seed=20):
    r = np.random.default_rng(seed)
    for j, (base, amp, col, lite) in enumerate(rows):
        e = base - amp * (noise(H, W, 100 - 14 * j, 2, seed + j)[0:1] - .3) * 2; m = YY > e; q = noise(H, W, 30, 3, seed + 10 + j); img[m] = (C(col) + (C(lite) - C(col)) * clamp(1 - (YY - e) / 12 + (q - .5))[..., None])[m]
        f = np.floor((XX + (YY - e) * 2) / (24 + 9 * j)) + 7 * np.floor((YY - e) / (5 + 2 * j)); h = (np.sin(f * 12.9) * 43758.5) % 1
        for lo, hi, c in ((0, .2, 'f4d878'), (.2, .32, 'c8dc78')): k = m & (h > lo) & (h < hi) & (YY - e > 2); img[k] = img[k] * .5 + C(c) * .5
        for i in range(34): x = r.uniform(0, W); y = np.interp(x, np.arange(W), e[0]) + r.uniform(1, 12); s = r.uniform(1.6, 2.6) * (.8 + .3 * j); d = np.hypot((XX - x) / 1.2, YY - y + s); m2 = d < s; img[m2] = C(col) * .74; img[m2 & (YY < y - s * 1.2)] = C(lite) * .98


def row(img, side, vp, fronts, shade=1., lit=None, near=.98):
    """One side of a street, seen along it. fronts: how wide, how high, wall, roof, shutters. Everything is measured in the
    plane of the fronts, so the windows grow towards us as they should. lit: how many of them have a light."""
    q = (XX - vp[0]) * side; k = np.maximum(q, 1) / 330.; z = 1 / k - near; y = (vp[1] + 118 * k - YY) / k * .56; at = 0.; rd = np.random.default_rng(int(side * 5 + 9))
    for i, (w, h, wall, roof, shut) in enumerate(fronts):                                                                                # y: how high above the pavement
        a = (z - at) / w; on = (q > 1) & (a >= 0) & (a < 1); at += w; sun = 1 if side > 0 else .86; m = on & (y > 0) & (y < h); u = a * w * 118; g = noise(H, W, 9, 2, i + 40)[..., None]
        img[m] = (C(wall) * shade * sun * (.94 + .12 * g))[m]; e = on & (y < 9); img[e] = C(wall) * .74 * shade; e = on & (np.abs(y - h) < 3); img[e] = C(wall) * 1.1 * shade
        m = on & (y >= h + 2) & (y < h + 34); tile = (np.floor((y - h) / 5) % 2) * .06; img[m] = (C(roof) * shade * sun * (.9 + tile + .004 * (y - h))[..., None])[m]; e = on & (np.abs(y - h - 34) < 2); img[e] = C(roof) * .7
        n = max(2, int(round(w * 4.4))); c = (a * n) % 1; j = np.floor(a * n); door = 1 if i % 2 else 0
        for f in range(int(h // 46)):
            y0 = 18 + 46 * f; win = on & (np.abs(c - .5) < .17) & (np.abs(y - y0 - 12) < 12) & ((j != door) | (f > 0)); fr = on & (np.abs(c - .5) < .21) & (np.abs(y - y0 - 12) < 14.5) & ((j != door) | (f > 0)); sh = on & (np.abs(c - .5) < .36) & (np.abs(c - .5) > .21) & (np.abs(y - y0 - 12) < 13) & ((j != door) | (f > 0))
            img[sh] = (C(shut) * shade * (.84 + .16 * (np.floor(y / 3) % 2))[..., None])[sh]; img[fr] = C('fcf4e4') * shade
            for t in range(n):
                b = win & (j == t); on_ = lit is not None and rd.random() < lit; img[b] = C('ffd078') if on_ else (C('6c94b4') * shade + .10 * np.clip((y - y0) / 24, 0, 1)[..., None])[b]
            bar = win & ((np.abs(c - .5) < .014) | (np.abs(y - y0 - 13) < .9)); img[bar] = C('fcf4e4') * shade; box = fr & (y < y0 + 1.6) | on & (np.abs(c - .5) < .24) & (np.abs(y - y0 + 2) < 3) & ((j != door) | (f > 0)); img[box] = (np.where((np.floor(c * 60) % 3 == 0)[..., None], C('f4d470'), C('5c9c5c')) * shade)[box]
        d = on & (j == door) & (np.abs(c - .5) < .23) & (y < 35); img[d] = C('fcf4e4') * shade; d = on & (j == door) & (np.abs(c - .5) < .18) & (y < 32); img[d] = C(shut) * .8 * shade; e = on & (a < .012 * (1 + 1 / w)) & (y > 0) & (y < h + 34); img[e] = img[e] * .72


def ribbon(img, pts, w0, w1, col, k=.8):
    """The trail of silver. It is a little too bright to be a path."""
    pts = np.array(bezier(pts, 80)); t = np.linspace(0, 1, len(pts))
    for (x, y), s in zip(pts[:, :2], t): w = w0 + (w1 - w0) * s; m = (np.abs(XX - x) < w) & (np.abs(YY - y) < max(.7, w * .16)); img[m] = img[m] * (1 - k) + C(col) * k


STREET = [(.30, 104, 'fce4bc', '8c74a8', '4c9c98'), (.34, 118, 'f8d08c', '5c8c94', 'f4f0dc'), (.40, 100, 'd4ecd4', '94785c', '3c7c8c'), (.46, 124, 'fcf0dc', '7c6ca0', 'e0a838'), (.6, 106, 'fcdca4', '4c8088', '8464a0'), (.8, 120, 'c8e4ec', '8c74a8', 'fcf0dc'), (1.2, 104, 'fce8c4', '94785c', '4c9c98'), (2, 116, 'f4d498', '7c6ca0', '3c7c8c'), (4, 100, 'dcecd4', '5c8c94', 'e0a838')]


def far_lane(name='lane', shade=1.):
    img = sky((0, '3c94dc'), (.3, '7cc4f0'), (.52, 'c8ecf4'), (.64, 'fff4d0'), (1, 'fff0c0')); glow(img, 470, 40, 150, 'fff0b0', .30)
    for x, y, s in ((210, 70, 1.05), (402, 100, .60), (560, 58, .84), (338, 134, .32)): puff(img, x, y, s, 'fff8e8', 'b4d0ec')
    m = YY > 186; img[m] = ramp((YY - 186) / 14, [(0, '4ca4dc'), (1, '6cc4e0')])[m]                                                   # the whole view: the sea, seven hills, and a road that nobody hurries on
    for i in range(60): r = np.random.default_rng(i); x, y = r.uniform(200, 520), r.uniform(187, 197); m = (np.abs(XX - x) < 3) & (np.abs(YY - y) < .6); img[m] = C('e8fcff')
    for x in (322, 352, 382): m = (np.abs(XX - x) < 1.) & (YY > 178) & (YY < 188) | (XX > x) & (XX < x + (YY - 178) * .6) & (YY > 178) & (YY < 186); img[m] = C('ffffff')
    hills(img, ((206, 9, '84b8a4', 'b4dcac'), (214, 9, '6cb074', 'a8d880'), (222, 7, '5ca85c', 'a4d868'))); ribbon(img, [(372, 228, 0), (340, 219, 0), (394, 212, 0), (366, 203, 0)], 3, .8, 'f4f8fc', .85)
    m = YY > 226; img[m] = C('ecd8b0') * shade
    row(img, -1, (360, 212), STREET, shade); row(img, 1, (360, 212), STREET[3:] + STREET[:2], shade)
    if name == 'shady':
        n = noise(H, W, 26, 4, 5); d = noise(H, W, 7, 3, 6); e = 74 + 34 * np.abs((XX - 360) / 300) ** 1.4 + 40 * (n - .5) + 22 * (d - .5); m = YY < e; tone = clamp(.35 + .9 * (d - .4) + .5 * (n - .5) - .004 * (e - YY)); img[m] = ramp(tone, [(0, '1c5450'), (.4, '34845c'), (.75, '78bc58'), (1, 'd4ec80')])[m]; hole = m & (d > .66) & (e - YY < 40); img[hole] = C('f4fcc8')
    finish(img, name, .5, .10 if name == 'lane' else .16)


def wheel_far(img, x, y, r, col, dark, cars):
    d = np.hypot(XX - x, YY - y); an = np.arctan2(YY - y, XX - x)
    for s in (-1, 1): m = (np.abs(XX - x - s * (YY - y) * .42) < 1.6) & (YY > y) & (YY < y + r * 1.35); img[m] = C(dark)
    for q in (r, r * .82): m = np.abs(d - q) < 1.1; img[m] = C(col)
    m = (np.abs(np.sin(an * 6)) * d < .9) & (d < r); img[m] = C(col); m = d < 4; img[m] = C(cars[0])
    for i in range(12): a = i * np.pi / 6 + .26; cx, cy = x + r * np.cos(a), y + r * np.sin(a) + 4; m = (np.abs(XX - cx) < 4) & (np.abs(YY - cy) < 3.2); img[m] = C(cars[i % len(cars)]); m = (np.abs(XX - cx) < 4.6) & (np.abs(YY - cy + 3.6) < 1.1); img[m] = C('fffaf0')


def houses_far(img, x0, x1, y, s, seed, walls, roofs):
    """A small town that climbs up from the harbor."""
    r = np.random.default_rng(seed)
    for lvl in range(3, -1, -1):
        x = x0 + lvl * 9 * s
        while x < x1 - lvl * 16 * s:
            w, h = r.uniform(9, 14) * s, r.uniform(13, 20) * s; f = y - lvl * 12 * s; wall, roof = walls[int(r.integers(len(walls)))], roofs[int(r.integers(len(roofs)))]; m = (XX > x) & (XX < x + w) & (YY < f + 9 * s) & (YY > f - h); img[m] = C(wall); m = (XX > x + w * .72) & (XX < x + w) & (YY < f + 9 * s) & (YY > f - h); img[m] = C(wall) * .86
            m = (np.abs(XX - x - w / 2) < w * .62 - (f - h - YY) * .8) & (YY <= f - h) & (YY > f - h - 8 * s); img[m] = C(roof)
            for j in range(2):
                for i in range(2): m = (np.abs(XX - x - w * (.3 + .4 * i)) < 1.2 * s) & (np.abs(YY - f + h * (.72 - .42 * j)) < 1.9 * s); img[m] = C('3c6c9c')
            x += w + r.uniform(-1, 3) * s


def far_noon(name='noon'):
    img = sky((0, '1478dc'), (.35, '3ca0f0'), (.58, '9cdcf8'), (.62, 'dcf8f8'), (1, 'dcf8f8')); glow(img, 360, 8, 110, 'fffce0', .75); m = np.hypot(XX - 360, YY - 16) < 15; img[m] = C('fffff0')            # the sun stands exactly on top
    for x, y, s in ((120, 78, .86), (246, 116, .46), (474, 116, .46), (600, 78, .86)): puff(img, x, y, s, 'ffffff', 'b8dcf8')
    sea = YY > 168; t = clamp((YY - 168) / 60); img[sea] = ramp(t, [(0, '1450b8'), (.35, '1c78dc'), (.7, '34b4e8'), (.92, '84e4ec'), (1, 'd8fcf4')])[sea]
    for i in range(9):                                                                                                               # and every wave is the same wave
        y = 173 + 5.6 * i + .12 * i * i; p = 46 + 9 * i; w = ((XX + 23 * (i % 2)) % p) / p; m = (np.abs(YY - y + (1.2 + .3 * i) * np.sin(w * np.pi) ** 2 * 2) < .6 + .1 * i) & (w > .18) & (w < .82); img[m] = C('e4fcff')
    m = (YY > 154 + 34 * clamp((XX - 0) / 250) ** 1.7 + 3 * np.sin(XX / 13)) & (XX < 236) & (YY < 184); img[m] = ramp(clamp((YY - 150) / 34), [(0, 'a4dc7c'), (.3, '6cb868'), (.6, 'e8dcc0'), (1, 'c4b49c')])[m]     # the headland with the town, and the lighthouse that is finished
    houses_far(img, 36, 196, 166, .95, 4, ('ffffff', 'f0f8ff', 'e0f0fc'), ('1c64c8', '2c80dc', '1454ac')); x = 214
    m = (np.abs(XX - x) < 7 - (182 - YY) * .035) & (YY < 184) & (YY > 104); img[m] = np.where(((YY // 16) % 2 == 0)[..., None], C('ffffff'), C('1c64d0'))[m]; m = (np.abs(XX - x) < 7) & (np.abs(YY - 104) < 1.6); img[m] = C('143c8c'); m = (np.abs(XX - x) < 3.4) & (YY < 103) & (YY > 95); img[m] = C('fff0a0'); m = (np.abs(XX - x) < 5 - (95 - YY) * .7) & (YY <= 95) & (YY > 88); img[m] = C('143c8c')
    for x in np.arange(470, 726, 11.): m = (np.abs(XX - x) < 1.2) & (YY > 170) & (YY < 190 - 3 * np.cos(x)); img[m] = C('8c6c5c')
    wheel_far(img, 640, 112, 42, 'fffaf0', 'c8a878', ('fcc838', '30b0a8', 'f49c5c', '9c74cc'))                                         # the pier, and on it the fair
    for x, w, h, a, b in ((520, 26, 38, 'fcc848', 'fffaf0'), (566, 17, 28, '38b4b0', 'fffaf0'), (702, 20, 32, 'a880d4', 'fffaf0')):
        v = 170 - YY; hw = np.where(v < h * .45, w, w * clamp(1.02 - (v - h * .45) / (h * .56)) ** 1.2); m = (np.abs(XX - x) < hw) & (v > 0) & (v < h); st = np.floor((XX - x) / np.maximum(hw, 1) * 4) % 2 == 0; img[m] = np.where(st[..., None], C(a), C(b))[m]; m = (np.abs(v - h * .45) < 1.5) & (np.abs(XX - x) < w + 2); img[m] = C(b) * .92; m = (np.abs(XX - x) < 1) & (v >= h - 1) & (v < h + 9); img[m] = C('8c6c5c'); m = (XX > x) & (XX < x + 9 - np.abs(v - h - 6) * 1.6) & (np.abs(v - h - 6) < 4); img[m] = C(a)
    m = (XX > 462) & (np.abs(YY - 171) < 2.6); img[m] = C('c49c78'); m = (XX > 462) & (np.abs(YY - 169.4) < .8); img[m] = C('f0d4a8')
    for x in np.arange(476, 720, 21.): m = np.hypot(XX - x, YY - 160 - 3 * np.sin(x)) < 1.7; img[m] = C(('fff4b0', 'fcc838', '8ce4dc')[int(x) % 3])
    for x, y in ((300, 188), (420, 188)): m = (np.abs(XX - x) < 9 + (y - YY) * .8) & (YY < y) & (YY > y - 4); img[m] = C('ffffff'); m = (XX > x) & (XX - x < (YY - y + 25) * .5) & (YY > y - 25) & (YY < y - 5); img[m] = C('fffaf0'); m = (XX < x - 1) & (x - XX < (YY - y + 21) * .36) & (YY > y - 21) & (YY < y - 5); img[m] = C('f8d468')
    ribbon(img, [(356, 228, 0), (372, 206, 0), (346, 188, 0), (360, 170, 0)], 9, 1.2, 'f8ffff', .55); m = YY > 221 + 2 * np.sin(XX / 21) + (0 if name == 'noon' else 5); img[m] = C('fcecc4'); finish(img, name, .4, .08)


def bunting(img, x0, x1, y0, sag, bulbs=True, n=16, seed=1):
    t = clamp((XX - x0) / (x1 - x0)); y = y0 + sag * 4 * t * (1 - t); m = (np.abs(YY - y) < .8) & (XX > x0) & (XX < x1); img[m] = C('3c2c4c')
    for i in range(1, n):
        s = i / n; x = x0 + (x1 - x0) * s; yy = y0 + sag * 4 * s * (1 - s)
        if bulbs: glow(img, x, yy + 6, 11, 'ffc868', .28); m = ((XX - x) / 4) ** 2 + ((YY - yy - 6) / 5) ** 2 < 1; img[m] = C(('ffe8a0', 'ffd478', 'fff4c8')[i % 3])
        else: m = (np.abs(XX - x) < 5 - (YY - yy) * .55) & (YY > yy) & (YY < yy + 9); img[m] = C(('fce4b8', '8cc8b8', 'f4c458', 'b89ccc')[i % 4])


def far_supper(name='supper'):
    img = sky((0, '34387c'), (.25, '6c5ca4'), (.45, 'c484ac'), (.6, 'f8b48c'), (.72, 'ffdc98'), (1, 'ffe4a8')); stars(img, 60, 100, 4); glow(img, 360, 190, 200, 'ffd890', .28)
    for x, y, s in ((150, 96, .7), (330, 74, .42), (520, 96, .7)): puff(img, x, y, s, 'fcb8a4', '8c6ca8', .85)
    m = np.hypot(XX - 596, YY - 44) < 13; m &= np.hypot(XX - 590, YY - 41) > 12; img[m] = C('fff8dc')
    hills(img, ((196, 10, '7c6c9c', 'a884a8'), (208, 8, '5c5c88', '9c7898')), 31)
    walls = ('e8bc98', 'dca898', 'f0cca0', 'c8a4b0', 'e0c4a8'); roofs = ('5c4a80', '4c5c84', '6c4c74', '705c74')
    fronts = [(8, 62, 92), (74, 70, 74), (148, 56, 96), (208, 50, 70), (466, 54, 74), (522, 62, 98), (588, 66, 78), (656, 64, 94)]
    for i, (x, w, h) in enumerate(fronts):                                                                                              # the houses stand in a half circle and look at the table
        y1 = BASE_Y - 4; wall, rf = walls[i % 5], roofs[i % 4]; m = (XX > x) & (XX < x + w) & (YY > y1 - h) & (YY < y1); img[m] = (C(wall) * (.80 + .3 * clamp((YY - y1 + h) / h)[..., None]))[m]; g = h * .42; p = (y1 - h - YY)
        if i % 2: m = (np.abs(XX - x - w / 2) < (w / 2 + 5) * (1 - p / g)) & (p >= 0) & (p < g); img[m] = C(rf); e = m & (np.abs(XX - x - w / 2) > (w / 2 + 5) * (1 - p / g) - 2.4); img[e] = C('fcd8b0')
        else: m = (XX > x - 4 + p * .3) & (XX < x + w + 4 - p * .3) & (p >= 0) & (p < g * .8); img[m] = (C(rf) * (.92 + .12 * (np.floor(p / 4) % 2))[..., None])[m]; m = (np.abs(XX - x - w * .74) < 4) & (p > g * .3) & (p < g * 1.2); img[m] = C(rf) * .8
        for cx in np.arange(x + 13, x + w - 6, 18):
            for f in range(int(h // 34)):
                y = y1 - 24 - 34 * f; door = f == 0 and abs(cx - x - 13) < 1
                if door: m = (np.abs(XX - cx) < 7) & (YY > y1 - 28) & (YY < y1) | (np.hypot(XX - cx, YY - y1 + 28) < 7) & (YY < y1 - 27); img[m] = C(rf) * .9; m = (np.abs(XX - cx) < 1) & (np.abs(YY - y1 + 14) < 1); continue
                glow(img, cx, y, 13, 'ffb458', .16); m = (np.abs(XX - cx) < 6) & (np.abs(YY - y) < 8.4); img[m] = C('fcecd4'); m = (np.abs(XX - cx) < 4.6) & (np.abs(YY - y) < 7); img[m] = ramp(clamp((YY - y + 7) / 14), [(0, 'ffc860'), (1, 'fff0b0')])[m]; m &= (np.abs(XX - cx) < .7) | (np.abs(YY - y + 1) < .7); img[m] = C('c88c5c'); m = (np.abs(XX - cx) < 7) & (np.abs(YY - y - 10) < 2); img[m] = C('5c8c74')
    x = 360; m = (np.abs(XX - x) < 27) & (YY > 128) & (YY < BASE_Y - 4); img[m] = (C('f0c49c') * (.8 + .24 * clamp((YY - 128) / 90))[..., None])[m]; m = (np.abs(XX - x) < 31 - (128 - YY) * .92) & (YY <= 128) & (YY > 96); img[m] = C('4c4c84'); m = (np.abs(XX - x) < 1) & (YY > 84) & (YY < 98); img[m] = C('fcd890')       # the bell tower
    m = (np.abs(XX - x) < 8) & (YY > 138) & (YY < 160) | (np.hypot(XX - x, YY - 138) < 8); img[m] = C('3c3060'); m = (np.abs(XX - x) < 5.6 - (156 - YY) * .2) & (YY > 140) & (YY < 156); img[m] = C('fcc860'); m = np.hypot(XX - x, YY - 178) < 11; img[m] = C('fff4dc'); m = (np.hypot(XX - x, YY - 178) < 12) & (np.hypot(XX - x, YY - 178) > 10.4); img[m] = C('8c5c74')
    for a, l in ((np.radians(180), 5), (np.radians(0), 8)): p = (XX - x) * np.sin(a) - (YY - 178) * np.cos(a); q = (XX - x) * np.cos(a) + (YY - 178) * np.sin(a); m = (np.abs(q) < .8) & (p > 0) & (p < l); img[m] = C('3c2c4c')
    m = (np.abs(XX - x) < 10) & (YY > 200) & (YY < BASE_Y - 4); img[m] = C('5c4070')
    bunting(img, -10, 352, 78, 14, True, 17); bunting(img, 368, 730, 78, 14, True, 17, 2)
    if name == 'kitchen':                                                                                                               # the wall of the inn: a wide open window, and what comes out of it
        m = (XX > 96) & (XX < 624) & (YY > 62) & (YY < BASE_Y); n = noise(H, W, 40, 3, 9); img[m] = (C('e4b894') * (.82 + .3 * n)[..., None])[m]; m = (XX > 84 - (YY - 26) * .3) & (XX < 636 + (YY - 26) * .3) & (YY > 26) & (YY < 64); img[m] = (C('5c4a80') * (.88 + .16 * (np.floor((YY - 26) / 5) % 2))[..., None])[m]; m = (XX > 70) & (XX < 650) & (np.abs(YY - 65) < 2); img[m] = C('fcd8a8')
        m = (np.abs(XX - 560) < 13) & (YY > 6) & (YY < 44); img[m] = C('a87870'); m = (np.abs(XX - 560) < 16) & (np.abs(YY - 8) < 3); img[m] = C('6c4c64')
        for x in (99, 196, 524, 621): m = (np.abs(XX - x) < 4) & (YY > 67) & (YY < BASE_Y); img[m] = C('7c5058'); m = (np.abs(XX - x + 3) < .9) & (YY > 67) & (YY < BASE_Y); img[m] = C('b07c6c')
        for x0, x1, y in ((96, 624, 88), (96, 196, 150), (524, 624, 150)): m = (XX > x0) & (XX < x1) & (np.abs(YY - y) < 3.4); img[m] = C('7c5058')
        for x0, x1, s in ((103, 192, 1), (528, 617, -1)): t = (XX - x0) / (x1 - x0); t = t if s > 0 else 1 - t; m = (t > 0) & (t < 1) & (np.abs(YY - 154 - 72 * t) < 3.6); img[m] = C('7c5058')
        for x in (148, 572): glow(img, x, 120, 22, 'ffb458', .3); m = (np.abs(XX - x) < 17) & (np.abs(YY - 120) < 21); img[m] = C('fcecd4'); m = (np.abs(XX - x) < 14) & (np.abs(YY - 120) < 18); img[m] = C('ffd880'); m &= (np.abs(XX - x) < 1.2) | (np.abs(YY - 116) < 1.2); img[m] = C('c88c5c'); m = (np.abs(XX - x) < 19) & (np.abs(YY - 143) < 3.4); img[m] = np.where((np.floor(XX / 4) % 3 == 0)[..., None], C('f4d470'), C('5c8c64'))[m]
        r = np.random.default_rng(4)
        for i in range(46): bx, by = r.uniform(206, 514), r.uniform(192, 222); m = (np.abs(XX - bx) < 7) & (np.abs(YY - by) < 3); img[m] = img[m] * .9 + C('a87468') * .10
        m = (XX > 214) & (XX < 506) & (YY > 100) & (YY < 180); img[m] = C('6c4858'); m = (XX > 220) & (XX < 500) & (YY > 106) & (YY < 176); img[m] = ramp(clamp((YY - 106) / 70), [(0, 'e89c50'), (.6, 'ffd080'), (1, 'ffe8b0')])[m]
        m = (XX > 220) & (XX < 500) & (np.abs(YY - 122) < 1.6); img[m] = C('7c4c4c')
        for i, (cx, w, h) in enumerate(((244, 9, 12), (270, 7, 16), (296, 11, 10), (322, 6, 18), (398, 9, 13), (424, 12, 10), (450, 7, 17), (476, 9, 12))): m = (((XX - cx) / w) ** 2 + ((YY - 126 - h / 2) / (h * .5)) ** 2 < 1); img[m] = C(('9c5c48', '7c6470', 'b87848')[i % 3]); m = (np.abs(XX - cx) < .8) & (YY > 122) & (YY < 128); img[m] = C('5c3c44')
        for cx, w, h in ((262, 22, 20), (320, 15, 14), (416, 26, 24), (470, 14, 16)): m = (np.abs(XX - cx) < w) & (YY > 176 - h) & (YY < 176); img[m] = C('5c5474'); m = (np.abs(XX - cx) < w + 3) & (np.abs(YY - 176 + h) < 1.8); img[m] = C('9c8ca4'); m = (np.abs(XX - cx) < w * .6) & (YY > 176 - h - 6) & (YY < 176 - h - 1); img[m] = C('74688c')
        m = (XX > 206) & (XX < 514) & (np.abs(YY - 181) < 4.4); img[m] = C('fcd8a8'); m = (XX > 206) & (XX < 514) & (np.abs(YY - 187) < 2); img[m] = C('8c5c64')
        for i in range(3): cx = 280 + 78 * i; n = noise(H, W, 26, 3, 60 + i); a = np.exp(-(((XX - cx - 22 * np.sin(YY / 24 + i)) / (8 + (160 - YY).clip(0) * .22)) ** 2)) * clamp((172 - YY) / 40) * clamp((YY - 20) / 50); img = over(img, np.broadcast_to(C('fff4e4'), img.shape), clamp(a * (n + .1)) * .62)
        bunting(img, 150, 570, 74, 7, True, 15, 3)
    m = YY > BASE_Y - 5; img[m] = C('c49c94'); finish(img, name, .6, .16 if name == 'supper' else .24)


def dial(img, x, y, r, hour, minute, rim='6c4838', face='fff8e0'):
    d = np.hypot(XX - x, YY - y); m = d < r + 5; img[m] = C(rim); m = d < r + 3; img[m] = C('fcd070'); m = d < r; img[m] = C(face); an = np.arctan2(XX - x, y - YY)
    for i in range(12): a = i * np.pi / 6; p = (XX - x) * np.sin(a) - (YY - y) * np.cos(a); q = (XX - x) * np.cos(a) + (YY - y) * np.sin(a); m = (np.abs(q) < (1.6 if i % 3 == 0 else .8)) & (p > r * .78) & (p < r * .94); img[m] = C(rim)
    for a, l, w in ((np.pi / 6 * (hour + minute / 60), r * .54, 2.4), (np.pi / 30 * minute, r * .82, 1.6)): p = (XX - x) * np.sin(a) - (YY - y) * np.cos(a); q = (XX - x) * np.cos(a) + (YY - y) * np.sin(a); m = (np.abs(q) < w) & (p > -5) & (p < l); img[m] = C('34283c')
    m = d < 3; img[m] = C('fcd070')


def far_closing(name='closing', hour='closing'):
    img = sky((0, '5c5ca4'), (.3, 'b07cb4'), (.5, 'f49c84'), (.66, 'ffcc78'), (.76, 'fff0b0'), (1, 'ffe4a0')); m = np.hypot(XX - 86, YY - 176) < 22; glow(img, 86, 176, 120, 'fff0b0', .55); img[m] = C('fffce0')
    for x, y, s in ((170, 70, .80), (96, 112, .46), (556, 70, .80), (640, 112, .46)): puff(img, x, y, s, 'ffc4a0', 'a4749c')
    hills(img, ((200, 9, 'a4789c', 'dca098'), (212, 7, '846490', 'c48c8c')), 44)
    base = BASE_Y - 4; hall = lambda x0, x1, y0: (XX > x0) & (XX < x1) & (YY > y0) & (YY < base); n = noise(H, W, 40, 3, 12); warm = (1.06 - .24 * clamp((XX - 190) / 340))[..., None]
    m = hall(196, 524, 128); img[m] = (C('f4d498') * warm * (.93 + .14 * n)[..., None])[m]; m = hall(196, 524, 206); img[m] = (C('b48c84') * warm)[m]; m = hall(290, 430, 40); img[m] = (C('fce4b0') * warm * (.94 + .12 * n)[..., None])[m]; m = hall(290, 430, 206); img[m] = (C('c49c8c') * warm)[m]
    for x0, x1, y in ((190, 530, 126), (284, 436, 40), (190, 530, 204)): m = (XX > x0) & (XX < x1) & (np.abs(YY - y) < 3.4); img[m] = (C('fff4d4') * warm)[m]; m = (XX > x0) & (XX < x1) & (np.abs(YY - y - 4.4) < 1.4); img[m] = C('a87c74')
    p = 122 - YY; m = (p >= 0) & (p < 26) & (np.abs(XX - 360) < 172 - p * .7) & ~hall(290, 430, 40); img[m] = (C('6c7ca4') * (.9 + .12 * (np.floor(p / 4) % 2))[..., None] * warm)[m]                     # the roof, and above the middle of the house a shell instead of a gable
    d = np.hypot((XX - 360) / 1.32, YY - 38); m = (d < 50) & (YY < 37); a = np.arctan2(38 - YY, (XX - 360) / 1.32); s = (np.log(np.maximum(d, 2) / 50) * 1.5 - a / (2 * np.pi)) % 1; img[m] = ramp(.25 + .75 * np.sin(np.pi * s), [(0, '7c5c84'), (.45, 'c89cac'), (1, 'fff0d8')])[m]; m = (np.abs(d - 50) < 2) & (YY < 38); img[m] = C('fff4d4')
    dial(img, 360, 84, 27, *HOUR[hour]); glow(img, 360, 84, 44, 'ffe8a0', .10)
    for x in (224, 262, 458, 496):
        inside = ramp(clamp((YY - 140) / 60), [(0, 'ffc060'), (1, 'ffeca8')]); mail.arch(img, x, 12, 142, 196, 'fff4d4', inside); m = (np.abs(XX - x) < 15) & (YY > 134) & (YY < 146); st = np.floor((XX - x) / 5) % 2 == 0; img[m] = np.where(st[..., None], C('4c8c98'), C('fff4d4'))[m]
    m = (np.abs(XX - 360) < 30) & (YY > 150) & (YY < base); img[m] = C('fff4d4'); m = (np.abs(XX - 360) < 25) & (YY > 155) & (YY < base); img[m] = C('3c6c7c'); m = (np.abs(np.abs(XX - 360) - 12.5) < 9) & (YY > 160) & (YY < 190); img[m] = C('ffd888'); m = (np.abs(np.abs(XX - 360) - 12.5) < 9) & (YY > 196) & (YY < 218); img[m] = C('345c6c'); m = (np.abs(XX - 360) < 1.2) & (YY > 155) & (YY < base); img[m] = C('284858'); m = np.hypot(np.abs(XX - 360) - 4, YY - 193) < 1.8; img[m] = C('fcd070')
    m = (np.abs(XX - 360) < 44) & (np.abs(YY - 134) < 9); img[m] = C('4c8c98'); m = (np.abs(XX - 360) < 11 - .0 * YY) & (np.abs(YY - 134) < 6); img[m] = C('fff4d4'); m = (np.abs(YY - 129 - (6 - np.abs(XX - 360) * .55)) < .8) & (np.abs(XX - 360) < 11); img[m] = C('4c8c98'); [img.__setitem__((np.abs(np.abs(XX - 360) - 16 - 5 * i) < 1.6) & (np.abs(YY - 134) < 2.4 - .2 * i), C('fcd070')) for i in range(5)]    # the sign: an envelope between two wings
    for x in (180, 540): m = (np.abs(XX - x) < 1.6) & (YY > 150) & (YY < base); img[m] = C('4c4460'); glow(img, x, 146, 22, 'ffd078', .34); m = (np.abs(XX - x) < 6 - (YY - 138) * .12) & (YY > 138) & (YY < 153); img[m] = C('ffe8a4'); m = (np.abs(XX - x) < 8 - (138 - YY) * 1.1) & (YY <= 138) & (YY > 131); img[m] = C('4c4460')
    houses = [(-4, 58, 66), (62, 48, 52), (112, 54, 74), (560, 52, 70), (616, 46, 54), (666, 60, 72)]
    for i, (x, w, h) in enumerate(houses):
        y1 = base; m = (XX > x) & (XX < x + w) & (YY > y1 - h) & (YY < y1); img[m] = C(('d89c94', 'e8b49c', 'c88c9c')[i % 3]) * .92; p = y1 - h - YY; m = (np.abs(XX - x - w / 2) < (w / 2 + 4) * (1 - p / 24)) & (p >= 0) & (p < 24); img[m] = C(('6c5488', '5c5c8c', '7c5c84')[i % 3])
        for cx in np.arange(x + 12, x + w - 6, 16):
            for f in range(int(h // 28)): m = (np.abs(XX - cx) < 4) & (np.abs(YY - y1 + 20 + 28 * f) < 6); img[m] = C('ffdc90') if (i + f + int(cx)) % 3 else C('8c6c90')
    m = YY > base - 1; img[m] = C('dcac94')
    if name == 'closing_dusk':                                                                                                          # paper in the rain: the colours run down, and behind them is nothing but paper
        r = noise(3, W, 46, 2, 5)[1] + .10 * noise(3, W, 9, 1, 6)[1]; run = np.clip((r - .36) * 110, 0, None)
        for x in range(W): k = int(run[x] * .8); img[:, x] = np.concatenate([np.repeat(img[:1, x], k, 0), img[:H - k, x]]) if k else img[:, x]
        hole = clamp((noise(H, W, 70, 4, 21) + .32 * np.abs((XX - 360) / 360) + .10 * (1 - YY / H) - .60) * 9)[..., None]; img = img * (1 - hole) + C('f8f4e8') * (.96 + .05 * noise(H, W, 4, 2, 3))[..., None] * hole; edge = np.exp(-((hole - .5) / .22) ** 2); img = img * (1 - .30 * edge) + C('8c74a4') * .30 * edge
    finish(img, name, .45, .10)


# ---------------------------------------------------------------- what stands in the places

WALLS = (('plaster', 'tiles', 'shutter'), ('butter', 'teal', 'trim'), ('mint', 'walnut', 'mustard'), ('white', 'tiles', 'navy'), ('sugar', 'shutter', 'shawl'))


def pane(c, x, y, z, w, h, shut, on, box=True):
    c.hull((x, y, z), slab(w + 1.1, h + 1.1, .5), 'trim'); c.hull((x, y, z + .5), slab(w, h, .3), 'lamp' if on else 'glass'); c.hull((x, y, z + 1), slab(.4, h, .3), 'trim'); c.hull((x, y + h * .15, z + 1), slab(w, .4, .3), 'trim')
    for k in (-1, 1): c.hull((x + k * (w + 2.9), y, z + .5), slab(1.7, h + .6, .5), shut); [c.hull((x + k * (w + 2.9), y + j, z + 1.1), slab(1.3, .35, .2), shut) for j in np.arange(-h + 1, h, 1.7)]
    if box:
        c.hull((x, y - h - 2.2, z + 2), slab(w + 2, 1.3, 1.6), 'bake'); c.new()
        for i in range(9): c.blob((x - w - 1.4 + i * (2 * w + 2.8) / 8, y - h - .2 + .8 * (i % 2), z + 2.4), (1.4, 1.3, 1.3), 'green' if i % 2 else ('sun', 'white', 'shawl')[i % 3], new=False)


def home(seed, on=.0, high=30):
    """A house of the lane: a door with two steps, flowers at every window, and a cat that has not moved since."""
    def paint(c):
        wall, roof, shut = WALLS[seed % 5]; r = np.random.default_rng(seed); w, d = 25, 14; c.hull((0, high, 0), slab(w, high, d), wall); c.hull((0, 3, 0), slab(w + .7, 3, d + .7), 'stone')
        for x in (-w, w): [c.hull((x, y, d), slab(2.2 + .8 * (i % 2), 2.2, .9), 'stone') for i, y in enumerate(np.arange(9, 2 * high - 2, 5.2))]
        c.hull((0, 2 * high + .6, 0), slab(w + 2, 1.2, d + 2.4), 'trim'); T = 15; n = np.hypot(d + 3, T); c.hull((0, 2 * high + 1.6, 0), [((0, -1, 0), 0), ((1, 0, 0), w + 2.6), ((-1, 0, 0), w + 2.6), ((0, (d + 3) / n, T / n), (d + 3) * T / n), ((0, (d + 3) / n, -T / n), (d + 3) * T / n)], roof)
        for j in range(1, 7):                                                                                    # tiles, one by one
            t = j / 7; y, z = 2 * high + 1.6 + T * (1 - t), (d + 3) * t
            for i in np.arange(-w - 2, w + 2, .55): (int(i * 2 + 100 + 3 * (j % 2)) % 6) and c.mark((i, y + .3, z + .3), -1)
        c.hull((w * .5, 2 * high + 15, -2), slab(3, 7, 3), 'crate'); c.hull((w * .5, 2 * high + 22.4, -2), slab(3.8, 1, 3.8), 'stone'); [c.hull((w * .5 + x, 2 * high + 24.6, -2), drum(1.6, 1.1, 8), 'crust') for x in (-1.6, 1.6)]
        for f in range(2):
            for x in (-14, 2, 16) if f else (4, 17): pane(c, x, 17 + 26 * f, d + .4, 4 if f else 3.6, 6, shut, r.random() < on, f == 1 or x > 10)
        c.hull((-13, 11, d + .4), slab(6, 11.4, .8), 'trim'); c.hull((-13, 10.6, d + 1.2), slab(4.6, 10.4, .6), shut); c.hull((-13, 16, d + 1.9), slab(2.6, 3, .4), 'lamp' if on else 'glass'); [c.hull((-13 + x, 6, d + 1.9), slab(1.6, 3.4, .3), shut) for x in (-2.1, 2.1)]; c.blob((-9.6, 10, d + 2.4), .7, 'gold')
        for i in range(2): c.hull((-13, 1 + 1.8 * (1 - i), d + 3 + 2.4 * i), slab(7 + i, 1, 2), 'stone')
        for i in range(8): c.poly([(-20 + 1.8 * i, 26, d), (-18.2 + 1.8 * i, 26, d), (-18.2 + 1.8 * i, 22.4, d + 7), (-20 + 1.8 * i, 22.4, d + 7)], 'white' if i % 2 else shut, normal=(0, .8, .6), new=i == 0)
        if seed % 2: c.blob((4, 5.4, d + 5), (2.6, 3.4, 2.4), 'dust2'); c.blob((4, 9.4, d + 6), 2.1, 'dust2'); [c.tube([(4 + s * 1.2, 10.6, d + 6), (4 + s * 1.5, 12.4, d + 6)], [.8, .2], 'dust2') for s in (-1, 1)]; c.tube(bezier([(6, 3, d + 5), (10, 2, d + 6), (10, 5, d + 6)], 7), [.8], 'dust2')
        else: c.hull((23, 5, d + 5), drum(4, 3.4, 12, 4.4), 'crust'); c.new(); [c.blob((23 + 3.6 * np.cos(a), 11 + 2.4 * (i % 3), d + 5 + 3 * np.sin(a)), 2.8, 'green', new=False) for i, a in enumerate(np.arange(9) * .7)]; [c.blob((23 + 4.4 * np.cos(a), 12 + 2 * (i % 3), d + 5 + 4 * np.sin(a)), 1.2, 'sun') for i, a in enumerate(np.arange(7) * .9)]
    return 74, 2 * high + 34, 22, 7, paint, None


def plane(seed, tall=86):
    """A plane tree with its spotted bark. One bench board is nailed around it."""
    def paint(c):
        r = np.random.default_rng(seed); P = bezier([(0, 0, 0), (r.normal(0, 2), tall * .3, 0), (r.normal(0, 3), tall * .6, 0), (r.normal(0, 3), tall * .72, 0)], 9); c.tube(P, [5.4, 4.2, 3.6, 3], 'boards')
        for i in range(26): t = r.uniform(.05, .95); q = P[int(t * 8)] + (r.uniform(-3, 3), r.uniform(-4, 4), 0); c.blob(q + (0, 0, 2.6), (r.uniform(.9, 1.7), r.uniform(1.4, 2.8), 1.2), ('dust2', 'cream', 'olive')[i % 3])
        for a, l in ((.4, 20), (2.5, 22), (4.2, 14)): c.tube([P[-2], P[-2] + (l * np.cos(a), 16, l * .6 * np.sin(a))], [2.6, 1.2], 'boards')
        c.new()
        for i in range(64): a, h = r.uniform(0, 6.3), r.uniform(0, 1); R_ = 30 * np.sin(np.pi * (.16 + .74 * h)) ** .7; c.blob((R_ * np.cos(a) * r.uniform(.6, 1), tall * .66 + 42 * h, R_ * .7 * np.sin(a)), r.uniform(5, 8), 'leaf' if i % 4 else 'green', new=i % 9 == 0)
        for i in range(60): a, h = r.uniform(.2, 2.9), r.uniform(0, 1); R_ = 34 * np.sin(np.pi * (.16 + .74 * h)) ** .7; c.blob((R_ * np.cos(a), tall * .66 + 43 * h, R_ * .8 * np.sin(a)), (2.2, 1.5, 1.4), 'green' if i % 3 else 'leaf')
        for i in range(8): c.hull((9 * np.cos(i * .785), 9, 9 * np.sin(i * .785)), slab(3.8, .7, 2.2), 'bake', R=rot('y', 90 - i * 45)); i % 2 and c.tube([(9 * np.cos(i * .785), 0, 9 * np.sin(i * .785)), (9 * np.cos(i * .785), 9, 9 * np.sin(i * .785))], [.9], 'iron')
    return 84, int(tall * 1.36), 18, 6, paint, None


def bicycle(seed):
    """A small one with a basket. It leans against nothing, because it did that then, too."""
    def paint(c):
        T = rot('z', -7); g = lambda x, y, z=0.: T @ np.array([x, y, z], float)
        for x in (-10, 10): c.tube([g(x + 7 * np.cos(a), 7 + 7 * np.sin(a)) for a in np.linspace(0, 6.283, 25)], [.9], 'black'); [c.tube([g(x, 7), g(x + 6.4 * np.cos(a), 7 + 6.4 * np.sin(a))], [.25], 'iron') for a in np.arange(10) * .628]
        for a, b in (((-10, 7), (-4, 16)), ((-4, 16), (6, 17)), ((-3, 14), (0, 6)), ((0, 6), (6.6, 15)), ((-10, 7), (0, 6)), ((10, 7), (6, 20)), ((-4, 14), (-5, 19))): c.tube([g(*a), g(*b)], [.9], 'teal')
        c.hull(g(-5.4, 20), slab(3.2, .9, 1.6, .6), 'bake', R=T); c.tube([g(6, 20, -4), g(5, 21.4, 0), g(6, 20, 4)], [.7], 'iron'); c.hull(g(11, 18), slab(3.6, 2.8, 3.4, .5), 'wicker', R=T); [c.blob(g(9 + 2 * i, 21.4), 1.5, ('sun', 'white', 'green')[i]) for i in range(3)]; c.hull(g(0, 6), drum(.6, 2, 10), 'iron', R=rot('x', 90)); c.poly([g(-13, 19), g(-19, 21), g(-13, 15)], 'mustard', normal=(0, .3, 1))
    return 48, 30, 22, 9, paint, None


def pickets(seed):
    def paint(c):
        house.fence(4)[4](c); r = np.random.default_rng(seed)
        for i in range(5): x = -26 + 13 * i + r.uniform(-3, 3); h = 26 + 9 * (i % 2); c.tube([(x, 0, -4), (x + 1, h, -4)], [.9], 'green'); [c.blob((x + 1 + 5 * np.cos(a), h + 5 * np.sin(a), -3), (3, 1.9, 1), 'sun', new=j == 0) for j, a in enumerate(np.arange(10) * .628)]; c.blob((x + 1, h, -1.6), 3, 'bake'); c.poly([(x, h * .5, -3), (x + 6, h * .5 + 3, -2), (x + 2, h * .5 + 5, -3)], 'green', normal=(.2, .5, 1))
    return 74, 44, 16, 10, paint, None


def lantern(seed, on=True):
    def paint(c):
        c.hull((0, 2, 0), drum(2, 4.6, 12, 3.4), 'stone'); c.tube([(0, 3, 0), (0, 52, 0)], [1.6, 1.1], 'navy'); [c.hull((0, y, 0), drum(.8, 2.2, 10), 'navy') for y in (8, 30, 51)]; c.hull((0, 58, 0), drum(5, 3.4, 8, 5), 'lamp' if on else 'glass'); [c.tube([(3.4 * np.cos(a), 53, 3.4 * np.sin(a)), (5.1 * np.cos(a), 63, 5.1 * np.sin(a))], [.5], 'navy') for a in np.arange(6) * 1.047]; c.hull((0, 65, 0), drum(2, 6.2, 10, 1.4), 'navy'); c.blob((0, 68, 0), 1.2, 'gold')
        for s in (-1, 1): c.tube(bezier([(0, 40, 0), (s * 4, 38, 0), (s * 9, 41, 0), (s * 9, 38, 0)], 9), [.6], 'navy'); c.hull((s * 9, 35, 0), drum(2.4, 2.4, 10, 3.4), 'wicker'); c.new(); [c.blob((s * 9 + 2.6 * np.cos(a), 38 - (i % 2), 2.6 * np.sin(a)), 1.7, ('green', 'sun', 'white')[i % 3], new=False) for i, a in enumerate(np.arange(8) * .785)]
    return 34, 76, 16, 8, paint, None


def cabin(seed):
    """A bathing hut, painted to the top this time."""
    def paint(c):
        a, b = (('navy', 'white'), ('teal', 'white'), ('sun', 'white'))[seed % 3]; c.hull((0, 3, 0), slab(15, 1, 12), 'bake'); [c.tube([(x, 0, z), (x, 3, z)], [1.2], 'bake') for x in (-13, 13) for z in (-9, 9)]
        for i in range(9): c.hull((-12 + 3 * i, 21, 0), slab(1.45, 17, 10, .2), a if i % 2 else b)
        c.hull((0, 38, 0), [((0, -1, 0), 0), ((0, 0, 1), 12), ((0, 0, -1), 12), ((.6, .8, 0), 12.4), ((-.6, .8, 0), 12.4)], b); [c.poly([(s * 17.6, 36.4, 12.6), (s * 16.4, 38.6, 12.6), (0, 52, 12.6), (0, 54.6, 12.6)], a, normal=(0, .2, 1)) for s in (-1, 1)]; c.hull((0, 18, 10.4), slab(5.6, 13.4, .5), b); c.hull((0, 17.6, 11), slab(4.6, 12.6, .4), a); c.hull((0, 24, 11.6), [((np.cos(q), np.sin(q), 0), 2.4) for q in np.arange(12) * .5236] + [((0, 0, s), .4) for s in (-1, 1)], 'glass')
        c.blob((3.2, 17, 12), .7, 'gold'); ring(c, (0, 41, 12.4), (1, 0, 0), (0, 1, 0), 3.6, 1.1, 'white'); c.tube([(0, 54, 0), (0, 66, 0)], [.6], 'bake'); c.poly([(0, 66, 0), (8, 63.4, 1), (0, 60.6, 0)], a, normal=(0, .2, 1)); c.poly([(15.4, 30, -2), (15.4, 30, 7), (17, 14, 8), (17, 14, -3)], 'sun', normal=(1, .2, .4))
    return 52, 70, 24, 8, paint, None


def castle(seed):
    """One of his. The sea has not found it yet."""
    def paint(c):
        c.blob((0, 1, 0), (24, 6, 17), 'sand')
        for x, z, h, r in ((-12, 0, 17, 5.4), (12, 0, 17, 5.4), (0, -4, 25, 6.4)): c.hull((x, h / 2, z), drum(h / 2, r, 14, r * .84), 'sand'); [c.hull((x + r * .8 * np.cos(a), h + 1.4, z + r * .8 * np.sin(a)), slab(1.2, 1.6, 1.2), 'sand', R=rot('y', -np.degrees(a))) for a in np.arange(6) * 1.047]
        c.hull((0, 6, 4), slab(13, 6, 3), 'sand'); [c.hull((x, 13, 4), slab(1.6, 1.4, 3), 'sand') for x in (-9, -4.5, 0, 4.5, 9)]; c.hull((0, 4, 7), slab(3, 4, .6), 'walnut'); c.blob((0, 8, 7), (3, 2.6, .8), 'walnut', new=False)
        c.tube([(0, 26, -4), (0, 40, -4)], [.6], 'bake'); c.poly([(0, 40, -4), (9, 37, -3), (0, 34, -4)], 'mint', normal=(0, .2, 1)); [c.blob((x, 7 + y, 7.4), 1.3, 'white') for x, y in ((-8, 0), (8, 0), (-6, 3), (6, 3))]; c.hull((24, 4.6, 9), drum(4.6, 3.6, 14, 4.8), 'aqua'); c.tube([(20, 9, 9), (24, 15, 9), (28.6, 9, 9)], [.6], 'iron')
    return 66, 46, 18, 11, paint, None


def parasol(seed):
    def paint(c):
        a = ('sun', 'aqua', 'shawl')[seed % 3]; T = rot('z', 9); g = lambda x, y, z=0.: T @ np.array([x, y, z], float); c.blob((0, .6, 0), (7, 2.4, 6), 'sand'); c.tube([g(0, 0), g(0, 48)], [.9], 'white'); n = 12
        for i in range(n): p, q = i * 2 * np.pi / n, (i + 1) * 2 * np.pi / n; f = lambda t, r, y: g(r * np.cos(t), y, r * np.sin(t)); m = a if i % 2 else 'white'; c.poly([g(0, 50), f(p, 12, 47), f(q, 12, 47)], m, normal=T @ np.array([.5 * np.cos(p), .8, .5 * np.sin(p)])); c.poly([f(p, 12, 47), f(q, 12, 47), f(q, 22, 39), f(p, 22, 39)], m, normal=T @ np.array([.8 * np.cos(p), .6, .8 * np.sin(p)])); c.poly([f(p, 22, 39), f(q, 22, 39), f((p + q) / 2, 22.6, 35)], m, normal=T @ np.array([np.cos(p), .1, np.sin(p)]))
        c.blob(g(0, 51), 1.4, 'gold'); c.poly([(-22, .6, 6), (4, .6, 6), (6, .6, 18), (-20, .6, 18)], 'mint', normal=(0, 1, 0)); [c.poly([(-22 + 6 * i, .9, 6), (-19 + 6 * i, .9, 6), (-17 + 6 * i, .9, 18), (-20 + 6 * i, .9, 18)], 'white', normal=(0, 1, 0)) for i in range(4)]; c.blob((12, 4.4, 10), 4.4, 'sun'); ring(c, (12, 4.4, 10), (1, 0, 0), (0, .8, .6), 4.4, .5, 'white'); c.hull((-15, 3, 11), slab(3.4, 2.4, 2.4, .6), 'wicker')
    return 64, 58, 14, 10, paint, None


def dinghy(seed):
    """A boat on the sand, with all of its colours."""
    def paint(c):
        for s in (-1, 1):
            for j in range(4): c.tube([np.array([-32 + 64 * u, 4 + 4.4 * j + 9 * (2 * u - 1) ** 4, s * (5 + 2.6 * j) * np.sin(np.pi * np.clip(u * .92 + .04, 0, 1)) ** .6]) for u in np.linspace(0, 1, 17)], [2.4], ('navy', 'aqua', 'white', 'navy')[j], new=True)
        for x in (-14, 2, 16): c.hull((x, 17, 0), slab(2.4, .8, 11), 'bake')
        c.tube([(-20, 20, 14), (30, 26, 12)], [1], 'bake'); c.hull((33, 26.6, 12), slab(5, .6, 2.6), 'white', R=rot('z', 7)); c.tube([(2, 14, 0), (2, 62, 0)], [1.2, .8], 'bake'); c.poly([(3.4, 60, 0), (3.4, 24, 0), (25, 25, 3)], 'cream', normal=(.3, .2, 1)); c.poly([(.6, 56, 0), (.6, 26, 0), (-16, 27, 2)], 'sun', normal=(-.3, .2, 1)); [c.tube([(x, 0, 12), (x, 9, 9)], [1.2], 'bake') for x in (-18, 20)]
    return 84, 68, 24, 9, paint, None


def rocks(seed):
    def paint(c):
        r = np.random.default_rng(seed)
        for i in range(9): from raster import crag; x = -22 + 5.6 * i; c.hull((x, 3 + 5 * np.sin(i * .4), r.uniform(-4, 6)), crag(int(r.integers(99)), 7, r.uniform(5, 9), 7), 'stone')
        for i in range(12): c.blob((r.uniform(-24, 24), r.uniform(1, 8), 10), (1.4, 1.1, 1), ('white', 'aqua', 'sand')[i % 3])
        for i in range(7): x = r.uniform(-24, 24); c.tube(bezier([(x, 1, 11), (x + 2, 5, 13), (x + r.uniform(-5, 5), 9, 12)], 6), [1.2, .5], 'leaf')
    return 66, 30, 18, 10, paint, None


def supper(seed, cloth=False, seats=15, gone=()):
    """The round table with fifteen chairs, and one of them is free. Nobody has laid it yet: the cloth has gone for a walk."""
    def paint(c):
        A = [2 * np.pi * i / seats + .2 for i in range(seats)]
        for i, a in enumerate(A):
            if np.sin(a) < .15 and i not in gone: stool(c, (46 * np.cos(a), 0, 34 * np.sin(a)), 90 - np.degrees(a) + 180, i)
        for x, z in ((-18, 0), (18, 0), (0, 12), (0, -12)): c.tube([(x * .7, 15, z * .7), (x, 0, z)], [2.4, 2], 'bake')
        T = [((0, 1, 0), 1.3), ((0, -1, 0), 1.3)] + [((np.cos(a) / 40, 0, np.sin(a) / 29), 1.) for a in np.arange(40) * .15708]; T = [(np.array(n) / np.linalg.norm(n), d / np.linalg.norm(n)) if n[1] == 0 else (n, d) for n, d in T]; c.hull((0, 16, 0), T, 'bake')
        for z in np.arange(-24, 25, 6): w = 39 * np.sqrt(max(0, 1 - (z / 29) ** 2)); [c.mark((x, 17.5, z), -1) for x in np.arange(-w, w, .5)]
        r = np.random.default_rng(seed)
        for i, a in enumerate(A): x, z = 31 * np.cos(a), 21 * np.sin(a); c.hull((x, 17.8, z), drum(.4, 3.6, 14, 4), ('white', 'mint', 'butter')[i % 3]); c.hull((x, 18.3, z), drum(.2, 2.6, 12), 'cream'); i % 2 and (c.hull((x * .82 + 2, 19.6, z * .82), drum(2, 1.1, 10, 1.5), 'glass'))
        c.hull((0, 21, 0), drum(4, 8, 18, 9), 'copper'); c.hull((0, 25.4, 0), drum(.4, 8, 18), 'custard'); [c.tube([(s * 8.6, 23, 0), (s * 11.4, 24, 0), (s * 8.8, 25, 0)], [.9], 'copper') for s in (-1, 1)]; c.tube([(3, 25, 1), (8, 33, 2)], [.7], 'bake')
        for x, z in ((-17, 3), (17, -2)): c.tube([(x, 17, z), (x, 26, z)], [1.1], 'cream'); c.blob((x, 28, z), (.9, 1.9, .9), 'warm'); c.hull((x, 17.8, z), drum(.6, 2.8, 12), 'brass')
        c.hull((-9, 19.6, 13), slab(6.4, 2, 2.6, 1.2), 'crust', R=rot('y', 14)); [c.mark((-14 + 2.4 * i, 21.8, 13.4), -1.6, 3) for i in range(5)]
        for i, a in enumerate(A):
            if np.sin(a) >= .15 and i not in gone: stool(c, (47 * np.cos(a), 0, 35 * np.sin(a)), 90 - np.degrees(a) + 180, i)
    return 124, 48, 6, 20, paint, None


def stool(c, o, turn, i):
    """Every one brought a chair from home, so no two are alike."""
    T = rot('y', turn); m = ('bake', 'shutter', 'mustard', 'crust', 'boards', 'tiles')[i % 6]; g = lambda x, y, z=0.: np.array(o, float) + T @ np.array([x, y, z], float)
    for x in (-3.4, 3.4): c.tube([g(x, 0, 3.2), g(x, 9, 3)], [.9], m); c.tube([g(x, 0, -3.4), g(x, 9, -3), g(x, 21 + i % 3, -4.4)], [.9], m)
    c.hull(g(0, 9.4), slab(4.8, 1, 4.4, .6), m, R=T)
    if i % 3 == 0: [c.tube([g(-3.4, y, -4), g(3.4, y, -4)], [.9], m) for y in (13.6, 17, 20.6)]
    elif i % 3 == 1: c.hull(g(0, 17.4, -4), slab(4.2, 4, .8, 1.6), m, R=T)
    else: [c.tube([g(x, 10, -3.4), g(x, 21, -4.4)], [.6], m) for x in (-1.6, 0, 1.6)]; c.tube([g(-4, 22, -4.4), g(4, 22, -4.4)], [1.2], m)


def arbor(seed):
    """Roses over a gate, for whoever goes round through the garden."""
    def paint(c):
        r = np.random.default_rng(seed)
        for x in (-20, 20): [c.tube([(x, 0, z), (x, 52, z)], [1.3], 'trim') for z in (-5, 5)]; [c.tube([(x, y, -5), (x, y, 5)], [.7], 'trim') for y in range(8, 52, 9)]
        for z in (-5, 5): c.tube([(20 * np.cos(a), 52 + 15 * np.sin(a), z) for a in np.linspace(0, np.pi, 15)], [1.3], 'trim')
        c.new()
        for i in range(110):
            t = r.random(); x, y = (-20 if t < .3 else 20, r.uniform(8, 54)) if t < .6 else (lambda a: (20 * np.cos(a), 52 + 15 * np.sin(a)))(r.uniform(0, np.pi)); c.blob((x + r.normal(0, 2.4), y + r.normal(0, 2), r.uniform(-6, 7)), r.uniform(2.4, 4), 'green' if i % 3 else 'leaf', new=False)
        for i in range(46): t = r.random(); x, y = (-20 if t < .3 else 20, r.uniform(10, 54)) if t < .6 else (lambda a: (20 * np.cos(a), 52 + 15 * np.sin(a)))(r.uniform(0, np.pi)); q = np.array([x + r.normal(0, 2.6), y + r.normal(0, 2), 8.4]); c.blob(q, 1.9, 'candy' if i % 3 else 'white'); c.dot(q + (0, 0, 2), 1, 1, (200, 110, 150))
    return 62, 78, 22, 8, paint, None


def barrel(seed):
    """What a kitchen puts outside: a barrel, crates of vegetables, and a broom."""
    def paint(c):
        c.hull((-12, 7, 0), drum(7, 6.4, 16, 7.6), 'bake'); c.hull((-12, 20, 0), drum(6, 7.6, 16, 6.4), 'bake'); [c.hull((-12, y, 0), drum(.8, q, 16), 'iron') for y, q in ((4, 7.3), (14, 8), (23, 7.1))]; c.hull((-12, 26, 0), drum(.5, 5.8, 16), 'crust'); c.hull((-12, 29, 0), drum(2.6, 3.4, 12, 4.2), 'copper')
        for x, y, z, k in ((10, 5, 3, 0), (13, 16, 0, 1)):
            [c.hull((x, y - 3.4 + 3.4 * j, z + 6), slab(9.4, 1.3, .6), 'crust') for j in range(3)]; c.hull((x, y, z), slab(9.4, 4.6, 5.6), 'bake'); c.new()
            for i in range(10): c.blob((x - 7.6 + 3.8 * (i % 5), y + 5.6 + (i // 5), z - 2 + 4 * (i // 5)), 2.6, ('carrot', 'green')[k] if i % 3 else 'custard', new=False)
        c.tube([(27, 6, 2), (22, 48, -4)], [1], 'bake'); c.hull((27.4, 5, 2), drum(5, 4.4, 10, 2), 'mustard', R=rot('z', 7)); [c.tube([(-22 + 2 * i, 0, 9), (-22 + 2 * i, 3, 9)], [1.2], 'cream') for i in range(3)]
    return 66, 54, 20, 9, paint, None


def tub(seed):
    """A tub full of dishes with foam on it. Somebody will do them tomorrow."""
    def paint(c):
        r = np.random.default_rng(seed); [c.tube([(x, 0, z), (x * .8, 12, z * .7)], [1.2], 'bake') for x in (-12, 12) for z in (-6, 6)]; c.hull((0, 15, 0), drum(4.6, 14, 20, 16), 'tin'); c.new()
        for i in range(24): a = r.uniform(0, 6.3); q = 13 * np.sqrt(r.random()); c.blob((q * np.cos(a), 20 + r.uniform(0, 3), q * np.sin(a)), r.uniform(1.6, 3.4), 'white', new=False)
        for i in range(5): c.hull((-6 + 3 * i, 25, -2 + i), drum(.5, 4.6, 14, 5), ('mint', 'butter', 'white')[i % 3], R=rot('z', 74 - 6 * i))
        for i in range(6): c.hull((26, 2 + 1.7 * i, 3), drum(.7, 6.2 - .2 * (i % 2), 14, 6.8), ('white', 'mint', 'butter')[i % 3])
        c.poly([(-16, 18, 8), (-6, 19, 14), (-8, 6, 15), (-17, 6, 9)], 'butter', normal=(-.2, .2, 1)); [c.blob((r.uniform(-20, 20), 30 + 6 * r.random(), 4), r.uniform(.7, 1.4), 'ice') for _ in range(6)]
    return 72, 42, 18, 12, paint, None


def pillar(seed, waiting=True):
    """Not the letterbox that walks: this one stands. Its flap shows when it is emptied, and that is soon."""
    def paint(c):
        c.hull((0, 2, 0), drum(2, 10, 18), 'navy'); c.hull((0, 20, 0), drum(17, 8.6, 18), 'post'); c.hull((0, 38, 0), drum(1.6, 10, 18), 'post'); c.hull((0, 41.4, 0), drum(2, 9, 18, 3), 'post'); c.hull((0, 32, 8.4), slab(5.4, 1.1, .8), 'black'); c.hull((0, 34.6, 9), slab(6, .7, 1.4), 'brass'); c.hull((0, 20, 8.4), slab(4.6, 5.6, .6), 'cream'); [c.mark((x, 23.4 - 2.6 * j, 9.4), -2, 3) for j in range(4) for x in np.arange(-3.2, 3.4 - j % 2, .7)]; c.hull((0, 7, 8.6), slab(5, 4, .4), 'brass'); c.blob((3.4, 7, 9.4), .6, 'black'); c.hull((0, 28, 8.7), slab(2.2, 1.4, .3), 'cream')
        if waiting: mail.letters(c, (9, .6, 11), 2, seed, 3)
    return 34, 50, 18, 9, paint, None


low.SEA = {**low.SEA}
low.PLACES |= {
    'lane': ('fcf0d4', 'e8ecdc', '6c5474', 'd8c0c4', [(home, 24, .98, 1), (home, 690, .92, 5), (home, 128, .56, 2), (home, 600, .56, 4), (lantern, 208, .52, 1), (bicycle, 556, .52, 1), (pickets, 92, .76, 1), (lantern, 640, .84, 2), (home, 196, .34, 3), (home, 524, .34, 1), (pillar, 260, .36, 1)]),
    'shady': ('d8e8cc', 'cce0c8', '34505c', 'a0bcb0', [(plane, 34, 1.0, 1), (plane, 686, 1.0, 2), (plane, 140, .62, 3), (plane, 588, .62, 4), (house.bench, 214, .50, 1), (bicycle, 548, .50, 2), (plane, 212, .38, 5), (plane, 510, .38, 6), (pickets, 654, .74, 2), (pillar, 262, .34, 2)]),
    'noon': ('e4f8fc', 'd8f4f8', '446c94', 'b8d4e4', [(cabin, 30, .98, 0), (cabin, 690, .98, 1), (cabin, 106, .70, 1), (parasol, 608, .66, 0), (castle, 206, .42, 1), (dinghy, 520, .44, 1), (parasol, 146, .46, 1), (cabin, 652, .52, 2), (castle, 262, .28, 2)]),
    'wet': ('dcf4fc', 'd0f0f8', '3c6090', 'a8cce4', [(rocks, 40, 1.0, 1), (rocks, 690, .98, 2), (dinghy, 116, .66, 2), (rocks, 606, .56, 3), (castle, 206, .38, 3), (parasol, 536, .40, 1), (rocks, 158, .38, 5), (cabin, 652, .46, 0)]),
    'supper': ('f8d4b0', 'dcb0ac', '40305c', 'b88ca0', [(supper, 360, .62, 1), (lantern, 40, .98, 1), (lantern, 684, .98, 2), (arbor, 128, .66, 1), (house.bush, 596, .74, 1), (house.bench, 648, .60, 1), (lantern, 220, .42, 3), (lantern, 504, .42, 4), (house.bush, 72, .80, 2)]),
    'kitchen': ('f8d4b0', 'dcb0ac', '40305c', 'b88ca0', [(barrel, 44, .98, 1), (tub, 672, .94, 1), (barrel, 604, .56, 2), (arbor, 116, .64, 2), (lantern, 172, .48, 1), (lantern, 548, .46, 2), (house.linen, 640, .50, 6)]),
    'closing': ('fcdcb4', 'e8b8a4', '4c345c', 'c494a0', [(pillar, 552, .56, 1), (lantern, 34, .98, 1), (lantern, 690, .98, 2), (mail.cart, 120, .66, 2), (mail.sacks, 610, .74, 1), (house.bench, 158, .46, 1), (mail.sacks, 206, .38, 3), (bicycle, 656, .60, 1), (mail.cart, 48, .92, 5)]),
}


# ---------------------------------------------------------------- the ground, in front, and the light

def silver(g, img, x0, amp, k=.75, w=5.):
    """The trail he has left when he put it all up. It leads into the picture and shines more than anything beside it."""
    if TWICE and k > .42: img = silver(g, img, x0 + 30, -amp, .42, w)
    u, v = g['u'], g['v']; q = (u - x0 - amp * np.sin(v / 60)) / w; e = np.abs(q) < 1; glint = .5 + .5 * np.sin(v / 5 + 5 * g['fine']); s = clamp(1 - np.abs(q)) ** .5 * (.55 + .45 * glint) * k; return np.where(e[..., None], img * (1 - s[..., None]) + C('eef4ff') * s[..., None], img)


def cobbles(g, tones, size=9., deep=8.):
    t, a, b, *_ = g['tiles'](size, deep, .5); img = g['pick'](.26 + .36 * t + .16 * (g['fine'] - .5) + .24 * g['pool'], *tones); img[np.minimum(a, b) < .9] = C(tones[0]) * .78; return img


def floor_lane(g):
    """Pale paving, warm from the whole day, with a game of hopscotch that nobody has finished."""
    u, v, pick = g['u'], g['v'], g['pick']; img = cobbles(g, ('b48c78', 'd0a888', 'e4c49c', 'f4dcb0', 'fceccc'), 17, 15); side = np.abs(u) > 150; w = cobbles(g, ('9c8490', 'bca4a4', 'd8c4b8', 'ecdcc8', 'f8f0dc'), 24, 24); img[side] = w[side]; m = np.abs(np.abs(u) - 150) < 3.4; img[m] = C('fcf4dc'); m = (np.abs(u) < 146.6) & (np.abs(u) > 143); img[m] = C('a47c78')
    for i, two in enumerate((0, 1, 0, 1, 0, 0)):                                                                                       # chalk, straight away from us
        v0 = 116 + 26 * i
        for x in ((-13, 13) if two else (0,)): x += 40; q = np.maximum(np.abs(u - x) / 12.4, np.abs(v - v0 - 12) / 11.6); m = (np.abs(q - 1) < .14) & (g['fine'] > .26); img[m] = img[m] * .15 + C(('4c94b4', 'fffaf4', '9c6cb4')[i % 3]) * .85
    m = np.hypot(u - 42, (v - 154) * .8) < 3.4; img[m] = C('6c7c9c'); return silver(g, img, -18, 8, .5)


def floor_shady(g):
    """The same paving below the trees: islands of light on blue shade, and the first leaves."""
    u, v = g['u'], g['v']; img = cobbles(g, ('4c5c74', '64748c', '7c8c9c', '94a4a8', 'b0bcb4'), 17, 15); n = noise(g['h'] * 3, g['w'], 26, 3, 51)[::3]; m = clamp((n - .56) * 16)[..., None]; img = img * (1 - m) + (img * .4 + C('fcf0b8') * .62) * m
    r = np.random.default_rng(5)
    for i in range(130): x, y = r.uniform(-260, 260), 30 + 230 * r.random() ** 1.5; a = r.uniform(0, 3); q = ((u - x) * np.cos(a) + (v - y) * np.sin(a)) / 4.4, (-(u - x) * np.sin(a) + (v - y) * np.cos(a)) / 2.2; k = q[0] ** 2 + q[1] ** 2 < 1; img[k] = C(('d8b04c', '8cb054', 'b88c44')[i % 3])
    return silver(g, img, 0, 8, .45)


def floor_noon(g):
    """Sand that has never been walked on, although there are always footprints, always the same."""
    u, v, pick = g['u'], g['v'], g['pick']; img = pick(.42 + .34 * (g['fine'] - .5) + .22 * (g['mid_'] - .5) + .20 * g['pool'], 'dcb47c', 'ecc890', 'f8dca8', 'fcecc4', 'fff8e0')
    for i in range(8): c = 40 + 38 * i; m = (np.abs(v - c - 6 * np.sin(u / 24 + i)) < 1. * g['d'] ** .5) & (np.sin(u / 11 + 2 * i) > -.3); img[m] = img[m] * .86 + C('c49464') * .10
    for i in range(16): x = -170 + 23 * i; y = 196 + 9 * (i % 2); m = ((u - x) / 4) ** 2 + ((v - y) / 5) ** 2 < 1; img[m] = img[m] * .72 + C('b48458') * .2
    r = np.random.default_rng(3)
    for i in range(46): x, y = r.uniform(-240, 240), 30 + 220 * r.random() ** 1.5; m = np.hypot(u - x, (v - y) * .7) < 2; img[m] = C(('ffffff', 'f8c8b0', '9cdce0')[i % 3])
    return silver(g, img, -6, 9, .5)


def floor_wet(g):
    """Where the sea reaches: the sand is a mirror, and foam lies on it in lace."""
    u, v, pick = g['u'], g['v'], g['pick']; img = pick(.40 + .3 * (g['fine'] - .5) + .24 * g['pool'], 'a88c78', 'c4a488', 'd8bc9c', 'ecd4b0'); n = noise(g['h'] * 3, g['w'], 44, 4, 61)[::3]; edge = 128 + 26 * np.sin(u / 70) + 50 * (n - .5); sea = v > edge; t = clamp((v - edge) / 200); img[sea] = ramp(t, [(0, 'a4e8e4'), (.35, '4cc4e0'), (1, '1c84d8')])[sea]
    mirror = ~sea & (n > .42); img[mirror] = img[mirror] * .55 + C('a4dcf0') * .42
    for k, w in ((0, 5), (22, 2.4), (52, 2), (92, 2)): e = np.abs(v - edge - k - 5 * np.sin(u / 13 + k)) < w; hole = noise(g['h'] * 3, g['w'], 7, 2, 70 + k)[::3] > .40; img[e & hole] = C('ffffff')
    return silver(g, img, -6, 9, .45)


def floor_supper(g):
    """The square: rings of stones around the place where the table stands."""
    u, v, pick = g['u'], g['v'], g['pick']; q = np.hypot(u, (v - 238)); rr = np.floor(q / 11); an = np.arctan2(v - 238, u); a = an * np.maximum(rr, 1) * 1.05; t = np.random.default_rng(4).random((80, 400))[rr.astype(int) % 80, (np.floor(a).astype(int) + 200) % 400]; img = pick(.24 + .36 * t + .16 * (g['fine'] - .5) + .30 * g['pool'], '6c4c68', '906878', 'b48c84', 'd4ac90', 'f0cca0'); m = (np.minimum(a % 1, 1 - a % 1) * 10 < .9) | (np.minimum(q / 11 % 1, 1 - q / 11 % 1) * 11 < .8); img[m] = C('58405c')
    for x, y in ((-150, 150), (150, 150), (0, 238)): k = np.exp(-(((u - x) / 60) ** 2 + ((v - y) / 60) ** 2))[..., None]; img = img * (1 + .18 * k) + C('ffb860') * .13 * k
    return silver(g, img, -128, 9, .6)


def floor_kitchen(g):
    """Flagstones behind the kitchen: a gutter with dishwater, flour, and many ways of the same feet."""
    u, v, pick = g['u'], g['v'], g['pick']; img = cobbles(g, ('5c4868', '7c6078', 'a07c84', 'c49c90', 'e4bc98'), 30, 22); m = np.abs(v - 214) < 6; img[m] = pick(.4 + .5 * g['fine'], '3c4c74', '5c7c9c', '9cc4cc')[m]; m = np.abs(np.abs(v - 214) - 7) < 1.4; img[m] = C('4c3c58'); n = noise(g['h'] * 3, g['w'], 30, 4, 91)[::3]; m = clamp((n - .60) * 9)[..., None] * .5; img = img * (1 - m) + C('fff4e8') * m
    r = np.random.default_rng(9)
    for i in range(40): x, y = r.uniform(-230, 230), 40 + 200 * r.random() ** 1.4; q = np.hypot(u - x, (v - y) * .8) < r.uniform(1.2, 2.6); img[q] = C(('f4a848', '8cb868', 'fce4a8')[i % 3])
    k = np.exp(-((u / 130) ** 2 + ((v - 250) / 70) ** 2))[..., None]; return silver(g, img * (1 + .16 * k) + C('ffb860') * .16 * k, -120, 9, .55)


def floor_closing(g):
    """The square in front of the post office. All trails end here, and they are his."""
    u, v = g['u'], g['v']; img = cobbles(g, ('80586c', 'a87888', 'cc9c88', 'e8bc98', 'fcd8ac'), 13, 12); m = np.abs(u) < 26; w = cobbles(g, ('9c7480', 'c09890', 'dcb89c', 'f4d4a8', 'fce8c4'), 26, 15); img[m] = w[m]; m = np.abs(np.abs(u) - 27) < 1.4; img[m] = C('6c4c64')
    for x0, a, k in ((0, 7, .85), (-70, 26, .5), (78, -30, .5), (-150, 18, .4), (160, -20, .4)): img = silver(g, img, x0 * clamp((330 - v) / 250), a * .5, k, 5.6 if x0 == 0 else 4)
    return img


low.FLOORS |= dict(lane=floor_lane, shady=floor_shady, noon=floor_noon, wet=floor_wet, supper=floor_supper, kitchen=floor_kitchen, closing=floor_closing)


def front_noon(s, r, a, b):
    for x, rx, ry in ((6, 104, 44), (714, 110, 48), (116, 50, 18), (604, 56, 20)): s.heap(x, 206, rx, ry, [(0, a), (.6, b), (1, 'fff0c8')], int(x))


low.FRONTS |= dict(lane=house.front_garden, shady=house.front_garden, noon=front_noon, wet=front_noon, supper=house.front_garden, kitchen=mail.front_hall, closing=mail.front_hall)
low.NEAR |= dict(lane=('3c7c54', '94c868'), shady=('1c5048', '4c8c5c'), noon=('b08c6c', 'ecd0a0'), wet=('8c7c78', 'c8b49c'), supper=('382c54', '6c5880'), kitchen=('382440', '745068'), closing=('482c50', '8c5c6c'))
low.RAYS |= dict(lane=('fff0b0', 176, -20, 100, 8), shady=('f8ffc0', 70, -30, 40, 11), noon=('ffffe8', 90, -30, 30, 17), wet=('ffffe8', 90, -30, 30, 17), supper=('ffd490', 90, -20, 40, 13), kitchen=('ffe0a8', 90, 30, 40, 13), closing=('fff0b0', 20, 70, -40, 9))
ALL = dict(lane='b49c94', shady='4c6474', noon='c8a888', wet='5c98b8', supper='604870', kitchen='5c4468', closing='84607c')
FAR = dict(lane=far_lane, shady=lambda: far_lane('shady', .80), noon=far_noon, wet=lambda: far_noon('wet'), supper=far_supper, kitchen=lambda: far_supper('kitchen'), closing=lambda: (far_closing(), far_closing('closing_six', 'six'), far_closing('closing_dusk', 'six')))


def ground(place):
    """Every ground there is twice: <place>_ground with one trail, <place>_two_ground with two."""
    global TWICE; keep = low.PLACES[place]
    for TWICE, name in ((True, place + '_two'), (False, place)): low.PLACES[name] = (*keep[:2], ALL[place], *keep[3:]); low.FLOORS[name] = low.FLOORS[place]; low.ground(name)
    low.PLACES[place] = keep


if __name__ == '__main__':
    a = sys.argv[1:]
    for p in [x for x in a if x in ALL] or ALL:
        for t in [x for x in a if x not in ALL] or ['far', 'mid', 'ground', 'near', 'rays']: FAR[p]() if t == 'far' else ground(p) if t == 'ground' else getattr(low, t)(p)
