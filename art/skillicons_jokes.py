"""Icons of the Jokes set, and of the Old Laugh."""
from skillparts import *
from skillicons_fair import B_LAWN, B_TENT, CORN, MINT, MUSTARD, NAVY

PAINT = {}
B_ALLEY = ramp('1c1430 342450 543c7c 8064ac b094d4 dcc8f0 fcf4ff')
B_HATS = ramp('102430 1c4450 34707c 5ca4a4 98d0c4 d0f0dc fcfff0')
LILAC = ramp('3c2468 6c4ca4 a07ce0 c8b0f8 ecdcff ffffff')
BEARD = ramp('5c5478 948cb0 c8c0dc ece8f4 ffffff')
GUM = ramp('7c3048 c05c70 ec94a0 fcc8c4 fff0ec')


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


def hand(c, flip=1):
    """A glove from the side, the fingers up."""
    c.put(blob((-5 * flip, 12), (5 * flip, 12), (6 * flip, 2), (4 * flip, -12), (0, -15), (-4 * flip, -11), (-5 * flip, 0)), CREAM, 3, gloss=.2); c.put(blob((-4 * flip, 6), (-9 * flip, 0), (-9 * flip, -5), (-5 * flip, -3)), CREAM, 1.8)
    c.flat(line([(1.4 * flip, -11), (1.8 * flip, -1)], .9, False), '948cb0', .3); c.put(rect(-6, 11, 6, 17, 1.4), MINT, 1.6)


@icon('jokes_clap')
def f(c):
    c.bg(B_HATS, 24, 20, 38, 1.1, seed=311)
    with at(14, 27, 14, 1.1): hand(c)
    with at(34, 27, -14, 1.1): hand(c, -1)
    rays(c, 24, 16, 6, 13, 5, 3, 'fff4c0', 18)


@icon('jokes_beard')
def f(c):
    c.bg(B_ALLEY, 24, 16, 38, 1., seed=312)
    c.put(blob((8, 13), (40, 13), (39, 26), (33, 36), (26, 46), (20, 45), (13, 35), (8, 25)), BEARD, 6)
    for x, a in ((14, 4), (20, 2), (26, 0), (32, -3), (37, -5)): c.flat(line([(x, 19), (x + a * .6, 28), (23 + (x - 23) * .4, 39)], 1.1), '948cb0', .3)
    c.put(ell(24, 11, 11, 8), CORN, 3); c.put(blob((10, 18), (18, 13), (24, 16), (30, 13), (38, 18), (31, 21), (24, 19), (17, 21)), BEARD, 2.4); c.put(ell(24, 13, 3.4), MUSTARD, 2)
    for x in (19, 29): c.flat(ell(x, 8, 1.4), '1c1430', .3)


def bubble(c, w=17, h=11):
    c.put(blob((-w, -h + 3), (-w + 4, -h), (w - 4, -h), (w, -h + 3), (w, h - 3), (w - 4, h), (-3, h), (-9, h + 8), (-9, h), (-w + 3, h), (-w, h - 3)), CREAM, 2)


@icon('jokes_pun')
def f(c):
    """What he says curdles in the air."""
    c.bg(B_ALLEY, 24, 20, 38, 1.1, seed=313)
    with at(24, 19): bubble(c)
    for x, y, r in ((10, 37, 3.6), (37, 36, 4.4), (29, 42, 2.8)): c.fire(ell(x, y, r), E_GREEN, 1.4, halo='7be35a', hr=3, hk=.5)
    for x in (15, 23, 31): c.flat(line([(x + 1.6, 12), (x, 20)], 2.6, False) | ell(x - .4, 24.4, 1.6), '35a845', .3)


@icon('jokes_honk')
def f(c):
    c.bg(B_TENT, 14, 18, 38, 1.1, rays=8, seed=314)
    with at(0, 0):
        c.put(ell(36, 34, 9.4), LILAC, 5, gloss=.6); c.put(line([(29, 30), (21, 25)], 4.4, False), BRASS, 1.8); c.put(poly((23, 28), (20, 22), (5, 10), (9, 33)), BRASS, 4, gloss=.4); c.put(ell(7.4, 21.4, 3.6, 12, -8), GOLD, 2)
    for a, r in ((-52, 0), (-26, 0), (0, 0)): u, v = np.cos(np.radians(180 + a + 26)), np.sin(np.radians(180 + a + 26)); c.flat(line([(18 + 20 * u + 8, 14 + 10 * v), (18 + 20 * u + 2, 14 + 18 * v)], 1.8, False), 'fff8dc', .3)
    for x, y in ((30, 10), (38, 14), (22, 7)): c.flat(line([(x, y), (x + 3, y - 5)], 2, False), 'fff8dc', .3)


@icon('jokes_cushion')
def f(c):
    c.bg(B_HATS, 24, 28, 38, 1.1, seed=315)
    c.put(ell(22, 29, 17, 13), GUM, 7, gloss=.4); c.put(poly((36, 24), (44, 18), (46, 26), (38, 31)), GUM, 2); c.flat(arc(22, 29, 12, 150, 250, 1.6, 8.6), 'fff0ec', .3)
    for x, y, r in ((40, 11, 3.6), (33, 8, 2.8), (44, 5, 2.4)): c.put(ell(x, y, r), CLOUD, 1.6)


def grin(c, k=1.):
    """The old laugh: round, with a wide mouth."""
    with at(0, 0, 0, k):
        c.put(ell(0, 0, 15, 14), LILAC, 6, gloss=.3)
        for s in (-1, 1): c.flat(arc(6 * s, -3, 3.4, 190, 350, 1.8), '1c1430', .3)
        c.put(poly((-10, 2), (10, 2), (6, 9), (0, 11), (-6, 9)), DARKM, 1.4); c.flat(rect(-8.4, 2.6, 8.4, 5), 'ffffff', .3)


@icon('laugh_ha')
def f(c):
    c.bg(B_ALLEY, 24, 22, 38, 1., seed=316)
    with at(24, 26): grin(c)
    for x, y in ((8, 11), (24, 6), (40, 11)): c.flat(line([(x, y), (24 + (x - 24) * .8, y + 5)], 2.2, False), 'fff4d0', .3)


@icon('laugh_old')
def f(c):
    c.bg(B_ALLEY, 24, 22, 38, 1.2, rays=10, seed=317); c.fire(blob((4, 22), (14, 8), (34, 8), (44, 22), (40, 38), (24, 46), (8, 38)), E_VIOLET, 3, halo='e8a2ee', hr=5, hk=.7)
    with at(24, 25, -10): grin(c, 1.06)
    with at(39, 10): c.twinkle(0, 0, 5)
