"""Toast Rack: stands to attention with four slices in it, and does not know for which ship."""
from gangway import *

W, H, OX, OY = SIZE = (156, 136, 82, 12)
MATS = GANG
REST = BASE | dict(lean=0, big=0., la=(-21, 14), lb=(21, 14), slice=0., pop=0., shield=0.)


def toast(c, o, D, k=1., burnt=False, flat=2.):
    """A slice of bread as one sees it from the front."""
    c.hull(o, slab(9.6 * k, 9.4 * k, flat, 2), 'crustt', R=D); [c.blob(o + D @ np.array([5 * s * k, 8.4 * k, 0]), (6 * k, 4.6 * k, flat), 'crustt', R=D, new=False) for s in (-1, 1)]
    c.hull(o + D @ np.array([0, .2, .8]), slab(7.6 * k, 7.6 * k, flat, 1.6), 'crustt' if burnt else 'crumbt', R=D); [c.blob(o + D @ np.array([4.2 * s * k, 7.6 * k, .8]), (4.4 * k, 3.4 * k, flat), 'crustt' if burnt else 'crumbt', R=D, new=False) for s in (-1, 1)]


def draw(p):
    b = p['big']; f, c, T, g = stand(p, SIZE, 1.04 + .1 * p['big'], tip=-44); D = T; o = g(0, 13); h = lambda x, y, z=0.: o + D @ np.array([x, y * p['squash'], z], float); n = 4 + int(b); w = 13.6
    for s in (-1, 1): ft = f.o + T @ np.array([7.4 * s, 2, 4]); c.tube([h(7.4 * s, 0, 2), ft], [1.9], 'steel'); c.blob(ft + T @ np.array([-1, 0, 1.4]), (4.8, 2.6, 4.4), 'brass', R=T)
    c.hull(h(0, 1, -2 - 3 * b), slab(w - .4, 1.7, 20 + 3 * b, .7), 'steel', R=D)
    zs = np.linspace(-17 - 5 * b, 13, n)
    for i, z in enumerate(zs):                                                # from the back to the front: a wire, a slice, a wire, a slice
        up = 21; y = 16.4 + 6 * b * (i % 2) + p['pop'] * (6 + 7 * ((i * 2) % 3)); last = i == n - 1
        c.tube([h(-w, 2, z - 4)] + [h(-w * np.cos(t), up - 9 + 10 * np.sin(t), z - 4) for t in np.linspace(0, np.pi, 13)] + [h(w, 2, z - 4)], [1.3], 'steel')
        toast(c, h(0, y, z), D, 1.2, burnt=b and i % 2 == 0 and not last)
    z = zs[-1]; F = lambda x, y: h(x, 16.6 + p['pop'] * 8 + y, z + 3.6); face(c, F, 4.2, p['eyes'], p['mouth'])
    c.tube([h(-w, 2, z + 3.4), h(-w, 7, z + 3.4), h(w, 7, z + 3.4), h(w, 2, z + 3.4)], [1.3], 'steel')                                       # its belt
    c.tube([h(-w, 4, zs[0] - 4), h(-w, 4, z + 3.4)], [1.3], 'steel'); c.tube([h(w, 4, zs[0] - 4), h(w, 4, z + 3.4)], [1.3], 'steel')
    q = 34 + 9 * b; c.tube([h(0, 22, zs[0] - 4), h(0, q, zs[0] - 4), h(0, q + 3, zs[0]), h(0, q + 3, 2), h(0, q, 5), h(0, 24, 5)], [1.4], 'steel'); c.tube([h(4.8 * np.cos(t), q + 8.4 + 4.8 * np.sin(t), -7) for t in np.linspace(0, 6.283, 17)], [1.6], 'brass')
    if b: c.blob(h(-5, 33, z + 1), (5, 2.8, 3.4), 'honey'); c.tube([h(-5, 32, z + 3.4), h(-7, 25, z + 4)], [2.2, 1.7], 'honey')
    A = mitten(c, g, (*p['la'], 17 if p['la'][0] > -26 else 13), (-12, 25, 14), (-5, 0, 4), (2, 1.8), 'steel', 'glove', T, .84); B = mitten(c, g, (*p['lb'], 10), (14, 25, 8), (5, 0, 4), (2, 1.8), 'steel', 'glove', T, .84); tip = A
    if p['slice'] > 0: a = np.radians(p['slice']); E = T @ rot('z', np.degrees(a) - 90); tip = A + E @ np.array([0, 12, 3]); toast(c, tip, E, .92, True, 1.6)                                          # hard enough to strike with
    if p['shield'] > 0: q = g(-22, 26, 20); toast(c, q, facing(c) @ rot('y', -22), 1.5, False, 2.4); tip = q
    if p['sleep'] >= 0: sleepy(c, h(10, 32, 4), p['sleep'])
    return f.finish(MATS, A, tip, B)


def frames():
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(pos=(-5, 0, 0), lean=-7, la=(-17, 44), lb=(22, 16), slice=66, eyes='fierce'), dict(pos=(10, 0, 0), lean=12, la=(-34, 24), lb=(21, 18), slice=188, eyes='fierce', mouth=1.), dict(pos=(-5, 0, 0), lean=-10, la=(-14, 48), lb=(16, 46), slice=80, pop=.5, eyes='fierce'), dict(pos=(13, 0, 0), lean=17, la=(-36, 20), lb=(-20, 27), slice=196, pop=1., eyes='fierce', mouth=1.),
        dict(pos=(-6, 0, 0), lean=-14, la=(-26, 32), lb=(26, 34), pop=1., eyes='shut', mouth=1.), (dict(la=(-12, 26), lb=(12, 26), eyes='glad'), dict(la=(-4, 26), lb=(4, 26), eyes='glad')), dict(squash=.78, lean=-8, la=(-24, 5), lb=(24, 5), eyes='shut'), lambda t: dict(la=(-21, 14 + .8 * s(t))))
    F['attention'] = [REST | dict(la=(-13, 37), phase=i / 6) for i in range(6)]                                                               # it greets both ships, one after the other
    F['guard'] = [REST | dict(shield=1., la=(-20, 20), lb=(14, 22), lean=-4, eyes='fierce', phase=i / 6) for i in range(4)]; F['shield'] = F['guard'][:2]; return F
