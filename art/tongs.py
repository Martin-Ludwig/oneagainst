"""Tongs: a long pair of black pincers that walks on its handles. In its jaws it holds something that nobody else can see."""
from yard import *

W, H, OX, OY = SIZE = (170, 140, 96, 12)
MATS = YARD
REST = BASE | dict(lean=0, big=0., jaw=.5, bend=0., wide=11.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1.04 + .1 * p['big'], tip=-14); D = T; o = g(0, 31); hh = lambda x, y, z=0.: o + D @ np.array([x, y * p['squash'], z], float); J = T @ rot('z', p['bend']); j = lambda x, y, z=0.: o + J @ np.array([x, y, z], float); e = p['jaw']
    for s in (-1, 1):                                                         # its legs are the handles, and they cross at the bolt
        ft = f.o + T @ np.array([p['wide'] * s, 2, 3 * s]); c.tube(bezier([hh(-3 * s, 2, 2 * s), hh(5 * s, -9, 2 * s), hh(p['wide'] * s * 1.15, -17, 2 * s), ft], 11), [3.6, 3., 2.8], 'black' if 'black' in MATS else 'castm'); boot(c, ft, T, 'brass', .92)
        w = 6 + 11 * e; P = bezier([j(3 * s, 2, 2 * s), j(s * (w + 9), 12, 2 * s), j(s * (w + 9), 34, 2 * s), j(s * (1.5 + 13 * e), 42, 2 * s)], 15); c.tube(P, [4.4, 4.6, 4.2, 3.2], 'castm'); q = P[-1]; c.tube([q, q + J @ np.array([-s * 3.6, 4.4, 0])], [3.2, 2.2], 'castm')
        [c.mark(P[i] + J @ np.array([-s * 3.4, 0, 2.4]), 2, 3) for i in range(5, 14)]
    if e < .85: G = np.linspace(0, 6.283, 9)[:-1]; [c.tube([j(8.2 * np.cos(a), 24 + 8.2 * np.sin(a), 3), j(8.2 * np.cos(a + .42), 24 + 8.2 * np.sin(a + .42), 3)], [.7], 'bloom') for a in G]                     # a dashed ring: there is nothing in it
    c.hull(hh(0, 0, 6), drum(3, 11.5, 26) if False else slab(11, 10.4, 3.4, 5), 'brass', R=D); c.blob(hh(0, -7.6, 9.4), (1.6, 1.6, 1), 'steel')
    face(c, lambda x, y: hh(x, 1.8 + y * .8, 10), 4.6, p['eyes'], p['mouth'])
    if p['big']: [c.tube([hh(4 * s, 9, 6), hh(9 * s, 14, 4)], [2, 1], 'brass') for s in (-1, 1)]
    if p['sleep'] >= 0: sleepy(c, hh(12, 12, 6), p['sleep'])
    a = j(0, 40, 2); return f.finish(MATS, a, a, a)


def frames():
    s = lambda t: np.sin(6.283 * t); return acts(REST, dict(pos=(-6, 0, 0), lean=-8, bend=-12, jaw=.9, eyes='fierce'), dict(pos=(12, 0, 0), lean=14, bend=52, jaw=.12, eyes='fierce', mouth=1.), dict(pos=(-6, 0, 0), lean=-12, bend=-22, jaw=1.25, wide=14., eyes='fierce'), dict(pos=(17, 0, 0), lean=20, bend=64, jaw=0., wide=15., eyes='fierce', mouth=1.),
        dict(pos=(-6, 1, 0), lean=-15, bend=-16, jaw=.75, eyes='shut', mouth=1.), (dict(jaw=.7, eyes='glad'), dict(jaw=.3, eyes='glad')), dict(squash=.8, pos=(0, -9, 0), wide=24., bend=70, jaw=.55, eyes='shut'), lambda t: dict(bend=2.4 * s(t)))
