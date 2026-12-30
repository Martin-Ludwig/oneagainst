"""Presents that fly in from the right. Nobody has written a price on them."""
from nest import *

W, H, OX, OY = SIZE = (44, 44, 22, 4)
KINDS = (('teal', 'goldn', (9, 7, 8)), ('plum', 'papern', (7, 9, 7)), ('mint', 'goldn', (11, 6, 7)))
MATS = NEST
REST = BASE | dict(kind=0, spin=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-20); a, b, (x, y, z) = KINDS[int(p['kind'])]; D = T @ rot('z', p['spin']); k = lambda u, v, w=0.: g(0, 16) + D @ np.array([u, v, w], float); a = a if a in MATS else 'gem'
    c.hull(k(0, 0), slab(x, y, z, 1), a, R=D); c.hull(k(0, 0), slab(1.6, y + .7, z + .7, .3), b, R=D); c.hull(k(0, 0), slab(x + .7, 1.4, z + .7, .3), b, R=D); [c.blob(k(4 * s, y + 3, 0), (4, 2.6, 2.4), b, R=D @ rot('z', 24 * s)) for s in (-1, 1)]; c.blob(k(0, y + 1.6, 0), 2, b); return f.finish(MATS, k(0, 0), k(0, 0), k(0, 0))


def frames(): return dict(idle=[REST | dict(kind=i) for i in range(3)], flies=[REST | dict(kind=0, spin=90 * i) for i in range(4)], flies_2=[REST | dict(kind=1, spin=90 * i) for i in range(4)], flies_3=[REST | dict(kind=2, spin=90 * i) for i in range(4)])
