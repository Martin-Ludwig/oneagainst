"""Tweezers: it walks on its two points like somebody who does not want to wake anybody, and whatever it gets between them it keeps."""
from bottle import *

W, H, OX, OY = SIZE = (130, 156, 66, 12)
MATS = BOTTLE
REST = BASE | dict(tilt=0., lean=0, big=0., gap=15., lift=0., out=0., flag=1.)


def draw(p):
    b = p['big']; k = 1.06 + .13 * b; f, c, T, g = stand(p, SIZE, k, tip=-16); q = p['squash']; h = lambda x, y, z=0.: g(x, y * q, z); w = p['gap']
    J = h(1, 70); E = []
    for s in (-1, 1):                                                         # two arms that are its legs. The front one can leave the ground
        foot = h(s * w, 1.5, 3 * s) if s > 0 or p['lift'] <= 0 else h(-w - 26 * p['out'], 1.5 + 30 * p['lift'], 6); tip(c, J + T @ np.array([3.2 * s, -4, 0]), foot, 5.4, 2., bend=7 * s, D=T); E.append(foot)
        m = lerp(J, foot, .42) + T @ np.array([5.2 * s, 0, 0]); d = (foot - J) / np.linalg.norm(foot - J); c.tube([m - d * 9, m + d * 9], [6.3], 'teal'); [c.tube([m + d * i + T @ np.array([-4, 0, 6]), m + d * i + T @ np.array([4, 0, 6])], [.8], 'gold') for i in (-6, -2, 2, 6)]          # where one holds it
    c.blob(J + T @ np.array([0, 0, 0]), (12, 11, 9), 'nickel', R=T); c.hull(J + T @ np.array([0, 12, 0]), drum(3, 7, 18, 5), 'gold', R=T); c.blob(J + T @ np.array([0, 17, 0]), (3.4, 3, 3.4), 'nickel')
    o = J + T @ np.array([-1, 1, 0]); t = lambda x, y, z=0.: o + T @ rot('z', p['tilt']) @ np.array([x, y, z], float); look(c, lambda x, y: t(x, y, 9), 4.6, p['eyes'], (1.9, 2.6), brow=.6, worry=.5); [c.mark(t(x, -5.4 + abs(x) * .12, 8), INK, 8) for x in np.arange(-2.4, 2.5, .5)]
    c.tube(bezier([J + T @ np.array([-9, 8, 6]), J + T @ np.array([-3, 5, 11]), J + T @ np.array([3, 5, 11]), J + T @ np.array([9, 8, 6])], 9), [.0001], 'nickel') if False else None
    if p['flag'] > 0:                                                         # it has just saved this flag from being needed by somebody else
        a = lerp(E[0], E[1], .5) + T @ np.array([0, 16 * q, 4]); G = T @ rot('z', 8 + 6 * np.sin(p['phase'] * 6.283)); c.tube([a + G @ np.array([0, -9, 0]), a + G @ np.array([0, 17, 0])], [1.], 'planks'); c.hull(a + G @ np.array([-7, 12, 0]), slab(6.6, 4.4, .6, .4), 'mustard', R=G); c.hull(a + G @ np.array([-7, 12, .8]), slab(6.6, 1.3, .4, .2), 'creamw', R=G)
    if b:                                                                     # Finest Tweezers wears a lens and a ruler
        c.tube([o + T @ np.array([4.6 + 5.4 * np.cos(a), 1 + 5.4 * np.sin(a), 11]) for a in np.linspace(0, 6.283, 19)], [1.1], 'gold'); c.tube([J + T @ np.array([10, 0, 9]), J + T @ np.array([15, -14, 8]), J + T @ np.array([10, -26, 9])], [.8], 'gold')
    if p['sleep'] >= 0: sleepy(c, t(14, 14, 4), p['sleep'])
    return f.finish(MATS, E[0], E[0], J)


def frames():
    s = lambda t: np.sin(6.283 * t)
    return acts(REST, dict(pos=(5, 0, 0), lean=-7, lift=.9, out=.15, eyes='fierce'), dict(pos=(-9, 0, 0), lean=11, lift=.75, out=1., eyes='fierce'), dict(pos=(-2, 16, 0), lean=-6, gap=27., eyes='fierce'), dict(pos=(-14, 0, 0), lean=9, gap=4., eyes='shut', flag=0.),
                dict(pos=(7, 1, 0), lean=-12, gap=20., eyes='shut'), (dict(gap=22., eyes='glad'), dict(gap=7., eyes='glad')), dict(gap=33., squash=.62, eyes='shut', flag=0.), lambda t: dict(gap=15 + 1.6 * s(t)))
