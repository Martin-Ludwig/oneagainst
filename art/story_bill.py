"""The stills of the thirty-fourth act, the begin of the golden saga: a bill for a childhood, and what is taken for it.

Gold belongs to the town, white to its paper. The kitchen stays as warm as it always was, until it is gone. Of the grandmother one sees nothing but a claw with eleven rings."""
from map import curve as _curve
from story_chair import *
from story_chair import _I
from story_evenfield import tie
from story_yesterday import GLYPHS, arc
import archivist, beige, diva, fenna, grabarm, hush, inspector, mrtare, nightmayor, oldcaptain, puddle, repossessor, ringmaster, scene_bill as SB, straightman, tinhelmet

for m_ in (grabarm, mrtare, repossessor): story_evenfield.MATS |= {k: v for k, v in m_.MATS.items() if k not in story_evenfield.MATS}
story_evenfield.MATS |= {k: v for k, v in SB.low.SEA.items() if k not in story_evenfield.MATS}
for k_, g_ in {'L': (.86, [[(0, 1.75), (.02, .02), (.8, 0)]]), 'H': (1.1, [[(0, 1.75), (.02, 0)], [(.96, 1.75), (.96, 0)], [(.02, .9), (.96, .94)]]), 'F': (.86, [[(.02, 0), (0, 1.75), (.8, 1.74)], [(.02, .96), (.64, .98)]]), 'M': (1.4, [[(0, 0), (.06, 1.75), (.66, .5), (1.24, 1.75), (1.3, 0)]]), '0': (.95, [arc(.45, .85, .44, .85, 90, 450, 18)]), '1': (.6, [[(.02, 1.36), (.34, 1.72), (.34, 0)]]), '2': (.95, [arc(.44, 1.26, .42, .46, 160, -40, 12) + [(.04, .02), (.9, .02)]]), '4': (1., [[(.62, 0), (.62, 1.7), (.02, .56), (.94, .56)]]), '6': (.95, [[(.76, 1.66), (.3, 1.2), (.04, .6)], arc(.46, .48, .42, .47, 90, 450, 14)]), '9': (.95, [arc(.46, 1.2, .42, .47, 90, 450, 14), [(.88, 1.2), (.8, .5), (.5, .02)]]), '3': (.9, [arc(.4, 1.3, .38, .42, 150, -80, 10), arc(.4, .44, .44, .44, 80, -150, 12)])}.items(): GLYPHS.setdefault(k_, g_)
CALM_ = dict(sheathed=True, bare=True); GOLD = ('5c3414', 'a8702c', 'e0ac40', 'fce08c'); PURPLE = ('2c1840', '4c2c68', '7c4c98', 'a87cc0')
def tau(pose='rest', i=1, look='bigbow', **kw): return getattr(hero, 'draw_' + look)(of(HF, pose, i, hero.stills()) | CALM_ | dict(axe=False) | kw)[0], hero.OX, hero.H - hero.OY
def riva(pose='rest', i=1, look='sash', **kw): return getattr(partner, 'draw_' + look)(of(PF, pose, i, partner.stills()) | dict(tool=False) | kw)[0], partner.OX, partner.H - partner.OY
tau_o, riva_o = (functools.partial(f, look='nest') for f in (tau, riva)); tau_h = functools.partial(tau, look='hat')          # the clothes before Ledger Lane, and the hat for The Drop
def baron(what='idle'): return story.baron(what)
def tare(an='idle', i=0, **kw): return foe(mrtare, an, i, **kw)


def pic(s, im, x, y, k, flip=False, tint=None): big(s, im, x, y, k, flip, tint=tint); return f32(s)


def tag(s, x, y, k=1., lines=1, crossed=False, a=0., col='fff4d8'):
    """A price tag on a string. crossed: how often its number has been crossed out."""
    X, Y = XY(); a = np.radians(a); U, V = (X - x) * np.cos(a) + (Y - y) * np.sin(a), -(X - x) * np.sin(a) + (Y - y) * np.cos(a); m = lambda g: (np.abs(U) < 24 * k + g) & (np.abs(V) < 13 * k + g) & (np.abs(V) < (U + 34 * k + g) * .9)
    s.a[m(2)] = hx('4c3040'); s.a[m(0)] = hx(col); s.a[np.hypot(U + 17 * k, V) < 3 * k] = hx('4c3040')
    for i in range(3): q = (np.abs(U - (-8 + 10 * i) * k) < 2.4 * k) & (np.abs(V) < 7 * k) & ((np.abs(V) > 4 * k) | (i != 1)); s.a[q] = hx('7c6c94')
    if crossed: [s.a.__setitem__(m(0) & (np.abs(V - (U - 4 * k) * t - o * k) < 1.7), hx('3c3060')) for t, o in ((.32, 0), (-.30, 1), (.05, -1))[:int(crossed)]]
    return f32(s)


def parcel(s, x, y, w, h, col, seed=0, tag_=True):
    """A parcel, packed by somebody who has taken a lot of trouble with it. x: its middle, y: its lower edge."""
    C_ = {'teal': ('1c4c58', '3c8c90', '84ccc4'), 'plum': ('4c2458', '8c5098', 'c494c8'), 'cream': ('8c7058', 'dcc498', 'fcf0cc'), 'navy': ('1c2850', '3c5498', '84a0dc'), 'leaf': ('24543c', '5c9858', 'acd080'), 'rose': ('7c3c54', 'c47c8c', 'f4bcc0')}[col]
    rect(s, x - w // 2 - 2, y - h - 2, x + w // 2 + 2, y + 2, '2c1c30'); rect(s, x - w // 2, y - h, x + w // 2, y, C_[1]); rect(s, x - w // 2, y - h, x + w // 2, y - h + max(4, h // 6), C_[2]); rect(s, x + w // 2 - 5, y - h, x + w // 2, y, C_[0]); rect(s, x - 4, y - h, x + 4, y, 'e8b84c'); rect(s, x - 4, y - h, x - 1, y, 'fce49c'); f32(s); X, Y = XY()
    for g, c in ((2, '5c3414'), (0, 'f4cc5c')): m = (np.abs(X - x) < 11 + g) & (np.abs(Y - y + h + 5) < np.abs(X - x) * .55 + 1.6 + g) & (Y < y - h + g); s.a[m] = hx(c)
    s.a[(np.abs(X - x) < 3) & (np.abs(Y - y + h + 4) < 4)] = hx('fff0b0')
    if tag_: tag(s, x + (6 if seed % 2 else -4), y - h * .42, .62, crossed=3, a=(-9, 7, 14)[seed % 3])
    return f32(s)


GIFTS = (('teal', 58, 40), ('cream', 44, 54), ('plum', 66, 34), ('navy', 40, 44), ('leaf', 54, 48), ('rose', 48, 36), ('cream', 62, 30))
def chest_(s, x, y, back=True):
    """The chest with what he has bought and never given away: fourteen parcels, two rows of seven."""
    for j, (dy, off) in enumerate(((-92, 1), (-56, 0))):
        for i in range(7): c, w, h = GIFTS[(i * 3 + 2 * j + 1) % 7]; parcel(s, x - 138 + 46 * i + 6 * off, y + dy + (i % 2) * 4, int(w * .8), int(h * .95), c, i + j)
    rect(s, x - 172, y - 66, x + 172, y + 2, '2c1c28'); X, Y = XY(); m = (np.abs(X - x) < 169) & (Y > y - 63) & (Y < y - 1); n = noise(480, 640, 40, 3, 4) - .5; s.a[m] = ramp(clip(.6 - (Y - y + 63) / 130 + .2 * n), [(0, '5c3428'), (.5, '945c3c'), (1, 'd09860')])[m]; s.a[m & ((Y - y + 63) % 21 < 2)] *= .7
    for q in (-150, 0, 150): rect(s, x + q - 10, y - 66, x + q + 10, y + 1, '7c5020'); rect(s, x + q - 8, y - 66, x + q + 8, y + 1, 'd8a03c'); rect(s, x + q - 8, y - 66, x + q - 3, y + 1, 'fce08c')
    rect(s, x - 174, y - 70, x + 174, y - 60, '5c3414'); rect(s, x - 172, y - 69, x + 172, y - 62, 'e0ac40'); return f32(s)


def basket(s, x, y, k=1., dented=True, buns=True):
    """The bread basket. dented: something heavy has lain on its rim."""
    X, Y = XY(); w = 92 * k; h = 54 * k; rim = lambda q: y - h + (15 * k * np.exp(-((q - x) / (44 * k)) ** 2) if dented else 0)
    if buns: [(s.a.__setitem__(np.hypot((X - x - dx * k) / (25 * k), (Y - y + (h - dy * k)) / (19 * k)) < 1.12, hx('4c2818')), s.a.__setitem__(np.hypot((X - x - dx * k) / (25 * k), (Y - y + (h - dy * k)) / (19 * k)) < 1, hx('d08c44')), s.a.__setitem__(np.hypot((X - x - (dx - 5) * k) / (15 * k), (Y - y + (h - (dy - 6) * k)) / (9 * k)) < 1, hx('f4c47c'))) for dx, dy in ((-62, -3), (62, -4))]
    e = np.abs(X - x) - (w - (Y - y + h) * .34); m = (e < 0) & (Y > rim(X)) & (Y < y); s.a[(e < 3) & (Y > rim(X) - 3) & (Y < y + 3)] = hx('3c2018'); r = np.floor((Y - y) / (9 * k)); c = np.floor((X - x + 8 * k * (r % 2)) / (16 * k)); t = ((X - x + 8 * k * (r % 2)) / (16 * k) - c); s.a[m] = ramp(clip(.35 + .5 * np.sin(t * 3.14) - (X - x) / w * .16), [(0, '7c4c24'), (.5, 'b87c3c'), (1, 'ecc07c')])[m]; s.a[m & ((Y - y) % (9 * k) < 1.8)] *= .66
    q = (np.abs(X - x) < w + 6 * k) & (np.abs(Y - rim(X)) < 6 * k); s.a[(np.abs(X - x) < w + 9 * k) & (np.abs(Y - rim(X)) < 8.6 * k)] = hx('3c2018'); s.a[q] = hx('d09c54'); s.a[q & (Y < rim(X) - 1)] = hx('f4d08c'); s.a[q & ((X + Y) % (14 * k) < 2.4)] *= .72; return f32(s)


def envelope(s, x, y, w=150, h=92, a=0.):
    """White, with a golden rim, and as heavy as an iron."""
    X, Y = XY(); a = np.radians(a); U, V = (X - x) * np.cos(a) + (Y - y) * np.sin(a), -(X - x) * np.sin(a) + (Y - y) * np.cos(a); q = lambda g: (np.abs(U) < w / 2 + g) & (np.abs(V) < h / 2 + g); s.a[np.roll(q(2), (8, 6), (0, 1))] *= .66; s.a[q(4)] = hx('5c3414'); s.a[q(1)] = hx('e0ac40'); s.a[q(1) & (V < -h / 2 + 3)] = hx('fff0a8'); s.a[q(-7)] = hx('fffaec')
    s.a[q(-7) & (np.abs(V - (-h / 2 + 7 + (w / 2 - np.abs(U)) * .80)) < 1.6) & (V < h * .1)] = hx('d4bc90'); d = np.hypot(U, V - h * .08); s.a[d < h * .19] = hx('5c3414'); s.a[d < h * .17] = hx('d89c34'); s.a[np.hypot(U + 2, V - h * .06) < h * .10] = hx('fce08c'); return f32(s)


def strip(s, pts, w=30, lines=True, dark_=.0):
    """The bill, unrolled along a way. Its lines never end."""
    X, Y = XY(); P = np.array(pts, float); P = _curve([tuple(p) for p in pts]); best = np.full(X.shape, 1e9); along = np.zeros(X.shape); L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(P, axis=0).T))]); side = np.zeros(X.shape); W_ = np.interp(np.arange(len(P)), np.linspace(0, len(P) - 1, len(w)), w) if np.ndim(w) else np.full(len(P), w)
    for i in range(0, len(P) - 3, 3):
        a, b = P[i], P[i + 3]; u = b - a; l = max(u @ u, 1e-6); t = clip(((X - a[0]) * u[0] + (Y - a[1]) * u[1]) / l); d = np.hypot(X - a[0] - t * u[0], Y - a[1] - t * u[1]) / W_[i] * 2; q = d < best; best = np.where(q, d, best); along = np.where(q, L[i] + t * np.sqrt(l), along); side = np.where(q, np.sign((X - a[0]) * u[1] - (Y - a[1]) * u[0]) * d, side)
    s.a[best < 1.16] = hx('5c4450'); m = best < 1; s.a[m] = hx('fffaec'); s.a[m & (side > .72)] = hx('dcc8a4')
    if lines: r = np.random.default_rng(3).uniform(.1, .62, 600); s.a[m & (along % 9 < 3) & (side > -.66) & (side < r[(along // 9).astype(int) % 600])] = hx('9484a8')
    return f32(s)


def egg(s, x, y, k=1.):
    X, Y = XY(); el = lambda dy, a, b: np.hypot((X - x) / (a * k), (Y - y - dy * k) / (b * k)); s.a[(el(-20, 14, 18) < 1.12) & (Y < y - 14 * k)] = hx('4c3440'); s.a[(el(-20, 14, 18) < 1) & (Y < y - 14 * k)] = hx('fff4e4'); s.a[(np.hypot((X - x + 4 * k) / (5 * k), (Y - y + 27 * k) / (6 * k)) < 1)] = hx('ffffff')
    m = (np.abs(X - x) < (13 + (y - Y) * .12 / k) * k) & (Y > y - 17 * k) & (Y < y); s.a[(np.abs(X - x) < 17 * k) & (Y > y - 20 * k) & (Y < y + 3)] = hx('241c34'); s.a[(np.abs(X - x) < 15 * k) & (Y > y - 18 * k) & (Y < y)] = hx('3c8c90'); s.a[(np.abs(X - x + 9 * k) < 3 * k) & (Y > y - 18 * k) & (Y < y)] = hx('84ccc4'); return f32(s)


# ---------------------------------------------------------------- breakfast

def bill_gold_envelope():
    """On the bread lies an envelope with a golden rim, and it is so heavy that the basket gives way."""
    s = f32(kitchen(None, .46)); s.a = blurred(s.a, 2); f32(s); pic(s, baron('sit'), 124, 312, 3, True); table_edge(s, 268); basket(s, 336, 306, 1.15); envelope(s, 336, 214, 168, 96, 3); pic(s, emil_('stand', 0), 528, 306, 3); egg(s, 206, 300, 1.2); return done(f32(s))


def bill_rolls_out():
    """It opens by itself, rolls over the table and across the floor, and out of the hatch."""
    s = f32(kitchen(None, .42)); X, Y = XY(); rect(s, 498, 60, 640, 316, '2c2438'); rect(s, 508, 70, 640, 316, 'fce8b4'); m = (X > 508) & (Y > 240 + 6 * np.sin(X / 20)) & (Y < 316); s.a[m] = hx('a8c878'); s.glow(590, 190, 260, 300, 'ffe8a8', .55); f32(s)
    pic(s, riva_o('sit', 0, nod=-6), 60, 334, 3); pic(s, tau_o('sit', 0, nod=-6), 170, 338, 3); round_one(s, 268, 282, 132); basket(s, 214, 274, .5); envelope(s, 292, 262, 70, 38, -4); strip(s, [(316, 268), (366, 274), (398, 288), (404, 316), (440, 326), (520, 312), (574, 296)], [30, 32, 34, 36, 38, 34, 28])
    x, y = 584, 288; [s.a.__setitem__(np.hypot(X - x, Y - y) < r, hx(c)) for r, c in ((23, '5c4450'), (20, 'fffaec'), (14, 'b8a4b4'), (12, 'fffaec'), (7, 'b8a4b4'), (5, 'fffaec'))]; [s.a.__setitem__((np.abs(Y - y - q) < 1.6) & (X > x + 28) & (X < x + 28 + l), hx('ffffff')) for q, l in ((-12, 22), (0, 28), (12, 18))]; f32(s); pic(s, emil_('stand', 1), 382, 270, 2, True); return done(f32(s))


def bill_lullabies():
    """The roll from near by. Somebody has counted everything."""
    s = f32(kitchen(None, .26)); s.a = blurred(s.a, 5); f32(s); table_edge(s, 40, ('3c2428', '7c5038', 'a87850')); X, Y = XY(); m = lambda g: (np.abs(X - 320) < 214 + g) & (Y > 26 - g) & (Y < 330 + g); s.a[np.roll(m(2), (8, 8), (0, 1))] *= .6; s.a[m(4)] = hx('5c3414'); s.a[m(0)] = hx('e0ac40'); n = noise(480, 640, 60, 3, 5) - .5; q = (np.abs(X - 320) < 205) & m(0); s.a[q] = ramp(clip(.7 + .4 * n), [(0, 'f0e0bc'), (1, 'fffcf0')])[q]
    for y in (24, 326): r = np.abs(Y - y) < 15; w = np.abs(X - 320) < 230; s.a[(np.abs(Y - y) < 18) & (np.abs(X - 320) < 233)] = hx('5c4450'); s.a[r & w] = hx('f4e8cc'); s.a[r & w & (Y < y - 5)] = hx('ffffff'); s.a[r & w & (Y > y + 7)] = hx('ccb898')
    f32(s); L_ = (('Meals', '1,204', 78), ('Lullabies', '11', 132), ('Looking up when', '', 186), ('he came home', '1', 220))
    for i, (a, b, y) in enumerate(L_): write(s, a, 140, y, 14.6, '3c3464', 5 + i, k=2.6); b and write(s, b, 470 if len(b) < 3 else 424, y, 14.6, '8c5c1c', 9 + i, k=2.6)
    for y in (100, 154, 242): rect(s, 138, y, 506, y + 2, 'd8c8b0')
    write(s, 'See over', 392, 288, 10.6, '7c7490', 4, k=2.2); s.glow(320, 180, 420, 300, 'ffe8b0', .16); return done(f32(s))


def bill_head_in_the_basket():
    """The Baron has put his head into the bread basket. It is dark in there, and it smells of rolls."""
    s = f32(kitchen(None, .46)); pic(s, riva_o('sit', 0), 74, 326, 3); pic(s, tau_o('sit', 0), 184, 330, 3); pic(s, baron('bow'), 494, 384, 3); table_edge(s, 292); basket(s, 424, 326, 1.35, False, False); return done(f32(s))


def bill_nestborough():
    """A tree with a whole town in it. Above everything shines, and below half a piano comes past."""
    s = Stage(); X, Y = XY(); n, f = noise(480, 640, 80, 3, 5) - .5, noise(480, 640, 6, 2, 8) - .5; s.a[:] = ramp(clip(Y / 340 + .10 * n), [(0, 'fcd478'), (.45, 'fcecb4'), (1, 'a8ccb4')]); f32(s); r = np.random.default_rng(7)
    for y0, c, d in ((286, '7cac90', '5c9484'), (310, '5c9468', '3c7454')): t = y0 + 8 * np.sin(X / 50 + y0); s.a[Y > t] = hx(d); s.a[(Y > t) & (Y < t + 6)] = hx(c)
    B = [((372, 206), (170, 176), 15), ((372, 160), (610, 118), 17), ((372, 118), (108, 84), 15), ((372, 236), (590, 214), 12)]
    for a, b, w in B: d = seg(X, Y, a, b); t = clip((X - a[0]) / (b[0] - a[0])); y_ = a[1] + (b[1] - a[1]) * t; q = d < w * (1 - .55 * t); s.a[d < w * (1 - .55 * t) + 2] = hx('4c3440'); s.a[q] = hx('946850'); s.a[q & (Y < y_ - 3)] = hx('d4a474')
    half = 56 + 40 * np.exp(-(Y / 60)) + 80 * (np.maximum(Y - 170, 0) / 130) ** 2; u = (X - 372 - 8 * np.sin(Y / 60)) / half; m = np.abs(u) < 1; s.a[m] = ramp(clip(.56 - .36 * u + .12 * np.sin(u * 9 + 4 * n) + .10 * n), [(0, '4c3440'), (.4, '7c5848'), (.7, 'ac7c58'), (1, 'e4b888')])[m]
    for x, y, a, b in ((60, 34, 130, 56), (230, 10, 160, 50), (420, 0, 170, 60), (590, 40, 120, 60), (330, 54, 90, 30)): e = np.hypot((X - x) / a, (Y - y + 5 * np.sin(X / 13) + 3 * np.sin(X / 5)) / b); q = e < 1; s.a[(e < 1.05) & ~q] = np.minimum(s.a[(e < 1.05) & ~q], hx('a88c34')); s.a[q] = ramp(clip(.8 - (Y - y) / (2.2 * b) + .5 * n + .2 * f), [(0, 'a88c30'), (.4, 'd0b03c'), (.75, 'f0d85c'), (1, 'fff8a8')])[q]
    f32(s); s.glow(380, 20, 420, 190, 'fff4a0', .5); f32(s)
    def house(x, y, k, c): e = (np.hypot((X - x) / (34 * k), (Y - y) / (20 * k)) < 1) & (Y > y - 5 * k); w = (np.abs(X - x) < 18 * k) & (Y > y - 32 * k) & (Y < y); s.a[(np.abs(X - x) < 20 * k) & (Y > y - 34 * k) & (Y < y)] = hx('3c2434'); s.a[w] = hx('f8e0b4'); rf = (np.abs(X - x) < (Y - y + 58 * k) * .9) & (Y > y - 58 * k) & (Y < y - 31 * k); s.a[np.roll(rf, -3, 0) | np.roll(rf, 3, 1) | np.roll(rf, -3, 1)] = hx('3c2434'); s.a[rf] = hx(c); s.a[(np.abs(X - x) < 5 * k) & (np.abs(Y - y + 18 * k) < 7 * k)] = hx('ffb84c'); s.a[(np.hypot((X - x) / (37 * k), (Y - y) / (23 * k)) < 1) & (Y > y - 7 * k)] = hx('4c2c28'); s.a[e] = hx('a87848'); s.a[e & ((X + Y) % 8 < 2)] = hx('dcb074'); f32(s)
    for x, y, k, c in ((186, 158, 1.1, '5c7cb4'), (256, 178, .8, '8c5c9c'), (130, 72, .9, '3c8c90'), (214, 88, 1., 'c88838'), (560, 108, 1.15, '8c5c9c'), (478, 130, .85, '3c8c90'), (548, 208, .9, '5c7cb4'), (470, 34, .8, 'e0ac40'), (320, 26, .9, 'e0ac40')): house(x, y, k, c)
    for x, y, L in ((282, 262, 20), (150, 246, 16), (610, 276, 22), (506, 268, 15)): a = np.radians(12 if x % 4 else -14); U, V = (X - x) * np.cos(a) + (Y - y) * np.sin(a), -(X - x) * np.sin(a) + (Y - y) * np.cos(a); q = lambda g: (np.abs(U) < 2 + g) & (np.abs(V) < L + g) | (np.abs(U) < 7 + g) & (np.abs(V - L) < 4 + g) | (np.abs(np.abs(U) - 6) < 1.4 + g) & (V > L) & (V < L + 13 + g); s.a[q(1.6)] = hx('5c6c88'); s.a[q(0)] = hx('f4f8ff')
    f32(s); pic(s, half_piano(), 500, 322, 3); pic(s, tie_small(), 118, 262, 1); return done(f32(s))


def tie_small(k=.5, turn=-3): im, ox, oy = tie(turn=turn, legs=False); w, h = int(im.shape[1] * k), int(im.shape[0] * k); a = np.asarray(_I.fromarray(im).resize((w, h), _I.BOX)).copy(); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); return a, int(ox * k), int(oy * k)


def half_piano():
    """The left half of a piano. Where it has been broken one sees its strings."""
    def paint(c):
        Q = rot('z', -15); T = lambda x, y, z=0: Q @ np.array([x, y, z], float) + (0, 26, 0); B = lambda x, y, z, w, h, d, m, e=.6: c.hull(T(x, y, z), slab(w, h, d, e), m, R=Q)
        B(-5, 4, 0, 16, 17, 7, 'plum', 1); B(-5, 21.6, 0, 17.4, 1.6, 8.4, 'plum'); B(-5, 11, 7.4, 12, 6, .6, 'goldn'); B(-5, 11, 8, 10.6, 4.8, .6, 'plum'); B(-6, -1, 11, 16, 2, 6, 'plum'); B(-6, 1.6, 12, 15, 1, 4.6, 'creamw', .2); [B(x, 3, 10.4, 1.1, 1, 2.8, 'inkn', .2) for x in (-18, -14, -8, -4, 0, 5)]; [B(12 + d, y, 0, 3.6, 3.4, 6, 'planks', .4) for d, y in ((1, 16), (-1, 9), (2, 1), (0, -8))]; [c.tube([T(12, y, 2), T(19, y + 3, 4), T(22, y + 9, 5)], [.7], 'goldn') for y in (0, 7, 14)]; [c.tube([T(x, -13, 8), T(x, -20, 10)], [2.2, 1.5], 'plum') for x in (-18, 6)]
    return made(76, 76, paint, -16, 14, 12)


# ---------------------------------------------------------------- below the tree

def drop_(**kw): return f32(place('drop', rays=.4, show=lambda x, k: k > .3 and not 200 < x < 520, **kw))
def bar(s, x, y, w, t, gold=True):
    rect(s, x - 5, y - 5, x + w + 5, y + 21, '1c1430'); rect(s, x, y, x + w, y + 16, '4c4468'); rect(s, x, y, x + int(w * t), y + 16, 'a89cc4')
    if gold: rect(s, x + int(w * .67), y, x + w, y + 16, 'fcc840'); rect(s, x + int(w * .67), y, x + w, y + 5, 'fff4a8')
    m = x + int(w * t); rect(s, m - 3, y - 9, m + 3, y + 25, 'ffffff'); return f32(s)


def bill_watch_the_gold():
    """The Baron points at the bar of the other one. Its last part is golden, and that is the moment."""
    s = drop_(); pic(s, riva_o('rest', 1), 60, 338, 3); pic(s, tau_h('rest', 1), 158, 340, 3); pic(s, foe(tinhelmet, 'raise', 1), 356, 322, 2); pic(s, baron('reach'), 556, 338, 2); bar(s, 258, 62, 196, .80); s.glow(430, 68, 90, 60, 'ffe070', .6); return done(f32(s))


def bill_fourteen_parcels():
    """In the sack of the polite man there was a chest, and in it lie fourteen parcels. The price on each is crossed out three times."""
    s = drop_(); chest_(s, 330, 318); pic(s, tau_o('rest', 1, nod=8), 74, 340, 3); pic(s, baron('watch'), 566, 340, 2); return done(f32(s))


# ---------------------------------------------------------------- the street of the accounts

def bill_every_wall():
    """Every wall is full of numbers, up to the roof. It says there who held a door open for whom."""
    s = f32(place('ledger', rays=.4, show=lambda x, k: k > .3)); pic(s, riva_o('rest', 1, nod=-12), 206, 338, 3); pic(s, tau_o('rest', 1, nod=-14), 312, 340, 3); pic(s, baron('idle'), 474, 338, 2); return done(f32(s))


def bill_page_two():
    """His page is the wall on the left, and it is the wall on the right. Walking is on page two."""
    s = Stage(); X, Y = XY(); n, f = noise(480, 640, 70, 3, 5) - .5, noise(480, 640, 6, 2, 8) - .5; s.a[:] = ramp(clip(.68 + .24 * n + .10 * f), [(0, 'a88468'), (.5, 'd8b88c'), (1, 'f4e0b8')]); [s.a.__setitem__(Y % 78 < 3, s.a[Y % 78 < 3] * .84)]; f32(s)
    for i, (l, x, y, c) in enumerate((('Hatched', 40, 40, '54405c'), ('First step, 1', 40, 80, '54405c'), ('Fell over, 214', 40, 120, '8c5c1c'), ('One floor', 364, 40, '54405c'), ('Looking up, 1', 364, 80, '8c5c1c'), ('Soup, 960', 364, 120, '54405c'))): write(s, l, x, y, 14, c, 3 + i, k=2.6)
    rect(s, 0, 300, 640, 480, '5c4050'); rect(s, 0, 300, 640, 306, 'a07c70'); m = (Y > 306) & (Y < 480); s.a[m] = ramp(clip((Y - 306) / 120 + .2 * n), [(0, '8c6860'), (1, '3c2838')])[m]; f32(s); s.glow(330, 170, 420, 280, 'fff0b8', .24); f32(s); pic(s, tau('rest', 1, nod=-8), 326, 344, 3); pic(s, baron('watch'), 470, 344, 2); return done(f32(s))


# ---------------------------------------------------------------- the curtain

def office(s=None):
    """A room of dark wood and one curtain that no lamp gets through."""
    s = s or Stage(); X, Y = XY(); n = noise(480, 640, 70, 3, 5) - .5; s.a[:] = ramp(clip(.44 + .3 * n + .07 * np.sin(X / 26)), [(0, '3c2438'), (.5, '6c4448'), (1, 'a4745c')]); s.a[(X % 64) < 3] *= .7; rect(s, 0, 296, 640, 480, '4c3040'); rect(s, 0, 296, 640, 302, 'a87c58'); m = Y > 302; s.a[m] = ramp(clip((Y - 302) / 110 + .3 * n), [(0, '8c6050'), (1, '2c1c30')])[m]; return f32(s)


def curtain_(s, x0, x1, y1=246):
    X, Y = XY(); m = (X > x0) & (X < x1) & (Y < y1); u = (X - x0) / 34; s.a[(X > x0 - 4) & (X < x1 + 4) & (Y < y1 + 3)] = hx('1c1028'); s.a[m] = ramp(clip(.42 + .36 * np.sin(u * 6.283 + .7 * np.sin(Y / 70)) - .1 * np.sin(u * 2)), [(0, '2c1444'), (.4, '4c2870'), (.75, '7444a0'), (1, 'a874cc')])[m]; q = m & (Y > y1 - 22); s.a[q] = hx('d8a03c'); s.a[q & (Y < y1 - 17)] = hx('fce08c'); s.a[q & ((X - x0) % 8 < 3) & (Y > y1 - 14)] = hx('8c5c24')
    rect(s, x0 - 22, 14, x1 + 22, 30, '5c3414'); rect(s, x0 - 22, 16, x1 + 22, 27, 'e0ac40'); rect(s, x0 - 22, 16, x1 + 22, 20, 'fff0a8'); [s.a.__setitem__(np.hypot(X - x, Y - 22) < 13, hx('e0ac40')) for x in (x0 - 26, x1 + 26)]; return f32(s)


def claw_(s, x, y, k=3, flip=False):
    """All that one ever sees of her: one claw, very calm, and on it eleven rings."""
    def paint(c):
        c.tube([(0, 70, 0), (0, 44, 0), (0, 34, 0)], [6, 5, 7], 'goldn'); c.hull((0, 66, 0), drum(4, 11, 20, 8), 'flannel'); c.hull((0, 61, 0), drum(1.4, 11.6, 20), 'papern'); r = 0
        for a, l, n in ((-46, 26, 4), (44, 24, 3), (0, 27, 4)):
            Q = np.array([np.sin(np.radians(a)), -np.cos(np.radians(a)), 0]); p = np.array([0, 33, 3. if a else 7.]); c.tube([p, p + Q * l], [3.4, 2.8], 'goldn'); c.tube([p + Q * l, p + Q * (l + 10) + (0, 0, -3)], [3, .5], 'inkn')
            for i in range(n): o = p + Q * (8 + 5.6 * i); c.hull(o, drum(1.5, 5, 16), 'silvern', R=rot('z', a)); c.blob(o + (0, 0, 5), 2.1, ('gem', 'plum', 'mint', 'mustard')[r % 4]); r += 1
    im = made(84, 88, paint, 0, 0, 12); return pic(s, im, x, y, k, flip)


def bill_the_curtain():
    """A counter, a heavy curtain, and one claw that turns the roll over and lays it back."""
    s = office(); rect(s, 214, 30, 470, 250, '140c20'); rect(s, 190, 250, 494, 318, '2c1828'); rect(s, 194, 254, 490, 318, '8c5c48'); rect(s, 186, 244, 498, 258, '3c2030'); rect(s, 188, 246, 496, 256, 'd8a868'); f32(s); strip(s, [(282, 250), (344, 252), (406, 250)], 20); claw_(s, 344, 262, 2); curtain_(s, 214, 470, 158); s.glow(344, 214, 130, 90, 'ffe8a0', .36); pic(s, riva('rest', 1), 52, 338, 3); pic(s, tau('rest', 1), 144, 340, 3); pic(s, tare('weighs', 1), 566, 380, 2); return done(f32(s))


def bill_mr_tare():
    """He weighs things, and she decides."""
    s = office(); curtain_(s, -40, 150, 330); s.a = blurred(s.a, 2); f32(s); s.glow(400, 160, 360, 320, 'ffe0a0', .30); f32(s); pic(s, tare('weighs', 2), 386, 700, 4); return done(f32(s))


def view(s, x0, y0, x1, y1, up=0):
    """A window to the outside, and in the evening light hangs the ship."""
    X, Y = XY(); m = (X > x0) & (X < x1) & (Y > y0) & (Y < y1); s.a[(X > x0 - 14) & (X < x1 + 14) & (Y > y0 - 14) & (Y < y1 + 14)] = hx('3c2030'); s.a[(X > x0 - 11) & (X < x1 + 11) & (Y > y0 - 11) & (Y < y1 + 11)] = hx('d8a03c'); s.a[(X > x0 - 11) & (X < x1 + 11) & (Y > y0 - 11) & (Y < y0 - 6)] = hx('fce89c'); s.a[m] = ramp(clip((Y - y0) / (y1 - y0)), [(0, 'fcc868'), (.5, 'fce8a8'), (1, 'fcf4d4')])[m]; keep = s.a.copy(); f32(s)
    for x, y, a, b in ((x0 + 30, y0 + 6, 90, 22), (x1 - 40, y0 + 2, 110, 30), (x0 + 10, y1, 80, 18)): q = m & (np.hypot((X - x) / a, (Y - y + 4 * np.sin(X / 9)) / b) < 1); s.a[q] = hx('d0b03c')
    pic(s, tie_small(.86, 3), (x0 + x1) // 2 - 6, y1 - 24 - up, 1); inside = s.a.copy(); s.a = np.where(m[..., None], inside, keep); rect(s, (x0 + x1) // 2 - 3, y0, (x0 + x1) // 2 + 3, y0 + 26, 'd8a03c'); return f32(s)


def bill_one_ship():
    """Through the window one sees it. He has never read out a higher number."""
    s = office(); view(s, 156, 30, 462, 240, 10); s.glow(310, 140, 330, 240, 'ffe0a0', .20); f32(s); pic(s, riva('rest', 1, nod=-6), 52, 340, 3, tint=np.array([.9, .86, .92], np.float32)); pic(s, tau('rest', 1, nod=-6), 144, 342, 3, tint=np.array([.9, .86, .92], np.float32)); pic(s, baron('watch'), 330, 342, 2); pic(s, tare('reads', 1), 566, 380, 2); return done(f32(s))


# ---------------------------------------------------------------- one home, received

def crown_(**kw): return f32(place('appraisal', rays=.4, far='appraisal_empty_far', **({'show': NONE} | kw)))
def gang(glad=True):
    """Those who have held on to the chain, as tall as they are beside the two: figure, x, y, turned round."""
    F = lambda m, a='idle', i=0, **kw: foe(m, a, i, **kw)
    return [(F(hush), 48, 298), (F(nightmayor, 'raise' if glad else 'idle', 0), 122, 302), (F(oldcaptain), 196, 296), (F(straightman), 252, 298), (F(ringmaster, 'raise' if glad else 'idle', 0), 316, 300), (F(diva, 'raise' if glad else 'idle', 0), 398, 300), (F(archivist), 466, 302), (F(beige), 536, 300), (F(inspector), 598, 304)]


def bill_we_won():
    """The arm lies on the ground. Out of the hatch rolls the round table, right into their arms, and the salt is still on it."""
    s = crown_(); X, Y = XY(); pic(s, foe(grabarm, 'down', 2), 548, 338, 2); pic(s, tie_small(1.25, 0), 190, 170, 1); G = gang()
    for i, x, y, fl in ((0, 40, 296, True), (3, 104, 292, True), (5, 164, 298, True), (2, 402, 296, False), (4, 452, 304, False)): pic(s, G[i][0], x, y, 1, fl)
    [s.a.__setitem__(seg(X, Y, (232 + 9 * i, 208 + 12 * i), (246 + 9 * i, 228 + 12 * i)) < 2, hx('fffdf0')) for i in range(2)]; f32(s); round_(s, 292, 292, 74); pic(s, emil_('stand', 1), 330, 286, 1); pic(s, riva('final', 1), 128, 344, 2); pic(s, tau('rest', 1), 208, 342, 2); pic(s, foe(fenna, 'glad', 0), 388, 344, 1); return done(f32(s))


def round_(s, x, y, w, tilt=0):
    """The round table on its one foot, with the salt on it."""
    round_one(s, x, y, w); X, Y = XY(); m = lambda g: (np.abs(X - x) < 9 + g) & (Y > y - 24 - g) & (Y < y - 2 + g); s.a[m(2)] = hx('3c3450'); s.a[m(0)] = hx('f4f8ff'); s.a[(np.abs(X - x) < 9) & (Y > y - 24) & (Y < y - 18)] = hx('a4b0c8'); [s.a.__setitem__((np.abs(X - x - q) < 1.2) & (np.abs(Y - y + 21) < 1.2), hx('3c3450')) for q in (-4, 0, 4)]; return f32(s)


def bill_second_claw():
    """From the other side comes a second one. It is not in a hurry."""
    s = crown_(); pic(s, tie_small(1.15, 2), 372, 214, 1); im, ox, oy = foe(grabarm, 'idle', 2); pic(s, (im, ox, oy), 142, 316, 2, True); [pic(s, a, int(x * .56 + 256), y + 40, 1, i % 2 > 0) for i, (a, x, y) in enumerate(gang(False)[1:8])]; pic(s, riva('rest', 1), 238, 344, 2); pic(s, tau('rest', 1), 300, 346, 2); return done(f32(s))


def cabinet_(s, night_=False, ship_=True):
    """The highest cabinet of all. One lamp burns in it, and below it is dark."""
    X, Y = XY(); n = noise(480, 640, 80, 3, 5) - .5; s.a[:] = ramp(clip(Y / 420 + .16 * n), [(0, '1c1c48' if night_ else '7c5488'), (1, '0c1028' if night_ else '3c2850')]); f32(s)
    for x, w, y0 in ((60, 120, 120), (580, 130, 96)):                                               # its neighbours, further down
        rect(s, x - w // 2, y0, x + w // 2, 480, '1c1430'); rect(s, x - w // 2 + 6, y0 + 8, x + w // 2 - 6, 480, '2c2048'); [rect(s, x - w // 2 + 6, y, x + w // 2 - 6, y + 5, '5c4060') for y in range(y0 + 70, 480, 72)]; [rect(s, x + d, y - h, x + d + 20, y, '443460') for y in range(y0 + 70, 480, 72) for d, h in ((-40, 34), (-8, 22), (18, 42))]
    rect(s, 128, 26, 512, 480, '1c1028'); rect(s, 134, 32, 506, 480, '6c3c30'); rect(s, 134, 32, 144, 480, 'a86844'); rect(s, 156, 58, 484, 250, '241838'); m = (X > 156) & (X < 484) & (Y > 58) & (Y < 250); s.a[m] = ramp(clip(1 - np.hypot((X - 320) / 210, (Y - 110) / 170)), [(0, '3c2850'), (.5, 'b07c50'), (1, 'fce8a8')])[m]; rect(s, 116, 20, 524, 38, '5c3414'); rect(s, 118, 22, 522, 35, 'e0ac40'); rect(s, 118, 22, 522, 27, 'fff0a8')
    rect(s, 284, 58, 356, 70, '5c3414'); rect(s, 288, 58, 352, 67, 'fff4c0'); rect(s, 134, 250, 506, 264, '3c2030'); rect(s, 134, 250, 506, 260, 'c88c54'); rect(s, 134, 250, 506, 254, 'f4c88c'); m = (X > 156) & (X < 484) & (Y > 264); s.a[m] = hx('1c1430'); f32(s)
    [rect(s, x, 330 - h, x + w, 330, '2c2044') for x, w, h in ((180, 40, 46), (240, 24, 30), (290, 60, 52), (376, 30, 36), (424, 44, 24))]
    if ship_: e = np.hypot((X - 320) / 120, (Y - 246) / 9) < 1; s.a[e] = hx('7c4c98'); s.a[e & (Y < 244)] = hx('a87cc0'); f32(s); pic(s, tie_small(.72, 0), 320, 242, 1)
    q = (X > 156) & (X < 484) & (Y > 58) & (Y < 250) & ((np.abs(X - Y * .7 - 232) < 9) | (np.abs(X - Y * .7 - 256) < 3)); s.a[q] = s.a[q] * .74 + .26; f32(s); s.glow(320, 90, 210, 190, 'ffe8a8', .36); return f32(s)


def bill_in_the_cabinet():
    """There it stands, as small as a toy, and one lamp shines on it."""
    s = cabinet_(Stage()); return done(f32(s))


def slip(s, a=-7, back=False, x=320, y=176, w=196, h=112):
    X, Y = XY(); a = np.radians(a); U, V = (X - x) * np.cos(a) + (Y - y) * np.sin(a), -(X - x) * np.sin(a) + (Y - y) * np.cos(a); cur = 5 * np.sin(U / 60); m = lambda g: (np.abs(U) < w + g) & (np.abs(V - cur) < h + g); s.a[np.roll(m(3), (18, 14), (0, 1))] *= .80; s.a[m(4)] = hx('5c4450'); n = noise(480, 640, 60, 3, 5) - .5; q = m(0); s.a[q] = ramp(clip(.72 + .3 * n - U / 1400), [(0, 'ecdcb8'), (1, 'fffdf4')])[q]; [s.a.__setitem__(q & (np.abs(U - e) < 4) & ((V + 200) % 16 < 7), hx('d8c4a0')) for e in (-w + 8, w - 8)]
    if not back: s.a[q & (np.abs(np.abs(V - cur) - h + 12) < 1.5)] = hx('d8a03c')
    return f32(s)


def bill_receipt():
    """A receipt sails down to them, to the place where it stood a moment ago."""
    s = crown_(); s.a = blurred(s.a, 3); f32(s); slip(s, -5); t = Stage()
    for i, (l, x, y, z, c) in enumerate((('One home,', 176, 130, 17, '3c3464'), ('received as', 180, 178, 13.6, '5c5478'), ('part payment.', 184, 222, 15, '8c5c1c'))): write(s, l, x, y, z, c, 6 + i, k=2.8)
    X, Y = XY(); f32(s); d = np.hypot(X - 456, Y - 122); s.a[(np.abs(d - 30) < 2.6) | (np.abs(d - 23) < 1.4)] = hx('7c5c9c'); [s.a.__setitem__(seg(X, Y, (456, 134), (456 + q, 110)) < 2.6, hx('7c5c9c')) for q in (-11, 0, 11)]; return done(f32(s))


def bill_none_of_it_will_do():
    """He has spent all his money. For each of them lies a parcel in there, and none of it is good enough."""
    s = crown_(); chest_(s, 372, 312); pic(s, riva('rest', 1, nod=6), 44, 338, 3); pic(s, tau('rest', 1, nod=6), 140, 342, 3); pic(s, baron('watch'), 588, 342, 2); return done(f32(s))


def bill_not_yet():
    """Emil has found his. It is as tall as he is, and he does not get it yet."""
    s = crown_(); s.a = blurred(s.a, 2); f32(s); s.glow(330, 190, 360, 260, 'ffe8a0', .26); f32(s); pic(s, baron('reach'), 474, 352, 4); pic(s, emil_('stand', 1), 150, 344, 5, True); parcel(s, 262, 340, 84, 96, 'teal', 1); return done(f32(s))


def bill_no_logbook():
    """The logbook is on the ship. So it stands on the back of the receipt."""
    s = Stage(); s = planks(s); s.a = s.a * .62; f32(s); slip(s, 3, True); X, Y = XY()
    for i, (l, x, y) in enumerate((('One table,', 300, 126), ('fifteen friends,', 290, 172), ('no ship.', 302, 224))): write(s, l, x, y, 12.6, '3c4c80', 21 + i, k=2.5)
    pen = lambda pts, w=1.8, c='3c4c80': [s.a.__setitem__(seg(X, Y, p, r) < w, hx(c)) for p, r in zip(pts, pts[1:])]; cx, cy = 206, 178; pen(ring_(cx, cy, 34, 24)); pen(ring_(cx, cy + 1, 28, 19), 1.2, '8c9cc4')
    for a in np.linspace(0, 6.283, 16)[:-1]: pen(ring_(cx + 56 * np.cos(a), cy + 44 * np.sin(a), 6.4, 6.4, n=13), 1.6)
    f32(s); return end_page(s)


# ---------------------------------------------------------------- after the end

def bill_the_number():
    """At night he hangs a price on the cabinet. He writes, crosses it out, and weighs again."""
    s = cabinet_(Stage(), True); N_ = np.array([.86, .84, 1.], np.float32); X, Y = XY(); f32(s); rect(s, 236, 256, 240, 284, 'd8a03c'); tag(s, 262, 300, 2.3, crossed=2, a=6); pic(s, tare('weighs', 0), 560, 420, 2, tint=N_); s.glow(320, 130, 260, 200, 'ffe0a0', .16); return done(f32(s))


SCENES = dict(bill_gold_envelope='der-umschlag', bill_rolls_out='rollt-hinaus', bill_lullabies='wiegenlieder', bill_head_in_the_basket='kopf-im-brotkorb', bill_nestborough='nestborough', bill_watch_the_gold='auf-das-gold-achten', bill_fourteen_parcels='vierzehn-paeckchen', bill_every_wall='jede-wand', bill_page_two='seite-zwei', bill_the_curtain='der-vorhang', bill_mr_tare='mr-tare', bill_one_ship='ein-schiff',
    bill_we_won='gewonnen', bill_second_claw='die-zweite-kralle', bill_in_the_cabinet='in-der-vitrine', bill_receipt='die-quittung', bill_none_of_it_will_do='nichts-davon-reicht', bill_not_yet='noch-nicht', bill_no_logbook='ohne-logbuch', bill_the_number='die-zahl')
NAMES = {n: n for n in SCENES}
ALL = tuple(SCENES)
