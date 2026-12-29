"""Icons of the set of Cakebridge: sponge, icing and jam. Few large shapes on a calm ground."""
from skillicons_inside import *

OWN = {}
B_MINT = ramp('1c3c44 30605c 549080 88bca4 bcdcc8 f0fff4')
B_PLUM = ramp('281c3c 442c5c 6c4880 9c74a8 ccacd0 f8ecfc')
B_ROSE = ramp('4c2844 784468 a87090 d4a0b4 f0ccd4 fff4f4')
SPONGE = ramp('9c6428 d09c48 f4cc7c fce4ac fff8dc')
FROST_ = ramp('a094cc d0c8ec f4f0ff ffffff ffffff')
JAM = ramp('3c1448 6c2c74 a050a0 d08cc8 f4c4ec')


def icon(skill, stage=0):
    def reg(f): OWN[skill, stage] = f; return f
    return reg


def berry(c, x, y, r=4.4): c.put(ell(x, y, r, r), JAM, r * .7); c.flat(ell(x - r * .3, y - r * .35, r * .28, r * .24), 'fce0f8')
def slice_(c, x0, x1, y1, h=24, berry_=True):
    """A slice from the side. y1: its lower edge."""
    q = h / 24; c.put(rect(x0, y1 - 17 * q, x1, y1, 1), SPONGE, 2.4); c.flat(rect(x0, y1 - 10 * q, x1, y1 - 6.6 * q, 0), '8c3c90'); c.flat(rect(x0, y1 - 10 * q, x1, y1 - 9 * q, 0), 'c070c0'); n = 5; w = (x1 - x0) / n
    c.put(rect(x0 - 1, y1 - 24 * q, x1 + 1, y1 - 16 * q, 2), FROST_, 1.8); [c.put(ell(x0 + w * (i + .5), y1 - 16 * q + (1.6, 0, 2.6, .6, 1.6)[i], w * .46, (3, 2, 3.6, 2, 3)[i]), FROST_, .8) for i in range(n)]
    if berry_: berry(c, x1 - 6, y1 - 27 * q)


def knife(c):
    """A cake knife: broad, and its point is up."""
    c.put(rect(-2.8, 8, 2.8, 25, 2), JAM, 1.6); c.put(rect(-4.4, 5, 4.4, 9, 1), BRASS, 1.4); c.put(blob((-5.6, 6), (5.6, 6), (7, -8), (4, -20), (0, -26), (-4, -20), (-7, -8)), STEEL, 2.4)


@icon('cakebridge_knife')
def f(c):
    c.bg(B_MINT, 18, 16, 42, 1.1, seed=1501)
    with at(24, 24, 34, 1.04): knife(c); c.put(blob((-6, -9), (7, -12), (4, -21), (0, -26.4), (-5, -19)), FROST_, 2.4); c.put(ell(-4.6, -6, 2.6, 4.4), FROST_, 1.4); c.put(ell(5, -9, 2.2, 3.4), FROST_, 1.2)


@icon('cakebridge_knife', 1)
def f(c):
    c.bg(B_MINT, 14, 28, 42, 1.1, rays=9, seed=1502); slice_(c, 20, 43, 38, 26); [c.flat(line(p, 2.6), 'f4fff4') for p in (((4, 20), (14, 20)), ((8, 28), (15, 28)), ((3, 36), (14, 36)))]


@icon('cakebridge_knife', 2)
def f(c):
    c.bg(B_MINT, 24, 14, 42, 1.2, seed=1503)
    with at(28, 13, 180 + 14, .92): knife(c)
    slice_(c, 5, 43, 45, 25, False); berry(c, 13, 18, 4.6)


@icon('cakebridge_slice')
def f(c): c.bg(B_ROSE, 24, 18, 42, 1.2, seed=1504); c.put(ell(24, 37.6, 21, 6), CHINA, 2); c.put(ell(24, 36.6, 15, 3.4), CHINA, .8); slice_(c, 12, 35, 37, 25)


@icon('cakebridge_icing')
def f(c):
    c.bg(B_PLUM, 32, 34, 42, 1.2, seed=1505)
    with at(17, 17, -45, 1.): c.put(blob((-10, -14), (10, -14), (8, 0), (3, 13), (-3, 13), (-8, 0)), TERRA if False else QUILT, 3.4); c.put(rect(-11.6, -18, 11.6, -13, 2), QUILT, 1.8); c.put(poly((-3.4, 12), (3.4, 12), (1.6, 20), (-1.6, 20)), STEEL, 1.4)
    c.put(blob((30, 29), (35, 31), (42, 33), (45, 39), (40, 45), (30, 45), (25, 40), (28, 34)), FROST_, 3); c.put(ell(41, 24, 2.6, 2.6), FROST_, 1.2); c.put(ell(22, 43, 2.4, 2.4), FROST_, 1.2)


@icon('cakebridge_rail')
def f(c):
    c.bg(ramp('24305c 3c4c88 6478b4 98acd8 c8d8f0 f4faff'), 24, 26, 42, 1.1, seed=1506)
    for x in (8, 24, 40): c.put(blob((x - 2.4, 17), (x + 2.4, 17), (x + 5.4, 27), (x + 2.6, 38), (x - 2.6, 38), (x - 5.4, 27)), FROST_, 2.2)
    c.put(rect(-3, 38, 51, 44, 1), FROST_, 1.8); c.put(rect(-3, 9, 51, 18, 2), FROST_, 2.6); [c.put(ell(x, y, 3.4, r), FROST_, 1) for x, y, r in ((4, 18, 4), (12, 18, 3), (19, 18, 5), (29, 18, 3.4), (36, 18, 5), (45, 18, 4))]


@icon('cakebridge_plate')
def f(c):
    c.bg(B_PLUM, 24, 20, 42, 1.1, seed=1507)
    for x, y in ((16.5, 19), (31.5, 30)): c.put(ell(x, y, 14.4, 14.4), CHINA, 2.2); c.flat(ell(x, y, 9.6, 9.6) & ~ell(x, y, 8.4, 8.4), 'a8b4dc')


@icon('cakebridge_wedding')
def f(c):
    c.bg(B_ROSE, 14, 34, 42, 1.2, rays=9, seed=1508)
    with at(25, 27, 22, .96):
        for y, w, h in ((13, 17, 10), (3, 12, 10), (-7, 7.4, 10)): c.put(rect(-w, y - h + 1, w, y + 1, 1.4), SPONGE if False else FROST_, 3); c.flat(rect(-w + .6, y - 2.6, w - .6, y - .6, 0), 'b468b4'); [c.flat(ell(-w + 3 + q * (2 * w - 6) / 3, y - h + 3.4, 1.8, 1.8), 'f8d068') for q in range(4)]
        berry(c, 0, -20, 4)
    [c.flat(line(p, 2.4), 'fff4f4') for p in (((5, 14), (10, 9)), ((3, 24), (8, 20)), ((13, 6), (18, 2)))]


PAINT = OWN                                                                     # what skills.py asks for
