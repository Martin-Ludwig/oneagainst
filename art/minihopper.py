"""The little Hopper as one sees him from far away: a grasshopper with two long feelers, a bent hind leg, and his case beside him.

He sits somewhere in the background of many acts. small() paints him into a picture of the distance, sits() puts him on a prop or a map."""
import numpy as np

LOOK = ('...b..b.....', '..b..b......', '..b.b.......', '..bb........', '.ggg....bb..', '.gdg...gyb..', '.ggg..gyyb..', '..cgggyy.b..', '..cgggggb...', '...ccgggb...', '...b.b..b...', '..b..b..bb..')
CASE = ('.kk.', 'pppp', 'pkkp', 'pppp')
PAINT = dict(b='a86c2c', g='5c9c3c', y='b4d860', c='d8c890', d='7c1c34', p='f0e0bc', k='8c6844')


def small(img, XX, YY, C, x, y, q=2., case=True):
    """His feet stand at x, y. q: how large one of his pixels is, at least 2 in a picture that is halved afterwards."""
    for rows, x0 in ((LOOK, -6),) + (((CASE, 7),) if case else ()):
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch != '.': X, Y = x + (x0 + i) * q, y + (j - len(rows)) * q; img[(XX >= X) & (XX < X + q) & (YY >= Y) & (YY < Y + q)] = C(PAINT[ch])


def sits(c, at, k=1., leaf='leaf', wood='planks', case=None, slab=None):
    """The same on a canvas: a slanting body, a head with feelers, and a knee that is higher than his back. at(x, y, z) is a place on the thing he sits on."""
    p = lambda x, y, z=0.: at(x * k, y * k, z * k); c.tube([p(-3, 4), p(1, 3.4), p(6, 2.4)], [2.6 * k, 2.8 * k, 1.4 * k], leaf); c.blob(p(-4, 8), (2.7 * k, 3 * k, 2.5 * k), leaf)
    for z in (-1.4, 1.4): c.tube([p(2, 3, z), p(7, 9, z)], [1.9 * k, 1.2 * k], leaf); c.tube([p(7, 9, z), p(6, 0, z)], [.8 * k], wood); c.tube([p(-4.6, 10.4, z * .6), p(-3.4, 15, z), p(1, 18, z * 1.6)], [.75 * k, .6 * k], wood)
    c.tube([p(-2, 3, 1.4), p(-3, 0, 1.6)], [.8 * k], wood); case and c.hull(p(12, 2, 0), slab(3 * k, 2 * k, 1.4 * k, .4), case)
