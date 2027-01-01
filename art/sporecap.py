"""Sporecap: born with a hat, and so the most polite creature of Low Tide."""
import numpy as np
from tide import BASE, SEA, Figure, disc, drum, eye, frames as moves, rot, sleepy

MATS = SEA | {'spore': SEA['fresh']}
SIZE = W, H, OX, OY = 140, 126, 74, 12
REST = BASE | dict(handN=(14, 20, 14), handF=(15, 22, -14), aimN=84.)


def draw(p):
    f = Figure(p, SIZE, 1.2); c, at = f.c, f.at
    for s in (-1, 1): f.leg(s, (0, 9, 5.5 * s), 5.5, 5.5, [3.6, 3], 'cream', 'wood', (5.4, 2.4, 3.2))
    far, _, _ = f.arm(-1, (0, 24, -9), 10, 10, [2.8, 2.2, 2.8], 'cream'); c.blob(far, 3.2, 'cream')
    c.blob(at((0, 17, 0)), (11.6 * f.w, 13 * f.q, 12 * f.w), 'cream'); c.tube([at((0, 24, 0)), at((0, 36, 0))], [10, 9], 'cream', new=False)
    _, F, h = f.head((0, 34, 0))
    for s in (-1, 1): eye(c, h((9.8, -4.5, .6 + 3.8 * s)), p['eyes'], 3, 5); c.blob(h((8, -8, 6.8 * s)), (1.4, 1.2, 1.8), 'coral', R=F)
    c.dot(h((10.4, -9.4, 0)), 3, 1 + int(2 * p['mouth']), (28, 18, 48))
    lift = 3 * max(p['loose'], 0) if p['eyes'] == 'open' else 0; K = F @ rot('z', 6 * p['sway'] - 5); k = lambda v: h((0, 8 + lift, 0)) + K @ np.array(v, float)
    c.hull(k((0, 0, 0)), drum(1.6, 20, 20), 'sand', R=K); c.blob(k((0, 3, 0)), (23, 14, 23), 'coral', R=K)
    for a, y, r in ((.2, 8, 4.4), (1.2, 6, 3.6), (-.9, 7, 3.8), (2.2, 9, 3), (0, 15, 3.6), (-.35, 3.4, 2.6), (.72, 2.4, 2.4)):
        q = np.sqrt(max(1 - (y / 14) ** 2, .02)) * 22.4; n = K @ np.array([np.cos(a), .5, np.sin(a)]); c.blob(k((q * np.cos(a) , 3 + y, q * np.sin(a))), (r * .5 + 1, r, r), 'cream', R=K @ rot('y', -np.degrees(a)) @ rot('z', 35))
    hand, _, _ = f.arm(1, (1, 24, 9), 10, 10, [2.8, 2.2, 2.8], 'cream'); c.blob(hand, 3.2, 'cream'); D = rot('z', p['aimN'] - 62 * max(np.sin(np.radians(p['aimN'])), 0) ** 2); g = lambda v: hand + D @ np.array(v, float)
    c.tube([g((-14, 0, 0)), g((14, 0, 0)), g((18, 2, 0)), g((19, 5, 0)), g((16, 6, 0))], [1.7], 'wood'); tip = g((19, 4, 0))   # a walking stick
    u = p['glow']
    if u > 0:
        r = np.random.default_rng(4)
        for i in range(9): a = i * 2.4; c.blob(k((24 * np.cos(a) * (.8 + .4 * u), 6 + 16 * r.random() * u, 24 * np.sin(a))), 1.2 + 1.4 * r.random(), 'spark')
    if p['sleep'] >= 0: sleepy(c, h((10, 18, 8)), p['sleep'])
    return f.finish(MATS, hand, tip, far)


def frames(): return moves(REST, reach=20, top=40, low=12, step=9, jump=8)
