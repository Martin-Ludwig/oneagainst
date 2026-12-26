"""Icons of the Hundred Doors set, and of Sir Shovel."""
from skillparts import *

PAINT = {}
B_WINTER = ramp('141c40 223468 385494 5a7cbc 86a8dc b4d0f0 e0f0ff')
SNOW = ramp('5468a0 8ca4d0 c4d8f0 f0f8ff ffffff')
DOOR = ramp('0c3444 145c6c 2c8c94 58bcb8 a4e8dc')
MAT = ramp('3c2018 6c4028 a06c40 cc9c64 f0cc94')


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


def heap(c, x, y, w, h, seed=1):
    c.put(blob((x - w, y), (x - w * .7, y - h * .55), (x - w * .1, y - h), (x + w * .5, y - h * .75), (x + w, y)) | rect(x - w * .9, y - 2, x + w * .9, y + 3, 2), SNOW, 5, seed=seed)


def shovel(c, L=22, blade=STEEL):
    """The blade up, the middle of the handle at the origin."""
    c.put(line([(0, -4), (0, L)], 3.6), WOOD, 1.6); c.put(rect(-6, L - 1, 6, L + 3, 1.6), WOOD, 1.6)
    c.put(blob((-9, -5), (-9, -17), (-5, -22), (5, -22), (9, -17), (9, -5)) | rect(-9, -8, 9, -4, 1.4), blade, 4, gloss=.3); c.flat(rect(-.8, -18, .8, -6), '4a5270', .3)


def carry(c, n):
    c.put(puff(*[(-7 + 7 * i, -22 - 3 * (i == 1), 6.4) for i in range(3)][:n]), SNOW, 4)


@icon('doors_shovel')
def f(c):
    c.bg(B_WINTER, 34, 12, 36, 1., seed=201); c.fire(arc(20, 30, 21, -100, 10, 4.4), E_WHITE, 1., halo='c4e0ff', hr=4, hk=.6)
    with at(23, 27, 38, .98): shovel(c, 17)


@icon('doors_soup')
def f(c):
    c.bg(B_WARM, 24, 14, 36, 1., seed=202)
    for x, a in ((16, 1), (24, -1), (32, 1)): c.flat(line([(x, 17), (x + 3 * a, 11), (x - 2 * a, 6), (x + a, 1)], [2.6, 2.2, 1]), 'fff4e0', .5)
    c.put(poly((10, 20), (38, 20), (34, 45), (14, 45)), CREAM, 5, gloss=.2); c.put(rect(11.4, 27, 36.6, 36), DOOR, 2); c.put(ell(24, 20, 15, 5), CREAM, 1.6); c.put(ell(24, 20, 12, 3.4), ramp('8c3c14 d8742c ffb050 ffe0a0'), 1.4); c.put(ell(20, 19.6, 2.4, 1.3), GREEN, 1); c.put(ell(28, 20.6, 2.4, 1.3), GOLD, 1)
    with at(24, 31.6): c.put(heart(3.6), CREAM, 1.4)


@icon('doors_load')
def f(c):
    c.bg(B_WINTER, 22, 20, 38, 1.15, rays=9, seed=203)
    with at(30, 31, -52, 1.1): shovel(c, 14)
    c.halo(ell(15, 15, 14, 13), 'ffffff', 5, .6); c.put(puff((8, 17, 8), (17, 10, 10), (25, 18, 8), (15, 22, 9)), SNOW, 6)
    for x, y, r in ((31, 7, 2.6), (37, 14, 2), (4, 31, 2.4), (11, 37, 1.8)): c.put(ell(x, y, r), SNOW, 1.4)


@icon('doors_knock')
def f(c):
    c.bg(B_DUSK, 24, 24, 38, .9, seed=204); c.put(rect(1, -2, 29, 50, 1), DOOR, 3)
    for y in (3, 27): c.put(rect(5, y, 23, y + 19, 1), DOOR, 1.6, v=-.12)
    c.put(rect(9, 22.4, 20, 25.6, 1), GOLD, 1); rays(c, 23, 20, 9, 18, 8, 3, 'fff0a8', 10)
    with at(30, 22, -24, .8): fist(c)


@icon('doors_mat')
def f(c):
    c.bg(B_WARM, 24, 12, 36, 1., seed=205); c.halo(poly((9, 16), (39, 16), (47, 40), (1, 40)), 'fff0c0', 5, .6)
    c.put(poly((9, 16), (39, 16), (46, 40), (2, 40)), MAT, 3, tex=.2)
    for x in range(4, 46, 4): c.flat(line([(x, 40), (x - .6, 45)], 1.6, False), 'cc9c64', .4)
    c.flat(poly((13, 20), (35, 20), (36, 22), (12, 22)) | poly((8, 34.4), (40, 34.4), (40.6, 36.6), (7.4, 36.6)), '6c4028', .4)
    with at(24, 28.6, 0, 1.15, sy=.72): c.put(heart(6), CREAM, 1.6)


@icon('shovel_pile')
def f(c):
    c.bg(B_WINTER, 24, 10, 38, 1.15, rays=7, seed=206); c.halo(ell(24, 34, 20, 14), 'ffffff', 5, .5); heap(c, 24, 42, 21, 31, 3)
    with at(35, 16, 24, .8): shovel(c, 14)
    for x, y, r in ((9, 13, 2.4), (15, 7, 1.8)): c.put(ell(x, y, r), SNOW, 1.4)
