"""Crumb Guard: an ant with a crumb of bread for a shield, ten times as heavy as itself, and a toothpick. Heaviest Crumb leads the convoy: there are raisins in his."""
import numpy as np
from picnic import *

SIZE = W, H, OX, OY = 190, 140, 96, 12
REST = BASE | dict(handN=(-1, 20, 12), handF=(15, 17, -4), aimN=106., big=0., open=0.)


def draw(p):
    f = Figure(p, SIZE, 1.5, yaw=34, pitch=9); c, at = f.c, f.at; k = 1 + .22 * p['big']; R0 = f.T @ rot('z', 32); g = at((-11, 11.4, 0))
    c.blob(g, (9.4, 7, 7.2), 'ant', R=R0); [ring(c, g + R0 @ np.array([x, 0, 0]), R0 @ (0, 1, 0), R0 @ (0, 0, 1), r, .6, 'limb', 21) for x, r in ((-4, 6.4), (0, 7.1), (4, 6.5))]; c.blob(at((-3, 11.6, 0)), 2.4, 'limb')
    for x, z, u in ((-10, 9.4, 7), (4.6, 10, 6)):
        for s in (-1, 1): leg(c, at((x * .2, 11, 3.4 * s)), (f.o[0] * .8 + x, 1.1 + max(f.o[1], 0), z * s), u, (2, 1.7, 1.2))
    c.blob(at((1, 14.4, 0)), (5, 7, 5), 'ant', R=f.T @ rot('z', -8)); c.blob(at((2, 20, 0)), (3.4, 3.6, 3.4), 'ant', new=False); c.tube([at((3, 9.6, 4.6)), at((5.6, 14, 3)), at((1, 19.4, 4.6))], [1.1], 'mint')                 # the sash of the guard
    hd, F, h = f.head((4.4, 26.4, 0), -14); c.blob(hd, (7.4, 6.8, 7.2), 'ant', R=F); face(c, h, F, p['eyes'], 1.06, p['mouth'] * 2); feelers(c, h, p['sway'], .1 + .8 * (p['eyes'] == 'shut'))
    # a helmet: half a hazelnut, and the string that holds it
    c.hull(h((-.8, 4.4, 0)), [(np.array(v), d) for v, d in crag(3, 7.8, 7.6, 7.8, 40, .02)] + [((0, -1, 0), .4)], 'loaf', R=F); ring(c, h((-.8, 4.2, 0)), F @ (1, 0, 0), F @ (0, 0, 1), 7.8, .9, 'crust', 25); c.blob(h((-1, 12, 0)), (1.6, 1.6, 1.6), 'crust'); [c.mark(h((-.8 + 7.4 * np.cos(a) * np.cos(b), 4.4 + 7.2 * np.sin(b), 7.4 * np.sin(a) * np.cos(b))), -1, 2) for a in np.arange(12) * .5236 for b in (.3, .6, .9)]
    # the crumb: he holds it from behind, with two hands when it is heavy
    far = f.o + np.array(p['handF'], float); a = at((3, 17, -4)); m = far + (5.4 * k, 4 * k, 3); c.tube([a, lerp(a, far, .5) - (0, 3, 0), far], [1.9, 1.7, 1.4], 'limb'); crumb(c, m, np.array([8.4, 17, 14]) * k, 7 if p['big'] else 11, R=f.T @ rot('z', -4 + p['aimF'] * .04 - 6), raisins=int(6 * p['big']))
    near, el, _ = f.arm(1, (2, 18, 4.4), 10, 10, [2, 1.7, 1.5], 'limb'); D = rot('z', p['aimN']); q = lambda x, y=0., z=0.: near + D @ np.array([x, y, z], float); c.tube([q(-17), q(-13), q(22), q(29)], [.3, 1.1, 1.1, .2], 'butter'); c.blob(near, 2.2, 'ant')       # a toothpick with its little flag
    w = p['sway']; [c.poly([q(18 - 7 * u, 0, 0) + (0, 0, 0) + D @ np.array([0, 1 + 9 * v, 1.6 * np.sin(5 * v + w)]) for u, v in ((0, a), (1, a), (1, b), (0, b))], 'mint' if i % 2 else 'white', normal=(.3 * np.cos(5 * a), .3, 1), new=i == 0) for i, (a, b) in enumerate(((0, .34), (.34, .67), (.67, 1.)))]
    if p['glow'] > 0: [c.blob(m + (11 * np.cos(a) * k, 19 * np.sin(a) * k, 8), 1.2, 'spark') for a in np.arange(5) * 1.257 + p['glow']]
    if p['sleep'] >= 0: sleepy(c, h((8, 14, 8)), p['sleep'])
    return f.finish(PICNIC, near, q(29), far)


def frames():
    F = moves(REST, reach=20, top=30, low=12, step=9, jump=3, heavy=.7); high = REST | dict(handF=(12, 24, -2), eyes='fierce', lean=-4)
    F['guard'] = [REST | dict(handF=(17, 16 + 2 * i, 3), lean=-3 * i, eyes='fierce') for i in (0, 1, 2)]; return F
