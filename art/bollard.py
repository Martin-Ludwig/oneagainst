"""Bollard: an iron post for mooring, with two arms of rope. It holds on to whatever is still there, and at the moment that is the end of a rope."""
from harbour import *

W, H, OX, OY = SIZE = (152, 122, 76, 12)
MATS = HARBOUR
REST = BASE | dict(tilt=0., lean=0, big=0., la=(-27, 22), lb=(26, 20), hold=1., hug=0.)


def loop(c, P, D, r=6.):
    """At the end of a rope there is a loop, and that is its hand."""
    c.tube([P + D @ np.array([r * np.cos(a), r * np.sin(a), 0]) for a in np.linspace(0, 6.283, 17)], [2.5], 'hemp')


def draw(p):
    b = p['big']; f, c, T, g = stand(p, SIZE, 1.06 + .12 * b, tip=-20); q = p['squash']; h = lambda x, y, z=0.: g(x, y * q, z); G = facing(c)
    P = T @ rot('z', p['tilt']); o = h(0, 0); k = lambda x, y, z=0.: o + P @ np.array([x, y * q, z], float)
    c.hull(k(0, 3), drum(3, 24, 24, 21), 'planks', R=P); [c.blob(k(19 * np.cos(a), 6.4, 19 * np.sin(a)), 2, 'tar') for a in (.5, 1.3, 1.9, 2.7)]
    c.hull(k(0, 25), drum(19, 15, 26, 14), 'postm', R=P); c.hull(k(0, 46), drum(3, 20, 26, 17), 'tar', R=P); c.hull(k(0, 52), drum(4, 19, 26, 20), 'tar', R=P); c.blob(k(0, 55), (19, 8, 19), 'tar', R=P)
    cap(c, k(1, 61), P, (16.4, 5.4, 15), 4)
    for i in range(3 + (b > 0)): c.tube([k(17 * np.cos(a), 11 + 4.6 * i + 1.2 * np.sin(a * .5), 17 * np.sin(a)) for a in np.linspace(0, 6.283, 25)], [2.9], 'hemp')                                                              # three turns of rope, and what is over becomes its arms
    face = lambda x, y: k(x - 1, 34 + y, 15.4); look(c, face, 6.2, p['eyes'], (2.3, 3.1), brow=.4, worry=.5 if p['eyes'] == 'open' else 0); snout(c, lambda x, y: face(x, -5 + y), p['mouth'], 3.4, -.5 if p['eyes'] in ('open', 'fierce') else 1.)
    E = []
    for s, e, z in ((1, p['lb'], 10), (-1, p['la'], 14)):
        a = k(15 * s, 24, 6); t = g(e[0], e[1], z); m = lerp(a, t, .5) + G @ np.array([6 * s, -9, 5]); c.tube(bezier([a, m, m, t], 13), [2.9], 'hemp'); d = t - m; d = d / (np.linalg.norm(d) + 1e-6); D = G @ rot('y', 26 * s); loop(c, t + d * 6, D, 6 + b); E.append(t + d * 6)
    if p['hold'] > 0: t = E[0]; c.tube(bezier([t, t + G @ np.array([4, -10, 0]), t + G @ np.array([10, -16, 3])], 9), [2.], 'whisk'); [c.tube([t + G @ np.array([10, -16, 3]), t + G @ np.array([12 + 3 * i, -22 - (i % 2), 3])], [1, .5], 'whisk') for i in range(-1, 3)]                  # the other half has sailed away with a ship
    if b: c.hull(k(0, 66), drum(2.4, 8, 18), 'gold', R=P); c.tube([k(0, 66), k(0, 73)], [2], 'gold'); c.tube([k(4 * np.cos(a), 76 + 4 * np.sin(a)) for a in np.linspace(0, 6.283, 13)], [1.4], 'gold')
    if p['sleep'] >= 0: sleepy(c, k(16, 62, 4), p['sleep'])
    return f.finish(MATS, E[1], E[1], E[0])


def frames():
    s = lambda t: np.sin(6.283 * t)
    F = acts(REST, dict(pos=(7, 0, 0), lean=-7, la=(-12, 66), eyes='fierce'), dict(pos=(-13, 0, 0), lean=10, la=(-46, 24), eyes='fierce'), dict(la=(-30, 74), lb=(28, 74), eyes='fierce', mouth=.7, squash=1.04), dict(pos=(-20, 4, 0), lean=15, la=(-44, 30), lb=(-30, 42), eyes='fierce', mouth=.6),
             dict(pos=(6, 0, 0), lean=-11, la=(-34, 40), lb=(32, 40), eyes='shut'), (dict(la=(-13, 32), lb=(13, 32), eyes='glad'), dict(la=(-25, 34), lb=(25, 34), eyes='glad')), dict(tilt=11, squash=.94, la=(-34, 4), lb=(30, 4), eyes='shut'), lambda t: dict(la=(-27, 22 + 1.4 * s(t)), lb=(26, 20 - 1.4 * s(t))))
    F['guard'] = [REST | dict(la=(8, 27), lb=(-10, 33), squash=.95, eyes='fierce') for _ in range(2)]; F['shield'] = F['guard']; return F
