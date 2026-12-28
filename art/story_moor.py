"""The stills of the nineteenth act: one line, two ships, and two breakfasts.

What counts lies above y 335, for below it stands what is said. The white ship is never angry, only startled and gentle. Nothing
says a word about the two dents, but they are the same, and they have five fingers."""
import functools
import numpy as np
import emil, hero, porthole, scene_moor as moor, toastrack
from clock import drum
from gangway import GANG, rope as twisted
from raster import bezier, hexc, rot, slab
from scene import noise, ramp
from stage import *
from story import big, place
from story_august import rect
from story_evenfield import her, hum, made, tie
from story_home import steam
from story_low import grid
from story_passage import HF, PF, done, low, of, riva as riva_, seg
from story_post import f32
from story_yesterday import GLYPHS, clip, galley, paper, planks, write
import story_evenfield, story_shelf

GLYPHS.setdefault('B', (1.05, [[(0, 1.75), (.02, 0)], [(0, 1.74), (.55, 1.72), (.8, 1.36), (.5, .98), (.04, .96)], [(.5, .98), (.96, .54), (.6, .02), (.02, 0)]]))
story_evenfield.MATS |= {k: v for k, v in GANG.items() if k not in story_evenfield.MATS} | {k: v for k, v in moor.low.SEA.items() if k in ('milk', 'milk2', 'satin', 'satin2', 'peach')}
riva = functools.partial(riva_, band=True); CALM = dict(sheathed=True, bare=True)
def tau(pose='rest', i=1, rope=False, **kw): return (hero.draw_rope if rope else hero.draw_bow)(of(HF, pose, i, hero.stills()) | CALM | kw)[0], hero.OX, hero.H - hero.OY
def mouse(an='idle', i=0, **kw): return emil.draw(emil.frames()[an][i] | kw)[0], emil.OX, emil.H - emil.OY
def foe(m, an='idle', i=0, **kw): return m.draw(m.frames()[an][i] | kw)[0], m.OX, m.H - m.OY
NONE = lambda x, k: False
EVE = np.array([.98, .80, .82], np.float32)


# ---------------------------------------------------------------- what comes again and again

@functools.cache
def far(kind):
    """The sky without any ship in it. kind: morning, evening or night."""
    import scene_low as L; img = moor.morning()
    if kind == 'evening': img = L.sky((0, '34407c'), (.3, '6c64a0'), (.52, 'c08ca4'), (.66, 'f0b48c'), (.76, 'fcd890'), (1, 'a88098'))
    if kind == 'night': img = L.sky((0, '10163c'), (.4, '1c2858'), (.7, '344480'), (1, '20285c'))
    c = dict(morning=(('dcdcec', 'f4f0f4'), ('f0e4e4', 'fffaf0')), evening=(('a884a0', 'e4a898'), ('8c7098', 'c894a0')), night=(('202c5c', '34447c'), ('18224c', '2c3a6c')))[kind]
    moor.bank(img, 236, 24, *c[0], 5); moor.bank(img, 262, 30, *c[1], 9); a = np.dstack([np.concatenate([np.repeat(img[:1], 20, 0), img]), np.ones((320, 720))]); return np.kron(a[::2, ::2], np.ones((2, 2, 1))).astype(np.float32)


def sky(kind='morning'):
    """Nothing but sky, from above to below."""
    s = Stage(); a = far(kind); h = a.shape[0]; s.a[:] = 0; s.a[:h] = a[:480, 40:680, :3]; low_ = a[h - 1, 40:680, :3]; s.a[h:] = low_[None] * np.linspace(1, .55, 480 - h)[:, None, None]; return f32(s)


def deck(kind, **kw): return f32(place(kind, rays=.3, show=kw.pop('show', NONE), far=far(kw.pop('far', 'morning')), **kw))
def tone(s, t): s.a = s.a * np.array(t, np.float32); return f32(s)


def line(s, a, b, sag, w=4.4):
    """The mooring line, thick enough for one to see its strands."""
    yy, xx = grid(); t = np.linspace(0, 1, 41); P = [(a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u + sag * 4 * u * (1 - u)) for u in t]
    for r, c in ((w + 2, '2c1c1c'), (w, 'a87c48')):
        for p, q in zip(P, P[1:]): s.a[seg(xx, yy, p, q) < r] = hx(c)
    for i, (p, q) in enumerate(zip(P, P[1:])):
        for k in (.25, .75): x, y = p[0] + (q[0] - p[0]) * k, p[1] + (q[1] - p[1]) * k; s.a[seg(xx, yy, (x - 2, y - w), (x + 3, y + w)) < 1.2] = hx('e4c080')
    return f32(s)


def board(s, x0, x1, y, h=14, col=('b08450', 'e0bc80', '6c4434')):
    rect(s, x0, y - 2, x1, y + h + 2, '2c1828'); rect(s, x0, y, x1, y + h, col[0]); rect(s, x0, y, x1, y + 4, col[1]); rect(s, x0, y + h - 4, x1, y + h, col[2]); [rect(s, x, y + 4, x + 2, y + h, col[2]) for x in range(x0 + 60, x1, 96)]; return f32(s)


def table(jams=9, w=108, things=True, kind='round'):
    """Hers is round and does not wobble."""
    def paint(c):
        c.hull((0, 2, 0), drum(2, 15, 24, 11), 'milk2'); c.hull((0, 12, 0), drum(10, 4.4, 18), 'milk2'); c.hull((0, 24, 0), drum(2.4, w / 2, 40), 'satin'); c.hull((0, 27, 0), drum(1.4, w / 2 + 2, 40), 'milk'); [c.blob(((w / 2 + 1) * np.cos(a), 24, (w / 2 + 1) * np.sin(a)), (3.4, 3, 3.4), 'satin2') for a in np.linspace(.1, 3.04, 15)]
        m = ('honey', 'grape', 'leaft', 'plum', 'brew', 'water', 'lilac', 'brass', 'mintp')
        for i in range(jams): x = (i - (jams - 1) / 2) * (w * .82 / 9); z = -10 + 5 * abs(x) / w; c.hull((x, 32, z), drum(3.6, 3.2, 12), m[i] if m[i] in story_evenfield.MATS else 'honey'); c.hull((x, 36.4, z), drum(1, 3.8, 12), 'creamp')
    return made(w + 26, 66, paint, 0, 16, 8)


def small_table():
    """Ours has corners, and there is a bit of card below one leg."""
    def paint(c): c.hull((0, 26, 0), slab(25, 1.8, 14, .4), 'trunk'); [c.tube([(x, 25, z), (x * 1.05, 0, z)], [1.9], 'trunk') for x in (-21, 21) for z in (-9, 10)]; c.hull((22, .8, 10), slab(4, .8, 3, .1), 'creamp')
    return made(76, 50, paint, 0, 14, 8)


def dish(full=None, m='milk', r=11.):
    """A plate as one sees it from a chair. full: egg, soup or None."""
    def paint(c):
        c.hull((0, 1.2, 0), drum(1.2, r * .7, 24, r), m); c.hull((0, 2.2, 0), drum(.5, r * .74, 24), 'satin' if m == 'milk' else 'steel')
        if full == 'egg': c.blob((0, 3, 0), (r * .6, 1.3, r * .5), 'creamp'); c.blob((0, 4, 0), (r * .30, 1.8, r * .28), 'honey')
        if full is None: [c.blob(p, .8, 'crumbt') for p in ((-3, 3, 2), (2, 3, -1), (4, 3, 3))]
    return made(34, 20, paint, 0, 24, 6)


def bowl(m, full=True):
    def paint(c): c.blob((0, 6, 0), (8.6, 6, 8.6), m); c.hull((0, 9.6, 0), drum(1.6, 8, 20, 8.6), m, new=False); c.hull((0, 11, 0), drum(.5, 7.4, 20), 'brew' if full else 'steel')
    return made(28, 24, paint, 0, 18, 5)


def toast_():
    def paint(c): toastrack.toast(c, np.array([0, 10., 0]), rot('x', -8), 1., False, 1.8)
    return made(32, 30, paint, 16, 10, 4)


def shell(s, kind=0., glow=0.):
    """The side of our own ship. Its hatch is in the middle. kind: how far it stands open, from 0 to 1."""
    yy, xx = grid(); n, f = noise(480, 640, 60, 3, 5), noise(480, 640, 6, 2, 8); u = (xx + 90 * (np.floor(yy / 110) % 2)) % 180; s.a[:] = ramp(clip(.60 - .24 * yy / 340 + .14 * (n - .5) + .10 * (f - .5) + .05 * np.sin(np.floor((xx + 90 * (np.floor(yy / 110) % 2)) / 180) * 5)), [(0, '343c5c'), (.5, '7484a4'), (1, 'c4d0dc')]); m = (yy % 110 < 3) | (u < 3); s.a[m] *= .62; m = (yy % 110 >= 3) & (yy % 110 < 6); s.a[m] = clip(s.a[m] * 1.12)
    m = (np.abs(yy % 110 - 12) < 3) & (np.abs(u % 30 - 15) < 3); s.a[m] = clip(s.a[m] * 1.24); rect(s, 0, 24, 640, 44, 'c8643c'); rect(s, 0, 24, 640, 28, 'f09c60'); rect(s, 0, 42, 640, 46, '6c3440'); f32(s)
    x0, x1, y0, y1 = 236, 404, 60, 322; R0 = 34; box = lambda g: np.hypot((np.abs(xx - 320) - (84 - R0 + g * 0)).clip(0), ((y0 + R0) - yy).clip(0)) < R0 + g; frame = (box(18)) & (yy > y0 - 18) & (yy < y1); s.a[frame] = hx('2c2c48'); frame = box(14) & (yy > y0 - 14) & (yy < y1); s.a[frame] = ramp(clip(.7 - (xx - 220) / 260), [(0, '4c5878'), (1, 'b4c4d4')])[frame]; hole = box(0) & (yy > y0) & (yy < y1); s.a[hole] = hx('2c1c38')
    if kind > 0: s.a[hole] = ramp(clip(1 - np.hypot(xx - 330, (yy - 210) * .8) / 190), [(0, '5c3044'), (.5, 'c8743c'), (1, 'ffe0a0')])[hole]
    w = int((x1 - x0) * (1 - .62 * kind)) // 2 * 2; door = hole & (xx < x0 + w); v = (xx - x0) / w; s.a[door] = ramp(clip(.72 - .34 * v + .10 * (f - .5)), [(0, '44507c'), (.5, '8494b0'), (1, 'd0dce4')])[door]; e = door & (xx > x0 + w - 6); s.a[e] = hx('2c3454'); cx = x0 + w / 2; q = w / (x1 - x0)
    d = np.hypot((xx - cx) / q, yy - 128); m = d < 40; s.a[m & door] = hx('2c3050'); m = d < 36; s.a[m & door] = hx('d8a040'); m = d < 27; s.a[m & door] = ramp(clip((yy - 100) / 60), [(0, '6cacc8'), (1, 'd0ecec')])[m & door] if not glow else hx('ffd888'); d = np.hypot((xx - cx) / q, yy - 226)
    for r, w_, c in ((32, 9, '2c2440'), (32, 5.4, 'e8843c')): s.a[(np.abs(d - r) < w_) & door] = hx(c)
    for a in np.arange(3) * np.pi / 3 + .4: s.a[(np.abs((xx - cx) / q * np.sin(a) - (yy - 226) * np.cos(a)) < 3.4) & (d < 32) & door] = hx('e8843c')
    s.a[(d < 9) & door] = hx('fcd47c')
    for y in (96, 290): rect(s, x0 - 14, y, x0 + 12, y + 16, '2c2440'); rect(s, x0 - 12, y + 2, x0 + 10, y + 14, 'c8d4dc')
    f32(s); return s


# ---------------------------------------------------------------- arrival

def between(s, tilt=0., held=False):
    """Both of them and what is between them."""
    line(s, (214, 196), (440, 196), 52, 5); big(s, tie(held=held, legs=False), -28, 300, 2); big(s, her(tilt, legs=False, eyes=.70 if tilt else .45), 686 - 10 * (tilt > 0), 316, 2); return f32(s)


def moored():
    """Two ships on one line, and each of them wants the guests for breakfast."""
    s = sky(); s = between(s); return done(s, (330, 200, 420, 260, 'fff0c8', .16))


def nods():
    """The white ship leans over, for our ship is right."""
    s = sky(); s = between(s, 9.); return done(s, (330, 200, 420, 260, 'fff0c8', .16))


def nine_jams():
    """The laid table on the white ship. Riva holds a bit of card, for a table that does not wobble."""
    s = deck('herdeck', show=lambda x, k: x < 60 or x > 660); big(s, mouse('stand', 1), 322, 262, 4); f32(s); big(s, table(), 322, 334, 3); [big(s, dish('egg'), x, 274, 3) for x in (232, 412)]; f32(s)
    big(s, tau('rest', 1), 116, 334, 4); big(s, riva('rest', 1), 528, 334, 4, True); rect(s, 460, 214, 490, 234, '2c1828'); rect(s, 462, 216, 488, 232, 'f0dcb0'); rect(s, 462, 216, 488, 220, 'fffae0'); return done(f32(s))


def two_plates():
    """He has eaten at both tables, and nobody has to be sad."""
    s = Stage(); a = deck('herdeck', show=lambda x, k: k > .6 and x < 300).a; b = deck('ourdeck', show=lambda x, k: k > .6 and x > 400).a; yy, xx = grid(); s.a = np.where((xx < 320)[..., None], a, b).astype(np.float32); rect(s, 317, 214, 323, 480, '3c2c40'); f32(s)
    big(s, table(0, 66), 146, 330, 3); big(s, small_table(), 494, 330, 3); [big(s, dish(None, m), x, y, 3) for m, x, y in (('milk', 146, 256), ('steel', 494, 258))]; f32(s); big(s, tau('rest', 1), 320, 334, 4); return done(f32(s))


def louder():
    """The hatch is shut."""
    s = shell(Stage()); yy, xx = grid()
    for a in (-2.75, -2.45, -.70, -.40): x, y = 320 + 128 * np.cos(a), 190 + 150 * np.sin(a); X, Y = 320 + 158 * np.cos(a), 190 + 182 * np.sin(a); s.a[seg(xx, yy, (x, y), (X, Y)) < 6] = hx('2c2848'); s.a[seg(xx, yy, (x, y), (X, Y)) < 3.4] = hx('fff4d0')
    f32(s); big(s, tau('rest', 1), 118, 334, 4); big(s, riva('rest', 1), 524, 334, 4, True); return done(f32(s))


def in_the_middle():
    """Emil sits on the plank with one bowl from each of them. It is windy out there."""
    s = sky(); big(s, tie(legs=False), -214, 330, 3); big(s, her(0, legs=False, sign=False), 908, 356, 3); f32(s); below = sky().a[300:]; s.a[300:] = below; board(s, 0, 640, 300, 20); yy, xx = grid(); big(s, mouse('stand', 0, handN=(15, 8, 8), handF=(-14, 8, -7), lean=0), 316, 306, 5)
    big(s, bowl('steel'), 254, 306, 3); big(s, bowl('milk'), 396, 306, 3)
    for x, y, l in ((222, 50, 80), (330, 26, 90)): rect(s, x, y, x + l, y + 4, 'fcfcff'); rect(s, x + l - 12, y - 4, x + l, y, 'fcfcff')
    f32(s); return done(s)


def which_ship():
    """The Toast Rack stands on the plank and lets nobody pass."""
    s = f32(place('gangway', rays=.3, show=lambda x, k: x < 100)); big(s, foe(toastrack, 'attention'), 486, 318, 3); big(s, tau('rest', 1), 280, 322, 4); big(s, riva('rest', 1), 96, 320, 4); return done(f32(s))


# ---------------------------------------------------------------- the end

def half_open():
    """All of them sit on the plank before our hatch, and the hatch stands half open."""
    s = shell(Stage(), .5); s.glow(350, 210, 280, 330, 'ffd890', .34); f32(s)
    big(s, small_table(), 330, 336, 3); [big(s, dish('egg', m), x, 264, 2) for m, x in (('steel', 298), ('milk', 366))]; big(s, tau('rest', 1, rope=True), 146, 334, 4); big(s, riva('rest', 1), 486, 334, 4, True); big(s, mouse('idle', 2), 594, 334, 2); return done(f32(s))


def you_are():
    """She does not finish the sentence, and everybody stops eating."""
    s = sky(); big(s, her(0, legs=False, eyes=.0), 790, 330, 3); f32(s); board(s, 0, 640, 314, 18); big(s, riva('rest', 1), 58, 318, 3); big(s, tau('rest', 1, rope=True), 196, 318, 3); big(s, small_table(), 310, 318, 2); [big(s, dish('egg', m), x, 270, 2) for m, x in (('steel', 290), ('milk', 332))]; big(s, mouse('idle', 0), 396, 318, 2, True); return done(f32(s))


def lets_go():
    """The white ship unties the line herself. Nobody has pulled."""
    s = sky(); s.glow(330, 220, 460, 240, 'ffe8c0', .2); f32(s); big(s, tie(legs=False), 22, 300, 2); yy, xx = grid(); P = [(300, 214), (320, 240), (344, 272), (356, 300), (352, 326)]
    for r, c in ((6.4, '2c1c1c'), (4.4, 'a87c48')): [s.a.__setitem__(seg(xx, yy, p, q) < r, hx(c)) for p, q in zip(P, P[1:])]
    for i, (p, q) in enumerate(zip(P, P[1:])): [s.a.__setitem__(seg(xx, yy, (p[0] + (q[0] - p[0]) * k - 4, p[1] + (q[1] - p[1]) * k - 2), (p[0] + (q[0] - p[0]) * k + 4, p[1] + (q[1] - p[1]) * k + 2)) < 1.2, hx('e4c080')) for k in (.2, .6)]
    f32(s); big(s, her(-4, legs=False, eyes=.55), 706, 286, 2); f32(s); return done(s)


FINGERS = ((-62, -34, -38), (-30, -70, -14), (6, -78, 3), (40, -62, 20))                                       # end of each finger and how it leans; the thumb is below
def keel(hers):
    """One ship from below, so near that one sees only the bottom of her. In it is a dent, and it is the same one on both."""
    s = sky(); yy, xx = grid(); n, f = noise(480, 640, 60, 3, 5), noise(480, 640, 6, 2, 8); edge = 286 - ((xx - 330) / 30.) ** 2 * .9; v = clip(1.02 - yy / 330 - np.abs(xx - 300) / 1500 + .10 * (n - .5) + .05 * (f - .5)); m = yy < edge
    s.a[m] = ramp(v, [(0, '8c7c9c'), (.35, 'c4b4bc'), (.7, 'f0e4d8'), (1, 'fffaf0')] if hers else [(0, '2c3454'), (.35, '54648c'), (.7, '8498b4'), (1, 'b8c8d4')])[m]; bow = yy + ((xx - 330) / 30.) ** 2 * .7
    for k in (70, 170): q = m & (np.abs(bow - k) < 2); s.a[q] *= .72
    for x in (90, 250, 410, 570): q = m & (np.abs(xx - x - (x - 330) * yy * .0012) < 2) & (bow > 70); s.a[q] *= .72
    if hers:
        for i in range(26): big(s, made(24, 24, lambda c: c.blob((0, 8, 0), (8, 6.4, 7), 'mint2' if 'mint2' in story_evenfield.MATS else 'mintp'), 0, 8, 4), 4 + 26 * i, int(290 - ((4 + 26 * i - 330) / 30) ** 2 * .9) + 6, 2)
    else:
        for x in range(12, 640, 26):
            for k in (62, 162): y = k - ((x - 330) / 30.) ** 2 * .7; 0 < y < 280 and (rect(s, x, y, x + 5, y + 5, 'd0dce4'), rect(s, x + 2, y + 3, x + 5, y + 5, '3c4868'))
        q = m & (yy > edge - 26); s.a[q] = ramp(clip(.8 - (yy - edge + 26) / 30), [(0, '6c3034'), (1, 'e88448')])[q]
    f32(s); m = yy < edge; q = (np.abs(yy - edge) < 2.4); s.a[q] = hx('2c2040'); f32(s); cx, cy = 330, 176
    d = np.hypot((xx - cx) / 1.12, yy - cy) - 40
    for x, y, _ in FINGERS: d = np.minimum(d, seg(xx, yy, (cx + x * .5, cy + y * .3), (cx + x * 1.05, cy + y * 1.12)) - 12.5)
    d = np.minimum(d, seg(xx, yy, (cx + 26, cy + 16), (cx + 82, cy - 8)) - 13); inside_ = d < 0; depth = 1 - np.exp(np.minimum(d, 0) / 9); g = np.gradient(depth); base = np.where(inside_[..., None], hx('c8b8c0' if hers else '6c80a8'), s.a).astype(np.float32); shade = np.clip(.70 - .10 * depth - 3.6 * g[0] - 2.4 * g[1], .34, 1.35); s.a[inside_] = clip(base * shade[..., None])[inside_]
    q = (d >= 0) & (d < 3) & (yy - cy + (xx - cx) * .6 > 8); s.a[q] = clip(s.a[q] * 1.3 + .06); q = (d >= -2) & (d < 1.6) & (yy - cy + (xx - cx) * .6 <= 8); s.a[q] = s.a[q] * .42; f32(s)
    return done(s, (330, 170, 360, 260, 'fff4e0', .10))


def her_dent():
    """One sees her from below."""
    return keel(True)


def our_dent():
    """And this is ours."""
    return keel(False)


def nothing_cooked():
    """Evening. There is nothing in the pot."""
    s = galley(); f32(s)
    def pot_(c): c.hull((0, 11, 0), drum(11, 21, 28), 'steel'); c.hull((0, 22, 0), drum(1.4, 22.4, 28), 'steel'); c.hull((0, 23.4, 0), drum(.4, 19.4, 28), 'dark' if 'dark' in story_evenfield.MATS else 'soil'); [c.tube([(21 * k, 16, 0), (27 * k, 17, 0), (21 * k, 11, 0)], [1.8], 'soil') for k in (-1, 1)]; c.tube([(10, 22, -2), (22, 40, -6)], [1.5], 'trunk')
    big(s, small_table(), 330, 338, 4); big(s, made(74, 60, pot_, 0, 26, 8), 330, 236, 3); f32(s); big(s, tau('rest', 1, rope=True), 118, 336, 4); big(s, riva('rest', 1), 544, 336, 4, True); return done(f32(s))


CUP = ((0, 0), (22, -18), (52, -12), (62, 14), (40, 34), (12, 26), (92, 40), (118, 62))                      # the same stars, so that one sees that time has passed
def stars(s, dx, dy, turn):
    r = np.random.default_rng(4); a = np.radians(turn); R_ = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])
    for _ in range(110): p = R_ @ (r.uniform(-420, 420), r.uniform(-300, 300)) + (460 + dx * .6, 60 + dy * .6); x, y = (p // 2 * 2).astype(int); 0 < x < 638 and 0 < y < 240 and rect(s, x, y, x + 2, y + 2, 'a4b4e4')
    for p in CUP: x, y = ((R_ @ np.array(p, float) + (400 + dx, 60 + dy)) // 2 * 2).astype(int); rect(s, x - 2, y, x + 4, y + 2, 'fffbe0'); rect(s, x, y - 2, x + 2, y + 4, 'fffbe0'); rect(s, x, y, x + 2, y + 2, 'ffffff')
    return f32(s)


def beside(dx=0, dy=0, turn=0., nod=0):
    """Night. He sits on the ramp beside the hatch and says nothing, and the ship says nothing either."""
    s = sky('night'); stars(s, dx, dy, turn); yy, xx = grid(); w = shell(Stage(), .34, 1.).a; w = np.roll(w, -196, 1); m = xx < 236 - .22 * (yy - 60); lit = np.exp(-(((xx - 150) / 150) ** 2 + ((yy - 200) / 170) ** 2)); s.a[m] = (w * (np.array([.30, .33, .56]) + lit[..., None] * np.array([.66, .46, .16])))[m]; e = (np.abs(xx - 236 + .22 * (yy - 60)) < 4); s.a[e] = hx('1c2040'); f32(s)
    board(s, 0, 420, 306, 18, ('6c5058', 'a87c68', '3c2c48')); s.glow(180, 240, 330, 220, 'ffc880', .34); f32(s); big(s, tau('sit', rope=True, nod=nod), 300, 314, 4, tint=np.array([.86, .78, .90], np.float32)); return done(f32(s))


def quiet(): return beside()
def later(): return beside(64, 58, 26., 4)


def logbook():
    """The page of this day: two pots, one of them round, and one line around both."""
    s = Stage(); s = planks(s); s.a = s.a * .5; yy, xx = grid(); f32(s); rect(s, 70, 24, 572, 336, '34508c'); rect(s, 70, 332, 572, 338, '1c2c5c'); [paper(s, *b, 'fbf0d4', (), 4 + i) for i, b in enumerate(((82, 32, 320, 326), (320, 32, 560, 326)))]; m = (np.abs(xx - 320) < 26) & (yy > 32) & (yy < 328); s.a[m] *= (1 - .34 * np.exp(-(np.abs(xx - 320) / 9)))[..., None][m]; f32(s)
    for y in range(66, 320, 34): rect(s, 98, y, 304, y + 2, 'd4c8c8'); rect(s, 338, y, 544, y + 2, 'd4c8c8')
    for j, l in enumerate(('One breakfast,', 'two kitchens.', 'Both were', 'right.')): write(s, l, 344, 98 + 34 * j + 34 * (j > 1), 12.4, '3c4c80', 3 + j, k=2.6)
    pen = lambda pts, c='3c4c80', w=1.7: [s.a.__setitem__(seg(xx, yy, p, r) < w, hx(c)) for p, r in zip(pts, pts[1:])]; b = np.linspace(0, 6.3, 23); q = np.linspace(np.pi, 0, 13)
    pen([(112, 150), (118, 206), (166, 206), (172, 150), (112, 150)]); pen([(104, 164), (112, 164)]); pen([(172, 164), (180, 164)]); pen([(214, 152)] + [(246 + 32 * np.cos(t), 172 + 34 * np.sin(t)) for t in q[::-1][::-1]] + [(278, 152)]); pen([(214, 152), (278, 152)]); pen([(246 + 32 * np.cos(t), 152 + 5 * np.sin(t)) for t in b])
    for x in (130, 146, 236, 254): pen([(x + 4 * np.sin(k * 1.4), 138 - 7 * k) for k in range(6)], '8c98c0', 1.3)
    pen([(98 + 0, 232), (140, 242), (196, 226), (250, 242), (296, 230)], 'a87848', 2.4); f32(s); s.glow(320, 180, 640, 380, 'ffe8b8', .12); s.vignette(); return low(f32(s), 340, 360)


def this_way():
    """Night. A white light flies on its own towards a chimney that glows at the edge of the world."""
    s = sky('night'); r = np.random.default_rng(9)
    for _ in range(90): x, y = 2 * r.integers(0, 320), 2 * r.integers(0, 100); rect(s, x, y, x + 2, y + 2, 'a4b4e4')
    f32(s); yy, xx = grid(); s.glow(520, 236, 240, 170, 'ff8c40', .62); s.glow(516, 150, 80, 90, 'ffd080', .5); f32(s); hill = yy > 284 - 26 * np.exp(-((xx - 540) / 130) ** 2) + 5 * np.sin(xx / 31); s.a[hill] = hx('141a3c')
    for a, b, c, d, col in ((494, 168, 546, 290, '1c1c3c'), (488, 160, 552, 172, '282444'), (558, 214, 640, 292, '18183a'), (430, 236, 500, 292, '18183a')): rect(s, a, b, c, d, col)
    rect(s, 496, 152, 544, 162, 'ffd478'); rect(s, 500, 148, 540, 156, 'fff4c0'); [rect(s, x, 252, x + 10, 264, 'ffb050') for x in (446, 470, 580, 604)]; f32(s)
    for i, (x, y, w) in enumerate(((512, 118, 30), (494, 86, 42), (470, 52, 54))): d = np.hypot((xx - x) / w, (yy - y) / (w * .5)); s.a[d < 1] = s.a[d < 1] * .72 + hx('c86c50') * .24
    f32(s); x, y = 176, 130; s.glow(x, y, 260, 200, 'fff8e8', .55); f32(s); im, ox, oy = her(0, legs=False, eyes=.45, left=False, sign=False); im = np.asarray(im)[::3, ::3]; big(s, (im, ox // 3, oy // 3), x, y + 26, 2); f32(s); s.glow(x, y, 150, 120, 'fffdf4', .34); return done(f32(s))


# ---------------------------------------------------------------- by the wayside

def cabin(pillow=False):
    """The softest cabin. pillow: somebody has brought one."""
    s = Stage(); yy, xx = grid(); n = noise(480, 640, 60, 3, 5); u, v = (xx / 74 + yy / 64) % 1, (xx / 74 - yy / 64) % 1; e = np.minimum(np.minimum(u, 1 - u), np.minimum(v, 1 - v)); s.a[:] = ramp(clip(.36 + .55 * np.sqrt(e) + .2 * (n - .5) - .16 * yy / 340), [(0, '6c8490'), (.4, 'a4b8b8'), (.7, 'd4d4cc'), (1, 'f8ecdc')]); q = np.maximum(np.minimum(u, 1 - u), np.minimum(v, 1 - v)) < .06; s.a[q] = hx('e4b870'); m = yy > 296; s.a[m] = ramp(clip(.7 - (yy - 296) / 200 + .2 * (n - .5)), [(0, '3c5c68'), (1, '84b4b0')])[m]; f32(s)
    d = np.hypot(xx - 470, yy - 112); s.a[d < 78] = hx('3c3048'); s.a[d < 74] = hx('e4b870'); s.a[d < 60] = ramp(clip(yy / 200), [(0, '4c84c4'), (1, 'fce4c0')])[d < 60]; s.a[(d < 60) & (yy > 142 + 6 * np.sin(xx / 12))] = hx('fffaf0'); f32(s); s.glow(430, 160, 420, 300, 'fff0d0', .3); f32(s)
    def bed(c):
        c.blob((0, 8, 0), (66, 9, 27), 'milk2'); [c.blob((x, 13, 0), (17, 9, 25), 'milk') for x in (-46, -23, 0, 23, 46)]; [c.blob((x, 15, 1), (18, 9.4, 26), ('satin', 'satin2')[i % 2]) for i, x in enumerate((-4, 14, 32, 50))]; [c.blob((-64, y, z), (8, 9, 9), 'satin2') for y in (18, 30) for z in (-16, -2, 12)]
        if pillow: c.blob((-39, 27, 1), (16, 7, 18), 'lilac', R=rot('z', -16)); [c.blob((-39 + 13 * a, 27 + 4 * a * -1 * .3, 1 + 16 * b), 3, 'lilac') for a in (-1, 1) for b in (-1, 1)]; [c.mark((-38, 34, z), hexc('b4a0bc'), 3) for z in np.arange(-5, 6, .5)]
        else: c.blob((-39, 20, 1), (13, 2.4, 15), 'milk2')                                                          # only the place where one ought to lie
    big(s, made(190, 80, bed, 0, 16, 10), 270, 322, 3); return done(f32(s))


def without(): return cabin()
def with_pillow(): return cabin(True)


def cup(worn=False):
    """The cup that hangs between the ships, polished by both. worn: it has no pattern any more."""
    def paint(c):
        c.tube([(-52, 66, 0), (-20, 58, 0), (0, 56, 0), (20, 58, 0), (52, 66, 0)], [1.8], 'hemp'); c.tube([(20, 34, 0), (29, 38, 0), (28, 54, 0), (16, 57, 0)], [1.1], 'hemp2')
        c.hull((0, 26, 0), drum(12, 11, 28, 16.6), 'milk'); c.blob((0, 15, 0), (10.6, 5, 10.6), 'milk', new=False); c.hull((0, 38.4, 0), drum(1, 17.4, 28), 'honey'); c.hull((0, 39.4, 0), drum(.4, 15, 28), 'milk2'); c.hull((0, 10, 0), drum(1.4, 7, 20), 'honey'); c.tube(bezier([(14, 34, 0), (28, 38, 0), (26, 18, 0), (12, 20, 0)], 13), [2.4], 'milk')
        if not worn:
            for i, a in enumerate(np.arange(-1.2, 1.3, .6)):
                r = 14.6; o = np.array([r * np.sin(a), 27, r * np.cos(a)]); [c.blob(o + (1.9 * np.cos(t) * np.cos(a), 1.9 * np.sin(t), -1.9 * np.cos(t) * np.sin(a)), 1.4, 'water' if i % 2 else 'lilac', new=False) for t in np.arange(5) * 1.257]; c.blob(o * (1.04, 1, 1.04), 1.3, 'honey')
            c.tube([(12.7 * np.sin(a), 18, 12.7 * np.cos(a)) for a in np.linspace(-1.5, 1.5, 21)], [.9], 'satin2')
        else: [c.tube([(x, y, z), (x + 3, y + 5, z + 1)], [.8], 'bloom') for x, y, z in ((-9, 26, 12.6), (-5, 24, 14.2))]
    return made(120, 80, paint, 0, 10, 8)


def keepsake():
    """The ninth jam. Nobody has found out what it is made of, and it hangs where Emil cannot reach it."""
    def paint(c):
        c.tube([(0, 60, 0), (0, 50, 0)], [.9], 'hemp'); c.hull((0, 20, 0), drum(13, 13, 24), 'mintp'); c.blob((0, 32, 0), (13, 5, 13), 'mintp', new=False); c.hull((0, 36, 0), drum(2, 10, 20), 'glass'); c.hull((0, 41, 0), drum(2.4, 12.4, 18, 10), 'milk'); [c.blob((12.6 * np.cos(a), 38, 12.6 * np.sin(a)), (3, 3, 3), 'milk') for a in np.arange(11) * .571]; c.tube([(11 * np.cos(a), 40, 11 * np.sin(a)) for a in np.linspace(0, 6.283, 25)], [1], 'hemp'); c.hull((0, 19, 12.6), slab(8, 6, 1, .6), 'creamp'); [c.mark((x, y, 14.4), hexc('8c5c34'), 5) for y in (17, 21) for x in np.arange(-5, 5.1 - (y == 17) * 3, .5)]; [c.tube([(0, 50, 0), (11 * k, 41, 0)], [.8], 'hemp') for k in (-1, 1)]
    return made(56, 74, paint, 0, 10, 6)


def bit():
    """What is left of the rope: a short piece, and both of its ends."""
    def paint(c): twisted(c, bezier([(-26, 12, 0), (-12, 34, 0), (12, -4, 0), (26, 18, 0)], 25), 4.6); [c.tube([p, q], [5.4], 'hemp2') for p, q in (((-24, 15, 0), (-22, 18, 0)), ((22, 15, 0), (24, 16.6, 0)))]; [c.tube([(27, 19, 0), (32, 20 + d, d)], [1.3, .7], 'hemp') for d in (-4, 0, 4)]; [c.tube([(-27, 11, 0), (-31, 7 + d, d)], [1.3, .7], 'hemp') for d in (-4, 0, 3)]
    return made(84, 48, paint, 0, 8, 10)


SCENES = dict(moored='zwei-schiffe', nods='sie-neigt-sich', nine_jams='der-gedeckte-tisch', two_plates='zwei-leere-teller', louder='die-geschlossene-luke', in_the_middle='emil-auf-der-planke', which_ship='toast-rack', half_open='alle-am-tisch', you_are='der-satz-ohne-ende', lets_go='sie-loest-das-seil', her_dent='ihre-delle', our_dent='unsere-delle', nothing_cooked='der-leere-topf', quiet='neben-der-luke', later='spaeter-dieselben-sterne', logbook='logbuch', this_way='das-weisse-licht', without='weichste-kabine', with_pillow='weichste-kabine-mit-kissen')
# the keys of the act (core/content_moor.go) for each still; the function names stay as they are
NAMES = dict(moor_two_ships='moored', moor_leans='nods', moor_table='nine_jams', moor_two_plates='two_plates', moor_hatch_shut='louder',
             moor_plank='in_the_middle', moor_half_open='half_open', moor_unfinished='you_are', moor_unties='lets_go', moor_her_dent='her_dent',
             moor_our_dent='our_dent', moor_empty_pot='nothing_cooked', moor_night_hatch='quiet', moor_stars_moved='later', moor_logbook='logbook',
             moor_white_light='this_way', moor_cabin='without', moor_which_ship='which_ship')
ALL = tuple(NAMES)
