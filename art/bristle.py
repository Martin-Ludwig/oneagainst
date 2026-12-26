"""Bristle: a hedge that loves to hug."""
import numpy as np
from tide import BASE, SEA, Figure, eye, frames as moves, leaf, rot, sleepy

MATS = SEA | {'thorn': SEA['cream']}
SIZE = W, H, OX, OY = 156, 118, 82, 12
REST = BASE | dict(handN=(6, 16, 27), handF=(17, 28, -24), footN=(4, 0, 9), footF=(3, 0, -9))


def draw(p):
    f = Figure(p, SIZE, 1.2); c, at = f.c, f.at; r = np.random.default_rng(5)
    for s in (-1, 1): f.leg(s, (0, 10, 8 * s), 6, 6, [4, 3.4], 'bark', 'bark', (6, 2.6, 4))

    def limb(s):
        hand, el, d = f.arm(s, (0, 26, 16 * s), 13, 13, [5.4, 4.4, 5], 'leaf'); c.blob(hand + d * 2, (6.4, 6, 6.4), 'leaf', new=False)
        for i in range(5): a = i * 1.26; v = np.array([np.cos(a), np.sin(a), .5 * s]); c.tube([hand + v * 5, hand + v * 10], [1.3, .4], 'thorn')
        return hand
    far = limb(-1); c.blob(at((0, 25, 0)), (18.5 * f.w, 18 * f.q, 19 * f.w), 'leaf')
    for i in range(46):                                      # leaves in tufts, and thorns between them
        y = 1 - 2 * (i + .5) / 46; a = i * 2.4; v = np.array([np.sqrt(1 - y * y) * np.cos(a), y, np.sqrt(1 - y * y) * np.sin(a)]) + r.normal(0, .05, 3)
        if v[0] > .66 and abs(v[2]) < .7 and -.5 < v[1] < .6: continue
        b = at((0, 25, 0) + v * (18, 17.6, 18.5))
        if i % 3 == 0: c.tube([b, b + f.T @ v * 7.5], [1.7, .4], 'thorn')
        else: c.blob(b, 4.4 + r.random() * 1.4, 'fresh' if i % 5 == 1 else 'leaf')
    F = f.B @ rot('y', -14 + p['turn'] + p['twist'] * .3) @ rot('z', -p['nod'] * .5); h = lambda v: at((0, 26, 0)) + F @ np.array(v, float)
    c.blob(h((13, 0, 0)), (6.6, 9.6, 11.6), 'sand', R=F)
    for s in (-1, 1): eye(c, h((20, 1.6, 4.8 * s)), p['eyes'], 4, 5)
    m = 1 + int(3 * p['mouth']); c.dot(h((20.2, -4.6, 0)), 7, m, (28, 18, 48)); c.dot(h((20.2, -4.6, 0)), 1, 1, (28, 18, 48), dx=-4, dy=-1); c.dot(h((20.2, -4.6, 0)), 1, 1, (28, 18, 48), dx=4, dy=-1)
    q = at((3, 44, 8))                                       # a flower, because a hug is a present
    for i in range(5): a = i * 1.257 + p['sway'] * .3; c.blob(q + np.array([3.6 * np.cos(a), 1.4, 3.6 * np.sin(a)]), 2.7, 'coral')
    c.blob(q + (0, 3, 0), 2.3, 'gold'); near = limb(1)
    if p['glow'] > 0: c.blob(q + (0, 5, 0), 4 * p['glow'], 'spark')
    if p['sleep'] >= 0: sleepy(c, at((8, 46, 8)), p['sleep'])
    return f.finish(MATS, near, near, far)


def frames(): return moves(REST, reach=26, top=46, low=17, step=10, jump=6, wide=1.3, slam=dict(handN=(28, 20, 7), handF=(29, 23, -7)))
