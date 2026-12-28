"""The stills of the thirty-fifth act: a tiny room with a tag on every toy, and for the first time since the ship was taken somebody says good night.

The room is warm and green, everything outside is rain and dusk. Nobody looks sad in it: it is tight, and that is what is nice about it."""
from story_bill import *
from story_bill import _curve
import bo, clink, jackinthebox, scene_piggy as SN, tinsoldier
from story_rounds import rain

story_evenfield.MATS |= {k: v for k, v in SN.low.SEA.items() if k not in story_evenfield.MATS}
for m_ in (clink, jackinthebox, tinsoldier, bo): story_evenfield.MATS |= {k: v for k, v in m_.MATS.items() if k not in story_evenfield.MATS}
DUSK = np.array([.80, .80, .98], np.float32)
def bo_(an='idle', i=0, **kw): return foe(bo, an, i, **kw)
def nursery(home=False, show=NONE): return f32(place('nursery', rays=.3, far='nursery_home_far' if home else 'nursery_far', show=show))
def ticket(s, x, y, k=1.): return tag(s, x, y, k)


# ---------------------------------------------------------------- the way there

def bough(s, y=300, t=34):
    """A branch, as wide as a street, and the gutter that runs along below it."""
    X, Y = XY(); n, f = noise(480, 640, 60, 3, 4) - .5, noise(480, 640, 6, 2, 5) - .5; e = y + 6 * np.sin(X / 90); m = (Y > e) & (Y < e + 2 * t); s.a[m] = ramp(clip(.78 - (Y - e) / (2.4 * t) + .3 * n + .16 * f + .05 * np.sin(Y / 3 + 6 * n)), [(0, '34243c'), (.5, '6c4854'), (1, 'b88870')])[m]; s.a[(Y > e - 3) & (Y < e + 3)] = hx('d8ac88')
    g = y + 2 * t - 8 + 6 * np.sin(X / 90); m = (Y > g) & (Y < 480); s.a[m] = ramp(clip(.7 - (Y - g) / 200 + .1 * n), [(0, '2c2c48'), (.6, '586080'), (1, 'a0a8c0')])[m]; s.a[(Y > g) & (Y < g + 5)] = hx('c8d0e0'); return f32(s)


def wet(seed=3):
    s = Stage(); X, Y = XY(); n = noise(480, 640, 120, 3, seed) - .5; s.a[:] = ramp(clip(Y / 420 + .3 * n), [(0, '3c4470'), (.6, '7480a4'), (1, 'b0b4c4')]); s.a[(noise(480, 640, 80, 3, seed + 4) + (90 - Y) / 170) > .74] = hx('4c5c60'); s.a[(noise(480, 640, 60, 3, seed + 9) + (50 - Y) / 130) > .74] = hx('6c7c6c')
    for x, y, r in ((90, 170, 5), (152, 146, 4), (520, 152, 5), (580, 186, 4)): f32(s); s.glow(x, y, 26, 26, 'ffe0a0', .5); rect(s, x - r, y - r, x + r, y + r, 'ffe8b0')
    return f32(s)


def piggy_in_the_gutter():
    """It rains into the gutter, and on the branch above it stand fifteen people and a table."""
    s = wet(); bough(s, 262); G = gang(False)
    for i, x, fl in ((0, 42, True), (3, 96, True), (7, 142, True), (2, 192, True), (8, 456, False), (1, 508, False), (5, 556, False), (4, 604, False)): pic(s, G[i][0], x, 268 + (i % 3) * 3, 1, fl, tint=DUSK)
    pic(s, G[6][0], 410, 268, 1, tint=DUSK); pic(s, foe(puddle), 236, 270, 1, True, tint=DUSK); round_(s, 322, 258, 78); pic(s, emil_('stand', 1), 322, 282, 1, tint=DUSK); pic(s, tau('rest', 1, nod=8), 232, 318, 2, tint=DUSK); pic(s, riva('rest', 1, nod=6), 170, 320, 2, tint=DUSK); pic(s, baron('watch'), 420, 322, 1, tint=DUSK); pic(s, foe(fenna, 'talk', 0), 480, 318, 1, tint=DUSK); rain(s, 210, 5, .55); return done(f32(s))


def piggy_small_door():
    """A tiny round door, and a price hangs on it. He was smaller when he last went through."""
    s = Stage(); X, Y = XY(); n, f = noise(480, 640, 70, 3, 6) - .5, noise(480, 640, 6, 2, 7) - .5; s.a[:] = ramp(clip(.42 + .3 * n + .14 * f + .10 * np.sin(X / 13 + 5 * n)), [(0, '34283c'), (.5, '6c5058'), (1, 'a88474')]); m = Y > 300; s.a[m] = ramp(clip(.8 - (Y - 300) / 220 + .2 * n), [(0, '3c4464'), (1, '98a4bc')])[m]; s.a[(Y > 298) & (Y < 304)] = hx('d0d8e4'); f32(s); x, y = 340, 244; s.glow(x, y, 130, 120, 'ffd890', .42); d = np.hypot(X - x, Y - y)
    for r, c in ((62, '34202c'), (59, 'c88c54'), (50, '4c2c2c'), (47, '4c8c78')): s.a[d < r] = hx(c)
    s.a[(d < 47) & (np.abs((X - x) % 18 - 9) > 7.6)] = hx('346858'); s.a[(d < 47) & (d > 43) & (Y < y)] = hx('8cc8a4'); s.a[(np.hypot(X - x, Y - y + 16)) < 14] = hx('34202c'); s.a[(np.hypot(X - x, Y - y + 16)) < 11] = hx('ffe8a0'); s.a[np.hypot(X - x + 32, Y - y - 4) < 5] = hx('f4cc64'); f32(s); s.a[seg(X, Y, (x + 14, y + 6), (x + 28, y + 22)) < 1.4] = hx('d8b060'); f32(s); ticket(s, x + 34, y + 30, .9)
    pic(s, baron('watch'), 532, 344, 3); pic(s, riva('rest', 1, nod=8), 84, 344, 3); pic(s, tau('rest', 1, nod=9), 206, 346, 3); rain(s, 60, 8, .4); return done(f32(s))


def piggy_best_room():
    """A child lived here, and on every toy hangs what it cost."""
    s = nursery(); s.glow(320, 130, 300, 200, 'fff0c0', .16); f32(s); h_ = prop(SN.horse); pic(s, h_, 388, 330, 3); pic(s, tau('rest', 1, nod=6), 228, 344, 3); pic(s, riva('rest', 1), 92, 342, 3); pic(s, baron('watch'), 562, 344, 3); return done(f32(s))


def piggy_halt():
    """Somebody guards this room until he comes back. He was smaller."""
    s = nursery(); pic(s, tau('rest', 1), 196, 344, 3); pic(s, riva('rest', 1), 76, 342, 3); pic(s, foe(tinsoldier, 'raise', 1), 516, 342, 2); pic(s, baron('watch'), 356, 342, 2, True); return done(f32(s))


# ---------------------------------------------------------------- after the fight

def button_(s, x, y, r, a=-14, thread='f8c848'):
    """A wooden button. It has been sewn on in the dark, and it is crooked."""
    X, Y = XY(); a = np.radians(a); U, V = (X - x) * np.cos(a) + (Y - y) * np.sin(a), -(X - x) * np.sin(a) + (Y - y) * np.cos(a); d = np.hypot(U, V); n = noise(480, 640, 30, 2, 4) - .5
    s.a[np.hypot(X - x - 5, Y - y - 7) < r + 2] *= .7; s.a[d < r + 3] = hx('3c2028'); m = d < r; s.a[m] = ramp(clip(.60 + .10 * np.sin(V / 4 + 10 * n) - (U + V) / (r * 7)), [(0, '7c4c30'), (.5, 'b87c4c'), (1, 'ecc088')])[m]; q = (d < r * .8) & (d > r * .74); s.a[q] = hx('7c4c30'); q = (d < r * .74) & (d > r * .70); s.a[q] = hx('f0cc98'); H_ = [(-.24, -.22), (.24, -.22), (-.24, .22), (.24, .22)]
    for u, v in H_: s.a[np.hypot(U - u * r, V - v * r) < r * .11] = hx('2c1820')
    for p, q in ((0, 3), (1, 2), (0, 1)): s.a[seg(U, V, (H_[p][0] * r, H_[p][1] * r), (H_[q][0] * r, H_[q][1] * r + 3)) < r * .062] = hx('8c5414'); s.a[seg(U, V, (H_[p][0] * r, H_[p][1] * r - 1), (H_[q][0] * r, H_[q][1] * r + 2)) < r * .042] = hx(thread)
    return f32(s)


def piggy_same_thread():
    """The golden thread beside the wooden button. It is the same one."""
    s = nursery(); s.a = blurred(s.a, 4); f32(s); s.glow(320, 170, 260, 220, 'ffe8a0', .30); f32(s); X, Y = XY(); pic(s, riva('rest', 1, nod=4), 92, 348, 4); pic(s, baron('watch'), 556, 348, 3); d = np.hypot(X - 330, Y - 150)
    for r, c in ((104, '4c2c14'), (101, 'e0ac40'), (94, '4c2c14')): s.a[d < r] = hx(c)
    m = d < 91; s.a[m] = ramp(clip(.5 + .2 * (noise(480, 640, 40, 3, 5) - .5) - (Y - 150) / 500), [(0, '4c2c68'), (.5, '8458a4'), (1, 'b890cc')])[m]; s.a[m & (np.abs((X + Y) % 22 - 11) < 1.2)] = hx('9c70b8'); f32(s); keep = s.a.copy(); button_(s, 350, 146, 48)
    P = _curve([(236, 214), (262, 196), (276, 214), (296, 206), (318, 192), (336, 158)])
    for w, c in ((4.4, '8c5414'), (2.8, 'f8c848')): [s.a.__setitem__((seg(X, Y, p, q) < w), hx(c)) for p, q in zip(P, P[1:])]
    s.a = np.where((d < 91)[..., None], s.a, keep); f32(s)
    spool = lambda c: ([c.hull((0, y, 0), drum(1.6, 9, 20), 'toyo') for y in (1.6, 17)], c.hull((0, 9.4, 0), drum(6.4, 7.4, 20), 'goldn')); pic(s, made(30, 36, spool, 0, 16), 194, 268, 3); return done(f32(s))


def at_table(s, y=246, w=292):
    """The round table fills the room up to its walls, and whoever wants to pass has to climb."""
    G = gang(True); back = [(0, 58, True), (3, 114, True), (7, 166, True), (2, 224, True), (1, 290, True), (6, 356, False), (8, 414, False), (5, 476, False), (4, 548, False)]
    for i, x, fl in back: pic(s, G[i][0], x, 246 + (i % 2) * 4, 1, fl)
    pic(s, foe(puddle), 598, 252, 1); return s


def heap_(s, x, y, k=1.):
    """What nobody would buy: a mitten, a spoon that is bent, a bell without a sound."""
    def paint(c): [c.blob(p, r, m) for p, r, m in (((-16, 6, 0), (14, 8, 10), 'toyp'), ((12, 7, 2), (15, 9, 10), 'toyo'), ((-2, 14, 0), (13, 9, 9), 'toyb'))]; c.tube([(-14, 13, 8), (-22, 25, 9), (-19, 33, 9)], [1.6], 'silvern'); c.blob((-18, 37, 9), (4, 5.4, 2), 'silvern'); c.blob((13, 20, 6), (7, 8, 5), 'toyg'); c.tube([(8, 17, 8), (4, 22, 9)], [3], 'toyg'); c.hull((2, 25, 4), drum(5, 6.4, 20, 3), 'goldn')
    pic(s, made(70, 58, paint, 0, 10), x, y, k); return s


def piggy_one_thing():
    """Fifteen in one room, and the table fills it completely. The pile has to go, but one thing may stay."""
    s = nursery(True); at_table(s); round_(s, 320, 268, 296); pic(s, emil_('stand', 1), 446, 268, 1); heap_(s, 326, 266, 2); pic(s, tau('rest', 1, nod=5), 150, 344, 2); pic(s, riva('rest', 1), 82, 342, 2); pic(s, foe(fenna, 'talk', 0), 420, 350, 1); pic(s, baron('watch'), 546, 350, 2); s.glow(320, 170, 330, 200, 'ffd890', .16); return done(f32(s))


def piggy_the_pile():
    """Three things that are worth nothing. Each of them can be chosen."""
    s = nursery(True); s.a = blurred(s.a, 4) * .62; f32(s); X, Y = XY()
    for x in (122, 320, 518): s.glow(x, 170, 110, 120, 'ffe0a0', .5)
    q = Y > 262 + 8 * np.sin(X / 60) + 5 * np.sin(X / 17); s.a[q] = ramp(clip(.6 - (Y - 262) / 260 + .5 * (noise(480, 640, 34, 2, 7) - .5)), [(0, '34243c'), (.5, '6c4c74'), (1, 'a884a4')])[q]; f32(s)
    def mitten(c): c.hull((0, 6, 0), slab(11, 6, 6, 3), 'toyw'); [c.tube([(x, 1, 7), (x, 11, 7)], [.7], 'flannel') for x in (-8, -4, 0, 4, 8)]; c.tube([(0, 14, 0), (1, 25, 0), (2, 35, 0)], [11, 12.4, 10], 'toyp'); c.tube([(-8, 16, 3), (-15, 22, 4), (-19, 25, 4)], [5.4, 5.4, 5], 'toyp'); [c.tube([(-7 + 5 * i, 20 + d, 12.4 - .1 * (i - 1.6) ** 2), (-4.5 + 5 * i, 23 + d, 12.6), (-2 + 5 * i, 20 + d, 12.4)], [.9], 'toyw') for i in range(3) for d in (0, 9)]
    def spoon(c): c.tube([(-4, 2, 0), (-2, 14, 0), (8, 20, 0), (10, 26, 0), (3, 33, 0), (0, 38, 0)], [2.6, 2, 1.9, 1.9, 1.9, 2], 'silvern'); c.blob((-2, 48, 0), (8.4, 11, 3), 'silvern'); c.blob((-2, 48.6, 2), (6, 8, 2), 'flannell')
    def bell(c): c.hull((0, 3.4, 0), drum(2.6, 17, 24), 'toyo'); c.blob((0, 9, 0), (15, 15, 15), 'goldn'); c.hull((0, 7, 0), drum(1.8, 16, 24), 'goldn'); c.hull((0, 26, 0), drum(2.6, 3, 14), 'silvern')
    for x, f, h, y in ((122, mitten, 58, 294), (320, spoon, 70, 300), (518, bell, 44, 288)): pic(s, made(56, h, f, 0, 10), x, y, 4)
    return done(f32(s))


# ---------------------------------------------------------------- the first night

def plate(lit=True, rays=False):
    """The window is as large as a plate. High up behind it stands the cabinet, and one lamp burns in it."""
    s = Stage(); X, Y = XY(); n = noise(480, 640, 70, 3, 5) - .5; s.a[:] = ramp(clip(.34 + .2 * n - Y / 1600), [(0, '202040'), (.6, '4c5c78'), (1, '7c98a0')]); u, v = (X % 90) - 45, ((Y + 26 * (np.floor(X / 90) % 2)) % 66) - 33; s.a[np.hypot(u / 5, v / 6.6) < 1] = hx('8898a0'); f32(s); x, y = 380, 154; d = np.hypot(X - x, Y - y); s.glow(x, y, 220, 200, '8c98e0', .30)
    for r, c in ((146, '241830'), (143, 'a87450'), (128, '3c2434')): s.a[d < r] = hx(c)
    m = d < 124; s.a[m] = ramp(clip(Y / 290 + .16 * n), [(0, '141c50'), (.6, '3c4c98'), (1, '7484c0')])[m]; r_ = np.random.default_rng(4); [rect(s, a, b, a + 2, b + 2, 'c4ccf4') for a, b in zip(r_.integers(270, 490, 22), r_.integers(40, 210, 22)) if np.hypot(a - x, b - y) < 118]
    trunk = m & (np.abs(X - 404 - 14 * np.sin(Y / 50)) < 13 + (Y - 40) * .12) & (Y > 84); s.a[trunk] = hx('1c1838')
    for a, b, l in ((330, 236, 60), (452, 212, 54), (356, 176, 40)): s.a[m & (np.abs(Y - b - (X - a) * .05) < 5) & (np.abs(X - a) < l)] = hx('1c1838'); [rect(s, a - l // 2 + 26 * i, b - 22, a - l // 2 + 18 + 26 * i, b - 4, '1c1838') for i in (0, 1)]; [rect(s, a - l // 2 + 6 + 26 * i, b - 16, a - l // 2 + 11 + 26 * i, b - 11, 'e0b470') for i in (0, 1) if (a + i) % 3]
    rect(s, 380, 60, 428, 92, '1c1430'); rect(s, 384, 64, 424, 88, 'b0803c'); rect(s, 377, 56, 431, 62, 'c89038'); rect(s, 388, 68, 420, 86, 'ffe498' if lit else '34284c'); pic(s, tie_small(.1, 0), 404, 86, 1); f32(s)
    if lit: s.glow(404, 76, 70, 60, 'ffe090', .62)
    if rays: [s.a.__setitem__(seg(X, Y, (404 + 38 * np.cos(q), 74 + 30 * np.sin(q)), (404 + 50 * np.cos(q), 74 + 40 * np.sin(q))) < 1.5, hx('fff0b8')) for q in np.arange(0, 6.2, .785)]
    s.a[m & (np.abs(X - x) < 4)] = hx('8c5c44'); s.a[m & (np.abs(Y - y - 26) < 4)] = hx('8c5c44'); rect(s, 214, 296, 546, 318, '5c3840'); rect(s, 214, 296, 546, 302, 'c89868'); f32(s)
    glass = (np.abs(X - 494) < 17 - (Y - 258) * .1) & (Y > 252) & (Y < 297); s.a[glass] = s.a[glass] * .6 + np.array([.36, .39, .40]); s.a[glass & (np.abs(X - 484) < 2)] = hx('fcfcff'); s.a[glass & (Y > 291)] = hx('c8d0e8'); return f32(s)


def piggy_good_night():
    """He kneels on the sill and says good night to a lamp that is very far up."""
    s = plate(); pic(s, emil_('stand', 1), 166, 348, 5, True, tint=np.array([.84, .84, 1.], np.float32)); return done(f32(s))


def piggy_light_out():
    """The same window. For a moment the lamp up there is out."""
    return done(plate(False))


def piggy_light_blinks():
    """And it is on again."""
    return done(plate(True, True))


def piggy_receipt():
    """The receipt hangs on the wallpaper now, with its back to the front."""
    s = Stage(); X, Y = XY(); n = noise(480, 640, 90, 3, 5) - .5; s.a[:] = ramp(clip(.62 + .24 * n - Y / 1200), [(0, '54746c'), (.6, '94b49c'), (1, 'd0dcb8')]); s.a[np.floor(X / 80) % 2 == 0] *= .95; u, v = (X % 160) - 80, ((Y + 50 * (np.floor(X / 160) % 2)) % 120) - 60; s.a[np.hypot(u / 9, v / 12) < 1] = hx('ece4bc'); f32(s); s.glow(130, 60, 300, 260, 'ffe8b0', .34); slip(s, 2, True); X, Y = XY()
    for i, (l, x, y) in enumerate((('One room,', 150, 122), ('fifteen people.', 156, 166), ('Nobody laughed.', 160, 224))): write(s, l, x, y, 12.4, '3c4c80', 31 + i, k=2.3)
    pen = lambda pts, w=1.6, c='3c4c80': [s.a.__setitem__(seg(X, Y, p, r) < w, hx(c)) for p, r in zip(pts, pts[1:])]; pen([(414, 196), (414, 138), (448, 110), (482, 138), (482, 196), (414, 196)]); pen(ring_(448, 168, 24, 13))
    s.a[np.hypot(X - 322, Y - 76) < 7] = hx('5c3414'); s.a[np.hypot(X - 321, Y - 75) < 5] = hx('f0c050'); f32(s); return end_page(s)


# ---------------------------------------------------------------- the old maps

def postboat(s, x, y, k=1., bob=0):
    """The boat of the post: a hull of planks, and its sail is a letter with a red-brown seal."""
    def paint(c):
        for i, (w, yy) in enumerate(((34, 8), (42, 15), (48, 22))): c.hull((0, yy, 0), slab(w, 4.4, 15 + 2 * i, 3.6), ('toyo', 'toyb', 'toyo')[i])
        c.hull((0, 27, 0), slab(50, 1.4, 20, 1), 'toyy'); c.tube([(-30, 26, -8), (-30, 98, -8)], [2.2], 'toyo'); c.hull((2, 74, -8), slab(31, 20, 1.2, .8), 'papern'); [c.tube([(-28, 93, -6), (2, 72, -5.6), (32, 93, -6)], [1], 'flannell')]; c.blob((2, 72, -5), (5, 5, 1.6), 'toyo'); c.tube([(48, 27, 0), (56, 33, 0)], [2, 1.4], 'toyy'); c.blob((57, 36, 0), 4, 'goldn')
    return pic(s, made(124, 112, paint, 0, 8), x, y, k)


def piggy_room_for_bo():
    """The empty parcel of long ago has come back, and it is not empty any more."""
    s = heaven(((0, '5c84bc'), (.55, 'a4c4dc'), (1, 'f0e4c8')), seed=7) if 'heaven' in globals() else wet(); s.a = s.a.astype(np.float32); X, Y = XY(); f32(s)
    def back(c): c.hull((0, 15, -11), slab(25, 15, 1.2, .6), 'toyo'); [c.hull((25 * q, 15, 0), slab(1.2, 15, 11, .6), 'toyo') for q in (-1, 1)]; c.hull((30, 33, 0), slab(8, 1, 11, .6), 'toyo', R=rot('z', -34)); c.hull((-30, 33, 0), slab(8, 1, 11, .6), 'toyo', R=rot('z', 34))
    def front(c): c.hull((0, 15, 11), slab(25, 15, 1.2, .6), 'toyo'); c.hull((-9, 15, 13), slab(12, 7, .6, .4), 'papern', R=rot('z', 5)); [c.tube([(-17, y, 14), (-3 - e, y + 1, 14)], [.7], 'flannel') for y, e in ((18, 0), (14, 3), (10, 7))]; [c.tube([(x, 1, 12.4), (x, 29, 12.4)], [1], 'papern') for x in (14,)]
    m = Y > 292; n = noise(480, 640, 60, 2, 5) - .5; s.a[m] = ramp(clip(.7 - (Y - 292) / 230 + .25 * n + .05 * np.sin(X / 2 + 9 * n)), [(0, '5c3438'), (.5, 'a06c4c'), (1, 'e0ac74')])[m]; s.a[m & ((Y - 292) % 38 < 3)] *= .6; s.a[(Y > 288) & (Y < 296)] = hx('f4d098'); f32(s)
    postboat(s, 560, 300, 2); pic(s, made(84, 58, back, 0, 8), 342, 336, 5); pic(s, bo_('peeks', 0), 346, 300, 3); pic(s, made(84, 58, front, 0, 8), 342, 336, 5); pic(s, riva('rest', 1, nod=9), 66, 348, 3); pic(s, tau('rest', 1, nod=9), 162, 350, 3); return done(f32(s))


# ---------------------------------------------------------------- after the end

def piggy_their_lamp():
    """Night in the highest nest. A claw pushes the cabinet a little to the left, and now one can see from there a small round window."""
    s = cabinet_(Stage(), True); X, Y = XY(); a = s.a.copy(); d = -36; s.a[:, :d] = a[:, -d:]; m = X < 116 + d; n = noise(480, 640, 90, 3, 5) - .5; s.a[m] = ramp(clip(Y / 430 + .16 * n), [(0, '141840'), (.6, '28306c'), (1, '4c5490')])[m]; m2 = X > 524 + d; s.a[m2] = hx('181838'); f32(s)
    r_ = np.random.default_rng(6); [rect(s, a, b, a + 2, b + 2, 'c4ccf4') for a, b in zip(r_.integers(6, 150, 16), r_.integers(10, 190, 16))]
    b = m & (np.abs(Y - 292 - 8 * np.sin(X / 40)) < 9 - X * .02); s.a[b] = hx('141030'); h_ = m & (np.abs(X - 42) < 44 - (232 - Y) * .8) & (Y > 206) & (Y < 288); s.a[h_] = hx('2c2040'); s.a[h_ & (Y < 236)] = hx('4c3858'); f32(s); s.glow(42, 256, 84, 74, 'ffd080', .8)
    for r, c in ((19, '5c3840'), (16, 'ffe8a0'), (8, 'fffce0')): s.a[np.hypot(X - 42, Y - 260) < r] = hx(c)
    s.a[(np.abs(X - 42) < 1.6) & (np.abs(Y - 260) < 16)] = hx('7c4c38'); s.a[(np.abs(Y - 260) < 1.6) & (np.abs(X - 42) < 16)] = hx('7c4c38'); f32(s)
    im, ox, oy = claw_im(); im = np.rot90(im, -1); h, w = im.shape[:2]; pic(s, (im, 0, h // 2), 470, 176, 3, tint=np.array([1.12, 1.08, 1.12], np.float32))
    s.glow(520, 180, 120, 110, 'ffd890', .22)
    for i in range(3): s.a[(np.abs(Y - 330 - 16 * i) < 1.6) & (X > 48 + 8 * i) & (X < 80)] = hx('c4b0dc')
    s.glow(360, 130, 230, 190, 'ffe0a0', .14); return done(f32(s))


def claw_im():
    """The claw alone, before it is laid onto a picture."""
    got = []; import story_bill as B; old = B.pic; B.pic = lambda s, im, *a, **k: got.append(im)
    try: B.claw_(None, 0, 0)
    finally: B.pic = old
    return got[0]


# ---------------------------------------------------------------- the evenings here

def room(folk=True):
    """The room until the end of the act after next: a table, a horse, a map on the ceiling, a glass on the sill."""
    s = nursery(True); X, Y = XY(); m = (Y > 6) & (Y < 40) & (np.abs(X - 150 - (Y - 6) * .5) < 62); s.a[m] = hx('e8d4a4'); s.a[(Y > 36) & (Y < 41) & (np.abs(X - 166) < 62)] = hx('8c6448'); f32(s); [s.a.__setitem__(seg(X, Y, p, q) < 1.6, hx('a8604c')) for p, q in (((110, 26), (136, 18)), ((136, 18), (164, 28)), ((164, 28), (196, 16)))]; f32(s)
    if folk: at_table(s)
    round_(s, 320, 268, 296); return s


def piggy_evening():
    """An evening here. Fifteen spoons, one pot, and no elbow has room."""
    s = room(); X, Y = XY(); pic(s, emil_('stand', 1), 372, 268, 1)
    for x, y in ((120, 262), (190, 272), (256, 276), (420, 274), (478, 270), (524, 260)): s.a[np.hypot((X - x) / 19, (Y - y) / 7) < 1] = hx('5c3c48'); s.a[np.hypot((X - x) / 17, (Y - y + 1) / 6) < 1] = hx('fcf4e0'); s.a[np.hypot((X - x) / 12, (Y - y + 1) / 3.6) < 1] = hx('e09c4c')
    f32(s); pic(s, tau('rest', 1, nod=4), 156, 346, 2); pic(s, riva('rest', 1), 86, 344, 2); pic(s, foe(fenna, 'glad', 0), 430, 350, 1); pic(s, baron('watch'), 548, 350, 2); s.glow(320, 170, 330, 200, 'ffd890', .18); return done(f32(s))


def piggy_room():
    """The same room with nobody in it, for what the game puts in front of it."""
    return done(room(False))


SCENES = dict(piggy_in_the_gutter='in-der-regenrinne', piggy_small_door='die-kleine-tuer', piggy_best_room='das-kinderzimmer', piggy_halt='halt', piggy_same_thread='derselbe-faden', piggy_one_thing='eine-sache', piggy_the_pile='der-haufen', piggy_good_night='gute-nacht', piggy_light_out='das-licht-ist-aus', piggy_light_blinks='und-wieder-an', piggy_receipt='die-quittung', piggy_room_for_bo='platz-fuer-bo', piggy_their_lamp='ihre-lampe', piggy_evening='ein-abend', piggy_room='das-zimmer-leer')
NAMES = {n: n for n in SCENES if n not in ('piggy_light_out', 'piggy_evening', 'piggy_room')} | {'piggy_light_blinks_1': 'piggy_light_out', 'piggy_evening_room': 'piggy_evening', 'piggy_room_empty': 'piggy_room'}
