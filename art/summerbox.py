"""The crate with holes in its lid. Inside is one whole August. stamps: how many of the three still hold, None before the postmaster has come, lid: 0 shut, 1 wide open."""
import numpy as np
from clock import drum
from raster import Canvas, hexc, rot, slab
from snow import WINTER, line

INK = hexc('6c3c30')
W, H, OX, OY = 130, 110, 65, 12


def holds(c, k, x, y, T, on, drop=False):
    """One stamp: a serrated edge, a picture nobody can read, and once it has fallen a clean light spot with the marks of its glue."""
    q = lambda *v: np.array((x, y, 23.4)) + T @ np.array(v, float)
    if not on:
        c.hull(q(0, 0, -.3), slab(4.6, 5.8, .3, .1), 'cream', R=T); [c.mark(q(a * 3.6, b * 4.6, .6), INK) for a in (-1, 1) for b in (-1, 1)]; line(c, q(-2, -2, .6), q(2, 2, .6), hexc('d8b890')); return
    c.hull(q(0, 0, .2), slab(5.2, 6.4, .5, .1), 'cream', R=T); c.hull(q(0, 0, .8), slab(4.1, 5.3, .4, .1), 'red', R=T); [c.blob(q(5.2 * s, y_, .2), (.9, .9, .9), 'cream', new=False) for s in (-1, 1) for y_ in (-4.4, -1.5, 1.5, 4.4)]
    c.hull(q(0, .8, 1.4), drum(.3, 2.4, 12), 'cream', R=T @ rot('x', 90)); line(c, q(-2.4, -3.4, 1.6), q(2.4, -3.4, 1.6), hexc('ffd8b0'))
    if drop: c.tube([q(3, -6.6, 1.6), q(3.2, -9.6, 2)], [.8, 1.7], 'ice')


def box(c, stamps=3, lid=0., light=1.):
    c.hull((0, 19, 0), slab(31, 17, 22, 1), 'crate'); c.hull((0, 35.4, 0), slab(29, .8, 20, .2), 'sun' if lid else 'void')
    for y in (8, 18, 28): line(c, (-30, y, 22.4), (30, y, 22.4), -1, 60); line(c, (31.4, y, -20), (31.4, y, 20), -1, 40)
    for x in (-28, 28): c.hull((x, 19, 20.6), slab(3.4, 18, 2.8, .6), 'edge'); c.hull((x, 19, -20), slab(3.4, 18, 2.8, .6), 'edge')
    for y in (3.6, 33): c.hull((0, y, 21), slab(31.6, 2.6, 2.2, .5), 'edge'); [c.hull((x, y, 0), slab(1.2, 2.6, 22, .4), 'edge') for x in (-31.4, 31.4)]
    for x in (-28, 28):
        for y in (5, 32): c.blob((x, y, 23.8), 1.1, 'brass')
    for x in (12.5, 19.5): c.tube([(x, 9, 23), (x, 16, 23)], [.9], 'edge'); c.tube([(x - 2.4, 13.6, 23), (x, 16.6, 23), (x + 2.4, 13.6, 23)], [.9], 'edge')            # this way up
    L = rot('x', -62 * lid); hinge = np.array([0, 36.6, -21]); q = lambda *v: hinge + L @ np.array(v, float); c.hull(q(0, 2, 21), slab(33, 2, 23.6, .8), 'crate', R=L)
    for x in (-24, 24): c.hull(q(x, 4.4, 21), slab(3, 1, 23, .4), 'edge', R=L)
    for i, (x, z) in enumerate(((-13, 12), (0, 12), (13, 12), (-13, 27), (0, 27), (13, 27))): c.hull(q(x, 4.4, z), drum(.7, 3.1, 14), 'air' if light else 'void', R=L)
    if lid > .02: c.hull((0, 36.8, 21), slab(30, .6 + 1.2 * min(lid * 4, 1), 1.6, .3), 'air')
    for k, (x, a) in enumerate(() if stamps is None else ((-19, 6), (-5, -5), (8, 9))): holds(c, k, x, 30.6 if k != 1 else 31.4, rot('z', a), k < stamps, k == 1)


def draw(stamps=3, lid=0., light=1., yaw=-24):
    h = H + int(40 * lid); c = Canvas(W, h, OX, OY, yaw=yaw, pitch=14); box(c, stamps, lid, light); return c.finish(WINTER, front=1, ember=hexc('4c2c10'))[0], OX, h - OY


def framed(p):
    """The crate as it stands between those who fight: no stamp holds any more. Its picture is always as high as with the lid wide open."""
    c = Canvas(W, H + 40, OX, OY, yaw=-24, pitch=14); box(c, 0, p['lid']); img, light = c.finish(WINTER, front=1, ember=hexc('4c2c10')); return img, light, dict.fromkeys(('hilt', 'tip', 'off'), (0, -40))


def frames(): return dict(idle=[dict(lid=0.)], open=[dict(lid=k / 6) for k in range(7)])
