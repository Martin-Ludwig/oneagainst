"""The stills of the thirtieth act: a slice of cake that nobody eats, and somebody below the bridge who has misunderstood it for twelve years.

Above everything is white and sweet, below it is blue and quiet. The warm light always comes from her own small window."""
from story_inside import *
from story_peak import _folk
from story_yesterday import GLYPHS
import minihopper, nibs, scene_slice as SL, whiteside

story_evenfield.MATS |= {k: v for k, v in whiteside.QUIET.items() if k not in story_evenfield.MATS}
GLYPHS.setdefault('I', (.7, [[(.04, 1.76), (.56, 1.76)], [(.3, 1.76), (.31, 0)], [(.02, 0), (.6, .02)]]))
BLUE = np.array([.84, .88, 1.06], np.float32)


def nib(an='idle', i=0, **kw): return foe(nibs, an, i, **kw)
def keeper(): return _folk(coat='mauve', hat='gold', build='round', hair='boot')
def hopper_(s, x, y, q=4): yy, xx = grid(); minihopper.small(s.a, xx, yy, hx, x, y, q, False); return f32(s)


def winter(s, y=250, seed=3):
    """The sky behind the bridge, and far away a village that has gone to sleep."""
    yy, xx = grid(); X, Y = xx // 2 * 2, yy // 2 * 2; n = noise(480, 640, 90, 3, seed) - .5; s.a[:] = ramp(clip(Y / y + .14 * n), [(0, '94a8e0'), (.6, 'd0d8f4'), (1, 'f8e4ec')]); f32(s); s.glow(330, y, 700, 200, 'fff0dc', .34); f32(s)
    for x, w, h, c, r in ((60, 40, 62, 'd4c4dc', '9c8cc0'), (150, 32, 44, 'c4d8dc', '7ca4b0'), (470, 36, 52, 'dcd0c8', 'a890a0'), (570, 44, 70, 'c8c8e4', '8890bc')): m = (np.abs(X - x) < w) & (Y > y - h) & (Y < y); s.a[m] = hx(c); m = (Y > y - h - w * .9 + np.abs(X - x) * .8) & (Y < y - h + 4) & (np.abs(X - x) < w + 8); s.a[m] = hx(r); m &= Y < y - h - w * .9 + np.abs(X - x) * .8 + 12; s.a[m] = hx('fcfaff'); rect(s, x - 18, y - h + 16, x - 4, y - h + 34, 'ffe4a0')
    m = Y > y - 16 + 8 * np.sin(X / 70); s.a[m] = hx('e8ecfc'); return f32(s)


def rail(s, y, foot, drip=9, dim=1.):
    """The railing: sugar, and still a little wet. foot: where its posts stand."""
    yy, xx = grid(); X, Y = xx // 2 * 2 + 1, yy // 2 * 2 + 1; u = X % 46 - 23; v = (Y - y) / (foot - y); w = 7 + 5 * np.cos(v * 9.4)
    m = (np.abs(u) < w + 2) & (Y > y) & (Y < foot); s.a[m] = hx('8c84b8') * dim; m = (np.abs(u) < w) & (Y > y) & (Y < foot); s.a[m] = hx('fcf8ff') * dim; m &= u > w * .3; s.a[m] = hx('ccc4ec') * dim
    low_ = y + 13 + drip * (.7 + .6 * np.sin(X / 12) + .4 * np.sin(X / 29 + 2)); m = (Y > y - 13) & (Y < low_ + 2); s.a[m] = hx('8c84b8') * dim; m = (Y > y - 11) & (Y < low_); s.a[m] = hx('fcfaff') * dim; s.a[m & (Y > low_ - 5)] = hx('d0c8f0') * dim; s.a[m & (Y < y - 6)] = hx('ffffff') * dim; return f32(s)


def deck(s, y):
    yy, xx = grid(); X, Y = xx // 2 * 2, yy // 2 * 2; n = noise(480, 640, 60, 3, 9) - .5; m = Y > y; s.a[m] = ramp(clip(.96 - (Y - y) / 190 + .16 * n), [(0, '7c84c4'), (.5, 'b8c0e8'), (1, 'f0f0fc')])[m]; return f32(s)


def slice_on(s, x, y, k=1., half=False, plate=True):
    """A slice from the side: two floors, a berry layer between them, icing on top. half: somebody has cut it with care."""
    yy, xx = grid(); X, Y = xx // 2 * 2 + 1, yy // 2 * 2 + 1; el = lambda y0, a, b: np.hypot((X - x) / (a * k), (Y - y0) / (b * k)) < 1
    if plate: s.a[el(y - 3 * k, 50, 12)] = hx('5c6498'); s.a[el(y - 4 * k, 47, 10)] = hx('dce4f8'); s.a[el(y - 5 * k, 36, 6.4)] = hx('b4bce0')
    x1, x0 = x + 28 * k, x - (0 if half else 30) * k; T = lambda q: y - (q + 5) * k; edge = lambda g: (X > x0 - g) & (X < x1 + g); slope = 8 * k * np.clip((X - x0) / (x1 - x0), 0, 1)
    m = edge(2) & (Y > T(47) - slope * .5 - 2) & (Y < T(0) + 2); s.a[m] = hx('4c3458')
    for a, b, c, d in ((0, 15, 'f4cc80', 'dca45c'), (15, 21, 'a85ca4', '7c3c80'), (21, 34, 'fcdc98', 'e4b46c'), (34, 47, 'fffcff', 'd8d0f0')): m = edge(0) & (Y > T(b) - slope * .5) & (Y <= T(a) - slope * .5 * (a > 0)); s.a[m] = hx(c); s.a[m & (X > x1 - 9 * k)] = hx(d)
    m = edge(0) & (Y > T(34) - slope * .5) & (Y < T(30) - slope * .5 + 5 * k * np.sin(X / (3.4 * k))); s.a[m] = hx('fffcff'); q = np.hypot(X - x - 14 * k, Y - T(55)) / k; s.a[q < 9] = hx('4c3458'); s.a[q < 7.4] = hx('9c4c98'); s.a[np.hypot(X - x - 11 * k, Y - T(58)) < 2.4 * k] = hx('f0b8e4'); return f32(s)


def den(night_=False, lit=True, seed=4):
    """Below the arch: somebody has furnished it. Washing on a line, a door in the pillar, and a window that is only as large as a face."""
    s = Stage(); yy, xx = grid(); X, Y = xx // 2 * 2 + 1, yy // 2 * 2 + 1; n = noise(480, 640, 50, 3, seed) - .5; s.a[:] = ramp(clip(.60 + .20 * n - Y / 900), [(0, '383464'), (.5, '6c689c'), (1, 'a49cc8')])
    row = np.floor(Y / 46); j = (Y % 46 < 3) | ((X + 40 * (row % 2)) % 92 < 3); s.a[j] *= .82; f32(s)
    d = np.hypot((X - 250) / 236, (Y - 330) / 268); m = d < 1.07; s.a[m] = hx('c4b8e0'); m = d < 1.05; s.a[m] = hx('ece4fc'); m = d < 1.0; s.a[m] = ramp(clip((Y - 60) / 270 + .1 * n), [(0, '141c48' if night_ else '94a4dc'), (.7, '2c3870' if night_ else 'ccd8f8'), (1, '44549c' if night_ else 'fcecf0')])[m]
    q = m & (Y > 262 + 12 * np.sin(X / 60)); s.a[q] = hx('6474b4' if night_ else 'f0f4ff'); f32(s)
    if night_: r = np.random.default_rng(3); [s.a.__setitem__(np.abs(X - x) + np.abs(Y - y) < 4, hx('f4f0ff')) for x, y in zip(r.uniform(90, 420, 18), r.uniform(100, 230, 18))]; m = np.hypot(X - 212, Y - 196) < 20; s.a[m] = hx('fff8e0')
    m = Y > 292 + 5 * np.sin(X / 40); s.a[m] = ramp(clip(.86 - (Y - 292) / 130 + .2 * n), [(0, '3c4484'), (.5, '7c8cc8'), (1, 'd0dcf8')])[m]; f32(s)
    if night_: s.a = s.a * np.array((.62, .66, .92), np.float32)
    # the door in the pillar
    q = lambda g: (np.abs(X - 560) < 52 + g) & (Y > 96 - g + np.clip(np.abs(X - 560) - 26, 0, 99) ** 2 / 26) & (Y < 306); s.a[q(9)] = hx('241c38'); s.a[q(6)] = hx('a89cc8'); s.a[q(0)] = hx('7c5444'); s.a[q(0) & (X % 26 < 3)] = hx('543438'); q = np.hypot(X - 560, Y - 156); s.a[q < 27] = hx('241c38'); s.a[q < 23] = hx('ffd888' if lit else '3c3860'); s.a[(q < 23) & (np.minimum(np.abs(X - 560), np.abs(Y - 156)) < 2)] = hx('543438'); s.a[np.hypot(X - 520, Y - 220) < 6] = hx('e8bc50'); f32(s)
    if lit: s.glow(560, 160, 200, 190, 'ffc060', .48 if night_ else .28); f32(s)
    return s


def line_of(s, x0=30, x1=470, y=96, k=1.):
    """Her washing. All of it is clean, and some of it has been clean for years."""
    yy, xx = grid(); X, Y = xx // 2 * 2 + 1, yy // 2 * 2 + 1; yl = lambda x: y + 16 * np.sin(np.pi * (x - x0) / (x1 - x0)); m = (np.abs(Y - yl(X)) < 2) & (X > x0) & (X < x1); s.a[m] = hx('fff0d8')
    for t, w, h, a, b in ((.14, 24, 66, '7ca8d4', 'd8ecf8'), (.36, 27, 56, 'e0b050', 'fff0c0'), (.60, 18, 62, 'a89ccc', 'f4f0ff'), (.80, 11, 34, '68bc9c', 'dcfcec')):
        x = x0 + t * (x1 - x0); u = (Y - yl(X)) / (h * k); W_ = (w + 3 * u) * k; X_ = X - x - 4 * np.sin(u * 3); m = (u > -.05) & (u < 1.03 + .03 * np.sin(X / 5)) & (np.abs(X_) < W_ + 2); s.a[m] = hx('3c3464'); m = (u > 0) & (u < 1 + .03 * np.sin(X / 5)) & (np.abs(X_) < W_); s.a[m] = hx(b); s.a[m & (np.abs(u - .74) < .08)] = hx(a); s.a[m & (X_ > W_ * .5)] *= .88; [rect(s, x + q * w * k * .7 - 2, yl(x) - 7, x + q * w * k * .7 + 2, yl(x) + 6, 'c08850') for q in (-1, 1)]
    return f32(s)


# ---------------------------------------------------------------- above

def slice_sugar_railing():
    """The bridge has got a railing of icing. On it stands a slice of cake, and nobody touches it."""
    s = winter(Stage(), 216); rail(s, 196, 276); deck(s, 272); rect(s, 0, 270, 640, 284, '8c84b8'); rect(s, 0, 272, 640, 282, 'f4f0ff'); yy, xx = grid(); slice_on(s, 336, 190, 1.24); hopper_(s, 318, 124, 4); f32(s)
    rect(s, 392, 118, 468, 164, '4c3458'); rect(s, 395, 121, 465, 161, 'e8dcc0'); [rect(s, 404, y, x, y + 4, '9c8ca0') for y, x in ((130, 454), (140, 444), (150, 450))]; rect(s, 426, 164, 434, 188, '6c4c5c'); f32(s)
    big(s, riva('rest', 1), 78, 340, 3); big(s, tau('rest', 1, nod=-4), 180, 342, 3); big(s, keeper(), 542, 342, 3, True); return done(f32(s))


def slice_two_eyes():
    """Down there somebody opens two eyes, and shuts them again."""
    s = den(lit=False); s.a = s.a * np.array((.40, .42, .66), np.float32); f32(s); line_of(s); s.a[:200] = s.a[:200]; yy, xx = grid(); X, Y = xx // 3 * 3, yy // 3 * 3; m = np.hypot((X - 336) / 150, (Y - 262) / 96); s.a = s.a * (.18 + .82 * clip(m * 1.1 - .2))[..., None]; f32(s)
    for dx in (-30, 30): q = np.hypot((X - 336 - dx) / 17, (Y - 236) / 20); s.a[q < 1] = hx('fff4c8'); s.a[np.hypot((X - 332 - dx) / 7, (Y - 236) / 12) < 1] = hx('141028'); s.a[np.hypot(X - 340 - dx, Y - 228) < 4] = 1
    f32(s); s.glow(336, 236, 130, 90, 'fff0b0', .18); return done(f32(s))


def slice_old_couple():
    """Two very old people lean over the railing. She has put on her veil for it, and he his good hat."""
    s = winter(Stage(), 200); yy, xx = grid(); X, Y = xx // 3 * 3 + 1, yy // 3 * 3 + 1; groom = _folk(coat='navy', hat='nose', build='tall', hair='silver'); bride = _folk(coat='icing_', hat='', hatless=True, build='round', hair='silver')
    bx, by = 240, 356; t = by - 5 * (bride[2] - np.flatnonzero(bride[0][..., 3].any(1))[0]); V = lambda g: ((Y > t + 14) & (Y < 262) & (np.abs(X - bx + 4) < 62 + g + (Y - t - 14) * .5)) | (np.hypot((X - bx + 2) / (76 + g), (Y - t - 60) / (66 + g)) < 1); s.a[V(4)] = hx('6c64a0'); s.a[V(0)] = hx('f4f0ff'); s.a[V(0) & (np.sin(X / 5 + Y / 60) > .7)] = hx('d4ccf0'); f32(s)
    big(s, bride, bx, by, 5); [s.a.__setitem__(np.hypot(X - bx - x, Y - t - y) < r, hx(c)) for x, y, r, c in ((-20, 14, 9, 'f0b8e4'), (-2, 8, 10, 'fffaff'), (17, 13, 9, 'f0b8e4'), (-2, 8, 4, 'f8d868'))]; f32(s); big(s, groom, 420, 424, 5, True); f32(s)
    deck_ = Y > 224; s.a[deck_] = hx('d8b0a8'); rail(s, 226, 300); m = (Y > 296); n = noise(480, 640, 40, 3, 5) - .5; row = np.floor((Y - 296) / 34); s.a[m] = (hx('dcb8ac') * (1 + .2 * n - (Y - 296) / 420)[..., None])[m]; s.a[m & (((Y - 296) % 34 < 3) | ((X + 32 * (row % 2)) % 64 < 3))] *= .84; low_ = 312 + 12 * np.sin(X / 13) + 7 * np.sin(X / 31 + 1); m = (Y > 292) & (Y < low_); s.a[m] = hx('fcfaff'); s.a[m & (Y > low_ - 6)] = hx('ccc4ec'); f32(s)
    skin = lambda x, y: (s.a.__setitem__(np.hypot((X - x) / 19, (Y - y) / 11) < 1, hx('3c2838')), s.a.__setitem__(np.hypot((X - x) / 16, (Y - y) / 8) < 1, hx('ecb890')), [s.a.__setitem__((np.abs(X - x - d) < 1.6) & (np.abs(Y - y - 2) < 5), hx('c08868')) for d in (-6, 1, 8)]); [skin(x, 214) for x in (300, 334)]; [skin(x, 214) for x in (212, 468)]; return done(f32(s))


# ---------------------------------------------------------------- below

def slice_through_the_paws():
    """She looks through her paws, and she nods with them in front of her eyes."""
    s = line_of(den()); big(s, nib('peeps', 1), 420, 338, 3); big(s, tau('rest', 1, nod=-6), 208, 342, 3); big(s, riva('rest', 1, nod=-6), 100, 340, 3); return done(f32(s))


def slice_one_paw_down():
    """One paw comes down. Behind it there is an eye that has not seen anybody properly for twelve years."""
    s = den(); s.a = s.a * .94; f32(s); line_of(s, -60, 420, 60, 1.2); s.glow(430, 180, 320, 300, 'ffe0b0', .24); f32(s); big(s, nib('onepaw', 0), 430, 432, 4); big(s, tau('sit', 0, nod=-12), 130, 354, 4); return done(f32(s))


def slice_his_writing():
    """Half a slice on a plate, and below the plate a note that somebody has folded twice."""
    s = Stage(); yy, xx = grid(); X, Y = xx // 2 * 2 + 1, yy // 2 * 2 + 1; n = noise(480, 640, 60, 3, 4) - .5; s.a[:] = ramp(clip(.62 + .22 * n - Y / 1300), [(0, '444c8c'), (.5, '8c98d0'), (1, 'd8e0f8')]); f32(s); s.glow(250, 150, 460, 300, 'ffe4b8', .34); f32(s)
    a = np.radians(-4); U, V = (X - 258) * np.cos(a) + (Y - 182) * np.sin(a), -(X - 258) * np.sin(a) + (Y - 182) * np.cos(a); q = lambda g: (np.abs(U) < 212 + g) & (np.abs(V) < 128 + g); s.a[np.roll(q(3), (9, 7), (0, 1))] *= .6; s.a[q(4)] = hx('4c3c5c'); m = q(0); s.a[m] = (hx('fff4d8') * (1 + .06 * n)[..., None])[m]; s.a[m & (U > 0)] *= .97; s.a[m & (V > 0)] *= .96; [s.a.__setitem__(m & (np.abs(q_) < 1.4), hx('d4bc98')) for q_ in (U, V)]; f32(s)
    for i, l in enumerate(('I left half a slice', 'for her. She did not', 'eat it, so I will', 'come back.')): write(s, l, 74, 118 + 48 * i, 13.4, '4c4c60', 5 + i, k=2.8, tilt=-.07)
    slice_on(s, 536, 262, 1.7, True); return done(f32(s))


def slice_logbook():
    s, pen = page(('One slice,', 'twelve years.', '', 'Nobody was', 'ever angry.'), size=11.4, seed=8)
    pen([(112, 236), (134, 176), (200, 152), (268, 176), (290, 236)]); pen([(146, 236), (160, 204), (200, 190), (242, 204), (256, 236)]); pen([(112, 236), (146, 236)]); pen([(256, 236), (290, 236)]); [pen([(x, y), (x, y - 14)], 'a87848') for x, y in ((130, 184), (148, 170), (170, 160), (232, 160), (254, 170), (272, 184))]; pen([(122, 172), (148, 154), (200, 138), (254, 154), (280, 172)], 'a87848')
    pen([(182, 136), (182, 112), (218, 108), (218, 136), (182, 136)]); pen([(182, 124), (218, 122)], 'a87848'); pen(ring_(200, 104, 4)); pen(ring_(190, 220, 3)); pen(ring_(212, 220, 3)); pen(ring_(190, 220, 8), 'a87848'); pen(ring_(212, 220, 8), 'a87848'); pen(ring_(201, 222, 20, 17)); pen([(184, 210), (180, 200), (190, 205)]); pen([(218, 210), (222, 200), (212, 205)]); return end_page(s)


def slice_second_plate():
    """At night she puts out a plate, and there stands another one already."""
    s = den(True); line_of(s, 30, 470, 96); s.a[:, :] = s.a; big(s, nib('idle', 1, eyes='wide', la=(-30, 34), lean=6), 462, 336, 3, tint=np.array([.84, .84, 1.02], np.float32)); f32(s); slice_on(s, 118, 326, 1.2); slice_on(s, 268, 330, 1.2); s.glow(200, 300, 260, 100, 'ffe0a0', .20); return done(f32(s))


SCENES = {n: i for n, i in zip(('slice_sugar_railing', 'slice_two_eyes', 'slice_through_the_paws', 'slice_old_couple', 'slice_one_paw_down', 'slice_his_writing', 'slice_logbook', 'slice_second_plate'), ('das-gelaender', 'zwei-augen', 'durch-die-pfoten', 'das-brautpaar', 'eine-pfote', 'seine-schrift', 'logbuch', 'der-zweite-teller'))}
NAMES = {n: n for n in SCENES}
ALL = tuple(SCENES)
