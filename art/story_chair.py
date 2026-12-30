"""The stills of the thirty-third act, the end of the saga: for whom the other half was, and why nobody ever heard a knock.

The sandwich and the tins are cut out of the picture that the game shows since the first day (assets/tin.png), so that it is really the same ones. White and blue belong to the silence, the warm light only ever comes from a door, a window or somebody's cup."""
import os, re
from PIL import Image as _I
from story_gong import *
import auntwinter, colonel, eraser, reflection, scene_chair as SC, scene_peak as SP, story, wim
from story_peak import aunt, flakes_, friends, lantern_, master, outside, snowy, step, trail, wool_hat

for m_ in (wim, colonel, eraser): story_evenfield.MATS |= {k: v for k, v in m_.MATS.items() if k not in story_evenfield.MATS}
HERE = os.path.dirname(os.path.abspath(__file__)); TAUS = ('3c2020', '94583c', 'c08058')
SHEET = np.asarray(_I.open(f'{HERE}/../assets/tin.png').convert('RGBA')); _go = open(f'{HERE}/../tinart.go').read(); RECT = {k: tuple(map(int, v)) for k, *v in re.findall(r'"?(\w+)"?\s*[:=]+\s*(?:rl\.Rectangle)?\{X: (\d+), Y: (\d+), Width: (\d+), Height: (\d+)', _go)}
def part(name): x, y, w, h = RECT[name]; return SHEET[y:y + h, x:x + w]
def wi(an='idle', i=0, **kw): return foe(wim, an, i, **kw)
def col_(an='idle', i=0, **kw): return foe(colonel, an, i, **kw)
def XY(): yy, xx = grid(); return xx // 2 * 2 + 1, yy // 2 * 2 + 1


def paste(s, im, x, y, k=1, tint=None, step_=1):
    """A part of the picture of the tin with its left upper corner at x, y. step_: only every so many pixels, for small ones."""
    im = im[::step_, ::step_]; im = im.repeat(k, 0).repeat(k, 1); h, w = im.shape[:2]; x, y = int(x), int(y); a, b = max(0, -y), max(0, -x); c, d = min(h, 480 - y), min(w, 640 - x); q = im[a:c, b:d]; m = q[..., 3] > 0; t = s.a[y + a:y + c, x + b:x + d]; t[m] = (q[..., :3] / 255. * (1 if tint is None else tint))[m]; return f32(s)


def tinny(s, x, y, k=1, open_=True, lid='basic', half=True, tint=None, step_=1):
    """The tin itself, open or shut, with what always lies in it."""
    paste(s, part('tinBase') if open_ else part(lid), x, y, k, tint, step_)
    if open_ and half: paste(s, part('tinSandwich'), x + 120 * k / step_, y + 34 * k / step_, k * (1 if step_ > 1 else 2), tint, step_)
    return s


def dent(s, x, y, k=1., night_=False):
    """A small dent from the corner of a tin: a dark hollow with a light lower edge."""
    X, Y = XY(); d = np.hypot((X - x) / (8 * k), (Y - y) / (6.4 * k)); e = np.hypot((X - x - 1.4 * k) / (8 * k), (Y - y - 2.4 * k) / (6.4 * k)); s.a[(e < 1.05) & (d >= .9)] = np.clip(s.a[(e < 1.05) & (d >= .9)] * 1.34, 0, 1); s.a[d < .95] *= .66; s.a[np.hypot((X - x + 1.6 * k) / (5 * k), (Y - y + 1.4 * k) / (3.8 * k)) < 1] *= .74; return f32(s)


def dents_(s, n=60, box=(428, 610, 110, 300)):
    r = np.random.default_rng(12); P = []
    for _ in range(9000):
        if len(P) == n: break
        x, y = r.normal((box[0] + box[1]) / 2, (box[1] - box[0]) / 4.4), r.normal((box[2] + box[3]) / 2, (box[3] - box[2]) / 4.4)
        if box[0] < x < box[1] and box[2] < y < box[3] and all(np.hypot(x - a, y - b) > 15 for a, b in P): P.append((x, y))
    [dent(s, x, y, r.uniform(.8, 1.15)) for x, y in P]; return s


def white(s=None, y=200, seed=3, dusk=False, stars=False):
    """The silence: a sky, and below it snow without a mark."""
    s = s or Stage(); X, Y = XY(); n = noise(480, 640, 110, 3, seed) - .5; P = [(0, '24346c'), (.6, '5470b4'), (1, 'c0ccec')] if dusk else [(0, 'd4def2'), (.6, 'e8eefa'), (1, 'fafcff')]
    s.a[:] = ramp(clip(Y / y + .12 * n), P); f32(s)
    if stars: r = np.random.default_rng(seed); [s.a.__setitem__(np.abs(X - x) + np.abs(Y - v) < q, hx('fcf8ff')) for x, v, q in zip(r.uniform(0, 640, 70), r.uniform(0, y - 60, 70), r.uniform(2, 5, 70))]
    snowy(s, y - 34, ('8ca0d4', 'b4c4ec', 'd4e0f8') if dusk else ('c4d0ec', 'dce6f8', 'f0f5ff'), 12, seed + 1); snowy(s, y, ('5468a8', '94a8dc', 'dce6fa') if dusk else ('a0b0dc', 'd0dcf4', 'fcfeff'), 7, seed); return f32(s)


def fir_(s, x, y): X, Y = XY(); s.a[np.hypot((X - x) / 44, (Y - y - 2) / 7) < 1] *= np.array((.74, .80, .92), np.float32); big(s, prop(SP.fir, 1), x, y, 2, tint=np.array([.72, .78, 1.02], np.float32)); s.a[np.hypot((X - x) / 20, (Y - y - 5) / 8) < 1] = hx('dce6fa'); return f32(s)


def bench(s, x, y, w=250, k=1.):
    """The bench at the end of the track. x: its middle, y: the ground."""
    X, Y = XY(); a, b = x - w // 2, x + w // 2; h = int(62 * k)
    for q in (a + 16, b - 28): rect(s, q - 2, y - h - 52, q + 14, y + 2, '242844'); rect(s, q, y - h - 50, q + 12, y, '545c84'); rect(s, q, y - h - 50, q + 4, y, '8088ac')
    for y0, c in ((y - h - 50, 'c08c5c'), (y - h - 26, 'b07c50'), (y - h, 'c8945c')): rect(s, a - 2, y0 - 2, b + 2, y0 + 18, '3c2434'); rect(s, a, y0, b, y0 + 16, c); rect(s, a, y0, b, y0 + 4, 'ecc08c')
    m = (X > a - 4) & (X < b + 4) & (np.abs(Y - (y - h - 53)) < 5 + 2 * np.sin(X / 13)); s.a[m] = hx('fafcff'); return f32(s)


def on_bench(s, x, y, who, w=250, legs=True, tint=None):
    """People on it: (picture, x, k, turned round). Everybody sits a little differently."""
    bench(s, x, y, w)
    for im, dx, dy, k, fl in who: big(s, im, x + dx, y + dy, k, fl, tint=tint); f32(s)
    return s


def chair_out(roof=True, hat=False, tin=False):
    """The yellow chair from the kitchen, now outside, with a small roof that Tau has screwed on."""
    def paint(c):
        c.hull((0, 27, 0), slab(16, 2.2, 14, 1.2), 'mustard'); [c.tube([(x, 26, y), (x * 1.08, 1, y * 1.08)], [2.2], 'planks2') for x in (-13, 13) for y in (-11, 11)]; [c.tube([(x, 27, -12), (x, 64, -15)], [2.2], 'planks2') for x in (-13, 13)]; [c.hull((0, y, -14), slab(14, 3.2, 1.4, .8), 'mustard') for y in (46, 59)]
        if roof: [c.tube([(x, 60, -15), (x, 92, -13)], [1.7], 'planks') for x in (-13, 13)]; [c.tube([(x, 74, -14), (x * .9, 90, 5)], [1.3], 'planks') for x in (-13, 13)]; [c.hull((s_ * 12.6, 98, -3), slab(16, 1.7, 21, .6), 'planks2' if s_ > 0 else 'planks', R=rot('z', -30 * s_)) for s_ in (-1, 1)]; [c.hull((s_ * 12.6 + s_ * .9, 101, -3), slab(15, 1.8, 20, 1), 'snowm', R=rot('z', -30 * s_)) for s_ in (-1, 1)] if roof != 'new' else None
        if hat: c.blob((0, 36.4, 1), (11, 9, 10), 'plum'); c.hull((0, 32, 1), drum(3, 11.6, 26), 'creamw'); c.blob((1, 46, 1), (4.6, 4.4, 4.4), 'creamw'); [c.mark((11 * np.sin(a), 38 + 1.1 * abs(np.sin(a * 6)), 1 + 10 * np.cos(a)), hexc('f0c860'), 3) for a in np.linspace(-1.5, 1.5, 90)]
        if tin: c.hull((-2, 6, 27), slab(15, 5, 7, 1.6), 'bluep'); c.hull((-2, 12, 27), slab(16, 1.6, 8, 1.4), 'metalp'); c.hull((4, 6, 34.4), slab(4, 3.4, .4, .6), 'creamw')
    return made(80, 128, paint, 20, 12, 12)


def door(s, warm_=True): s.glow(330, 200, 460, 420, 'ffb860', .34 if warm_ else .1); return f32(s)


# ---------------------------------------------------------------- lunch

def chair_old_tin():
    """In the drawer lies an old tin, between spoons and string. The player opens it as always."""
    s = Stage(); X, Y = XY(); n = noise(480, 640, 50, 3, 6) - .5; s.a[:] = ramp(clip(.52 + .16 * n + .06 * np.sin(Y / 7 + 3 * n)), [(0, '3c2428'), (.5, '74483c'), (1, 'b07c5c')]); rect(s, 24, 14, 616, 326, '2c1c28'); rect(s, 34, 24, 606, 316, 'a87450'); rect(s, 44, 34, 596, 308, '4c3038'); m = (X > 44) & (X < 596) & (Y > 34) & (Y < 308); s.a[m] = ramp(clip(.42 + .14 * n + (Y - 34) / 900), [(0, '3c2834'), (1, '7c5458')])[m]; s.a[m & (Y < 52)] *= .6; s.a[m & (X < 58)] *= .7; f32(s)
    for x, k_ in ((84, 0), (112, 1)):                           # a fork, a spoon, and a ball of string
        rect(s, x - 3, 120, x + 5, 286, 'c4ccdc'); rect(s, x - 3, 120, x, 286, 'f0f4fc')
        if k_: s.a[np.hypot((X - x - 1) / 13, (Y - 98) / 22) < 1] = hx('c4ccdc'); s.a[np.hypot((X - x - 1) / 9, (Y - 96) / 16) < 1] = hx('8c94ac')
        else: [rect(s, x + q, 70, x + q + 4, 112, 'c4ccdc') for q in (-11, -4, 3, 10)]; rect(s, x - 11, 108, x + 14, 122, 'c4ccdc')
    d = np.hypot(X - 536, Y - 92); s.a[d < 33] = hx('2c1c28'); s.a[d < 30] = hx('e0b45c'); s.a[(d < 30) & (np.sin((X * .8 + Y) / 4) > .4)] = hx('b88840'); f32(s); tinny(s, 162, 128, 1, False); s.glow(320, 190, 330, 200, 'ffe0a0', .20); return done(f32(s))


def chair_half_a_sandwich():
    """There is half a cheese sandwich in it. It has only ever been half."""
    s = f32(kitchen(None, .30)); s.a = blurred(s.a, 2); f32(s); big(s, riva('rest', 1, nod=8), 92, 316, 4); big(s, tau('rest', 1, nod=10), 250, 318, 4); f32(s); table_edge(s, 232); tinny(s, 296, 190, 1); return done(f32(s))


def chair_all_the_tins():
    """All the tins that they have ever opened. In every one of them lies one half."""
    s = Stage(); X, Y = XY(); n = noise(480, 640, 90, 3, 5) - .5; s.a[:] = ramp(clip(.46 + .3 * n - Y / 1500), [(0, '241c38'), (.5, '4c4068'), (1, '7c6c90')]); f32(s); s.glow(320, 150, 560, 340, 'ffd8a0', .30); f32(s); r = np.random.default_rng(4); T_ = ((1., .98, .94), (.78, .92, 1.1), (1.1, .84, .74), (.86, 1.04, .82), (.98, .82, 1.04), (1.12, 1., .70))
    for j in range(6):
        for i in range(4): t_ = np.array(T_[r.integers(6)], np.float32); tinny(s, 6 + 160 * i, -30 + 66 * j, 1, half=False, tint=t_, step_=2); paste(s, part('tinSandwich'), 6 + 160 * i + 52, -30 + 66 * j + 9, 1)
    f32(s); return done(f32(s))


def chair_cut_in_the_middle():
    """On one side somebody has bitten. On the other it is cut, right down the middle."""
    s = f32(kitchen(None, .2)); s.a = blurred(s.a, 5) * .56; f32(s); s.glow(300, 180, 420, 330, 'ffe0a0', .40); f32(s); palm(s, 392, 268, 1.7, TAUS, '4c74b0'); f32(s); paste(s, part('tinSandwich'), 158, 66, 6); X, Y = XY()
    for a in (-.6, 0, .6): x, y = 144 - 0 * a, 166 + 100 * a; rect(s, x - 26, y - 2, x - 8, y + 3, 'fff4d0')
    return done(f32(s))


def chair_dents():
    """Beside the hatch the hull is full of small dents. The ship took them for hail."""
    s = outside(0., 1., 0, 'day'); dents_(s, 60); snowy(s, 318, ('8ca4d0', 'd0dcf0', 'ffffff'), 5, 4); big(s, tau('rest', 1, nod=-8), 178, 346, 3); big(s, riva('rest', 1, nod=-6), 76, 344, 3); return done(f32(s))


def near_hull():
    s = Stage(); X, Y = XY(); n, f = noise(480, 640, 60, 3, 5) - .5, noise(480, 640, 6, 2, 8) - .5; s.a[:] = ramp(clip(.62 + .22 * n + .08 * f - (X - 100) / 2600), [(0, '3c4870'), (.5, '7c8cb0'), (1, 'c0ccdc')]); [rect(s, x, 0, x + 5, 480, '4c587c') or rect(s, x + 5, 0, x + 8, 480, 'a4b4cc') for x in (46,)]; [rect(s, 60, y, 70, y + 10, 'b4c0d4') for y in (30, 120, 210, 300)]; f32(s)
    [dent(s, x, y, k) for x, y, k in ((112, 74, 2.4), (178, 40, 2.1), (96, 168, 2.2), (240, 26, 2.), (128, 318, 2.2), (300, 60, 1.9))]; return dent(s, 172, 252, 4.4)


def chair_corner():
    """The corner of the tin has always been bent. Tau holds it to one of the dents."""
    s = near_hull(); X, Y = XY(); m = (X > 262) & (X < 640) & (Y > 60) & (Y < 280); s.a[m] *= .84; f32(s); paste(s, part('basic'), 246, 24, 2); palm(s, 560, 214, 1.7, TAUS, '4c74b0'); return done(f32(s))


def chair_it_fits():
    """It fits. It fits every single one of them."""
    s = near_hull(); X, Y = XY(); m = (X > 176) & (X < 640) & (Y > 60) & (Y < 280); s.a[m] *= .84; f32(s); paste(s, part('basic'), 158, 14, 2); palm(s, 520, 206, 1.7, TAUS, '4c74b0'); s.glow(172, 250, 130, 110, 'fff0b0', .5); f32(s)
    for a in np.linspace(1.9, 3.9, 5): p = (166 + 44 * np.cos(a), 250 + 38 * np.sin(a)); s.a[seg(X, Y, p, (p[0] + 22 * np.cos(a), p[1] + 20 * np.sin(a))) < 3] = hx('fff8d8')
    return done(f32(s))


def chair_silence():
    """That is how it was, evening after evening: somebody thin with a tin, and a light in the round window. He knocked."""
    s = outside(0., 1., 0, 'night'); dents_(s, 34); s.glow(320, 128, 130, 120, 'ffd070', .55); f32(s); N_ = np.array([.42, .48, .80], np.float32); snowy(s, 312, ('24346c', '4c64a4', '94a8dc'), 6, 5); f32(s); im = wi('behind', 0, la=(-16, 34, 0), lb=(16, 34, 0)); big(s, im, 446, 338, 3, tint=N_); f32(s); paste(s, part('basic'), 388, 206, 1, N_, 4); trail(s, [(636, 336), (560, 330), (490, 334)], 1.5, 1.3, 6, '3c5090'); return done(flakes_(f32(s), 70, 5))


def chair_so_quietly():
    """In the open hatch they stand and look out. This time nobody is going to call."""
    s = outside(1., 0, 0, 'day'); s.a = s.a * np.array((.80, .80, .96), np.float32); dents_(s, 40, (440, 610, 100, 280)); door(s); snowy(s, 318, ('7c90c8', 'c0ccec', 'f0f4ff'), 5, 4); big(s, riva('rest', 1, nod=4), 276, 326, 3); big(s, tau('rest', 1), 368, 328, 3); return done(f32(s))


# ---------------------------------------------------------------- on the way

def chair_own_track():
    """There is no path and no sign. So they make a track of their own."""
    s = white(y=176, seed=4); trail(s, [(30, 336), (150, 322), (280, 300), (372, 262)], 2.2, 1.2, 15, '8ca0d4'); big(s, riva('rest', 1), 402, 262, 2); big(s, tau('rest', 1), 470, 256, 2); return done(f32(s))


def wall_of_windows(n=0):
    s = f32(place('windows', rays=.3, show=NONE)); return s


def chair_every_window():
    """The one long track leads along the wall. Before every window somebody has stood for a while."""
    s = wall_of_windows()
    for x in (330, 446, 562): [step(s, x + dx, 268 + dy, 1.5, a, '5c70b0') for dx, dy, a in ((-9, 0, 0), (8, 3, 0), (-5, 9, 6))]
    trail(s, [(210, 306), (300, 292), (400, 296), (500, 290), (640, 292)], 1.5, 1.5, 15, '5c70b0'); big(s, riva('rest', 1), 72, 340, 3); big(s, tau('rest', 1), 172, 342, 3); return done(f32(s))


def frame(s, x0, y0, x1, y1, fog=False):
    """The wall round one large window, seen from outside."""
    X, Y = XY(); row = np.floor(Y / 26); q = (X + 30 * (row % 2)) % 60; n = noise(480, 640, 60, 3, 5) - .5; out = (X < x0 - 14) | (X > x1 + 14) | (Y < y0 - 14) | (Y > y1 + 14); s.a[out] = ramp(clip(.40 + .2 * n + .05 * np.sin(row * 5 + np.floor((X + 30 * (row % 2)) / 60) * 3)), [(0, '141c38'), (.5, '2c3860'), (1, '4c5c8c')])[out]; s.a[out & ((Y % 26 < 3) | (q < 3))] *= .7
    fr = ~out & ((X < x0) | (X > x1) | (Y < y0) | (Y > y1)); s.a[fr] = hx('a87c5c'); s.a[fr & ((X < x0 - 10) | (Y < y0 - 10))] = hx('d8a880'); m = (X > x0 - 26) & (X < x1 + 26) & (Y > y1 + 10 + 2 * np.sin(X / 13)) & (Y < y1 + 28); s.a[m] = hx('f0f4ff'); s.a[m & (Y > y1 + 21)] = hx('a8b8e4'); return f32(s)


def chair_our_kitchen():
    """It is their own kitchen, and in it lies Riva's spoon. From here one hears nothing of it."""
    s = f32(kitchen(None, .44)); bowl(s, 270, 236, 1., '34a49c'); f32(s); X, Y = XY(); rect(s, 220, 236, 380, 246, 'e4b484'); rect(s, 220, 246, 380, 250, '5c3834'); [rect(s, x, 250, x + 7, 300, '5c3834') for x in (232, 362)]; rect(s, 316, 230, 356, 235, 'e8ecf8'); s.a[np.hypot((X - 314) / 10, (Y - 232) / 5) < 1] = hx('e8ecf8'); f32(s); frame(s, 150, 30, 600, 256); s.glow(370, 150, 420, 260, 'ffc870', .22); f32(s); N_ = np.array([.62, .62, .86], np.float32); big(s, riva('rest', 1, nod=-6), 54, 338, 3, tint=N_); big(s, tau('rest', 1, nod=-6), 146, 340, 3, tint=N_); return done(f32(s))


def chair_foggy_window():
    """The last hat falls. The window mists over, and from outside somebody has laid a hand on it."""
    s = Stage(); X, Y = XY(); n = noise(480, 640, 70, 3, 5) - .5; s.a[:] = ramp(clip(.58 + .26 * n - (Y - 170) / 900), [(0, '7488b8'), (.5, 'a8bcdc'), (1, 'd8e4f4')]); f32(s)
    d = np.hypot((X - 330) / 74, (Y - 60) / 60); s.a[(d < 1) | (np.abs(X - 330) < 104 - (Y < 130) * (130 - Y) * .5) & (Y > 108)] *= np.array((.86, .90, .96), np.float32); s.a = blurred(s.a, 7); f32(s)              # who it is stays behind the mist
    H = [((0, 0), (0, 0), 30)] + [((-20 + 13 * i, -20), (-34 + 22 * i, -(66, 80, 78, 62)[i]), 8.4) for i in range(4)] + [((20, 4), (56, -18), 9)]; d = np.min([seg(X, Y, (330 + a[0], 196 + a[1]), (330 + b[0], 196 + b[1])) - r for a, b, r in H], 0); s.a[d < 5] = s.a[d < 5] * .4 + hx('eef6ff') * .6; s.a[d < 0] = hx('3c5490')
    for x, y0, L in ((318, 226, 60), (352, 214, 40), (300, 210, 30)): m = (np.abs(X - x) < 2.4) & (Y > y0) & (Y < y0 + L); s.a[m] = hx('5c74ac')
    f32(s); fr = lambda g: (np.abs(X - 330) > 216 - g) | (Y < 26 + g) | (Y > 300 - g); s.a[fr(0)] = hx('74503c'); s.a[fr(-8)] = hx('c89464'); s.a[fr(-20)] = hx('8c5c44'); w = (np.abs(X - 330) > 244) | (Y > 326); s.a[w] = hx('4c3444'); rect(s, 80, 300, 580, 314, 'e0b080'); f32(s); s.glow(60, 200, 240, 400, 'ffb860', .3); s.glow(610, 200, 200, 400, 'ffb860', .26); return done(f32(s))


def chair_last_page():
    s, pen = page(('Nobody has asked', 'me what I like.', '', 'I am not cross', 'about it.'), size=9.6, seed=17, gap=34); pen([(124, 100), (134, 112), (124, 124), (114, 112), (124, 100)])
    for i, w in enumerate((92, 70, 104, 84)): y = 108 + 34 * i; i and pen(ring_(124, y + 4, 8)); pen([(150, y), (150 + w * .5, y - 3), (150 + w, y + 2)]); pen([(256, y - 2), (261, y + 5), (272, y - 10)], 'a87848')
    pen([(114, 246), (134, 246), (134, 262), (114, 262), (114, 246)]); return end_page(s)


def horn_(s, x, y, k=3):
    def paint(c): c.tube([(-22, 9, 0), (22, 11, 0)], [2], 'gold'); c.tube([(-6, 9, 0), (-14, 4, 0), (-6, 2, 0), (8, 3, 0), (15, 6, 0), (8, 10, 0)], [1.8], 'gold'); c.tube([(-20, 9, 0), (-28, 8.6, 0), (-34, 8, 0)], [2, 4.4, 9], 'gold'); [c.hull((q, 14, 0), drum(3, 1.7, 10), 'silver') for q in (-2, 3, 8)]; c.hull((23, 11, 0), drum(1.6, 2.4, 10), 'gold', R=rot('z', 90))
    big(s, made(80, 34, paint, 0, 8, 8), x, y, k); return f32(s)


def chair_no_trumpet():
    """The trumpet stays where it is. The sandwich comes along."""
    s = white(y=190, seed=6, dusk=True); fir_(s, 590, 230); f32(s); X, Y = XY(); [rect(s, x, 270, x + 10, 336, '6c4840') for x in (76, 178)]; rect(s, 58, 256, 206, 272, '3c2434'); rect(s, 60, 258, 204, 270, 'c08c5c'); rect(s, 60, 258, 204, 262, 'ecc08c'); horn_(s, 138, 258, 2); big(s, riva('rest', 1), 330, 342, 4); big(s, tau('rest', 1), 450, 344, 4); f32(s); paste(s, part('tinSandwich'), 492, 236, 1); return done(f32(s))


# ---------------------------------------------------------------- say nothing

def chair_untied():
    """Scarf and cape have been one knot since the mountain. Now they are undone, so that nothing rustles."""
    s = white(y=200, seed=7, dusk=True); s.a = blurred(s.a, 2); f32(s); big(s, riva('rest', 1, nod=6), 110, 372, 5); big(s, tau('rest', 1, nod=6), 540, 376, 5, True); f32(s); X, Y = XY()
    for P, flip in ((((196, 238), (222, 262), (262, 236), (276, 306)), 1), (((458, 238), (430, 262), (392, 240), (380, 306)), -1)):
        B = np.array(bezier([np.array(v, float) for v in P], 60)); F = np.linspace(0, 1, len(B)); D = np.stack([seg(X, Y, a, b) - (7 + 17 * f ** 1.4) for a, b, f in zip(B[:-1], B[1:], F)]); d = D.min(0); i_ = D.argmin(0); u = F[i_]; cut = Y < 306 + 5 * np.sin(X / 5); d = np.where(cut, d, 9); s.a[d < 3] = hx('4c1020'); m = d < 0; v = clip(.62 + .26 * np.sin((X - B[i_][..., 0]) / 5.5 + u * 5) * (.3 + u) - .1 * u); s.a[m] = ramp(v, [(0, '7c1830'), (.5, 'c42c3c'), (1, 'f0605c')])[m]; s.a[m & (Y > 292) & (Y < 297)] = hx('fce4c4')
    return done(f32(s))


def bench_place(wim_=('half', 0), dx=0, hopper=True, dusk=True, stars=False):
    """The end of the track, always the same picture, so that every change in it counts."""
    s = white(y=214, seed=9, dusk=dusk, stars=stars); fir_(s, 606, 226); f32(s); hopper and hopper_(s, 520, 318, 3); f32(s); bench(s, 470, 318, 230); f32(s); hopper and hopper_(s, 520, 320, 3)
    if wim_: big(s, wi(*wim_), 456 + dx, 336, 3); f32(s)
    return s


def chair_the_bench():
    """At the end of the track stands a bench, and somebody long and thin is already half on his feet."""
    s = bench_place(); trail(s, [(20, 330), (140, 322), (250, 330)], 1.6, 1.5, 9, '5c70b0'); big(s, riva('rest', 1), 76, 338, 3); big(s, tau('rest', 1), 176, 340, 3); return done(flakes_(f32(s), 40, 6))


def chair_steps_back():
    """Whoever calls him sees this: one step back."""
    s = bench_place(('backs', 0), 66); trail(s, [(20, 330), (140, 322), (250, 330)], 1.6, 1.5, 9, '5c70b0'); big(s, riva('rest', 1), 76, 338, 3); big(s, tau('call' if 'call' in story_evenfield.__dict__ else 'rest', 1), 176, 340, 3); return done(flakes_(f32(s), 40, 6))


def chair_shares_his_bread():
    """Tau sits down in the snow, lays one half on the lid, and looks away. The other one sits down again."""
    s = bench_place(('sits', 0)); f32(s); big(s, riva('sit', 0), 66, 342, 3); big(s, tau('sit', 0, nod=2), 186, 346, 3, True); f32(s); paste(s, part('basic'), 278, 300, 1, None, 3); paste(s, part('tinSandwich'), 306, 272, 1); return done(flakes_(f32(s), 40, 7))


def sky_door(s, x, y, a, b, open_=False, kind=''):
    """A hatch in the sky, the same as in the fight. That picture has 300 rows, so it is painted into a window of this height."""
    o = int(np.clip(y - 120, 0, 180)); Y, X = np.mgrid[:SC.XX.shape[0], :SC.XX.shape[1]] // 2 * 2 + 1.; Y = Y + o; keep = (SC.XX, SC.YY, SC.glow, SC.box); k = a / 44; SC.XX, SC.YY, SC.glow = (X - x) / k + 300, (Y - y) / k + 100, lambda *q: None; SC.box = SC.box if open_ else SC.glow; q = np.zeros((*X.shape, 3)); q[:, :640] = s.a[o:o + 300]
    try: SC.hatch_(q, 300, 100, 44, b / k, open_, kind)
    finally: SC.XX, SC.YY, SC.glow, SC.box = keep
    s.a[o:o + 300] = q[:, :640]; f32(s); open_ and s.glow(x, y + b, 200, 150, 'ff98e0' if kind == 'neon' else 'ffdca0', .4); return f32(s)


def ladder(s, x, y0, y1): [rect(s, x + q - 2, y0, x + q + 8, y1, '2c3460') or rect(s, x + q, y0, x + q + 5, y1, 'a4b0d8') for q in (-26, 22)]; [rect(s, x - 24, y, x + 26, y + 5, 'c4d0f0') for y in range(y0 + 8, y1, 20)]; return f32(s)


def chair_hatch_shut():
    """She has climbed down, out of breath, and above her the door has fallen shut. She is on the wrong side of it."""
    s = white(y=230, seed=11, dusk=True, stars=False); sky_door(s, 352, 40, 110, 32); ladder(s, 296, 72, 262); big(s, aunt('snowed', 0), 434, 338, 2); f32(s); big(s, wi('idle', 0, eyes='wide'), 586, 338, 2); big(s, riva('rest', 1, nod=-6), 66, 338, 3); big(s, tau('rest', 1, nod=-6), 158, 340, 3); return done(flakes_(f32(s), 50, 8))


def chair_salute():
    """Up on the hatch he stands and salutes. Everybody is in, he says."""
    s = Stage(); X, Y = XY(); n = noise(480, 640, 90, 3, 5) - .5; s.a[:] = ramp(clip(Y / 360 + .14 * n), [(0, '141c48'), (.6, '3c5098'), (1, '8498d0')]); r = np.random.default_rng(5); f32(s); sky_door(s, 330, 306, 230, 64); big(s, col_('salute', 0), 330, 318, 2); snowy(s, 420, ('3c4c84', '8ca0d4', 'dce6fa'), 6, 4); return done(flakes_(f32(s), 70, 8))


def chair_never_gave_it_back():
    """From near by: a key for every door, and he has never given one of them back."""
    s = Stage(); X, Y = XY(); n = noise(480, 640, 90, 3, 5) - .5; s.a[:] = ramp(clip(Y / 360 + .14 * n), [(0, '1c2858'), (.6, '4c60a4'), (1, '94a8dc')]); f32(s); s.glow(330, 170, 420, 330, 'dce8ff', .22); f32(s); big(s, col_('idle', 0, lb=(30, 92), la=(-18, 62)), 300, 530, 4); return done(flakes_(f32(s), 60, 9))


def crowd_(s, call=False, y=0):
    """All of them in their socks round the table, and nobody has said a word."""
    F = [f for f in friends(call)]; tint = np.array([.92, .88, .90], np.float32)
    for im, x, y_, k, fl in sorted(F, key=lambda f: f[2]): big(s, im, x, y_ + y, k, fl, tint=tint); f32(s)
    big(s, prop(SP.skied, 1, yaw=0, k=1.), 320, 326 + y, 3); f32(s); big(s, emil_('stand', 1), 262, 232 + y, 2); big(s, gong('idle', 0, arms=1.), 0, -900, 1); f32(s)
    for x, y_ in ((66, 326), (138, 332), (508, 332), (578, 326)): big(s, lantern_(), x, y_ + y, 2); s.glow(x, y_ - 20 + y, 120, 100, 'ffc060', .36); f32(s)
    return s


def chair_he_looks_round():
    """He looks at the table, at the lanterns, at the trumpet, and at her, who is cold. Then he has made up his mind."""
    s = white(y=220, seed=12, dusk=True); s.glow(320, 230, 640, 260, 'ffc870', .28); f32(s)
    for im, x, y, k, fl in ((friends()[0][0], 36, 288, 2, False), (friends()[2][0], 112, 296, 2, False), (master(), 566, 300, 2, False), (friends()[4][0], 636, 306, 2, True)): big(s, im, x, y, k, fl, tint=DUSKY)
    f32(s); big(s, aunt('idle', 0), 316, 330, 1, tint=DUSKY); big(s, prop(SP.skied, 1, yaw=0), 204, 300, 2, tint=DUSKY); f32(s); [(big(s, lantern_(), x, y, 2), s.glow(x, y - 20, 120, 100, 'ffc060', .4), f32(s)) for x, y in ((72, 322), (266, 330), (524, 326))]; big(s, wi('idle', 0, turnh=18., brow=.8), 436, 344, 3); return done(f32(s))


# ---------------------------------------------------------------- the end

def slope(s, dusk=True):
    X, Y = XY(); n = noise(480, 640, 90, 3, 5) - .5; s.a[:] = ramp(clip(Y / 300 + .14 * n), [(0, '24347c'), (.6, '6880c0'), (1, 'dcd8f0')]); f32(s); r = np.random.default_rng(8); [s.a.__setitem__(np.abs(X - x) + np.abs(Y - y) < q, hx('fcf8ff')) for x, y, q in zip(r.uniform(0, 640, 50), r.uniform(0, 150, 50), r.uniform(2, 5, 50))]
    for a, b, P in ((70, .22, ('8094cc', 'b4c4ec', 'd8e4fa')), (150, .36, ('6478b8', 'a8bce8', 'f4f8ff'))): t = a + b * X + 5 * np.sin(X / 37); m = Y > t; s.a[m] = ramp(clip(1 - (Y - t) / 210 + .24 * n), [(0, P[0]), (.6, P[1]), (1, P[2])])[m]; s.a[m & (Y < t + 5)] = hx('fcfeff')
    return f32(s)


def chair_down_the_hill():
    """The hatch has flown open, and he goes downhill on it. He salutes all the way."""
    s = slope(Stage()); sky_door(s, 118, 40, 92, 30, True, 'neon'); sky_door(s, 520, 44, 92, 30, True, 'highbough'); X, Y = XY()
    for q in (0, 16): t = 192 + q + .36 * X; m = (np.abs(Y - t) < 3.4) & (X < 300); s.a[m] = hx('8ca0dc')
    f32(s); big(s, col_('rides', 0, tilt=-20), 360, 330, 2, True); r = np.random.default_rng(3); [s.a.__setitem__(np.hypot(X - x, Y - y) < q, hx('fcfeff')) for x, y, q in zip(r.uniform(180, 330, 26), r.uniform(200, 310, 26), r.uniform(3, 9, 26))]; return done(f32(s))


def chair_small_t():
    """In the snow lies the key. Somebody has scratched a very small letter into its grip."""
    s = Stage(); X, Y = XY(); n = noise(480, 640, 110, 4, 6) - .5; s.a[:] = ramp(clip(.78 + .5 * n - Y / 2400), [(0, '94a8dc'), (.5, 'ccdaf6'), (1, 'fafcff')]); f32(s); a = np.radians(-14); U, V = (X - 316) * np.cos(a) + (Y - 176) * np.sin(a), -(X - 316) * np.sin(a) + (Y - 176) * np.cos(a)
    k = lambda g: (np.hypot((U + 118) / (70 + g), V / (62 + g)) < 1) & (np.hypot((U + 118) / (34 - g), V / (28 - g)) > 1) | (np.abs(V) < 13 + g) & (U > -56) & (U < 190 + g) | (U > 118 - g) & (U < 142 + g) & (V > 0) & (V < 56 + g) | (U > 160 - g) & (U < 190 + g) & (V > 0) & (V < 48 + g); s.a[np.roll(k(12), (6, 4), (0, 1))] = hx('8ca0d8'); s.a[k(9)] = hx('fcfeff'); s.a[np.roll(k(2), (10, 6), (0, 1))] = hx('7488c4'); s.a[k(4)] = hx('4c2c1c'); m = k(0); s.a[m] = ramp(clip(.60 - V / 130 + .12 * n), [(0, '94602c'), (.5, 'dca84c'), (1, 'fce8a4')])[m]; q = m & (np.abs(np.hypot((U + 118) / 52, V / 45) - 1) < .06); s.a[q] = hx('a8742c')
    T = (np.abs(U + 118) < 11) & (np.abs(V + 52) < 2.6) | (np.abs(U + 118) < 2.6) & (V > -54) & (V < -30); s.a[T] = hx('5c3414'); f32(s); s.glow(230, 120, 200, 170, 'fff0c0', .24); return done(f32(s))


def final_bench(who, w=420, k_=1., doors=True):
    """The same bench again, and now there are stars above it and light from two open doors."""
    s = white(y=222, seed=9, dusk=True, stars=True)
    if doors: sky_door(s, 108, 40, 78, 26, True, 'neon'); sky_door(s, 540, 38, 78, 26, True, 'highbough')
    bench(s, 320, 316, w); [(big(s, im, x, y, k, fl, tint=np.array([1., .95, .98], np.float32)), f32(s)) for im, x, y, k, fl in who]; return s


def chair_other_half():
    """She does not know what to do with her paws. He holds one half out to her."""
    s = final_bench([(aunt('kind', 0), 210, 340, 2, False), (wi('offers', 0), 470, 340, 3, False)], 360, doors=False); return done(f32(s))


def chair_four_on_a_bench():
    """Four on one bench, and above them all the stars are back."""
    s = final_bench([(aunt('idle', 0), 472, 336, 2, True), (wi('sits', 0), 330, 338, 3, False), (tau('sit', 0, nod=-4), 196, 324, 3, False), (riva('sit', 0, nod=-4), 100, 322, 3, False)], 480); hopper_(s, 270, 330, 3); return done(f32(s))


def chair_one_shoe():
    """Below the bench he pulls back one shoe. She has seen the print before."""
    s = Stage(); X, Y = XY(); s.a[:] = ramp(clip(Y / 300), [(0, '1c2450'), (1, '4c609c')]); f32(s); snowy(s, 226, ('6c80bc', 'a8bce8', 'e8f0ff'), 5, 6); rect(s, 0, 88, 640, 108, '141a3c'); rect(s, 0, 30, 640, 88, 'c8945c'); rect(s, 0, 30, 640, 38, 'ecc08c'); rect(s, 0, 74, 640, 88, '94643c'); [rect(s, 0, y, 640, y + 2, 'b07c4c') for y in (50, 64)]; rect(s, 0, 0, 640, 30, '2c3468'); rect(s, 60, 100, 76, 236, '3c446c'); rect(s, 590, 100, 606, 236, '3c446c'); f32(s)
    hopper_(s, 500, 286, 6); boot(s, 118, 266, 1.1, True, True, 14, '7c90cc'); boot(s, 58, 308, 1.1, False, False, 10, '7c90cc'); big(s, wi('tucks', 0), 300, 330, 7)
    return done(f32(s))


def chair_cocoa():
    """She has kept a cup for them ever since. What is in it? Cocoa."""
    s = final_bench([(aunt('kind', 0), 220, 344, 2, False), (wi('sits', 0, brow=1.4), 470, 340, 3, False)], 460, doors=False); f32(s); s.glow(330, 210, 200, 170, 'ffc880', .30); f32(s); X, Y = XY(); x, y = 344, 226; s.a[np.hypot((X - x) / 40, (Y - y - 28) / 9) < 1] = hx('2c1c30'); s.a[np.hypot((X - x) / 37, (Y - y - 28) / 7) < 1] = hx('34a49c'); q = (np.abs(X - x) < 25 - (Y - y) * .12) & (Y > y - 14) & (Y < y + 28); s.a[(np.abs(X - x) < 28 - (Y - y) * .12) & (Y > y - 17) & (Y < y + 31)] = hx('2c1c30'); s.a[q] = hx('fcf4e0'); s.a[q & (X > x + 9)] = hx('d8c8c4'); s.a[np.hypot((X - x) / 22, (Y - y + 12) / 5.4) < 1] = hx('6c4030'); d = np.abs(np.hypot((X - x - 29) / 11, (Y - y - 4) / 12) - 1); s.a[(d < .34) & (X > x + 24)] = hx('fcf4e0'); steam(s, x, y - 20, 2, 4); return done(f32(s))


def chair_not_hungry():
    """He thought that Tau did not like cheese, and Tau thought that he was not hungry."""
    s = final_bench([(tau('sit', 0, nod=-6), 190, 330, 4, False), (wi('bread', 0), 420, 346, 3, False)], 460, doors=False); f32(s); paste(s, part('tinSandwich'), 262, 222, 1); return done(f32(s))


def chair_he_laughs():
    """And then he laughs. It is the first time that anybody has seen it."""
    s = white(y=250, seed=9, dusk=True, stars=True); s.a = blurred(s.a, 3); f32(s); s.glow(330, 170, 420, 360, 'ffd8a0', .34); f32(s); big(s, wi('laughs', 0), 322, 612, 6); return done(f32(s))


def chair_bad_at_staying():
    """The hatch stands open, and it is warm inside. He stops one step before it."""
    s = outside(1., 0, 0, 'day'); s.a = s.a * np.array((.70, .72, .96), np.float32); dents_(s, 30, (430, 610, 100, 280)); door(s); snowy(s, 316, ('5c70b0', 'a8b8e4', 'e8f0ff'), 5, 4); big(s, emil_('stand', 1), 336, 326, 3); f32(s); big(s, riva('rest', 1), 66, 340, 3); big(s, tau('rest', 1), 172, 342, 3); f32(s); big(s, wi('idle', 0, brow=1.4), 500, 342, 3); return done(f32(s))


def chair_little_roof():
    """A chair from the kitchen, and above it a small roof. It stands outside, because that is where he likes to be."""
    s = outside(1., 0, 0, 'day'); dents_(s, 24, (560, 630, 80, 200)); door(s); snowy(s, 316, ('7c90c8', 'c4d0ee', 'f8faff'), 5, 4); big(s, riva('rest', 1), 78, 340, 3); f32(s); big(s, chair_out('new'), 402, 336, 2); big(s, tau('rest', 1, nod=-10), 290, 342, 3); f32(s); X, Y = XY(); s.a[seg(X, Y, (320, 256), (338, 226)) < 5] = hx('241c34'); s.a[seg(X, Y, (320, 256), (338, 226)) < 3] = hx('e8b050'); s.a[seg(X, Y, (338, 226), (350, 206)) < 2.4] = hx('d8e0ec'); f32(s); big(s, wi('idle', 0, eyes='glad'), 506, 342, 3); return done(f32(s))


def chair_he_counts():
    """She lies across the step and cannot sleep, because somebody might be outside. Somebody is, and he counts them for her."""
    s = outside(0., 1., 0, 'night'); s.glow(320, 128, 150, 130, 'ffd070', .5); f32(s); snowy(s, 308, ('24346c', '5468a8', 'a4b8e8'), 5, 4); N_ = np.array([.70, .72, 1.], np.float32); X, Y = XY()
    big(s, aunt('down', 3, sleep=-1.), 190, 344, 2, tint=N_); f32(s); big(s, chair_out(True), 500, 338, 3, tint=N_); f32(s); big(s, wi('shut', 0, eyes='open', look_=-1.4), 502, 344, 3, tint=N_ * 1.1); return done(flakes_(f32(s), 40, 9))


def chair_knock():
    """In the morning it knocks. All of them lift their heads."""
    s = f32(kitchen(None, .40)); big(s, gong('sits', 0, eyes='wide'), 552, 336, 1); f32(s); big(s, riva('sit', 0, nod=-10), 116, 332, 3); big(s, tau('sit', 0, nod=-10), 226, 336, 3); f32(s); round_one(s, 336, 288, 150); big(s, emil_('stand', 0), 392, 284, 2, True); [bowl(s, x, y, .8, c) for x, y, c in ((250, 284, 'c04c58'), (310, 294, '34a49c'), (448, 286, 'd89c3c'))]; X, Y = XY()
    for a in (-.5, .1, .7): p = (34 + 0 * a, 120 + 60 * a); s.a[seg(X, Y, (14, 120 + 40 * a), (44, 120 + 74 * a)) < 3.4] = hx('fff4c8')
    return done(f32(s))


def chair_woolly_hat():
    """The chair is empty. No snow lies on it, only a woolly hat, and in front of it stands a tin."""
    s = outside(0., 1., 0, 'morning'); s.a = np.roll(s.a, -150, 1); f32(s); dents_(s, 26, (290, 420, 70, 250)); snowy(s, 300, ('8ca4d8', 'd0dcf4', 'ffffff'), 5, 4); s.glow(500, 60, 420, 300, 'ffe8c8', .3); f32(s); trail(s, [(640, 330), (600, 336), (550, 330)], 1.5, 1.6, 4); big(s, chair_out(True, True, True), 460, 344, 3); return done(f32(s))


def chair_two_hands():
    """She lays her own hand on the seat and waves to him, and he lays his beside it. The chair is still warm."""
    s = Stage(); X, Y = XY(); n = noise(480, 640, 60, 3, 6) - .5; s.a[:] = ramp(clip(.84 + .3 * n), [(0, '94a8dc'), (.6, 'd0dcf6'), (1, 'fafcff')]); q = lambda g: (np.abs(X - 320) < 236 + g - (300 - Y) * .10) & (Y > 60 - g) & (Y < 300 + g); s.a[np.roll(q(4), (12, 0), (0, 1))] *= .72; s.a[q(6)] = hx('5c3414'); m = q(0); s.a[m] = ramp(clip(.60 + .18 * n + .05 * np.sin(X / 9 + 3 * n)), [(0, 'b07828'), (.5, 'e4ac44'), (1, 'fcdc88')])[m]; s.a[m & (Y > 280)] = hx('b07828'); [s.a.__setitem__(m & (np.abs(X - x - (Y - 60) * s_) < 1.6), hx('c08c34')) for x, s_ in ((210, -.03), (430, .03))]; f32(s); s.glow(320, 180, 300, 190, 'ffa850', .40); f32(s)
    t = Stage(); t.a = s.a[:, ::-1].copy(); f32(t); palm(t, 300, 170, 1.45); s.a = t.a[:, ::-1].copy(); f32(s); palm(s, 392, 206, 1.45, TAUS, '4c74b0'); return done(f32(s))


def chair_logbook():
    s, pen = page(('One chair,', 'outside.', '', 'It was warm.'), size=11.4, seed=19, gap=36); pen([(170, 150), (170, 260)], 'a87848'); pen([(236, 150), (236, 260)], 'a87848'); pen([(170, 212), (246, 212), (250, 222), (166, 222), (170, 212)], 'a87848'); [pen([(170, y), (236, y)], 'a87848') for y in (166, 182)]; pen([(152, 128), (203, 94), (254, 128)]); pen([(162, 130), (203, 104), (244, 130)]); pen([(170, 150), (170, 126)], 'a87848'); pen([(236, 150), (236, 126)], 'a87848')
    pen([(186, 211), (186, 200), (194, 190), (212, 190), (220, 200), (220, 211)]); pen(ring_(203, 184, 6)); pen([(112, 262), (142, 260), (180, 264), (230, 260), (286, 263)]); return end_page(s)


def chair_invoice():
    """In the first new tin lies an envelope with a golden edge. The Baron reads it over breakfast, and he sits down."""
    s = f32(kitchen(None, .34)); im, ox, oy = story.baron('sit'); big(s, (im, ox, oy), 196, 300, 3); f32(s); table_edge(s, 284); X, Y = XY(); a = np.radians(5); U, V = (X - 452) * np.cos(a) + (Y - 168) * np.sin(a), -(X - 452) * np.sin(a) + (Y - 168) * np.cos(a); q = lambda g: (np.abs(U) < 126 + g) & (np.abs(V) < 104 + g); s.a[np.roll(q(3), (9, 8), (0, 1))] *= .6; s.a[q(4)] = hx('5c3c1c'); s.a[q(0)] = hx('e0ac40'); s.a[q(-6)] = hx('fff8e4'); [s.a.__setitem__(q(-14) & (np.abs(V - v) < 1), hx('e4d4b4')) for v in (-58,)]; f32(s); write(s, 'Invoice', 384, 98, 15, '7c5420', 5, k=2.8); write(s, 'For one', 366, 154, 12.6, '4c4468', 6, k=2.6); write(s, 'childhood.', 372, 184, 12.6, '4c4468', 7, k=2.6); write(s, 'To be paid', 362, 216, 9.4, '7c7490', 8, k=2.2); write(s, 'on arrival.', 360, 240, 9.4, '7c7490', 9, k=2.2); return done(f32(s))


SCENES = dict(chair_old_tin='die-alte-dose', chair_half_a_sandwich='ein-halbes-brot', chair_all_the_tins='alle-dosen', chair_cut_in_the_middle='in-der-mitte-durch', chair_dents='kleine-dellen', chair_corner='die-ecke', chair_it_fits='sie-passt', chair_silence='stille', chair_so_quietly='so-leise', chair_own_track='eigene-spur', chair_every_window='jedes-fenster', chair_our_kitchen='unsere-kueche', chair_foggy_window='beschlagen', chair_last_page='letzte-seite', chair_no_trumpet='ohne-trompete',
    chair_untied='aufgeknotet', chair_the_bench='die-bank', chair_steps_back='ein-schritt-zurueck', chair_shares_his_bread='teilt-sein-brot', chair_hatch_shut='klappe-zu', chair_salute='salutiert', chair_never_gave_it_back='nie-zurueckgegeben', chair_he_looks_round='er-sieht-sich-um', chair_down_the_hill='zu-tal', chair_small_t='ein-kleines-t', chair_other_half='die-andere-haelfte', chair_four_on_a_bench='vier-auf-einer-bank', chair_one_shoe='ein-schuh', chair_cocoa='kakao', chair_not_hungry='kein-hunger', chair_he_laughs='er-lacht',
    chair_bad_at_staying='schlecht-im-bleiben', chair_little_roof='kleines-dach', chair_he_counts='er-zaehlt', chair_knock='es-klopft', chair_woolly_hat='die-wollmuetze', chair_two_hands='zwei-haende', chair_logbook='logbuch', chair_invoice='die-rechnung')
NAMES = {n: n for n in SCENES}
