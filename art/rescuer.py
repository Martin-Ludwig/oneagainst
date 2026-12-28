"""The Rescuer: a rug with a barrel. It digs everybody out of the snow, and whoever is not in it yet gets buried first."""
from mountain import *

W, H, OX, OY = SIZE = (330, 200, 172, 14)
MATS = HUSH
REST = BASE | dict(lean=0, ears=0., head=(-34, 40), tilt=0., paw=(-20, 0), paw2=(-31, 0), flat=0., wag=0., worry=.6, tongue=0., snowy=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1.26, tip=-20); fl = p['flat']; up = 27 - 16 * fl; h = lambda x, y, z=0.: g(x, y, z); q = p['squash']
    # tail, hind legs, body: one long heap of fur
    t = p['wag']; c.tube(bezier([h(36, up + 6, -4), h(52, up + 10 + 6 * t, -8), h(58, up + 26 + 8 * t, -6), h(50 + 6 * t, up + 36, -4)], 11), [6, 7.4, 6, 2], 'dogw')
    if fl < .6:
        for x, z in ((27, -11), (-14, -12)): c.tube([h(x, up, z), h(x + 1, 6, z)], [8, 6.4], 'dogw'); c.blob(h(x - 2, 3.6, z + 2), (8, 4, 6.4), 'dogw', new=False)
    c.blob(h(26, up + 2, 0), (21 + 6 * fl, 18 - 5 * fl, 19 + 5 * fl), 'dogw', R=T); shag(c, h(26, up + 2, 4), T, (21, 17 - 4 * fl, 16), 'dogw', 9, 3, 7 - 3 * fl, w=4.6)
    c.blob(h(3, up + 5, 0), (28, 19 - 5 * fl, 20 + 4 * fl), 'dogb', R=T); c.blob(h(-14, up + 6, 1), (20, 19 - 4 * fl, 19), 'dogw', R=T); shag(c, h(-2, up + 4, 6), T, (28, 17 - 4 * fl, 15), 'dogw', 10, 5, 8 - 4 * fl, w=5.)
    x, y = (24, 0) if fl < .6 else (38, 0); c.tube([h(25, up, 12), h(x, 6, 14)], [8.4, 7], 'dogw'); c.blob(h(x - 3, 4, 17), (9, 4.4, 7), 'dogw', new=False); [c.mark(h(x - 8 + 3 * i, 3.6, 24), -2, 4) for i in range(3)]
    B = h(p['paw2'][0], 5 + p['paw2'][1], -11); c.tube([h(-20, up + 2, -10), B], [8, 6.4], 'dogw'); c.blob(B + (0, -1, 2), (8.4, 4.6, 6.6), 'dogw', new=False)
    # the head hangs low, with ears like dishcloths
    hx_, hy = p['head']; o = g(hx_, hy + 6 - 10 * fl, 12); D = T @ rot('z', p['tilt']); k = lambda x, y, z=0.: o + D @ np.array([x, y, z], float)
    e = p['ears']
    def ear(s, z): a = k(14 * s, 11, z); P = [a, a + D @ np.array([s * (9 - 2 * e), 4 + 7 * e, 1]), a + D @ np.array([s * (12 - 3 * e), -10 + 26 * e, 3]), a + D @ np.array([s * (9 - 1 * e), -21 + 43 * e, 4])]; c.tube(bezier(P, 11), [5.4, 7, 7.4, 5], 'dogb')
    ear(-1, -4); ear(1, -4)
    c.blob(k(0, 6, 0), (19, 16.4, 15), 'dogb', R=D); c.blob(k(0, 8, 4.4), (7, 15.4, 12.4), 'dogw', R=D, new=False); shag(c, k(0, 0, 2), D, (17, 12, 12), 'dogb', 8, 8, 6, (-3.1, 0.))
    for s in (-1, 1): c.blob(k(6.4 * s, -5.6, 11), (8.4, 7.6, 8.4), 'dogw', R=D, new=s < 0)                                            # two heavy lips
    if p['mouth'] > .3: c.blob(k(0, -11 - 2 * p['mouth'], 12), (5.4, 3 + 3 * p['mouth'], 5), 'nose', R=D)
    if p['tongue'] > 0 or p['mouth'] > .3: c.tube([k(1, -10, 16), k(2, -16, 18), k(2.4, -20, 17)], [2.8, 3.2, 2.6], 'plum')
    c.blob(k(0, -.4, 18.6), (5.4, 4, 3.4), 'nose', R=D); [c.mark(k(-1.6 + i * .4, 1.4, 22), WHITE, 4) for i in range(3)]
    look(c, lambda x, y: k(x, 7.6 + y, 15), 9, p['eyes'], (2.2, 3), worry=p['worry'])
    # what everybody knows it by
    b = k(0, -20 + 3 * fl, 13); G = D @ rot('z', 3 * np.sin(p['phase'] * 6.283)); c.tube([k(-15, -5, 4), k(-8, -13, 13), k(8, -13, 13), k(15, -5, 4)], [2], 'leather')
    c.hull(b, disc(10.4, 7.6, 18), 'planks', R=G); c.hull(b, disc(6, 8.6, 18), 'planks', R=G)
    for x in (-7.6, 7.6): c.hull(b + G @ np.array([x, 0, 0]), disc(1.3, 8.9, 18), 'gold', R=G)
    c.tube([b + G @ np.array([0, -1.6, 8]), b + G @ np.array([0, -4.6, 10])], [1.6], 'gold')
    A = h(p['paw'][0], 5 + p['paw'][1], 17); c.tube([h(-15, up + 1, 12), lerp(h(-15, up + 1, 12), A, .5) + (0, 0, 2), A], [9, 8, 7], 'dogw'); c.blob(A + (0, -1, 2), (9.4, 5, 7.4), 'dogw', new=False); [c.mark(A + facing(c) @ np.array([-5 + 3.4 * i, -2 + u, 9]), -2, 4) for i in range(3) for u in (0, .6, 1.2)]
    if p['snowy'] > 0: flakes(c, lambda x, y, z: g(-36 + x * .7, y, z + 12), 16, 34, p['snowy'])
    if p['sleep'] >= 0: sleepy(c, k(16, 24, 6), p['sleep'])
    return f.finish(MATS, A, A, B)


def frames():
    s = lambda t: np.sin(6.283 * t)
    F = acts(REST, dict(pos=(5, 0, 0), lean=-7, head=(-26, 50), tilt=-8, paw=(-26, 24), eyes='fierce', worry=0.), dict(pos=(-9, 0, 0), lean=6, head=(-44, 34), tilt=8, paw=(-52, 6), eyes='fierce', mouth=1., snowy=.35, worry=0.),
             dict(pos=(-2, 15, 0), lean=-9, head=(-28, 56), tilt=-12, ears=.7, paw=(-44, 26), paw2=(-52, 24), eyes='wide', mouth=.8), dict(pos=(-22, 2, 0), lean=3, head=(-46, 28), tilt=4, flat=1., ears=.35, paw=(-58, 2), paw2=(-66, 2), eyes='shut', mouth=.6, snowy=.6),
             dict(pos=(7, 1, 0), lean=-6, head=(-24, 48), tilt=-18, ears=.4, paw=(-32, 12), eyes='shut', mouth=.6), (dict(paw=(-36, 22), paw2=(-54, 22), eyes='glad', tongue=1.), dict(paw=(-42, 20), paw2=(-48, 20), eyes='glad', tongue=1.)),
             dict(flat=1., head=(-40, 18), tilt=4, paw=(-54, 0), paw2=(-64, 0), eyes='shut', wag=-.8), lambda t: dict(wag=.4 * s(t), head=(-34, 40 + 1.4 * s(t)), tongue=1.))
    F['listen'] = [REST | dict(ears=u, head=(-32, 40 + 8 * u), eyes='wide', worry=1., phase=i / 4) for i, u in enumerate((.4, 1., .9, 1.))]                   # somebody was loud, so somebody is in trouble
    F['cover'] = [REST | dict(pos=(-46 * u, 14 * np.sin(np.pi * u), 0), flat=u, ears=1 - .8 * u, head=(-36 - 4 * u, 42 - 22 * u), paw=(-24 - 32 * u, 14 * (1 - u)), paw2=(-34 - 32 * u, 14 * (1 - u)), eyes='shut' if u == 1 else 'wide', worry=1., snowy=.5 * (u == 1)) for u in (.35, .7, 1.)]
    F['cover'] += [F['cover'][-1] | dict(snowy=0., eyes='glad', worry=.6, wag=w) for w in (.5, -.5)]                          # it lies on top of the one it saves
    F['dig'] = [REST | dict(lean=5, head=(-42, 28), paw=(-46, 4 + 10 * (i % 2)), paw2=(-50, 14 - 10 * (i % 2)), snowy=.25 + .3 * (i % 2), eyes='glad') for i in range(4)]; return F
