"""Hedge Clipper: walks on its own handles and cuts everything to one height, hats as well."""
from evenfield import *

W, H, OX, OY = SIZE = (152, 132, 88, 12)
MATS = EVEN
REST = BASE | dict(lean=0, big=0., open=26., step=0.)


def draw(p):
    b = p['big']; f, c, T, g = stand(p, SIZE, 1. + .12 * b, tip=-14); t = p['phase'] * 6.283; o = p['open']; hub = np.array([0, 40.])
    for s in (-1, 1):
        # a handle is a leg: ash wood, a rubber grip and a boot of the gardener
        k = T @ np.array([0, 0, 2.4 * s]); a = g(*hub) + k; ft = f.o + T @ np.array([(9 + o * .28) * s, 5, 4. * s]); kn = lerp(a, ft, .55) + T @ np.array([3.4 * s - 2, 0, 0]); c.tube([a, kn], [2.6, 3], 'steel'); c.tube([lerp(a, kn, .4), kn, lerp(kn, ft, .8)], [3.2, 3.8, 3], 'trunk'); c.tube([kn + T[:, 1] * 2, kn - T[:, 1] * 3], [4.4], ('mintp', 'creamp')[s > 0])
        c.tube([ft + (0, 5, 0), ft + (0, -.6, 0)], [4, 4.4], 'box'); c.blob(ft + T @ np.array([-3.4, -2, 1.]), (6.6, 3.2, 4), 'box', R=T); c.hull(ft + T @ np.array([-2, -4.2, .6]), slab(7.6, .9, 4, .3), 'soil', R=T); c.tube([ft + (0, 5.4, 0), ft + (0, 6.4, 0)], [4.6], 'tea2')
        # a blade is an arm: long, with an edge that shines and nicks from hats
        Q = T @ rot('z', -s * o * .5); q = lambda x, y, z=0.: g(*hub) - k + Q @ np.array([x, y, z], float)
        P = [q(-3.4 * s, 2), q(-3.8 * s, 14), q(-2 * s, 40), q(1.4 * s, 47), q(4.6 * s, 34), q(5.2 * s, 12), q(3 * s, 2)]; c.poly(P, 'blade', normal=T @ np.array([.3 * s, .5, .8])); c.tube(P[3:6], [1.2], 'blade'); c.tube([P[0], P[1], P[2], P[3]], [.7], 'bloom'); c.tube([q(3.4 * s, 10, 1), q(3 * s, 31, 1)], [.8], 'berry', new=False)
        [c.mark(q((-3.5 + .06 * (y - 14)) * s, y, 1), -2.4, 3) for y in (18, 25, 26, 33)]; [c.blob(q(x * s, y, 1.6), 1.5, 'tea2') for x, y in ((1, 15), (-1, 29), (2.4, 38))]
    h = g(*hub, 5); c.hull(h, disc(4, 10.4, 24), 'steel', R=T @ rot('y', 90)); c.hull(h + T[:, 2] * 3.6, disc(1.6, 8.6, 22), 'honey', R=T @ rot('y', 90)); eyes(c, lambda x, y: h + T @ np.array([x - 1, y + 1.6, 6.]), 3.8, p['eyes']); [c.mark(h + T @ np.array([x - 1, -3.4 - (abs(x) < 2) - p['mouth'] * (abs(x) < 2), 6.]), INK, 6) for x in range(-3, 4)]
    for a in (45, 135, 225, 315): c.blob(h + T @ np.array([7.4 * np.cos(np.radians(a)), 7.4 * np.sin(np.radians(a)), 5.4]), .8, 'trunk')
    c.tube([h + T @ np.array([-9, -7, 2]), h + T @ np.array([0, -11, 4]), h + T @ np.array([9, -7, 2])], [1.4], 'lilac'); c.blob(h + T @ np.array([0, -11.6, 5]), 2.2, 'lilac')                          # a bow, one makes calls after all
    if b:                                                                                                                                        # the evenest one carries a spirit level, and the bubble is exactly in the middle
        y = 40 + 46 * np.cos(np.radians(o * .5)); q = f.o + T @ np.array([0, y + 3, 2.]) + (p['pos'][0] * 0, 0, 0); c.hull(q, slab(26, 3.2, 3, .6), 'honey', R=facing(c, 0, -14)); c.hull(q + T[:, 2] * 3, slab(7, 1.8, .8, .4), 'glass', R=facing(c, 0, -14)); c.blob(q + T[:, 2] * 4, (2, 1.3, .8), 'tea2', R=T); [c.tube([q + T @ np.array([x, -1.6, 4.2]), q + T @ np.array([x, 1.6, 4.2])], [.4], 'berry') for x in (-3, 3)]
    if p['sleep'] >= 0: sleepy(c, g(8, 60, 8), p['sleep'])
    return f.finish(MATS, g(-14, 78, 4), g(-20, 84, 4), g(14, 78, 4))


def frames(): return acts(REST, dict(pos=(-6, 0, 0), lean=-14, open=62., eyes='fierce'), dict(pos=(8, 0, 0), lean=34, open=5., eyes='fierce', mouth=1.), dict(pos=(-6, 3, 0), lean=-20, open=84., eyes='fierce', squash=1.05), dict(pos=(11, 0, 0), lean=48, open=3., eyes='fierce', mouth=1.),
    dict(pos=(-8, 0, 0), lean=-20, open=44., eyes='shut', mouth=1.), (dict(open=40., eyes='glad', squash=1.04), dict(open=3., eyes='glad', squash=1.06)), dict(pos=(0, -4, 0), lean=0, open=112., squash=.8, eyes='shut'), lambda t: dict(open=26 + 5 * np.sin(6.283 * t)))
