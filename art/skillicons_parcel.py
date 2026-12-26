"""Icons of the Parcel set."""
from skillparts import *

PAINT = {}
B_PACK = ramp('1c1218 34201f 54342a 7c5038 a8744a d09c64 f0cc94 fff4d0')
CARD = ramp('3c2420 6c4430 9c6c44 c89a5c e4c088 f8e4b8')
PAPER = ramp('6c6068 a89c94 dcd0bc f8f0dc ffffff')
TAPE = ramp('7c6040 b49468 dcc094 f4e4c0 ffffff')


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


def parcel(c, w=15, h=11, d=9, string=RED):
    """A box around the origin that shows its lid and its front."""
    c.put(poly((-w, -h * .4), (-w + d, -h * .4 - d * .8), (w + d * .5, -h * .4 - d * .8), (w, -h * .4)), CARD, 2, v=.18)
    c.put(rect(-w, -h * .4, w, h + 3), CARD, 3)
    c.put(rect(-2, -h * .4, 2, h + 3) | rect(-w, 3, w, 6), string, 1)


@icon('parcel_opener')
def f(c):
    c.bg(B_PACK, 30, 18, 36, .9, seed=101); c.put(poly((-2, 30), (30, 24), (50, 34), (50, 50), (-2, 50)), CARD, 3)
    c.put(poly((2, 31), (27, 26), (46, 35), (22, 44)), PAPER, 2)
    with at(27, 20, 38): dagger(c, 27, 6.4, hilt=GOLD, grip=WOOD, glow='fff0c0')


@icon('parcel_opener', 1)
def f(c):
    c.bg(B_PACK, 16, 20, 36, .9, seed=102); c.put(rect(-2, 20, 50, 50), PAPER, 3)
    cut(c, (48, 24), (15, 26), 4, bend=2, halo='ffffff'); c.flat(line([(15, 26), (-2, 28)], 1), 'a89c94', .3)
    with at(37, 15, -112): dagger(c, 24, 6.4, hilt=GOLD, grip=WOOD, glow='fff0c0')


@icon('parcel_opener', 2)
def f(c):
    c.bg(B_PACK, 24, 24, 38, 1.15, rays=11, seed=103)
    for a, x, y in ((-24, 9, 26), (28, 39, 24)):
        with at(x, y, a): c.put(poly((-8, -18), (6, -20), (9, -9), (5, -2), (9, 8), (4, 20), (-9, 18)), PAPER, 3)
    c.fire(poly((25, 1), (31, 15), (28, 24), (32, 33), (23, 47), (20, 33), (17, 23), (21, 13)), E_FIRE, 1.2, halo='ffd070', hr=5, hk=.8)


@icon('parcel_care')
def f(c):
    c.bg(ramp('14201c 20382c 345c40 58885c 90bc80 d0ecb0 fcffe8'), 24, 12, 36, 1.05, seed=104)
    c.halo(ell(24, 12, 9), 'ffe6f2', 6, .8)
    with at(24, 13): c.put(heart(11), RED, 5, gloss=.4)
    with at(23, 32, 0, 1.2): parcel(c, string=GREEN)


@icon('parcel_wrap')
def f(c):
    c.bg(ramp('101c30 1c3450 305878 5488a8 90c0d4 d0f0f4 ffffff'), 18, 14, 38, 1., seed=105)
    for y in range(4):
        for x in range(4):
            px, py = 7 + x * 12 + (y % 2) * 4 - 3, 7 + y * 11.6
            c.put(ell(px, py, 5.6), BLUE, 4, k=.85); c.flat(ell(px - 1.8, py - 2, 1.5), 'ffffff', .3)
    c.put(blob((19, 50), (17, 36), (23, 26), (32, 23), (35, 28), (31, 34), (44, 38), (47, 50)), SKIN, 5); c.twinkle(35, 17, 6, 'ffffff')


@icon('parcel_heavy')
def f(c):
    c.bg(B_PACK, 24, 40, 40, 1.15, rays=9, seed=106)
    with at(24, 20, -9, 1.35): parcel(c)
    for x in (4, 12, 36, 44): c.flat(line([(x, 0), (x, 10)], [.6, 2]), 'fff4d0', .4)
    for x, y, r in ((7, 42, 5), (15, 45, 5), (33, 45, 5), (42, 42, 5)): c.put(ell(x, y, r, r * .8), SMOKE, 3)
    crack(c, [(14, 47), (24, 42), (34, 47)], 2)
