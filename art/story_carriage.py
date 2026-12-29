"""The stills of the twenty-sixth act: a night train in which it is too loud for nobody, a wall of fur in front of the engine, and a sentence that is whispered.

What counts lies above y 335. Nobody here is evil: he guards the sleep of forty-one people, and she counts them because one is missing."""
from story_bottle import *
import conductor, scene_train as T_, sleepers, squeakydoor
from galley import HOB, kitchen

story_evenfield.MATS |= {k: v for k, v in T_.TRAIN.items() if k not in story_evenfield.MATS}
GLYPHS.setdefault('W', (1.6, [[(0, 1.75), (.4, 0), (.78, 1.3), (1.15, 0), (1.55, 1.75)]])); GLYPHS.setdefault('Q', (1.3, [arc(.6, .9, .6, .9, 80, 440, 19), [(.74, .5), (1.24, -.12)]]))
BLUE = np.array([.80, .86, 1.04], np.float32)


def bat(an='idle', i=0, **kw): return foe(conductor, an, i, **kw)
def door(an='idle', i=0, **kw): return foe(squeakydoor, an, i, **kw)
def sleeper(k, an='idle', i=2, **kw): return foe(sleepers, an, i, kind=k, **kw)
def car4(show=None): return f32(place('carfour', rays=.3, show=show or NONE))
def car9(dark=False, show=None): return f32(place('carnine', rays=.3, show=show or NONE, **({'far': 'carnine_tunnel_far'} if dark else {})))


def night(low_=270, seed=5, far=True):
    s = Stage(); s.paint(night_far(), -40, 0); f32(s)
    if not far: s.a = s.a * .5 + hx('1c2860') * .5; f32(s)
    return snowy(s, low_, ('24346c', '4c60a4', '98aee0'), 6, seed)


def cars(s, x, y, n=3, lit=(), w=226, h=92, engine=True, dim=1., last=False):
    """The train from the side, its wheels at y. It goes to the left. lit: windows with light, as (car, window)."""
    yy, xx = grid(); X, Y = xx // 2 * 2 + 1., yy // 2 * 2 + 1.; a = s.a; put = lambda m, c: a.__setitem__(m, hx(c) * dim); box_ = lambda x0, y0, x1, y1, c: put((X > x0) & (X < x1) & (Y > y0) & (Y < y1), c)
    sm = (np.abs(Y - y - 2) < 7) & (X > x - 20); a[sm] = a[sm] * .55; box_(x - 40, y - 1, 700, y + 2, '1c2448')
    for i in range(n):
        x0 = x + i * (w + 8); x1 = x0 + w; eng = engine and i == 0; q = lambda m, r=14: np.maximum(np.abs(X - (x0 + x1) / 2) - w / 2 + r - m, 0) ** 2 + np.maximum(np.abs(Y - (y - 14 - h / 2)) - h / 2 + r - m, 0) ** 2 < r * r
        box_(x1 - 2, y - 26, x1 + 12, y - 20, '101638')
        for wx in ((26, 62, w - 62, w - 26) if not eng else (30, 72, 114, w - 34)): r = 13 if not eng or wx > 150 else 17; d = np.hypot(X - x0 - wx, Y - y + r - 1); put(d < r + 2, '0c1028'); put(d < r, '3c4878'); put(d < r * .45, 'c49a50')
        put(q(3), '0c1028'); m = q(0); a[m] = ramp(clip(1 - (Y - y + 14 + h) / h), [(0, '141c4c'), (.5, '24408c'), (1, '4c70b8')])[m] * dim; put(m & (np.abs(Y - y + 32) < 2.4), 'd8b060'); put(m & (np.abs(Y - y + h + 2) < 2), 'd8b060')
        for j in range(4 if eng else 5):
            wx = x0 + (74 if eng else 26) + j * (40 if not eng else 38); p = (np.abs(X - wx) < 13) & (np.abs(Y - y + h * .66) < 15); put((np.abs(X - wx) < 16) & (np.abs(Y - y + h * .66) < 18), '0c1028'); on = (i, j) in lit; put(p, 'ffdc90' if on else '1c2c64'); on or put(p & (np.abs((X - wx) * .8 + (Y - y + h * .66)) < 3), '3c5498')
            if on: f32(s); s.glow(wx, y - h * .66, 70, 60, 'ffd080', .34); f32(s); a = s.a
        top = y - 14 - h; n_ = 3 * np.sin(X / 13 + i); put((X > x0 + 4) & (X < x1 - 4) & (Y > top - 12 - 3 * np.sin((X - x0) / w * np.pi) + n_ * .5) & (Y < top + 3 + n_), 'dce8fc'); put((X > x0 + 4) & (X < x1 - 4) & (Y > top - 2 + n_) & (Y < top + 3 + n_), '98ace0')
        if eng:                                                               # its chimney wears a sock, so that it does not wake anybody
            box_(x0 + 26, top - 34, x0 + 54, top + 2, '0c1028'); [box_(x0 + 29, top - 34 + 9 * k, x0 + 51, top - 25 + 9 * k, ('b890cc', 'f0c860')[k % 2]) for k in range(4)]; put(np.hypot((X - x0 - 52) / 15, (Y - top + 38) / 9) < 1.16, '0c1028'); put(np.hypot((X - x0 - 50) / 14, (Y - top + 38) / 8) < 1, 'b890cc'); put(np.hypot(X - x0 - 66, Y - top + 35) < 6, 'fcf4e0')
            d = np.hypot(X - x0 - 2, Y - y + 50); put(d < 13, '0c1028'); put(d < 10, 'e0b050'); put(d < 7, 'fff0b8' if dim > .7 else '4c5c90'); box_(x0 - 14, y - 26, x0 + 8, y - 12, '3c4878')
    return f32(s)


def dark_train():
    """A night train without lights and without a whistle. Even the snow is louder."""
    s = night(262); cars(s, 222, 268, 2, ((1, 3),), dim=.80); drift_(s, 282, True, 8); big(s, riva('rest', 1), 56, 338, 3, tint=DUSK); big(s, tau('rest', 1, nod=-2), 142, 340, 3, tint=DUSK); return done(flakes_(f32(s), 90, 4))


def upside_down():
    """Somebody hangs from the rail with his head down and holds up a card."""
    s = car4(); big(s, bat('idle', 0, la=(-42, 66)), 420, 322, 2); f32(s); big(s, riva('rest', 1), 66, 340, 3); big(s, tau('rest', 1, nod=-6), 156, 340, 3); return done(f32(s))


def scarves():
    """The whole corridor is asleep, and every scarf goes up to the nose."""
    s = car4(); i, ox, oy = sleepers.bank(); big(s, (i, ox, oy), 356, 326, 3, tint=BLUE); f32(s); [big(s, sleeper(k), x, 320, 3, fl, tint=np.array([.94, .96, 1.02], np.float32)) for k, x, fl in ((1, 190, False), (0, 346, False), (2, 506, True))]; return done(f32(s))


def oiled_hinge():
    """One drop of oil. The door moves, and nobody hears anything."""
    s = car4(); s.glow(480, 170, 300, 300, 'ffd890', .16); f32(s); big(s, door('soft', 1), 456, 330, 2)
    can = lambda c: (c.hull((0, 7, 0), drum(7, 9, 20, 10), 'copper'), c.hull((0, 15.4, 0), drum(2, 6.4, 18, 9), 'gold'), c.tube([(0, 17, 0), (0, 21, 0), (13, 29, 0), (22, 27, 0)], [2, 1.5, 1], 'copper'), c.tube(bezier([(-9, 12, 0), (-18, 12, 0), (-17, 2, 0), (-9, 3, 0)], 9), [1.4], 'gold'))
    big(s, tau('rest', 1, nod=-4), 66, 340, 3); big(s, riva('rest', 1, nod=-6), 262, 340, 3); f32(s); big(s, made(60, 40, can, 0, 8, 6), 328, 252, 2); f32(s); yy, xx = grid(); d = np.hypot((xx - 376) / 5, (yy - 214) / 7); s.a[d < 1.3] = hx('3c2408'); s.a[d < 1] = hx('ffd048'); return done(f32(s))


def open_hand(s, cx, cy, pal, k=1., flip=1, mirror=1):
    """An open hand from behind, its fingers go up. flip -1: they go down."""
    yy, xx = grid(); X, Y = (xx - cx) / k * mirror, (yy - cy) / k * flip; d = np.hypot(X / 1.10, Y) - 38
    for x, y in ((-30, -92), (-9, -106), (13, -102), (33, -84)): d = np.minimum(d, seg(X, Y, (x * .7, y * .3), (x * 1.02, y)) - 11.5)
    d = np.minimum(d, seg(X, Y, (24, 16), (72, -14)) - 12); arm = np.where(Y > 16, np.abs(X) - 27 - (Y - 16) * .05, 99); q = np.minimum(d, arm); m = q < 0; h = 1 - np.exp(np.minimum(q, 0) / 10); g = np.gradient(h); v = clip(.46 + .16 * h + 3. * k * g[0] + 2. * k * g[1]); sh = (np.roll(q, 7, 0) < 1) & (q > 0); s.a[sh] *= .66; s.a[m] = ramp(v, pal)[m]; s.a[np.abs(q) < 1.7 / k] = hx('4c2028')
    for x, y in ((-30, -92), (-9, -106), (13, -102), (33, -84)): e = np.hypot((X - x * 1.03) / 6.4, (Y - y - 3) / 7.4) < 1; s.a[e & m] = s.a[e & m] * .4 + hx(pal[-1][1]) * .6
    return m


SKIN_R = [(0, '743c3c'), (.35, 'b06850'), (.6, 'e09c70'), (.85, 'fcccA0'), (1, 'ffecc8')]


def cushion(s, light=1.):
    """The seat at the window from above, with the hollow of whoever sat there."""
    yy, xx = grid(); n, f = noise(480, 640, 50, 3, 5) - .5, noise(480, 640, 4, 2, 6) - .5; d = np.hypot((xx - 330) / 250, (yy - 190) / 130); hollow = np.exp(-d ** 2 * 1.6); s.a[:] = ramp(clip(.66 - .34 * hollow + .5 * np.gradient(hollow)[0] * 60 + .10 * n + .13 * f - .0004 * yy), [(0, '102c44'), (.4, '1c5470'), (.7, '3c8ca4'), (1, '94d4d8')]) * light
    for x in range(-40, 700, 92): s.a[np.abs(xx - x - 14 * np.sin(yy / 110) - (x - 330) * .10 * hollow) < 2] *= .74
    for x, y in ((60, 60), (600, 60), (60, 300), (600, 300)): q = np.hypot(xx - x, yy - y); s.a[q < 13] = hx('102c44'); s.a[q < 10] = hx('3c8ca4'); s.a[(q < 10) & (yy < y - 2)] = hx('94d4d8')
    return f32(s)


def warm_cushion():
    """Her real hand lies on the cushion, and it is still warm there. No text."""
    s = Stage(); cushion(s, .82); s.glow(330, 190, 420, 300, 'ffb868', .30); f32(s); yy, xx = grid(); open_hand(s, 330, 196, SKIN_R, 1.18)
    for i, (y, c) in enumerate(((300, 'fcf4e0'), (318, 'fcf4e0'), (340, 'ac8440'), (372, 'ac8440'))): m = (np.abs(xx - 330) < 54 + 4 * i + 3 * np.sin(yy / 5)) & (yy > y) & (yy < y + 36); s.a[m] = ramp(clip(.86 - (xx - 270) / 170), [(0, '6c4c38'), (.6, c), (1, 'ffffff')])[m]
    m = (np.abs(np.abs(xx - 330) - 58) < 2) & (yy > 300); s.a[m] = hx('4c2028'); f32(s); s.vignette(); return low(f32(s), 350, 372)


def emergency_brake():
    """A jolt, and at the brake one sees only the black tip of a tail."""
    s = car9(True); s.a = clip(s.a * 1.5 + .02); f32(s); s.a = np.roll(s.a, 0, 0); yy, xx = grid(); X, Y = xx // 2 * 2 + 1., yy // 2 * 2 + 1.
    for x0, y0, x1, y1, c in ((408, 34, 520, 176, '101638'), (412, 38, 516, 172, '3c4878'), (412, 38, 516, 46, '7c8cc0'), (424, 54, 504, 160, '182050'), (456, 54, 472, 118, '8894ac'), (456, 54, 461, 118, 'c4d0dc')): rect(s, x0, y0, x1, y1, c)
    k = np.minimum(seg(X, Y, (464, 100), (464, 126)) - 7, seg(X, Y, (432, 134), (500, 122)) - 10); s.a[k < 4] = hx('3c2408'); m = k < 0; s.a[m] = ramp(clip(.9 - (Y - 104) / 44), [(0, 'a87418'), (.5, 'f0c040'), (1, 'fffcd0')])[m]; f32(s); s.glow(464, 128, 170, 150, 'ffd860', .34); f32(s)
    for a_ in range(200, 350, 25): m = seg(X, Y, (464 + 74 * np.cos(np.radians(a_)), 122 - 70 * np.sin(np.radians(a_))), (464 + 96 * np.cos(np.radians(a_)), 122 - 90 * np.sin(np.radians(a_)))) < 3; s.a[m] = hx('fff0a0')
    P = [(640, 330), (612, 262), (578, 206), (540, 164), (500, 136)]; d = np.minimum.reduce([seg(X, Y, a, b) - w for a, b, w in zip(P, P[1:], (26, 24, 21, 17))]); s.a[d < 3.4] = hx('24305c'); m = d < 0; s.a[m] = ramp(clip(.7 - (d + 24) / 40 + .12 * (noise(480, 640, 6, 2, 4) - .5)), [(0, '94a4d0'), (1, 'ffffff')])[m]; t = m & (X + Y * .2 < 572); s.a[t] = hx('1c1c30'); s.a[t & (d < -9)] = hx('3c3c58')
    for (x, y), c, a in (((60, 94), '8c5840', -20), ((206, 60), '2c7480', 24), ((336, 110), '6c4c84', -34)):
        u, v = (X - x) * np.cos(np.radians(a)) + (Y - y) * np.sin(np.radians(a)), -(X - x) * np.sin(np.radians(a)) + (Y - y) * np.cos(np.radians(a)); s.a[(np.abs(u) < 45) & (np.abs(v) < 27)] = hx('181428'); s.a[(np.abs(u) < 42) & (np.abs(v) < 24)] = hx(c); s.a[(np.abs(u) < 42) & (np.abs(v + 18) < 6)] = clip(hx(c) * 1.5); s.a[(np.abs(np.abs(u) - 24) < 4) & (np.abs(v) < 24)] = hx('d8a858'); s.a[(np.abs(u) < 13) & (np.abs(v + 31) < 4)] = hx('181428')
    f32(s)
    for x, y, l in ((20, 170, 90), (150, 210, 120), (296, 180, 80), (90, 268, 110), (250, 300, 90)): m = (np.abs(yy - y) < 2) & (xx > x) & (xx < x + l); s.a[m] = s.a[m] * .4 + hx('fff4d0') * .6
    return done(f32(s))


def aunt_and_train(pose, i=0, sparks=False, flip=False, shift=0, lit=(), **kw):
    s = night(276, 7); s.glow(470, 190, 400, 260, 'ffd890', .12); f32(s); cars(s, 290 + shift, 296, 2, lit); yy, xx = grid()
    if sparks:
        r = np.random.default_rng(8)
        for _ in range(70): a, d = r.uniform(2.2, 4.6), r.uniform(16, 130); X0, Y0 = r.choice((320, 362, 404)), 292; x, y = X0 - abs(np.cos(a)) * d * .4 + r.uniform(-14, 14), Y0 - abs(np.sin(a)) * d * 1.5; m = np.abs(xx - x) + np.abs(yy - y) < r.uniform(2, 5); s.a[m] = hx(('fff4c0', 'ffc850', 'ff9c38')[r.integers(3)])
        f32(s); s.glow(350, 200, 260, 300, 'ffb050', .30); f32(s)
    big(s, aunt(pose, i, **kw), 156, 336, 2, flip, tint=DUSK * (1.1, 1.06, 1.)); return drift_foot(s)


def drift_foot(s):
    yy, xx = grid(); top = 318 + 5 * np.sin(xx / 40) + 3 * np.sin(xx / 15); m = yy > top; s.a[m] = ramp(clip(1 - (yy - top) / 90), [(0, '4c60a4'), (1, 'a8bce8')])[m]; return f32(s)


def hold_the_train():
    """She holds the first car with both arms. Sparks fly over the roofs, and everybody is awake."""
    return done(flakes_(aunt_and_train('idle', 0, True, True, 20, [(0, j) for j in range(4)] + [(1, j) for j in range(5)], la=(-74, 66), lb=(-52, 40), rug=0., lean=-7, eyes='shut'), 40, 5))


def hand_on_mouth():
    """He takes a breath, and she puts her hand over his mouth before anything comes out."""
    s = night(292, 6); s.glow(330, 160, 460, 320, 'ffd890', .24); f32(s); big(s, tau('rest', 1, nod=-14), 372, 404, 5, tint=DUSK * 1.08); big(s, riva('rest', 1, nod=-4), 196, 404, 5, tint=DUSK * 1.08); f32(s); yy, xx = grid(); X, Y = xx // 5 * 5 + 2., yy // 5 * 5 + 2.
    q = np.minimum(seg(X, Y, (226, 268), (322, 262)) - 13, seg(X, Y, (322, 262), (392, 196)) - 12); s.a[q < 5] = hx('241428'); m = q < 0; s.a[m] = ramp(clip(.86 - (Y - (262 - np.maximum(X - 322, 0) * .94) + 14) / 34), [(0, '94683c'), (.5, 'd8a858'), (1, 'fce4a0')])[m]
    c = seg(X, Y, (386, 202), (394, 194)) - 16; s.a[c < 5] = hx('241428'); s.a[c < 0] = hx('fcf4e0'); s.a[(c < 0) & (X + Y > 596)] = hx('c8b8b0')                   # her sleeve, and out of it her real hand, flat over his mouth
    h = np.minimum(np.hypot((X - 411) / 1.1, Y - 176) - 13, np.minimum.reduce([seg(X, Y, (414, y), (436, y - 6)) - 5 for y in (168, 178, 186)])); s.a[h < 5] = hx('4c2028'); m = h < 0; s.a[m] = ramp(clip(1. - (Y - 156) / 44), [(0, 'b06850'), (.5, 'e09c70'), (1, 'fcccA0')])[m]; [s.a.__setitem__((np.abs(Y - y) < 2) & (X > 414) & (X < 440) & (h < 0), hx('b06850')) for y in (172, 182)]; return done(f32(s))


def whisper():
    """He goes quite close and says it very quietly. She bends down for it."""
    s = night(276, 7); s.glow(330, 200, 420, 300, 'ffd890', .22); f32(s); big(s, aunt('kind', 1, lean=7, tilt=12), 432, 338, 2, tint=DUSK * 1.12); f32(s); big(s, riva('rest', 1), 80, 338, 3, tint=DUSK * 1.05); big(s, tau('rest', 1, nod=-14), 236, 340, 3, tint=DUSK * 1.08); return done(flakes_(f32(s), 30, 6))


def paw_on_glass():
    """A paw on the pane from outside, and from inside somebody puts a hand against it. No text."""
    s = Stage(); yy, xx = grid(); X, Y = xx // 2 * 2 + 1., yy // 2 * 2 + 1.; s.a[:] = ramp(clip(yy / 340), [(0, '0c1440'), (.7, '3c549c'), (1, '8ca4dc')]); f32(s); flakes_(s, 90, 3); s.glow(330, 180, 460, 320, 'ffe0a0', .20); f32(s)
    n = noise(480, 640, 7, 2, 5) - .5; a = np.arctan2(Y - 190, X - 330); p = np.hypot((X - 330) / 128, (Y - 214) / 100) - 1 + .02 * np.sin(a * 21); toes = np.minimum.reduce([np.hypot((X - x) / 40, (Y - y) / 46) - 1 for x, y in ((220, 124), (290, 88), (370, 88), (440, 124))]) + .02 * np.sin(a * 40); q = np.minimum(p, toes); arm = (np.abs(X - 340) < 112) & (Y > 250); s.a[arm] = ramp(clip(.6 + .5 * n - (Y - 250) / 300), [(0, '7484b8'), (1, 'f0f4ff')])[arm]
    m = q < 0; s.a[np.abs(q) < .035] = hx('3c4c84'); s.a[m] = ramp(clip(.78 + .3 * n + .2 * q), [(0, '98a8d8'), (1, 'ffffff')])[m]
    for x, y, rx, ry in ((330, 226, 66, 46), (220, 126, 20, 24), (290, 92, 20, 24), (370, 92, 20, 24), (440, 126, 20, 24)): d = np.hypot((X - x) / rx, (Y - y) / ry); s.a[d < 1.08] = hx('5c5078'); s.a[d < 1] = ramp(clip(.7 - (Y - y) / ry * .3), [(0, '6c5c84'), (1, 'b0a0c0')])[d < 1]
    fog = np.exp(-((np.hypot((xx - 330) / 190, (yy - 190) / 150)) ** 4)); s.a = s.a * (1 - .22 * fog[..., None]) + hx('dce8fc') * .22 * fog[..., None]; f32(s); open_hand(s, 330, 238, [(0, '6c3c30'), (.35, '94583c'), (.6, 'c0845c'), (.85, 'e4b488'), (1, 'fce0b8')], .60)
    m = (np.abs(X - 330) < 25 + 2 * np.sin(Y / 4)) & (Y > 276); s.a[m] = ramp(clip(.8 - (X - 300) / 90), [(0, '4c2c5c'), (.6, 'a078b0'), (1, 'e0c4e8')])[m]; f32(s)
    for x0, y0, x1, y1, c in ((0, 0, 640, 14, 'c49a50'), (0, 0, 14, 480, 'c49a50'), (626, 0, 640, 480, 'c49a50'), (0, 326, 640, 340, 'c49a50'), (0, 14, 640, 18, '101c40'), (14, 0, 18, 326, '101c40'), (622, 0, 626, 326, '101c40'), (0, 340, 640, 480, '142050')): rect(s, x0, y0, x1, y1, c)
    g = (np.abs((xx * .8 + yy) - 230) < 16) & (yy < 326) & (yy > 18) & (xx > 18); s.a[g] = s.a[g] * .82 + .18; return low(f32(s), 340, 362)


def warm_hands():
    """She lets go of the car. This one has warm hands."""
    return done(flakes_(aunt_and_train('kind', 1, False, True, 64, ((0, 1), (0, 3), (1, 2))), 40, 6))


def wave():
    """He writes a card, and it takes a long time. Fourteen people and a trumpet are too many, but one can wave."""
    s = car9(); s.glow(420, 150, 380, 300, 'ffe0a0', .16); f32(s); big(s, bat('write', 1), 430, 322, 2); f32(s); big(s, riva('rest', 1), 66, 340, 3); big(s, tau('rest', 1, nod=-8), 156, 340, 3)
    def pad(c): c.hull((0, 9, 0), slab(8, 9, 1, .6), 'creamw'); c.hull((0, 18, .4), slab(8.4, 1.6, 1.6, .6), 'gold'); [c.tube([(-5, y, 1.4), (4 - y % 3, y, 1.4)], [.6], 'livery') for y in (5, 9, 13)]
    f32(s); big(s, made(24, 28, pad, -14, 8, 4), 226, 268, 2); return done(f32(s))


def locks_a_street():
    """He runs off with rattling keys. There is one more street on his way home."""
    s = night(268, 9); s.glow(560, 210, 300, 200, 'ffb868', .24); f32(s); yy, xx = grid(); X, Y = xx // 2 * 2 + 1., yy // 2 * 2 + 1.
    for x, w, h in ((470, 38, 78), (520, 30, 108), (566, 36, 88), (612, 34, 128)): m = (np.abs(X - x) < w / 2 + 6) & (Y > 268 - h) & (Y < 272); s.a[m] = hx('1c2454'); [s.a.__setitem__((np.abs(X - x - dx) < 3.4) & (np.abs(Y - 268 + h - dy) < 4), hx('ffd080')) for dx in (-9, 9) for dy in range(16, h - 6, 22)]
    f32(s); drift_(s, 270, True, 9); trail(s, [(60, 326), (180, 314), (270, 306)], 1., .8, 12, '4458a0'); big(s, lock('run', 0), 340, 330, 3, True, tint=DUSK * 1.05); f32(s)
    for i in range(3): m = (np.abs(yy - 210 - 26 * i) < 2) & (xx > 176 - 20 * (i % 2)) & (xx < 236 - 20 * (i % 2)); s.a[m] = s.a[m] * .4 + hx('dce8fc') * .6
    return done(flakes_(f32(s), 60, 4))


def two_on_thursday():
    """She stands at the pot and looks up from it at him, for a moment she stops stirring."""
    s = f32(kitchen(night(250).a, .42)); x, y = HOB
    def pot_(c): c.hull((0, 9, 0), drum(9, 15, 28), 'silver'); c.hull((0, 18.6, 0), drum(1.2, 16, 28), 'silver'); c.hull((0, 19.6, 0), drum(.3, 14, 26), 'copper'); [c.tube([(15 * q, 14, 0), (21 * q, 15, 0), (15 * q, 10, 0)], [1.6], 'gold') for q in (-1, 1)]; c.tube([(-3, 20, 0), (-15, 44, 0)], [1.5], 'planks')
    big(s, made(56, 60, pot_, 0, 10, 6), x, y + 8, 3); f32(s); big(s, riva('rest', 1, nod=4), 268, 340, 4); big(s, tau('rest', 1, nod=2), 548, 340, 4, True); f32(s); [pen_steam(s, x + d, y - 44) for d in (4, 30)]; return done(f32(s), (400, 220, 420, 280, 'ffa850', .20))


def logbook():
    s, pen = page(('One train,', 'and nobody', 'was cold.', '', 'We may wave', 'when it goes', 'past.'), size=12, seed=5)
    for i in range(3): x = 104 + 66 * i; pen([(x, 112), (x + 58, 112), (x + 58, 150), (x, 150), (x, 112)]); [pen(ring_(x + q, 155, 5)) for q in (12, 46)]; [pen([(x + 8 + 17 * j, 120), (x + 18 + 17 * j, 120), (x + 18 + 17 * j, 131), (x + 8 + 17 * j, 131), (x + 8 + 17 * j, 120)], 'a87848' if (i, j) == (1, 1) else '3c4c80', 1.4) for j in range(3)]
    pen([(98, 162), (304, 162)]); pen([(112, 112), (112, 94), (124, 94), (124, 112)]); pen(ring_(126, 90, 9, 5), 'a87848')
    pen(ring_(150, 216, 11)); pen([(150, 227), (150, 262), (138, 288)]); pen([(150, 262), (162, 288)]); pen([(150, 238), (132, 252)]); pen([(150, 238), (170, 222), (176, 204)]); [pen([(176 + d, 200), (176 + 1.6 * d, 192)]) for d in (-4, 0, 4)]; pen(ring_(150, 206, 15, 9, 3.14, 6.28))
    x = 236; pen(ring_(x, 226, 12)); [pen([(x + 9 * q, 218), (x + 15 * q, 204), (x + 3 * q, 214)]) for q in (-1, 1)]; pen([(x - 8, 236), (x - 12, 266), (x + 12, 266), (x + 8, 236)]); pen([(x + 9, 242), (x + 26, 230), (x + 30, 214)]); pen([(x - 9, 242), (x - 26, 250), (x - 34, 242)]); pen([(x - 48, 230), (x - 28, 230), (x - 28, 246), (x - 48, 246), (x - 48, 230)], 'a87848'); return end_page(s)


def round_table():
    """The seat at the window is empty. On the misted pane somebody has drawn a round table with a finger, with many heads round it, and one alone at the door."""
    s = Stage(); yy, xx = grid(); n = noise(480, 640, 60, 3, 4) - .5; s.a[:] = ramp(clip(yy / 330 + .10 * n), [(0, '141c50'), (.7, '3c5498'), (1, '7890cc')]); f32(s); flakes_(s, 60, 6); fog = clip(.62 + .5 * n)[..., None]; s.a = s.a * (1 - fog) + hx('a8b8e0') * fog * .92; f32(s); d = np.full(xx.shape, 99.)
    def ln(p, w=0.):
        nonlocal d
        for a, b in zip(p, p[1:]): d = np.minimum(d, seg(xx, yy, a, b) - w)
    cx, cy = 260, 178; ln(ring_(cx, cy, 96, 40, n=41)); [ln([(cx + x, cy + 38), (cx + x * 1.2, cy + 92)]) for x in (-44, 44)]
    for i in range(12):
        a = 2 * np.pi * i / 13 + 2.15; x, y = cx + 134 * np.cos(a), cy + 74 * np.sin(a); ln(ring_(x, y, 13, 14, n=17))
        if i % 3 == 1: ln([(x - 13, y - 9), (x - 6, y - 24), (x + 2, y - 13)])
        if i % 4 == 2: ln([(x - 17, y - 11), (x + 17, y - 11)])
        if i % 5 == 0: ln(ring_(x, y - 17, 5, 5, n=9))
    a = 2 * np.pi * 12 / 13 + 2.15; x, y = cx + 134 * np.cos(a), cy + 74 * np.sin(a); ln([(x - 13, y + 18), (x - 13, y - 14), (x + 13, y - 14)]); ln([(x - 13, y + 4), (x + 8, y + 4)])                                                 # the last chair is never finished
    ln([(494, 268), (494, 96), (566, 96), (566, 268)]); ln(ring_(556, 186, 3, n=9)); ln(ring_(530, 166, 14, 15, n=17)); ln([(530, 181), (530, 226), (518, 262)]); ln([(530, 226), (542, 262)]); ln([(530, 194), (514, 214)]); ln([(530, 194), (546, 214)]); ln([(462, 268), (590, 268)])
    m = d < 4.2; clear = ramp(clip(yy / 330), [(0, '101848'), (.7, '304888'), (1, '6c84c4')]); s.a[m] = clear[m]; e = (d >= 4.2) & (d < 6); s.a[e] = s.a[e] * .5 + hx('e8f0ff') * .5
    r = np.random.default_rng(3)
    for x, y, l in ((168, 214, 26), (330, 214, 34), (494, 268, 30), (566, 262, 18), (112, 200, 22)): m = (np.abs(xx - x - np.sin(yy / 5)) < 1.8) & (yy > y) & (yy < y + l); s.a[m] = clear[m]
    f32(s)
    for x0, y0, x1, y1, c in ((0, 0, 640, 14, 'a88040'), (0, 0, 14, 480, 'a88040'), (626, 0, 640, 480, 'a88040'), (0, 14, 640, 18, '101c40'), (14, 0, 18, 306, '101c40'), (622, 0, 626, 306, '101c40'), (0, 306, 640, 318, 'a88040')): rect(s, x0, y0, x1, y1, c)
    m = yy >= 318; s.a[m] = ramp(clip(1 - (yy - 318) / 120), [(0, '102c44'), (1, '3c8ca4')])[m]; f32(s); s.glow(60, 60, 260, 200, 'ffd890', .20); s.vignette(); return low(f32(s), 344, 366)


def timetable():
    """What hangs beside the hatch afterwards: a timetable, and in Emil's writing when it is quiet on board."""
    s = Stage(); s.a = np.zeros_like(s.a, dtype=np.float32) + hx('5c5a54'); yy, xx = grid(); f32(s); [s.a.__setitem__((yy > y) & (yy < y + 3), hx('444440')) for y in range(0, 220, 40)]; rect(s, 34, 22, 268, 200, '1c2c5c'); rect(s, 38, 26, 264, 196, 'f8ecd0'); rect(s, 38, 26, 264, 58, '24408c'); rect(s, 38, 58, 264, 61, 'd8b060')
    s.text('NIGHT TRAIN', 151, 36, 'fcf4e0', 2, None, True); [rect(s, 50, y, 252, y + 2, 'd4c4b0') for y in (82, 102, 122)]; [(rect(s, 54, y - 12, 100, y - 6, '8c8498'), rect(s, 118, y - 12, 180 - 9 * i, y - 6, 'b0a8b4'), rect(s, 206, y - 12, 240, y - 6, '8c8498')) for i, y in enumerate((82, 102, 122))]; f32(s)
    rect(s, 46, 134, 256, 190, 'fce8a0'); f32(s); write(s, 'Quiet between', 54, 160, 10.4, '3c4c80', 4, k=2.2); write(s, 'two and four', 54, 184, 10.4, '3c4c80', 5, k=2.2); [s.a.__setitem__(np.hypot(xx - x, yy - 32) < 4, hx('d8b060')) for x in (44, 258)]; f32(s); s.a = s.a[:220, :300]; return s



def paper_(lines, w, h, color, added=''):
    """A small card with handwriting. added: what somebody has written below it in a hand of their own."""
    s = Stage(); s.a = np.zeros_like(s.a, dtype=np.float32) + hx('5c4030'); rect(s, 2, 2, w - 2, h - 2, color); f32(s); [write(s, t, 14, 26 + 27 * i, 10, '3c3450', 3 + i, k=1.8) for i, t in enumerate(lines)]
    if added: rect(s, 10, h - 40, w - 10, h - 38, 'c8a888'); write(s, added, 40, h - 14, 13, '2c7480', 9, k=2.6)
    return np.dstack([s.a[:h, :w].clip(0, 1) * 255, np.full((h, w), 255.)])


def two_pillows():
    """One pillow for the head, and one for the noise."""
    im, ox, oy = sleeper(0); s = np.zeros((im.shape[0] + 10, im.shape[1] + 30, 4), np.uint8)
    def pil(c): c.blob((0, 9, 0), (8.6, 10.4, 4.4), 'creamw'); [c.blob((7 * a, 9 + 9 * b, 0), (2.8, 2.8, 2.4), 'creamw', new=False) for a in (-1, 1) for b in (-1, 1)]; c.tube([(-3, 1, 4), (-3, 17, 4)], [.8], 'livery'); c.tube([(3, 1, 4), (3, 17, 4)], [.8], 'livery')
    p = made(26, 26, pil, 0, 8, 3)[0]; top = np.argmax((im[..., 3] > 0).any(1))
    def lay_(a, x, y): m = a[..., 3] > 0; s[y:y + a.shape[0], x:x + a.shape[1]][m] = a[m]
    lay_(im, 15, 6); [lay_(np.rot90(p, k)[:, ::1].copy(), 15 + ox + d - 13, top + 14) for k, d in ((0, -17), (0, 17))]; return s


SCENES = dict(dark_train='zug-ohne-licht', upside_down='kopfueber', scarves='schals', oiled_hinge='ein-tropfen-oel', warm_cushion='warmes-polster', emergency_brake='notbremse', hold_the_train='sie-haelt-den-zug', hand_on_mouth='hand-auf-dem-mund', whisper='ganz-leise', paw_on_glass='pfote-an-der-scheibe', warm_hands='warme-haende', wave='winken', locks_a_street='eine-strasse', two_on_thursday='donnerstag', logbook='logbuch', round_table='runder-tisch')
NAMES = {'carriage_' + n: n for n in SCENES}
