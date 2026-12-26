"""Paints the places of the Post Office, which lies inside the house of a snail: python3 art/scene_post.py [place] [layer]

hall     the sorting hall: pigeonholes along every turn of the shell, and rails across the floor
slide    the same hall from the slide: steeper, bluer, and the floor is polished
wait     the waiting room: warm, round and a little tired. Four guests from earlier sit far back
queue    the waiting room from inside the queue: ropes, suitcases, and backs"""
import sys
import numpy as np
import scene_house as house, scene_low as low
from clock import drum
from guffaw import ring
from picnic import R
from raster import Canvas, bezier, hexc, lerp, rot, slab
from scene import C, W, blur, clamp, noise, over, ramp, save
from scene_low import H, XX, YY, finish, glow

low.SEA = low.SEA | {'kraft': (R('5c3c24', '946440', 'c4925c', 'e4bc84', 'fce4b4'), .08, .06), 'kraft2': (R('4c3020', '7c5234', 'a87c4c', 'cca470', 'ecd0a0'), .08, .06), 'sack': (R('6c5840', '9c8460', 'ccb488', 'ecdcb4', 'fff8e0'), .05, .07), 'post': (R('5c3414', 'a86c1c', 'e8ac30', 'ffd860', 'fff4b4'), .4, .05), 'iron': (R('1c1c30', '383c54', '606880', '98a4b4', 'dce4ec'), .7, .04), 'olive': (R('343c30', '58644c', '88946c', 'b8c094', 'e4e8c4'), .15, .06), 'rope': (R('3c2c54', '644c80', '9474ac', 'c0a4d0', 'e8d8f0'), .2, .06), 'navy': (R('10183c', '1c2c5c', '304c88', '5078b4', '98bce0'), .2, .05)}
low.SCRIPT = 'scene_post.py'
BASE_Y = 228


def shell(cx, cy, turns, squash, wood, dark, lite, hole, pearl, deep, seed=1, cell=17.):
    """The inside of the shell. Its one wall winds around (cx, cy) like the way down a drain: a shelf of pigeonholes, a rim, and a
    strip of slide, again and again. cell: how wide a pigeonhole is on the outermost turn."""
    x, y = XX - cx, (YY - cy) * squash; rho = np.hypot(x, y) + 1e-3; th = np.arctan2(y, x) / (2 * np.pi); s = np.log(rho / 14) * turns + th; ring_ = np.floor(s); f = s - ring_; n = noise(H, W, 60, 4, seed)[..., None]; fine = noise(H, W, 5, 2, seed + 1)[..., None]
    k = clamp(rho / 330)[..., None]; img = (C(wood) * (.78 + .34 * k) * (.92 + .16 * n)) * 1.
    size = np.exp(1 / turns) - 1; N = np.round(2 * np.pi * 14 * np.exp(ring_ / turns) / np.maximum(cell * np.exp(ring_ / turns) * 14 / 330, 6)); a = (th + .5) * N; u, i = a % 1, np.floor(a)
    shelf = (f > .10) & (f < .74); rows = 3; q = (f - .10) / .64 * rows; v, j = q % 1, np.floor(q); r = np.random.default_rng(seed); T = r.random((64, 97)); t = T[(ring_ * 3 + j).astype(int) % 64, i.astype(int) % 97]; t2 = T[(ring_ * 5 + j + 9).astype(int) % 64, (i * 3).astype(int) % 97]
    box = shelf & (u > .10) & (u < .90) & (v > .10) & (v < .90); img[box] = (C(hole) * (.7 + .5 * (1 - v)[..., None]))[box]                     # f grows outwards, so down is out below the middle and in above it
    full = box & (t > .28); up = np.where(y > 0, v, 1 - v); col = np.array([C(c) for c in ('f4ead4', 'e8d4a8', 'c8b08c', 'b8d0d8', 'd8c4dc', 'ecc878')])[(t2 * 6).astype(int)]; m = full & (up > .28 + .5 * t2) & (np.abs(u - .5) < .24 + .13 * t); img[m] = (col * (.62 + .34 * k) * (.86 + .2 * (np.floor(u * 9) % 2)[..., None]))[m]
    lip = shelf & ((v < .06) | (u < .06)); img[lip] = (C(lite) * (.6 + .36 * k))[lip]
    slide = f >= .80; g = (f - .80) / .20; img[slide] = (C(deep) + (C(pearl) - C(deep)) * (.25 + .75 * np.sin(np.pi * clamp(g)) ** 1.3)[..., None])[slide]; shine_ = slide & (np.abs(g - .42) < .07); img[shine_] = (C(pearl) * 1.08)[None]
    for a0, b0, c in ((.0, .03, dark), (.03, .08, lite), (.08, .10, dark), (.74, .76, dark), (.76, .79, lite), (.79, .80, dark)): m = (f >= a0) & (f < b0); img[m] = (C(c) * (.7 + .34 * k))[m]
    rib = np.abs(((th * 9 + .1 * ring_) % 1) - .5) < .012; img[rib & ~slide] *= .72                                       # the growth lines of the shell go through everything
    m = rho < 16; img[m] = C('fff4d4'); return img * (.95 + .1 * fine)


def rest(img):
    """So many pigeonholes are too much behind a fight: down there they lose most of their contrast."""
    k = (.58 * clamp((YY - 60) / 90) * (YY < BASE_Y - 16))[..., None]; img[:] = img * (1 - k) + blur(img, 16) * .92 * k


def ladder(img, x, y0, y1, lean, col, lite):
    for d in (-7, 7): c = x + d + lean * (YY - y1) / 60; m = (np.abs(XX - c) < 1.6) & (YY > y0) & (YY < y1); img[m] = C(col); m = (np.abs(XX - c + .9) < .6) & (YY > y0) & (YY < y1); img[m] = C(lite)
    c = x + lean * (YY - y1) / 60; m = (np.abs(XX - c) < 7) & (YY > y0) & (YY < y1) & ((YY - y0) % 11 < 2); img[m] = C(lite)


def far_hall():
    img = shell(396, 64, .92, 1.25, 'a47850', '54342c', 'dcb07c', '3c2834', 'f4e4d8', 'b490a4', 3); glow(img, 396, 64, 80, 'ffe8b0', .42); ladder(img, 128, 88, BASE_Y, 9, '54342c', 'c89868'); ladder(img, 622, 60, BASE_Y, -12, '54342c', 'c89868')
    m = YY > BASE_Y - 16; img[m] = C('6c4838'); m = np.abs(YY - BASE_Y + 15) < 1.4; img[m] = C('dcb07c'); m = YY >= BASE_Y; img[m] = C('5c4048'); rest(img); finish(img, 'hall', .8, .30)


def far_slide():
    img = shell(200, 40, .70, 1.1, '7c6c88', '3c3050', 'b8a4bc', '2c2440', 'e4e8f4', '7c88b0', 8, 22.); glow(img, 200, 40, 110, 'e0ecff', .36)
    r = np.random.default_rng(4)
    for i in range(11):                                                                                          # what is under way: letters in single file
        t = i / 11; x, y = 214 + 40 * i, 60 + 9 * i + 10 * np.sin(i * 1.1); a = np.radians(r.uniform(-40, 40)); u, v = (XX - x) * np.cos(a) + (YY - y) * np.sin(a), -(XX - x) * np.sin(a) + (YY - y) * np.cos(a); w = 4 + 5 * t; m = (np.abs(u) < w) & (np.abs(v) < w * .66); img[m] = C('f0e8dc'); m &= np.abs(np.abs(u) * .6 - v - w * .2) < .8; img[m] = C('a08c98')
    m = YY >= BASE_Y - 4; img[m] = C('54486c'); rest(img); finish(img, 'slide', .8, .30)


def arch(img, x, w, y0, y1, frame, inside):
    """A window with a round top. inside: a picture, or a color."""
    d = np.where(YY < y0 + w, np.hypot(XX - x, YY - y0 - w), np.abs(XX - x)); on = YY < y1; m = (d < w + 7) & on & (YY > y0 - 9); img[m] = C(frame) * .7; m = (d < w + 5) & on & (YY > y0 - 9); img[m] = C(frame); m = (d < w) & (YY < y1 - 5); img[m] = inside[m] if np.ndim(inside) == 3 else C(inside)
    bar = m & ((np.abs(XX - x) < 1.6) | (np.abs(YY - y0 - w) < 1.6) | (np.abs(d - w * .45) < 1.) & (YY < y0 + w)); img[bar] = C(frame) * .92; m = (np.abs(XX - x) < w + 11) & (np.abs(YY - y1) < 4); img[m] = C(frame); m = (np.abs(XX - x) < w + 11) & (np.abs(YY - y1 - 4) < 1.4); img[m] = C(frame) * .6


def person(name, an='idle', i=1, flip=False, **kw):
    """Somebody who only waits: a figure of the game, cut off at the seat of the bench."""
    m = __import__(name); p = m.frames()[an][i] | kw; im = m.draw(p)[0]; return (im[:, ::-1] if flip else im).astype(float) / 255, (im.shape[1] - m.OX if flip else m.OX), m.H - m.OY


def sit(img, who, x, foot, k, col, haze):
    im, ox, oy = who; h, w = int(im.shape[0] * k), int(im.shape[1] * k); Y, X = (np.arange(h) / k).astype(int), (np.arange(w) / k).astype(int); q = im[Y][:, X]; x0, y0 = int(x - ox * k), int(foot - oy * k)
    for j in range(max(0, -y0), min(h, H - y0)): a, b = max(0, -x0), min(w, W - x0); al = (q[j, a:b, 3:] > .5) * 1.; row = q[j, a:b, :3] * (1 - haze) + C(col) * haze; img[y0 + j, x0 + a:x0 + b] = img[y0 + j, x0 + a:x0 + b] * (1 - al) + row * al


def bench_far(img, x0, x1, y, wood, dark, lite):
    m = (XX > x0) & (XX < x1) & (YY > y - 34) & (YY < y - 8) & ((YY - y + 34) % 9 < 6.5); img[m] = C(wood); m &= ((YY - y + 34) % 9 < 1.4); img[m] = C(lite)
    for x in np.arange(x0 + 4, x1, (x1 - x0 - 8) / 4 - .01): m = (np.abs(XX - x) < 2.4) & (YY > y - 38) & (YY < y + 20); img[m] = C(dark)


def seat(img, x0, x1, y, wood, dark, lite):
    m = (XX > x0) & (XX < x1) & (np.abs(YY - y) < 4); img[m] = C(wood); m = (XX > x0) & (XX < x1) & (np.abs(YY - y + 3) < 1.2); img[m] = C(lite); m = (XX > x0) & (XX < x1) & (YY > y + 4) & (YY < y + 9); img[m] = img[m] * .55
    for x in np.linspace(x0 + 6, x1 - 6, 5): m = (np.abs(XX - x) < 2.2) & (YY > y + 4) & (YY < BASE_Y); img[m] = C(dark)


DIGITS = dict(zip('0123456789', ('111101101101111', '010110010010111', '111001111100111', '111001011001111', '101101111001001', '111100111001111', '111100111101111', '111001010010010', '111101111101111', '111101111001111')))


def number(img, x, y, word, s=5., on='ffd870', off='4c3440'):
    """The sign that says whose turn it is. It has flaps that fall over, and one of them hangs."""
    w = len(word) * 5 * s; m = (np.abs(XX - x) < w / 2 + 8) & (np.abs(YY - y) < 4.6 * s); img[m] = C('8c5c4c'); m = (np.abs(XX - x) < w / 2 + 5) & (np.abs(YY - y) < 4 * s); img[m] = C('2c2034')
    for i, d in enumerate(word):
        cx = x - w / 2 + (i + .5) * 5 * s; m = (np.abs(XX - cx) < 2.2 * s) & (np.abs(YY - y) < 3.4 * s); img[m] = C(off); u, v = np.floor((XX - cx) / s + 1.5).astype(int), np.floor((YY - y) / s + 2.5).astype(int); ok = (u >= 0) & (u < 3) & (v >= 0) & (v < 5); g = np.array([int(q) for q in DIGITS[d]]).reshape(5, 3); m = ok & (g[v.clip(0, 4), u.clip(0, 2)] > 0); img[m] = C(on); m = (np.abs(XX - cx) < 2.2 * s) & (np.abs(YY - y) < .7); img[m] = C('1c1428')
    for d in (-1, 1): m = (np.abs(XX - x - d * w * .3) < 1.2) & (YY < y - 4 * s); img[m] = C('6c4440')


def room(img, wall, deep, lite, wood, dark, wlite):
    """A wall that is round like everything here: broad ribs bend together at the top."""
    n = noise(H, W, 50, 3, 5)[..., None]; bend = 1 + .62 * (YY / BASE_Y) ** 1.3; q = ((XX - 360) / bend / 58) % 1; img[:] = (C(wall) * (.86 + .26 * np.sin(np.pi * q)[..., None]) * (.93 + .14 * n)); m = (q < .035) | (q > .965); img[m] = C(deep); m = (q > .035) & (q < .07); img[m] = C(lite)
    for i in range(3): e = 26 + 9 * i - 16 * np.cos((XX - 360) / 230); m = np.abs(YY - e) < (1.6 if i == 1 else 1); img[m] = C(deep) if i != 1 else C(lite)
    house.panels(img, (YY >= 178) & (YY < BASE_Y), 178, BASE_Y, wood, dark, wlite, 52); m = YY >= BASE_Y; img[m] = C('6c4c50')


def far_wait(guests=True):
    img = np.zeros((H, W, 3)); room(img, 'dcac80', 'a87460', 'f4d0a0', '94604c', '5c3840', 'c8946c'); out = ramp(YY / 170, [(0, '7c84b8'), (.5, 'e8b8a8'), (.85, 'ffe4b0'), (1, 'd8a894')])
    for x in (86, 634): arch(img, x, 34, 52, 158, 'f0dcc0', out); glow(img, x, 110, 74, 'ffd8a0', .16)
    number(img, 365, 66, '397', 4.2); bench_far(img, 246, 652, 204, 'a8785c', '5c3840', 'd8a880')
    for who, x, k in ((person('quarryking'), 288, .80), (person('scrapcat', flip=True), 350, .78), (person('beige'), 412, .80), (person('magpie', flip=True), 594, .84)) if guests else (): sit(img, who, x, 219, k, 'dcac84', .40)
    seat(img, 242, 656, 210, 'b88464', '5c3840', 'e8bc90'); glow(img, 360, 150, 170, 'ffe0a8', .13); finish(img, 'wait' if guests else 'lone', .8, .20)


def far_queue():
    img = np.zeros((H, W, 3)); room(img, 'c89c84', '8c6464', 'e4c0a0', '805458', '4c3040', 'b08070'); number(img, 322, 66, '398', 4.2); r = np.random.default_rng(6)
    m = (np.abs(XX - 200) < 78) & (YY > 74) & (YY < 226); img[m] = C('6c4444'); m = (np.abs(XX - 200) < 70) & (YY > 96) & (YY < 170); img[m] = C('ffe4b0'); m &= (np.abs((XX - 200) % 24 - 12) < 1.4); img[m] = C('8c5c4c'); m = (np.abs(XX - 200) < 84) & (np.abs(YY - 172) < 5); img[m] = C('dcac84'); m = (np.abs(XX - 200) < 60) & (np.abs(YY - 84) < 8); img[m] = C('f4d8a8'); glow(img, 200, 134, 70, 'ffe0a0', .3)      # a counter, and nobody at it
    who = [('quarryking', 1), ('ticketman', 0), ('paperstack', 1), ('understudy', 0), ('magpie', 1), ('letterbox', 0), ('beige', 1), ('scrapcat', 1)]
    for row, (foot, k, haze) in enumerate(((224, .74, .52),)):
        for i in range(7): x = 300 + 66 * i; name, fl = who[(i * 3 + row * 5) % 8]; x < 730 and sit(img, person(name, 'idle', i % 4, bool(fl)), x + r.uniform(-6, 6), foot, k, 'b88c80', haze)
    finish(img, 'queue', .9, .30)


# ---------------------------------------------------------------- what stands in the rooms

def letters(c, o, n, seed, wide=6.):
    g = np.random.default_rng(seed)
    for i in range(n): c.hull(np.array(o, float) + (g.uniform(-wide, wide), g.uniform(0, 4), g.uniform(-wide * .7, wide * .7)), slab(4.6, 3., .4), ('cream', 'white', 'kraft', 'mint')[i % 4], R=rot('y', g.uniform(-50, 50)) @ rot('z', g.uniform(-40, 40)) @ rot('x', g.uniform(-50, 10)))


def sacks(seed):
    """Two sacks of letters. One is open, and somebody has slept in it."""
    def paint(c):
        for x, z, r in ((-10, 0, 11), (11, 3, 9)): c.blob((x, r, z), (r, r * 1.06, r), 'sack'); c.tube([(x, 2 * r - 1, z), (x + .6, 2 * r + 4, z)], [3.4, 5.4], 'sack', new=False); c.tube([(x + 3.6 * np.cos(a), 2 * r, z + 3.6 * np.sin(a)) for a in np.linspace(0, 6.3, 13)], [.8], 'navy')
        letters(c, (-10, 27, 0), 7, seed, 5); letters(c, (6, 1, 12), 4, seed + 1, 9)
    return 60, 40, 16, 10, paint, None


def cart(seed):
    """A trolley with parcels, which wants to go left as all of them do."""
    def paint(c):
        g = np.random.default_rng(seed)
        for x in (-16, 16): [c.hull((x, 4, z), [((0, 0, s), 1) for s in (-1, 1)] + [((np.cos(q), np.sin(q), 0), 4) for q in np.arange(12) * .5236], 'iron') for z in (-9, 9)]
        c.hull((0, 9, 0), slab(22, 1.4, 12, .5), 'bake'); c.tube([(21, 10, -9), (27, 34, -9), (27, 34, 9), (21, 10, 9)], [1.2], 'iron')
        for x, y, z, a, b, d, m in ((-10, 17, 0, 9, 6.6, 9, 'kraft'), (9, 15.4, 1, 8.6, 5, 8, 'kraft2'), (-6, 28, -1, 7, 4.6, 7, 'kraft2'), (8, 24.6, 0, 6, 4, 6, 'kraft'), (-6, 36, 0, 4.4, 3.2, 4.6, 'mint')): T = rot('y', g.uniform(-14, 14)); o = np.array([x, y, z], float); c.hull(o, slab(a, b, d, .7), m, R=T); c.tube([o + T @ np.array(q) for q in ((0, -b, d + .3), (0, b + .3, d + .3), (0, b + .3, -d))], [.7], 'cream'); c.tube([o + T @ np.array(q) for q in ((-a, b + .3, 0), (a + .3, b + .3, 0), (a + .3, -b, 0))], [.7], 'cream')
    return 66, 46, 24, 10, paint, None


def scale(seed):
    """A scale for letters. It has been wrong for so long that everybody counts it in."""
    def paint(c):
        c.hull((0, 10, 0), slab(9, 10, 7, 1.4), 'post'); c.hull((0, 12, 7.4), [((np.cos(a), np.sin(a), 0), 6) for a in np.arange(16) * .3927] + [((0, 0, s), .6) for s in (-1, 1)], 'cream'); c.tube([(0, 12, 8.4), (3.2, 15.4, 8.4)], [.6], 'black'); c.tube([(0, 20, 0), (0, 25, 0)], [1.4], 'iron'); c.hull((0, 26, 0), drum(.8, 11, 18), 'iron'); c.hull((1, 30, 0), slab(6, 3.4, 5, .6), 'kraft', R=rot('y', 20)); c.tube([(1, 33.6, -5), (1, 33.6, 5)], [.6], 'cream')
    return 34, 40, 18, 11, paint, None


def signal(seed):
    """A small signal for a small railway. Its arm is up."""
    def paint(c): c.hull((0, 1.6, 0), drum(1.6, 5, 10, 4), 'iron'); c.tube([(0, 2, 0), (0, 52, 0)], [1.5, 1.2], 'iron'); c.hull((8, 50, 1), slab(10, 2.4, .6, .2), 'post', R=rot('z', 24)); c.hull((14, 53, 1.8), slab(1.6, 2.4, .5), 'black', R=rot('z', 24)); c.blob((-3, 46, 1), 3, 'warm'); c.blob((0, 54, 0), 2, 'post')
    return 40, 62, 14, 8, paint, None


def pile(seed):
    """Parcels that have come down the slide faster than anybody could catch them."""
    def paint(c):
        g = np.random.default_rng(seed)
        for x, y, z, a, b, d, m in ((-14, 7, 0, 11, 7, 10, 'kraft'), (10, 6, 3, 10, 6, 9, 'kraft2'), (-4, 19, -1, 9, 5.4, 8, 'kraft2'), (13, 16, 0, 6, 4.4, 6, 'mint'), (-6, 29, 0, 6.4, 4.4, 6, 'kraft'), (24, 4, 9, 5, 4, 5, 'kraft')): T = rot('y', g.uniform(-30, 30)) @ rot('z', g.uniform(-9, 9)); o = np.array([x, y, z], float); c.hull(o, slab(a, b, d, .7), m, R=T); c.tube([o + T @ np.array(q) for q in ((0, -b, d + .3), (0, b + .3, d + .3), (0, b + .3, -d))], [.7], 'cream')
        letters(c, (0, 1, 13), 5, seed, 16)
    return 72, 42, 20, 11, paint, None


def tube(seed):
    """A tube through which letters are blown. One can hear them long before."""
    def paint(c): c.tube(bezier([(0, 0, 0), (0, 40, 0), (-3, 62, 0), (-26, 66, 0)], 15), [5], 'iron'); [c.hull((0, y, 0), drum(1.4, 6.4, 14), 'post') for y in (4, 24, 44)]; c.hull((0, 14, 5.4), slab(3, 4, .8, .4), 'glass'); c.hull((0, 14, 6.2), slab(1.8, 2.6, .5), 'cream', R=rot('z', 16)); letters(c, (3, 1, 9), 3, seed, 7)
    return 66, 76, 14, 8, paint, None


def bench(seed):
    """A bench that so many have sat on that it has dents."""
    def paint(c):
        for x in (-34, 0, 34): c.tube([(x, 0, 7), (x, 11, 6)], [1.4], 'iron'); c.tube([(x, 0, -6), (x, 13, -6), (x, 32, -10)], [1.4], 'iron'); c.tube([(x, 12, -5), (x, 19, 5), (x, 12, 7)], [1.2], 'iron')
        for z in (-3.6, 1.2, 6): c.tube([(x, 12.6 - .9 * abs(np.sin(x / 11)), z) for x in np.linspace(-40, 40, 21)], [2.], 'olive')
        for y in (20, 25.4, 30.6): c.tube([(-40, y, -8.4 - .1 * y), (40, y, -8.4 - .1 * y)], [2.], 'olive')
        c.hull((-20, 17.6, 1), slab(8, 4.4, 4, .8), 'kraft2'); c.tube([(-23, 22, 1), (-22, 24.4, 1), (-18, 24.4, 1), (-17, 22, 1)], [.7], 'black'); c.hull((18, 15.4, 2), drum(1.2, 6, 14), 'navy'); c.hull((18, 18, 2), drum(1.8, 4, 14, 3.6), 'navy')
    return 92, 42, 16, 11, paint, None


def machine(seed):
    """Whoever pulls here gets a number, and so a place in the world."""
    def paint(c):
        c.hull((0, 2, 0), drum(2, 8, 14, 7), 'iron'); c.tube([(0, 3, 0), (0, 26, 0)], [2.4], 'iron'); c.hull((0, 36, 0), slab(9, 11, 6, 2), 'post'); c.hull((0, 40, 6.6), slab(5.4, 4, .5), 'cream'); [c.tube([(-3 + 3 * i, 42, 7.6), (-3 + 3 * i, 38, 7.6)], [.7], 'black') for i in range(3)]
        c.hull((0, 31.4, 6.4), slab(5, 1.2, .6), 'black'); c.tube(bezier([(0, 31, 7), (0, 27, 11), (2, 20, 9), (0, 12, 11)], 9), [.4], 'white', flat=None); [c.hull((q[0], q[1], q[2]), slab(2.6, 2., .3), 'cream', R=rot('x', 24)) for q in bezier([(0, 31, 7), (0, 27, 11), (2, 20, 9), (0, 12, 11)], 7)[1:]]; c.blob((0, 48.6, 0), 2.2, 'warm')
    return 30, 56, 20, 10, paint, None


def stove(seed):
    """A round stove, and around it a rail for wet socks."""
    def paint(c):
        for a in (.6, 2.6, 4.4): c.tube([(9 * np.cos(a), 0, 9 * np.sin(a)), (8 * np.cos(a), 6, 8 * np.sin(a))], [1.6], 'iron')
        c.hull((0, 20, 0), drum(14, 11, 20, 9.6), 'olive'); [c.hull((0, y, 0), drum(1, r, 20), 'iron') for y, r in ((7, 11.8), (20, 11), (34, 10.4))]; c.hull((0, 15, 10.6), slab(5, 4, 1, .6), 'black'); c.hull((0, 15, 11.4), slab(3.6, 2.6, .6), 'warm'); c.tube([(0, 34, 0), (0, 84, 0)], [3.4], 'iron'); ring(c, (0, 27, 0), (1, 0, 0), (0, 0, 1), 15, .8, 'post', 25); [c.tube([(15 * np.cos(a), 26, 15 * np.sin(a)), (15 * np.cos(a), 18, 15 * np.sin(a)), (15 * np.cos(a) + 3, 16.6, 15 * np.sin(a))], [1.7], m) for a, m in ((.9, 'mint'), (1.3, 'butter'))]
    return 38, 90, 14, 10, paint, None


def ropes(seed):
    """Posts and a rope between them. It goes round corners on which nothing stands."""
    def paint(c):
        for x in (-30, 0, 30): c.hull((x, 1, 0), drum(1, 5.4, 16, 4.6), 'post'); c.tube([(x, 2, 0), (x, 27, 0)], [1.5], 'post'); c.blob((x, 29, 0), 2.8, 'post')
        for x in (-30, 0): c.tube(bezier([(x, 25, 0), (x + 8, 13, 0), (x + 22, 13, 0), (x + 30, 25, 0)], 13), [1.9], 'rope')
    return 76, 36, 16, 10, paint, None


def cases(seed):
    """Suitcases of people who have packed for a longer wait."""
    def paint(c):
        for i, (x, y, z, a, b, m) in enumerate(((-6, 9, 0, 13, 9, 'kraft2'), (12, 7, 4, 9, 7, 'olive'), (-5, 23, 0, 10, 5, 'navy'))):
            c.hull((x, y, z), slab(a, b, 5, 1.6), m, R=rot('y', 10 * i - 8)); [c.tube([(x + s * a * .55, y - b, z + 5.2), (x + s * a * .55, y + b, z + 5.2)], [.8], 'bake') for s in (-1, 1)]; c.tube([(x - 3, y + b, z), (x - 2.4, y + b + 2.6, z), (x + 2.4, y + b + 2.6, z), (x + 3, y + b, z)], [.8], 'black')
        c.hull((2, 9, 6.6), slab(2.6, 2., .4), 'cream', R=rot('z', 12)); c.hull((-10, 12, 6.2), slab(2.2, 2.2, .4), 'mint', R=rot('z', -14))
    return 50, 36, 20, 10, paint, None


low.PLACES |= {
    'hall': ('dcc4b0', 'b89c98', '2c2034', 'c8a890', [(sacks, 210, .44, 1), (cart, 520, .46, 2), (scale, 330, .40, 1), (signal, 640, .74, 1), (sacks, 36, .94, 3), (cart, 700, .98, 4)]),
    'slide': ('b8b8d4', '9ca0c0', '241f3c', 'a8a8c8', [(tube, 90, .60, 1), (pile, 556, .50, 2), (pile, 690, .94, 5), (sacks, 30, .92, 4), (pile, 300, .40, 7)]),
    'wait': ('e8c8a4', 'd0a488', '3c2434', 'd8b094', [(machine, 256, .40, 1), (stove, 676, .66, 1), (bench, 80, .84, 1), (house.plant, 712, .98, 5)]),
    'queue': ('d8b8a4', 'b89088', '342038', 'c0a094', [(ropes, 330, .42, 1), (ropes, 560, .56, 2), (cases, 92, .62, 1), (ropes, 60, .92, 3), (cases, 690, .94, 4)]),
}


# ---------------------------------------------------------------- floors

def floor_hall(g):
    """Boards, and across them the rails of the night mail: two lines of iron on sleepers."""
    pick, u, v = g['pick'], g['u'], g['v']; row = np.floor((v + 7) / 15); t = np.random.default_rng(3).random(200)[row.astype(int) % 200]; img = pick(.22 + .24 * t + .20 * (g['fine'] - .5) + .26 * g['pool'], '5c3c38', '785044', '946850', 'b08864', 'cca880'); e = (v + 7) % 15; img[e < 1.3] = C('442c34'); img[(np.abs((u + 90 * t) % 74) < .7)] = C('442c34')
    bed = np.abs(v - 150) < 34; img[bed] = pick(.3 + .5 * g['fine'] + .2 * g['pool'], '4c3c44', '6c5858', '8c7870', 'b0a090')[bed]; tie = (np.abs(v - 150) < 30) & (np.abs((u % 17) - 8.5) < 3.6); img[tie] = pick(.4 + .3 * g['fine'] + .2 * g['pool'], '4c2c28', '6c4434', '8c6044', 'a87c58')[tie]
    for v0 in (132, 168): k = np.abs(v - v0) < 3.4; img[k] = C('443c54'); k = np.abs(v - v0 + .8) < 1.6; img[k] = pick(.6 + .3 * g['pool'], '8890a8', 'b8c0d0', 'eceff4')[k]
    return img


def floor_slide(g):
    """The slide itself. Many parcels have polished it, and at both sides it has a rim."""
    pick, u, v = g['pick'], g['u'], g['v']; w = u + 26 * np.sin(v / 170) ; b = np.floor(w / 24); t = np.random.default_rng(5).random(80)[b.astype(int) % 80]; e = w % 24; streak = noise(g['h'], g['w'] * 1, 4, 2, 77); img = pick(.30 + .16 * t + .14 * (g['fine'] - .5) + .26 * g['pool'] + .15 * np.exp(-((e - 9) / 4) ** 2), '4c4870', '686890', '8c90b4', 'b4bcd4', 'dce4f0'); img[e < .9] = C('3c3658')
    r = np.random.default_rng(8)
    for i in range(16): a, y, l = r.uniform(-240, 240), r.uniform(60, 420), r.uniform(20, 70); m = (np.abs(w - a) < .8) & (v > y) & (v < y + l); img[m] = C('e8f0fc')                                   # scratches, all in the same direction
    return img


def floor_wait(g):
    """Linoleum in two warm tones, and a path worn into it that leads to the counter."""
    pick, u, v = g['pick'], g['u'], g['v']; a, b = np.floor(u / 26), np.floor(v / 26); q = (a + b) % 2 == 0; img = pick(np.where(q, .56, .26) + .14 * (g['fine'] - .5) + .24 * g['pool'], '7c4c48', '9c6858', 'bc8c6c', 'd8b088', 'f0d0a8'); m = (np.minimum(u / 26 - a, 1 - u / 26 + a) * 26 < .7); img[m] = C('6c4044'); path = np.exp(-((v - 150 - 9 * np.sin(u / 60)) / 20) ** 2)[..., None]; return img * (1 - .30 * path) + C('d8b494') * .30 * path


def floor_queue(g):
    """The same floor. Here somebody has painted feet on it, so that everybody knows where to stand."""
    img = floor_wait(g) * .94; u, v = g['u'], g['v']
    for i in range(-5, 6):
        for s in (-1, 1): x = 48 * i + 6 * s; m = (((u - x) / 3.6) ** 2 + ((v - 196 - 3 * s) / 13) ** 2 < 1) | (((u - x) / 3) ** 2 + ((v - 176 - 3 * s) / 6) ** 2 < 1); img[m] = img[m] * .4 + C('f4d890') * .6
    return img


low.FLOORS |= {'hall': floor_hall, 'slide': floor_slide, 'wait': floor_wait, 'queue': floor_queue}


def front_hall(s, r, a, b):                                                                                # stacks of post close to the lens
    for x, w, h in ((-8, 70, 104), (52, 60, 58), (732, 76, 98), (664, 58, 52)):
        m = (np.abs(s.xx - x) < w) & (s.yy > 200 - h); s.put(m, ramp(clamp((s.yy - 200 + h) / h), [(0, b), (1, a)])); m = (np.abs(s.xx - x) < 4) & (s.yy > 200 - h); s.put(m, C(b) * 1.3)


def front_wait(s, r, a, b): house.front_room(s, r, a, b)
low.FRONTS |= {'hall': front_hall, 'slide': front_hall, 'wait': front_wait, 'queue': front_hall}
low.NEAR |= {'hall': ('34222c', '6c4c40'), 'slide': ('28223c', '585880'), 'wait': ('38222c', '6c4844'), 'queue': ('301c2c', '644450')}
low.RAYS |= {'hall': ('ffecc0', 104, -30, 40, 12), 'slide': ('e4f0ff', 60, -24, 30, 11), 'wait': ('ffd8a0', 14, -6, 20, 8), 'queue': ('ffe0b0', 50, -10, 36, 8)}
ALL = dict(hall='5c4048', slide='54486c', wait='6c4c50', queue='5c4048')


def ground(place): keep = low.PLACES[place]; low.PLACES[place] = (*keep[:2], ALL[place], *keep[3:]); low.ground(place); low.PLACES[place] = keep


if __name__ == '__main__':
    a = sys.argv[1:]
    for p in [x for x in a if x in ALL] or ALL:
        for t in [x for x in a if x not in ALL] or ['far', 'mid', 'ground', 'near', 'rays']:
            if t == 'far': globals()['far_' + p](); p == 'wait' and far_wait(False)                             # the stills need it without the guests, too
            elif t == 'ground': ground(p)
            else: getattr(low, t)(p)
