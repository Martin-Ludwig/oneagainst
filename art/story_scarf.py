"""The stills of the fifty-first act: a minute lies beside the large furnace, on the day of his first visit. He hides from himself, and his scarf looks out.

The most important picture is scarf_as_tall_as_me: he admires his own scarf."""
from story_minute import *
from story_rusk import _there_
import lunchpail, mother, overtime, punchcard, scene_scarf as SF

for k_, v_ in SF.low.SEA.items(): story_evenfield.MATS.setdefault(k_, v_)


def hall(b=0): SF.low.SCRIPT = 'scene_scarf.py'; s = _there_('shifts', ''); return soft(s, b) if b else s
def mother_(an='idle', i=0): return mother.draw(mother.frames()[an][i])[0], mother.OX, mother.H - mother.OY


def mould_(s, x, y, k=1., open_=False, scarf=False):
    """A cake tin as tall as a man: bright tin with a wavy rim, a star pressed into its lid, a handle on each side."""
    X, Y = XY(); w, h = 84 * k, 232 * k; cy = y - h / 2 - 4 * k
    def f(u, g, sq=1.): a = np.arctan2((Y - cy) / (h / 2), (X - u) / (w * sq)); r = (np.abs((X - u) / (w * sq + g)) ** 2.6 + np.abs((Y - cy) / (h / 2 + g)) ** 2.6) ** (1 / 2.6); return r < 1 + .045 * np.cos(a * 16)
    tin = lambda u, q: ramp(clip(.62 - (X - u) / (2.6 * w) - (Y - cy) / (3 * h) + .10 * np.cos(np.arctan2((Y - cy) / (h / 2), (X - u) / w) * 16)), [(0, '50607c'), (.5, 'a4b8d0'), (1, 'f4faff')])[q]
    for d in (-1, 1): m = np.abs(np.hypot((X - x - d * (w + 5 * k)) / (17 * k), (Y - cy) / (30 * k)) - 1); s.a[m < .36] = hx('1c1c30'); s.a[m < .20] = hx('a4b8d0')
    s.a[f(x, 4)] = hx('1c1c30'); q = f(x, 0); s.a[q] = tin(x, q)
    if open_:
        s.a[f(x, -10 * k)] = hx('1c1c30'); s.a[f(x, -13 * k)] = hx('100e1c'); s.a[f(x, -13 * k) & (X < x - w * .52)] = hx('30304c'); u = x + 1.55 * w; s.a[f(u, 4, .56)] = hx('1c1c30'); q = f(u, 0, .56); s.a[q] = tin(u, q); s.a[f(u, -9 * k, .56) & ~f(u, -11.5 * k, .56)] = hx('50607c'); [rect(s, x + w - 6, q_, x + w + 12, q_ + 12, 'c88c44') for q_ in (cy - h * .26, cy + h * .22)]
    else:
        s.a[f(x, -11 * k) & ~f(x, -14 * k)] = hx('50607c'); a = np.arctan2(Y - cy, X - x); r = np.hypot(X - x, Y - cy); t = 40 * k * (.62 + .38 * np.cos(a * 5 + np.pi / 2 * 1)); s.a[r < t + 3 * k] = hx('50607c'); s.a[r < t] = hx('dce8f4'); s.a[r < t * .5] = hx('f8fcff'); ell_(s, x, cy - 86 * k, 9 * k, 9 * k, '1c1c30'); ell_(s, x, cy - 86 * k, 6 * k, 6 * k, 'f0c060')
    if scarf:
        A = (x - w * .92, y - 92 * k)
        for L, wd in ((((-14, 16), (-30, 20), (-52, 40)), 7), (((-8, 24), (-14, 48), (-30, 70)), 8)):
            P = [A] + [(A[0] + a * k, A[1] + b * k) for a, b in L]
            for g, c in ((3.4, '4c0c24'), (0, 'dc2c44')): [s.a.__setitem__(seg(X, Y, p, q) < (wd + 1.6 * i) * k + g, hx(c)) for i, (p, q) in enumerate(zip(P, P[1:]))]
            (a, b), e = P[-1], 9 * k; s.a[seg(X, Y, (a - e, b - e * .5), (a + e * .3, b + e)) < 1.8] = hx('90ecd4'); s.a[seg(X, Y, (P[0][0], P[0][1] - 3), (P[2][0], P[2][1] - 4)) < 1.4] = hx('f87c84')
    return f32(s)


# ---------------------------------------------------------------- on board

def dotted(s, x, y, k=1., line=True):
    """His bowl, mended: a fine line and a round red dot."""
    bowl(s, x, y, k); X, Y = XY()
    if line: P = [(x - 16 * k, y - 25 * k), (x - 19 * k, y - 19 * k), (x - 14 * k, y - 14 * k), (x - 17 * k, y - 8 * k)]; [s.a.__setitem__(seg(X, Y, p, q) < .9, hx('70ccc0')) for p, q in zip(P, P[1:])]
    ell_(s, x, y - 13 * k, 4.6 * k, 4.6 * k, 'f4e8dc'); ell_(s, x, y - 13 * k, 3.6 * k, 3.6 * k, 'dc2c44'); return f32(s)


def scarf_where_is_my_bowl():
    """Two bowls, and both of them are whole."""
    s = dinner(); dotted(s, 236, 350, 1.7, True); bowl(s, 416, 350, 1.7, 'c88c44'); steam(s, 236, 298, 3, 5); steam(s, 416, 298, 3, 5); return done(f32(s))


def wrench_(s, x, y):
    X, Y = XY()
    for g, c in ((3, '1c1c30'), (0, 'a8b4cc')): s.a[seg(X, Y, (x, y), (x + 60, y - 6)) < 4 + g] = hx(c); [s.a.__setitem__(seg(X, Y, (x + 60, y - 6), (x + 74, y - 6 + 9 * d)) < 4 + g, hx(c)) for d in (-1, 1)]
    return f32(s)


def pots(s, x, y):
    """Paint and a small brush."""
    rect(s, x - 15, y - 26, x + 15, y, '1c1c30'); rect(s, x - 12, y - 23, x + 12, y - 3, 'e8dcc8'); ell_(s, x, y - 24, 13, 4, 'dc2c44'); X, Y = XY(); s.a[seg(X, Y, (x + 26, y - 2), (x + 66, y - 14)) < 3.6] = hx('1c1c30'); s.a[seg(X, Y, (x + 26, y - 2), (x + 66, y - 14)) < 2] = hx('d8a868'); s.a[seg(X, Y, (x + 22, y - 1), (x + 28, y - 3)) < 3] = hx('dc2c44'); return f32(s)


def scarf_a_red_dot():
    """Her tools still lie on the bench, and she beams."""
    s = galley_(.7, 3); pic(s, rn('rest', 1), 160, 336, 4); pic(s, tn('rest', 1, nod=6), 470, 338, 4, True); table_edge(s, 292); wrench_(s, 80, 334); pots(s, 212, 338); dotted(s, 420, 350, 1.7); return done(f32(s))


def scarf_very_carefully():
    """She mends the bowl and paints a red dot on it, very round and very careful."""
    s = galley_(.5, 6); dim(s, .7); s.glow(330, 190, 300, 200, 'ffd8a0', .4); f32(s); table_edge(s, 268); dotted(s, 330, 330, 5.4); X, Y = XY(); a, b = (346, 254), (470, 168)
    for g, c in ((4, '1c1c30'), (0, 'd8a868')): s.a[seg(X, Y, a, b) < 5 + g] = hx(c)
    s.a[seg(X, Y, (342, 257), (358, 246)) < 6] = hx('dc2c44'); s.a[seg(X, Y, (360, 244), (376, 233)) < 7] = hx('a8b4cc'); f32(s)
    for g, c in ((4, '141c30'), (0, 'a8b8c8')): s.a[seg(X, Y, (470, 170), (640, 110)) < 32 + g] = hx(c); [s.a.__setitem__(seg(X, Y, (468 - 6 * i, 152 + 17 * i), (428 - 2 * i, 178 + 10 * i)) < 9 + g, hx(c)) for i in range(3)]
    s.a[seg(X, Y, (500, 150), (640, 100)) < 8] = hx('e4f0f8'); s.a[(seg(X, Y, (520, 152), (532, 184)) < 7)] = hx('34a49c'); pots(s, 120, 330); return done(f32(s))


def scarf_on_friday():
    """He turns the bowl to and fro."""
    s = galley_(.7, 3); pic(s, rn('rest', 1), 150, 336, 4); pic(s, tn('rest', 1, nod=12), 430, 338, 4, True); table_edge(s, 292); dotted(s, 380, 346, 1.7); X, Y = XY()
    for d in (-1, 1): m = (np.abs(np.hypot((X - 380) / 74, (Y - 344) / 18) - 1) < .06) & (Y > 346) & ((X - 380) * d > 12) & (np.abs(X - 380) < 60); s.a[m] = hx('fff0c0'); u = 380 + d * 62; s.a[(np.abs(X - u) < 8) & (np.abs(Y - 356) < 8 - (X - u) * d * .5 - 3) & ((X - u) * d < 8)] = hx('fff0c0')
    return done(f32(s))


def potlid(s, x, y, k=1.):
    """A pot lid that lies on its back, full of soup. The knob is below it."""
    X, Y = XY(); ell_(s, x, y, 12 * k, 8 * k, '1c1c30'); ell_(s, x, y, 9 * k, 5.6 * k, 'b8683c'); v = clip((y - 3 * k - Y) / (20 * k)); w = 48 * k * np.sqrt(clip(.12 + .88 * v))
    for g, c in ((3, '1c1c30'), (0, 'a8b4cc')): q = (np.abs(X - x) < w + g) & (Y > y - 23 * k - g) & (Y < y - 3 * k + g); s.a[q] = hx(c)
    s.a[(np.abs(X - x + 22 * k) < 9 * k) & (np.abs(X - x) < w - 3) & (Y > y - 20 * k) & (Y < y - 6 * k)] = hx('eaf2fc'); ell_(s, x, y - 23 * k, 49 * k, 9 * k, '1c1c30'); ell_(s, x, y - 23 * k, 46.6 * k, 7.4 * k, 'd8e0ec'); ell_(s, x, y - 22.4 * k, 41 * k, 5.6 * k, 'd8803c'); ell_(s, x - 12 * k, y - 23 * k, 14 * k, 2 * k, 'f4b464'); return f32(s)


def scarf_pot_lid():
    """The next evening there is soup in a pot lid. She has warmed it."""
    s = dinner(); potlid(s, 222, 350, 1.3); bowl(s, 416, 350, 1.7, 'c88c44'); spoon_(s, 312, 346, 60, .6); steam(s, 222, 306, 3, 5); steam(s, 416, 298, 3, 5); return done(f32(s))


# ---------------------------------------------------------------- between shifts

def scarf_melted_sandwich():
    """The foundry from behind, and lunch tins with names on them."""
    s = hall(); X, Y = XY(); rect(s, 340, 268, 640, 284, '1c1420'); rect(s, 340, 270, 640, 281, 'b07c50'); [rect(s, x, 282, x + 14, 344, '4c3028') for x in (372, 590)]
    for i, (x, c) in enumerate(((394, '6c94b0'), (468, 'c88840'), (542, '7c9c68'), (610, '9c80a8'))): rect(s, x - 32, 214, x + 32, 270, '1c1420'); rect(s, x - 29, 217, x + 29, 267, c); rect(s, x - 29, 217, x + 29, 226, 'f0dcb8'); rect(s, x - 20, 238, x + 20, 256, 'fff4dc'); rect(s, x - 14, 245, x + 10, 249, '54404c'); [rect(s, x + d - 2, 202, x + d + 2, 216, '1c1420') for d in (-14, 14)]; rect(s, x - 16, 200, x + 16, 205, '1c1420')
    f32(s); return done(f32(pair(s, 84)))


def scarf_there_is_our_minute():
    """Beside the furnace something shines, as large as a marble."""
    s = hall(); ball_(s, 448, 322, 8); return done(f32(pair(s, 110)))


def scarf_i_know_those_steps():
    """Somebody comes down the stairs, and he never lifts his feet."""
    s = hall(3); dim(s, .84); X, Y = XY(); [(rect(s, 336 + 62 * i, 330 - 46 * i, 640, 338 - 46 * i, '1c1420'), rect(s, 338 + 62 * i, 331 - 46 * i, 640, 335 - 46 * i, 'c08850')) for i in range(5)]; rect(s, 470, 76, 640, 146, 'f8d090'); s.glow(560, 110, 150, 90, 'ffe0a0', .4); f32(s); pic(s, young('rest', 1), 556, 148, 3, True); rect(s, 440, 0, 640, 84, '1c1420'); rect(s, 440, 76, 640, 81, '7c5040'); return done(f32(pair(s, 84)))


def scarf_youre_a_delivery():
    """A time card says that they are late."""
    s = hall(); pic(s, foe(punchcard, 'idle', 0), 480, 350, 3); return done(f32(pair(s, 84)))


def scarf_not_in_there():
    """There is only one place to hide in the whole hall."""
    s = hall(2); mould_(s, 446, 344, 1.0, True); return done(f32(pair(s, 84)))


def scarf_the_mould():
    """A mould as large as a man, and its lid stands open."""
    s = hall(5); dim(s, .8); mould_(s, 284, 350, 1.3, True); return done(f32(s))


def scarf_lid_is_shut():
    """The lid is shut, and the scarf looks out."""
    s = hall(5); dim(s, .8); mould_(s, 330, 350, 1.3, False, True); return done(f32(s))


def scarf_as_tall_as_me():
    """A young man with a clean scarf stops in front of it."""
    s = hall(1); mould_(s, 456, 344, 1.0, False, True); pic(s, young('rest', 1), 196, 350, 4); return done(f32(s))


def scarf_two_eyes():
    """Black, only two eyes, and somebody holds their breath for a very long time."""
    s = Stage(); X, Y = XY(); n = noise(480, 640, 60, 3, 9) - .5; s.a[:] = ramp(clip(.3 + .3 * n), [(0, '06060e'), (1, '14101e')]); f32(s)
    for x in (262, 378): ell_(s, x, 170, 34, 40, 'fcf8f0'); ell_(s, x + 11, 176, 15, 20, '14101e'); ell_(s, x + 6, 168, 5, 6, 'ffffff')
    s.a[np.abs(X - 590 - (Y - 180) * .1) < 2.4] = hx('f8a848'); f32(s); s.glow(596, 180, 60, 190, 'ff9c40', .34); return done(f32(s))


def scarf_really_nice():
    """He has gone, and the lid lifts."""
    s = hall(1); mould_(s, 384, 344, 1.0, True); pic(s, tn(), 330, 350, 4, True); pic(s, rn(), 130, 348, 4); return done(f32(s))


def scarf_with_the_potatoes():
    """Today, at the large furnace. She holds the minute to her ear."""
    s = old_('cinder'); pic(s, mother_('idle', 0), 480, 352, 2); ball_(s, 398, 196, 9); X, Y = XY(); [(s.a.__setitem__(seg(X, Y, (x, y), (x, y - 22)) < 1.6, hx('fff0b4')), s.a.__setitem__(seg(X, Y, (x, y - 22), (x + 9, y - 17)) < 1.8, hx('fff0b4')), ell_(s, x - 4, y, 5, 4, 'fff0b4')) for x, y in ((360, 150), (330, 110), (384, 84))]; return done(f32(pair(s, 84)))


def scarf_logbook():
    """One minute returned."""
    s = paper_(Stage()); s.a = s.a * .95; f32(s); [write(s, t, 84, 104 + 54 * i, 13, '3c4c8c', 550 + i, k=2.4) for i, t in enumerate(('One minute returned.', 'One scarf admired,', 'by its owner.'))]; ell_(s, 480, 120, 19, 19, 'b88428'); ell_(s, 480, 120, 16, 16, 'fce08c'); ell_(s, 475, 115, 5, 5, 'ffffff'); mould_(s, 486, 318, .56, False, True); return end_page(f32(s))


def scarf_inside_there_was():
    """An evening in Millstead. She tells the children a story, and the end of it is missing."""
    s = night_window(); s.a = s.a * .92; f32(s); s.glow(400, 330, 240, 120, 'ffc878', .3); f32(s)
    for x, c, h, f_ in ((250, 'green', 'ginger', False), (330, 'blue', 'hair', False), (408, 'linen', 'bark', False)): pic(s, (ambush.folk(c, 'linen', h, t=0), 38, 78), x, 352, 2, f_)
    return low(f32(s))


ORDER = 'where_is_my_bowl:wo-ist-meine-schuessel a_red_dot:ein-roter-punkt very_carefully:sehr-sorgfaeltig on_friday:am-freitag pot_lid:der-topfdeckel melted_sandwich:geschmolzenes-brot there_is_our_minute:da-ist-die-minute i_know_those_steps:diese-schritte youre_a_delivery:eine-lieferung not_in_there:nicht-da-rein the_mould:die-form lid_is_shut:der-deckel-ist-zu as_tall_as_me:so-gross-wie-ich two_eyes:zwei-augen really_nice:wirklich-schoen with_the_potatoes:das-mit-den-kartoffeln logbook:logbuch inside_there_was:und-darin-war'
SCENES = {f'scarf_{a}': b for a, b in (q.split(':') for q in ORDER.split())}
NAMES = {n: n for n in SCENES}


if __name__ == '__main__':
    import sys
    for n in sys.argv[1:] or SCENES: globals()[n]().save(NAMES[n])
