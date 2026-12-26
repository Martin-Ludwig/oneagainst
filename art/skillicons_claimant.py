"""Icons of what only the foe of the last finale of the first saga does: his drawers."""
from skillparts import *

PAINT = {}
B_CASE = ramp('1c1218 30201c 503624 7c5630 b08044 dcac64 ffe0a0')
PAPER = ramp('6c6068 a89c94 dcd0bc f8f0dc ffffff')


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


def drawer(c):
    """An open one in front, whatever flies out of it is painted before."""
    c.put(poly((4, 31), (44, 31), (47, 36), (1, 36)), ramp('0c0810 1c1218 30201c'), 1); c.put(rect(1, 35, 47, 49, 1.4), WOOD, 3); c.put(rect(17, 40, 31, 43.4, 1.4), GOLD, 1.4)


@icon('claimant_small')
def f(c):
    c.bg(B_CASE, 24, 20, 36, .9, seed=131)
    with at(23, 24, -9):
        c.put(rect(-14, -19, 14, 19, 1), PAPER, 2); [c.flat(rect(-10, y, 10, y + 1.4), 'a8a0a8', .3) for y in (-8, -3, 2)]; c.flat(rect(-10, -15, 3, -12.6), '4c4458', .3); c.fire(line([(-9, 12), (-4, 8), (0, 13), (5, 8), (10, 11)], 1.8), E_RED, .8)


@icon('claimant_august')
def f(c):
    c.bg(ramp('381810 6c2c18 b05424 e88c38 ffc060 ffe8a0 ffffff'), 24, 16, 40, 1.2, rays=13, seed=132)
    c.fire(ell(24, 17, 11), E_FIRE, 1.4, halo='ffd060', hr=7, hk=.9); drawer(c)


@icon('claimant_echo')
def f(c):
    c.bg(ramp('101828 1c2c48 304c74 5480a8 90b8d8 d0ecff ffffff'), 24, 20, 38, 1., seed=133)
    for r, w in ((18, 1.6), (13, 2.2), (8, 3)): c.fire(arc(24, 24, r, 200, 340, w), E_WHITE, 1., halo='a8c8f0', hr=3, hk=.5)
    c.fire(ell(24, 23, 3.6), E_WHITE, 1.); drawer(c)


@icon('claimant_laugh')
def f(c):
    c.bg(ramp('301028 581c44 902c64 cc508c ff90b8 ffd0e0 ffffff'), 24, 18, 38, 1.1, rays=11, seed=134)
    c.put(ell(24, 17, 14, 13), GOLD, 5); c.put(blob((14, 18), (34, 18), (31, 26), (24, 28), (17, 26)), RED, 1.4); c.put(rect(17, 18, 31, 20.6, .6), PAPER, .8)
    for x in (18, 30): c.flat(arc(x, 13, 3, 190, 350, 1.8), '3f1f1c', .3)
    drawer(c)
