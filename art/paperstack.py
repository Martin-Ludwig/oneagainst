"""Paper Stack: afraid of the wind, and even more of paint. A rubber band keeps it together."""
import numpy as np
from paper import *

MATS = DESK
SIZE = W, H, OX, OY = 146, 126, 80, 12
REST = BASE | dict(handN=(18, 18, 16), handF=(20, 22, -16), lean=1)
JOG = [(0, 0), (2, -4), (-2, 5), (1, 2), (-3, -3), (2, 6), (0, -5), (-1, 3), (3, 0), (-2, -2)]


def draw(p):
    f = Figure(p, SIZE, 1.15, yaw=50); c, at = f.c, f.at; F = f.T
    for s in (-1, 1): f.leg(s, (0, 9, 7 * s), 5.4, 5.4, [3, 2.6], 'old', 'stamp', (6, 2.6, 3.8))
    far, _, _ = f.arm(-1, (0, 26, -12), 10, 11, [2.4, 2.2], 'old'); c.blob(far, 4, 'paper')
    wob = lambda y: np.array([-(2.2 * p['sway'] + p['loose']) * (y / 40) ** 1.6 * 2, 0, 0]); T = lambda i: f.T @ rot('y', JOG[i][1]) @ rot('z', -1.4 * p['sway'] * i * .5); y = 10
    for i in range(9):                                                     # sheaf upon sheaf, and hardly one lies straight
        t = (2.6, 2.2, 3, 2.4, 2.8, 2.2, 3, 2.2, 2.4)[i]; c.hull(at(np.array([JOG[i][0], y + t, 0]) + wob(y)), slab(13, t, 16.5, .5), 'old' if i in (1, 4, 7) else 'paper', R=T(i)); y += 2 * t
    top = y; h = lambda v: at(np.array(v, float) + wob(v[1]))
    for s, z in ((1, 9.5),): c.tube([h((14.2, 9, z)), h((15, 30, z)), h((14, top + .4, z)), h((0, top + 1.2, z)), h((-13.4, top + .4, z))], [1.7], 'stamp')     # the band
    for i, (a, b) in enumerate(((-7, 14), (3, 20))):                       # the top sheets lift in every draught
        lift = 4 + 5 * abs(p['sway']) + 3 * i + 2 * np.sin(p['phase'] * 6.28 + i); q = [h((12 - 26 * u, top + 1.5 * i + 1 + lift * u * u, a)) for u in np.linspace(0, 1, 6)]
        for u, v in zip(q, q[1:]): e = F @ np.array([0, 0, 13]); c.poly([u + e, v + e, v - e, u - e], 'paper', new=False)
    ey = 37
    for s in (-1, 1): z = 5.4 * s - 2.6; c.blob(h((14.6, ey, z)), (2.8, 5.6, 4.6), 'white', R=F); eye(c, h((17.6, ey - .2, z)), p['eyes'], 3, 5)
    for s in (-1, 1): z = 5.4 * s - 2.6; lo = p['eyes'] == 'fierce'; c.tube([h((16.8, ey + (5 if lo else 9.2), z - 3.4 * s)), h((16.8, ey + (8.6 if lo else 6.4), z + 3.6 * s))], [1.4], 'ink')
    c.blob(h((15.4, 27, -2.6)), (1.4, 1.2 + 3 * p['mouth'], 3.6), 'ink', R=F)
    for y0, l in ((20, 9), (16, 6)): c.dot(h((16, y0, -2)), l, 1, LINE)
    near, _, _ = f.arm(1, (0, 26, 15), 10, 11, [2.4, 2.2], 'old'); c.blob(near, 4.2, 'paper')
    if p['glow'] > 0:
        r = np.random.default_rng(5)
        for i in range(7): a = i * .9 + p['glow']; q = h((26 * np.cos(a), 34 + 20 * np.sin(a), 14 * np.sin(2 * a))); e = rot('z', r.uniform(0, 180)) @ rot('y', 40); c.hull(q, slab(4, .5, 3, .1), 'paper', R=e)
    if p['sleep'] >= 0: sleepy(c, h((8, top + 14, 8)), p['sleep'])
    return f.finish(MATS, near, near, far)


def frames(): return moves(REST, reach=26, top=42, low=11, step=9, jump=5, heavy=.7) | dict(ovation=[REST | dict(handN=(25, 33, 3 + 11 * k), handF=(25, 33, -3 - 11 * k), eyes='shut', sway=.5 * k, glow=.0, phase=.2 * k) for k in (1, 0, 1, 0)])            # in Evenfield everybody claps
