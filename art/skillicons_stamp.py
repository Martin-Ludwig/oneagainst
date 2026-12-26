"""Icons of what only Inspector Stamp does."""
from skillparts import *

PAINT = {}
B_SUIT = ramp('10142c 1c2444 343c64 545c88 848cb4 bcc0d8 f0f0f8')
PAPER = ramp('6c6068 a89c94 dcd0bc f8f0dc ffffff')


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


@icon('stamp_tick')
def f(c):
    c.bg(B_SUIT, 24, 20, 36, 1., seed=81); c.put(rect(8, 7, 40, 41, 2), PAPER, 3); c.flat(rect(12, 11, 36, 37) & ~rect(14.4, 13.4, 33.6, 34.6), '4c4458', .3); c.fire(line([(14, 23), (22, 32), (42, 5)], [5, 7, 4], False), E_RED, .9, halo='ff4d4d', hr=3, hk=.5)


@icon('stamp_umbrella')
def f(c):
    c.bg(B_SUIT, 24, 16, 36, 1., seed=82); c.put(line([(24, 14), (24, 38), (27, 43), (32, 41), (33, 37)], 2.8), WOOD, 1.6); c.put(blob((2, 26), (6, 13), (16, 6), (24, 4), (33, 6), (42, 13), (46, 26), (38, 23), (31, 26), (24, 22.6), (17, 26), (10, 23)), ramp('10121c 20242f 3c4254 646e88 a0acc4'), 8)
    for x in (15, 33): c.flat(line([(24, 5), (24 + (x - 24) * .8, 13), (x, 24)], 1), '10121c', .3)
    c.twinkle(12, 13, 4, 'ffffff')


@icon('stamp_approved')
def f(c):
    c.bg(ramp('200c18 401420 702430 b04444 e88868 ffd0a0 fff8e0'), 24, 28, 38, 1.1, rays=13, seed=83); c.put(poly((4, -2), (44, -2), (42, 21), (6, 21)), WOOD, 6); c.put(rect(2, 20, 46, 27, 1), RED, 2.4); c.put(rect(6, 3, 42, 6), GOLD, 1.2)
    m = ell(24, 40, 22, 6.6); c.fire(m & ~ell(24, 40, 18, 4.6), E_RED, .8); c.fire(line([(16, 40), (22, 43), (33, 37)], [2, 3, 2], False), E_RED, .8)
