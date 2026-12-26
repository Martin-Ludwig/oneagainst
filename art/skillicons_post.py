"""Icons of the sets of the post office: Sorting Hall and Waiting Room, and of its two bosses."""
from skillparts import *

PAINT = {}
B_MEADOW = ramp('14282c 1f443c 356c4c 5c9458 94b868 ccd890 f8f4cc')
B_LAMP = ramp('24182c 442c38 744c48 a8745c d8a47c f4d4a0 fff4d4')
B_TUNNEL = ramp('0e1430 182450 2c4078 4c6ca4 7ca4c8 b8d8e4 f4fcf4')
PAPER = ramp('545c90 8088b4 b8bcd8 e8e8f0 fffcf8 ffffff')
KRAFT = ramp('4c3020 7c5234 a87c4c cca470 ecd0a0 fff0cc')
STRING = ramp('5c4c5c 9c8c88 d8c8a8 f8ecc8 ffffff')
WAX = ramp('5c3410 94601c d49838 f4c45c ffe49c fffce0')
NAVY = ramp('10183c 1c2c5c 34508c 6484bc a8c8e4 e8f8fc')
SEAT = ramp('183c3c 2c6460 4c9484 84c4a8 c4ecc8 f4fff0')
WORM = ramp('2c3420 546434 8c9c4c c4cc74 f0f4b4 ffffe8')
E_SPEED = ramp('5c94b8 a4dcec e8fcff ffffff')


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


def letter(c, w=18, h=12, stamp=True):
    """An envelope around the origin."""
    c.put(rect(-w / 2, -h / 2, w / 2, h / 2, .8), PAPER, 2.4); c.flat(line([(-w / 2 + 1, -h / 2 + 1), (0, h * .12), (w / 2 - 1, -h / 2 + 1)], 1.2, False), '545c90', .4)
    if stamp: c.flat(rect(w / 2 - 5, h / 2 - 5, w / 2 - 1.6, h / 2 - 1.4), '4c94b4', .3)


def package(c, w=24, h=18):
    """Brown paper and a string, its middle at the origin."""
    c.put(rect(-w / 2, -h / 2, w / 2, h / 2, 1.2), KRAFT, 4); c.put(rect(-1.2, -h / 2, 1.2, h / 2), STRING, 1, out=None); c.put(rect(-w / 2, -1.2, w / 2, 1.2), STRING, 1, out=None)
    for s in (-1, 1): c.put(line([(0, -h / 2), (5 * s, -h / 2 - 5), (8 * s, -h / 2 - 1), (0, -h / 2)], 1.7), STRING, 1)


def opener(c, L=30):
    """A letter opener that points up."""
    c.put(blob((-2.6, 0), (-3, -L * .6), (0, -L), (3, -L * .6), (2.6, 0)), STEEL, 2, sharp=True); c.put(ell(0, 2, 4, 2.4), GOLD, 1.6); c.put(line([(0, 3), (0, 11)], 4), NAVY, 2)


def speed(c, rows, col='e8fcff'):
    """Lines that something leaves behind: (x0, x1, y)."""
    for a, b, y in rows: c.flat(line([(a, y), (b, y)], 1.8, False), col, .3)


@icon('post_cut')
def f(c):
    c.bg(B_MEADOW, 22, 24, 38, 1., seed=501); c.flat(line([(3, 40), (18, 28), (40, 6)], 2.4), 'fffce0', .5)
    with at(18, 33, 12): letter(c, 26, 16)
    with at(25, 24, 48): opener(c, 26)


@icon('post_cut', 1)
def f(c):
    c.bg(B_MEADOW, 28, 24, 38, 1.1, seed=502)
    for y, a in ((16, -9), (33, 8)):
        with at(17, y, a): letter(c, 22, 13)
    cut(c, (44, 5), (22, 45), 4, E_WHITE, bend=5, halo='d8fcb0')
    with at(37, 23, -16): opener(c, 21)


@icon('post_cut', 2)
def f(c):
    c.bg(B_MEADOW, 24, 25, 38, 1.3, rays=12, seed=503)
    for x, y, a in ((9, 13, -24), (38, 14, 28), (10, 38, 20), (37, 39, -18)):
        with at(x, y, a, .72): letter(c, 18, 12)
    c.fire(star(24, 26, 15, 6, 8, -70), E_WHITE, 3, halo='e8fcb0', hr=5, hk=.8)
    with at(24, 33, 0): opener(c, 29)


@icon('post_wax')
def f(c):
    """Golden wax holds together what was open."""
    c.bg(B_LAMP, 22, 22, 38, 1.1, seed=504)
    with at(23, 32, -6): letter(c, 34, 22, False)
    m = blob((14, 26), (20, 21), (28, 22), (33, 28), (31, 36), (24, 39), (16, 36)); c.halo(m, 'ffd870', 5, .6); c.put(m, WAX, 4, gloss=.6); c.flat(ring(23.6, 30, 5.4, 1.3), '94601c', .4); c.flat(line([(20.6, 30), (23, 32.6), (27, 27.4)], 1.5, False), '94601c', .3)
    c.put(line([(38, 3), (34, 14)], 6), NAVY, 2); c.put(line([(34, 14), (32, 18)], 3), WAX, 1); c.twinkle(12, 12, 4)


@icon('post_cart')
def f(c):
    """A cart full of letters that runs away on its own."""
    c.bg(B_TUNNEL, 30, 22, 38, 1.2, seed=505); speed(c, ((2, 15, 17), (3, 11, 25), (1, 13, 33)))
    for x, y, a in ((19, 13, -20), (30, 10, 14), (39, 14, 30)):
        with at(x, y, a, .8): letter(c, 16, 11)
    c.put(poly((13, 17), (45, 17), (40, 34), (18, 34)), GOLD, 4); c.flat(line([(16, 23), (43, 23)], 1.4, False), '7a3b1e', .3); c.put(line([(13, 18), (7, 9)], 2.6), IRON, 1.2)
    for x in (21, 37): c.put(ell(x, 39, 5.4), NAVY, 2); c.put(ell(x, 39, 1.8), GOLD, 1, out=None)


@icon('post_horn')
def f(c):
    c.bg(B_MEADOW, 18, 26, 38, 1.1, seed=506); c.put(ring(20, 28, 10, 4), BRASS, 1.8, gloss=.4); c.put(line([(6, 14), (13, 20), (21, 21)], 3.2), BRASS, 1.4); c.put(ell(6, 13, 2.4), BRASS, 1)
    c.put(poly((25, 19), (39, 8), (45, 22), (29, 25)), BRASS, 4, gloss=.5); c.put(ell(42, 15, 3.4, 7.6, -22), ramp('3a2016 6e4322 a8712e'), 1.4); c.put(line([(20, 38), (18, 43), (22, 46)], 3), SEAT, 1)
    speed(c, ((33, 45, 32), (35, 46, 37), (32, 42, 42)), 'f8f8d4')


@icon('post_air')
def f(c):
    """A paper plane, and the air behind it is still hurrying."""
    c.bg(B_TUNNEL, 32, 18, 38, 1.2, seed=507)
    for q in ([(2, 42), (14, 40), (24, 30)], [(3, 32), (12, 32), (20, 26)], [(10, 46), (24, 44), (31, 34)]): c.flat(line(q, 1.8), 'e8fcff', .3)
    c.put(poly((45, 5), (11, 20), (22, 26)), PAPER, 3); c.put(poly((45, 5), (22, 26), (26, 38)), PAPER, 2, v=-.18); c.put(poly((45, 5), (26, 38), (33, 29)), PAPER, 3, v=.1); c.flat(line([(38, 10), (20, 21)], 1.2, False), '4c94b4', .3)


def tail(c, pts, w=5):
    c.put(line(pts, w), STRING, 2)
    for i in range(2, 10, 2):
        k = i / 10 * (len(pts) - 1); j = min(int(k), len(pts) - 2); u = k - j; x = pts[j][0] * (1 - u) + pts[j + 1][0] * u; y = pts[j][1] * (1 - u) + pts[j + 1][1] * u; c.flat(line([(x - 1.4, y + 1.8), (x + 1.4, y - 1.8)], 1., False), '9c8c88', .4)


@icon('waiting_end')
def f(c):
    """The loose end of a string snaps."""
    c.bg(B_LAMP, 26, 22, 38, 1., seed=508); tail(c, [(2, 40), (16, 38), (26, 26), (38, 18)]); c.fire(star(40, 15, 9, 3.4, 7, -60), E_WHITE, 2, halo='fff0c0', hr=4, hk=.7)


@icon('waiting_end', 1)
def f(c):
    c.bg(B_LAMP, 28, 24, 38, 1.3, rays=10, seed=509); tail(c, [(2, 12), (12, 5), (24, 10), (30, 24), (22, 34), (32, 38)], 6.4); c.fire(star(35, 36, 13, 5, 8, -70), E_WHITE, 3, halo='ffe8a0', hr=5, hk=.8)
    for a, b in (((12, 26), (17, 24)), ((9, 33), (15, 32))): c.flat(line([a, b], 1.6, False), 'fff8dc', .3)


@icon('waiting_chair')
def f(c):
    """An armchair that somebody kept free."""
    c.bg(B_LAMP, 24, 20, 38, 1.2, seed=510); c.put(blob((11, 30), (11, 12), (18, 6), (30, 6), (37, 12), (37, 30)), SEAT, 6)
    c.put(rect(12, 27, 36, 36, 3), SEAT, 3, v=.1)
    for x in (4, 34): c.put(rect(x, 22, x + 10, 40, 4), SEAT, 3, gloss=.2)
    for x in (9, 38): c.put(rect(x - 1.4, 40, x + 1.4, 45), WOOD, 1)
    with at(24, 17): c.flat(heart(5.4), 'fff4d4', .3)


@icon('waiting_knot')
def f(c):
    c.bg(B_TUNNEL, 24, 24, 38, 1.2, seed=511); c.put(line([(1, 25), (12, 24), (20, 16), (31, 17), (33, 28), (24, 34), (16, 27)], 5.6), STRING, 2.4); c.put(line([(47, 23), (36, 25), (27, 33), (17, 32), (15, 21), (24, 15), (33, 22)], 5.6), STRING, 2.4)
    c.put(blob((18, 21), (24, 18), (30, 21), (31, 27), (25, 31), (18, 28)), STRING, 4, v=.08); c.flat(line([(20, 27), (28, 21)], 1.2), '9c8c88', .4); c.flat(line([(22, 29.4), (30, 24)], 1.2), '9c8c88', .4)
    for x, y in ((8, 11), (40, 38)): c.twinkle(x, y, 3)


@icon('waiting_stop')
def f(c):
    """A wedge of rubber holds a door."""
    c.bg(B_LAMP, 12, 20, 38, 1.1, seed=512); c.put(rect(24, 2, 44, 38), NAVY, 4)
    for y in (7, 22): c.put(rect(28, y, 40, y + 11), NAVY, 1.6, v=-.14, out=None)
    c.put(ell(27.4, 21, 2), GOLD, 1); c.put(poly((4, 42), (32, 30), (32, 42)), WAX, 3, gloss=.3); c.flat(rect(2, 42, 46, 44), '24182c', .5)
    for q in ([(6, 31), (12, 28)], [(11, 23), (16, 25)]): c.flat(line(q, 1.8, False), 'fff8dc', .3)


@icon('waiting_line')
def f(c):
    """Everybody in the queue gives a hand, one after the other."""
    c.bg(B_MEADOW, 26, 18, 38, 1.1, seed=513)
    for i, (x, k, cols) in enumerate(((39, .72, NAVY), (28, .88, SEAT), (14, 1.06, KRAFT))):
        with at(x, 44, 0, k): c.put(blob((-8, 1), (-7, -14), (0, -18), (7, -14), (8, 1)), cols, 4); c.put(ell(0, -23, 6.4), CREAM, 3); c.flat(ell(-2, -24, .9), '24182c', .5); c.flat(ell(2.4, -24, .9), '24182c', .5)
    with at(39, 11, 10, .9): c.put(rect(-6, -4.6, 6, 4.6, .6), PAPER, 1.4); [c.flat(rect(-3.6 + 3 * i, -2, -2 + 3 * i, 2), '34508c', .3) for i in range(3)]


@icon('mail_run')
def f(c):
    """The night mail comes straight at one."""
    c.bg(B_TUNNEL, 24, 22, 38, 1.4, rays=14, seed=514); c.put(ell(24, 25, 17), WORM, 8); c.put(ell(24, 12, 15, 5), NAVY, 2); c.put(rect(12, 4, 36, 12, 3), NAVY, 2); c.flat(rect(12, 9.6, 36, 11.4), 'e4b84c', .3)
    m = ell(24, 28, 8); c.halo(m, 'f8ffc0', 8, 1.); c.fire(m, ramp('c8e850 e8fc80 f8ffc0 ffffff'), 3)
    for x in (13, 35): c.put(ell(x, 21, 2.6), NIGHT, 1, out=None)
    for a, b in (((2, 45), (17, 40)), ((46, 45), (31, 40))): c.put(line([a, b], 2.4, False), IRON, 1)


@icon('mail_handcar')
def f(c):
    c.bg(B_TUNNEL, 28, 26, 38, 1.2, seed=515); speed(c, ((1, 10, 24), (2, 8, 31)))
    with at(26, 0, 0):
        c.put(line([(-15, 9), (15, 19)], 3.4, False), WOOD, 1.4); c.put(line([(0, 14), (0, 31)], 4), IRON, 1.6); c.put(ell(0, 14, 2.6), GOLD, 1); c.put(rect(-17, 30, 17, 35.4, 1), GOLD, 2)
        for x in (-10, 10): c.put(ell(x, 38, 5.4), NAVY, 2); c.put(ell(x, 38, 1.8), GOLD, 1, out=None)
    c.flat(rect(2, 43.6, 46, 45.4), 'a8c8e4', .3)
    for x, y in ((38, 43), (43, 39), (45, 44)): c.twinkle(x, y, 2)


@icon('string_ends')
def f(c):
    """The quick end flicks."""
    c.bg(B_LAMP, 30, 20, 38, 1.1, seed=516)
    with at(10, 38, 0, .8): package(c)
    tail(c, [(10, 28), (14, 15), (27, 11), (39, 17)], 4.4); speed(c, ((20, 31, 25), (23, 33, 31)), 'fff8dc')
    c.fire(star(41, 18, 7, 2.6, 6, -60), E_WHITE, 2, halo='fff0c0', hr=4, hk=.7)


@icon('string_ends', 1)
def f(c):
    """The slow end takes a while, and then it comes down."""
    c.bg(B_LAMP, 24, 28, 38, 1.4, rays=12, seed=517)
    with at(11, 40, 0, .7): package(c)
    tail(c, [(11, 31), (8, 13), (22, 4), (36, 10), (38, 28)], 8); c.fire(star(38, 34, 12, 5, 9, -80), E_WHITE, 3, halo='ffe8a0', hr=5, hk=.8)
