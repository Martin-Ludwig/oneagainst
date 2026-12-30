"""The stills of the forty-fourth act: under the table it rains crumbs once a day, and there is a monument to somebody who knows nothing of it."""
from story_sink import *
import crustfoe, emil, kingant, kingantbig, raisin, scene_rusk as RK

for m_ in (RK.low.SEA,): story_evenfield.MATS |= {k: v for k, v in m_.items() if k not in story_evenfield.MATS}


def field_(kind='', b=0): RK.low.SCRIPT = 'scene_rusk.py'; s = _there_('crumbs', kind); return soft(s, b) if b else s
def _there_(p, kind): from story_cabinet import there as t; return t(p, kind)
def emil_(an='idle', i=0): im = emil.draw(emil.frames()[an][i])[0]; return im, emil.OX, emil.H - emil.OY
E_, S_ = 'e4b46c', 'f8dca4'


def basket_(s, x, y, k=1., full=0):
    """A basket, empty or with crumbs in it."""
    X, Y = XY(); w = lambda g: (np.abs(X - x) < (20 + (y - Y) * .16) * k + g) & (Y > y - 26 * k - g) & (Y < y + g); s.a[w(2)] = hx('2c1810'); m = w(0); s.a[m] = hx('a87838'); s.a[m & (np.sin((X - x) * 1.1 / k + 3.1 * (np.floor((y - Y) / (6 * k)) % 2)) > .1)] = hx('dcac60'); s.a[(np.abs(X - x) < 27 * k) & (np.abs(Y - y + 27 * k) < 3.4 * k)] = hx('2c1810'); s.a[(np.abs(X - x) < 25 * k) & (np.abs(Y - y + 27 * k) < 2 * k)] = hx('f4d08c')
    r = np.random.default_rng(int(x)); [(ell_(s, x + u * k, y - v * k, 8 * k, 7 * k, '7c4c24'), ell_(s, x + u * k, y - v * k, 6.6 * k, 5.6 * k, E_), ell_(s, x + (u - 2) * k, y - (v + 2) * k, 3 * k, 2.6 * k, S_)) for u, v in zip(r.uniform(-16, 16, full), r.uniform(30, 36, full))]; return f32(s)


def rusk_oldest_table_leg():
    """Four pillars into the sky, and each has a sign with a name."""
    s = field_(b=3); X, Y = XY(); x, w = 356, 78; r = w * (1 + .10 * np.sin(Y / 46)); v = clip((X - x + r) / (2 * r)); s.a[np.abs(X - x) < r + 4] = hx('140e1c'); m = np.abs(X - x) < r; grain = np.sin(Y * .16 + 2.2 * np.sin(X * .05 + Y * .012)); s.a[m] = ramp(clip(1. - .95 * v + .05 * (grain > .5)), [(0, '34242c'), (.5, '7c5448'), (1, 'c49878')])[m]
    for y in (24, 60, 300): q = np.abs(X - x) < w * 1.22; s.a[(np.abs(X - x) < w * 1.22 + 4) & (np.abs(Y - y) < 15)] = hx('140e1c'); s.a[q & (np.abs(Y - y) < 11)] = ramp(clip(1.1 - (X - x + 95) / 190), [(0, '34242c'), (.5, '8c6050'), (1, 'd8ac88')])[q & (np.abs(Y - y) < 11)]
    s.a[Y > 316] = s.a[Y > 316] * .5; rect(s, x - 62, 122, x + 62, 196, '241418'); rect(s, x - 58, 126, x + 58, 192, 'dcb47c'); rect(s, x - 58, 126, x + 58, 131, 'fce4b4'); f32(s); write(s, 'Oldest', x - 40, 156, 10, '5c3428', 441, k=2.); [ell_(s, x + dx, 134, 2.6, 2.6, '5c3428') for dx in (-50, 50)]; pic(s, sm('farmer', 'holds', 0), 524, 350, 3); pic(s, sm('speck', 'talk', 0), 598, 354, 3); return done(f32(two(s, 74, rider='dot')))


def rusk_empty_fields():
    """All of them stand with baskets and look up. Nothing falls."""
    s = field_(b=1)
    for w, x, y, k in (('a', 340, 326, 2), ('e', 418, 330, 2), ('b', 590, 326, 2)): pic(s, sm(w, 'up', 0, nod=-12), x, y, k); basket_(s, x - 34, y + 2, .8)
    pic(s, sm('farmer', 'talk', 0, nod=-4), 506, 350, 3); basket_(s, 446, 352, 1.15); return done(f32(two(s, 88, rider='dot')))


def rusk_two_empty_chairs():
    """Far above is the underside of the table, large shoes stand around it, and two chairs are empty."""
    s = Stage(); X, Y = XY(); n = noise(480, 640, 70, 3, 5) - .5; s.a[:] = ramp(clip(1.05 - Y / 420 + .12 * n), [(0, '3c2c40'), (.5, '9c7078'), (1, 'f4c898')]); f32(s); s.glow(320, 110, 330, 120, 'ffe4b8', .4); f32(s)
    # the table from below: a trapeze of boards
    t = (Y - 0) / 96; q = (Y < 96) & (np.abs(X - 320) < 330 - 70 * t); s.a[q] = ramp(clip(.3 + .3 * n + .3 * t), [(0, '241828'), (1, '8c6050')])[q]; [s.a.__setitem__(q & (np.abs(X - 320 - (x - 320) * (1 - .2 * t)) < 1.2), hx('1c1220')) for x in range(20, 640, 66)]; s.a[(np.abs(Y - 96) < 3) & (np.abs(X - 320) < 262)] = hx('fce0b0')
    def leg(x0, x1, y0, y1, w, c, d): m = (Y > y0) & (Y < y1) & (np.abs(X - x0 - (x1 - x0) * (Y - y0) / (y1 - y0)) < w * (.6 + .4 * (Y - y0) / (y1 - y0))); e = (Y > y0) & (Y < y1) & (np.abs(X - x0 - (x1 - x0) * (Y - y0) / (y1 - y0)) < w * (.6 + .4 * (Y - y0) / (y1 - y0)) + 3); s.a[e] = hx('1c1220'); s.a[m] = hx(c); s.a[m & (X < x0 + (x1 - x0) * (Y - y0) / (y1 - y0) - w * .2)] = hx(d)
    leg(116, 74, 90, 330, 17, '6c4844', 'a87860'); leg(524, 566, 90, 330, 17, '6c4844', 'a87860')
    # two empty chairs, seen from below: a seat and four legs each, and light where somebody would sit
    for x in (236, 404):
        s.glow(x, 170, 80, 60, 'fff0d0', .5); f32(s); s.a[(np.abs(X - x) < 56 - (Y - 150) * .3) & (np.abs(Y - 160) < 13)] = hx('1c1220'); s.a[(np.abs(X - x) < 53 - (Y - 150) * .3) & (np.abs(Y - 160) < 10)] = hx('3c6c74'); s.a[(np.abs(X - x) < 53 - (Y - 150) * .3) & (np.abs(Y - 152) < 2.4)] = hx('6cb0b0'); [leg(x + a, x + b, 172, y, 6, '7c5448', 'bc8c6c') for a, b, y in ((-30, -36, 286), (30, 36, 286), (-42, -56, 318), (42, 56, 318))]
    # the shoes of all the others
    for x, y, k, a, b, fl in ((40, 330, 1.5, '3c5070', '6c8cb0', 1), (600, 330, 1.5, '34583c', '64985c', -1), (152, 296, 1.0, '6c4c3c', 'a47c5c', 1), (492, 296, 1.0, '4c3c5c', '8c74a0', -1)):
        u, v = (X - x) * fl / k, (Y - y) / k; o = lambda g: ((np.hypot(u / (40 + g), (v + 8) / (17 + g)) < 1) & (v < g) | (u > -38 - g) & (u < -8 + g) & (v > -54 - g) & (v < g)); s.a[o(2.4)] = hx('140e1c'); s.a[o(0)] = hx(a); s.a[o(0) & (v < -14 - .008 * (u - 6) ** 2) & (u > -30)] = hx(b); s.a[(np.abs(u) < 42) & (np.abs(v - .5) < 3)] = hx('1c1220')
    f32(s); [pic(s, sm(w, 'up', 0, nod=-10), x, 344, 2) for w, x in (('farmer', 388), ('a', 452))]; pic(s, riva_s('rest', 1, nod=-14, rider='dot'), 206, 346, 2); pic(s, tau_s('rest', 1, nod=-14), 278, 347, 2); return done(f32(s))


def rusk_im_a_beetle():
    """Do not eat it. It is a beetle."""
    s = field_(); pic(s, foe(raisin), 462, 348, 2); return done(f32(two(s, 92, rider='dot')))


def rusk_just_a_small_one():
    """A chair creaks, and an enormous hand takes a roll, a small one."""
    s = Stage(); X, Y = XY(); n = noise(480, 640, 70, 3, 6) - .5; s.a[:] = ramp(clip(.92 - Y / 640 + .12 * n), [(0, '7c5458'), (.6, 'e4ac84'), (1, 'fff0d0')]); f32(s); q = Y > 250; s.a[q] = ramp(clip(1.1 - (Y - 250) / 100 + .1 * np.sin(Y * .5 + 2 * np.sin(X * .02))), [(0, '4c2c30'), (.6, 'a87058'), (1, 'e8b48c')])[q]; rect(s, 0, 248, 640, 252, 'fff0d0'); f32(s)
    ell_(s, 250, 272, 176, 24, '7c4c4c'); ell_(s, 250, 266, 172, 24, 'c4cce4'); ell_(s, 250, 262, 168, 22, 'f8fcff'); ell_(s, 250, 262, 122, 14, '5c7cbc'); ell_(s, 250, 262, 116, 13, 'e8eef8')
    def roll(x, y, k): ell_(s, x, y, 66 * k, 40 * k, '4c2414'); m = np.hypot((X - x) / (62 * k), (Y - y) / (36 * k)) < 1; s.a[m] = ramp(clip(.75 - (Y - y) / (70 * k) - (X - x) / (260 * k)), [(0, '94501c'), (.5, 'd8943c'), (1, 'fce0a0')])[m]; [s.a.__setitem__(m & (seg(X, Y, (x + d * k, y - 26 * k), (x + (d + 12) * k, y + 4 * k)) < 5 * k), hx('fcecc4')) for d in (-34, -8, 18)]
    roll(160, 232, 1.); roll(322, 236, .8); roll(244, 222, 1.06)
    # his paw: soft fur the color of cream, a sleeve of white wool
    f_ = lambda a, b, w0, w1, c, g: s.a.__setitem__((lambda d, t: d < w0 + (w1 - w0) * t + g)(seg(X, Y, a, b), clip(((X - a[0]) * (b[0] - a[0]) + (Y - a[1]) * (b[1] - a[1])) / ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2))), hx(c))
    for g, c in ((4, '4c2c28'), (0, 'e8bc84')): f_((640, 30), (430, 130), 62, 54, c, g); f_((430, 130), (340, 168), 54, 40, c, g); [f_((362 + d, 160 + e), (286 + 1.2 * d, 190 + 1.5 * e), 19, 15, c, g) for d, e in ((-8, -16), (0, 4), (14, 22))]; f_((420, 172), (330, 240), 20, 15, c, g)
    f_((620, 14), (430, 108), 36, 30, 'fce4bc', 0); [f_((352 + d, 154 + e), (292 + 1.2 * d, 180 + 1.5 * e), 7, 5, 'fce4bc', 0) for d, e in ((-8, -16), (0, 4), (14, 22))]; [ell_(s, x, y, 9, 7, 'f0a08c') for x, y in ((278, 168), (288, 198), (304, 226), (328, 242))]
    for g, c in ((4, '4c5c84'), (0, 'dce8f8')): f_((650, 20), (520, 84), 84, 78, c, g)
    [f_((650 - 40 * i, -60 + 20 * i), (680 - 40 * i, 90 + 20 * i), 7, 7, 'b4c8e8', 0) for i in range(1, 4)]; r = np.random.default_rng(4); [(ell_(s, x, y, a + 1, a, '94501c'), ell_(s, x, y, a - .6, a - 1, 'fcd890')) for x, y, a in zip(r.uniform(180, 430, 26), r.uniform(200, 330, 26), r.uniform(2, 5.4, 26))]; f32(s); return done(f32(s))


def rusk_snowing_crumbs():
    """It rains, and all baskets go up."""
    s = field_('snow'); s.glow(340, 120, 320, 180, 'ffe8c0', .3); f32(s)
    for w, x, y, k, an in (('a', 330, 326, 2, 'glad'), ('e', 404, 330, 2, 'up'), ('b', 588, 326, 2, 'glad'), ('child', 456, 350, 3, 'glad'), ('farmer', 536, 350, 3, 'up')): pic(s, sm(w, an, 0, nod=-10), x, y, k); basket_(s, x, y - (52 if k == 3 else 53) * k * (.8 if w == 'child' else 1.), .8 * k / 2, 4)
    two(s, 88, rider='dot'); r = np.random.default_rng(8); [(ell_(s, x, y, a + 1.4, a + .6, '7c4c24'), ell_(s, x, y, a, a * .8, E_), ell_(s, x - 1, y - 1, a * .5, a * .4, 'fff4d0')) for x, y, a in zip(r.uniform(0, 640, 60), r.uniform(0, 330, 60), r.uniform(3, 9, 60))]; return done(f32(s))


def statue_():
    """Emil, baked twice: his picture in the colors of rusk."""
    im, ox, oy = emil_('idle', 0); a = np.array(im).astype(float); l = a[..., :3] @ np.array([.3, .59, .11]); P = np.array([[int(h[i:i + 2], 16) for i in (0, 2, 4)] for h in ('4c2814', '84501c', 'b87c34', 'dca858', 'f4d08c', 'fcecc0')], float); a[..., :3] = P[np.clip((l / 256 * 6).astype(int), 0, 5)]; return np.uint8(a), ox, oy


def rusk_monument():
    """A giant on the edge of a chair, made of rusk. They call him the Generous."""
    s = field_(b=2); X, Y = XY(); s.glow(400, 170, 200, 160, 'ffe4b0', .4); f32(s)
    for x0, x1, y0, y1 in ((318, 486, 288, 340), (336, 468, 262, 290)): rect(s, x0 - 3, y0 - 3, x1 + 3, y1 + 2, '2c1810'); rect(s, x0, y0, x1, y1, 'c08c4c'); rect(s, x0, y0, x1, y0 + 5, 'f4d49c'); [rect(s, x, y0 + 5, x + 2, y1, '94602c') for x in range(int(x0) + 20, int(x1), 28)]
    pic(s, statue_(), 402, 262, 3); rect(s, 362, 298, 442, 326, '4c2814'); rect(s, 365, 301, 439, 323, 'fcecc0'); [rect(s, 374, y, 374 + w, y + 3, '84501c') for y, w in ((307, 54), (314, 38))]; pic(s, sm('farmer', 'points', 0), 560, 350, 3); return done(f32(two(s, 84, rider='dot')))


def rusk_nobody_wanted_to_start():
    """Breakfast. They are large again, and nobody may tell him."""
    s = galley_(.46); X, Y = XY(); pic(s, emil_('idle', 2), 470, 340, 4); pic(s, tau('sit', 0), 118, 338, 4); pic(s, riva('sit', 0), 250, 336, 4); table_edge(s, 274); f32(s)
    ell_(s, 372, 276, 58, 9, '5c6488'); ell_(s, 372, 273, 55, 8, 'f8fcff'); [(ell_(s, x, 262, 22, 14, '4c2414'), ell_(s, x, 262, 20, 12, 'd8943c'), ell_(s, x - 5, 257, 9, 5, 'fce0a0')) for x in (350, 390)]; r = np.random.default_rng(3); [ell_(s, x, y, 2.4, 1.8, 'fce0a0') for x, y in zip(r.uniform(420, 540, 18), r.uniform(268, 300, 18))]; return done(f32(s))


def rusk_all_wound_up():
    """A reel of thread waits at the small door."""
    import story_spoon as SS
    s = field_(b=5); dim(s, .86); X, Y = XY(); rect(s, 470, 60, 640, 330, '1c1424'); rect(s, 474, 64, 640, 326, '5c4450'); rect(s, 474, 64, 640, 70, '94747c'); x = 556
    for g, c in ((9, '2c1810'), (6, 'dcac70'), (0, '34747c')): s.a[(np.abs(X - x) < 48 + g) & (Y < 326) & ((Y > 172) | (np.hypot((X - x) / (48 + g), (Y - 172) / (48 + g)) < 1))] = hx(c)
    [s.a.__setitem__((np.abs(X - q) < 1.2) & (Y > 136) & (Y < 324), hx('1c4c58')) for q in (532, 556, 580)]; ell_(s, 588, 240, 4.4, 4.4, 'f4cc50'); f32(s); s.glow(430, 260, 120, 100, 'ffe0b0', .3); f32(s); pic(s, rider('bobbin', 0), 416, 346, 5); pic(s, tau_s('rest', 1, nod=8), 88, 370, 4); pic(s, riva_s('rest', 1, rider='dot', nod=8), 226, 368, 4); return done(f32(s))


def rusk_logbook():
    """It rains crumbs because of him."""
    s = paper_(Stage()); s.a = s.a * .95; X, Y = XY(); [s.a.__setitem__(np.abs(Y - y) < .8, hx('c4c0c8')) for y in range(84, 330, 44)]; s.a[np.abs(X - 70) < 1] = hx('e0b48c'); f32(s); write(s, 'It rains crumbs', 96, 124, 13, '3c4c8c', 445, k=2.4); write(s, 'because Emil sits', 96, 168, 13, '3c4c8c', 446, k=2.4); write(s, 'on the edge.', 96, 212, 13, '3c4c8c', 447, k=2.4); r = np.random.default_rng(6); [(ell_(s, x, y, a + 1, a, 'a87440'), ell_(s, x, y, a - .6, a - 1, 'f8dca4')) for x, y, a in zip(r.uniform(380, 570, 16), r.uniform(240, 312, 16), r.uniform(2.4, 6, 16))]; return end_page(f32(s))


def rusk_counted_that_hill():
    """Night under the table. The last crumb is carried home, and a long warm hill has turned round."""
    s = field_(b=2); dim(s, .42, (.80, .90, 1.45)); X, Y = XY(); n = noise(480, 640, 8, 3, 6) - .5; top = 178 + 60 * ((X - 330) / 420) ** 2 * 1.5 + 9 * np.sin(X / 70); edge = 5 * np.abs(np.sin(X * .37)) + 3 * np.sin(X * .13); m = Y > top - edge; s.a[Y > top - edge - 4] = hx('120e20'); v = clip((Y - top) / 150); s.a[m] = ramp(clip(.78 - .62 * v + .30 * n + .10 * np.sin(X * .5 + Y * .25)), [(0, '241c34'), (.45, '6c4c48'), (.8, 'a87c5c'), (1, 'dcb084')])[m]
    r = np.random.default_rng(2); [s.a.__setitem__(m & (seg(X, Y, (x, y), (x + 7, y + 10)) < 1.), hx(c)) for x, y, c in zip(r.uniform(0, 640, 150), r.uniform(186, 320, 150), r.choice(['e4bc90', '4c3440'], 150))]; s.a = s.a * np.where(m, .74, 1)[..., None]; f32(s); q = Y > 318 + 2 * np.sin(X / 20); s.a[q] = hx('2c2234'); f32(s); s.glow(200, 130, 220, 120, '8c9ce0', .20); f32(s)
    big_ = kingantbig.draw(kingantbig.frames()['idle'][0] | dict(la=(-40, 58), nod=-10))[0]; pic(s, (big_, kingantbig.OX, kingantbig.H - kingantbig.OY), 520, 350, 2); A = kingant.frames()['idle']; [pic(s, (kingant.draw(A[i] | dict(cup=0., crownless=1., handN=(6, 34, 6), handF=(8, 34, -6)))[0], kingant.OX, kingant.H - kingant.OY), x, 348, 2) for x, i in ((150, 0), (262, 3))]
    for g, c in ((3, '2c1810'), (0, 'b08050')): [ell_(s, x, y + 13, a + g, b + g, c) for x, y, a, b in ((222, 254, 58, 20), (188, 250, 30, 22), (252, 248, 34, 24))]
    [ell_(s, x, y + 13, a, b, 'd8b080') for x, y, a, b in ((184, 243, 20, 11), (246, 240, 24, 12), (216, 248, 14, 9))]; [ell_(s, x, y + 13, 3, 2, '7c5434') for x, y in ((200, 260), (232, 262), (262, 256), (176, 256), (222, 243))]; f32(s)
    return end_page(f32(s))


SCENES = dict(rusk_oldest_table_leg='das-aelteste-tischbein', rusk_empty_fields='leere-felder', rusk_two_empty_chairs='zwei-leere-stuehle', rusk_im_a_beetle='ich-bin-ein-kaefer', rusk_just_a_small_one='nur-ein-kleines', rusk_snowing_crumbs='es-schneit', rusk_monument='das-denkmal', rusk_nobody_wanted_to_start='niemand-wollte-anfangen', rusk_all_wound_up='aufgewickelt', rusk_logbook='logbuch', rusk_counted_that_hill='der-huegel')
NAMES = {n: n for n in SCENES}


if __name__ == '__main__':
    import sys
    for n in sys.argv[1:] or SCENES: globals()[n]().save(NAMES[n])
