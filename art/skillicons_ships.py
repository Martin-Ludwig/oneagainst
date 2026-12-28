"""Icons of the sets of the acts 21 to 23: Deck, Lecture, Corridor, Concord and Table. They fill the round button: what counts lies inside the circle, few large shapes on a calm ground."""
from skillparts import *

PAINT = {}
B_DECK = ramp('14243c 24486c 4480ac 7cb4d0 bce0ec f8ffff')
B_SUN = ramp('183c64 2c70a0 5cacd0 a4dce8 f0f4d8 fffce0')
B_BOARD = ramp('0c241c 163c30 24584a 3c7c68 6cac90 b4e0c4')
B_HALL = ramp('2c1824 583438 8c5848 c08c60 e8c48c fff0c8')
B_NIGHT = ramp('100e24 1c1c40 30346c 505c9c 8494c4 d0dcf4')
B_FEAST = ramp('20183c 3c2c60 645088 9880b4 ccb8d8 fcf0ff')
B_LINEN = ramp('342848 5c4c70 8c7c98 c0b0bc ece0dc fffcf4')
PAGE = ramp('9c8878 d0c0a0 f0e8d0 fffcf0 ffffff')
CHALK = ramp('98a4b0 d0d8dc f4f8f4 ffffff')
PENCIL = ramp('5c1434 a02c48 e05060 fc8c88 ffd4c8')
INKY = ramp('0c0a20 1c1c40 383c70 6470a4 a8b8dc')
FEATHER = ramp('8c84a8 c4c0d4 f0ecf0 ffffff')
TURQ = ramp('0c4048 187078 30a8a0 78dccc d0fff0')
LINEN = ramp('847ca0 bcb4c8 e8e0e4 fffcf8 ffffff')
SILVER = ramp('3c4464 707c9c acb8cc e4ecf4 ffffff')
GLASS = ramp('4c74a0 88b4d0 c4e4f0 f4ffff ffffff')
POTATO = ramp('4c2c1c 845430 bc8848 e8bc70 fce8a8')
STAR = ramp('5c2030 a84858 f0848c ffc0b0 fff0dc')
MAPLE = ramp('4c2414 8c4c20 c88438 ecb864 ffe8ac')
HAIR = {'A': [(0, 0, 4, 12), (4, 12, 8, 0), (1.6, 4.4, 6.4, 4.4)], 'B': [(1, 0, 1, 12), (1, 12, 6, 9), (6, 9, 1, 6.4), (1, 6.4, 7, 3), (7, 3, 1, 0)], 'S': [(8, 10, 5, 12), (5, 12, 1, 10), (1, 10, 1.6, 7), (1.6, 7, 6.6, 5), (6.6, 5, 7.6, 2), (7.6, 2, 4, 0), (4, 0, 0, 2)]}


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


def letter(c, ch, x, y, k=1., w=3.6, cols=PAGE):
    m = None
    for a, b, d, e in HAIR[ch]: q = line([(x + (a - 4) * k, y - (b - 6) * k), (x + (d - 4) * k, y - (e - 6) * k)], w, False); m = q if m is None else m | q
    c.put(m, cols, 1.8)


def pencil(c, L=34, w=8):
    """Points down, its middle at the origin."""
    h = L / 2; c.put(rect(-w / 2, -h, w / 2, h - 9), PENCIL, 2.6); c.put(rect(-w / 2, -h, w / 2, -h + 4), GOLD, 1.6); c.put(poly((-w / 2, h - 9), (w / 2, h - 9), (0, h)), PAGE, 1.6); c.put(poly((-1.6, h - 3.4), (1.6, h - 3.4), (0, h)), PENCIL, .8)


def quill(c, L=30, w=11, cols=FEATHER):
    """A feather that points up, its quill at the origin."""
    c.put(blob((0, 0), (-w * .5, -L * .35), (-w * .42, -L * .75), (w * .1, -L), (w * .5, -L * .7), (w * .42, -L * .3)), cols, 3.4); c.flat(line([(0, 4), (0, -L * .5), (1, -L * .9)], 1.4), 'a094b8', .9)


def spoon(c, L=34):
    """Its bowl points up, the middle at the origin."""
    h = L / 2; c.put(line([(0, -h + 10), (0, h)], 4.4), MAPLE, 2); c.put(ell(0, -h + 6, 7.4, 9.4), MAPLE, 3.4); c.put(ell(-.4, -h + 6, 4.4, 6.2), ramp('4c2414 7c4420 a86c30 d09c50'), 2, v=-.1)


def goblet(c, fill=GOLD):
    """A glass on a thin leg. Its rim lies at the origin."""
    c.put(rect(-1.4, 12, 1.4, 25), GLASS, 1); c.put(ell(0, 26, 8, 2.6), GLASS, 1.6); c.put(blob((-8, 0), (-7.6, 8), (0, 14), (7.6, 8), (8, 0), (0, 1.6)), GLASS, 3); c.put(blob((-6.4, 4), (-5.6, 8), (0, 11.6), (5.6, 8), (6.4, 4), (0, 5.4)), fill, 2); c.put(ell(0, 0, 8, 2.2), GLASS, 1, v=.1)


def pillow(c, w=30, h=22, cols=LINEN):
    a, b = w / 2, h / 2; c.put(blob((-a, -b), (0, -b * .84), (a, -b), (a * .88, 0), (a, b), (0, b * .84), (-a, b), (-a * .88, 0)), cols, 6)


# ---------------------------------------------------------------- the deck

for i_, (ch_, a_) in enumerate((('A', -8), ('B', 6), ('S', 0))):
    def f(c, i_=i_, ch_=ch_, a_=a_):
        c.bg(B_DECK, 26, 20, 38, 1. + .2 * i_, rays=(0, 0, 12)[i_], seed=2101 + i_); i_ == 2 and c.halo(ell(24, 24, 15), 'fff0b0', 8, .8)
        with at(24, 24, a_): c.put(rect(-14, -15, 14, 15, 2), PAGE, 3); letter(c, ch_, 0, 0, 1.6, 4.6, INKY if i_ < 2 else PENCIL)
        i_ == 0 and c.flat(line([(35, 9), (42, 15)], 2.4), 'ffffff', .9); i_ == 1 and [c.flat(line([(x, 7), (x + 3, 13)], 2.4), 'ffffff', .9) for x in (34, 40)]
    PAINT['deck_word', i_] = f


@icon('deck_sun')
def f(c):
    c.bg(B_SUN, 34, 12, 40, 1.3, seed=2104); rays(c, 34, 13, 11, 17, 10, 3, 'fff4b0'); c.put(ell(34, 13, 8.4), GOLD, 4)
    c.put(line([(7, 14), (34, 42)], 3.4, False), MAPLE, 1.6); c.put(line([(40, 28), (12, 42)], 3.4, False), MAPLE, 1.6); c.put(line([(9, 16), (17, 31), (28, 35), (39, 28)], 6.4), DECKCLOTH, 3); [c.flat(line(p, 2, False), 'e8f4f8', .9) for p in ([(10, 25), (16, 21)], [(19, 36), (22, 30)], [(30, 38), (30, 31)])]


DECKCLOTH = ramp('1c3c60 34648c 609cc0 98cce0 e0f8fc')


@icon('deck_footnote')
def f(c):
    c.bg(B_LINEN, 24, 18, 38, 1., seed=2105); c.put(rect(9, 6, 39, 26, 1), PAGE, 2); [c.flat(rect(13, y, 13 + w, y + 1.8), 'a89c94', .9) for y, w in ((10, 20), (14, 22), (18, 14))]
    c.halo(star(26, 31, 13, 6, 5), 'fff0c0', 5, .5); c.put(star(26, 31, 14, 6.4, 5), STAR, 4)


@icon('deck_strike')
def f(c):
    c.bg(B_LINEN, 24, 24, 38, 1., seed=2106); c.put(rect(6, 9, 42, 40, 1), PAGE, 2); [c.flat(rect(10, y, 10 + w, y + 2.4), '8c8498', .9) for y, w in ((15, 24), (22, 28), (30, 20))]
    c.put(line([(9, 33), (22, 24), (38, 14)], 4.6), PENCIL, 1.8)
    with at(33, 24, 28, .86): pencil(c)


# ---------------------------------------------------------------- the lecture

@icon('lecture_chalk')
def f(c):
    c.bg(B_BOARD, 24, 28, 38, 1.1, seed=2107); c.put(puff((14, 32, 9), (25, 35, 10), (36, 31, 8.4), (22, 27, 8), (31, 25, 7)), CHALK, 5, out=None, v=-.12, k=.8)
    with at(26, 17, 42): c.put(rect(-5, -13, 5, 13, 2.4), CHALK, 3.4); c.flat(rect(-5, -13, 5, -9), 'b8c4cc', .9)
    [c.flat(ell(x, y, 1.4), 'f4fff4', .9) for x, y in ((9, 15), (13, 9), (40, 17), (38, 9))]


@icon('lecture_glasses')
def f(c):
    c.bg(B_BOARD, 24, 22, 38, 1.4, seed=2108); c.halo(ell(24, 24, 18, 10), 'fff4c0', 7, .6); c.put(line([(12, 22), (24, 17), (36, 22)], 3.4), GOLD, 1.4)
    for x in (13.4, 34.6): c.put(ell(x, 25, 10.4), GOLD, 2.4); c.put(ell(x, 25, 7.4), GLASS, 3); c.flat(line([(x - 4, 26), (x + 1, 20)], 2.4), 'ffffff', .95)


@icon('lecture_potato')
def f(c):
    c.bg(B_HALL, 26, 18, 38, 1.2, seed=2109); c.halo(ell(24, 26, 15, 11), 'fff0b0', 6, .5); c.put(blob((8, 26), (13, 15), (26, 12), (38, 18), (41, 28), (33, 37), (17, 37)), POTATO, 5); c.put(blob((11, 28), (19, 21), (33, 21), (39, 28), (32, 35), (18, 35)), PAGE, 3); [c.flat(ell(x, y, 1.3), '6c4024', .9) for x, y in ((17, 18), (27, 16), (35, 20))]
    [c.fire(line([(x, 11), (x - 2, 7), (x + 1, 3)], 2.2), E_WHITE, .8) for x in (18, 30)]


@icon('lecture_answer')
def f(c):
    c.bg(B_BOARD, 26, 22, 40, 1.4, rays=12, seed=2110); c.halo(line([(10, 25), (20, 36), (39, 11)], 7), 'fff8c0', 7, .7); c.put(line([(10, 25), (20, 36), (39, 11)], 8, False), CHALK, 2.6)


# ---------------------------------------------------------------- the corridor

@icon('corridor_swing')
def f(c):
    c.bg(B_NIGHT, 30, 20, 38, 1.1, seed=2201); c.fire(arc(20, 32, 25, 215, 320, 3), E_WHITE, .8)
    with at(29, 22, 28): pillow(c)


@icon('corridor_swing', 1)
def f(c):
    c.bg(B_NIGHT, 20, 30, 40, 1.4, rays=10, seed=2202)
    with at(22, 29, -24, 1.12): pillow(c)
    for x, y, a in ((37, 14, 30), (42, 27, 80), (11, 11, -40)):
        with at(x, y, a, .5): quill(c, 24)
    c.fire(star(35, 37, 7, 3, 6), E_WHITE, .8)


@icon('corridor_feathers')
def f(c):
    c.bg(B_NIGHT, 24, 14, 38, 1.2, seed=2203)
    for x, y, a, k in ((12, 24, -58, .8), (36, 21, 48, .8), (24, 41, 24, 1.15)):
        with at(x, y, a, k): quill(c)


@icon('corridor_feet')
def f(c):
    c.bg(ramp('102040 1c4470 3480b0 78bcdc c4ecf8 ffffff'), 24, 26, 38, 1.1, seed=2204)
    ICE = ramp('3c5c94 6c94c4 a4c8e4 dcf0fc ffffff')                                      # two soles that look out at the end of a blanket
    for x, s in ((15, -1), (33, 1)):
        c.put(blob((x - 5, 36), (x + 5, 36), (x + 6 + s, 26), (x + 8 + s, 18), (x + s * 2, 13), (x - 8 + s, 18), (x - 6 + s, 26)), ICE, 4.4); [c.put(ell(x + s * 2 - s * (7 - 4 * i), 13.4 - (1.4, 3.4, 4.2, 4, 2.8)[i] + 1.2 * (i == 0), 2.4 + .9 * (i == 4)), ICE, 1.4) for i in range(5)]; c.flat(ell(x, 32, 3.4, 3), 'f0a8b8', .9); c.flat(ell(x + s, 19, 5, 2.4), 'f0a8b8', .9)
    c.put(blob((-2, 33), (12, 36), (24, 33), (36, 36), (50, 33), (50, 52), (-2, 52)), TURQ, 4); c.flat(line([(-2, 40), (12, 43), (24, 40), (36, 43), (50, 40)], 2), 'd0fff0', .8)
    [c.twinkle(x, y, 3) for x, y in ((24, 24), (6, 10), (42, 9))]


@icon('corridor_seam')
def f(c):
    c.bg(B_NIGHT, 24, 24, 38, 1.2, seed=2205); c.halo(ell(24, 26, 14), '90ecd4', 7, .5)
    with at(24, 27, -6, 1.16): pillow(c, 30, 24)
    c.put(line([(9, 32), (20, 26), (31, 27), (40, 20)], 1.6), TURQ, .8); [c.put(line([(x - 2, y - 4), (x + 2, y + 4)], 3, False), TURQ, 1.2) for x, y in ((14, 29), (20, 27), (26, 26), (32, 25))]
    with at(38, 13, 40): c.put(poly((-1.7, 9), (1.7, 9), (0, -11)), STEEL, 1.2); c.put(ell(0, 9, 2.6), STEEL, 1.2)
    c.put(line([(32, 25), (38, 26), (33, 19)], 1.6), TURQ, .8)


@icon('corridor_door')
def f(c):
    c.bg(B_NIGHT, 24, 40, 38, 1.5, seed=2206); c.halo(rect(12, 40, 36, 44), 'ffd890', 8, 1.); c.put(rect(9, 3, 39, 42, 1), MAPLE, 2.4); c.put(rect(13, 7, 35, 42), DECKCLOTH, 2.6); c.put(ell(24, 17, 6.4), GOLD, 1.8); c.put(ell(24, 17, 4.2), INKY, 1.6); c.put(rect(16, 28, 32, 38, 1), DECKCLOTH, 1.6, v=-.12); c.put(ell(32, 26, 2.2), GOLD, 1.4); c.flat(rect(12, 41, 36, 43), 'fff0b0', .9)


# ---------------------------------------------------------------- Concord

for i_, (a_, r_) in enumerate(((24, 200), (-30, 20), (0, 90))):
    def f(c, i_=i_, a_=a_, r_=r_):
        c.bg(B_HALL, 24, 26, 38, 1. + .2 * i_, rays=(0, 0, 12)[i_], seed=2301 + i_)
        if i_ < 2: c.put(ell(24, 38, 20, 7), SILVER, 2); c.put(ell(24, 37, 17, 5), ramp('6c2c18 b0602c e89c44 fcd078'), 2); c.fire(arc(24, 36, 13, r_, r_ + 200, 2.4, 4), E_WHITE, .8)
        else: c.halo(ell(24, 14, 10, 12), 'fff0b0', 8, .8)
        with at(24 + (3 - 6 * i_ if i_ < 2 else 0), 21 + 3 * (i_ == 2), a_ + (180 if i_ < 2 else 0), 1.06 + .1 * (i_ == 2)): spoon(c)
    PAINT['concord_spoon', i_] = f


@icon('concord_coat')
def f(c):
    c.bg(B_FEAST, 24, 18, 38, 1.1, seed=2304); c.put(line([(24, 13), (24, 8), (28, 5), (25, 2)], 2.6), GOLD, 1.2); c.put(line([(8, 20), (24, 12), (40, 20)], 4.4, False), MAPLE, 1.8)
    c.put(blob((14, 17), (24, 14), (34, 17), (40, 40), (32, 44), (16, 44), (8, 40)), ramp('1c2c54 34508c 5c80b8 98b8dc e0f0fc'), 4); c.put(poly((20, 15), (28, 15), (24, 26)), LINEN, 1.4); [c.put(ell(24, y, 1.8), GOLD, 1.) for y in (30, 36)]; c.put(rect(27.4, 27, 35, 35, .6), PAGE, 1.4); c.flat(rect(29.6, 30, 33, 32), 'e05060', .9)


@icon('concord_nothanks')
def f(c):
    c.bg(B_FEAST, 28, 24, 38, 1.2, seed=2305); c.put(ell(37, 31, 13, 15), LINEN, 2); c.put(ell(37, 31, 8, 10), LINEN, 2, v=-.10)
    c.fire(arc(20, 24, 18, -50, 50, 2.6), E_WHITE, .8)
    with at(19, 26, -6, 1.06): open_hand(c, cuff=LINEN)


@icon('concord_napkin')
def f(c):
    c.bg(B_FEAST, 24, 30, 38, 1.2, seed=2306); c.put(ell(24, 38, 19, 6), SILVER, 2); c.put(poly((24, 6), (41, 37), (7, 37)), LINEN, 4, sharp=True); c.put(poly((24, 6), (24, 37), (7, 37)), LINEN, 3, sharp=True, v=-.12); c.put(poly((7, 37), (16, 25), (24, 37)), LINEN, 2, sharp=True, v=.1); c.put(poly((41, 37), (32, 25), (24, 37)), LINEN, 2, sharp=True, v=-.02); [c.flat(line(p, 1.6, False), 'd8a848', .9) for p in ([(9, 35), (16, 27)], [(39, 35), (32, 27)])]


# ---------------------------------------------------------------- the table

@icon('table_speech')
def f(c):
    c.bg(B_FEAST, 24, 16, 40, 1.3, rays=10, seed=2307); c.put(blob((14, 6), (34, 6), (34, 24), (38, 34), (30, 44), (12, 42), (16, 30), (13, 18)), PAGE, 3); [c.flat(rect(17, y, 17 + w, y + 1.8), '8c8498', .9) for y, w in ((11, 13), (15, 14), (19, 9), (23, 14), (27, 14), (31, 12), (35, 14))]; c.put(rect(12, 4, 36, 8.6, 2), PAGE, 1.8, v=-.08)


@icon('table_salt')
def f(c):
    c.bg(ramp('142c40 24546c 4c8ca0 8cc4c8 d0f0e8 ffffff'), 22, 18, 38, 1.1, seed=2308)
    with at(29, 17, 208): c.put(blob((-8, 12), (-7, -6), (0, -8), (7, -6), (8, 12), (0, 14)), GLASS, 4); c.put(blob((-6, 11), (-6, 1), (6, 1), (6, 11)), CHALK, 2); c.put(blob((-7.6, -5), (-6, -13), (0, -15), (6, -13), (7.6, -5), (0, -3.6)), SILVER, 3); [c.flat(ell(x, -11, 1.1), '28284c', .9) for x in (-3, 0, 3)]
    [c.put(rect(x - 1.6, y - 1.6, x + 1.6, y + 1.6), CHALK, .8) for x, y in ((18, 33), (24, 36), (14, 38), (21, 42), (28, 41), (11, 32))]


@icon('table_glass')
def f(c):
    c.bg(B_FEAST, 24, 14, 40, 1.5, rays=12, seed=2309); c.fire(star(24, 11, 9, 3.6, 8), E_WHITE, .8, halo='fff0b0')
    with at(14, 17, 14, 1.): goblet(c)
    with at(34, 17, -14, 1.): goblet(c, PENCIL)


@icon('table_breakfast')
def f(c):
    c.bg(B_SUN, 24, 10, 40, 1.4, rays=10, seed=2310); c.put(ell(24, 37, 21, 7), SILVER, 2.4); c.put(blob((9, 35), (10, 25), (24, 21), (38, 25), (39, 35), (24, 38)), ramp('5c3018 9c5c28 d89c48 fcd888 fff8cc'), 5); [c.put(line([(x, 25), (x + 4, 32)], 2.6), ramp('5c3018 8c5024 b87434'), 1) for x in (15, 23, 31)]
    for s in (-1, 1): c.fire(arc(24, 17, 9, -90 + 28 * s - 14, -90 + 28 * s + 14, 2.2), E_WHITE, .8); c.fire(arc(24, 19, 15, -90 + 30 * s - 14, -90 + 30 * s + 14, 2.2), E_WHITE, .8)
