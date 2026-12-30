"""Emil: a dormouse that fits into a soup cup, in a nightgown that is far too large. He never sits down properly, only
on the edge, and draws in his head as if somebody were about to push him."""
from depot import *

MATS = STORE
SIZE = W, H, OX, OY = 96, 92, 48, 12
REST = BASE | dict(handN=(9, 11, 5), handF=(9, 12, -5), lean=4, stand=0., tear=0., card=0.)


def body(c, o, T, p, k=1.):
    """o: the edge he sits on. Hands are measured from there."""
    q = lambda v: np.array(o, float) + T @ (np.array(v, float) * k); t = p['phase'] * 6.283; duck = 1.2 * np.sin(t); up = p.get('stand', 0) * 9; b = lambda *r: tuple(np.array(r) * k)
    tail = bezier([q((-6, 3 + up, 0)), q((-19, 1, 3)), q((-24, 14, 5)), q((-15, 25 + duck, 6)), q((-9, 19, 7))], 9); c.tube(tail, [2.4 * k, 4.6 * k, 6.4 * k, 6.6 * k, 4 * k], 'dorm')       # a bushy tail, the only thing about him that is large
    for s in (-1, 1): c.tube([q((3, 3 + up, 3.4 * s)), q((8 - up * .5, 1 + up * .4, 3.8 * s)), q((9 - up * .7, -5 + up * .2, 3.8 * s))], [2.4 * k, 1.8 * k, 1.5 * k], 'dorm'); c.blob(q((10.4 - up * .7, -6 + up * .2, 3.8 * s)), b(3.4, 1.4, 2), 'rose')
    for i in range(6): u = i / 5; c.blob(q((-1 + .6 * np.sin(i), 2 + up * (1 - u) * .4 + (11 + up) * u, 0)), b(9.6 - 4.2 * u, 3, 10 - 4 * u), 'gown', new=i in (0,))
    for a in np.linspace(-1.3, 1.3, 7): c.blob(q((8.6 * np.cos(a), .8, 9.4 * np.sin(a))), b(2.6, 2, 2.6), 'gown', new=a < -1.2)          # a hem that has too much cloth
    for y in (6, 9.6): c.mark(q((8.4 - .3 * y, y + up * .5, 0)), hexc('5c74a0'))
    for y0 in (4, 8): c.mark(q((3, y0 + up * .5, 9 - y0 * .3)), -1); c.mark(q((5, y0 + 1 + up * .5, 8 - y0 * .3)), -1)
    F = T @ rot('y', -16 + p['turn']) @ rot('z', -p['nod']); h = lambda v: q((2, 18.6 + up + duck * .3, 0)) + F @ (np.array(v, float) * k)
    c.blob(q((1, 13.4 + up, 0)), b(6, 2.4, 6.4), 'white')                                                                      # the collar reaches his chin
    c.blob(h((0, 0, 0)), b(8.4, 7.4, 8.8), 'dorm', R=F); c.blob(h((6, -2.6, 0)), b(5, 3.8, 5.4), 'cream', R=F); c.blob(h((11, -1.4, 0)), b(1.4, 1.3, 1.6), 'rose')
    droop = 0 if p['eyes'] != 'shut' else 3
    for s in (-1, 1):
        c.blob(h((-3, 7.4 - droop * .5, 7.6 * s)), b(2.4, 5.4 * p.get('ears', 1.), 5.4 * p.get('ears', 1.)), 'dorm', R=F @ rot('x', -10 * s)); c.blob(h((-1.2, 7.2 - droop * .5, 7.8 * s)), b(1.6, 3.6 * p.get('ears', 1.), 3.8 * p.get('ears', 1.)), 'rose', R=F @ rot('x', -10 * s))
        e = h((6.6, 1.6, 4.4 * s)); m = max(int(round(3 * k)), 2)                                                              # eyes of somebody who is awake at night
        if p['eyes'] == 'shut': c.dot(e, m + 1, 1, INK, dy=1)
        else: c.dot(e, m, m + 2, INK); c.dot(e, 1, 1, hexc('ffffff'), dx=-1, dy=-1); c.dot(e, 1, 1, hexc('8c6484'), dy=m // 2)
        c.tube([h((9, -2.6, 3 * s)), h((9, -2, 11 * s))], [.35], 'soot'); c.tube([h((8.4, 5.6, 3 * s)), h((7, 4.4, 7.4 * s))], [.6], 'edge')
    c.dot(h((11, -4.8, 0)), 1 + int(p['mouth'] > .3), 1, INK)
    for s, n in ((-1, 'handF'), (1, 'handN')):                                                                                 # sleeves longer than his arms
        a = q((1, 11.4 + up, 6.4 * s)); e = q(np.array(p[n], float) + (0, up, 0)); m = lerp(a, e, .5) + (0, -1.6 * k, 1.4 * s * k); c.tube([a, m, e], [3 * k, 2.9 * k, 3.2 * k], 'gown'); c.blob(e + T @ (np.array([1.6, .8, 0]) * k), 1.7 * k, 'dorm')
    if p.get('card'): m = q((13, 12 + up, 0)); c.hull(m, slab(.4 * k, 5 * k, 6.4 * k, .1), 'paper', R=T); line(c, m + T @ np.array([.8, 0, -3]) * k, m + T @ np.array([.8, 0, 3]) * k, PEN)


def draw(p):
    """On a stool, on its edge."""
    f = Figure(p, SIZE, 1., yaw=40, pitch=10); c = f.c; o = np.array([4., 15, 0]); st = p['stand']
    if st < .5:
        for x, z in ((-9, -7), (9, -7), (-9, 7), (9, 7)): c.tube([(x * 1.1, 0, z * 1.1), (x * .8, 11, z * .8)], [1.5], 'edge')
        c.hull((0, 12.4, 0), drum(1.8, 12, 16), 'crate')
    else: o = np.array([0., 5.4, 0])
    body(c, o, f.T, p); e = o + (10, 11, 0); return f.finish(MATS, e, e, e, ember=GLOW)


def frames():
    at = lambda i=0, **kw: REST | dict(phase=i / 6) | kw
    up = dict(handN=(8, 25, 9), handF=(8, 25, -9), eyes='shut', nod=8, lean=-3)
    return dict(idle=[at(i) for i in range(6)], afraid=[at(i, **up) for i in range(4)], card=[at(i, card=1., handN=(12, 9, 4), handF=(12, 10, -4), nod=6) for i in range(4)], stand=[at(i, stand=1.) for i in range(4)])
