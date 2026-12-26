"""The great chest at the end of the free roam: shut on the left, open on the right.

python3 chest.py     assets/chest.png
"""
import numpy as np
from build import save
from raster import Canvas, hexc, rot, slab

W, H, OX, OY = 112, 112, 56, 18     # a cell, and where the middle of the floor stands in it
LIDS = (0, 10, 38, 72, 100)
R = lambda *c: tuple(hexc(x) for x in c)
MATS = {
    'wood': (R('24101c', '46202a', '74342c', 'a4502e', 'cc7838'), .2, .13), 'dark': (R('180a16', '2c1420', '4c2228', '6c3228'), .1),
    'front': (R('4c1430', '7c2038', 'ac3440', 'd85c50'), .1, .24), 'gold': (R('54281c', '9c5a20', 'dc9a30', 'ffd45c', 'fff6c0'), .3, .0), 'red': (R('4c0c24', '8c1c34', 'd03c44', 'ff7c68'), .7, .04),
    'gem': (R('1c6c9c', '3cc0e0', '9cf4ff', 'ffffff'), 'glow'), 'shine': (R('f09030', 'ffc850', 'fff0a0', 'ffffff'), 'glow'),
    'coin': (R('8c4c1c', 'd89030', 'ffd45c', 'fff6c0'), .9, .1),
}
LONG, TALL, DEEP = 31, 12, 17       # half of its length, height of the box and half of its depth, a little more than half


def lid(c, at, turn, half, r, mat):
    """A piece of the round lid, half of its length around at."""
    planes = [(np.array([s, 0, 0]), half) for s in (-1, 1)] + [(np.array([0, -1, 0]), 0)]
    planes += [(np.array([0, np.sin(a), np.cos(a)]), r) for a in np.radians(np.arange(0, 181, 22.5))]
    c.hull(at, planes, mat, R=turn)


def draw(deg):
    c = Canvas(W, H, OX, OY, yaw=16, pitch=30)
    box = lambda x, y, z, a, b, d, mat, bevel=.8: c.hull((x, y, z), slab(a, b, d, bevel), mat)
    for sx in (-1, 1):                                                  # lion feet
        for sz in (-1, 1): c.blob((sx * (LONG - 3), 2.4, sz * (DEEP - 2)), (5.4, 3.6, 5), 'gold')
    y = 4 + TALL
    if deg < 20: box(0, y, 0, LONG, TALL, DEEP, 'wood')
    else:                                                               # four walls and what lies in them
        for s in (-1, 1): box(0, y, s * (DEEP - 1.4), LONG, TALL, 1.4, 'wood'); box(s * (LONG - 1.4), y, 0, 1.4, TALL, DEEP, 'wood')
        rng = np.random.default_rng(3); box(0, y, 0, LONG - 3, TALL - 3, DEEP - 3, 'shine')
        for _ in range(46):
            a, b = rng.uniform(-1, 1), rng.uniform(-1, 1); c.blob((a * (LONG - 6), y + TALL - 3 + 5 * (1 - a * a) * (1 - b * b), b * (DEEP - 5)), (3, 1.3, 3), 'coin', R=rot('z', rng.uniform(-30, 30)))
        for x, z, q in ((-13, 3, 3.6), (9, 6, 3.2)): c.blob((x, y + TALL + 2, z), q, 'red')
        c.blob((-1, y + TALL + 4, 4), 3.8, 'gem')
    box(0, 5.2, 0, LONG + 1.2, 1.8, DEEP + 1.2, 'gold', .6)
    for k in (-1, 1):                                                   # the edge on top, open where the hole is
        box(0, y + TALL - 1.6, k * (DEEP + .2), LONG + 1.2, 1.8, 1.4, 'gold', .5); box(k * (LONG + .2), y + TALL - 1.6, 0, 1.4, 1.8, DEEP + 1.2, 'gold', .5)
    box(0, y, DEEP, LONG - 1, TALL - 1, .4, 'front', 0)
    for x in (-LONG + 2.4, -13, 13, LONG - 2.4):
        box(x, y, DEEP + .5, 2.6, TALL, 1, 'gold', .5)
        for dy in (-6, 0, 6): c.blob((x, y + dy, DEEP + 1.8), 1.1, 'gold')
    B = rot('x', -deg); hinge = np.array([0, y + TALL + .2, -DEEP]); at = lambda p: hinge + B @ np.array(p, float)
    lid(c, at((0, 0, DEEP)), B, LONG, DEEP, 'wood')
    if deg > 20: c.hull(at((0, -.4, DEEP)), slab(LONG - 2.4, .6, DEEP - 2.4, 0), 'dark', R=B)
    for x in (-LONG + 2.4, -13, 13, LONG - 2.4): lid(c, at((x, -.1, DEEP)), B, 2.7, DEEP + 1.2, 'gold')
    c.hull(at((0, 1.2, DEEP)), slab(LONG + 1, 1.3, DEEP + 1.1, .5), 'gold', R=B) if deg < 20 else [c.hull(at((0, 1.2, z)), slab(LONG + 1, 1.3, 1.4, .5), 'gold', R=B) for z in (0, 2 * DEEP)]
    f = lambda p: at((p[0], p[1], 2 * DEEP + p[2]))                     # the lock: a sun with a stone in it
    for a in range(0, 360, 45): c.hull(f((5.8 * np.cos(np.radians(a)), .5 + 5.8 * np.sin(np.radians(a)), 1.4)), slab(1.9, 1.9, .9, .4), 'gold', R=B @ rot('z', a + 45))
    c.blob(f((0, .5, 1.4)), (5.8, 5.8, 2), 'gold', R=B); c.blob(f((0, .5, 3)), (3.3, 3.3, 1.8), 'gem', R=B)
    return c.finish(MATS, front=1)[0]


if __name__ == '__main__':
    save(np.concatenate([draw(d) for d in LIDS], 1), 'chest')
