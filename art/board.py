"""The last board of the wall that once stood between the two cabins. It is Riva's, and it comes back in later acts, so it is always painted here: the same grain, the same worn edges, the same knothole with a cork in it."""
import numpy as np
from guffaw import R, hexc
from raster import rot, slab

MATS = {'board': (R('4c2c24', '7c4c34', 'ac7448', 'd09c64', 'ecc890'), .1, .05), 'hole': (R('1c1018', '301c20', '4c2c28'), 0, 0), 'cork': (R('8c5838', 'b88050', 'dcac74', 'f4d09c', 'fce4bc'), .02, .02), 'wrap': (R('8c6040', 'b88858', 'd8ac78', 'f0cc9c', 'fce4bc'), .1, .08)}
HIGH, WIDE, KNOT = 72., 11., 51.                                                 # its height, half of its width, and how high the knothole sits


def board(c, o=(0, 0, 0), T=None, cork=True, wrap=False):
    """Stands on o. T turns it. wrap: the paper of the parcel still lies around its foot. Needs MATS."""
    T = np.eye(3) if T is None else T; o = np.array(o, float); g = lambda x, y, z=0.: o + T @ np.array([x, y, z], float); dark, light = hexc('7c4c34'), hexc('ecc890')
    c.hull(g(0, HIGH / 2), slab(WIDE, HIGH / 2, 2, .5), 'board', R=T)
    for j, x in enumerate((-8.6, -6, -3.4, -.8, 1.8, 4.4, 7, 9.2)):                                                            # the grain runs around the knot like water around a stone
        for y in np.arange(1.5 + j % 3, HIGH - 1 - j % 2, .7):
            d = x - .6; push = np.sign(d or 1) * 5.2 * np.exp(-((y - KNOT) / 7.5) ** 2) * np.exp(-(d / 7) ** 2); u = x + push + .5 * np.sin(y * .13 + j)
            if abs(u) < WIDE - .8 and (int(y * .9 + j * 5) % 11 or abs(y - KNOT) < 9): c.mark(g(u, y, 2.1), dark, 3)
    for x, y in ((-7, 5), (7, 5), (-7, 67), (7, 67)): c.mark(g(x, y, 2.2), hexc('4c2c24'), 4); c.mark(g(x + .8, y, 2.2), hexc('4c2c24'), 4); c.mark(g(x, y + .8, 2.2), light, 4)          # where the nails were
    for y in np.arange(20, 34, .7): c.mark(g(-WIDE + .7, y, 2.2), light, 4); y > 25 and c.mark(g(-WIDE + 1.5, y, 2.2), light, 4)                                                        # an edge worn by somebody's shoulder
    c.hull(g(.6, KNOT, 1.8), [((np.cos(a), np.sin(a), 0), 6.4) for a in np.arange(18) * .349] + [((0, 0, 1), .5), ((0, 0, -1), 1)], 'hole', R=T)
    if cork:
        c.hull(g(.6, KNOT, 4.2), [((np.cos(a), np.sin(a), 0), 4.2) for a in np.arange(18) * .349] + [((0, 0, 1), 3.6), ((0, 0, -1), 3)], 'cork', R=T)
        for x, y in ((-1.6, 1.4), (1.4, 2), (.4, -.6), (-2, -1.4), (2.2, -1.2), (-.2, -2.4)): c.mark(g(.6 + x, KNOT + y, 8), hexc('9c6440'), 4)
    if wrap:
        for x, y, z, w, h, a in ((-9, 3, 4, 7, 3.4, 14), (6, 3.4, 5, 9, 3.8, -8), (-1, 2, 8, 12, 2.4, 3)): c.hull(g(x, y, z), slab(w, h, 1.6, 1.4), 'wrap', R=T @ rot('z', a) @ rot('y', a * 2))
        for x, h, a in ((-11, 13, 12), (-5, 9, -8), (2, 11, 6), (9, 14, -14)): p = [g(x - 4, 3, 5), g(x + 4, 3, 5), g(x + 3 + a * .2, h, 4), g(x - 3 + a * .2, h - 3, 6)]; c.poly(p, 'wrap', normal=T @ np.array([a * .04, .2, 1]))
        c.tube([g(-19, 1, 8), g(-13, 3, 10), g(-6, .8, 12), g(2, 1.6, 12), g(9, .8, 12), g(16, 2, 9), g(20, .8, 10)], [.7], 'cream')
