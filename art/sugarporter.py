"""Sugar Porter: a lump of sugar, and six legs below it. It would like to put it down, but not for a stranger."""
import numpy as np
from picnic import *

SIZE = W, H, OX, OY = 150, 130, 76, 12
REST = BASE | dict(handN=(9, 0, 11), tip=0., up=12.)


def draw(p):
    f = Figure(p, SIZE, 1.36, yaw=33, pitch=11); c = f.c; o = f.o; q = f.q; up = p['up'] * q; T = f.T @ rot('z', -p['tip']); k = 14.5; mid = o + (0, up + k, 0) + T @ np.array([0, 0, 0]); g = lambda x, y, z: mid + T @ (np.array([x, y, z], float) * (1, 1, 1))
    c.blob(o + (0, up - .4, 0), (9.6, 4, 7.6), 'ant', R=T); hd = o + T @ np.array([11.6, 0, 0]) + (0, up - 2.6, 0); F = T @ rot('y', -14); h = lambda v: hd + F @ np.array(v, float); c.blob(hd, (5.4, 4.6, 5.8), 'ant', R=F)
    for z in (-1, 1):                                                                                                        # all one sees of it are its eyes
        c.blob(h((3, .8, 3.8 * z)), (2.4, 2.7, 1.9), 'white', R=F, new=False); e = h((4.8, .6, 4.6 * z))
        if p['eyes'] == 'shut': c.blob(h((3.2, .8, 4 * z)), (2.5, 2.8, 2), 'ant', R=F, new=False)
        else: [c.mark(e + facing(c) @ np.array([x, y, 0]), hexc('140c20'), 5) for x in (-.5, .5) for y in (-.5, .5)]
        a = h((3.4, 1, 2 * z)); c.tube([a, h((8, -1.4 + p['sway'], 5 * z)), h((11.4, -3.6 + p['sway'], 6 * z))], [.9, .8, 1], 'limb')
    t = p['phase'] * 6.283
    for i, x in enumerate((-10, 0, 10)):
        for s in (-1, 1): lift = max(0, np.sin(t + (i + (s > 0)) * np.pi)) * p['loose'] * 2.4 if p['loose'] > 1 else 0; a = o + T @ np.array([x * .6, 0, 5 * s]) + (0, up, 0); foot = o * (1, 1, 1) + (x * 1.5, 1.2 + lift, 14.4 * s); foot[1] = max(foot[1], 1.2); leg(c, a, foot, 4.4 + .1 * up, (2.2, 1.9, 1.3))
    # a lump out of a paper bag: pressed grains, one corner gone, tied up like a parcel
    c.hull(mid, slab(k, k, k, 2.2) + [((.577, .577, .577), k * 1.52), ((-.577, .577, .577), k * 1.63)], 'sugar', R=T); r = np.random.default_rng(6); n = T.T @ (c.toward(1) / np.linalg.norm(c.toward(1)))
    for i in range(150):
        v = r.uniform(-1, 1, 3) * (k - 1.6); ax = int(r.integers(3)); v[ax] = k * np.sign(n[ax]); c.mark(g(*v), (-1, -1, 1, 1, -2)[i % 5], 2.2)
    for a in ((1, 0, 0), (0, 0, 1)): w = np.array(a, float); y = np.array([0, 1., 0]); e = k + .5; c.tube([g(*v) for v in (w * e - y * e, w * e + y * (e - 1.4), w * (e - 1.4) + y * e, -w * (e - 1.4) + y * e, -w * e + y * (e - 1.4), -w * e - y * e)], [.9], 'mint')
    for s in (-1, 1): c.tube(bezier([g(0, k + .6, 0), g(4 * s, k + 8, 4 * s), g(9 * s, k + 7, 3 * s), g(.4, k + .8, .4)], 9), [.9], 'mint'); c.tube([g(0, k + 1, 0), g(4 * s, k + 2, -5 * s), g(7 * s, k - .2 + 1, -7 * s)], [.9, .7], 'mint')
    c.blob(g(0, k + 1.2, 0), 1.7, 'mint')
    if p['glow'] > 0: [c.blob(mid + (24 * np.cos(a), 10 + 9 * np.sin(2 * a), 20 * np.sin(a)), 1.3, 'spark') for a in np.arange(5) * 1.257 + p['glow']]
    if p['mouth'] > .8: [c.blob(o + (r.uniform(4, 28), 1 + 8 * r.random(), r.uniform(-14, 14)), r.uniform(.9, 1.8), 'sugar') for _ in range(9)]
    if p['sleep'] >= 0: sleepy(c, g(12, 22, 8), p['sleep'])
    return f.finish(PICNIC, g(k, 0, 0), g(k + 6, 0, 0), g(-k, 0, 0))


def frames():
    F = moves(REST, step=9, jump=16, heavy=0, idle=lambda t: dict(lean=0, squash=1 + .05 * np.sin(6.283 * t), up=12 + np.sin(6.283 * t))); P = lambda **k: REST | dict(lean=0) | k
    F['wind'] = [q | dict(tip=-5 * i, up=12 - 1.4 * i, eyes='fierce', lean=0) for i, q in enumerate(F['wind'])]; F['slash'][0] = F['slash'][0] | dict(tip=20, lean=0); F['slash'][1] = F['slash'][1] | dict(tip=14, lean=0)
    F['raise'] = [q | dict(lean=0, tip=-3 * i, up=(9, 8, 13, 15)[i % 4], pos=(-4, (0, 0, 8, 18)[i % 4], 0)) for i, q in enumerate(F['raise'])]; F['final'][1] = F['final'][1] | dict(lean=0, tip=6, up=5, squash=1, mouth=1.); F['hurt'][0] = F['hurt'][0] | dict(lean=0, tip=-16)
    F['down'] = [q | dict(lean=0, up=u, pos=(0, 0, 0), tip=a, squash=1) for q, u, a in zip(F['down'], (9, 5, 3, 3), (-8, 4, 2, 2))]; return F
