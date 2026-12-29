"""Clink, the piggy bank: it has stood in the same place with all his savings for twenty years, and in all that time nobody has shaken it.

full: 1 it can hardly lift its belly and looks offended, 0 it is empty and hops. level() makes the figure for a part of the fight. The slot on its back is always visible."""
from nest import *

W, H, OX, OY = SIZE = (220, 172, 112, 12)
MATS = NEST | {'pigp': (R('8c3c6c', 'c86c98', 'f09cb8', 'fcc8d0', 'fff0f0'), .9, .04), 'pigd': (R('6c2c58', 'a45080', 'd880a4', 'f4b0c4'), .5, .03)}
REST = BASE | dict(lean=0, tilt=0., step=0., full=1., shake=0., coin=0., spool=0., hop=0.)


def coin_(c, o, D, r=5.): c.hull(o, disc(1.4, r, 18), 'goldn', R=D @ rot('y', 90)); c.hull(o, disc(1.8, r * .62, 14), 'golds', R=D @ rot('y', 90))


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-14); u = p['full']; hop = (1 - u) * p['hop']; D = T @ rot('z', p['tilt']); lift = 34 - 7 * u + 10 * hop; o = g(p['shake'] * 3, lift + 13); q = p['squash']; k = lambda x, y, z=0.: o + D @ np.array([x, y * q, z], float); st = p['step']
    for s in (-1, 1):
        for x, z in ((-22, 13), (20, 13), (-17, -13), (25, -13)):
            if (z > 0) == (s > 0): a = k(x, -14, z); v = st * (1 if x < 0 else -1) * s; b = a * 1.; b = g(x + 8 * v + p['shake'] * 3, 5 + 10 * hop + 4 * max(0, v), z); c.tube([a, b], [9.6, 7.4], 'pigp'); c.hull(b + T @ np.array([0, -2.4, 0]), drum(2.6, 7.6, 16), 'pigd', R=T)
    c.new(); w = 1 + .07 * u; c.blob(k(2, 0), (40 * w, 31 + 2 * u, 31 * w), 'pigp', R=D, new=False); c.blob(k(2, -9 - 3 * u), (33 * w, 22 + 3 * u, 28 * w), 'pigp', R=D, new=False)
    c.hull(k(4, 31 + 2.2 * u, 2), slab(12, 1.6, 4.6, .8), 'golds', R=D); c.hull(k(4, 32.4 + 2.2 * u, 2), slab(9.6, 1.4, 1.8, .2), 'inkn', R=D)                                   # the slot
    c.tube([k(41, 8, 0), k(47, 14, 2), k(50, 8, 5), k(46, 5, 6), k(47, 12, 8), k(53, 15, 6)], [2.8, 2.4, 1.6], 'pigd')
    # head, in front of the belly
    n = rot('z', .7 * p['nod']); h0 = k(-31, 9, 5); v = lambda x, y, z=0.: h0 + D @ n @ np.array([x, y, z], float); c.blob(v(0, 0), (23, 21.6, 22), 'pigp', R=D)
    for s in (-1, 1): c.poly([v(4 + 9 * s, 14, 10), v(-4 + 13 * s, 32, 12), v(14 * s - 10 * (s < 0) - 1, 15, 14)], 'pigd', normal=D @ np.array([-.2, .2, 1])); c.tube([v(3 + 9 * s, 15, 9), v(-3 + 13 * s, 31, 11)], [3.6, 1.2], 'pigp', new=False)
    F = facing(c); sn = v(-15, -4, 15); c.hull(sn, disc(4.6, 9.6, 22), 'pigd', R=F @ rot('z', 6) @ rot('y', 90) @ np.eye(3)); [c.mark(sn + F @ np.array([x + d, y, 5.4]), hexc('6c2c58'), 12) for x in (-3.4, 3) for d in np.arange(-1.2, 1.3, .4) for y in np.arange(-2.4, 2.5, .4) if np.hypot(d / 1.3, y / 2.5) < 1]
    e = lambda x, y: v(-4 + x, 7 + y, 21 - .018 * x * x); look(c, e, p, 0, 0, 2.4, 9., .9 * u); lips(c, lambda x, y: v(-6 + x, y, 20.4), p, 0, -15.4, 3.4, -.05 if u > .6 else .07); [c.blob(e(x, -6), (3.2, 2.2, 2), 'blush') for x in (12,)]
    # what falls out: a coin in the slot, and last of all the spool with the golden thread
    if p['coin']: coin_(c, k(4, 34 + 14 * p['coin'], 3), D @ rot('z', 20), 6)
    if p['spool']: a = g(-50, 6, 20); [c.hull(a + T @ np.array([x, 0, 0]), disc(1.4, 7, 18), 'planks', R=T) for x in (-6, 6)]; c.hull(a, disc(5, 5, 18), 'goldn', R=T); c.tube([a + T @ np.array([3, 4, 3]), a + T @ np.array([14, -3, 6]), a + T @ np.array([30, -4, 4])], [.7], 'goldn')
    if p['sleep'] >= 0: sleepy(c, v(4, 34, 6), p['sleep'])
    return f.finish(MATS, v(-20, 0, 12), v(-20, 0, 12), e(0, 0))


def frames():
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(tilt=-7, eyes='fierce', nod=-10, pos=(8, 0, 0)), dict(tilt=6, eyes='fierce', nod=8, pos=(-20, 0, 0), step=1.), dict(tilt=-20, eyes='fierce', nod=-14, mouth=.6, step=-.6), dict(tilt=9, squash=.88, pos=(-26, 0, 0), eyes='shut', mouth=1., step=.8), dict(tilt=-9, eyes='shut', coin=.7), (dict(tilt=-3, eyes='shut'), dict(tilt=3, eyes='glad')), dict(tilt=4, squash=.86, eyes='shut', nod=10), lambda t: dict(hop=max(0, s(t)), nod=2 * s(t)))
    F['shaken'] = [REST | dict(shake=q, tilt=7 * q, eyes='wide', coin=.9 if q > 0 else .3, mouth=.8) for q in (-1, 1)]; F['tells'] = [REST | dict(nod=-8, mouth=.8, eyes='open'), REST | dict(nod=-4, eyes='shut')]; F['spools'] = [REST | dict(full=0., spool=1., eyes='glad', nod=6)]; return F


def level(F, full):
    """The same movements with less in the belly. From the half on it is no longer offended."""
    return {n: [q | dict(full=min(full, q['full']), eyes='glad' if q['eyes'] == 'open' and full < .3 else q['eyes']) for q in v] for n, v in F.items()}
