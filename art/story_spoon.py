"""The stills of the forty-second act: somebody has lived behind the stove all the time, and to them two friends in a kitchen are the weather.

The little Hopper has one shoe from here on. The other foot is hidden in every picture, and what is in Tau's left pocket is not shown or hinted at."""
from story_sale import *
import bighopper, dockmaster, harbourpin, kickwheel, lampreader, lordmatchbox, pepperguard, riders, scene_spoon as SP, smalls

for m_ in (SP.low.SEA, smalls.MATS): story_evenfield.MATS |= {k: v for k, v in m_.items() if k not in story_evenfield.MATS}
def tau_s(pose='rest', i=1, **kw): return tau(pose, i, look='hood', **kw)
def riva_s(pose='rest', i=1, rider=None, **kw): return riva(pose, i, look='thimble', rider=rider, **kw)
SMALL_ = {}
def sm(who, an='idle', i=0, **kw): F = SMALL_.setdefault(who, smalls.frames(who)); p = F[an][i % len(F[an])] | kw; return smalls.draw(p)[0], smalls.OX, smalls.H - smalls.OY
def rider(who, i=0, **kw): return riders.draw(riders.frames()[who][i] | kw)[0], riders.OX, riders.H - riders.OY
def hop_(an='idle', i=0, **kw): return foe(bighopper, an, i, **kw)
def port_(b=0, kind=''): s = there('sootport', kind); return soft(s, b) if b else s
def street_(kind='', b=0): s = there('match', kind); return soft(s, b) if b else s
def square_(kind='', b=0): s = there('kick', kind); return soft(s, b) if b else s
def two(s, x=96, k=3, y=348, i=1, **kw): pic(s, riva_s('rest', i, **kw), x, y - 2, k); pic(s, tau_s('rest', i), x + 36 * k, y, k); return s
CROWD = 'a b c d e'.split()


def spoonboat(s, x, y, k=1., leaf='4c8c50', flip=1, tilt=0., sail=True):
    """A teaspoon as a boat: x, y is where its mast stands on the water."""
    X, Y = XY(); a = np.radians(tilt) * flip; u, v = (X - x) * flip, Y - y; u, v = (u * np.cos(a) + v * np.sin(a)) / k, (-u * np.sin(a) + v * np.cos(a)) / k
    for g, c in ((2.4 / k, '141830'), (0, '8c9ab8')): s.a[(np.hypot(u / (46 + g), (v + 4) / (17 + g)) < 1) & (v > -10 - g)] = hx(c); s.a[(u > 40) & (u < 124 + g) & (np.abs(v + 8 + (u - 40) * .22) < 4 + (u > 108) * 3 + g)] = hx(c)
    m = (np.hypot(u / 46, (v + 4) / 17) < 1) & (v > -10); s.a[m & (v < -5)] = hx('e4ecf8'); s.a[m & (v > 5)] = hx('5c6c90'); s.a[(u > 40) & (u < 122) & (np.abs(v + 10 + (u - 40) * .22) < 1.4)] = hx('f4f8ff'); s.a[(np.abs(u) < 2) & (v < -8) & (v > -108)] = hx('b08050')
    if sail:
        c0 = 20 * np.cos((v + 60) / 31); q = lambda g: np.hypot((u - 2 - c0) / (26 + g), (v + 60) / (43 + g)) < 1; s.a[q(2.4 / k) & (u > 0)] = hx('141830'); m = q(0) & (u > 1); s.a[m] = hx(leaf); s.a[m & (u > c0 + 12)] = np.clip(np.array(hx(leaf)) * 1.35, 0, 1); s.a[m & (np.abs(u - 4 - c0 * .9) < 1.4)] = np.array(hx(leaf)) * .6; [s.a.__setitem__(m & (np.abs(v - y0 - (u - c0) * .5) < .9) & (u > c0), np.array(hx(leaf)) * .7) for y0 in (-88, -72, -56, -40)]
    return f32(s)


def stove_(s, x0=250, x1=640, top=70, glow_=.5):
    """The Tiebreaker's stove, from the front: iron, a door with a glow behind three slits, a rail of brass."""
    X, Y = XY(); n = noise(480, 640, 40, 3, 5) - .5; m = (X > x0) & (X < x1) & (Y > top) & (Y < 344); s.a[(X > x0 - 4) & (X < x1 + 4) & (Y > top - 4) & (Y < 348)] = hx('0c0c1c'); s.a[m] = ramp(clip(.4 + .3 * n + (Y - top) / 700), [(0, '20243c'), (1, '40486c')])[m]; rect(s, x0 - 12, top - 14, x1 + 12, top + 6, '4c5478'); rect(s, x0 - 12, top - 14, x1 + 12, top - 9, '949cc0')
    a, b = x0 + 44, x1 - 60; rect(s, a - 4, top + 50, b + 4, 316, '0c0c1c'); rect(s, a, top + 54, b, 312, '2c3252'); rect(s, a, top + 54, b, top + 58, '5c6690'); [rect(s, a + 34, y, b - 34, y + 10, 'e08838') for y in (top + 110, top + 134, top + 158)]; [rect(s, a + 34, y + 6, b - 34, y + 10, 'fcd070') for y in (top + 110, top + 134, top + 158)]
    rect(s, a + 20, top + 76, b - 20, top + 86, '9c6420'); rect(s, a + 20, top + 76, b - 20, top + 80, 'fcd870'); [(ell_(s, x, top + 30, 12, 12, '0c0c1c'), ell_(s, x, top + 30, 9, 9, 'b07c2c'), ell_(s, x - 2, top + 27, 4, 4, 'fce494')) for x in range(x0 + 60, x1 - 40, 70)]; f32(s); s.glow((a + b) / 2, top + 140, 150, 90, 'ffb050', glow_); return f32(s)


# ---------------------------------------------------------------- on a Monday, at six

def spoon_six_in_the_morning():
    """It is six and still dark. Nothing has woken her, and that is strange."""
    s = galley_(.10, 2); dim(s, .62, (.86, .94, 1.3)); pic(s, riva('sit', 0), 214, 336, 4); pic(s, tau('rest', 1), 478, 344, 4, True); table_edge(s, 270, ('34243c', '5c4458', '84647c')); s.glow(330, 246, 90, 60, 'ffd890', .45); f32(s); ell_(s, 330, 268, 16, 5, '241c30'); s.a[(np.abs(XY()[0] - 330) < 7) & (np.abs(XY()[1] - 254) < 13)] = hx('f8ecd0'); ell_(s, 330, 234, 4.4, 8, 'fcc048'); ell_(s, 330, 236, 2, 4, 'fffbd8'); return done(f32(s))


def spoon_note_on_the_stove():
    """A note on the stove. On Sunday somebody will clean behind it."""
    s = galley_(.24, 6); dim(s, .8); stove_(s, 120, 700, 40, .3); s.a = s.a * .92; paper = lambda g: (np.abs((X - 330) + (Y - 176) * .05) < 104 + g) & (np.abs(Y - 176 - (X - 330) * .05) < 92 + g); X, Y = XY(); s.a[paper(4)] = hx('141424'); s.a[paper(0)] = ramp(clip(.8 - (Y - 80) / 800), [(0, 'd8c8a8'), (1, 'fffaec')])[paper(0)]; f32(s); write(s, 'On Sunday', 252, 128, 13, '3c4474', 421, k=2.3)
    [s.a.__setitem__(paper(-14) & (np.abs(Y - y - (X - 330) * .05) < 1.6) & (X > 250) & (X < x1) & (np.sin(X * .5 + y) > -.8), hx('5c6494')) for y, x1 in ((156, 410), (174, 384), (192, 404))]; q = np.hypot(X - 382, Y - 230); [s.a.__setitem__((np.abs(q - r) < 1.8) & (np.sin(X * .9 + Y * 1.7) > -.86), hx('6c4c9c')) for r in (28, 21)]; s.a[(np.abs(X - 382) < 13) & (np.abs(Y - 230) < 3)] = hx('6c4c9c'); s.a[(np.abs(Y - 230) < 13) & (np.abs(X - 382) < 3)] = hx('6c4c9c')
    ell_(s, 330, 92, 9, 9, '4c2810'); ell_(s, 329, 91, 6.6, 6.6, 'dca038'); ell_(s, 327, 89, 2.6, 2.4, 'fff4c0'); return done(f32(s))


def spoon_there_goes_my():
    """Both lie on the floor. Behind the stove a teaspoon sails away, with a leaf."""
    s = Stage(); X, Y = XY(); n = noise(480, 640, 70, 3, 5) - .5; s.a[:] = ramp(clip(.35 + .4 * n + Y / 900), [(0, '141830'), (1, '343c64')]); s.glow(360, 240, 230, 120, '6c7cb0', .34); f32(s); q = Y > 262; s.a[q] = ramp(clip((Y - 262) / 120 + .2 * n), [(0, '3c4870'), (1, '1c2040')])[q]; [s.a.__setitem__(q & (np.abs(Y - y - 2 * np.sin(X / 23 + y)) < 1.2) & (np.sin(X * .03 + y) > .1), hx('7488b4')) for y in (270, 284, 300, 318)]
    r = np.random.default_rng(3); [ell_(s, x, y, a, a * .6, '5c6488') for x, y, a in zip(r.integers(190, 460, 16), r.integers(266, 330, 16), r.uniform(1.5, 4, 16))]; spoonboat(s, 356, 276, 1.05, flip=1); s.a[q & (np.hypot((X - 340) / 90, (Y - 296) / 5) < 1)] = hx('8ca0c8'); f32(s)
    pic(s, tau('rest', 1, nod=10), 84, 520, 6); pic(s, riva('rest', 1, nod=10), 560, 500, 6, True); m = X < 24; s.a[m] = hx('20243c'); m = X > 620; s.a[m] = hx('20243c'); s.a[:44] = ramp(clip(.5 + n), [(0, '20243c'), (1, '40486c')])[:44]; rect(s, 0, 40, 640, 46, '0c0c1c'); return done(f32(s))


def spoon_flap():
    """A door in the skirting board, not higher than a thumb."""
    s = Stage(); X, Y = XY(); n = noise(480, 640, 60, 3, 5) - .5; g_ = noise(480, 640, 14, 2, 8) - .5; s.a[:] = ramp(clip(.55 + .22 * n + .10 * np.sin(Y / 5 + 6 * n)), [(0, '6c4c44'), (1, 'b88c6c')]); s.a[Y < 70] = ramp(clip(.5 + .4 * n), [(0, '3c4468'), (1, '6c7ca4')])[Y < 70]; rect(s, 0, 66, 640, 84, 'd8b088'); rect(s, 0, 80, 640, 86, '5c3c38'); q = Y > 312; s.a[q] = ramp(clip((Y - 312) / 60 + .2 * g_), [(0, '9c6c4c'), (1, '3c2830')])[q]; rect(s, 0, 306, 640, 314, '4c3034'); f32(s); s.glow(322, 220, 190, 150, 'ffd898', .26); f32(s)
    x = 322
    for g, c in ((14, '4c2c28'), (10, 'c89464'), (2, '4c2c28'), (0, '3c7078')): m = (np.abs(X - x) < 58 + g) & (Y < 310) & ((Y > 176) | (np.hypot((X - x) / (58 + g), (Y - 176) / (60 + g)) < 1)); s.a[m] = hx(c)
    m = (np.abs(X - x) < 58) & (Y > 120) & (Y < 310) & ((Y > 176) | (np.hypot((X - x) / 58, (Y - 176) / 60) < 1)); [s.a.__setitem__(m & (np.abs(X - x - d) < 1.4), hx('24485c')) for d in (-30, 0, 30)]; s.a[m & (X < x - 50)] = hx('6cacac'); ell_(s, x + 38, 236, 8, 8, '4c2810'); ell_(s, x + 37, 235, 6, 6, 'ecb848'); ell_(s, x, 172, 15, 13, '24302c'); ell_(s, x, 172, 12, 10, 'fcc858'); ell_(s, x - 2, 170, 6, 5, 'fff4c0'); rect(s, x - 44, 312, x + 44, 326, '7c5438'); [rect(s, x + d, 312, x + d + 2, 326, 'c89c64') for d in range(-40, 44, 8)]
    # a thumb of somebody large for comparison
    for g, c in ((3, '2c1418'), (0, '9c6048')): s.a[seg(X, Y, (700, 330), (508, 214)) < 34 + g] = hx(c)
    s.a[seg(X, Y, (700, 318), (512, 206)) < 18] = hx('c48464'); ell_(s, 494, 206, 15, 13, 'e4b49c'); return done(f32(s))


def giantroom(s, roof=128):
    """The kitchen, seen by somebody as tall as a thumb: legs like towers, and the table is a roof."""
    X, Y = XY(); n = noise(480, 640, 80, 3, 5) - .5; s.a[:] = ramp(clip(.35 + .25 * n + Y / 640), [(0, '2c3054'), (.6, '646c94'), (1, 'a8a0b0')]); s.glow(420, 230, 240, 120, 'ffd8a0', .40); f32(s)
    for x, w, c in ((520, 15, '4c3c4c'), (584, 13, '4c3c4c'), (452, 10, '5c4c5c')): rect(s, x - w, 40, x + w, 300, c); rect(s, x - w, 40, x - w + 5, 300, '7c6470')
    q = Y > 292; s.a[q] = ramp(clip((Y - 292) / 100 + .24 * n), [(0, 'b48c74'), (1, '4c343c')])[q]; [s.a.__setitem__(q & (np.abs((X - 420) - (Y - 270) * k) < 1.4), hx('5c3c40')) for k in (-8, -4.4, -2, -.6, .8, 2.4, 5)]
    for x, w in ((96, 38), (330, 24)): rect(s, x - w - 3, 0, x + w + 3, 336 if w > 30 else 306, '2c1820'); rect(s, x - w, 0, x + w, 334 if w > 30 else 304, '84543c'); rect(s, x - w, 0, x - w * .4, 334 if w > 30 else 304, 'b87c54'); rect(s, x + w * .5, 0, x + w, 334 if w > 30 else 304, '643c34')
    if roof: m = Y < roof - (X * .10); s.a[m] = ramp(clip(.5 + .3 * n - Y / 500), [(0, '3c2430'), (1, '8c5c48')])[m]; [s.a.__setitem__(m & (np.abs(Y - roof * k + X * .10 * k) < 1.4), hx('3c2430')) for k in (.35, .7)]; s.a[(np.abs(Y - roof + X * .10) < 5)] = hx('d89c68')
    return f32(s)


def spoon_table_grows():
    """The table grows until it is a roof."""
    s = giantroom(Stage(), 150); X, Y = XY(); pic(s, riva('rest', 1, nod=-14), 208, 346, 2); pic(s, tau('rest', 1, nod=-14), 262, 348, 2, True); [(ell_(s, x, y, a, a * .8, '6c4424'), ell_(s, x - 1, y - 2, a * .9, a * .66, 'e4b46c')) for x, y, a in ((430, 326, 17), (468, 336, 9), (396, 344, 7))]; [s.a.__setitem__((np.abs(X - x) < 1.2) & (Y > y) & (Y < y + 34) , hx('fff4d0')) for x, y in ((180, 190), (236, 170), (290, 186))]; return done(f32(s))


# ---------------------------------------------------------------- Soot Harbour

def spoon_two_spoons_tall():
    """A harbour of matchboxes. A captain with half a walnut on her head shouts, because nobody ever hears her."""
    s = port_(); spoonboat(s, 560, 326, .9, flip=-1); pic(s, sm('speck', 'calls', 0), 410, 350, 3); two(s, 92); return done(f32(s))


def spoon_new_boat():
    """A fresh spoon is christened. Its name plate is still empty."""
    s = port_(3); X, Y = XY(); q = Y > 300; s.a[q] = ramp(clip((Y - 300) / 110), [(0, '4c5c90'), (1, '1c2040')])[q]; [s.a.__setitem__(q & (np.abs(Y - y - 2 * np.sin(X / 23 + y)) < 1.2) & (np.sin(X * .03 + y) > .1), hx('8498c4')) for y in (308, 322, 338)]; f32(s); s.glow(330, 220, 200, 130, 'ffd890', .34); f32(s); spoonboat(s, 300, 306, 1.7); rect(s, 262, 298, 340, 320, '4c3028'); rect(s, 265, 301, 337, 317, 'fff4d8')
    r = np.random.default_rng(5); [ell_(s, 236 + 27 * i, 40 + 16 * np.sin(i / 7 * np.pi), 6, 8, ('ecb848', '5cc4b4', 'bc90d4')[i % 3]) for i in range(9)]; pic(s, sm('speck', 'points', 0), 556, 350, 3); pic(s, sm('child', 'glad', 1), 462, 350, 2); pic(s, tau_s(), 92, 350, 3); return done(f32(s))


def spoon_no_lamp():
    """Whoever comes without a lamp has been sent by the giants."""
    s = port_(); pic(s, foe(pepperguard), 466, 348, 2); return done(f32(two(s, 92)))


def nut_(s, x, y, k=1.):
    """A hazelnut, and out of a hole in it something glows."""
    X, Y = XY(); u, v = (X - x) / k, (Y - y) / k; e = np.hypot(u / 62, (v + 8 * np.exp(-(u / 14) ** 2)) / 58); s.a[e < 1 + .05 / k ** .5] = hx('241418'); m = e < 1; s.a[m] = ramp(clip(.62 - v / 140 - u / 260 + .10 * np.sin(u / 5.4 * (1 - .1 * np.abs(v) / 50))), [(0, '5c3020'), (.5, 'a86c40'), (1, 'ecbc84')])[m]; c = m & (v > 26 + 5 * np.sin(u / 6)); s.a[c] = ramp(clip(.5 + .3 * np.sin(u / 4)), [(0, '8c6c48'), (1, 'dcbc88')])[c]
    f32(s); ell_(s, x - 8 * k, y - 8 * k, 20 * k, 18 * k, '3c1c14'); ell_(s, x - 8 * k, y - 8 * k, 16 * k, 14 * k, 'f89830'); ell_(s, x - 8 * k, y - 6 * k, 11 * k, 10 * k, 'ffe890'); s.glow(x - 8 * k, y - 8 * k, 70 * k, 60 * k, 'ffc060', .55); return f32(s)


def spoon_hazelnut():
    """Somebody lives in there. It is nice, but he has seen all of it."""
    s = port_(5); dim(s, .8); nut_(s, 330, 262, 1.35); [ell_(s, 319 + d, 250, 3.4, 5.4, '5c1c10') for d in (-7, 7)]; pic(s, riva_s('rest', 1, nod=8), 112, 372, 4); pic(s, tau_s('rest', 1, nod=8), 540, 372, 4, True); return done(f32(s))


def spoon_keep_it_buttoned():
    """From now on somebody small looks out of her pocket."""
    s = port_(6); dim(s, .82); pic(s, riva_s('rest', 1, rider='ember', nod=12), 210, 430, 7); s.glow(262, 250, 90, 80, 'ffc060', .36); f32(s); pic(s, sm('speck', 'talk', 0), 510, 372, 4); return done(f32(s))


# ---------------------------------------------------------------- Match Street and the kick

def spoon_two_and_no_lamp():
    """Two people and no lamp. That costs something here."""
    s = street_(); pic(s, foe(lampreader), 470, 348, 2); return done(f32(two(s, 92)))


def spoon_only_tall():
    """All of them on the square below the round black lid."""
    s = square_(); [pic(s, sm(w, a, i), x, y, k, fl) for w, a, i, x, y, k, fl in (('b', 'idle', 2, 322, 322, 2, False), ('d', 'shy', 0, 392, 324, 2, False), ('old', 'idle', 1, 452, 336, 2, False), ('c', 'idle', 0, 508, 326, 2, False), ('a', 'talk', 0, 574, 338, 2, False), ('child', 'points', 0, 354, 350, 3, False), ('speck', 'talk', 1, 492, 356, 3, False))]; return done(f32(two(s, 84)))


def above(s, light=.7):
    """What a town sees that looks up: an iron rim, and above it the light of the kitchen."""
    X, Y = XY(); n = noise(480, 640, 90, 3, 5) - .5; s.a[:] = ramp(clip(Y / 420 + .16 * n), [(0, 'f4d09c'), (.35, 'a8848c'), (.7, '444870'), (1, '1c2040')]); s.a = s.a * light; f32(s)
    e = ((X - 320) / 420) ** 2 + ((Y - 60) / 200) ** 2; m = e > 1; s.a[m] = ramp(clip(.4 + .4 * n - (e[m].min() - 1) * 0), [(0, '14162c'), (1, '2c3258')])[m]; s.a[(e > 1) & (e < 1.06)] = hx('5c6490'); return f32(s)


def spoon_give_it_a_kick():
    """The whole square looks up. A voice as large as the weather, and the shadow of a beak."""
    s = above(Stage()); X, Y = XY(); C_ = '241c3c'
    m = np.hypot((X - 250) / 128, (Y + 20) / 118) < 1; s.a[m] = hx(C_); m = (X > 330) & (X < 520) & (np.abs(Y - 26 - (X - 330) * .26) < 40 * (1 - (X - 330) / 190) ** .8); s.a[m] = hx('4c4058'); s.a[m & (Y > 26 + (X - 330) * .26 + 4)] = hx('342c48'); ell_(s, 296, 24, 21, 19, 'fcd870'); ell_(s, 304, 28, 9, 11, '14142c'); ell_(s, 300, 22, 3, 3, 'ffffff'); [s.a.__setitem__(seg(X, Y, (170 - 26 * i, -10), (128 - 30 * i, 60 + 18 * i)) < 9, hx(C_)) for i in range(3)]; f32(s)
    [pic(s, sm(w, 'up', 0), x, y, 2, fl, tint=np.array([.62, .62, .86], np.float32)) for w, x, y, fl in (('a', 60, 346, True), ('b', 116, 338, True), ('speck', 178, 348, True), ('old', 466, 346, False), ('c', 524, 338, False), ('child', 578, 350, False))]; pic(s, tau_s('rest', 1, nod=-20), 330, 352, 2); pic(s, riva_s('rest', 1, nod=-20), 262, 350, 2); return done(f32(s))


def spoon_holding_hands():
    """Everybody holds on to everybody. Tau does not move."""
    s = square_('foot'); dim(s, .8); [pic(s, sm(w, 'hands', i % 2), x, 350, 2, fl) for i, (w, x, fl) in enumerate((('a', 36, True), ('child', 84, True), ('b', 134, True), ('speck', 194, True), ('old', 424, False), ('c', 482, False), ('d', 540, False), ('e', 598, False)))]; pic(s, tau_s('rest', 1, nod=-6), 310, 356, 4); return done(f32(s))


def spoon_iron_sky():
    """The iron sky buckles. Boats turn over, and a cogwheel comes loose."""
    s = port_(); X, Y = XY(); n = noise(480, 640, 60, 3, 5) - .5; e = np.hypot((X - 330) / 250, (Y - 40) / 116); m = e < 1; s.a[m] = ramp(clip(1.1 - e + .3 * n), [(0, '2c3258'), (.6, '747ca4'), (1, 'e4dcd0')])[m]; [s.a.__setitem__(np.abs(e + .05 * np.sin(np.arctan2(Y - 40, X - 330) * 7) - r) < .016, hx('9ca4c8')) for r in (.45, .72, .98)]
    for a in np.linspace(.1, 3.04, 9): s.a[(seg(X, Y, (330 + 250 * np.cos(a), 40 + 116 * np.sin(a)), (330 + 330 * np.cos(a), 40 + 165 * np.sin(a))) < 2.4)] = hx('fff0c8')
    s.glow(330, 60, 260, 130, 'ffe4b0', .34); f32(s); q = Y > 306; s.a[q] = ramp(clip((Y - 306) / 100), [(0, '5c6ca0'), (1, '1c2040')])[q]; f32(s); pic(s, foe(kickwheel, 'raise', 2), 330, 250, 1); spoonboat(s, 118, 306, 1.1, tilt=-52); spoonboat(s, 520, 300, 1.2, leaf='7c9c44', flip=-1, tilt=38); r = np.random.default_rng(8); [ell_(s, x, y, a, a, 'c4d4f0') for x, y, a in zip(np.r_[r.normal(130, 60, 16), r.normal(510, 60, 16)], r.uniform(236, 312, 32), r.uniform(1.6, 4.4, 32))]; return done(f32(s))


def spoon_in_front_of_the_door():
    """It has stopped a hand's breadth from the door, and all ropes are tight."""
    s = square_(b=2); X, Y = XY(); x = 520; rect(s, x - 96, 96, 640, 340, '34283c'); rect(s, x - 90, 100, 640, 336, '8c745c'); [rect(s, x - 90, y, 640, y + 2, '745c4c') for y in range(120, 336, 24)]; rect(s, x - 44, 152, x + 44, 340, '34283c'); rect(s, x - 38, 158, x + 38, 336, 'a8683c'); rect(s, x - 38, 158, x - 30, 336, 'd89c64'); ell_(s, x - 24, 250, 6, 6, 'fcd870'); q = (np.abs(X - x) < 34 + Y * .9) & (Y < 104); s.a[q] = hx('8c5434'); s.a[q & (Y % 14 < 2)] = hx('643828'); f32(s); s.glow(x, 210, 120, 110, 'ffc870', .3); f32(s)
    pic(s, foe(kickwheel, 'held_4', 0), 276, 342, 2); pic(s, sm('child', 'glad', 0), 450, 352, 2); [pic(s, sm(w, 'hands', 0), xx, 352, 2, fl) for w, xx, fl in (('a', 30, False), ('speck', 84, False))]; return done(f32(s))


# ---------------------------------------------------------------- what they have understood

def spoon_the_kickers():
    """An old man in the cap of an acorn tells them who does that."""
    s = square_(); pic(s, sm('old', 'talk', 0), 440, 350, 3); pic(s, sm('child', 'idle', 0), 530, 350, 2); return done(f32(two(s, 92)))


def spoon_not_now():
    """He takes a breath. She holds him by the scarf."""
    s = square_(b=5); dim(s, .84); pic(s, tau_s('rest', 1), 390, 400, 5); pic(s, riva_s('rest', 1), 246, 398, 5); X, Y = XY()
    [pic(s, sm(w, 'idle', i), x, 338, 2) for i, (w, x) in enumerate((('child', 548), ('b', 600)))]; return done(f32(s))


def quay(s):
    """The end of the pier, and dark water in front of it."""
    X, Y = XY(); n = noise(480, 640, 60, 3, 5) - .5; q = Y > 290; s.a[q] = ramp(clip((Y - 290) / 120 + .1 * n), [(0, '4c5c90'), (1, '181c3a')])[q]; [s.a.__setitem__(q & (np.abs(Y - y - 2 * np.sin(X / 23 + y)) < 1.2) & (np.sin(X * .03 + y) > .1), hx('8094c0')) for y in (298, 314, 332)]; rect(s, 0, 288, 430, 316, '34242c'); rect(s, 0, 290, 426, 312, '8c6c50'); rect(s, 0, 290, 426, 295, 'd0a878'); [rect(s, x, 295, x + 2, 312, '54404a') for x in range(14, 426, 22)]; [rect(s, x, 312, x + 14, 360, '3c2c34') for x in (60, 210, 390)]; return f32(s)


def spoon_that_was_us():
    """Alone at the water. It was always only a stove."""
    s = port_(3); dim(s, .78); quay(s); pic(s, tau_s('sit', 0), 300, 312, 4, True); pic(s, riva_s('sit', 0), 168, 312, 4); return done(f32(s))


def spoon_before_sunday():
    """He has heard it. Little fingers are linked on it."""
    s = port_(4); dim(s, .86); pic(s, sm('old', 'shy', 0), 164, 350, 4, True); pic(s, riva_s('rest', 1, nod=6), 520, 358, 4, True); pic(s, tau_s('rest', 1), 380, 360, 4, True); X, Y = XY(); s.glow(268, 268, 70, 60, 'ffe0a0', .3); f32(s)
    for a, b, c in (((214, 268), (262, 262), 'cc9470'), ((322, 270), (276, 262), '8c5840')): s.a[seg(X, Y, a, b) < 8.4] = hx('241418'); s.a[seg(X, Y, a, b) < 6] = hx(c)
    for g, c in ((2.4, '241418'), (0, 'ecc4a0')): s.a[seg(X, Y, (264, 258), (276, 270)) < 3.4 + g] = hx(c)
    for g, c in ((2.4, '241418'), (0, 'b07858')): s.a[seg(X, Y, (276, 256), (264, 268)) < 3.4 + g] = hx(c)
    return done(f32(s))


def spoon_from_up_there():
    """She has sat in her boat the whole time."""
    s = port_(3); dim(s, .86); quay(s); pic(s, sm('speck', 'idle', 0, nod=-6), 520, 312, 3); spoonboat(s, 508, 322, 1.25, flip=1, sail=False); pic(s, tau_s('rest', 1), 330, 296, 3); pic(s, riva_s('rest', 1), 218, 294, 3); return done(f32(s))


def spoon_he_nods():
    """Somebody is suddenly as tall as he is. He nods, and there is only one shoe to be seen."""
    s = port_(3); pic(s, hop_('nods', 1), 420, 350, 3); pic(s, tau_s(), 176, 350, 3); return done(f32(s))


def envelope(s, x, y, k=1., open_=False):
    """Very thick paper with a crest: a thimble below a crown."""
    X, Y = XY(); u, v = (X - x) / k, (Y - y) / k; m = lambda g: (np.abs(u) < 74 + g) & (np.abs(v) < 48 + g); s.a[m(3)] = hx('2c1c34'); s.a[m(0)] = ramp(clip(.8 - v / 200), [(0, 'd4c0d0'), (1, 'fffaf4')])[m(0)]; [s.a.__setitem__(m(0) & (np.abs(np.abs(u) * .62 + v - 2) < 1.4) & (v < 2), hx('a890a8')) for _ in (0,)]; ell_(s, x, y + 4 * k, 21 * k, 20 * k, '34184c'); ell_(s, x, y + 4 * k, 18 * k, 17 * k, '8c58b0'); q = (np.abs(u) < 6 + (v - 2) * .3) & (v > -1) & (v < 14); s.a[q] = hx('e4ecf8'); q = (np.abs(u) < 8) & (v > -8) & (v < -2 - 3 * np.abs(np.sin(u * .8))); s.a[q] = hx('fcd870'); return f32(s)


def spoon_three_ways():
    """Three ways lead out of the harbour, and one of them comes in an envelope."""
    s = port_(4); dim(s, .8); pic(s, sm('speck', 'points', 0), 128, 350, 3, True); pic(s, sm('farmer', 'holds', 0), 534, 350, 3); s.glow(326, 190, 150, 110, 'ffe4c0', .34); f32(s); envelope(s, 326, 196, 1.25); return done(f32(s))


def spoon_logbook():
    """One kick stopped."""
    s = paper_(Stage()); s.a = s.a * .95; X, Y = XY(); [s.a.__setitem__(np.abs(Y - y) < .8, hx('c4c0c8')) for y in range(84, 330, 44)]; s.a[np.abs(X - 70) < 1] = hx('e0b48c'); f32(s); write(s, 'One kick stopped.', 96, 124, 13, '3c4c8c', 424, k=2.4); write(s, 'It was about a hundred', 96, 212, 13, '3c4c8c', 425, k=2.4); write(s, 'kicks too late.', 96, 256, 13, '3c4c8c', 426, k=2.4); [ell_(s, x, y, a, a * .8, 'b4a8a8') for x, y, a in ((520, 300, 16), (548, 288, 9), (506, 282, 7))]; return end_page(f32(s))


# ---------------------------------------------------------------- on board again

def spoon_no_reason_yet():
    """Breakfast. He would write any reason on the form."""
    s = galley_(.44, 2); pic(s, foe(inspector), 474, 322, 2); pic(s, riva('rest', 1), 150, 330, 4); table_edge(s, 270); X, Y = XY(); [(rect(s, x, y, x + 62, y + 12, '5c3c48'), rect(s, x + 2, y, x + 60, y + 9, c)) for x, y, c in ((366, 276, 'fffaec'), (372, 268, 'dcecfc'), (364, 260, 'fffaec'), (456, 276, 'fcecc4'))]; plate(s, 226, 288, 1.3); return done(f32(s))


def spoon_like_it_cold():
    """A foot is lifted, and somebody stands in front of the stove."""
    s = galley_(.40, 3); stove_(s, 330, 640, 90, .3); pic(s, bar_('watch', beak=.4, eyes='open'), 128, 350, 4, True); pic(s, tau('rest', 1), 420, 350, 4, True); return done(f32(s))


def spoon_put_the_kettle_on():
    """A house made of cloth, and light in every window. A hand crosses something out."""
    s = Stage(); X, Y = XY(); n = noise(480, 640, 80, 3, 5) - .5; s.a[:] = ramp(clip(.4 + .3 * n + Y / 800), [(0, '141830'), (1, '34305c')]); s.glow(420, 170, 230, 170, 'ffb870', .40); f32(s)
    for x, w, top, c in ((470, 74, 70, '7c5490'), (560, 48, 120, '48808c'), (390, 44, 130, 'a87048')):
        rect(s, x - w - 3, top - 3, x + w + 3, 330, '1c1430'); rect(s, x - w, top, x + w, 330, c); [s.a.__setitem__((np.abs(X - xx) < 1.2) & (Y > top) & (Y < 330) & (Y % 12 < 7), hx('f4e4d0')) for xx in (x - w + 9, x + w - 9)]; q = (np.abs(X - x) < (Y - top + 60) * w / 60) & (Y < top) & (Y > top - 58); s.a[q] = np.array(hx(c)) * .8; ell_(s, x, top - 58, 6, 6, 'fcd870')
        for yy in range(top + 26, 300, 44):
            for xx in ((x - w * .5, x + w * .5) if w > 46 else (x,)): rect(s, xx - 11, yy - 13, xx + 11, yy + 13, '3c2440'); rect(s, xx - 8, yy - 10, xx + 8, yy + 10, 'fcd070'); rect(s, xx - 8, yy - 10, xx + 8, yy, 'fff0b0')
    f32(s); a = np.radians(-7); U, V = (X - 178) * np.cos(a) + (Y - 226) * np.sin(a), -(X - 178) * np.sin(a) + (Y - 226) * np.cos(a); m = lambda g: (np.abs(U) < 116 + g) & (np.abs(V) < 104 + g); s.a[m(3)] = hx('1c1430'); s.a[m(0)] = hx('fff4e0'); [s.a.__setitem__(m(0) & (np.abs(V - v) < 2) & (U > -92) & (U < u) & (np.sin(U * .5 + v) > -.8), hx('6c5c94')) for v, u in ((-72, 40), (-44, 62), (-16, 20), (12, 50))]; s.a[m(0) & (np.abs(V + 16 + .5 * np.sin(U * .3)) < 3) & (U > -98) & (U < 34)] = hx('3c2450'); f32(s)
    for g, c in ((3, '241428'), (0, 'dcaa84')): s.a[seg(X, Y, (330, 352), (246, 250)) < 26 + g] = hx(c); s.a[seg(X, Y, (246, 250), (224, 216)) < 12 + g] = hx(c); s.a[seg(X, Y, (262, 246), (242, 212)) < 11 + g] = hx(c)
    s.a[seg(X, Y, (350, 372), (300, 312)) < 38] = hx('5c307c'); s.a[seg(X, Y, (340, 366), (296, 312)) < 16] = hx('8c58b0'); s.a[seg(X, Y, (216, 206), (246, 150)) < 4.4] = hx('241428'); s.a[seg(X, Y, (216, 206), (246, 150)) < 2.6] = hx('f4e8d0')
    ell_(s, 250, 226, 17, 13, '4c2810'); ell_(s, 250, 226, 14, 10, 'ecb848'); ell_(s, 247, 223, 7, 4, 'fff0b0'); s.a[seg(X, Y, (241, 231), (259, 221)) < 1.8] = hx('5c3414'); return done(f32(s))


def spoon_matchbox_table():
    """The table of the evenings behind the stove: a matchbox on the quay, with a window that somebody cut into it."""
    from story_home import board as table, bowl_, seat, steam; from story_august import dark
    s = port_(); X, Y = XY(); a = s.a.copy(); wood = np.sin(Y * .33 + 1.6 * np.sin(X * .012 + Y * .05)) > .8; s.a[:] = hx('8c6444'); s.a[wood] = hx('7c5638'); s.a[Y < 34] = hx('5c3c2c'); s.a[(Y > 34) & (Y < 40)] = hx('c49464'); s.a[(X < 26) | (X > 614)] = hx('5c3c2c')
    for g, c in ((9, '3c2420'), (6, 'dcb078')): s.a[(np.abs(X - 322) < 84 + g) & (np.abs(Y - 128) < 50 + g)] = hx(c)
    m = (np.abs(X - 322) < 84) & (np.abs(Y - 128) < 50); s.a[m] = np.roll(a, -36, 0)[m]; s.a[m & (np.abs(X - 322) < 3)] = hx('dcb078')
    rect(s, 470, 78, 570, 156, '3c2420'); rect(s, 473, 81, 567, 153, 'f4ecd8')
    for x, c in ((500, 'd84040'), (532, 'e8b838')): s.a[np.hypot(X - x, Y - 106) < 7] = hx(c); s.a[seg(X, Y, (x, 112), (x, 134)) < 2.2] = hx('3c3458'); [s.a.__setitem__(seg(X, Y, (x, 134), (x + d, 146)) < 1.8, hx('3c3458')) for d in (-6, 6)]; s.a[seg(X, Y, (x - 9, 124), (x + 9, 120)) < 1.8] = hx('3c3458')
    s.a[seg(X, Y, (478, 148), (562, 147)) < 1.6] = hx('6c94d0'); s.a[np.hypot(X - 520, Y - 80) < 4] = hx('e8a040')
    pic(s, rider('ember'), 184, 116, 2); rect(s, 152, 116, 216, 124, '3c2420'); rect(s, 154, 116, 214, 121, 'c49464'); f32(s)
    def things(c): bowl_(c, -22); bowl_(c, 22)
    seat(s, tau_s('sit', 0), 112, False); seat(s, riva_s('sit', 0), 532, True); table(s, things); steam(s, (250, 178)); s.glow(184, 90, 300, 240, 'ffc080', .3); dark(s, 344, 392, .1); return s


SCENES = dict(spoon_matchbox_table='tisch-in-der-schachtel', spoon_six_in_the_morning='um-sechs', spoon_note_on_the_stove='zettel-am-herd', spoon_there_goes_my='da-faehrt-mein-loeffel', spoon_flap='die-klappe', spoon_table_grows='der-tisch-waechst', spoon_two_spoons_tall='zwei-loeffel-hoch', spoon_new_boat='ein-neues-boot', spoon_no_lamp='keine-lampe', spoon_hazelnut='die-haselnuss', spoon_keep_it_buttoned='zugeknoepft', spoon_two_and_no_lamp='zwei-ohne-lampe', spoon_only_tall='nur-gross', spoon_give_it_a_kick='gib-ihm-einen-tritt', spoon_holding_hands='alle-halten-sich', spoon_iron_sky='der-eiserne-himmel', spoon_in_front_of_the_door='vor-der-tuer', spoon_the_kickers='die-treter', spoon_not_now='nicht-jetzt', spoon_that_was_us='das-waren-wir', spoon_before_sunday='vor-sonntag', spoon_from_up_there='von-da-oben', spoon_he_nods='er-nickt', spoon_three_ways='drei-wege', spoon_logbook='das-logbuch', spoon_no_reason_yet='noch-kein-grund', spoon_like_it_cold='lieber-kalt', spoon_put_the_kettle_on='wasser-aufsetzen')
NAMES = {n: n for n in SCENES}
ALL = tuple(SCENES)
