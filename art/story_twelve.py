"""The stills of the fifty-seventh act: up the tower, one last minute, twelve calls and a Friday. The end of the seventh saga.

From twelve_a_line_of_gold on a line of gold runs over the old crack of his bowl, in every picture after it (golden())."""
from story_cherry import *
from story_rusk import _there_
import ambush, emil
import elevenfiftynine, keeper, mother, rushhour, scene_twelve as TW

for k_, v_ in TW.low.SEA.items(): story_evenfield.MATS.setdefault(k_, v_)
E = '1c1c3c'


def on_(p, b=0, kind=''): TW.low.SCRIPT = 'scene_twelve.py'; s = _there_(p, kind); return soft(s, b) if b else s
def keep_(an='idle', i=0): return foe(keeper, an, i)
def bare_(**kw): return keeper.draw(keeper.pose(bare=1, **kw))[0], keeper.OX, keeper.H - keeper.OY
def last_(an='idle', i=0): return foe(elevenfiftynine, an, i)
def sleeper_(i, t=0):
    """Somebody in a nightshirt."""
    return ambush.folk(('flour', 'wall', 'flour', 'wall')[i % 4], ('wall', 'flour', 'wall', 'flour')[i % 4], ('bark', 'flour', 'leather', 'straw' if 'straw' in ambush.MATS else 'bark')[i % 4], None, None, t=t), 38, 78


def dial_(s, x, y, r, gap=1., opened=False, k=1.):
    """The big clock, close by. gap: minutes until twelve. opened: its small door stands open."""
    X, Y = XY(); D = np.hypot(X - x, Y - y); f32(s); s.glow(x, y, r * 1.7, r * 1.7, 'ffe8a0', .30 * k); f32(s); s.a[D < r * 1.13] = hx(E); m = D < r * 1.11; s.a[m] = ramp(clip((X - x + Y - y) / (2.8 * r) + .5), [(0, 'fce8a8'), (.5, 'd0984c'), (1, '7c4c28')])[m]; s.a[D < r * 1.02] = hx('4c3428'); m = D < r; s.a[m] = ramp(clip(D / r), [(0, 'fffbe0'), (.7, 'fcecb4'), (1, 'ecc880')])[m]
    for i in range(60): a = i * np.pi / 30; q = i % 5 == 0; s.a[seg(X, Y, (x + r * (.80 if q else .89) * np.sin(a), y - r * (.80 if q else .89) * np.cos(a)), (x + r * .93 * np.sin(a), y - r * .93 * np.cos(a))) < r * (.020 if q else .007)] = hx('4c3860')
    w, h = r * .15, r * .22; yo = y + r * .50; rect(s, x - w - 4, yo - h - 4, x + w + 4, yo + h, '3c2838'); rect(s, x - w, yo - h, x + w, yo + h - 2, '141028' if opened else 'a86c3c'); rect(s, x - w - 10, yo + h - 2, x + w + 10, yo + h + 5, '3c2838')
    if opened: rect(s, x + w, yo - h - 2, x + w * 2.3, yo + h + 2, '3c2838'); rect(s, x + w + 3, yo - h + 1, x + w * 2.3 - 3, yo + h - 1, 'c88c50')
    else: rect(s, x - w, yo - h, x + w, yo - h + 4, 'e0a868'); ell_(s, x + w * .5, yo, 3, 3, 'fce080')
    for a, L, w_ in ((-gap * .5, .50, .036), (-6 * gap, .80, .024)):
        t = np.radians(a); c, d = np.sin(t), -np.cos(t); s.a[seg(X, Y, (x - c * r * .14, y - d * r * .14), (x + c * r * L * .8, y + d * r * L * .8)) < r * w_] = hx('241c40'); u = (X - x) * c + (Y - y) * d; v = np.abs((Y - y) * c - (X - x) * d); s.a[(u > r * L * .70) & (u < r * L * 1.10) & (v < (r * L * 1.10 - u) * .34)] = hx('241c40')
    ell_(s, x, y, r * .06, r * .06, '241c40'); ell_(s, x, y, r * .03, r * .03, 'fce080'); return f32(s)


def night_(s, a='141838', b='4c4c8c'):
    X, Y = XY(); s.a[:] = ramp(clip(Y / 330 + .1 * (noise(480, 640, 90, 3, 6) - .5)), [(0, a), (1, b)]); r = np.random.default_rng(4); [ell_(s, r.uniform(0, 640), r.uniform(0, 210), q, q, 'd8dcf8') for q in [1.2, 1.2, 2] * 16]; return f32(s)


def tower_(s, x, foot, k=1., gap=1., lit=True, r=34):
    """The clock tower of Midnight from outside."""
    B = lambda a, b, c, d, z: rect(s, x + a * k, foot + b * k, x + c * k, foot + d * k, z); B(-48, -250, 48, 0, E); B(-45, -247, 45, 0, '484880'); B(-45, -247, -30, 0, '6c6ca8'); B(30, -247, 45, 0, '34346c'); X, Y = XY(); f = foot - 248 * k; m = lambda g: (np.abs(X - x) < (Y - f + 74 * k) / (74 * k) * 58 * k + g) & (Y > f - 74 * k - g) & (Y < f + g); s.a[m(4)] = hx(E); s.a[m(0)] = hx('2c7070'); s.a[m(0) & (X < x - 4)] = hx('44948c'); B(-2, -340, 2, -320, E); B(-54, -252, 54, -244, E); B(-52, -250, 52, -246, 'b4b0dc')
    for i, y in enumerate((-130, -88, -46)): [B(a - 10, y - 24, a + 10, y, E) or B(a - 7, y - 21, a + 7, y, 'fce498' if lit else '242450') for a in (-20, 20)]
    return dial_(s, x, foot - 198 * k, r * k, gap, k=.8)


ROOF = ('5c4478', '3c5c84', '6c4c60', '447068')
HOUSES = [(60, 118, 96), (150, 86, 130), (232, 74, 100), (410, 78, 108), (492, 92, 136), (582, 112, 98)]


def town(s, lit=0, foot=336, k=1.):
    """Houses round the square. lit: how many windows have a light by now (of 24)."""
    X, Y = XY(); order = np.random.default_rng(8).permutation(24); n = 0
    for i, (x, w, h) in enumerate(HOUSES):
        rect(s, x - w / 2 - 3, foot - h, x + w / 2 + 3, foot, E); rect(s, x - w / 2, foot - h, x + w / 2, foot, ('585890', '646098', '505088')[i % 3]); rect(s, x - w / 2, foot - h, x - w / 2 + 8, foot, '7c78ac'); rh = w * .46; m = lambda g: (np.abs(X - x) < (Y - foot + h + rh) / rh * (w / 2 + 9) + g) & (Y > foot - h - rh - g) & (Y < foot - h + g + 2); s.a[m(3)] = hx(E); s.a[m(0)] = hx(ROOF[i % 4]); s.a[m(0) & (Y % 14 < 2)] *= .8
        for a in (-.24, .24):
            for y in (26, 62): on = order[n] < lit; n += 1; u = x + a * w; rect(s, u - 12, foot - h + y - 15, u + 12, foot - h + y + 13, E); rect(s, u - 9, foot - h + y - 12, u + 9, foot - h + y + 10, 'fce498' if on else '2c2c58'); rect(s, u - 1, foot - h + y - 12, u + 1, foot - h + y + 10, E if not on else 'b87c40'); on and s.glow(u, foot - h + y, 34, 34, 'ffdc90', .22); f32(s)
    return f32(s)


def ground_(s, y=330, a='6c6898', b='3c3868'): X, Y = XY(); m = Y > y; s.a[m] = ramp(clip((Y - y) / 90), [(0, a), (1, b)])[m]; [s.a.__setitem__((np.abs(Y - y - q) < 1.2), hx('302c58')) for q in (14, 38, 72, 116)]; return f32(s)


def golden(s, x, y, k=1.):
    """His bowl after this act: the dot stays, and gold runs over the old crack."""
    dotted(s, x, y, k, False); X, Y = XY(); P = [(x - 17 * k, y - 20.4 * k), (x - 19 * k, y - 17 * k), (x - 13 * k, y - 13 * k), (x - 17 * k, y - 7 * k), (x - 12 * k, y - 2 * k)]
    for r, c in ((1.15, 'a86c1c'), (.75, 'fcd468')): [s.a.__setitem__(seg(X, Y, p, q) < max(r * k, 1.), hx(c)) for p, q in zip(P, P[1:])]
    if k > 2: [s.a.__setitem__(seg(X, Y, (p[0] - .3 * k, p[1]), (q[0] - .3 * k, q[1])) < .28 * k, hx('fffbe0')) for p, q in zip(P, P[1:])]
    return f32(s)


# ---------------------------------------------------------------- up the tower

def twelve_raining_on_the_third_floor():
    """Midnight from far away. The tower shines out of all its windows at once."""
    s = night_(Stage()); X, Y = XY(); [s.a.__setitem__(Y > y + 12 * np.sin(X / 70 + p), hx(c)) for y, p, c in ((262, 0, '343868'), (296, 2, '282c58'))]; f32(s); town(s, 24, 330); s.glow(320, 190, 260, 240, 'ffe098', .24); f32(s); tower_(s, 320, 334); m = Y > 328; s.a[m] = ramp(clip((Y - 328) / 60), [(0, '484c80'), (1, '282c58')])[m]; f32(s); pic(s, keep_(), 540, 366, 2); pair(s, 76, 366, 2); return done(f32(s))


def twelve_stopped_it_once():
    """The big clock stands at one minute to twelve. He did not touch it today."""
    s = on_('rushhour', 4); dim(s, .86); dial_(s, 320, 150, 118); pic(s, keep_(), 520, 350, 3); return done(f32(pair(s, 74)))


def perched(s, x=206, y=356, k=4): pic(s, tn('rest', 1), x, y, k); return pic(s, bird('idle', 0), x - 27 * k, y - 25 * k, 2, True)


def twelve_never_looked_behind():
    """He sees the small bird on the shoulder."""
    s = on_('rushhour', 6); dim(s, .8); perched(s); pic(s, keep_(), 480, 362, 3); return done(f32(s))


def key_(s, x, y, k=1.):
    X, Y = XY(); P = [((-30, 0), (34, 0)), ((24, 0), (24, 14)), ((34, 0), (34, 16))]; q = np.hypot(X - x + 42 * k, Y - y); s.a[(q < 19 * k)] = hx('4c2c14'); [s.a.__setitem__(seg(X, Y, (x + a[0] * k, y + a[1] * k), (x + b[0] * k, y + b[1] * k)) < 6.4 * k, hx('4c2c14')) for a, b in P]; s.a[q < 15 * k] = hx('d8a034'); [s.a.__setitem__(seg(X, Y, (x + a[0] * k, y + a[1] * k), (x + b[0] * k, y + b[1] * k)) < 3.4 * k, hx('d8a034')) for a, b in P]; s.a[seg(X, Y, (x - 24 * k, y - 1.4 * k), (x + 32 * k, y - 1.4 * k)) < 1.2 * k] = hx('fff0b0'); s.a[q < 8 * k] = hx('4c2c14'); return f32(s)


def twelve_the_old_key():
    """He says nothing for a long time, and then he holds out the old key."""
    s = on_('rushhour', 8); dim(s, .66); s.glow(320, 200, 200, 150, 'ffe098', .5); f32(s); pic(s, tiny_(0), 160, 330, 4, True); pic(s, bare_(handN=(38, 50, 14), handF=(16, 30, -26), eyes='open'), 470, 356, 3); key_(s, 306, 206, 1.3); return done(f32(s))


def twelve_i_shall_listen():
    """The stairs go up, and every door has a weather of its own."""
    s = on_('lastminute'); pic(s, keep_(), 520, 346, 3); return done(f32(pair(s, 74)))


def twelve_mind_the_cake():
    """Suitcases, umbrellas and a cake go round under the big clock, and nobody gets to the small door."""
    s = on_('rushhour'); X, Y = XY(); f32(s); [s.a.__setitem__((np.abs(np.hypot((X - 430) / (142 + 20 * i), (Y - 210) / (112 + 14 * i)) - 1) < .014) & (np.sin(np.arctan2(Y - 210, X - 430) * 3 + i * 2) > .1), hx('fff0c8')) for i in range(3)]; f32(s); pic(s, foe(rushhour, 'raise', 1), 430, 336, 2); return done(f32(pair(s, 60)))


# ---------------------------------------------------------------- midnight

def small_heap(an='little', i=0): return foe(rushhour, an, i)


def twelve_both_came_at_once():
    """It is quite small now, and still a bit dizzy."""
    s = on_('rushhour', 0, 'near'); pic(s, small_heap('little', 0), 466, 342, 4); return done(f32(pair(s, 74)))


def twelve_a_step_with_an_umbrella():
    """It sits down on a step."""
    s = on_('lastminute', 7); dim(s, .8); X, Y = XY()
    for i in range(4): x, y = 60 + 150 * i, 330 - 48 * i; rect(s, x, y - 2, 640, 480, E); rect(s, x + 3, y + 1, 640, 480, ('545490', '5c5c98', '6464a0', '6c6ca8', '7474b0')[i]); rect(s, x + 3, y + 1, 640, y + 9, 'b4b0dc')
    f32(s); s.glow(330, 180, 200, 160, 'ffe8b0', .4); f32(s); pic(s, small_heap('little', 2), 300, 296, 4); return done(f32(s))


def twelve_a_nice_one():
    """She stands on tiptoe in front of the clock, and everybody looks at her."""
    s = on_('rushhour', 5, 'near'); dim(s, .84); dial_(s, 320, 146, 124, .6); s.glow(320, 200, 160, 180, 'ffe8b0', .4); f32(s); pic(s, last_('idle', 0), 320, 342, 2); pic(s, rn('rest', 1), 62, 350, 3); pic(s, tn('rest', 1), 164, 352, 3); pic(s, keep_(), 480, 350, 2); pic(s, fen('idle', 0), 580, 350, 2, False); return done(f32(s))


def twelve_the_hands_touch():
    """She bows. Her two hands touch, and she is gone."""
    s = on_('rushhour', 9, 'near'); dim(s, .5); s.glow(320, 180, 260, 220, 'ffe8b0', .6); f32(s); g = f32(Stage()); pic(s, last_('touch', 1), 320, 340, 2); X, Y = XY(); r = np.random.default_rng(5); m = noise(480, 640, 12, 2, 7) + (Y - 60) / 330; b = on_('rushhour', 9, 'near'); dim(b, .5); b.glow(320, 180, 260, 220, 'ffe8b0', .6); f32(b); q = m > 1.02; s.a[q] = b.a[q]
    for _ in range(70): y = r.uniform(170, 350); ell_(s, 320 + r.normal(0, 60), y, *(r.uniform(1.4, 4),) * 2, 'fff0b0')
    ray_(s, 316, 46, 12, 60, 12, 'fffbe0', k=.8); return done(f32(s))


def twelve_the_little_door_opens():
    """He comes all the way out and takes a breath."""
    s = on_('rushhour', 8); dim(s, .7); X, Y = XY(); s.a[np.hypot(X - 320, Y + 60) < 470] = hx('fcecb4'); s.a[np.abs(np.hypot(X - 320, Y + 60) - 466) < 5] = hx('8c5c34'); f32(s); rect(s, 214, 34, 426, 304, E); rect(s, 220, 40, 420, 300, 'a86c3c'); rect(s, 236, 56, 404, 300, '141028'); rect(s, 420, 26, 516, 312, E); rect(s, 425, 32, 511, 306, 'c88c50'); rect(s, 425, 32, 433, 306, 'ecbc80'); ell_(s, 500, 172, 6, 6, 'fce080'); rect(s, 190, 298, 520, 318, E); rect(s, 194, 302, 516, 314, 'd0984c'); f32(s); s.glow(300, 190, 160, 150, 'ffe8b0', .4); f32(s); pic(s, tiny_(1), 306, 302, 3); return done(f32(s))


def twelve_twelve():
    """Now he calls."""
    s = on_('rushhour', 6, 'twelve'); dim(s, .8); dial_(s, 320, 170, 146, 0., True, 1.4); pic(s, tiny_(1, mouth=1.), 316, 274, 2); X, Y = XY(); [s.a.__setitem__((np.abs(np.hypot(X - 306, Y - 208) - q) < 2.2) & (np.abs(Y - 208) < (306 - X) * .55), hx('b86c24')) for q in (52, 74, 96)]; return done(f32(s))


def lantern_(s, x, y, k=1.): ell_(s, x, y, 9 * k, 11 * k, E); ell_(s, x, y, 6.4 * k, 8.4 * k, 'fcd868'); rect(s, x - 5 * k, y - 14 * k, x + 5 * k, y - 9 * k, E); s.glow(x, y, 46 * k, 46 * k, 'ffd880', .34); return f32(s)


def twelve_lanterns():
    """Down in the square they all stand in their nightshirts and look up."""
    s = night_(Stage()); town(s, 3, 300); tower_(s, 320, 304, .92, 0.); ground_(s, 298)
    for i, x in enumerate((46, 118, 190, 262, 372, 444, 516, 594)): pic(s, sleeper_(i), x, 330 + 14 * (i % 2), 2, x > 320); lantern_(s, x + (26 if x < 320 else -26), 292 + 14 * (i % 2))
    return done(f32(s))


def twelve_lights_go_on():
    """With every call a light goes on in a window."""
    s = night_(Stage()); town(s, 14, 334); tower_(s, 320, 338, 1.04, 0.); X, Y = XY(); [s.a.__setitem__((np.abs(np.hypot(X - 320, Y - 144) - q) < 2) & (noise(480, 640, 26, 2, 3) > .42), hx('fce8b0')) for q in (74, 112, 156, 206)]; ground_(s, 332); return done(f32(s))


def twelve_one_claps():
    """It is quiet, and then one of them claps."""
    s = night_(Stage()); town(s, 24, 300); s.a = soft(s, 5).a; ground_(s, 298); s.glow(320, 200, 200, 170, 'ffe098', .34); f32(s)
    for i, x in enumerate((60, 150, 492, 584)): pic(s, sleeper_(i), x, 336, 2, x > 320)
    pic(s, bare_(handN=(30, 48, 7), handF=(30, 49, -5), eyes='shut', rise=.3), 330, 350, 3); ray_(s, 236, 206, 26, 48, 9, 'fffbe0', k=.9); return done(f32(s))


def twelve_you_call_beautifully():
    """On the roof, and one hook is empty."""
    s = night_(Stage(), '10142c', '54549c'); X, Y = XY(); ell_(s, 96, 74, 30, 30, 'f4f0dc'); s.glow(96, 74, 90, 90, 'e8ecfc', .25); f32(s); m = Y > 286 + .05 * np.abs(X - 320); s.a[m] = ramp(clip((Y - 286) / 80), [(0, '44948c'), (1, '1c5058')])[m]; s.a[m & ((Y % 18 < 2) | ((X + 16 * (Y // 18 % 2)) % 32 < 2))] *= .78; f32(s)
    [rect(s, x, 56, x + 10, 300, E) or rect(s, x + 3, 59, x + 7, 300, 'a8784c') for x in (190, 440)]; rect(s, 180, 56, 460, 68, E); rect(s, 183, 59, 457, 65, 'd0a070')
    for i in range(7): x = 208 + 36 * i; s.a[(np.abs(np.hypot(X - x, Y - 78) - 7) < 1.6) & (Y > 74)] = hx('d0d4ec'); (i != 3) and (ell_(s, x, 104, 14, 14, E), ell_(s, x, 104, 11.4, 11.4, 'fce8a8'), rect(s, x - 1, 96, x + 1, 105, E))
    f32(s); s.glow(320, 96, 60, 50, 'ffe8b0', .5); f32(s); pic(s, lady('talk', 0), 520, 336, 2); pic(s, tiny_(0), 226, 318, 3, True); return done(f32(s))


def twelve_going_to_bed():
    """The miller in front of the clock on the wall. It has got to twelve."""
    s = at_('millworks', b=6); dim(s, .62); dial_(s, 236, 136, 92, 0.); X, Y = XY(); m = lambda g: (np.abs(X - 236) < 26 + g) & (Y > 284 - g) & (Y < 302 + g); s.a[seg(X, Y, (236, 246), (236, 290)) < 3] = hx('c8984c'); ell_(s, 236, 296, 17, 17, E); ell_(s, 236, 296, 14, 14, 'fcd468'); f32(s); s.glow(430, 220, 190, 160, 'ffd890', .4); f32(s); pic(s, miller_(), 452, 352, 4, True); lantern_(s, 384, 262, 1.8); return done(f32(s))


# ---------------------------------------------------------------- friday

def twelve_by_itself():
    """It came off by itself. Under the page of Thursday there is another one."""
    s = galley_(.8, 5); s.glow(340, 190, 260, 180, 'fff0c0', .3); f32(s); pic(s, emil_('stand', 0), 190, 352, 5, True); rect(s, 356, 66, 536, 258, E); rect(s, 360, 70, 532, 254, 'fffaec'); rect(s, 360, 70, 532, 108, 'e0a040'); [ell_(s, x, 89, 5, 5, E) for x in (400, 492)]; f32(s); write(s, 'Friday', 384, 184, 20, '3c4c8c', 571, k=3.6); [rect(s, 384, y, 508, y + 3, 'd4c8b4') for y in (212, 228)]
    X, Y = XY(); c, d = np.cos(.3), np.sin(.3); u, v = (X - 304) * c + (Y - 168) * d, -(X - 304) * d + (Y - 168) * c; [s.a.__setitem__((np.abs(u) < 40 + g) & (np.abs(v) < 44 + g), hx(z)) for g, z in ((3, E), (0, 'e8dcc8'))]; s.a[(np.abs(u) < 40) & (v < -28) & (v > -44)] = hx('2c8c8c'); f32(s); write(s, 'Thursday', 274, 164, 8, '8c90b0', 572, k=1.1, tilt=.3); return done(f32(s))


HERS2 = ('141c30', '8ca0b8', 'e0ecf4'); SKIN2 = ('5c3424', 'e0ac7c', 'fcd4a4'); HIS2 = ('3c2018', '8c5838', 'c08458')


def finger_(s, pts, r, c):
    """Fingers as thick lines: a dark edge, the color and a light on top."""
    X, Y = XY(); [s.a.__setitem__(seg(X, Y, p, q) < r + g, hx(z)) for g, z in ((3, c[0]), (0, c[1])) for p, q in zip(pts, pts[1:])]; [s.a.__setitem__(seg(X, Y, (p[0], p[1] - r * .4), (q[0], q[1] - r * .4)) < r * .3, hx(c[2])) for p, q in zip(pts, pts[1:])]; return f32(s)


def twelve_may_i():
    """His bowl stands in its place, and she has a golden thread from the hand of the big clock."""
    s = galley_(.7, 4); pic(s, tn('rest', 1), 130, 318, 4); pic(s, rn('rest', 1), 506, 316, 4, True); table_edge(s, 296); dotted(s, 290, 344, 2.4); X, Y = XY(); t = np.linspace(0, 1, 50); P = np.stack([412 + 26 * np.sin(t * 9) * (1 - t * .4), 238 + 78 * t], 1)
    for r, c in ((3.6, 'a86c1c'), (1.8, 'fcd468')): [s.a.__setitem__(seg(X, Y, p, q) < r, hx(c)) for p, q in zip(P[:-1], P[1:])]
    s.glow(412, 276, 50, 60, 'ffe898', .4); return done(f32(s))


def twelve_a_line_of_gold():
    """The putty stays, and over the old crack runs a line of gold."""
    s = galley_(.6, 9); dim(s, .7); s.glow(320, 190, 260, 190, 'ffe8b0', .4); table_edge(s, 300); golden(s, 330, 336, 8.4); X, Y = XY(); finger_(s, [(-10, 330), (90, 262), (166, 204)], 15, SKIN2); finger_(s, [(-10, 290), (96, 214), (178, 186)], 13, SKIN2); [s.a.__setitem__(seg(X, Y, (182, 186), (188, 164)) < r, hx(c)) for r, c in ((4, 'a86c1c'), (2, 'fcd468'))]; ray_(s, 188, 162, 8, 34, 8, 'fffbe0', k=.9); return done(f32(s))


def twelve_there_it_is():
    """His thumb finds the place before he looks."""
    s = galley_(.7, 9); dim(s, .8); s.glow(330, 190, 260, 190, 'ffe8b0', .4); f32(s); golden(s, 340, 316, 7.6)
    [finger_(s, [(700, 250 + 20 * i), (590, 220 + 26 * i), (516 - 14 * i, 214 + 28 * i)], 15, HIS2) for i in range(4)]; finger_(s, [(-20, 300), (70, 262), (150, 214)], 26, HIS2); finger_(s, [(60, 268), (150, 216), (190, 186)], 19, HIS2); X, Y = XY(); ell_(s, 192, 183, 11, 9, 'e0a878'); ell_(s, 190, 180, 6, 4, 'fcd8b0')
    [finger_(s, [(-20, 340 + 10 * i), (120, 312 + 12 * i), (212 + 8 * i, 306 + 14 * i)], 13, HIS2) for i in range(2)]; return done(f32(s))


def twelve_seventeen_bowls():
    """Seventeen bowls, and at the end of the table a bowl with a goldfish."""
    s = galley_(.9, 3); C_ = ('c88c44', '6c98c8', 'c080b0', '7cb070', 'd8a848')
    P = [(sleeper_(1), 44, 1), (foe(mother, 'idle', 0), 112, 1), (foe(fenna_(), 'idle', 0), 180, 1), (tn('rest', 1), 246, 2), (rn('rest', 1), 330, 2), (captain_('idle' if 'idle' in oldcaptain_() else 'tired', 0), 408, 1), (miller_(), 470, 1)]
    for q, x, k in P: pic(s, q, x, 252, k + (k == 1 and q[0].shape[0] < 110), x > 290)
    pic(s, emil_('stand', 0), 532, 250, 2, True); table_edge(s, 244)
    n = 0
    for y, k, xs in ((280, .74, np.linspace(36, 500, 9)), (332, 1.02, np.linspace(40, 496, 8))):
        for x in xs: golden(s, x, y, k) if n == 3 else bowl(s, x, y, k, C_[n % 5]); n += 1
    pic(s, lady('idle', 0), 590, 332, 1); return done(f32(s))


def fenna_(): import fenna; return fenna
def oldcaptain_(): import oldcaptain; return oldcaptain.younger()


def twelve_miss_them_a_bit():
    """The two of them at the stove. There is one Thursday next week."""
    s = galley_(.8, 1); pic(s, tn('rest', 1), 236, 350, 4); pic(s, rn('rest', 1), 560, 348, 4, True); return done(f32(s))


def twelve_one_minute_twice():
    """If you could have one minute twice, which one would you take?"""
    s = galley_(.7, 6); s.glow(320, 200, 240, 170, 'ffe8b0', .3); f32(s); pic(s, emil_('idle', 0), 320, 336, 5, True); table_edge(s, 304); golden(s, 150, 352, 1.7); bowl(s, 486, 352, 1.7, 'c88c44'); return done(f32(s))


def shaker_(s, x, y, k=1.): B = lambda a, b, c, d, z: rect(s, x + a * k, y + b * k, x + c * k, y + d * k, z); B(-12, -34, 12, 0, E); B(-9, -31, 9, -3, 'f8fcff'); B(3, -31, 9, -3, 'b4c8dc'); ell_(s, x, y - 35 * k, 12 * k, 9 * k, E); ell_(s, x, y - 35 * k, 9 * k, 6.4 * k, '94a8c0'); return f32(s)


def twelve_more_salt():
    """Only the soup on that first morning. She was just turning round to get the salt."""
    s = galley_(.7, 5); pic(s, tn('rest', 1), 124, 318, 4); pic(s, rn('rest', 1), 520, 316, 4, True); pic(s, emil_('stand', 0), 316, 320, 3); table_edge(s, 296); golden(s, 214, 348, 1.9); bowl(s, 432, 348, 1.9, 'c88c44'); shaker_(s, 322, 344, 1.4); return done(f32(s))


def twelve_logbook():
    """It is Friday. Nobody is missing anything."""
    s = paper_(Stage()); s.a = s.a * .95; f32(s); [write(s, t, 84, 104 + 54 * i, 11, '3c4c8c', 580 + i, k=2.2) for i, t in enumerate(('It is Friday.', 'Nobody is missing anything.'))]; [bowl(s, 400 + 26 * i, 306, .7, c) for i, c in enumerate(('c88c44', '6c98c8', 'c080b0', '7cb070', 'd8a848'))]; golden(s, 548, 306, 1.); return end_page(f32(s))


def twelve_seven_courses():
    """Night, and everything is tidy. A hand pushes a card on heavy paper under the door. Only the hand is seen."""
    s = Stage(); X, Y = XY(); s.a[:] = ramp(clip(Y / 230 + .08 * (noise(480, 640, 70, 3, 12) - .5)), [(0, '1c2040'), (1, '343860')]); rect(s, 96, 0, 544, 226, '0c1024'); rect(s, 106, 0, 534, 218, '54405c'); rect(s, 106, 0, 114, 218, '7c6480'); [rect(s, x, 0, x + 4, 218, '3c2c48') for x in (210, 318, 426)]; rect(s, 106, 150, 534, 172, '3c2c48'); rect(s, 106, 153, 534, 167, '6c5470')
    m = Y > 246; s.a[m] = ramp(clip((Y - 246) / 180), [(0, '4c4468'), (1, '242444')])[m]; [s.a.__setitem__(m & (np.abs(X - 320 - (q * (Y - 60))) < 1.6), hx('242444')) for q in np.arange(-3, 3.2, .5)]; rect(s, 96, 218, 544, 246, 'f4c878'); rect(s, 96, 218, 544, 222, '0c1024'); q = (Y > 246) & (Y < 330) & (np.abs(X - 320) < 226 + (Y - 246) * .7); s.a[q] = clip(s.a[q] + hx('f4c878') * (.44 * (1 - (Y - 246) / 84))[q][:, None]); f32(s)
    c, d = np.cos(-.07), np.sin(-.07); u, v = (X - 316) * c + (Y - 306) * d, -(X - 316) * d + (Y - 306) * c; [s.a.__setitem__((np.abs(u) < 160 + g) & (np.abs(v) < 38 + g), hx(z)) for g, z in ((4, '0c1024'), (0, 'fff8e8'))]; s.a[(np.abs(u) < 154) & (np.abs(v) < 32) & ~((np.abs(u) < 151) & (np.abs(v) < 29))] = hx('d0a048'); f32(s); write(s, 'Seven courses.', 206, 296, 10, '3c2c48', 590, k=1.5, tilt=-.07); write(s, 'Tonight, for one guest.', 184, 327, 10, '3c2c48', 591, k=1.25, tilt=-.07)
    H_ = ('2c1c30', '94748c', 'c4a4b0'); [finger_(s, [(306 + 25 * i, 226), (300 + 27 * i, 262 + 6 * (i in (1, 2)))], 10.4, H_) for i in range(4)]; rect(s, 280, 206, 410, 218, '54405c'); rect(s, 96, 218, 544, 222, '0c1024'); f32(s); s.vignette(); return low(f32(s))


def salt_(x):
    """The empty galley of the first evening, at night, and the salt beside the pot."""
    from story_jar import old_kitchen, potlid
    import twelvebits
    s = old_kitchen(); dim(s, .62); s.glow(300, 280, 220, 150, 'ffc878', .3); f32(s); potlid(s, 320, 294, .5); pic(s, (twelvebits.oldsalt({})[0], 13, 35), x, 300, 2); return done(f32(s))


def twelve_old_kitchen():
    return salt_(412)


def twelve_salt_moved():
    """Now it stands on the left, where it has always stood."""
    return salt_(228)


ORDER = 'raining_on_the_third_floor:regen-im-dritten-stock stopped_it_once:einmal-angehalten never_looked_behind:nie-dahinter-geschaut the_old_key:der-alte-schluessel i_shall_listen:ich-werde-zuhoeren mind_the_cake:vorsicht-torte both_came_at_once:beide-auf-einmal a_step_with_an_umbrella:eine-stufe-mit-schirm a_nice_one:eine-schoene the_hands_touch:die-zeiger the_little_door_opens:das-tuerchen twelve:zwoelf lanterns:laternen lights_go_on:lichter one_claps:einer-klatscht you_call_beautifully:schoen-gerufen going_to_bed:ins-bett by_itself:von-selbst may_i:darf-ich a_line_of_gold:eine-linie-aus-gold there_it_is:da-ist-sie seventeen_bowls:siebzehn-schuesseln miss_them_a_bit:ein-bisschen-vermissen one_minute_twice:eine-minute-zweimal more_salt:mehr-salz logbook:logbuch seven_courses:sieben-gaenge old_kitchen:alte-kueche salt_moved:salz-links'
SCENES = {f'twelve_{a}': b for a, b in (q.split(':') for q in ORDER.split())}
NAMES = {n: n for n in SCENES}


if __name__ == '__main__':
    import sys
    for n in sys.argv[1:] or SCENES: globals()[n]().save(NAMES[n])
