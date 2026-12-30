"""The stills of the thirty-ninth act: somebody tells a plan, and in it nothing can go wrong. What is told is drawn with coloured pencils, what is true is not.

At night two people sit beside a rocking horse, and there is no joke in that picture."""
from story_beak import *
from story_bill import _I, _curve, tie_small
import applause, pencil, scene_told as ST, scene_piggy as SN

story_evenfield.MATS |= {k: v for k, v in ST.low.SEA.items() if k not in story_evenfield.MATS}
def drawn_(im, seed=1): return pencil.draw(im[0], seed), im[1], im[2]
def told(far='', show=NONE): return f32(place('toldplan', rays=.2, far=f'toldplan_{far}_far' if far else 'toldplan_far', show=show))
def tau_t(pose='idle', i=0): return tau(pose, i, look='told')
def riva_t(pose='idle', i=0): return riva(pose, i, look='told')
def night(s, x=320, y=250, r=170, k=.42):
    """Almost dark, and one place in it is not."""
    X, Y = XY(); s.a = s.a * np.array([k * .82, k * .88, k * 1.25], np.float32); f32(s); s.glow(x, y, r, r * .8, 'ffd898', .16); return f32(s)


def dents(s, x, y, k=3):
    """Fresh nicks in the wood of the horse."""
    X, Y = XY(); [s.a.__setitem__(seg(X, Y, (x + a * k, y + b * k), (x + (a + 5) * k, y + (b - 3) * k)) < .7 * k, hx(c)) for a, b in ((-6, -30), (2, -33), (-2, -26), (8, -29)) for c in ('5c3428',)]; return f32(s)


def told_fifteen_heads():
    """Fifteen heads under one lamp, and somebody begins to tell."""
    s = room(); pic(s, emil_('stand', 1), 372, 268, 1); pic(s, tau('rest', 1, nod=4), 156, 346, 2); pic(s, riva('rest', 1), 86, 344, 2); pic(s, foe(fenna, 'glad', 0), 430, 350, 1); pic(s, prop(SN.horse), 604, 344, 2); dents(s, 604, 344, 2); X, Y = XY(); s.a = s.a * (.42 + .66 * np.exp(-(((X - 320) / 250) ** 2 + ((Y - 190) / 170) ** 2)))[..., None] * np.array([1.06, .98, .90], np.float32); f32(s); pic(s, baron('call'), 520, 352, 2); rect(s, 317, 0, 323, 44, '3c2430'); m = (np.abs(X - 320) < 10 + (Y - 40) * .9) & (Y > 40) & (Y < 74); s.a[m] = hx('3c8c8c'); s.a[m & (Y > 68)] = hx('fcf0b0'); s.glow(320, 90, 260, 170, 'ffdc90', .30); return done(f32(s))


def paper_(s, seed=3):
    X, Y = XY(); n, f = noise(480, 640, 90, 3, seed) - .5, noise(480, 640, 5, 2, 8) - .5; s.a[:] = ramp(clip(.72 + .26 * n + .10 * f), [(0, 'e4d2aa'), (1, 'fffaec')]); return f32(s)


def pen_(s, pts, w=2.2, c='3c4c80', shake=1.6, r=None):
    r = r or np.random.default_rng(len(pts) + int(pts[0][0])); X, Y = XY()
    for p, q in zip(pts, pts[1:]):
        p, q = np.array(p, float), np.array(q, float); n = max(int(np.hypot(*(q - p)) / 22), 1); K = [p + (q - p) * t + r.normal(0, shake, 2) * (0 < t < 1) for t in np.linspace(0, 1, n + 1)]; [s.a.__setitem__(seg(X, Y, a, b) < w, hx(c)) for a, b in zip(K, K[1:])]


def hatch_(s, m, c, step=9., gap=.72, a=.8):
    X, Y = XY(); q = m & (((X * .8 + Y + 4 * np.sin(Y * .1) + 3 * np.sin(X * .06)) / step) % 1 < gap); s.a[q] = s.a[q] * (1 - a) + np.array(hx(c)) * a


def little(s, x, y, c, r):
    """One of the crew, as large as a thumb: a head, a coat, two legs."""
    X, Y = XY(); hatch_(s, np.hypot(X - x, Y - y + 32) < 7, 'f0c49c', 5, .85); hatch_(s, (np.abs(X - x) < 3 + (Y - y + 26) * .42) & (Y > y - 26) & (Y < y - 7), c, 5, .85, .9); pen_(s, ring_(x, y - 32, 7, 7), 1.5, r=r, shake=.7); pen_(s, [(x - 3, y - 25), (x - 9, y - 7), (x + 9, y - 7), (x + 3, y - 25)], 1.5, r=r, shake=.7); [pen_(s, [(x + d, y - 7), (x + d + 3, y)], 1.5, r=r, shake=.4) for d in (-4, 3)]


CREW = ('5c8cc8', 'e08048', 'a070c0', '58a878', 'e4b840', '4ca0a8', 'c870a0', '7c88b0', '98b850', 'b07850', '6c70c8', 'e09870', '5cb4c8', 'a88cd0', '88987c')
def told_one_missing():
    """The plan, as large as the wall: fifteen go in, fourteen come out. Only a finger points at it."""
    s = paper_(Stage()); X, Y = XY(); r = np.random.default_rng(6); hatch_(s, (X > 256) & (X < 384) & (Y > 96) & (Y < 300), 'f4cc70'); hatch_(s, (Y < 96) & (Y > 96 - (76 - np.abs(X - 320)) * .7), 'e8946c'); pen_(s, [(256, 300), (256, 96), (384, 96), (384, 300), (256, 300)], 2.6, r=r); pen_(s, [(242, 98), (320, 42), (398, 98)], 2.6, r=r); hatch_(s, (np.abs(X - 320) < 24) & (Y > 214) & (Y < 300), '6cb4b0'); pen_(s, [(296, 300), (296, 214), (344, 214), (344, 300)], 2.2, r=r); [pen_(s, [(x - 14, y - 14), (x + 14, y - 14), (x + 14, y + 14), (x - 14, y + 14), (x - 14, y - 14)], 1.8, r=r) for x in (286, 354) for y in (130, 178)]
    for i in range(15): little(s, 34 + 44 * (i % 5), 122 + 78 * (i // 5), CREW[i], r)                                     # in: three rows of five
    for i in range(14): little(s, 424 + 44 * (i % 5), 122 + 78 * (i // 5), CREW[i], r)                                     # out: one place stays empty
    for x in (238, 400): pen_(s, [(x - 10, 312), (x + 20, 312)], 2.4, 'c07828', r=r); pen_(s, [(x + 12, 305), (x + 21, 312), (x + 12, 319)], 2.4, 'c07828', r=r)
    s.a = s.a.astype(np.float64); minihopper.small(s.a, X, Y, hx, 296, 44, 2.); f32(s); L = [((640, 352), (604, 320), 11), ((604, 320), (600, 286), 6)]                                      # Emil's hand comes from below
    for g, c in ((2.4, '2c1c30'), (0, 'dca078')):
        for p, q, w in L: s.a[seg(X, Y, p, q) < w + g] = hx(c)
    s.a[seg(X, Y, (640, 352), (622, 336)) < 13] = hx('5c8c78'); s.a[seg(X, Y, (600, 290), (600, 286)) < 3] = hx('fce4c8'); return end_page(f32(s))


def big_baron(pose='call', k=4):
    """He, three times as large as the others. The pencil goes over him after he has grown, and he has brighter feathers than in truth."""
    im, ox, oy = baron(pose); a = np.array(im).astype(np.float32); on = a[..., 3] > 0; lum = a[..., :3].mean(-1); q = on & (lum > 30) & (lum < 150); a[q, :3] = np.clip(a[q, :3] * .8 + np.array([52, 50, 74]), 0, 255); im = a.astype(np.uint8).repeat(k, 0).repeat(k, 1); return drawn_((im, ox * k, oy * k), 3)


def wing(s, p, q, w=22):
    """A wing that holds on to something."""
    X, Y = XY(); p, q = np.array(p, float), np.array(q, float); d = q - p; t = np.clip(((X - p[0]) * d[0] + (Y - p[1]) * d[1]) / (d @ d), 0, 1); e = np.hypot(X - p[0] - t * d[0], Y - p[1] - t * d[1]) - w * (.62 + .5 * np.sin(np.pi * np.clip(t * .8 + .1, 0, 1))); s.a[e < 2] = hx('3c4c80'); s.a[e < -1] = hx('8c88e0'); hatch_(s, e < -1, '6460b8', 7, .7)


def told_everybody_claps():
    """And then they simply walk out, and everybody claps."""
    s = told('bare'); im = big_baron(); pic(s, im, 318, 350, 1); pic(s, tau_t('rest', 1), 128, 346, 2); pic(s, riva_t('rest', 1), 62, 344, 2); a = drawn_(foe(applause, 'ovation', 0), 2); [pic(s, a, x, y, 1, fl) for x, y, fl in ((520, 330, False), (580, 268, True), (500, 210, False), (118, 200, True), (588, 160, False))]; return done(f32(s))


def told_ship_and_cake():
    """The ship under one arm, a cake under the other. There was no reason for a cake."""
    s = told('bare'); ship = drawn_(tie_small(1.0, 6), 4); pic(s, ship, 176, 296, 1); pic(s, big_baron('idle'), 326, 352, 1); im = drawn_(prop(ST.cake), 5); pic(s, im, 486, 266, 2); X, Y = XY()
    wing(s, (398, 196), (462, 268)); wing(s, (262, 200), (190, 286))
    f32(s); [pen_(s, [(320 + 176 * np.cos(t), 190 - 130 * np.sin(t)), (320 + 214 * np.cos(t), 190 - 160 * np.sin(t))], 2.6, 'e0a030') for t in np.linspace(.3, 2.84, 9)]; return done(f32(s))


def told_i_was_hungry():
    """Back at the table. She has written everything down."""
    s = room(False); s.a = blurred(s.a, 3); f32(s); round_(s, 330, 300, 420); pic(s, baron('watch'), 520, 352, 4); pic(s, riva('rest', 1), 232, 348, 4); pic(s, tau('rest', 1), 92, 346, 3); X, Y = XY(); m = lambda g: (np.abs(X - 322 + (Y - 262) * .2) < 40 + g) & (np.abs(Y - 270) < 17 + g); s.a[m(3)] = hx('3c2430'); s.a[m(0)] = hx('fcf4e0'); [s.a.__setitem__(m(-6) & (np.abs(Y - y) < 1.2) & (X < x), hx('5c6ca0')) for y, x in ((260, 352), (268, 344), (276, 350))]; s.a[seg(X, Y, (300, 252), (284, 226)) < 3] = hx('e0ac40'); return done(f32(s))


HEAP = ((7, 330, 342), (1, 392, 344), (4, 452, 342), (6, 510, 346), (3, 426, 306), (5, 484, 306), (0, 366, 308), (2, 556, 346), (8, 300, 348))
def heap_of(s, dx=0):
    """All of them asleep in one great heap, and one blanket over the middle of it."""
    G = gang(False); M = (hush, nightmayor, oldcaptain, straightman, ringmaster, diva, archivist, beige, inspector)
    for j, (i, x, y) in enumerate(sorted(HEAP, key=lambda q: q[2])): F = M[i].frames()['down'][-2]; im = (M[i].draw(F | (dict(sleep=-1.) if 'sleep' in F else {}))[0], M[i].OX, M[i].H - M[i].OY); pic(s, im, x + dx, y, 1, j % 2 == 0)
    X, Y = XY(); c = X - 440 - dx; e = 318 + 10 * np.cos(c / 60) + .0009 * c * c; m = (np.abs(c) < 104) & (Y > e) & (Y < 352); q = (np.floor((c + 4 * np.sin(Y / 9)) / 22) + np.floor(Y / 16)) % 2 == 0; s.a[m] = hx('6c9cb4'); s.a[m & q] = hx('e8d8b0'); s.a[m & (Y < e + 4)] = hx('fcf4dc'); f32(s); return s


def told_the_heap():
    """Everybody sleeps in one heap. Only he sits awake beside the horse."""
    s = room(False); heap_of(s, 36); pic(s, prop(SN.horse), 252, 344, 3); dents(s, 252, 344); pic(s, tau('sit', 0), 124, 346, 3); night(s, 176, 250, 210); return done(f32(s))


def told_new_dents():
    """She has climbed over the inspector and sits down beside him."""
    s = room(False); heap_of(s, 130); s.a = blurred(s.a, 3); f32(s); pic(s, prop(SN.horse), 474, 346, 4); dents(s, 474, 346, 4); pic(s, tau('sit', 0), 100, 348, 4); pic(s, riva('sit', 0), 314, 348, 4, True); night(s, 220, 230, 250, .58); return done(f32(s))


def told_all_the_buttons():
    """The glass from the window sill, and every button that was in it."""
    s = room(False); s.a = blurred(s.a, 6); f32(s); night(s, 320, 260, 260, .5); T = np.array([.82, .82, .98], np.float32); pic(s, tau('rest', 1, nod=8), 176, 380, 5, tint=T); pic(s, riva('rest', 1, nod=4), 474, 380, 5, True, tint=T); X, Y = XY(); s.glow(326, 262, 130, 90, 'ffe0a0', .36); f32(s)
    m = lambda g: (np.abs(X - 384) < 21 + g) & (Y > 226 - g) & (Y < 276 + g); s.a[m(2)] = hx('3c5878'); s.a[m(0)] = s.a[m(0)] * .4 + np.array(hx('c4ecf4')) * .6; s.a[m(0) & (X < 370)] = hx('f4ffff'); rect(s, 360, 218, 408, 227, 'e0ac40')                                             # the glass, empty now
    for g, c in ((2.4, '2c1c30'), (0, '8c5840')): s.a[(np.hypot((X - 322) / (44 + g), (Y - 276) / (15 + g)) < 1) & (Y > 268 - g)] = hx(c)
    r = np.random.default_rng(4)
    for i in range(16):
        x, y = 322 + (i % 6 - 2.5) * 12 + 5 * (i // 6), 268 - 9 * (i // 6) + r.uniform(-2, 2); c = ('e0b048', 'c494d0', '64b4b0', 'f4ecdc', 'd89058', '7c98d8')[i % 6]; s.a[np.hypot(X - x, (Y - y) * 1.25) < 9] = hx('2c1c30'); s.a[np.hypot(X - x, (Y - y) * 1.25) < 7] = hx(c); [s.a.__setitem__(np.hypot(X - x - d, Y - y) < 1.3, hx('2c1c30')) for d in (-2.4, 2.4)]
    return done(f32(s))


def told_receipt():
    """Written below the plan."""
    s = paper_(Stage()); s.a = s.a * .94; f32(s); X, Y = XY(); r = np.random.default_rng(8); little(s, 96, 96, CREW[0], r); little(s, 140, 98, CREW[1], r); little(s, 184, 95, CREW[2], r); pen_(s, [(40, 118), (600, 114)], 2, r=r); pen_(s, [(226, 80), (270, 80)], 2.2, 'c07828', r=r); pen_(s, [(260, 72), (271, 80), (260, 88)], 2.2, 'c07828', r=r)
    write(s, 'One plan.', 96, 186, 14, '3c4c80', 91, k=2.6); write(s, 'It has a cake in it.', 96, 246, 14, '3c4c80', 92, k=2.6); x, y = 492, 236
    hatch_(s, (np.abs(X - x) < 62) & (Y > y - 34) & (Y < y + 18), 'f0c080'); hatch_(s, (np.abs(X - x) < 40) & (Y > y - 76) & (Y < y - 38), 'f0c080'); pen_(s, [(x - 62, y + 18), (x - 62, y - 34), (x + 62, y - 34), (x + 62, y + 18), (x - 62, y + 18)], 2.4, r=r); pen_(s, [(x - 40, y - 34), (x - 40, y - 76), (x + 40, y - 76), (x + 40, y - 34)], 2.4, r=r); [pen_(s, _curve([(x + a, y - q), (x + a + 10, y - q + 15), (x + a + 20, y - q)]), 2.2, 'b070b8', r=r) for q, A in ((34, range(-62, 60, 21)), (76, range(-40, 30, 20))) for a in A]; pen_(s, ring_(x, y - 88, 9, 9), 2.4, 'c07828', r=r); return end_page(f32(s))


# ---------------------------------------------------------------- after the end

def scissors(s, x, y, a, k=1.):
    X, Y = XY()
    for d in (-1, 1): t = np.radians(a + 16 * d); u = np.array([np.cos(t), np.sin(t)]); p = np.array([x, y]); [s.a.__setitem__(seg(X, Y, p - u * 6 * k, p + u * 34 * k) < w * k, hx(c)) for w, c in ((4, '24283c'), (2.4, 'd4dcf0'))]; q = p - u * 17 * k; m = np.abs(np.hypot(X - q[0], Y - q[1]) - 9 * k); s.a[m < 4 * k] = hx('24283c'); s.a[m < 2.4 * k] = hx('e0ac40')
    return f32(s)


def told_no_price():
    """Below the table, at night. He cuts off every price."""
    s = room(False); s.a = blurred(s.a, 4); f32(s); X, Y = XY(); s.a = s.a * np.array([.34, .34, .52], np.float32); f32(s); rect(s, 0, 40, 640, 74, '5c3440'); rect(s, 0, 40, 640, 48, '9c6450'); [rect(s, x, 74, x + 26, 352, '4c2c3c') for x in (26, 588)]; s.glow(330, 236, 280, 190, 'ffd488', .32); f32(s)
    pic(s, baron('reach'), 216, 348, 4, True); rect(s, 402, 268, 578, 350, '3c2430'); [parcel(s, x, y, w, h, c, i, tag_=False) for i, (x, y, w, h, c) in enumerate(((438, 282, 50, 44, 'teal'), (494, 280, 46, 56, 'plum'), (546, 284, 48, 40, 'leaf')))]; rect(s, 402, 276, 578, 350, '3c2430'); [rect(s, 405, y, 575, y + 21, c) for y, c in ((279, 'a4724c'), (303, '946444'), (327, '84583c'))]; parcel(s, 372, 268, 40, 34, 'cream', 1, tag_=False); scissors(s, 340, 238, -8, .9)
    [tag(s, x, y, .7, crossed=2, a=a) for x, y, a in ((316, 338, -12), (352, 346, 9), (290, 348, 20), (378, 338, -28))]; return done(f32(s))


SCENES = dict(told_fifteen_heads='fuenfzehn-koepfe', told_one_missing='der-gemalte-plan', told_everybody_claps='alle-klatschen', told_ship_and_cake='schiff-und-kuchen', told_i_was_hungry='ich-hatte-hunger', told_the_heap='der-haufen', told_new_dents='neue-kerben', told_all_the_buttons='alle-knoepfe', told_receipt='die-quittung', told_no_price='kein-preis')
NAMES = {n: n for n in SCENES}
