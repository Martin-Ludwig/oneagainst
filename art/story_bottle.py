"""The stills of the twenty-fifth act: a ship in a bottle, and somebody who is happy without coming along.

What counts lies above y 335. Finnick is never sad and never lonely, he is busy. The small dot with a hat at the hatch of his ship is there on purpose, and nobody talks about it."""
from story_peak import *
import finnick, gluepot, scene_bottle as B, tweezers

story_evenfield.MATS |= {k: v for k, v in B.MATS.items() if k not in story_evenfield.MATS}
WARM = np.array([1.06, .98, .86], np.float32)


def crab(an='idle', i=0, **kw): return foe(finnick, an, i, **kw)
def inside(stage=0, show=None, tint=(1, 1, 1)): s = f32(place('bottleneck', rays=.35, show=show or NONE, far='bottleneck' + (f'_{stage}' if stage else '') + '_far')); s.a = s.a * np.array(tint, np.float32); return f32(s)
def stool_(): return prop(B.stool, 1)
def bottle_(empty=True):
    """An empty bottle, held upright. There is room for one more ship in it."""
    def paint(c): c.tube([(0, 3, 0), (0, 6, 0), (0, 34, 0), (0, 41, 0), (0, 47, 0), (0, 58, 0)], [11, 12.6, 12.6, 10, 5, 4.2], 'glassg'); c.tube([(0, 57, 0), (0, 60, 0)], [5.6], 'glassg'); c.tube([(-7.4, 12, 9.4), (-7.4, 32, 9.4)], [1.1], 'creamw')
    return made(44, 74, paint, 0, 8, 8)


def lying(s, x0, x1, cy, r, stage=1, lamp=.7, dark=0., crabk=None, dot=False):
    """The bottle as a house: it lies in the snow with its neck to the left, and one can see through the wall."""
    yy, xx = grid(); X, Y = xx // 2 * 2 + 1., yy // 2 * 2 + 1.; t = (X - x0) / (x1 - x0); u = clip((t - .19) / .22); h = r * (.34 + .66 * u * u * (3 - 2 * u)) * np.sqrt(np.clip(1 - (np.maximum(t - .90, 0) / .10) ** 2, 0, 1)); h = np.where(t < .035, r * .43, h); on = (t > 0) & (t < 1); m = on & (np.abs(Y - cy) < h); a = s.a
    v = (Y - cy) / r; a[m] = a[m] * .32 + ramp(clip(.52 - .42 * v), [(0, '1c4c48'), (.5, '4c9c84'), (1, 'b0e4c8')])[m] * .68; f32(s); lamp and s.glow(x0 + .66 * (x1 - x0), cy, (x1 - x0) * .8, r * 2.2, 'ffe09c', lamp * .5); f32(s); a = s.a
    sand = m & (Y > cy + r * .66 + 3 * np.sin(X / 23)); a[sand] = ramp(clip(1.1 - (Y - cy - r * .6) / (r * .6)), [(0, '7c6448'), (1, 'f0d8a0')])[sand]; f32(s)
    k = r / 100 * 1.1; big(s, B.ship(stage, k, stage > 0, dot), x0 + .64 * (x1 - x0), cy + r * .84, 1); f32(s)
    if crabk: big(s, crab(*crabk[0], **crabk[2]), *crabk[1]); f32(s)
    a = s.a; a[m] = a[m] * .86 + ramp(clip(.5 - .5 * v), [(0, '1c4c48'), (1, 'a8e0c4')])[m] * .14; q = m & (np.abs(v + .74 + .02 * np.sin(X / 40)) < .05) & (t > .44) & (t < .86) & (np.abs(t - .74) > .012); a[q] = a[q] * .3 + hx('f8fff4') * .7; q = m & (np.abs(v + .58) < .02) & (t > .46) & (t < .70); a[q] = a[q] * .5 + hx('f8fff4') * .5
    e = on & (np.abs(np.abs(Y - cy) - h) < 3.4); a[e] = hx('123c3c'); e = on & (np.abs(Y - cy) < h - 3) & (np.abs(Y - cy) > h - 6.6); a[e] = a[e] * .5 + hx('c4f4dc') * .5; e = (np.abs(t - .035) < .005) & (np.abs(Y - cy) < r * .42); a[e] = hx('123c3c')
    if dark: a[m] *= 1 - dark
    n = 5 * np.sin(X / 17) + 3 * np.sin(X / 7); cap_ = on & (t > .40) & (t < .955) & (Y < cy - h + 9 + n) & (Y > cy - h - 15 * np.sin(np.pi * clip((t - .40) / .555)) ** .6 + n * .3); a[cap_] = ramp(clip((Y - cy + r + 18) / 34), [(0, 'fcfeff'), (1, '94acdc')])[cap_]; return f32(s)


def yard_(night=False, **kw):
    """In front of the bottle: an evening in the snow, and the cork beside it."""
    s = Stage(); s.paint(night_far(), -40, 0); f32(s); yy, xx = grid()
    if not night: s.a[:] = ramp(clip(yy / 300), [(0, '6c80c4'), (.4, 'a8a8d8'), (.68, 'f0c8cc'), (.86, 'ffe4c8'), (1, 'ffe4c8')]); h = 214 - 34 * np.exp(-((xx - 90) / 100) ** 2) - 20 * np.exp(-((xx - 560) / 90) ** 2) + 4 * np.sin(xx / 19); m = yy > h; s.a[m] = hx('a4b4e0'); f32(s)
    snowy(s, 262, ('24346c', '5068a8', 'a4b8e8') if night else ('6c80bc', 'b0c0e4', 'ecf2fc'), 7, 5); lying(s, *kw.get('box', (150, 628, 176, 108)), kw.get('stage', 1), kw.get('lamp', .7), kw.get('dark', 0.), kw.get('crabk')); return f32(s)


def drift_(s, y0, night=False, seed=4): return snowy(s, y0, ('24346c', '5068a8', 'a4b8e8') if night else ('6c80bc', 'b0c0e4', 'ecf2fc'), 7, seed)


def two_stools():
    """A bottle lies in the snow, as large as a house. Before it stand two stools, and they are tiny."""
    s = yard_(crabk=(('idle', 0), (356, 262, 1, True), {})); drift_(s, 276); trail(s, [(20, 330), (110, 316), (190, 306)], 1.1, .8, 9, '7c90cc'); [big(s, stool_(), x, y, 1, tint=(1, 1, 1)) for x, y in ((262, 318), (318, 322))]; f32(s); big(s, riva('rest', 1), 52, 336, 3, tint=(1, .98, 1.02)); big(s, tau('rest', 1, nod=6), 140, 338, 3, tint=(1, .98, 1.02)); return done(f32(s))


def the_builder():
    """Inside somebody bends over a mast with two pairs of tweezers and does not look up."""
    s = inside(1); s.glow(420, 150, 380, 300, 'fff0b0', .24); f32(s); big(s, crab('build', 1, lean=9, tilt=14, la=(-29, 58), lb=(27, 62)), 432, 342, 3); big(s, riva('rest', 1, nod=-4), 64, 340, 3); big(s, tau('rest', 1, nod=4), 150, 340, 3); return done(f32(s))


def mast_falls():
    """Tau has knocked. The mast falls, and all the tools turn round."""
    s = inside(0, tint=(.97, .95, .95)); yy, xx = grid()
    def mast(c): c.tube([(0, 0, 0), (0, 112, 0)], [3, 1.8], 'ribs'); c.hull((0, 84, 0), drum(4.4, 8, 16, 10.4), 'planks'); c.tube([(-30, 68, 0), (30, 68, 0)], [1.8], 'ribs')
    im = made(120, 130, lambda c: (c.__setattr__('world', rot('z', 52)) if False else None, mast(c)), 0, 6, 8); from PIL import Image as I_; q = I_.fromarray(im[0]).rotate(50, I_.NEAREST, expand=True); a = np.asarray(q); big(s, (a, a.shape[1] // 2, a.shape[0]), 372, 214, 2); f32(s)
    for r_, w in ((176, 3), (150, 2)): t = np.degrees(np.arctan2(176 - yy, xx - 470)); d = np.hypot(xx - 470, yy - 176); m = (np.abs(d - r_) < w) & (t > 88) & (t < 122); s.a[m] = hx('fffbe0')
    big(s, crab('cross', 1, mouth=1., eyes='wide'), 450, 306, 2); [big(s, foe(m, 'idle', i, eyes='fierce', **q), x, y, 2) for m, x, y, i, q in ((tweezers, 318, 326, 0, dict(flag=0.)), (gluepot, 574, 330, 1, {}))]; f32(s)
    big(s, riva('rest', 1, nod=-8), 58, 340, 3); big(s, tau('call', 0) if 'call' in HF else tau('rest', 1, nod=-10), 146, 340, 3)
    for a_ in (-.7, 0, .7): p = (214 + 12 * np.cos(a_), 214 + 12 * np.sin(a_)); s.a[seg(xx, yy, p, (p[0] + 13 * np.cos(a_), p[1] + 13 * np.sin(a_))) < 2] = hx('fff8d0')
    return done(f32(s))


def best_visit():
    """The two stools close up. They are hardly larger than a cup, and one of them has been sat on for a whole afternoon."""
    s = yard_(stage=3, box=(230, 1000, 118, 190)); drift_(s, 262, seed=6); f32(s); yy, xx = grid()
    for x, y in ((130, 330), (276, 326)): d = ((xx - x) / 74) ** 2 + ((yy - y + 2) / 14) ** 2 < 1; s.a[d] = s.a[d] * .8 + hx('8c9cd0') * .2
    f32(s); [big(s, stool_(), x, y, 4) for x, y in ((130, 334), (276, 330))]; f32(s); big(s, crab('done', 2, tilt=6), 476, 322, 2); return done(f32(s))


def next_one():
    """He holds up the next bottle. It is still quite empty."""
    s = inside(3); s.glow(330, 110, 240, 220, 'fff4c0', .34); f32(s); big(s, bottle_(), 338, 192, 2); f32(s); big(s, crab('done', 0, la=(-42, 66), lb=(42, 38)), 440, 326, 2); big(s, riva('rest', 1), 64, 340, 3); big(s, tau('rest', 1, nod=-10), 150, 340, 3); return done(f32(s))


def until_evening():
    """The light has wandered over the sand, from one end to the other, and Tau still sits there."""
    s = inside(3, tint=(1.0, .86, .72)); yy, xx = grid()
    for x, k, c in ((170, .16, 'fff4c8'), (300, .26, 'ffe09c'), (438, .50, 'ffb45c')): m = (np.abs(xx - x - (yy - 296) * 1.1) < 34) & (yy > 268) & (yy < 344) & (np.abs(xx - x - (yy - 296) * 1.1) > 1.6); s.a[m] = s.a[m] * (1 - k) + hx(c) * k
    f32(s); s.glow(600, 130, 420, 360, 'ff9c48', .34); f32(s); big(s, crab('build', 2, lean=6), 470, 316, 2); f32(s); big(s, stool_(), 200, 340, 2); big(s, tau('sit', 0), 196, 300, 3); return done(f32(s))


def our_ship():
    """Through his glasses, very large: planks, two round windows, and a chimney that somebody liked. At the hatch there is a dot with a hat."""
    s = Stage(); yy, xx = grid(); s.a[:] = ramp(clip(.4 + .3 * noise(480, 640, 50, 3, 5) - yy / 1400), [(0, '3c241c'), (1, 'a8683c')]); f32(s); X, Y = xx // 2 * 2 + 1., yy // 2 * 2 + 1.; big_ = np.hypot(X - 252, Y - 170); small_ = np.hypot(X - 548, Y - 186)
    t = Stage(); t.a[:] = ramp(clip(yy / 340), [(0, '7cc4a8'), (.6, 'd4ecc8'), (1, 'f0d8a0')]); f32(t); t.glow(250, 110, 420, 320, 'fff4c0', .34); f32(t); y_ = Y > 292; t.a[y_] = hx('ecd49c'); f32(t); big(t, B.ship(3, 1.12, True, True), 236, 322, 2); f32(t)
    q = big_ < 156; s.a[q] = t.a[q]; u = Stage(); u.a[:] = ramp(clip(yy / 340), [(0, '7cc4a8'), (.6, 'd4ecc8'), (1, 'f0d8a0')]); f32(u); big(u, B.ship(3, .5, True, True), 552, 236, 1); f32(u); q = small_ < 84; s.a[q] = u.a[q]
    for d, R_ in ((big_, 156), (small_, 84)): s.a[np.abs(d - R_ - 7) < 11] = hx('4c300c'); m = np.abs(d - R_ - 7) < 8; s.a[m] = ramp(clip(.75 - (Y - 40) / 330), [(0, '9c6c18'), (.6, 'f0c040'), (1, 'fff4b0')])[m]
    d = seg(X, Y, (414, 150), (460, 152)) + 0; s.a[d < 9] = hx('4c300c'); s.a[d < 6] = hx('f0c040')
    for c_, R_, o in ((big_, 156, (252, 170)), (small_, 84, (548, 186))): m = (np.abs(c_ - R_ * .86) < R_ * .022) & (X < o[0]) & (Y < o[1]) & (X - o[0] < -(o[1] - Y) * .35); s.a[m] = s.a[m] * .3 + .7
    return done(f32(s))


def in_his_light():
    """They walk on. Behind them the bottle shines, and in it somebody is at work."""
    s = yard_(True, stage=1, lamp=1.2, box=(236, 560, 186, 74), crabk=(('build', 1), (376, 244, 1, False), {})); s.glow(440, 200, 460, 300, 'ffd890', .26); f32(s); drift_(s, 262, True); trail(s, [(120, 330), (220, 300), (290, 276)], .9, .4, 9, '5468ac'); s.glow(400, 300, 420, 90, 'ffd890', .16); f32(s); big(s, riva('rest', 1, nod=-4), 78, 340, 3, tint=DUSK); big(s, tau('rest', 1, nod=10), 176, 340, 3, True, tint=DUSK); return done(flakes_(f32(s), 26, 5))


def page(lines, seed=3, gap=34, k=2.6, size=13.4):
    """An open logbook: a drawing goes on the left page, the text of this day stands on the right."""
    s = Stage(); s = planks(s); s.a = s.a * .5; yy, xx = grid(); f32(s); rect(s, 70, 24, 572, 336, '34508c'); rect(s, 70, 332, 572, 338, '1c2c5c'); [paper(s, *b, 'fbf0d4', (), seed + 1 + i) for i, b in enumerate(((82, 32, 320, 326), (320, 32, 560, 326)))]; m = (np.abs(xx - 320) < 26) & (yy > 32) & (yy < 328); s.a[m] *= (1 - .34 * np.exp(-(np.abs(xx - 320) / 9)))[..., None][m]; f32(s)
    for y in range(66, 320, 34): rect(s, 98, y, 304, y + 2, 'd4c8c8'); rect(s, 338, y, 544, y + 2, 'd4c8c8')
    for j, l in enumerate(lines): l and write(s, l, 346, 98 + gap * j, size, '3c4c80', seed + j, k=k)
    def pen(pts, c='3c4c80', w=1.7): [s.a.__setitem__(seg(xx, yy, p, r) < w, hx(c)) for p, r in zip(pts, pts[1:])]
    return s, pen


def end_page(s): f32(s); s.glow(320, 180, 640, 380, 'ffe8b8', .12); s.vignette(); return low(f32(s), 340, 360)


ring_ = lambda x, y, rx, ry=None, a=0, b=6.3, n=25: [(x + rx * np.cos(t), y + (ry or rx) * np.sin(t)) for t in np.linspace(a, b, n)]


def logbook():
    s, pen = page(('One ship', 'in a bottle.', '', 'He is busy,', 'and he likes it.'), size=12.4)
    pen([(112, 128), (138, 128), (158, 104), (286, 104), (294, 116), (294, 178), (286, 190), (158, 190), (138, 166), (112, 166), (112, 128)]); pen([(108, 122), (108, 172)], w=3); pen([(170, 166), (180, 180), (258, 180), (270, 162), (170, 166)], 'a87848'); pen([(220, 164), (220, 114)], 'a87848'); pen([(224, 118), (252, 154), (224, 156), (224, 118)])
    pen(ring_(196, 256, 34, 22)); [pen([(196 + 30 * q, 262), (196 + 46 * q, 268), (196 + 42 * q, 288)]) for q in (-1, 1)]; [pen([(196 + 20 * q, 274), (196 + 26 * q, 290)]) for q in (-1, 1)]; [(pen([(196 + 10 * q, 236), (196 + 10 * q, 228)]), pen(ring_(196 + 10 * q, 222, 6))) for q in (-1, 1)]; pen(ring_(186, 222, 10), 'a87848')
    pen([(166, 246), (146, 228), (150, 208), (144, 200)]); pen([(150, 208), (156, 200)]); pen([(226, 246), (246, 230), (246, 216), (242, 208)]); pen([(246, 216), (251, 208)]); return end_page(s)


def stool_at_night():
    """Night. The two stools stand in the snow, and on one of them there is none."""
    s = yard_(True, stage=1, lamp=1.3, box=(196, 900, 128, 160), crabk=(('build', 1), (520, 250, 2, False), {})); s.a = s.a * np.array([.9, .92, 1.], np.float32); f32(s); drift_(s, 262, True, 6); s.glow(420, 290, 520, 150, 'ffd890', .30); f32(s); yy, xx = grid()
    for x, y, on in ((214, 332, True), (372, 330, False)):
        d = ((xx - x) / 76) ** 2 + ((yy - y) / 13) ** 2 < 1; s.a[d] = s.a[d] * .6 + hx('4458a0') * .4; f32(s); big(s, stool_(), x, y + 2, 4, tint=DUSK * (1.1, 1., .84)); f32(s)
        if on: X, Y = xx // 4 * 4 + 2., yy // 4 * 4 + 2.; m = (((X - x) / 58) ** 2 + ((Y - 236) / 21) ** 2 < 1) & (Y < 246 + 3 * np.sin(X / 9)); s.a[m] = ramp(clip((Y - 216) / 36), [(0, 'f4f8ff'), (1, '94a8dc')])[m]; e = (np.abs(((X - x) / 58) ** 2 + ((Y - 236) / 21) ** 2 - 1.06) < .09) & (Y < 240); s.a[e] = hx('2c3870')
    f32(s); [step(s, x, y, 1.2, -20, '5468ac') for x, y in ((452, 326), (488, 318), (520, 308), (552, 300))]; return done(flakes_(f32(s), 60, 8))


# ---------------------------------------------------------------- the town of the map

def rest_stop():
    """Where the tracks begin: the post, the kettle and the board of the map from close up. Emil has a note for whoever walks past, and far behind lies the bottle."""
    def post(c):
        c.tube([(0, 0, 0), (0, 62, 0)], [2.4], 'hullw')
        for d, y, m in ((1, 54, 'brass'), (-1, 43, 'teal'), (1, 32, 'plum')): c.hull((d * 9, y, 3), slab(11, 4.4, 1.4, .6), m); c.hull((d * 21, y, 3), slab(2.6, 2.4, 1.2, .6), m, new=False)
        c.blob((0, 63, 0), (4.6, 2.4, 4), 'creamw')
    def notes(c):
        [c.tube([(x, 0, 0), (x, 44, 0)], [2.2], 'hullw') for x in (-23, 23)]; c.hull((0, 29, 1), slab(25, 15, 1.4, .6), 'corkm'); c.hull((0, 46, 1), slab(28, 2.4, 5, 1), 'creamw')
        for x, y, w, h, m in ((-15, 35, 5, 4, 'creamw'), (-2, 36, 4.4, 5, 'cream'), (12, 34, 6, 4.4, 'creamw'), (-12, 22, 6, 4.4, 'cream'), (3, 23, 5, 4, 'creamw'), (16, 22, 4, 5, 'cream')): c.hull((x, y, 3), slab(w, h, .5, .2), m); c.dot((x, y + h - 1.4, 4), 2, 2, hx('c84c48') * 255)
    def fire(c): [c.tube([(-9 * np.cos(a), 1.6, 9 * np.sin(a)), (9 * np.cos(a), 2.4, -9 * np.sin(a))], [1.9], 'hullw') for a in (.2, 1.2, 2.3)]; [c.tube([(x, 2, 0), (x * .6, 6, 1), (x * .3, h, 0)], [2.4, 2, .6], 'warm') for x, h in ((-4, 9), (0, 12), (4, 9))]; story_shelf.kettle(c, (0, 11, 0))
    s = yard_(box=(440, 632, 178, 40), stage=1, lamp=.6); drift_(s, 250); trail(s, [(210, 330), (300, 300), (400, 268), (470, 252)], 1., .4, 12, '7c90cc'); f32(s)
    big(s, made(80, 80, post, 14, 8, 8), 276, 300, 3); big(s, made(76, 66, notes, -8, 8, 8), 414, 312, 3); f32(s); s.glow(512, 300, 190, 130, 'ffc878', .4); f32(s); big(s, made(44, 46, fire, 0, 10, 8), 512, 330, 3); big(s, mouse('idle', 1), 588, 332, 3); f32(s)
    big(s, riva('rest', 1), 52, 336, 3, tint=(1, .98, 1.02)); big(s, tau('rest', 1, nod=2), 140, 338, 3, tint=(1, .98, 1.02)); return done(f32(s))


SCENES = dict(two_stools='zwei-hocker', the_builder='der-baumeister', mast_falls='der-mast-faellt', best_visit='bester-besuch', next_one='die-naechste-flasche', until_evening='bis-zum-abend', our_ship='unser-schiff', in_his_light='in-seinem-licht', logbook='logbuch', stool_at_night='hocker-bei-nacht')
NAMES = {'bottle_' + n: n for n in SCENES}                                    # what the game calls them
ALL = tuple(NAMES)
