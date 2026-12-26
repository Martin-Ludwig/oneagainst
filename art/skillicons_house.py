"""Icons of the House set, and of Number 44."""
from skillparts import *

PAINT = {}
B_HALL = ramp('18283c 24485c 3c7478 68a498 a4d4bc dcf4dc fcfff0')
B_NIGHT = ramp('14122c 24204c 40386c 6c5c94 a48cbc d8c4dc fff0ec')
B_PORCH = ramp('201430 3c2450 684470 a07090 d8a4a4 f4d4b8 fff4dc')
BRASS_ = ramp('4c2814 80501c b8842c e4b84c fce08c fffbdc')
MINT = ramp('0c3c44 1c6c70 40a49c 88d8c4 d8fcec')
VIOLET = ramp('241038 442464 74448c a878b8 d8b0dc fce8fc')
TILE = ramp('1c1430 382858 5c4484 8c70b0 c4a8d8 f0e0f8')
PLASTER = ramp('6c5470 a88c94 dcc0a8 fce8c4 fffaec')
TEA = ramp('4c2814 743f1c a0602c c88844 f4d49c')
WOOL = ramp('40406c 68689c 9c9ccc ccccec f8f8ff')
STRIPE = ramp('8c5c1c c89438 f0c45c fce894 fffce0')


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


def bell(c, k=1., glow=False):
    """A door bell of brass, hung up at the origin."""
    with at(0, 0, 0, k):
        c.put(ell(0, 0, 3.4), BRASS_, 1.4); m = blob((-4, 3), (4, 3), (8, 10), (9, 18), (13, 23), (-13, 23), (-9, 18), (-8, 10))
        if glow: c.halo(m, 'ffe080', 6, .8)
        c.put(ell(0, 25, 3.6), BRASS_, 2); c.put(m, BRASS_, 6, gloss=.5); c.flat(rect(-11, 20, 11, 21.4), '80501c', .3)


def sound(c, x, y, n, dirs=(0,)):
    """Arcs of a sound that leave x, y to the sides."""
    for d in dirs:
        for i in range(n): c.flat(arc(x, y, 14 + 5 * i, d - 26, d + 26, 2.2), ('fff8dc', 'fce08c', 'e4b84c')[i], .3)


@icon('house_bell')
def f(c):
    c.bg(B_HALL, 20, 22, 38, 1., seed=401)
    with at(21, 9, 12): bell(c, 1.15)
    sound(c, 20, 26, 1, (0,))


@icon('house_bell', 1)
def f(c):
    c.bg(B_HALL, 28, 22, 38, 1.1, seed=402)
    with at(27, 9, -14): bell(c, 1.15)
    sound(c, 28, 26, 2, (180,))


@icon('house_bell', 2)
def f(c):
    c.bg(B_HALL, 24, 24, 38, 1.2, rays=10, seed=403)
    with at(24, 7, 0): bell(c, 1.2, True)
    sound(c, 24, 25, 2, (0, 180))
    for x in (9, 39): c.twinkle(x, 8, 3)


@icon('house_teapot')
def f(c):
    c.bg(B_PORCH, 22, 18, 38, 1.1, seed=404)
    with at(20, 20, 16):
        c.put(arc(-12, 0, 7, 90, 290, 3), MINT, 1.4); c.put(poly((9, 3), (20, -7), (23, -5), (13, 9)), MINT, 2); c.put(ell(0, 0, 13, 11), MINT, 6, gloss=.5); c.put(ell(0, -10, 6, 2.2), MINT, 1.4); c.put(ell(0, -13.4, 2.4), BRASS_, 1.4)
    c.put(line([(39, 20), (41, 28), (40.6, 36)], 2.6), TEA, 1, out=None); c.put(blob((29, 34), (46, 34), (44, 43), (31, 43)), CREAM, 3); c.put(ell(37.6, 34.6, 7.6, 2), TEA, 1, out=None)
    for x in (30, 35): c.flat(line([(x, 30), (x - 2, 26), (x + 1, 22)], 1.6), 'fff4dc', .3)


def door(c, w=22, h=34):
    """A violet front door, its lower edge at the origin."""
    c.put(rect(-w / 2 - 3, -h - 3, w / 2 + 3, 1, 1), PLASTER, 2); c.put(rect(-w / 2, -h, w / 2, 0, .5), VIOLET, 3)
    for y in (-h + 4, -h / 2 + 2):
        for x in (-w / 2 + 3, 1.6): c.put(rect(x, y, x + w / 2 - 4.6, y + h / 2 - 7), VIOLET, 1.4, v=-.12, out=None)
    c.put(ell(w / 2 - 3, -h / 2, 2), BRASS_, 1.2)


@icon('house_slam')
def f(c):
    c.bg(B_NIGHT, 24, 24, 38, 1.3, rays=12, seed=405); c.fire(star(24, 25, 25, 16, 11, -80), E_WHITE, 3, halo='f0c8ff', hr=4, hk=.6)
    with at(24, 43, -5): door(c, 21, 33)
    for p in ([(8, 8), (5, 14), (9, 18)], [(41, 6), (44, 13), (40, 17)], [(42, 33), (45, 38), (42, 43)]): c.flat(line(p, 1.8, False), '241038', .3)
    for x, y, r in ((7, 41, 4), (13, 44, 3), (40, 44, 3.4)): c.put(ell(x, y, r), CLOUD, 1.6)


@icon('house_key')
def f(c):
    c.bg(B_HALL, 20, 18, 38, 1.1, seed=406)
    with at(18, 17, -45, 1.1):
        c.put(ring(0, 0, 9, 4.6), BRASS_, 2, gloss=.4); c.put(rect(-2.2, 8, 2.2, 32, 1), BRASS_, 1.8); c.put(rect(1.4, 22, 9, 25.6), BRASS_, 1.2); c.put(rect(1.4, 28, 7.4, 31.6), BRASS_, 1.2)
    c.flat(line([(38, 26), (33, 20), (37, 15), (32, 8)], 1.8, False), 'fffff0', .3); c.flat(line([(37, 15), (43, 12)], 1.5, False), 'fffff0', .3)
    c.twinkle(41, 36, 4)


@icon('house_stand')
def f(c):
    c.bg(B_PORCH, 24, 16, 38, 1.1, seed=407)
    for x, a, m in ((17, -14, STRIPE), (31, 12, WOOL)):
        with at(x, 34, a): c.put(rect(-1, -30, 1, 0), WOOD, .8); c.put(arc(2.6, -29, 3, 180, 350, 2), WOOD, .8); c.put(blob((-3.6, 0), (-3, -16), (0, -22), (3, -16), (3.6, 0)), m, 2)
    with at(24, 20):
        c.put(rect(-1, -4, 1, 18), WOOD, .8); m = arcpts(0, 0, 19, 180, 360, 15); c.put(poly(*m, (12.6, -2.4), (6.4, 0), (0, -2.4), (-6.4, 0), (-12.6, -2.4)), MINT, 5, gloss=.3)
        for x in (-6.4, 6.4): c.flat(line([(0, -14.6), (x * .8, -8), (x, -1)], 1), '1c6c70', .3)
    c.put(blob((13, 30), (35, 30), (33, 45), (15, 45)), VIOLET, 5); c.put(ell(24, 30.4, 11, 2.4), VIOLET, 1, v=-.2)
    for y in (35, 41): c.flat(rect(15, y, 33, y + 1.4), 'd8b0dc', .3)


@icon('house_nightcap')
def f(c):
    c.bg(B_NIGHT, 30, 16, 38, 1.1, seed=408); c.put(ell(12, 12, 7) & ~ell(15.4, 10, 6), CREAM, 2, out=None)
    c.put(blob((9, 36), (14, 22), (24, 11), (36, 12), (43, 22), (43, 32), (39, 31), (36, 23), (38, 36)), WOOL, 5)
    for a, b in (((12.6, 27), (37.4, 30)), ((19, 17), (36, 22))): c.put(line([a, ((a[0] + b[0]) / 2, a[1] - 1), b], 4.4) & blob((9, 36), (14, 22), (24, 11), (36, 12), (43, 22), (43, 32), (39, 31), (36, 23), (38, 36)), STRIPE, 1.4, out=None)
    c.put(rect(6, 34, 41, 42, 4), CLOUD, 3); c.put(ell(41, 34, 4.4), CLOUD, 2)
    for x, y, k in ((29, 6, 1.), (38, 3, .7)): c.flat(line([(x - 3 * k, y - 3 * k), (x + 3 * k, y - 3 * k), (x - 3 * k, y + 3 * k), (x + 3 * k, y + 3 * k)], 1.6, False), 'fff4dc', .3)


@icon('house_door')
def f(c):
    """The door flies open, and the runner of the hall shoots out of it."""
    c.bg(B_HALL, 34, 22, 38, 1.1, seed=409)
    c.put(rect(24, 4, 45, 42, 1), PLASTER, 2); c.put(rect(27, 7, 42, 42), ramp('d88428 f0a03c f8b850 ffd070'), 1, out=None); c.put(poly((42, 7), (47, 3), (47, 46), (42, 42)), VIOLET, 2)
    way = blob((40, 40), (30, 33), (18, 31), (8, 36), (3, 40), (5, 45), (14, 40), (26, 41), (36, 46)); c.put(way, MINT, 2)
    for x in (12, 20, 28): c.flat(rect(x, 28, x + 3.4, 48) & way, 'f0c45c', .3)
    c.fire(blob((2, 34), (8, 26), (18, 24), (12, 30)), E_WHITE, 2, halo='fff0c8', hr=3, hk=.5)


@icon('house_tile')
def f(c):
    """One of the tiles of the roof comes down."""
    c.bg(B_NIGHT, 28, 26, 38, 1.2, seed=410); c.fire(blob((2, 4), (16, 6), (32, 18), (26, 26), (12, 18)), E_VIOLET if 'E_VIOLET' in globals() else E_WHITE, 3, halo='e8a2ee', hr=5, hk=.7)
    with at(29, 29, 32, 1.1):
        c.put(blob((-11, -13), (11, -13), (11, 4), (6, 12), (0, 14), (-6, 12), (-11, 4)), TILE, 5, gloss=.3); c.put(ell(0, -9, 2), BRASS_, 1); c.flat(line([(-7, -4), (0, -1), (7, -4)], 1.4), '1c1430', .3); c.flat(line([(-6, 3), (0, 6), (6, 3)], 1.4), '1c1430', .3)
    for x, y in ((8, 24), (17, 33), (22, 6)): c.flat(line([(x, y), (x + 5, y + 4)], 1.8, False), 'fff4f0', .3)
