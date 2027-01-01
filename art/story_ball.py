"""The stills of the thirty-sixth act: a ball at which nobody has a name, only a price on the back.

The hall glows, and the one who is worth nothing stands in the middle of it. Nobody explains the zero here, and nobody consoles."""
from story_piggy import *
from story_bill import _I, _curve
from PIL import Image as _P
import raster, bidder, canape, chandelierarm, costume212, dancecard, grandma, hat, map_favours as MF, monkey, mrtare, rabbit, scene_ball as SA, usher, wallflower, minihopper

story_evenfield.MATS |= {k: v for k, v in SA.low.SEA.items() if k not in story_evenfield.MATS}
for m_ in (bidder, canape, chandelierarm, dancecard, grandma, hat, wallflower): story_evenfield.MATS |= {k: v for k, v in m_.MATS.items() if k not in story_evenfield.MATS}
NIGHT_ = np.array([.84, .84, 1.], np.float32)
def hall(show=NONE): return f32(place('cheapfloor', rays=.4, far='cheapfloor_far', show=show))
def upstairs(empty=False, show=NONE): return f32(place('gallery', rays=0 if empty else .4, far='gallery_empty_far' if empty else 'gallery_far', show=show))
def lady(an='idle', i=0, **kw): return foe(grandma, an, i, **kw)


def leaned(im, a):
    """A figure that bows: turned about its feet. a: degrees, forward to the left."""
    p, ox, oy = im; F = getattr(p, 'F', 1); h, w = p.shape[:2]; q = np.zeros((h + 80 * F, w + 120 * F, 4), np.uint8); q[60 * F:60 * F + h, 60 * F:60 * F + w] = p; t = _P.fromarray(q).rotate(a, _P.NEAREST, center=((60 + ox) * F, (60 + oy) * F)); return raster.painted(np.array(t), F), 60 + ox, 60 + oy


def price(s, x, y, text, k=1., a=0.):
    """The tag on a back. text: '0' or '90,000'."""
    w = (len(text) * 9 + 14) * k; X, Y = XY(); r = np.radians(a); U, V = (X - x) * np.cos(r) + (Y - y) * np.sin(r), -(X - x) * np.sin(r) + (Y - y) * np.cos(r); m = lambda g: (np.abs(U) < w / 2 + g) & (np.abs(V) < 13 * k + g); s.a[m(2)] = hx('4c3040'); s.a[m(0)] = hx('fff4d8'); s.a[m(0) & (V > 10 * k)] = hx('dcc49c'); s.a[np.hypot(U, V + 9.6 * k) < 1.6 * k] = hx('4c3040'); f32(s); s.a = s.a.astype(np.float32)
    F = SB.FONT | {',': [0, 0, 0, 2, 2]}; q = 2 * max(1, round(1.1 * k)); x0 = 2 * round((x - (len(text) * 4 - 1) * q / 2) / 2); y0 = 2 * round((y - 2.5 * q) / 2); [rect(s, x0 + (i * 4 + b) * q, y0 + j * q, x0 + (i * 4 + b + 1) * q, y0 + (j + 1) * q, '3c3068') for i, ch in enumerate(text) for j, row in enumerate(F[ch]) for b in range(3) if row >> (2 - b) & 1]; return f32(s)


# ---------------------------------------------------------------- outside

_HALL = []
def hall_hangs(turn=0.):
    """The hall from outside, seen from the front."""
    if not _HALL: keep = MF.PITCH; MF.PITCH = 7; _HALL.append(MF.hall_()); MF.PITCH = keep
    return leaned(_HALL[0], turn) if turn else _HALL[0]


def dusk():
    s = Stage(); X, Y = XY(); n = noise(480, 640, 130, 3, 5) - .5; s.a[:] = ramp(clip(Y / 400 + .22 * n), [(0, '2c2c64'), (.45, '6c5490'), (.8, 'd08c9c'), (1, 'f4c8a4')]); r = np.random.default_rng(8); [rect(s, a, b, a + 2, b + 2, 'e4dcfc') for a, b in zip(r.integers(0, 636, 40), r.integers(0, 180, 40))]; return f32(s)


def branch_(s, y=74):
    X, Y = XY(); n, f = noise(480, 640, 50, 3, 4) - .5, noise(480, 640, 6, 2, 5) - .5; e = y + 14 * np.sin(X / 170 + .6); h = 24 - X / 60; m = np.abs(Y - e) < h; s.a[m] = ramp(clip(.52 - (Y - e) / (2.6 * h) + .3 * n + .2 * f), [(0, '241c38'), (.5, '5c4054'), (1, 'b08474')])[m]; f32(s)
    for x, dy, a in ((40, -20, 60), (150, 26, 44), (520, -22, 58), (610, 14, 50)): q = np.hypot((X - x) / a, (Y - y - dy) / (a * .5)) + .3 * f < 1; s.a[q] = ramp(clip(.6 - (Y - y - dy) / a + .4 * f), [(0, '4c5438'), (.6, '9c9444'), (1, 'e4cc6c')])[q]
    return f32(s)


def ball_not_my_money():
    """She gives him his coins back. It was her pleasure, and he does not know what that costs."""
    s = hall(); pic(s, foe(wallflower, 'idle', 0, la=(-52, 54), eyes='glad'), 472, 344, 2); pic(s, baron('reach'), 262, 344, 3, True); X, Y = XY()
    for x, y in ((348, 228), (364, 222), (356, 214)):
        for r, c in ((10, '5c3414'), (8, 'e0ac40'), (4.6, 'fce08c')): s.a[np.hypot(X - x, (Y - y) * 1.3) < r] = hx(c)
    return done(f32(s))


def ball_three_roots():
    """On the way up. Behind them she still turns by herself."""
    s = hall(); s.a = blurred(s.a, 2); f32(s); pic(s, foe(wallflower, 'dances', 2), 500, 338, 2); pic(s, tau('rest', 1, nod=6), 120, 348, 4); pic(s, riva('rest', 1), 296, 348, 4); return done(f32(s))


def plan(step=1):
    """The plan on the wall: a list, a lock, and a mouth that is large enough. In every drawing stands the one who drew it, and he grows."""
    s = Stage(); X, Y = XY(); n = noise(480, 640, 90, 3, 5) - .5; s.a[:] = ramp(clip(.60 + .24 * n - Y / 1200), [(0, '54746c'), (.6, '94b49c'), (1, 'd0dcb8')]); s.a[np.floor(X / 80) % 2 == 0] *= .95; f32(s); s.glow(320, 90, 360, 260, 'ffe8b0', .30); f32(s); pen = lambda pts, w=1.8, c='3c4c80': [s.a.__setitem__(seg(X, Y, p, r) < w, hx(c)) for p, r in zip(pts, pts[1:])]
    big_ = {1: .8, 2: 1.35, 3: 2.1}[step]
    for i, (x, y, w, h, a) in enumerate(((122, 158, 86, 104, -3), (320, 150, 92, 112, 2), (520, 160, 88, 104, -2))):
        t = np.radians(a); U, V = (X - x) * np.cos(t) + (Y - y) * np.sin(t), -(X - x) * np.sin(t) + (Y - y) * np.cos(t); m = (np.abs(U) < w) & (np.abs(V) < h); s.a[np.roll(m, (8, 6), (0, 1))] *= .82; s.a[(np.abs(U) < w + 2) & (np.abs(V) < h + 2)] = hx('7c6458'); s.a[m] = ramp(clip(.75 + .3 * n), [(0, 'ecdcb8'), (1, 'fffdf4')])[m]; s.a[np.hypot(X - x, Y - y + h - 10) < 6] = hx(('7c4c98', '3c8c90', 'e0ac40')[i]); f32(s)
    pen([(66, 96), (150, 92), (154, 172), (70, 176), (66, 96)]); [pen([(80, 112 + 15 * i), (118 + 7 * (i % 3), 111 + 15 * i)], 1.6, '8c7cac') for i in range(4)]                                       # the list
    pen([(282, 122), (358, 120), (360, 180), (284, 182), (282, 122)], 2); pen([(298, 121), (298, 92), (320, 78), (342, 92), (342, 120)], 2); pen(ring_(321, 146, 6, 6), 2); pen([(321, 152), (321, 168)], 2)                       # the lock
    pen([(464, 128), (516, 104), (578, 116), (586, 146), (560, 176), (480, 172), (464, 128)], 2); pen([(476, 144), (566, 142)], 1.6); pen(ring_(552, 124, 4, 4), 1.6)                                                               # the mouth
    for x, y in ((172, 246), (270, 250), (474, 248)):                                                                                                                                                                              # and he himself, with a crown of three feathers
        k = big_; P = lambda q: [(x + a * k, y - b * k) for a, b in q]; pen(P([(-9, 0), (-13, 14), (-6, 26), (6, 26), (13, 14), (9, 0), (-9, 0)]), 1.8, '6c3c98'); pen([(x + 7 * k * np.cos(q), y - 33 * k - 7 * k * np.sin(q)) for q in np.linspace(0, 6.4, 16)], 1.8, '6c3c98'); pen(P([(6, 34), (15, 31), (6, 30)]), 1.8, 'c88c20'); [pen(P([(d, 40), (d * 1.6, 47)]), 1.6, '6c3c98') for d in (-3, 0, 3)]; pen(P([(-12, 16), (-20, 22 + 8 * (k > 1))]), 1.8, '6c3c98'); pen(P([(12, 16), (20, 24)]), 1.8, '6c3c98'); s.a[np.hypot(X - x - 2 * k, Y - y + 34 * k) < 1.6] = hx('3c4c80')
    return done(f32(s))


def ball_plan_on_the_wall():
    """Three drawings, and in every one stands a small baron."""
    return plan(1)
def ball_plan_2():
    """After the first favor he has become larger. Nobody mentions it."""
    return plan(2)
def ball_plan_3():
    """After the second he hardly fits onto the sheet."""
    return plan(3)


def ball_one_branch():
    """A hall hangs on one branch, and it swings in time."""
    s = dusk(); branch_(s); X, Y = XY(); s.glow(330, 230, 330, 170, 'ffd890', .40); f32(s); pic(s, hall_hangs(4), 322, 322, 3)
    for r in (0, 1):
        for sx in (-1, 1): s.a[(np.abs(np.hypot(X - 322, Y - 60) - 268 - 12 * r) < 1.6) & (np.abs(X - 322 - sx * (160 + 8 * r)) < 26)] = hx('fce8c0')
    pic(s, baron('reach'), 566, 350, 1); pic(s, tau('rest', 1, nod=-10), 72, 352, 2); pic(s, riva('rest', 1, nod=-10), 24, 350, 2); return done(f32(s))


def ball_tag_on_the_back():
    """At the door everybody gets a tag on the back. Nobody is told what is on it."""
    s = hall(); pic(s, foe(usher, 'raise', 1), 88, 344, 2, True); pic(s, tau('rest', 1), 250, 344, 3); price_back(s, 196, 270); pic(s, riva('rest', 1, nod=4), 410, 342, 3); pic(s, baron('watch'), 556, 344, 3); return done(f32(s))


def price_back(s, x, y):
    """A tag from the side: one sees that there is one, and not what it says."""
    X, Y = XY(); u = X - x - .2 * (Y - y); m = lambda g: (np.abs(u) < 5 + g) & (np.abs(Y - y) < 20 + g); s.a[m(2)] = hx('4c3040'); s.a[m(0)] = hx('fff4d8'); s.a[m(0) & (u < -1)] = hx('dcc49c'); return f32(s)


def crowd(s, L, y=330):
    for im, x, fl, a in L: pic(s, leaned(im, a) if a else im, x, y, 2, fl)
    return s


def ball_they_bow():
    """She has only turned round once, and half of the hall bows. The little hopper dances on the shoe of a guest."""
    s = hall(); s.glow(320, 200, 200, 190, 'fff0c0', .4); f32(s); G = [(foe(usher), 44, True, 26), (foe(rabbit), 134, True, 24), (foe(dancecard), 500, False, 22), (foe(costume212, 'bow', 0), 596, False, 6)]; crowd(s, G, 336); pic(s, riva('rest', 1, nod=-4), 352, 344, 4); X, Y = XY(); s.a = s.a.astype(np.float64); minihopper.small(s.a, X, Y, hx, 512, 328, 3., False); f32(s); price(s, 300, 252, '90,000', .92, -4); return done(f32(s))


def ball_they_step_back():
    """The same guests look at him, and then they stand further away."""
    s = hall(); s.a = s.a * .86; f32(s); G = [(foe(usher), 40, True, -6), (foe(rabbit), 128, True, -6), (foe(dancecard), 516, False, -7), (foe(costume212), 604, False, -4)]; crowd(s, G, 336); s.glow(320, 250, 120, 130, 'fff0c0', .34); f32(s); pic(s, tau('rest', 1), 318, 344, 4); return done(f32(s))


def ball_worse_music():
    """Up here all of it is more expensive, and the music is worse."""
    s = upstairs(); pic(s, riva('rest', 1, nod=-6), 92, 342, 3); pic(s, tau('rest', 1), 214, 344, 3); pic(s, foe(chandelierarm), 480, 342, 2); return done(f32(s))


# ---------------------------------------------------------------- zero

def ball_old_lady():
    """A small old lady in a grey dress holds out her hand to him."""
    s = hall(); s.a = blurred(s.a, 2); f32(s); s.glow(330, 210, 300, 200, 'fff0c0', .30); f32(s); pic(s, tau('rest', 1, nod=6), 214, 348, 4); pic(s, lady('asks'), 412, 348, 3); return done(f32(s))


def ball_which_first():
    """They dance, and at the edge stand all who belong to him."""
    s = hall(); G = gang(True)
    for i, x, fl in ((0, 34, True), (3, 80, True), (7, 122, True), (2, 164, True), (1, 508, False), (6, 546, False), (5, 584, False), (4, 618, False)): pic(s, G[i][0], x, 262, 1, fl)
    pic(s, emil_('stand', 1), 204, 268, 1, True); pic(s, foe(fenna, 'glad', 0), 474, 264, 1); s.glow(330, 270, 190, 120, 'fff4d0', .4); f32(s); pic(s, tau('rest', 1, nod=4), 284, 346, 3); pic(s, lady('dances', 2), 416, 346, 2); return done(f32(s))


def ball_zero():
    """She has turned him round to read his back."""
    s = hall(); s.a = blurred(s.a, 3) * .9; f32(s); s.glow(300, 210, 240, 200, 'fff0c0', .30); f32(s); pic(s, lady('reads'), 236, 350, 4, True); pic(s, tau('rest', 1, nod=5), 424, 350, 5); price(s, 356, 262, '0', 1.9, -5); return done(f32(s))


def column(s, x, y1=346, w=34):
    X, Y = XY(); m = (np.abs(X - x) < w) & (Y < y1); s.a[(np.abs(X - x) < w + 3) & (Y < y1)] = hx('3c3054'); s.a[m] = ramp(clip(.72 - (X - x) / (2.4 * w) + .06 * np.sin((X - x) / 3.2)), [(0, '64547c'), (.5, 'b8a4b0'), (1, 'f4e8dc')])[m]; rect(s, x - w - 12, y1 - 22, x + w + 12, y1, '7c4c18'); rect(s, x - w - 10, y1 - 20, x + w + 10, y1 - 2, 'e0ac40'); rect(s, x - w - 10, y1 - 20, x + w + 10, y1 - 15, 'fce498'); return f32(s)


def ball_ninety_thousand():
    """She holds on to a column, for otherwise she would fall over with laughing. She looks at him past it."""
    s = upstairs(); s.a = blurred(s.a, 2); f32(s); column(s, 262, w=26); pic(s, riva('rest', 1, nod=-14, lean=7, eyes='shut'), 386, 348, 5, True); price(s, 472, 238, '90,000', 1.15, 6); pic(s, tau('rest', 1, nod=2), 112, 348, 4); return done(f32(s))


def ball_laughs_too_short():
    """He laughs along. Then he stops, a little too early."""
    s = upstairs(); s.a = blurred(s.a, 4) * .8; f32(s); s.glow(190, 180, 200, 190, 'ffe0a0', .4); f32(s); pic(s, riva('rest', 1, nod=-14, lean=5, eyes='shut'), 170, 352, 5); pic(s, tau('rest', 1, nod=13), 440, 356, 5, True); return done(f32(s))


def ball_low_bow():
    """Mr. Tare walks past, stops in front of the one who is worth nothing, and bows deeper than anybody has bowed tonight."""
    s = upstairs(); pic(s, tau('rest', 1, nod=4), 196, 346, 4); T = tare('bows', 0); pic(s, leaned(T, 12), 456, 346, 2); return done(f32(s))


# ---------------------------------------------------------------- outside again

def door_side():
    """The way out: a lit door in a dark wall, and a ladder of rope and rungs."""
    s = dusk(); s.a = s.a * .82; f32(s); X, Y = XY(); n = noise(480, 640, 70, 3, 6) - .5; m = X > 300; s.a[m] = ramp(clip(.46 + .3 * n - (X - 300) / 1100), [(0, '1c3044'), (.6, '2c5464'), (1, '5c948c')])[m]; rect(s, 296, 0, 306, 330, '7c4c18'); rect(s, 298, 0, 304, 330, 'e0ac40'); m = Y > 316; s.a[m] = ramp(clip(.8 - (Y - 316) / 160 + .2 * n), [(0, '2c2440'), (1, 'a07c74')])[m]; s.a[(Y > 314) & (Y < 319)] = hx('f4cc8c')
    d = (np.abs(X - 470) < 62) & (Y > 90) & (Y < 316) | (np.hypot(X - 470, Y - 90) < 62); o = (np.abs(X - 470) < 70) & (Y > 90) & (Y < 316) | (np.hypot(X - 470, Y - 90) < 70); s.a[o] = hx('e0ac40'); s.a[d] = ramp(clip(Y / 330), [(0, 'fcd080'), (1, 'fff8dc')])[d]; f32(s); s.glow(470, 250, 230, 150, 'ffe0a0', .42); return f32(s)


def ball_seating_plan():
    """In his bow there was a piece of paper. He did not put it there."""
    s = door_side(); pic(s, tau('rest', 1, nod=8), 196, 350, 5); pic(s, baron('reach'), 430, 350, 4); X, Y = XY(); a = np.radians(-12); x, y = 300, 206; U, V = (X - x) * np.cos(a) + (Y - y) * np.sin(a), -(X - x) * np.sin(a) + (Y - y) * np.cos(a); m = (np.abs(U) < 40) & (np.abs(V) < 28); s.a[(np.abs(U) < 42) & (np.abs(V) < 30)] = hx('4c3040'); s.a[m] = hx('fffaec'); s.a[m & (np.abs(np.hypot(U / 1.5, V) - 11) < 1.4)] = hx('5c5c94'); [s.a.__setitem__(m & (np.hypot(U - 25 * np.cos(q), V - 18 * np.sin(q)) < 3), hx('8c7cac')) for q in np.linspace(0, 6.283, 9)[:-1]]; s.a[m & (np.hypot(U - 25, V) < 3.4)] = hx('d89c28'); return done(f32(s))


def ball_she_wants_us():
    """He stands in the light of the door and does not go on."""
    s = door_side(); pic(s, baron('idle'), 470, 330, 3, tint=np.array([.46, .42, .62], np.float32)); pic(s, tau('rest', 1), 214, 350, 3); pic(s, riva('rest', 1), 92, 348, 3); return done(f32(s))


def ladder_(s, x0, y0, x1, y1, w=34):
    X, Y = XY(); [s.a.__setitem__(seg(X, Y, (x0 + d, y0), (x1 + d, y1)) < q, hx(c)) for d in (0, w) for q, c in ((4.4, '3c2430'), (2.8, 'c88c54'))]
    for t in np.arange(.06, 1, .105): x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t; rect(s, int(x), int(y) - 3, int(x + w), int(y) + 4, '3c2430'); rect(s, int(x), int(y) - 2, int(x + w), int(y) + 2, 'f0c48c')
    return f32(s)


def ball_the_ladder():
    """Nobody goes home. Emil holds the ladder for him."""
    s = dusk(); s.a = s.a * .88; f32(s); X, Y = XY(); n = noise(480, 640, 60, 3, 4) - .5; m = Y > 316; s.a[m] = ramp(clip(.8 - (Y - 316) / 160 + .3 * n), [(0, '1c2c3c'), (1, '5c8470')])[m]; s.a[(Y > 314) & (Y < 319)] = hx('b8d090'); f32(s); s.glow(420, 0, 260, 150, 'ffe0a0', .5); f32(s); rect(s, 330, 0, 640, 22, '5c3414'); rect(s, 330, 0, 640, 18, 'e0ac40'); rect(s, 330, 14, 640, 18, '9c6420'); ladder_(s, 392, 12, 352, 340); pic(s, baron('idle'), 402, 196, 2); pic(s, emil_('stand', 1), 446, 346, 3); pic(s, tau('rest', 1, nod=-9), 206, 348, 3); pic(s, riva('rest', 1, nod=-9), 86, 346, 3); return done(f32(s))


def ball_receipt():
    """On the back of the receipt."""
    s = Stage(); s = planks(s); s.a = s.a * .62; f32(s); slip(s, -2, True); X, Y = XY()
    for i, (l, x, y) in enumerate((('One guest list. The keys', 146, 122), ('are with his grandmother.', 146, 158), ('She has been', 150, 212), ('expecting us.', 154, 248))): write(s, l, x, y, 11., '3c4c80', 41 + i, k=2.1)
    pen = lambda pts, w=1.6, c='3c4c80': [s.a.__setitem__(seg(X, Y, p, r) < w, hx(c)) for p, r in zip(pts, pts[1:])]; pen(ring_(420, 214, 12, 12), 2); pen([(432, 215), (476, 217), (476, 230)], 2); pen([(464, 217), (464, 227)], 2); f32(s); return end_page(s)


# ---------------------------------------------------------------- after the end

def ball_breast_pocket():
    """The hall is empty. Mr. Tare picks a tag up from the floor and puts it into his breast pocket."""
    s = upstairs(True); s.glow(330, 200, 200, 190, 'ffd890', .26); f32(s); pic(s, tare('bare', 0), 340, 346, 2); price(s, 318, 210, '0', .9, -8); return done(f32(s))


SCENES = dict(ball_not_my_money='nicht-mein-geld', ball_three_roots='drei-wurzeln', ball_plan_on_the_wall='der-plan-1', ball_plan_2='der-plan-2', ball_plan_3='der-plan-3', ball_one_branch='ein-ast', ball_tag_on_the_back='das-schild', ball_they_bow='sie-verbeugen-sich', ball_they_step_back='sie-treten-zurueck', ball_worse_music='schlechtere-musik', ball_old_lady='die-alte-dame', ball_which_first='wen-zuerst', ball_zero='null', ball_ninety_thousand='neunzigtausend', ball_laughs_too_short='zu-kurz-gelacht',
    ball_low_bow='die-tiefe-verbeugung', ball_seating_plan='der-sitzplan', ball_she_wants_us='sie-will-dass-wir-kommen', ball_the_ladder='die-leiter', ball_receipt='die-quittung', ball_breast_pocket='die-brusttasche')
NAMES = {n: n for n in SCENES if not n.startswith('ball_plan')} | dict(ball_plan_on_the_wall='ball_plan_on_the_wall', ball_plan_on_the_wall_2='ball_plan_2', ball_plan_on_the_wall_3='ball_plan_3')
