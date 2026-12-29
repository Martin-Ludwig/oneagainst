"""Night Porter: a raccoon in a uniform without a speck. He washes his hands before he catches anybody, and his lantern shines on clean stairs only."""
from nest import *

W, H, OX, OY = SIZE = (160, 146, 82, 12)
MATS = NEST | {'racc': (R('343850', '5c6078', '8c90a8', 'bcc0d0', 'e4e8f0'), .05, .07), 'racw': (R('9894a8', 'd0ccd4', 'f4f0ec', 'ffffff'), .05, .06), 'rack': (R('10101e', '1c1c30', '30304a'), .1, .03), 'uni': (R('142040', '20346c', '34549c', '6484c4', 'a8c0e4'), .25, .03), 'glowp': (R('d89828', 'fcd860', 'fff4b0', 'ffffff'), .1, .0)}
REST = BASE | dict(lean=0, la=(-32, 48), ra=(27, 36), step=0., lamp=0., tilt=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-20); st = p['step']; D = T @ rot('z', p['lean']); k = lambda x, y, z=0.: g(0, 0) + D @ np.array([x, y * p['squash'], z], float)
    P = [k(12, 24, -8), k(30, 22, -12), k(42, 36, -12), k(40, 52, -10)]; B_ = bezier(P, 13); [c.tube([B_[i], B_[i + 1]], [7.4 - .3 * i], ('rack', 'racc')[(i // 2) % 2], new=i == 0) for i in range(12)]                                        # the striped tail
    for s in (-1, 1): b = g(8 * s + 7 * st * s, 3 + 5 * max(0, st * s), 5 * s); c.tube([k(7 * s, 22, 4 * s), b + T @ np.array([1, 3, 0])], [6, 5], 'uni'); c.blob(b + T @ np.array([-3, 0, 1]), (8, 3.8, 5.6), 'inkn')
    c.blob(k(0, 36), (18, 20, 16), 'uni', R=D); c.hull(k(0, 26), drum(2.4, 18.6, 24), 'inkn', R=D); c.blob(k(-4, 26, 18), 2.6, 'goldn'); [c.blob(k(-4 + x, y, 15.6), 1.6, 'goldn') for x in (-5, 4) for y in (34, 41, 48)]
    for s in (-1, 1): c.hull(k(15 * s, 50, 2), slab(6.4, 1.8, 6, 1), 'goldn', R=D @ rot('z', -14 * s))
    c.hull(k(0, 54), drum(2.6, 11, 20), 'racw', R=D); n = D @ rot('z', p['nod']); h0 = k(-1, 70); v = lambda x, y, z=0.: h0 + n @ np.array([x, y, z], float)
    c.blob(v(0, 0), (20, 16.4, 16), 'racc', R=n); [c.blob(v(15 * s, 13, -2), (6, 7, 4), 'racc', R=n) for s in (-1, 1)]; [c.blob(v(15 * s, 12.6, 1), (3.4, 4.2, 2), 'rack', R=n) for s in (-1, 1)]
    [c.blob(v(-2 + 8.4 * s, 1, 10), (8.4, 6.4, 6), 'rack', R=n @ rot('z', -20 * s)) for s in (-1, 1)]; c.blob(v(-4, -7, 11), (9, 6, 8), 'racw', R=n); c.blob(v(-6, -4.6, 19), (3, 2.2, 2), 'inkn'); [c.tube([v(-14 + 0, 8.4, 11), v(-7, 9.6, 14)], [1.8], 'racw'), c.tube([v(3, 9.6, 14), v(11, 8, 11)], [1.8], 'racw')]
    e = p['eyes']; F = facing(c)
    for s in (-1, 1):
        o = v(-2 + 7.4 * s, 1, 17.4)
        if e in ('shut', 'glad'): [c.mark(o + F @ np.array([u, (1.3 - .16 * u * u) * (1 if e == 'glad' else -1), 1.5]), hexc('f4f4fc'), 13) for u in np.arange(-3, 3.1, .3)]
        else: r = 3.4 if e == 'wide' else 2.9; [c.mark(o + F @ np.array([u, w, 1.5]), hexc('fcfcff') if np.hypot(u + .5, w) > 1.6 else INK, 13) for u in np.arange(-r, r + .1, .35) for w in np.arange(-r, r + .1, .35) if np.hypot(u, w) <= r and (e != 'fierce' or w < 1.2 + .5 * u * s)]
    lips(c, lambda x, y: v(-6 + x, -9 + y, 19), p, 0, 0, 2.4)
    Q = n @ rot('z', p['tilt'] + 6); o = v(2, 14); q = lambda x, y, z=0.: o + Q @ np.array([x, y, z], float); c.hull(q(0, 2), drum(4, 13, 22), 'uni', R=Q); c.hull(q(0, 8), drum(3.4, 17, 24, 13), 'uni', R=Q); c.hull(q(0, -.4), drum(1.6, 13.8, 22), 'goldn', R=Q); c.hull(q(-8, -2, 5), slab(9, 1.4, 9, 3), 'inkn', R=Q @ rot('z', 10)); c.blob(q(-4, 5, 13), 2.6, 'goldn')
    a, b = g(*p['la'], 17), g(*p['ra'], 13); [ends(c, k(14 * s, 47, 5), e_, 'uni', (5.4, 4.6, 4), 'papern', 4.8) for s, e_ in ((-1, a), (1, b))]
    L = T @ rot('z', 16 * p['lamp']); l = lambda x, y, z=0.: a + T @ np.array([-2, -2, 4]) + L @ np.array([x, y, z], float); c.tube([l(-6, -8), l(-4, 0), l(4, 0), l(6, -8)], [1.1], 'goldn'); c.hull(l(0, -10), drum(2.6, 8, 18, 4), 'goldn', R=L); c.hull(l(0, -19), drum(7, 6.4, 18), 'glowp', R=L); [c.tube([l(x, -12, 5.4), l(x, -26, 5.4)], [1], 'goldn') for x in (-4.4, 4.4)]; c.hull(l(0, -27), drum(1.8, 8.4, 18), 'goldn', R=L)
    if p['sleep'] >= 0: sleepy(c, v(24, 12, 4), p['sleep'])
    return f.finish(MATS, a, b, v(0, 0, 14))


def frames():
    s = lambda t: np.sin(6.283 * t)
    F = acts(REST, dict(la=(-18, 72), lean=-8, eyes='fierce', pos=(8, 0, 0), lamp=1.), dict(la=(-54, 48), lean=10, eyes='fierce', pos=(-18, 0, 0), step=1., lamp=-1.6), dict(la=(-26, 88), ra=(28, 80), lean=-8, eyes='fierce', mouth=.6, lamp=1.), dict(la=(-54, 44), ra=(12, 60), lean=15, eyes='shut', mouth=1., pos=(-24, 0, 0), step=1., lamp=-2., tilt=8), dict(lean=-11, eyes='shut', tilt=-12, lamp=1.4), (dict(la=(-14, 46), ra=(12, 46), eyes='shut'), dict(la=(-8, 50), ra=(6, 50), eyes='glad')), dict(lean=-6, squash=.84, nod=14, eyes='shut', la=(-30, 32), ra=(26, 16), tilt=-14), lambda t: dict(lamp=.5 * s(t), lean=.8 * s(t)))
    F['snores'] = [REST | dict(eyes='shut', nod=12 + 2 * s(i / 4), sleep=i / 4, lean=-3, lamp=.2 * s(i / 4)) for i in range(4)]; return F
