"""King Ant the Heavy: as large as a thumb, and nothing on this hill is too heavy for him. What he carries is his outline: a biscuit with
a bite in it, then a jar, then the whole basket. The heavier it is, the deeper he goes to his knees."""
import numpy as np
from picnic import *

SIZE = W, H, OX, OY = 190, 170, 95, 12
REST = BASE | dict(handN=(12, 14, 9), handF=(13, 16, -9), load='', lift=1., tip=0., under='', crumbs=0., cup=1., crownless=0.)
CUP, DEEP = 16., dict(biscuit=1., jar=4., basket=8., star=9.)


def draw(p):
    f = Figure(p, SIZE, 1., yaw=30, pitch=8); c = f.c; base = np.array([f.o[0] * .0, CUP if p['cup'] else 0, 0]); p['cup'] and beaker(c, h=CUP)
    if p['under']: return buried(f, p, base)
    load = p['load']; deep = DEEP.get(load, 0) * p['lift']; shake = .7 * np.sin(p['phase'] * 12.566) if load in ('basket', 'star') and p['lift'] > .6 else 0.
    o = base + (f.o[0], max(f.o[1], 0), 0); body = lambda v: o + f.T @ (np.array(v, float) * (f.w, f.q, f.w)) - (0, deep, 0) + (shake, 0, 0)
    # behind: his abdomen with its rings
    R0 = f.T @ rot('z', 24); g = body((-10.5, 11.6, 0)); c.blob(g, (9.4, 7.2, 7.4), 'ant', R=R0); [ring(c, g + R0 @ np.array([x, 0, 0]), R0 @ (0, 1, 0), R0 @ (0, 0, 1), r, .7, 'limb', 21) for x, r in ((-4, 6.7), (0, 7.4), (4, 6.8))]; c.blob(body((-2.4, 11.4, 0)), 2.5, 'limb')
    # four legs stand, and they stand wide when it gets heavy
    wide = 1 + .05 * deep
    for x, z, u in ((-8.4, 9.4, 7), (7.4, 9.6, 6.4)):
        for s in (-1, 1): foot = base + (f.o[0] * .5 + x * wide, 1.1 + max(f.o[1], 0) * .8, z * s * (.8 + .02 * deep)); leg(c, body((x * .22, 11, 3.6 * s)), foot, u + deep * .55, (1.9, 1.6, 1.2))
    c.blob(body((1.4, 13.6, 0)), (5.8, 5.8, 5.2), 'ant', R=f.T @ rot('z', 50)); c.blob(body((3.6, 18, 0)), (3.6, 4, 3.6), 'ant', R=f.T, new=False)
    F = f.T @ rot('y', -14 + p['turn']) @ rot('z', -p['nod'] - (12 if load and p['lift'] > .4 else 0)); hd = body((6.4, 23.4, 0)); h = lambda v: hd + F @ np.array(v, float)
    c.blob(hd, (7.2, 6.6, 7), 'ant', R=F); face(c, h, F, p['eyes'], 1.02, p['mouth'] * 2); feelers(c, h, p['sway'], .75 if load and p['lift'] > .4 else .1 + .5 * (p['eyes'] == 'shut'))
    if load in ('basket', 'star') and p['lift'] > .6: [c.blob(h(v), .9, 'glass') for v in ((-3, 9, 9), (3, 11, 10))]                 # it is a little hard for him, too
    # a crown of yellow paper, cut with scissors. Under a load it bends
    if not p['crownless']:
        bent = .55 if load and p['lift'] > .7 else 1.; n = 7
        for i in range(n):
            a, b = 2 * np.pi * i / n, 2 * np.pi * (i + 1) / n; m = (a + b) / 2; q = lambda t, r, y: h((r * np.cos(t) - 1, y, r * np.sin(t))); c.poly([q(a, 5.2, 4.6), q(b, 5.2, 4.6), q(b, 5.7, 8), q(m, 6.4, 8 + 5.6 * bent), q(a, 5.7, 8)], 'crown', normal=F @ (np.cos(m), .35, np.sin(m)), new=i == 0)
        [c.mark(h((5.9 * np.cos(a) - 1, 6.4, 5.9 * np.sin(a))), -1.4, 2) for a in np.arange(14) * .4488]
    # what he carries, and both hands under it
    hands = [o + np.array(p['handN'], float), o + np.array(p['handF'], float)]
    if load:
        l = p['lift']; low = np.array([24., 0, 10.]) + base; high = body((2.6, 23.4 + 7 + 5.2, 0)); q = lerp(low, high, l) + (6 * np.sin(l * np.pi), 0, 0); T = rot('z', -p['tip'] - p['lean'] * .2 + shake * 2); LOADS[load](c, q, T); w = dict(biscuit=6, jar=8.6, basket=15, star=5)[load]; F0 = facing(c); hands = [q + T @ (F0[:, 0] * -w * -1 + F0[:, 2] * 5 + (0, .6, 0)), q + T @ (F0[:, 0] * -w + F0[:, 2] * 5 + (0, .6, 0))]
    for i, s in enumerate((1, -1)):
        a = body((3.6, 17, 4 * s)); e, b = ik(a, hands[i], 11, 12, (.2, -.6, 1. * s)) if not load else (lerp(a, hands[i], .5) + facing(c)[:, 0] * (3 if i == 0 else -9) + facing(c)[:, 2] * 5, hands[i]); c.tube([a, e, b], [1.9, 1.7, 1.4], 'limb'); c.blob(b, 2, 'ant')
    if p['crumbs']: crumb(c, hands[0] + (0, 3, 1), (4.6, 4, 4.2), 5)
    if p['sleep'] >= 0: sleepy(c, h((8, 14, 8)), p['sleep'])
    return f.finish(PICNIC, hands[0], hands[0] + (4, 4, 0), hands[1])


def buried(f, p, base):
    """The load has come down on him. Six legs look out from below, and the crown has rolled away."""
    c = f.c; load = p['under']; k = p['lift']; dy = 5 + 2 * k; T = rot('z', dict(biscuit=-74, jar=9, basket=-8)[load]); F = facing(c); n = F[:, 2]
    for i, (x, l) in enumerate(((-1, 1.), (-.62, .8), (-.24, .62), (.24, .62), (.62, .8), (1, 1.))):
        w = dict(biscuit=13, jar=12, basket=17)[load]; a = base + F[:, 0] * x * w * .8 + n * 9 + (0, 4, 0); b = a + F[:, 0] * (np.sign(x) * (5 + 7 * abs(x))) + (0, 5 + 2 * np.sin(i * 2 + p['phase'] * 6.283), 0) + n * 5; e = b + F[:, 0] * np.sign(x) * (2 + 4 * abs(x)) + (0, -8 - 3 * (i % 2), 0) + n; c.tube([a, b], [1.9, 1.6], 'limb'); c.tube([b, e], [1.6, 1.1], 'limb', new=False); c.blob(b, 1.9, 'ant', new=False)
    LOADS[load](c, base + (0, dy, 0) - F[:, 0] * (dict(biscuit=17, jar=0, basket=0)[load]) + ((0, 3, 0) if load == 'biscuit' else (0, 0, 0)), T)
    for z, q in ((-1, base + n * 15 - F[:, 0] * 4.4 + (0, 2.6, 0)), (1, base + n * 15 + F[:, 0] * 3.6 + (0, 2.6, 0))): c.blob(q, (2.9, 2.9, 2.4), 'white'); [c.mark(q + F @ np.array([x, y, 2.4]), hexc('140c20'), 4) for x in (-.5, .5) for y in (-.5, .5)]
    q = base + F[:, 0] * 27 + n * 12 - (0, 14, 0); D = rot('z', 38)
    for i in range(7): a, b = .8976 * i, .8976 * (i + 1); m = (a + b) / 2; g = lambda t, r, y: q + D @ np.array([r * np.cos(t), y, r * np.sin(t)]); c.poly([g(a, 5.2, 0), g(b, 5.2, 0), g(b, 5.7, 3.4), g(m, 6.4, 9), g(a, 5.7, 3.4)], 'crown', normal=(np.cos(m), .35, np.sin(m)), new=i == 0)
    r = np.random.default_rng(4)
    for i in range(6): c.blob(base + F[:, 0] * r.uniform(-34, 34) + n * r.uniform(10, 18) - (0, CUP - 1.2 - 5 * k * r.random(), 0), r.uniform(1, 2), 'jam' if load == 'jar' else 'crumb')
    return f.finish(PICNIC, base, base + (0, 10, 0), base)


def frames():
    F = moves(REST, reach=17, top=30, low=8, step=4, jump=0, heavy=.6); idle = F['idle']
    for k in ('wind', 'slash'): F[k] = [q | dict(crumbs=float(k == 'wind')) for q in F[k]]
    go = lambda load, l, i=0, **kw: idle[i % 6] | dict(load=load, lift=l, phase=(i % 6) / 6, eyes='open') | kw
    for load in LOADS: F[load] = [go(load, 1., i, squash=1., lean=2., nod=0.) for i in range(6)]
    F['raise'] = [go('biscuit', l, lean=10 * (1 - l)) for l in (0., .35, .7, 1.)]
    F['final'] = [go('basket', 1., lean=-8, tip=-10, eyes='fierce', mouth=1), F['stab'][0] | dict(lean=26, load=''), F['stab'][0] | dict(lean=22, load='')]
    for load in ('biscuit', 'jar', 'basket'): F['under_' + load] = [REST | dict(under=load, lift=l, phase=q) for l, q in ((1., 0.), (.0, .25), (.4, .5), (0., .75))]
    F['down'] = [F['under_basket'][1], REST | dict(crownless=0., eyes='shut', lean=10, nod=14, squash=.86, sleep=.1), REST | dict(eyes='shut', lean=10, nod=16, squash=.86, sleep=.45)]
    return F
