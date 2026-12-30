"""The two bells on the ceiling, the number on an empty place, and the three rules of Grandfather Clause as signs. All of them are small signs above the ring."""
from nest import *
from cloakroom import plate_

W, H, OX, OY = SIZE = (56, 56, 28, 6)
MATS = NEST
REST = BASE | dict(what='bell', swing=0., rings=0., stopped=False, n=1, gold=False)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=0); T = facing(c); w = p['what']; k = lambda x, y, z=0.: g(0, 20) + T @ np.array([x, y, z], float)
    if w == 'bell':
        D = T @ rot('z', 24 * p['swing']); o = k(0, 18); b = lambda x, y, z=0.: o + D @ np.array([x, y, z], float); m = 'gemd' if p['stopped'] else 'goldn'; c.tube([k(0, 24), b(0, -3)], [1.6], 'silvern'); c.blob(b(0, -10), (8.4, 8.4, 8.4), m, R=D); c.hull(b(0, -18), drum(4.4, 12.4, 24, 8.4), m, R=D); c.hull(b(0, -23), drum(1.4, 14, 24), m, R=D); c.blob(b(3 * p['swing'], -26), 3.2, 'golds')
        if p['rings']: [c.tube([k(s * (16 + 2 * i), 4 + 7 * i), k(s * (19 + 2.6 * i), 0 + 6 * i), k(s * (16 + 2 * i), -5 + 5 * i)], [1.4], 'gunp') for s in (-1, 1) for i in (0, 1)]
        if p['stopped']: c.tube([k(-13, -1, 13), k(13, -1, 13)], [3.6], 'flannell'); c.blob(k(0, -1, 16), 4.4, 'papern')           # a cloth has been tied round it
    if w == 'tag': plate_(c, k(0, 0), T, '9', 17); c.blob(k(0, 13.4, 2), 2, 'inkn')
    if w == 'rule':
        c.hull(k(0, 0, -2), slab(20, 17, 2, 3), 'golds', R=T); c.hull(k(0, 0, -.6), slab(17.6, 14.6, 2, 2.4), 'goldn' if p['gold'] else 'papern', R=T); a, b, z = k(-9, 0, 3), k(8, 0, 3), k(-1, 0, 3); c.tube([k(-3, 0, 3), k(1, 0, 3)], [1.3], 'inkn')
        if p['n'] == 1: c.blob(a, (3.4, 3.4, 1.6), 'gem'); c.blob(b, (7.4, 7.4, 2), 'gunp' if not p['gold'] else 'papern')                                       # a big one after a small one
        if p['n'] == 2: c.blob(a, (6.4, 6.4, 1.8), 'silvern'); c.blob(k(-9, 0, 5), (2.4, 2.4, 1.4), 'goldn'); c.blob(b, (3.6, 3.6, 1.6), 'gem')                      # a small one after her shield
        if p['n'] == 3: c.blob(a, (6.4, 6.4, 1.8), 'hairn'); c.blob(b, (6.4, 6.4, 1.8), 'goldn')                                    # one after the other
    return f.finish(MATS, k(0, 0), k(0, 0), k(0, 0))


def frames():
    F = dict(idle=[REST], rings=[REST | dict(swing=v, rings=1.) for v in (-1., .6, -.4, .8)], stopped=[REST | dict(stopped=True)], tag=[REST | dict(what='tag')])
    for n in (1, 2, 3): F[f'rule{n}'] = [REST | dict(what='rule', n=n)]; F[f'rule{n}_gold'] = [REST | dict(what='rule', n=n, gold=True)]
    return F
