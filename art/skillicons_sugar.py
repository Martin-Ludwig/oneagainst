"""Icons of the sets Avenue and Bakery. They fill the round button: what counts lies inside the circle of the picture, few large shapes on a calm ground."""
from skillparts import *

PAINT = {}
B_SKY = ramp('1c2c5c 345094 5c88c8 94bce4 cce4f8 fcffff')
B_STREET = ramp('3c2850 644474 9c74a0 d0a8bc f4dcd0 fffcec')
B_OVEN = ramp('30142c 5c2430 984434 d07c40 f4bc68 fff4c0')
B_TILE = ramp('1c2844 34486c 5c7c9c 94b4c4 d0e4e4 fcffff')
LILAC = ramp('30205c 503c8c 8064c0 b094e8 dcc8fc fcf8ff')
MINT = ramp('143c40 24686c 48a098 7cd0bc c0f4dc f8fff8')
WHITE = ramp('8c88b0 c4c0dc f0ecf4 ffffff')
DOUGH = ramp('6c4434 a87850 e0b47c f8dca8 fff4d4 ffffff')
SPONGE = ramp('5c3014 a86828 e4ac48 fcd47c fff0b4 fffce4')
CHERRY = ramp('1c0c28 3c1840 64285c 9c4c84 f4d0e8')
SOAP = ramp('3c6c8c 6cacc0 a8dce0 dcfcf8 ffffff')


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


def bits(c, pts):
    """Paper that flies about, in the colors of the garlands."""
    for i, (x, y) in enumerate(pts):
        with at(x, y, 37 * i): c.put(rect(-1.9, -1.4, 1.9, 1.4), (GOLD, MINT, LILAC, WHITE)[i % 4], 1)


def popper(c):
    """A cone of paper that points up, its mouth at the origin."""
    b = poly((-8, 0), (8, 0), (1.6, 24), (-1.6, 24)); c.put(b, LILAC, 4)
    for y in (5, 13): c.put(b & rect(-10, y, 10, y + 3.4), GOLD, 1.4)
    c.put(ell(0, 0, 8.6, 3), WHITE, 1.4); c.put(ell(0, .2, 5.6, 1.6), ramp('201440 34205c 4c3480'), 1); c.put(line([(0, 24), (0, 31)], 1.8), WHITE, 1)


@icon('avenue_popper')
def f(c):
    c.bg(B_STREET, 32, 14, 38, 1., seed=911)
    with at(26, 20, 38): popper(c)
    bits(c, ((33, 12), (39, 18), (28, 8)))


@icon('avenue_popper', 1)
def f(c):
    c.bg(B_STREET, 32, 14, 42, 1.4, rays=12, seed=912); c.halo(ell(31, 16, 8), 'fff4b0', 8, .9); c.put(star(32, 15, 12, 5, 8), GOLD, 2)
    with at(25, 23, 38): popper(c)
    bits(c, ((41, 10), (43, 21), (22, 6), (13, 13), (36, 31), (33, 4)))


@icon('avenue_words')
def f(c):
    c.bg(B_SKY, 22, 18, 38, 1.1, seed=913); c.put(blob((6, 20), (10, 9), (24, 6), (38, 9), (42, 20), (37, 31), (24, 33), (11, 31)) | poly((14, 28), (24, 30), (12, 43)), WHITE, 4)
    with at(24, 20): c.put(heart(9), PINK, 4)


@icon('avenue_toss')
def f(c):
    c.bg(B_SKY, 30, 16, 40, 1.3, rays=10, seed=914)
    with at(24, 26, 28):
        c.put(poly((-10, -3), (10, -3), (2.6, 18), (-2.6, 18)), MINT, 4); c.put(line([(-7, 9), (7, 9)], 3), LILAC, 1.6)
        for x, y, r, m in ((-9, -6, 6, LILAC), (9, -6, 6, GOLD), (0, -7, 6.4, WHITE), (-4.4, -14, 6, GOLD), (5, -14, 6, LILAC)): c.put(star(x, y, r + 1, r * .72, 6), m, 2.4); c.put(ell(x, y, 2), GOLD if m is not GOLD else WOOD, 1)
    for y, l in ((34, 12), (39, 9), (29, 8)): c.flat(line([(4, y + 3), (4 + l, y - 2)], 1.6), 'fcffff')


@icon('avenue_curtsy')
def f(c):
    c.bg(B_STREET, 24, 34, 40, 1.2, seed=915); c.halo(ell(24, 34, 14), 'fff0d8', 7, .5); c.put(line([(17, 20), (8, 23), (6, 31)], 3.6), SKIN, 1.8); c.put(line([(31, 20), (40, 23), (42, 31)], 3.6), SKIN, 1.8)
    c.put(blob((19, 19), (29, 19), (34, 28), (45, 32), (40, 40), (24, 42), (8, 40), (3, 32), (14, 28)), MINT, 5)
    for x in (13, 21, 29, 36): c.flat(line([(x + (24 - x) * .5, 26), (x, 38)], 1.3), '24686c')
    c.put(rect(18.6, 14, 29.4, 21, 2), LILAC, 2); c.put(ell(24, 9.6, 5.6), SKIN, 3); c.put(ell(24, 6, 6, 3.4), GOLD, 2)


@icon('avenue_bow')
def f(c):
    c.bg(B_SKY, 18, 30, 40, 1.2, seed=916)
    for x0, w in ((6, 8), (42, 8)): c.put(rect(x0 - w, -2, x0 + w, 50), LILAC, 5); c.flat(line([(x0, 0), (x0, 50)], 1.4), '503c8c')
    c.put(line([(27, 42), (27, 30)], 5), ramp('1c1838 302c5c 4c4888 7c78b4'), 2); c.put(blob((23, 32), (31, 32), (30, 22), (20, 14), (13, 18), (18, 25)), GOLD, 3.4); c.put(ell(12.6, 21, 5.4), SKIN, 3); c.put(line([(19, 25), (16, 33), (22, 37)], 3.4), GOLD, 1.8); c.put(rect(20, 41, 34, 45, 1.4), ramp('1c1838 302c5c 4c4888 7c78b4'), 1.8)


def pin(c):
    """A rolling pin, upright, its middle at the origin."""
    c.put(line([(0, -21), (0, 21)], 4.4), WOOD, 2); c.put(rect(-6, -13, 6, 13, 3), DOUGH, 5)


@icon('bakery_pin')
def f(c):
    c.bg(B_OVEN, 24, 40, 40, 1., seed=917)
    with at(24, 23, 42): pin(c)


@icon('bakery_pin', 1)
def f(c):
    c.bg(B_OVEN, 24, 40, 42, 1.4, rays=10, seed=918); c.put(blob((2, 39), (14, 34), (24, 38), (36, 34), (46, 39), (40, 46), (8, 46)), DOUGH, 4); c.put(star(24, 35, 11, 4.6, 8), GOLD, 2)
    with at(25, 20, 74): pin(c)


@icon('bakery_bubbles')
def f(c):
    c.bg(B_TILE, 24, 20, 40, 1.1, seed=919)
    for x, y, r in ((19, 28, 13), (35, 17, 9), (34, 36, 6), (15, 9, 5)):
        c.put(ell(x, y, r), SOAP, r * .6, k=.8); c.flat(ell(x + r * .12, y + r * .14, r * .62), 'b4ccf0', alpha=.55); c.flat(ell(x - r * .4, y - r * .45, r * .24), 'ffffff'); c.flat(arc(x, y, r * .74, 20, 80, 1.6), 'e8c0f4')


@icon('bakery_layers')
def f(c):
    c.bg(B_STREET, 24, 14, 40, 1.3, rays=12, seed=920); c.put(ell(24, 41, 18, 3.4), WHITE, 1.8)
    for i in range(7): w = 15.4 - 1.5 * i; y = 40 - 4.4 * i; c.put(rect(24 - w, y - 4.8, 24 + w, y, 1.2), (SPONGE, LILAC, WHITE, MINT, SPONGE, LILAC, WHITE)[i], 1.6)
    c.put(ell(24, 6.6, 3.6), CHERRY, 2.4)


@icon('bakery_mitt')
def f(c):
    c.bg(B_OVEN, 34, 30, 40, 1.4, seed=921); c.halo(ell(26, 24, 14), 'ffe080', 8, .5)
    with at(24, 25, -10):
        c.put(blob((-9, 9), (-10, -6), (-5, -18), (4, -19), (9, -10), (9, 9)) | line([(8, 3), (15, -3), (17, -9)], 8), MINT, 6); c.put(rect(-11, 8, 11, 16, 2), WHITE, 3)
        for x, y in ((-4, -10), (3, -10), (-4, -2), (3, -2)): c.flat(line([(x - 2, y - 2), (x + 2, y + 2)], 1.2) | line([(x + 2, y - 2), (x - 2, y + 2)], 1.2), '24686c')


@icon('bakery_floor')
def f(c):
    c.bg(B_TILE, 24, 40, 40, 1.2, seed=922)
    c.put(blob((3, 37), (16, 32), (34, 32), (46, 37), (36, 43), (12, 43)), SOAP, 3)
    with at(25, 24, -28): c.put(blob((-9, -14), (1, -14), (2, -1), (14, 3), (17, 9), (-9, 9)), LEATHER, 5); c.put(rect(-10, 8, 18, 11.4, 1.4), IRON, 1.6)
    for x, y, r in ((9, 31, 3), (41, 29, 3.6), (37, 22, 2)): c.put(ell(x, y, r), SOAP, 1.6)
    for x, y in ((5, 14), (4, 20)): c.flat(line([(x, y), (x + 9, y - 3)], 1.6), 'fcffff')
