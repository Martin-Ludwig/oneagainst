"""Icons of the Kitchen set, and of The Old Oven."""
from skillparts import *

PAINT = {}
B_OVEN = ramp('1c1420 34202c 58303c 8c4c40 c47c48 f0b060 ffdc98 fff6d8')
CRUST = ramp('4c2010 8c4c1c c88434 f0b458 ffe09c fffce0')
STEW = ramp('74381c b86024 f09c3c ffd070 fff4bc')
CAST = ramp('181c2c 2c3448 4c566c 747e94 a4aebc e4eaf0')
MINT = ramp('0c3c44 1c6c70 40a49c 88d8c4 d8fcec')
VAPOR = ramp('8c98b8 b8c8dc e0ecf8 ffffff ffffff')


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


def wisp(c, x, y, h, a=1, w=2.8): c.flat(line([(x, y), (x + 3 * a, y - h * .35), (x - 2 * a, y - h * .7), (x + a, y - h)], [w, w * .8, 1]), 'fff8ec', .5)


def loaf(c, w=15, h=9):
    """A loaf of bread around the origin."""
    m = blob((-w, 1), (-w * .8, -h * .8), (0, -h * 1.05), (w * .8, -h * .8), (w, 1), (w * .8, h * .8), (-w * .8, h * .8)); c.put(m, CRUST, 6, gloss=.2)
    for x in (-.5, 0, .5): c.put(line([(x * w - 2.4, -h * .78), (x * w + 2.4, -h * .05)], 2.4) & m, CREAM, 1, out=None)


@icon('kitchen_ladle')
def f(c):
    c.bg(B_OVEN, 34, 12, 36, 1., seed=231); c.fire(arc(20, 30, 21, -100, 10, 4), E_WHITE, 1., halo='ffe8b0', hr=4, hk=.6)
    with at(27, 20, 40):
        c.put(line([(0, 2), (0, 29)], 3.2), STEEL, 1.6); c.put(arc(0, 30, 3.4, -10, 190, 2), STEEL, 1.2)
        c.put(ell(0, -4, 11, 10), STEEL, 5, gloss=.3); c.put(ell(0, -6, 8.4, 6.4), STEW, 2); c.put(ell(-2.6, -7, 1.8), GREEN, .8); c.put(ell(3, -5, 1.6), CREAM, .8)


@icon('kitchen_helping')
def f(c):
    c.bg(B_WARM, 24, 14, 36, 1., seed=232); [wisp(c, x, 17, 14, a) for x, a in ((16, 1), (24, -1), (32, 1))]
    c.put(blob((4, 34), (10, 44), (24, 46), (38, 44), (44, 34)) | rect(5, 31, 43, 36, 1), MINT, 5, gloss=.2)
    c.put(ell(24, 31, 20, 6), MINT, 2); c.put(ell(24, 29.4, 16.6, 4.6), STEW, 1.6); c.put(puff((17, 25, 5), (24, 21.6, 6), (31, 25, 5)), CREAM, 4)
    with at(24, 40): c.put(heart(3.8), CREAM, 1.4)


@icon('kitchen_iron')
def f(c):
    c.bg(B_OVEN, 18, 30, 38, 1.2, rays=9, seed=233)
    with at(20, 27, -38):
        c.put(line([(0, 12), (0, 31)], 5.4), CAST, 2); c.put(ell(0, 0, 14.4), CAST, 5, gloss=.2); c.put(ell(0, 0, 10.6), ramp('10141e 202838 38425a 566078'), 2); c.flat(ell(0, 28, 1.3), '10141e', .3)
    rays(c, 12, 34, 15, 22, 7, 3.4, 'fff0a8', 25)
    c.flat(line([(3, 26), (8, 31), (5, 35), (11, 42)], [2.4, 1.8, 1], False), 'fff6d8', .3)


@icon('kitchen_lid')
def f(c):
    c.bg(B_COOL, 24, 20, 38, 1.1, rays=8, seed=234); m = ell(24, 26, 19, 18.4); c.halo(m, 'c4f0ff', 5, .6); c.put(m, STEEL, 7, gloss=.35)
    c.put(ell(24, 26, 13.6, 13), STEEL, 2, v=-.06); c.put(ell(24, 26, 5), WOOD, 3, gloss=.3)
    with at(35, 12): c.twinkle(0, 0, 5)


@icon('kitchen_leftovers')
def f(c):
    c.bg(B_WARM, 24, 20, 38, 1., seed=235); c.put(rect(6, 19, 42, 43, 4), MINT, 5, gloss=.2); c.put(rect(4, 14, 44, 21, 2.4), CREAM, 2.4)
    c.put(rect(17, 27, 31, 38, 1), CREAM, 1.4)
    with at(24, 32): c.put(heart(3.4), RED, 1.2)
    [wisp(c, x, 12, 11, a, 2.4) for x, a in ((15, 1), (32, -1))]


@icon('oven_crust')
def f(c):
    c.bg(B_OVEN, 26, 20, 38, 1.1, rays=9, seed=236)
    with at(23, 26, -18, 1.18): loaf(c)
    for x, y, r in ((41, 11, 1.8), (43, 18, 1.4), (6, 41, 1.8), (36, 6, 1.4)): c.put(ell(x, y, r), CRUST, .8)


@icon('oven_steam')
def f(c):
    c.bg(B_FIRE, 24, 38, 38, 1.1, seed=237); c.put(rect(17, 27, 31, 48), CAST, 4); c.put(rect(13, 24, 35, 31, 1.4), CAST, 2)
    m = puff((24, 17, 9), (14, 13, 8), (34, 13, 8), (24, 7, 8)); c.halo(m, 'fff0c8', 5, .7); c.put(m, VAPOR, 7)
    for x, a in ((8, -1), (40, 1)): c.flat(line([(x, 27), (x + 4 * a, 22), (x + 2 * a, 16)], [3, 2.4, 1]), 'ffffff', .4)


@icon('oven_loaf')
def f(c):
    c.bg(B_FIRE, 16, 30, 38, 1.1, seed=238); c.fire(blob((46, 2), (30, 8), (12, 18), (8, 36), (22, 42), (34, 28)), E_FIRE, 3, halo='ff9c2a', hr=5, hk=.7)
    with at(18, 30, -38): loaf(c, 14, 9.4)
    rays(c, 18, 30, 17, 21, 7, 2.6, 'fff0a8', 10)
