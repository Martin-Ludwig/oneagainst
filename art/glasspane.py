"""Glass Pane: a sheet of glass that believes that nobody can see it. It stands very still and holds its breath."""
from nest import *

W, H, OX, OY = SIZE = (152, 138, 80, 12)
MATS = NEST | {'glassn': (R('5c9cb8', '90ccdc', 'c4ecf0', 'ecfcfc', 'ffffff'), .6, .02), 'glasse': (R('28586c', '408c9c', '7cc4c8'), .5, .02), 'shinen': (R('f4ffff', 'ffffff'), 0, 0)}
REST = BASE | dict(lean=0, la=(-31, 42), ra=(32, 42), step=0., puff=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-26); st = p['step']; D = T @ rot('z', p['lean']); k = lambda x, y, z=0.: g(0, 9) + D @ np.array([x, y * p['squash'], z], float)
    for s in (-1, 1): b = g(12 * s + 7 * st * s, 3 + 5 * max(0, st * s), 3); c.tube([k(12 * s, 4), b], [2.8], 'glasse'); c.blob(b + T @ np.array([-3, 0, 1]), (7.4, 3.4, 5), 'inkn')
    c.hull(k(0, 44), slab(26, 42, 2.4, .6), 'glasse', R=D); c.hull(k(0, 44, 1.4), slab(24, 40, 2, .4), 'glassn', R=D)
    for x, w in ((-10, 2.6), (-3, 1.2), (15, 1.8)): c.tube([k(x - 7, 60 if x < 10 else 14, 3.8), k(x + 7 if x < 10 else x + 5, 82 if x < 10 else 34, 3.8)], [w], 'shinen')
    h = lambda x, y: k(-2 + x, 46 + y, 4.2); look(c, h, p, 0, 2, 3.1, 11.4, .5); lips(c, h, p, 0, -8, 2.6); [c.blob(h((12 + 2 * p['puff']) * s, -5), (4 + 2 * p['puff'], 2.6 + 2 * p['puff'], 1), 'blush') for s in (-1, 1)]
    for s, e in ((-1, g(*p['la'], 14)), (1, g(*p['ra'], 8))): ends(c, k(25 * s, 48, 1), e, 'glasse', (3, 2.6, 2.4), 'papern', 4.8)
    if p['sleep'] >= 0: sleepy(c, k(34, 84, 4), p['sleep'])
    return f.finish(MATS, g(*p['la'], 14), g(*p['ra'], 8), h(0, 0))


def frames():
    s = lambda t: np.sin(6.283 * t)
    F = acts(REST, dict(la=(-20, 72), lean=-9, eyes='fierce', pos=(8, 0, 0)), dict(la=(-56, 48), lean=11, eyes='fierce', pos=(-16, 0, 0), step=1.), dict(la=(-34, 96), ra=(34, 96), lean=-9, eyes='fierce', mouth=.7), dict(la=(-54, 32), ra=(16, 66), lean=18, eyes='shut', mouth=1., pos=(-22, 0, 0), step=1.), dict(lean=-13, eyes='shut'), (dict(la=(-14, 48), ra=(14, 48), eyes='shut'), dict(la=(-7, 54), ra=(7, 54), eyes='glad')), dict(lean=-13, squash=.9, eyes='shut', la=(-30, 16), ra=(32, 14)), lambda t: dict(puff=.5 + .5 * s(t)))
    F['hides'] = [REST | dict(puff=1., eyes='shut', la=(-25, 34), ra=(25, 34))]; return F
