"""The stills of the fifty-eighth act: nothing tastes of anything, forty apples with a gap, and a lady with a list. The beginning of the eighth saga.

Riva stands in every picture of a table and fetches something, and nobody mentions it. Before course_three_on_the_railing all food is a little grey."""
from story_twelve import *
from story_rusk import _there_
import emil, village
import glassbell, missthyme, oldonion, prizepea, radish, scene_course as CO, thecrust
from story_yard import smith
from story_inside import trader

for k_, v_ in CO.low.SEA.items(): story_evenfield.MATS.setdefault(k_, v_)
E = '241c30'; DULL = True


def tn(pose='rest', i=1, **kw): return tau(pose, i, look='course', **kw)
def rn(pose='rest', i=1, **kw): return riva(pose, i, look='course', **kw)
def in_(p, b=0, kind=''): CO.low.SCRIPT = 'scene_course.py'; s = _there_(p, kind); return soft(s, b) if b else s
def onion(an='idle', i=0): return foe(oldonion, an, i)
def loaf(an='idle', i=0): return foe(thecrust, an, i)
def thyme(an='idle', i=0): return foe(missthyme, an, i)
def pea(an='idle', i=0): return foe(prizepea, an, i)


def gr(c, k=.5):
    """A colour without its taste."""
    v = np.array(hx(c), float); return v * (1 - k) + (v @ np.array([.3, .59, .11])) * k * np.array([1.02, 1., .97])


def blob_(s, x, y, a, b, c): X, Y = XY(); s.a[np.hypot((X - x) / a, (Y - y) / b) < 1] = c if not isinstance(c, str) else hx(c)
def tone(c, dull): return gr(c) if dull else np.array(hx(c), float)


def apple_(s, x, y, r, dull=True, c='88b044'):
    m = tone(c, dull); blob_(s, x, y, r + 3, r * .95 + 3, E); blob_(s, x, y, r, r * .95, m * .74); blob_(s, x - r * .08, y - r * .08, r * .88, r * .82, m); blob_(s, x - r * .34, y - r * .38, r * .34, r * .26, clip(m * 1.3 + .06)); X, Y = XY(); s.a[seg(X, Y, (x, y - r * .7), (x + r * .16, y - r * 1.35)) < max(1.6, r * .09)] = hx('5c4030'); return f32(s)


def village_(b=0, evening=False):
    s = f32(village.highbough()); s.a = s.a[..., :3].astype(np.float32) if s.a.shape[-1] != 4 else s.a
    s = soft(s, b) if b else s
    if evening: s.a[..., :3] = s.a[..., :3] * np.array((.78, .58, .72), np.float32) + np.array((.10, .03, .04), np.float32)
    return f32(s)


def plaza(b=2, evening=False, y=286): s = village_(b, evening); return ground_(s, y, *(('8c6c80', '503c58') if evening else ('d0b48c', '9c8068')))


def heap(s, x, foot, n, r, gap=True, dull=True):
    """Apples in rows. The best one is missing in the middle of the second row from above."""
    for j in range(4):
        m = n - j
        for i in range(m):
            u, v = x + (i - (m - 1) / 2) * r * 2.02, foot - r - j * r * 1.62
            if gap and j == 2 and i == m // 2: blob_(s, u, v, r + 1, r * .95 + 1, '1c1628'); rect(s, u - r * .6, v - r * .3, u + r * .66, v + r * .75, 'fff8e8'); [rect(s, u - r * .4, v + q * r, u + r * .4, v + q * r + 2, '8c8498') for q in (-.1, .2, .45)]; continue
            apple_(s, u, v, r, dull)
    return f32(s)


def stand_(s, x, foot, w, a='4c9c98', gap=True, dull=True, r=17, n=7):
    """The stall of Highbough's trader with its forty apples."""
    for q in (-1, 1): rect(s, x + q * w * .48 - 7, foot - 250, x + q * w * .48 + 7, foot, E); rect(s, x + q * w * .48 - 4, foot - 248, x + q * w * .48 + 4, foot, '9c6c44')
    rect(s, x - w * .46, foot - 210, x + w * .46, foot - 70, '6c5058'); heap(s, x, foot - 72, n, r, gap, dull); rect(s, x - w / 2 - 6, foot - 78, x + w / 2 + 6, foot, E); rect(s, x - w / 2 - 3, foot - 75, x + w / 2 + 3, foot, 'a87850'); rect(s, x - w / 2 - 3, foot - 75, x + w / 2 + 3, foot - 66, 'e0b47c'); [rect(s, u, foot - 66, u + 2, foot, '7c5438') for u in np.arange(x - w / 2 + 26, x + w / 2, 30)]
    X, Y = XY(); y0, y1 = foot - 292, foot - 236; h = w * (.48 + .08 * clip((Y - y0) / (y1 - y0))); m = lambda g: (np.abs(X - x) < h + g) & (Y > y0 - g) & (Y < y1 + g); s.a[m(4)] = hx(E); u = np.floor((X - x + h) / (2 * h) * 9) % 2 == 0; s.a[m(0) & u] = hx(a); s.a[m(0) & ~u] = hx('fff4e0'); H_ = w * .56; t = (X - x + H_) / (2 * H_) * 9; e = (np.abs(X - x) < H_) & (Y >= y1) & (Y < y1 + 8 + 9 * np.sqrt(clip(1 - (2 * (t % 1) - 1) ** 2))); s.a[e & (np.floor(t) % 2 == 0)] = hx(a) * .84; s.a[e & (np.floor(t) % 2 == 1)] = hx('e4d4c0'); return f32(s)


def bread_(s, x, y, k=1., dull=True, bite=False):
    """A slice of bread with jam on a plate."""
    X, Y = XY(); ell_(s, x, y, 34 * k, 13 * k, E); ell_(s, x, y - 1.6 * k, 31 * k, 10.6 * k, 'f4f4f0'); ell_(s, x, y - 2 * k, 22 * k, 6.6 * k, 'd4d8dc'); m = lambda g: (np.abs(X - x) < 17 * k + g) & (Y > y - 24 * k - g) & (Y < y - 3 * k + g) & (np.abs(X - x) + np.maximum(0, y - 17 * k - Y) * 1.2 < 19 * k + g) & ~(np.hypot(X - x - 15 * k, Y - y + 21 * k) < (8 * k - g if bite else -1))
    s.a[m(2.4)] = hx(E); s.a[m(0)] = tone('b87c48', dull); s.a[m(-2.6 * k)] = tone('f0d098', dull); s.a[m(-5 * k)] = tone('d86888', dull); q = m(-5 * k) & (np.hypot((X - x + 6 * k) / 5, (Y - y + 17 * k) / 2.4) < k); s.a[q] = tone('f8b0bc', dull); return f32(s)


def slip(s, x, y, w, h, tilt=0., lines=3, gold=False):
    X, Y = XY(); c, d = np.cos(tilt), np.sin(tilt); u, v = (X - x) * c + (Y - y) * d, -(X - x) * d + (Y - y) * c; [s.a.__setitem__((np.abs(u) < w / 2 + g) & (np.abs(v) < h / 2 + g), hx(z)) for g, z in ((4, E), (0, 'fff8e8'))]
    if gold: s.a[(np.abs(u) < w / 2 - 6) & (np.abs(v) < h / 2 - 6) & ~((np.abs(u) < w / 2 - 9) & (np.abs(v) < h / 2 - 9))] = hx('d0a048')
    for i in range(lines): q = -h * .30 + i * h * .26; s.a[(np.abs(u + (w * .1 if i == lines - 1 else 0)) < w * (.36 if i < lines - 1 else .26)) & (np.abs(v - q) < 2.6)] = hx('5c5478')
    return f32(s)


def cloche(s, x, foot, w, h):
    """A glass bell, painted over what lies in it."""
    X, Y = XY(); m = lambda g: (np.abs(X - x) < w + g) & (Y < foot + g) & (((X - x) / (w + g)) ** 2 + np.minimum(0, (Y - foot + h - w) / (w + g)) ** 2 < 1); s.a[m(0)] = s.a[m(0)] * .84 + hx('dcf8fc') * .16; s.a[m(3) & ~m(0)] = hx('ecfcff'); s.a[m(5) & ~m(3)] = hx(E); s.a[(np.abs(X - x + w * .74) < w * .035 + 1) & (Y > foot - h * .72) & (Y < foot - h * .2)] = hx('ffffff'); ell_(s, x, foot - h - 9, 9, 9, E); ell_(s, x, foot - h - 9, 6, 6, 'fccc58'); return f32(s)


def pillow_(s, x, y, w):
    X, Y = XY(); m = lambda g: (np.abs(X - x) < w * (.90 + .10 * np.abs(Y - y) / (w * .22)) + g) & (np.abs(Y - y) < w * .22 * (1.1 - .25 * (np.abs(X - x) / w)) + g); s.a[m(3)] = hx(E); s.a[m(0)] = hx('8c74c4'); s.a[m(0) & (Y < y - w * .10)] = hx('bca4e4'); [ell_(s, x + w * .97 * a, y + w * .16 * b, r, r, c) for a in (-1, 1) for b in (-1, 1) for r, c in ((w * .075 + 2, E), (w * .075, 'fccc58'))]; return f32(s)


# ---------------------------------------------------------------- breakfast
def morning(s): s.glow(420, 110, 260, 180, 'fff4d8', .22); return f32(s)


def crowd_(s, y=264):
    pic(s, lady('idle', 0), 60, y + 4, 1, True); pic(s, tn('rest', 1), 190, y + 8, 3, True); pic(s, foe(nightmayor_(), 'idle', 0), 346, y, 2); return pic(s, emil_('stand', 0), 462, y + 6, 3, True)


def nightmayor_(): import nightmayor; return nightmayor


def course_no_decent_onion():
    """All of them have breakfast. Only Riva stands at the stove."""
    s = morning(galley_(.9, 2)); crowd_(s); pic(s, rn('rest', 1), 566, 262, 3); table_edge(s, 262); [bread_(s, x, 312, 1., True) for x in (70, 330, 456)]; bread_(s, 268, 330, 1.); golden(s, 178, 326, 1.4); return done(f32(s))


def course_everybody_bites():
    """All of them bite, and all of them stop chewing. Riva has a plate in her hand and does not sit down."""
    s = morning(galley_(.7, 7)); dim(s, .9); s.glow(320, 170, 330, 200, 'fff0d0', .3); f32(s); pic(s, foe(nightmayor_(), 'idle', 0), 300, 292, 2); pic(s, tn('rest', 1), 124, 316, 4); pic(s, emil_('idle', 0), 420, 304, 3, True); pic(s, rn('rest', 1), 552, 300, 3, True); table_edge(s, 288); [bread_(s, x, 340, 1.5, True, True) for x in (100, 312, 430)]; golden(s, 212, 344, 1.6); return done(f32(s))


def course_only_red():
    """Is this jam, or is it only red?"""
    s = galley_(.6, 9); dim(s, .85); s.glow(320, 190, 300, 200, 'fff0d0', .4); f32(s); table_edge(s, 304); golden(s, 520, 338, 2.6); bread_(s, 300, 330, 7., True, True); return done(f32(s))


# ---------------------------------------------------------------- Highbough
def course_forty_apples():
    """Forty apples, and in the middle one of them is missing."""
    s = plaza(3); stand_(s, 402, 336, 330, r=17); pic(s, trader(), 556, 342, 3, True); pic(s, rn('rest', 1), 52, 344, 3); pic(s, tn('rest', 1), 154, 348, 3); return done(f32(s))


def anvil(s, x, y, k=1., bitten=True):
    X, Y = XY(); old = s.a.copy(); P = lambda g: ((np.abs(X - x) < 40 * k + g) & (Y > y - 44 * k - g) & (Y < y - 24 * k + g)) | ((X < x - 30 * k) & (X > x - 66 * k - g) & (Y > y - 44 * k - g) & (Y < y - 44 * k + (X - x + 66 * k) * .5 + 2 + g)) | ((np.abs(X - x) < 18 * k + g) & (Y > y - 26 * k) & (Y < y - 8 * k)) | ((np.abs(X - x) < 32 * k + g) & (Y > y - 12 * k - g) & (Y < y + g))
    b = np.zeros_like(X, bool)
    if bitten: b = np.any([np.hypot(X - x - 40 * k + q[0] * k, Y - y + q[1] * k) < 8 * k for q in ((2, 42), (15, 46), (28, 47))], 0); w = np.any([np.hypot(X - x - 40 * k + q[0] * k, Y - y + q[1] * k) < 8 * k + 3 for q in ((2, 42), (15, 46), (28, 47))], 0)
    s.a[P(3)] = hx(E); m = P(0); s.a[m] = hx('6c7c94'); s.a[m & (Y < y - 38 * k)] = hx('b4c4d4'); s.a[m & (Y > y - 27 * k)] = hx('4c5870'); s.a[w & P(0)] = hx(E); q = b | (w & ~P(0)); s.a[q] = old[q]; return f32(s)


def course_bit_the_anvil():
    """The smith bit the anvil to compare, and it was better."""
    s = plaza(5); dim(s, .94); f32(s); pic(s, smith(), 414, 338, 4, True); anvil(s, 256, 338, 1.7); pic(s, tn('rest', 1), 108, 346, 3); return done(f32(s))


def course_the_best_one():
    """A receipt lies in the gap, and Riva takes it out."""
    s = plaza(9); dim(s, .7); f32(s); rect(s, 0, 326, 640, 480, E); rect(s, 0, 331, 640, 480, 'a87850'); rect(s, 0, 331, 640, 342, 'e0b47c')
    for j, y in ((0, 296), (1, 226), (2, 156)):
        for i in range(-1, 9):
            u = 60 + 88 * i + 44 * (j % 2)
            if j == 1 and i == 3: blob_(s, u, y, 46, 42, '181224'); continue
            apple_(s, u, y, 42, True)
    slip(s, 372, 188, 116, 92, -.10, 3); [finger_(s, [(660, 60 + 24 * i), (540, 92 + 24 * i), (438 - 5 * i, 146 + 20 * i)], 13, SKIN2) for i in range(3)]; finger_(s, [(660, 210), (540, 214), (436, 206)], 14, SKIN2); return done(f32(s))


def course_the_same_heavy_paper():
    """The card from the galley beside the receipt. It is the same paper."""
    s = plaza(9); dim(s, .75); s.glow(320, 190, 320, 200, 'fff0d0', .3); f32(s); slip(s, 170, 176, 196, 210, .05, 3); slip(s, 432, 178, 300, 150, -.04, 0, True); write(s, 'Seven courses.', 326, 168, 10, '3c2c48', 590, k=1.5, tilt=-.04); write(s, 'Tonight, for one guest.', 304, 206, 10, '3c2c48', 591, k=1.25, tilt=-.04)
    [finger_(s, [(-20, 330 + 16 * i), (60, 300 + 14 * i), (110 + 4 * i, 262 + 13 * i)], 12, SKIN2) for i in range(3)]; [finger_(s, [(660, 330 + 16 * i), (590, 296 + 14 * i), (536 - 4 * i, 246 + 13 * i)], 12, SKIN2) for i in range(3)]; return done(f32(s))


# ---------------------------------------------------------------- the road
def course_i_came_second():
    """Second out of the whole field, with a silver rosette."""
    s = in_('tasteless'); pic(s, foe(radish, 'idle', 0), 452, 344, 2); pic(s, rn('rest', 1), 92, 342, 3); pic(s, tn('rest', 1), 206, 346, 3); return done(f32(s))


def course_eat_first():
    """Emil has put up the big pot, and beside it a plate waits for whoever goes away."""
    s = galley_(.9, 5); s.glow(300, 170, 260, 170, 'ffe8b8', .3); f32(s); pic(s, emil_('stand', 0), 190, 316, 4, True); pic(s, rn("rest", 1), 560, 312, 3, True); table_edge(s, 292); X, Y = XY(); x, y = 372, 330
    ell_(s, x, y, 92, 17, E); rect(s, x - 92, y - 96, x + 92, y, E); ell_(s, x, y - 1, 88, 14, '586c88'); rect(s, x - 88, y - 94, x + 88, y - 2, '586c88'); rect(s, x - 88, y - 94, x - 60, y - 2, '90a8c0'); rect(s, x + 58, y - 94, x + 88, y - 2, '445470'); ell_(s, x, y - 96, 95, 20, E); ell_(s, x, y - 96, 90, 16, 'b0c0d0'); ell_(s, x, y - 95, 80, 12, 'c88c50'); [ell_(s, x + a, y - 95 + b, 9, 3.4, 'f0c484') for a, b in ((-34, 0), (8, 4), (40, -3))]; [rect(s, x + q * 104 - 12, y - 78, x + q * 104 + 12, y - 62, E) for q in (-1, 1)]
    f32(s); s.glow(x, y - 140, 70, 50, 'fff8ec', .5); f32(s); ell_(s, 540, 336, 62, 17, E); ell_(s, 540, 334, 58, 14, 'f4f6f8'); ell_(s, 540, 334, 40, 8, 'd0d8e0'); golden(s, 90, 344, 1.6); return done(f32(s))


def course_where_they_all_wait():
    """A shelf as long as a street, and all the best ones lie on cushions."""
    s = in_('larder', 4); 
    for y in (322,): rect(s, 230, y, 640, y + 26, E); rect(s, 230, y + 3, 640, y + 23, 'a07450'); rect(s, 230, y + 3, 640, y + 8, 'e0b480')
    for i, x in enumerate((304, 432, 560)): pillow_(s, x, 304, 50); apple_(s, x, 260, 28, True, ('88b044', 'd8a868', 'c0789c')[i]); cloche(s, x, 318, 56, 118)
    pic(s, tn('rest', 1), 60, 348, 3); pic(s, rn('rest', 1), 172, 346, 3); return done(f32(s))


def course_dont_breathe_on_the_pea():
    """The glass bell and its pea."""
    s = in_('larder', 2); pic(s, foe(glassbell, 'idle', 0), 440, 346, 2); pic(s, tn('rest', 1), 74, 346, 3); pic(s, rn('rest', 1), 204, 344, 3); return done(f32(s))


# ---------------------------------------------------------------- the lady with the list
def course_eleven_years():
    """Miss Thyme folds her list."""
    s = in_('somebodytoeatit', 1); pic(s, thyme('folds', 0), 440, 344, 2); pic(s, rn('rest', 1), 86, 344, 3); pic(s, tn('rest', 1), 200, 348, 3); return done(f32(s))


def course_it_was_full():
    """The back of the list is empty."""
    s = in_('somebodytoeatit', 9); dim(s, .8); s.glow(320, 180, 300, 200, 'ffe8c0', .3); f32(s); pic(s, thyme('n_idle', 0), 520, 340, 2); slip(s, 262, 178, 214, 250, .04, 0); X, Y = XY(); [s.a.__setitem__((np.abs(Y - y - (X - 262) * .04) < 1.4) & (np.abs(X - 262) < 104), hx('dccfb4')) for y in (120, 180, 240)]; [finger_(s, [(-20, 330 + 16 * i), (90, 316 + 13 * i), (178 + 4 * i, 268 + 14 * i)], 13, SKIN2) for i in range(3)]; return done(f32(s))


def course_three_on_the_railing():
    """An onion, a loaf and a pea on the railing, each with its cushion."""
    s = Stage(); X, Y = XY(); s.a[:] = ramp(clip(Y / 330 + .08 * (noise(480, 640, 90, 3, 58) - .5)), [(0, '4c5ca0'), (.5, 'b888b0'), (1, 'fcc898')]); f32(s); s.glow(500, 250, 260, 160, 'ffe0a8', .5); f32(s); [ell_(s, x, y, a, 9, 'f8d4c0') for x, y, a in ((90, 90, 70), (140, 98, 60), (560, 70, 64), (300, 50, 50))]
    pillow_(s, 128, 268, 62); pillow_(s, 330, 268, 84); pillow_(s, 530, 268, 50); pic(s, onion('c0_idle'), 128, 264, 1); pic(s, loaf('gold_idle'), 330, 262, 1); pic(s, pea('idle'), 530, 262, 1)
    rect(s, 0, 280, 640, 304, E); rect(s, 0, 283, 640, 300, 'a86c44'); rect(s, 0, 283, 640, 288, 'e4ac74'); [rect(s, x - 9, 300, x + 9, 480, E) or rect(s, x - 6, 300, x + 6, 480, '8c5438') for x in range(40, 640, 80)]; return done(f32(s))


def course_only_the_onion():
    """An evening in Highbough, one pan, and everybody cries."""
    s = plaza(3, True); s.glow(326, 270, 250, 150, 'ffc070', .5); f32(s); tears = []
    for q, x, y, k, fl in ((trader(), 70, 326, 3, False), (smith(), 176, 326, 3, False), (rn('rest', 1), 500, 334, 3, True), (foe(mother, 'idle', 0), 596, 338, 1, False)): pic(s, q, x, y, k, fl)
    pic(s, tn('rest', 1), 396, 338, 3, True); ell_(s, 286, 336, 66, 15, E); ell_(s, 286, 334, 62, 12, '3c4458'); ell_(s, 286, 334, 54, 9, 'd89c48'); [ell_(s, 286 + a, 333 + b, 9, 3, 'fcecc0') for a, b in ((-30, 0), (-6, 3), (18, -2), (36, 2))]; X, Y = XY(); s.a[seg(X, Y, (224, 340), (170, 352)) < 5] = hx(E); f32(s); s.glow(286, 306, 60, 40, 'fff4dc', .5); f32(s)
    for x, y in ((82, 244), (192, 246), (382, 240), (485, 238)): [blob_(s, x + 8 * i, y + 14 * i, 3.6, 5.4, 'b8ecff') for i in (0, 1)]
    return done(f32(s))


# ---------------------------------------------------------------- the menu card
ICON = ('onion', 'pot', 'salt', 'lemon', 'x', 'x', 'x')


def dish_(s, k, x, y, on, r=26):
    """What stands on the card for a course. A course that nobody has had yet is a grey cover."""
    X, Y = XY(); c = lambda z: tone(z, False) if on else gr(z, 1.) * .5 + np.array(hx('ece4d0'), float) * .5; e = hx(E) if on else hx('9c948c'); D = lambda u, v, a, b, z: blob_(s, x + u * r, y + v * r, a * r, b * r, c(z)); O = lambda u, v, a, b: blob_(s, x + u * r, y + v * r, a * r + 3, b * r + 3, e)
    O(0, .7, 1.1, .24); D(0, .7, 1.1, .24, 'f4f8fc')
    if k == 0: O(0, .05, .72, .62); [s.a.__setitem__(seg(X, Y, (x, y - .5 * r), (x + q * r * .3, y - 1.25 * r)) < 3.4, c('6ca848')) for q in (-1, 0, 1)]; D(0, .05, .72, .62, 'd89850'); D(-.2, 0, .36, .5, 'f4c884'); [s.a.__setitem__(seg(X, Y, (x + q * r * .1, y - .5 * r), (x + q * r * .34, y + .5 * r)) < 1.2, c('a86830')) for q in (-1, 1)]
    elif k == 1: O(0, .2, .84, .5); O(0, -.25, .9, .2); D(0, .2, .84, .5, '6888a4'); D(0, -.25, .9, .2, 'e0a050'); s.a[seg(X, Y, (x + .2 * r, y - .3 * r), (x + .8 * r, y - 1.2 * r)) < 3.4] = c('a87040')
    elif k == 2: O(0, .1, .46, .62); O(0, -.55, .42, .3); D(0, .1, .46, .62, 'f8fcff'); D(0, -.55, .42, .3, '7ca4bc'); D(.2, .15, .2, .5, 'c4dce8'); [D(q * .18, -.62, .06, .06, '34506c') for q in (-1, 0, 1)]
    elif k == 3: O(0, .05, .78, .58); D(0, .05, .78, .58, 'f4cc40'); D(-.26, -.12, .3, .2, 'fff4b0'); O(.86, .05, .12, .12); D(.86, .05, .14, .12, 'f4cc40')
    else: O(0, .3, .86, .3); O(0, .1, .8, .62); D(0, .3, .86, .3, 'c0c8d4'); D(0, .1, .8, .62, 'd8dce4'); O(0, -.58, .12, .12); D(0, -.58, .14, .12, 'e4c060')
    return f32(s)


def menu(n):
    """The menu card with n finished courses."""
    s = Stage(); X, Y = XY(); q = (np.floor(X / 26) + np.floor(Y / 26)) % 2; s.a[:] = np.where(q[..., None] > 0, hx('3c7480'), hx('4c8890')); B = lambda a, b, c, d, z: rect(s, a, b, c, d, z); B(48, 16, 600, 480, '1c3c4c'); B(40, 10, 600, 480, E); m = (X > 44) & (X < 596) & (Y > 14); s.a[m] = ramp(clip(.7 + .5 * (noise(480, 640, 90, 3, 59) - .5)), [(0, 'ecdcb8'), (1, 'fff8e4')])[m]
    for a, w in ((54, 2.6), (62, 1.2)): B(a, a - 32, 640 - a, a - 32 + w, 'c89438'); B(a, a - 32, a + w, 480, 'c89438'); B(640 - a - w, a - 32, 640 - a, 480, 'c89438')
    P = [(140, 92), (260, 92), (380, 92), (500, 92), (200, 214), (320, 214), (440, 214)]; W_ = ('fcd0a4', 'd0e4a4', 'a8dce4', 'fcec9c')
    for i, (x, y) in enumerate(P):
        if i < n: d = np.hypot((X - x) / 62, (Y - y - 6) / 52) + .22 * (noise(480, 640, 30, 3, 60 + i) - .5); w = clip((1 - d) * 6) * .85; s.a[:] = s.a * (1 - w[..., None]) + hx(W_[i]) * w[..., None]
        dish_(s, i, x, y, i < n, 34)
        for j in range(11): blob_(s, x - 40 + 8 * j, y + 52, 1.6, 1.6, 'b88c48' if i < n else 'b8b0a4')
    f32(s); n and s.glow(P[n - 1][0], P[n - 1][1], 90, 80, 'fff4c0', .30); f32(s); s.vignette(); return low(f32(s))


def course_the_first_course(): return menu(1)


def course_logbook():
    """One onion is home again. One guest hasn't got a name."""
    s = paper_(Stage()); s.a = s.a * .95; f32(s); [write(s, t, 74, 104 + 54 * i, 11, '3c4c8c', 598 + i, k=2.1) for i, t in enumerate(('One onion is home again.', "One guest hasn't got a name."))]; dish_(s, 0, 500, 262, True, 40); return end_page(f32(s))


def course_start_again_tomorrow():
    """A very large kitchen. Of the cook one sees only a shadow with a very high hat."""
    s = Stage(); X, Y = XY(); s.a[:] = ramp(clip(Y / 330 + .06 * (noise(480, 640, 90, 3, 57) - .5)), [(0, '3c3050'), (1, '7c5c70')]); s.a[(Y < 330) & ((Y % 36 < 1.6) | ((X + 18 * (np.floor(Y / 36) % 2)) % 36 < 1.6))] *= .88; f32(s); s.glow(210, 170, 330, 230, 'ffc880', .65); f32(s)
    for i, x in enumerate((392, 446, 506, 572)): rect(s, x - 1.5, 0, x + 1.5, 46, E); r = 20 + 4 * i; ell_(s, x, 46 + r, r + 3, r + 3, E); ell_(s, x, 46 + r, r, r, 'b87c54'); ell_(s, x - r * .3, 46 + r * .7, r * .4, r * .4, 'e8b080')
    sh = (np.hypot((X - 196) / 104, (Y - 226) / 74) < 1) | (np.hypot((X - 196) / 158, (Y - 356) / 92) < 1) | ((np.abs(X - 200) < 46 + (170 - Y) * .06) & (Y > 60) & (Y < 176)) | (np.hypot((X - 160) / 34, (Y - 58) / 30) < 1) | (np.hypot((X - 202) / 40, (Y - 42) / 36) < 1) | (np.hypot((X - 246) / 34, (Y - 58) / 30) < 1) | (seg(X, Y, (290, 300), (372, 222)) < 17); sh &= Y < 330; s.a[sh] = s.a[sh] * .22 + hx('2c2040') * .78; f32(s)
    ground_(s, 330, '8c6474', '4c3450'); rect(s, 330, 262, 640, 284, E); rect(s, 330, 265, 640, 281, 'c49468'); rect(s, 330, 265, 640, 270, 'f0c898'); [rect(s, x - 8, 284, x + 8, 346, E) or rect(s, x - 5, 284, x + 5, 344, '8c5c48') for x in (346, 620)]
    X, Y = XY(); bx, by = 394, 262; m = lambda g: (np.abs(X - bx) < 38 + (Y - by) * .2 + g) & (Y > by - 34 - g) & (Y < by + g); a = np.abs(np.hypot((X - bx) / 34, (Y - by + 32) / 38) - 1); s.a[(a < .11) & (Y < by - 32)] = hx(E); s.a[(a < .05) & (Y < by - 32)] = hx('c89058'); s.a[m(3)] = hx(E); s.a[m(0)] = hx('b87c48'); s.a[m(0) & ((Y - by) % 9 < 2)] = hx('80502c'); ell_(s, bx, by - 34, 34, 6, '3c2430'); f32(s)
    pic(s, thyme('n_idle', 0), 520, 346, 2); return done(f32(s))


ORDER = 'no_decent_onion:keine-anstaendige-zwiebel everybody_bites:alle-beissen-hinein only_red:nur-rot forty_apples:vierzig-aepfel bit_the_anvil:in-den-amboss-gebissen the_best_one:der-beste the_same_heavy_paper:dasselbe-schwere-papier i_came_second:zweiter-platz eat_first:erst-essen where_they_all_wait:wo-sie-alle-warten dont_breathe_on_the_pea:nicht-auf-die-erbse-atmen eleven_years:elf-jahre it_was_full:er-war-voll three_on_the_railing:drei-auf-der-reling only_the_onion:nur-die-zwiebel the_first_course:der-erste-gang logbook:logbuch start_again_tomorrow:morgen-von-vorn'
SCENES = {f'course_{a}': b for a, b in (q.split(':') for q in ORDER.split())}
NAMES = {n: n for n in SCENES}


if __name__ == '__main__':
    import sys
    for n in sys.argv[1:] or SCENES: globals()[n]().save(NAMES[n])
