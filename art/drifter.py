"""Drifter: a jellyfish that only came for a moment. It has never put its suitcase down, and that was nine years ago."""
from guffaw import *
from raster import mix

MATS = FAIR | {'bell': (R('6c4c9c', 'a07ccc', 'd0b0ec', 'f0dcfc', 'ffffff'), .5, .1), 'bell2': (R('4c5cac', '7c94dc', 'b0ccf8', 'e0f0ff', 'ffffff'), .5, .1), 'jelly': (R('8c5c9c', 'cc90c4', 'f4c4dc', 'ffecf4'), .3, .08), 'case': (R('4c2418', '84482c', 'b87440', 'e4a868', 'fcdca4'), .3, .05), 'strap': (R('241c30', '483848', '706070'), .3, .03), 'lock': (R('8c5c10', 'd8a028', 'fcdc70', 'fffce0'), .9, .1), 'crust': (R('6c747c', 'a4acb0', 'd8dcd8', 'ffffff'), .1, .06), 'moss_': (R('1c4c40', '3c8860', '7cc484', 'c8f0a8'), .1, .06), 'plush': (R('2c5c5c', '4c9488', '8cd0b4', 'd4f8dc'), .05, .08), 'pot': (R('6c3428', 'b05c3c', 'e49460', 'fccc98'), .2, .06)}
SIZE = W, H, OX, OY = 208, 176, 104, 12
REST = BASE | dict(fly=0., puff=0., handN=(30, 32, 20), handF=(16, 22, -26), lean=0, big=0., swing=0.)


def suitcase(c, q, t, sw):
    """It is packed. Meanwhile somebody lives on it."""
    T = rot('y', 24) @ rot('z', 10 * sw + 4 * np.sin(t)); g = lambda x, y, z=0.: q + T @ np.array([x, y, z], float)
    c.tube(bezier([g(-3.6, -3.6), g(-3, 1), g(3, 1), g(3.6, -3.6)], 9), [1.2], 'strap'); c.hull(g(0, -13), slab(12.4, 8.8, 4.6, 2), 'case', R=T)
    for x in (-7, 7): c.hull(g(x, -13), slab(1.3, 9.2, 5, .5), 'strap', R=T); c.hull(g(x, -8.6, 5), slab(1.7, 1.6, .7, .3), 'lock', R=T)
    c.hull(g(0, -8.6, 4.9), slab(2, 1.6, .5, .3), 'lock', R=T); c.hull(g(0.4, -15.4, 4.9), slab(3.4, 2.6, .3, .2), 'cream', R=T @ rot('z', 9)); c.hull(g(-10.4, -17, 4.9), slab(1.6, 1.6, .3, .2), 'bell2', R=T)                                     # stickers of places that it has not seen
    for x, y, r in ((10, -5.4, 2.2), (12, -8, 1.7), (7.4, -4.4, 1.5), (-11, -20, 1.9), (-8.6, -21.6, 1.5)): c.hull(g(x, y, 2.4), drum(r, r, 8, r * .5), 'crust', R=T); c.blob(g(x, y + r, 2.4), r * .42, 'void')
    for x in (-10, -7, 9): c.tube(bezier([g(x, -21.4, 1), g(x + 1, -26 - 1.4 * np.sin(t + x), 1), g(x - 1, -29 + np.sin(t + x), 1)], 7), [1.3, 1, .4], 'moss_')


def draw(p):
    f = Figure(p, SIZE, 1.16 + .12 * p['big'], yaw=30, pitch=4); c, at = f.c, f.at; K = facing(c); t = p['phase'] * 6.283; V_ = lambda *v: np.array(v, float); y0 = 43 + p['fly'] + 1.8 * np.sin(t); u = 1 + .1 * np.sin(t) + .3 * p['puff']
    top = f.o + V_(0, y0, 0); T = f.T; g = lambda x, y, z=0.: top + T @ np.array([x, y, z], float); W_ = 19 * u; H_ = 21 / u ** .7
    # the bell, one gore beside the other
    n = 16
    for i in range(n):
        a = i / n * 6.283 + .1; w = .4 * np.sin(4 * a + t); L = [g(W_ * np.cos(e) * np.cos(a) * (1 + .05 * w), H_ * np.sin(e), W_ * np.cos(e) * np.sin(a) * (1 + .05 * w)) for e in np.linspace(1.5, -.06, 9)]; c.tube(L, [1.4, 3, 4.2, 4.8, 4.4], ('bell', 'bell2')[i % 2], new=False)
        c.blob(g(W_ * 1.04 * np.cos(a), -3.4 - .9 * np.sin(t + i), W_ * 1.04 * np.sin(a)), (3.6, 3.6, 3.6), ('bell2', 'jelly')[i % 2], new=i % 2 == 0)
    c.blob(g(0, H_ * .44), (W_ * .84, H_ * .56, W_ * .84), 'bell')
    for a in np.arange(5) * 1.257 + .5: c.blob(g(W_ * .56 * np.cos(a), H_ * .9, W_ * .56 * np.sin(a)), (3, 1.6, 3), 'jelly')
    # the face of somebody who is about to leave
    for s in (-1, 1):
        a = -.05 + .30 * s; q = g((W_ + 3.9) * np.cos(a), 4.6, (W_ + 3.9) * np.sin(a))
        if p['eyes'] == 'shut': stamp(c, q, ['#   #', ' ### '], 6)
        else: c.blob(q, (1.8, 3.6, 3.3), 'white', R=T @ rot('y', -np.degrees(a))); stamp(c, q + K[:, 2] * 1.4 + K[:, 0] * .8, ['##', '##', '##'], 6); p['eyes'] != 'fierce' and c.blob(q + V_(-.2, 2.4, 0), (2.2, 1.9, 3.7), 'bell2', R=T @ rot('y', -np.degrees(a)))
        c.blob(g((W_ + 3.6) * np.cos(a * 1.9), -.4, (W_ + 3.6) * np.sin(a * 1.9)), (.9, 1.1, 1.8), 'jelly')
    m = p['mouth']; c.blob(g(W_ + 4.4, -.6 - m, 0), (1, .9 + 1.6 * m, 1.6 + .6 * m), 'void')
    # what hangs down: eight thin ones and four with frills
    slip = []
    for i in range(12):
        a = i / 12 * 6.283 + .2; r = 13 if i % 3 else 5; l = (24 if i % 3 else 31) + 3 * np.sin(i * 2.3); q = g(r * np.cos(a), -2, r * np.sin(a)); L = [q + V_(-9 * p['sway'] * v * v - 3 * p['swing'] * v + 2.6 * np.sin(5 * v - t + i) * v, -l * v, 2.4 * np.cos(4 * v - t + i) * v) for v in np.linspace(0, 1, 12)]
        L = [np.maximum(q_, (-1e9, 1.2 + .4 * (i % 3), -1e9)) for q_ in L]
        if i % 3: c.tube(L, [1.7, 1.4, .7], ('bell2', 'bell')[i % 2], new=True); slip.append(L[-1])
        else: [c.blob(q_ + V_(0, 0, 1.4 * (-1) ** j), 3.1 - .13 * j, ('jelly', 'bell')[j % 2], new=j % 2 == 0) for j, q_ in enumerate(L[1:])]
    # two arms: one says goodbye, one holds the luggage
    far = V_(*p['handF']) + f.o + (0, .5 * p['fly'], 0); near = V_(*p['handN']) + f.o + (0, .5 * p['fly'], 0)
    for s, h in ((-1, far), (1, near)): a = g(7, -1, 13 * s); L = bezier([a, (a + h) / 2 + V_(-1, -9, 6 * s), h], 11); c.tube(L, [2.6, 2.2, 1.8], 'jelly', new=True); d = L[-1] - L[-3]; d /= np.linalg.norm(d); c.blob(h + d * 1.2, 2.6, 'jelly'); [c.dot(L[j] + K[:, 2] * 2.6, 1, 1, hexc('fff4fc')) for j in (4, 6, 8)]
    suitcase(c, far - (0, 1, 0), t, p['swing'])
    # its ticket sticks in the brim, it was for the very same day
    a = .95; q = g((W_ + 3) * np.cos(a), 5, (W_ + 3) * np.sin(a)); R_ = T @ rot('y', -54) @ rot('x', 14); c.hull(q, slab(.6, 5, 3, .2), 'cream', R=R_); [c.mark(q + R_ @ np.array([1, y, z]), hexc('a06c84'), 3) for y in (2.4, 0, -2.4) for z in (-1, 0, 1)]
    if p['big']:                                             # the longest visit has moved in by now, except for the suitcase
        q = g(-2, H_ + 2.4); c.hull(q + (0, 3, 0), drum(3.4, 3.4, 12, 4.8), 'pot'); c.hull(q + (0, 6.4, 0), drum(.8, 5.4, 12), 'pot'); [c.tube(bezier([q + (0, 7, 0), q + (4 * np.cos(v), 15, 4 * np.sin(v)), q + (10 * np.cos(v), 15 + 3 * np.sin(3 * v), 10 * np.sin(v))], 7), [1.6, 2, .5], 'moss_', new=True) for v in np.arange(7) * .9]
        for i, q in enumerate((slip[0], slip[1])): c.blob(q + (2, .6, 0), (5.4, 2.6, 3.4), 'plush'); c.blob(q + (5, 2.6, 0), (2.6, 2.2, 2.8), 'cream')
    if p['glow'] > 0: [c.blob(at((28 * np.cos(q), 40 + 14 * np.sin(2 * q), 28 * np.sin(q))), 1.5, 'spark') for q in np.arange(7) * .8976 + p['glow']]
    if p['sleep'] >= 0: sleepy(c, g(8, 24), p['sleep'])
    return f.finish(MATS, near, near + (6, 0, 0), far)


def frames():
    s = lambda t: np.sin(6.283 * t); I = [REST | dict(phase=i / 6, handN=(30, 34 + 3 * s(i / 6), 20), handF=(16, 22 + s(i / 6 + .2), -26)) for i in range(6)]; first = I[0]; F = dict(idle=I)
    go = lambda a, ks=(.4, .8, 1): [mix(first, a, k) for k in ks]; back = lambda b: [mix(b, first, .5), mix(b, first, .85)]
    a = REST | dict(handN=(26, 46, 16), handF=(-26, 34, -20), lean=-10, pos=(-4, 0, 0), swing=-3, eyes='fierce'); b = REST | dict(handN=(-4, 36, 28), handF=(46, 36, -4), lean=14, pos=(12, 0, 0), swing=4., eyes='fierce', sway=.8, mouth=.6); F['wind'] = go(a); F['slash'] = [b, b | dict(handF=(44, 46, -2), swing=5.)] + back(b)                  # the suitcase
    a = REST | dict(handN=(-6, 40, 26), lean=-8, puff=.8); b = REST | dict(handN=(52, 36, 4), lean=12, pos=(8, 2, 0), puff=-.4, sway=.8, mouth=.6, eyes='fierce'); F['draw'] = go(a); F['stab'] = [b, b | dict(handN=(49, 33, 4))] + back(b)
    g = REST | dict(fly=6., puff=.7, eyes='shut', handN=(20, 56, 18)); F['gather'] = [mix(first, g, k) | dict(eyes='shut', glow=q) for k, q in ((.4, 0), (.8, .3), (1, .7), (1, 1))]; F['cast'] = F['stab']
    r = REST | dict(fly=14., puff=1., handN=(10, 72, 24), lean=-10, pos=(-6, 0, 0)); F['raise'] = [mix(first, r, k) | dict(glow=q) for k, q in ((.35, 0), (.65, .3), (.9, .7), (1, 1.2))]; x = REST | dict(pos=(16, 0, 0), fly=-10., puff=1.2, lean=18, handN=(42, 24, 20), handF=(40, 30, -20), eyes='fierce', mouth=1.); F['final'] = [REST | dict(pos=(6, 0, 0), fly=20., puff=-.3, handN=(20, 60, 20))] + [x, x | dict(puff=1.4)] + back(x)
    h = REST | dict(handN=(10, 54, 30), handF=(4, 30, -30), lean=-20, pos=(-8, 0, 0), eyes='shut', sway=-1., swing=-3); F['hurt'] = [h, mix(h, first, .5) | dict(eyes='shut')]
    d = REST | dict(fly=-27., puff=.9, eyes='shut', handN=(32, 5, 26), handF=(30, 37, -24), sway=1.); F['down'] = [mix(h, d, .5) | dict(eyes='shut'), d, d | dict(sleep=.1), d | dict(sleep=.45)]; return F
