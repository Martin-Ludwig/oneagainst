"""Custard Pie: it has flown into every face in Guffaw, and all it ever got was a nod. The faces are still in the custard, and the last one has become its own."""
import numpy as np
from guffaw import *

SIZE = W, H, OX, OY = 180, 150, 90, 12
REST = BASE | dict(handN=(15, 15, 16), handF=(14, 17, -13), aimN=30., footN=(4, 0, 7), footF=(1, 0, -7), lean=-4, mood='calm', big=0., fly=0.)


def draw(p):
    f = Figure(p, SIZE, 1.3, yaw=40, pitch=8); c, at = f.c, f.at; k = 1 + .16 * p['big']; m = p['mood']; e = 'shut' if p['eyes'] == 'shut' else ''
    for s in (-1, 1):                                                                                                          # short legs in striped stockings
        q = f.leg(s, (0, 9, 5.4 * s), 5, 5, [2.2, 1.9], 'cream') if not p['fly'] else at((-16, 20 - 3 * s, 5 * s)); 
        if p['fly']: c.tube([at((-4, 22, 5 * s)), q], [2.2, 1.9], 'cream')
        c.blob(q + (1.4, -.2, 0), (4.2, 2.2, 2.7), 'mint')
    T = f.T @ rot('y', -14 + p['turn']) @ rot('z', 12 - (72 if p['fly'] else 0) * 0); mid = at((0, 25 * (1 + .1 * p['big']), 0)); g = lambda x, y, z: mid + T @ (np.array([x, y, z], float) * k); D = T @ rot('z', 90)       # D turns a drum so that it looks forward
    far, _, _ = f.arm(-1, (0, 23, -14 * k), 9, 9, [2, 1.8, 1.7], 'bake'); c.blob(far, 2.6, 'cream')
    # the tin: it gets wider to the front, and its edge is pressed into waves
    c.hull(g(-3, 0, 0), [((1, 0, 0), 5 * k), ((-1, 0, 0), 4 * k)] + [((-.42, np.cos(a), np.sin(a)), 14.6 * k) for a in np.arange(28) * .2244], 'tin', R=T)
    c.new(); [c.blob(g(2.2, 18 * np.cos(a), 18 * np.sin(a)), 1.7 * k, 'tin', new=False) for a in np.arange(44) * .1428]
    c.new(); [c.blob(g(3.6, 16.2 * np.cos(a), 16.2 * np.sin(a)), (2.3 * k, 2.3 * k, 2.3 * k), 'bake', new=False) for a in np.arange(30) * .2094]
    c.blob(g(3, 0, 0), (4.6 * k, 14.8 * k, 14.8 * k), 'custard', R=T)
    # cream all around it, squeezed out in peaks
    c.new(); [c.blob(g(5.4 + .5 * np.sin(i * 1.571), (14.2 + .9 * np.sin(i * 2.6)) * np.cos(i * .1745), (14.2 + .9 * np.sin(i * 2.6)) * np.sin(i * .1745)), (3.1 if i % 3 else 3.9) * k, 'whip', new=i % 3 == 0) for i in range(36)]
    w = p['sway'] * .8; [c.blob(g(3.4 + .4 * j + w * j * .3, 14 + y, 1), (r * k, 2.6 * k, r * 1.25 * k), 'whip', new=True) for j, (y, r) in enumerate(((0, 7.4), (3.6, 5.6), (6.6, 3.7), (9, 1.9)))]; drip = [(9, 3.), (-12, 5.), (2, 2.)]
    for z, l in drip: c.tube([g(4.4, -15, z), g(4.2, -16 - l, z)], [2, 1.5], 'whip', new=False)                                   # more cream than a pie can carry
    # the print of a face: two hollows, a ridge for the nose, a mouth
    for s in (-1, 1): q = g(7.2, 3.6, 4.6 * s); c.blob(q, (1.5 * k, 3.6 * k, 3.4 * k), 'bake' if m != 'glad' else 'custard', R=T); stamp(c, g(8.4, 3.4, 4.6 * s), dict(calm=['ooo', '#oo', '#oo'], glad=[' ### ', '#   #', '#   #'], sour=['##   ', '####', ' o##'], shut=['#   #', ' ### '])[e or dict(half='calm').get(m, m)], 4, flip=s > 0)
    c.blob(g(8.2, .4, 0), (2.4 * k, 3 * k, 1.9 * k), 'custard', R=T)
    stamp(c, g(8, -5.6, 0), MOUTHS[m], 5)
    c.blob(g(4.6 + w * .9, 26, 1), (3.4, 3.2, 3.4), 'mint'); c.tube([g(4, 28, 1), g(3, 32, 1), g(-1, 34, 1)], [.7], 'leaf')                       # a green cherry
    if p['big']: [c.blob(g(5 + i, 19 - 1.5 * i, 7 - 5 * i), 2.6, 'mustard') for i in range(3)]
    if m == 'sour': [c.tube([g(7, -11, z), g(8, -15 - 2 * l, z), g(7.6, -19 - 3 * l, z)], [1.6, 1.1, 1.6], 'custard') for z, l in ((-5, 0), (3, 1.4))]; puff(c, g(0, 34, 0), p['phase'], 1.)
    if m == 'glad': haha(c, mid + (0, 2, 0), p['phase'], 1., 27)
    # a pie server in the near hand
    near, _, _ = f.arm(1, (0, 23, 14 * k), 9, 9, [2, 1.8, 1.7], 'bake'); D = rot('z', p['aimN']); q = lambda x, y=0., z=0.: near + D @ np.array([x, y, z], float); c.tube([q(-5), q(5)], [1.5], 'mint'); c.tube([q(5), q(8, -1.6)], [1], 'tin'); c.poly([q(8, -2, -4), q(8, -2, 4), q(21, -2, 0)], 'tin', normal=D @ (-.2, 1, .5)); c.poly([q(8, 2.4, 0), q(8, -2.4, 0), q(21, -1.4, 0)], 'tin', normal=(.1, .3, 1.), new=False); c.blob(near, 2.6, 'cream')
    if p['glow'] > 0: [c.blob(at((24 * np.cos(a), 26 + 9 * np.sin(2 * a), 24 * np.sin(a))), 1.4, 'whip') for a in np.arange(6) * 1.047 + p['glow']]
    if p['sleep'] >= 0: sleepy(c, g(4, 22, 8), p['sleep'])
    return f.finish(FAIR, near, q(21), far)


def frames():
    F = moves(REST, reach=22, top=40, low=11, step=12, jump=16, heavy=.8); s = lambda t: np.sin(6.283 * t)
    in_moods(F, lambda m, t: dict(calm={}, glad=dict(pos=(0, 3 * abs(s(t)), 0), lean=-10 + 5 * s(t), handN=(9, 41, 21), aimN=100, handF=(8, 40, -21)), sour=dict(lean=8, squash=.92, handN=(4, 13, 19), aimN=-60, handF=(4, 14, -18)))[m]); F['idle'] = F['calm']
    F['stab'] = [q | dict(pos=(17, 9, 0), fly=1., lean=24, handN=(-8, 25, 18), handF=(-8, 25, -18), aimN=170) if i < 2 else q for i, q in enumerate(F['stab'])]; return F
