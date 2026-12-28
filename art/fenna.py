"""Fenna drives the last tram of Neon Alley. She is short, she is loud, and her cap has a headlight of its own.

She comes back in later acts, so this look stays: the yellow jacket with two bands that glow, a petrol cap with a light, black hair cut straight, and the bell of her tram in her hand."""
from inside import *

W, H, OX, OY = SIZE = (130, 120, 66, 12)
MATS = HOUSE
REST = BASE | dict(tilt=0., lean=0, la=(-20, 27), lb=(21, 27), bell=1., swing=0., lit=1., sit=0., wheel=0., wool=0.)


def bell_(c, q, D, k=1.):
    c.tube([q, q + D @ np.array([0, -5 * k, 0])], [1.7 * k], 'planks'); b = q + D @ np.array([0, -10 * k, 0]); c.hull(b, drum(5 * k, 6.6 * k, 18, 3.4 * k), 'gold', R=D); c.hull(b + D @ np.array([0, -5 * k, 0]), drum(1.2 * k, 7.6 * k, 20), 'gold', R=D); c.blob(b + D @ np.array([0, -7.4 * k, 0]), 1.9 * k, 'tar')


def draw(p):
    f, c, T, g = stand(p, SIZE, 1.04, tip=-20); G = facing(c); q = p['squash']; h = lambda x, y, z=0.: g(x, y * q, z)
    for s in (-1, 1): c.blob(h(6.6 * s, 3, 3), (6, 3.6, 8.4), 'tar', R=T @ rot('y', 10 * s)); c.tube([h(6 * s, 5), h(6 * s, 17)], [5.4], 'livery')
    # a jacket that is wide enough for somebody who has to turn round quickly
    c.new(); [c.blob(h(0, y), (r, 5, r * .78), 'tramy', R=T, new=False) for y in np.arange(17, 40, 2) for r in [np.interp(y, (17, 24, 34, 40), (17.4, 17, 14.6, 11))]]
    for y, r in ((20, 17.6), (28, 16.4)): c.tube([h(r * np.sin(a), y, r * .79 * np.cos(a)) for a in np.linspace(-2, 2, 21)], [1.5], 'glim')
    c.tube([h(0, y, np.interp(y, (13, 24, 40), (14.4, 13.8, 9.4))) for y in (13, 24, 40)], [.9], 'petrol'); c.hull(h(7.6, 34.6, 10.6), slab(2.8, 2.2, .7, .5), 'creamw', R=T)
    c.tube([h(10.6 * np.sin(a), 42 + 1.6 * abs(np.sin(a)), 8.4 * np.cos(a)) for a in np.linspace(-2.7, 2.7, 17)], [3.4], 'petrol')                                                 # the collar is up, there is always a draught in the cab
    D = T @ rot('z', p['tilt']); o = h(0, 56, 1); k = lambda x, y, z=0.: o + D @ np.array([x, y, z], float)
    c.blob(k(0, 1, -2.4), (15.6, 13.4, 13), 'hairb', R=D); [c.tube([k(14 * s, 5, 1 - 5 * u), k(15.6 * s, -4, 1.4 - 5 * u), k(14.4 * s, -11.6, 2 - 5 * u)], [3.4, 3.8, 3.4], 'hairb', new=u == 0) for s in (-1, 1) for u in (0, 1, 2)]; [c.tube([k(14.4 * s + 2 * u, -11.8, 3), k(14.4 * s + 2 * u, -13.8, 3)], [1.3], 'glim', new=u == -1) for s in (-1, 1) for u in (-1, 0, 1)]          # cut straight, and the tips still glow from the alley
    c.blob(k(0, 0, 2), (13, 12.6, 11.6), 'skint', R=D); c.blob(k(0, -4, 5), (11, 8, 9), 'skint', R=D, new=False); c.blob(k(0, -1.8, 14.4), (2.6, 2.1, 1.8), 'skint', R=D)
    [c.tube([k(x, 9.6, 11.2 - .03 * x * x), k(x * 1.04, 5.8, 12.4 - .03 * x * x)], [2.1, 1.5], 'hairb', new=x == -9) for x in np.arange(-9, 9.1, 3)]
    look(c, lambda x, y: k(x, 1 + y, 12.4), 6, p['eyes'], (2.1, 2.9)); snout(c, lambda x, y: k(x, -4 + y, 13.6), p['mouth'], 3.2); [c.mark(k(8.6 * s + i, -3.4, 10), hexc('e8946c'), 6) for s in (-1, 1) for i in (-.5, 0, .5, 1)]
    c.hull(k(0, 13, -1), drum(4.4, 14.4, 24, 16), 'petrol', R=D); c.hull(k(0, 17, -1), drum(1.6, 16, 24, 12), 'petrol', R=D); c.hull(k(0, 9.8, 9.4), slab(10.4, 1.1, 5.4, 1), 'tar', R=D @ rot('x', 14)); c.tube([k(14.6 * np.sin(a), 10.8, -1 + 14.6 * np.cos(a)) for a in np.linspace(-1.7, 1.7, 17)], [1.1], 'gold')
    c.hull(k(0, 15, 15.4), disc(1.6, 4.6, 16), 'silver', R=D @ rot('y', 90)); c.hull(k(0, 15, 17), disc(1, 3.5, 16), 'headl' if p['lit'] else 'silver', R=D @ rot('y', 90))
    if p['wool']:                                                    # Aunt Winter was here
        c.new(); [c.blob(h(0, y), (r_, 4, r_ * .8), 'mustard', R=T, new=False) for y in np.arange(5, 44, 1.6) for r_ in [np.interp(y, (4, 12, 34, 44), (25, 23, 19, 13))]]; c.tube([h(np.interp(y, (4, 12, 34, 44), (25, 23, 19, 13)) * np.sin(.4 - .012 * y), y, .82 * np.interp(y, (4, 12, 34, 44), (25, 23, 19, 13)) * np.cos(.4 - .012 * y)) for y in (6, 16, 28, 42)], [2.2], 'creamw'); [c.tube([h(np.interp(y, (4, 12, 34, 44), (25.4, 23.4, 19.4, 13.4)) * np.sin(a), y, .82 * np.interp(y, (4, 12, 34, 44), (25.4, 23.4, 19.4, 13.4)) * np.cos(a)) for a in np.linspace(-1.9, 1.9, 21)], [1.2], 'terra') for y in (12, 22, 32)]
    A = limb(c, G, h(-12, 36, 3), g(*p['la'], 12), (5.2, 4.6), 'tramy', 'petrol', 4.2); B = limb(c, G, h(12, 36, 3), g(*p['lb'], 12), (5.2, 4.6), 'tramy', 'petrol', 4.2)
    if p['bell']: bell_(c, A + G @ np.array([0, 1, 4]), G @ rot('z', p['swing']))
    if p['lit']: c.dot(k(-.6, 15.6, 20), 2, 2, (255, 255, 255))
    return f.finish(MATS, A, A, B)


def frames():
    s = lambda t: np.sin(6.283 * t); F = {'idle': [REST | dict(tilt=1.6 * s(i / 6), squash=1 + .015 * s(i / 6), swing=7 * s(i / 6), phase=i / 6) for i in range(6)]}
    F['talk'] = [REST | dict(mouth=.7 * (i % 2), tilt=-4 * (i % 2), lb=(24, 36 + 4 * (i % 2))) for i in range(4)]
    F['shout'] = [REST | dict(mouth=1., bell=0., la=(-13, 47), lb=(13, 47), tilt=5, lean=4 + 3 * i, eyes='shut') for i in range(2)]                    # through the whole corridor
    F['ring'] = [REST | dict(la=(-38, 58), swing=178 + 24 * (-1) ** i, eyes='glad', mouth=.4) for i in range(2)]
    F['glad'] = [REST | dict(eyes='glad', lb=(24, 46 + 4 * i), squash=1.03 - .04 * i) for i in range(2)]
    F['drive'] = [REST | dict(bell=0., la=(-24, 30 + 2 * i), lb=(-6, 28 - 2 * i), lean=5) for i in range(2)]
    F['tucked'] = [REST | dict(wool=1., bell=0., la=(-6, 26), lb=(6, 26), eyes='open', tilt=-7)]; F['cross'] = [REST | dict(eyes='fierce', la=(-14, 25), lb=(15, 25), swing=0.)]; return F
