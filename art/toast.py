"""Toast: always jumps out of the toaster one second too early, and is proud of its colour anyway."""
import numpy as np
from clock import R
from tide import BASE, SEA, Figure, eye, frames as moves, rot, sleepy, slab

MATS = SEA | {'crust': (R('381808', '6c3414', 'a45c20', 'd48c34', 'f8c870'), .1, .02), 'crumb': (R('8c5428', 'cc9044', 'f4c870', 'fff0b0', 'fffce0'), .05, .08), 'burnt': (R('30140c', '5c2c14', '8c4c1c', 'b46c28'), 0),
              'butter': (R('c08820', 'f0c038', 'ffe870', 'fffac0', 'ffffff'), .7, .1), 'hot': (R('e04818', 'ff8c28', 'ffd860', 'fff8c8'), 'glow')}
SIZE = W, H, OX, OY = 144, 124, 76, 12
REST = BASE | dict(handN=(8, 15, 20), handF=(22, 24, -13), footN=(4, 0, 6), footF=(1, 0, -7), lean=4)


def loaf(k, d):
    """Planes of a slice: straight below, round above. k: how large, d: half its thickness."""
    up = [((0, np.sin(a), np.cos(a)), (13 + 3.2 * abs(np.cos(a)) - .4 * np.sin(a)) * k) for a in np.linspace(.12, np.pi - .12, 11)]
    return [((1, 0, 0), d), ((-1, 0, 0), d), ((0, -1, 0), 13.4 * k), ((0, 0, 1), 14 * k), ((0, 0, -1), 14 * k), ((0, -.7, .7), 18 * k), ((0, -.7, -.7), 18 * k)] + up


def draw(p):
    f = Figure(p, SIZE, 1.22); c, at = f.c, f.at; fl = f.T @ rot('y', -34 + p['turn']); mid = at((0, 25, 0)); h = lambda v: mid + fl @ (np.array(v, float) * (1, f.q, f.w))
    for s in (-1, 1): f.leg(s, (0, 13, 6 * s), 6.5, 6.5, [2, 1.8], 'crust', 'crust', (5, 2.4, 3.2))
    far, _, _ = f.arm(-1, (6, 23, -12), 10, 10, [2, 1.8], 'crust'); c.blob(far, 3.4, 'crust')
    c.hull(h((0, 0, 0)), loaf(1.04, 3.8), 'crust', R=fl)
    for s in (-1, 1): c.blob(h((0, 8.4, 10 * s)), (3.9, 7, 7.4), 'crust', R=fl, new=False)     # the ears of the bread
    c.hull(h((1, -.4, 0)), loaf(.84, 3.6), 'crumb', R=fl)
    for y, z, l in ((-7.4, 1, 6.6), (-4, -7.4, 1.6), (6.6, 8.4, 1.4)): c.tube([h((4.4, y, z - l)), h((4.4, y + .8, z + l))], [.9], 'burnt')
    for s in (-1, 1): eye(c, h((5, 1.8, 5 * s)), p['eyes'], 3, 5); c.blob(h((4.6, -3, 7.6 * s)), (.8, 1.5, 2), 'coral', R=fl)
    c.dot(h((5, -3.2, 0)), 3, 1 + int(3 * p['mouth']), (60, 24, 20))
    # butter that slides wherever the head goes
    b = -3.4 * p['sway']; c.hull(h((b * .6, 15.4, b)), slab(5, 2.2, 5.4, 1), 'butter', R=fl @ rot('x', 5 * p['sway'] - 6)); c.tube([h((3.4, 14, 3 + b)), h((5, 9.4, 4 + b)), h((5.2, 6.8, 4 + b))], [2, 1.6, 1.9], 'butter')
    near, _, _ = f.arm(1, (-6, 23, 12), 10, 10, [2, 1.8], 'crust'); c.blob(near, 3.6, 'crust')
    if p['glow'] > 0:                                        # once more into the heat
        for i in range(3): c.tube([h((4.8, -6 + 5.6 * i, -9)), h((4.8, -6 + 5.6 * i, 9))], [.5 + .7 * p['glow']], 'hot')
        for i in range(5): a = i * 1.257 + p['glow'] * 2; c.blob(at((20 * np.cos(a), 24 + 9 * np.sin(2 * a), 20 * np.sin(a))), 1.7, 'hot')
    elif p['loose'] > 1:
        for i in range(5): c.blob(h((8 + 2 * i, 16 - 7 * i, 15 - 6 * i)), 1.3, 'crumb')
    if p['sleep'] >= 0: sleepy(c, h((8, 16, 10)), p['sleep'])
    return f.finish(MATS, near, near, far, (255, 130, 60))


def frames(): return moves(REST, reach=22, top=42, low=11, step=12, jump=20, idle=lambda t: dict(pos=(0, 5 * max(0, np.sin(2 * np.pi * t)), 0), squash=1 + .06 * np.sin(2 * np.pi * t)))
