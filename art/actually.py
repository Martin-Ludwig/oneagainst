"""Actually, as her figurehead: carved, painted white and always in the wind, with a forefinger that is right."""
from threeships import *

W, H, OX, OY = SIZE = (222, 206, 118, 12)
MATS = SHIPS
# la: where the hand with the finger is, up: which way the finger points in degrees (90 is up), blow: how high her hood flies, tired: she is out of breath
REST = BASE | dict(lean=0, tilt=6., la=(-38, 104), up=88., lb=(24, 60), blow=0., tired=0., big_=1., turnh=0.)


def finger(c, A, F, up, k=1.):
    """A hand as large as an oar blade, and one finger of it is longer than all others."""
    a = np.radians(up); d = F @ np.array([-np.cos(a) if up < 90 else -np.cos(a), np.sin(a), 0]); n = F @ np.array([np.sin(a), np.cos(a), 0]); z = F[:, 2]; c.tube([A - d * 6 * k, A - d * 1 * k], [6 * k, 6.6 * k], 'gold'); c.blob(A + d * 6 * k, (9 * k, 9 * k, 7 * k), 'maple', R=F)
    c.tube([A + d * 8 * k - n * 5 * k, A + d * 24 * k - n * 5 * k, A + d * 38 * k - n * 4.6 * k], [4.4 * k, 3.9 * k, 3.1 * k], 'maple', new=True); c.tube([A + d * 32 * k - n * 4.8 * k + z * 2.4, A + d * 37 * k - n * 4.6 * k + z * 2.4], [1.7 * k], 'gold')
    for i in range(3): q = A + d * (11 - 1.2 * i) * k + n * (.4 + 4.2 * i) * k + z * 4 * k; c.tube([q, q - d * 6 * k + z * 1.4 * k], [2.8 * k], 'maple')
    c.tube([A + d * 2 * k - n * 6 * k + z * 4, A + d * 7 * k + n * 1 * k + z * 8 * k], [3 * k, 2.6 * k], 'maple'); return A + d * 40 * k


def draw(p):
    f, c, T, g = stand(p, SIZE, 1.04, tip=-20); D = T @ rot('z', p['tilt']); o = g(0, 40 + p['hop']); h = lambda x, y, z=0.: o + D @ np.array([x, y, z], float); b = p['blow']; t = p['phase'] * 6.283; tired = p['tired']
    # the console of the bow on which she stands: a scroll, a needle of white planks, and one of her portholes
    G = lambda x, y, z=0.: f.o * (1, 0, 1) + T @ np.array([x, y, z], float)
    c.hull(G(4, 3, 0), slab(29, 3, 17, 1), 'ink', R=T); c.hull(G(4, 7.4, 0), slab(26, 1.8, 15, .8), 'gold', R=T); c.hull(G(5, 23, 0), slab(20, 14, 13, 3), 'lacquer', R=T); c.hull(G(-14, 24, 0), [((-.55, 0, .83), 10.6), ((-.55, 0, -.83), 10.6), ((1, 0, 0), 6), ((-.62, -.78, 0), 11), ((0, 1, 0), 13.4), ((0, -1, 0), 14)], 'lacquer', R=T, new=False)
    c.hull(G(4, 38, 0), slab(22, 1.4, 14.6, .6), 'gold', R=T); c.tube([G(-20, 38, 4), G(-34, 38, 5), G(-46, 41, 5)], [2.4, 1.8, 1.], 'gold'); q = G(7, 23, 13.4); c.hull(q, coin(1.2, 9), 'gold', R=T); c.hull(q + T[:, 2] * .9, coin(1., 6.8), 'cover', R=T); [c.mark(q + T @ np.array([-3 + i, 1 + i, 2.4]), WHITE, 5) for i in np.arange(0, 3, .4)]
    # carved: a long dress that turns into the wood, without a single scratch
    c.hull(h(0, 12), drum(16, 13, 20, 7.4), 'cover', R=D); [c.tube([h(12.6 * np.sin(a), -3, 12.6 * np.cos(a)), h(7.6 * np.sin(a), 27, 7.6 * np.cos(a))], [1.1], 'lacquer') for a in (-.9, -.3, .3, .9)]; c.hull(h(0, 28), drum(1.8, 8.4, 18), 'gold', R=D)
    c.tube([h(0, 30), h(0, 40), h(0, 48)], [7.4, 9.4, 8.4], 'lacquer'); c.tube([h(-8.6, 48, 3), h(0, 41, 9.6), h(8.6, 48, 3)], [2], 'gold'); c.blob(h(0, 40.4, 10.4), 2.8, 'pencil'); c.tube([h(0, 50), h(0, 58)], [3.4, 3], 'lacquer')
    N = D @ rot('z', p['nod']) @ rot('y', p['turnh']); k = h(0, 69); e_ = lambda x, y, z=0.: k + N @ np.array([x, y, z], float); c.blob(e_(-1, 0), (12, 13.4, 11.6), 'lacquer', R=N); c.tube([e_(-3, -1, 10), e_(-6, -2.4, 12)], [1.6, 1.1], 'lacquer', new=False)
    # over it a hood that is a bow: it cuts the wind, and behind her it runs out into one long point
    w = 2 * np.sin(t); y1 = 14 * b - 17 * tired + w; L = bezier([e_(1, 9, -7), e_(8, 19, -3), e_(22, 18 + y1 * .3, 0), e_(34, 9 + y1 * .7, 0), e_(56, 12 + y1 * 1.3, -2)], 17); c.tube(L, [12, 13, 11, 7.4, 4, .8], 'cover')
    c.tube([e_(12.4 * np.sin(a), 1 + 14 * np.cos(a), 7.4 - 3 * abs(np.sin(a))) for a in np.linspace(-1.9, 1.9, 19)], [2.4], 'lacquer'); c.tube([v + N @ np.array([0, 3 - .16 * i, max(9.6 - .75 * i, .6)]) for i, v in enumerate(L[4:-1])], [1.5, .6], 'lacquer'); c.tube([v + N @ np.array([0, -4 + .3 * i, max(11 - .9 * i, .6)]) for i, v in enumerate(L[4:-3])], [1.2, .5], 'gold')
    c.hull(e_(-1, 17, 9), [((0, 0, z), 1.6) for z in (-1, 1)] + [((np.cos(a), np.sin(a), 0), 3.4) for a in np.arange(4) * 1.5708], 'gold', R=N)
    F = facing(c, 0, 0); E = lambda x, y: e_(x - 2, y - .6, 12.4); eyes(c, E, 5.2, p['eyes'], 1.); smile(c, lambda x, y: E(x, y - 6.4), p['mouth'], 2.4, glum=tired > .4 and p['eyes'] != 'glad')
    if tired > .4: [c.blob(e_(9 + 3 * i, 8 - 6 * i, 11), (1.3, 2, 1), 'glassy') for i in (0, 1)]
    B = g(*p['lb'], 14); a = h(8, 45, 2); c.tube(bezier([a, lerp(a, B, .5) + T @ np.array([9, -3, 2.]), B], 9), [4, 3.4, 2.8], 'lacquer'); c.tube([B - T[:, 1], B + T[:, 1]], [3.6], 'gold'); c.blob(B + T @ np.array([-2, -3, 1.]), 4.4, 'lacquer')
    A = g(*p['la'], 18); a = h(-8, 45, 3); mid = lerp(a, A, .5) + T @ np.array([-3, -9, 4.]); c.tube(bezier([a, mid, A], 11), [4.4, 4, 4.4], 'lacquer'); tip = finger(c, A, T, p['up'], p['big_'])
    if p['sleep'] >= 0: sleepy(c, e_(4, 18, 6), p['sleep'])
    return f.finish(MATS, tip, tip, B)


def frames():
    s = lambda t: np.sin(6.283 * t)
    F = acts(REST, dict(pos=(-3, 0, 0), tilt=-7, la=(-20, 108), up=112., eyes='fierce', blow=.4), dict(pos=(4, 0, 0), tilt=17, la=(-60, 84), up=8., eyes='fierce', mouth=1., blow=1.), dict(pos=(-3, 0, 0), tilt=-11, la=(-24, 124), up=96., lb=(28, 84), eyes='fierce', big_=1.35, blow=.8), dict(pos=(6, 0, 0), tilt=24, la=(-52, 68), up=-24., lb=(26, 74), eyes='fierce', mouth=1., big_=1.35, blow=1.4),
        dict(tilt=-9, la=(-40, 98), up=70., lb=(32, 72), eyes='shut', mouth=1., blow=1.), (dict(la=(-22, 92), lb=(14, 82), eyes='glad'), dict(la=(-12, 92), lb=(4, 84), eyes='glad')), dict(tilt=12, nod=10, la=(-42, 60), up=-30., lb=(22, 48), eyes='shut', tired=1.), lambda t: dict(blow=.25 * s(t), la=(-38, 104 + 1.4 * s(t))))
    F['correct'] = [REST | dict(up=88. + (18, 0, -18, 0)[i], tilt=3, eyes='shut', mouth=(i % 2) * 1., phase=i / 4) for i in range(4)]             # the finger wags
    F['tired'] = [REST | dict(tilt=11, nod=7, tired=1., la=(-40, 82), up=62., mouth=(i % 2) * 1., eyes='open', phase=i / 4, squash=1 - .02 * s(i / 4)) for i in range(4)]; F['alone'] = [REST | dict(tilt=5, nod=9, tired=1., la=(-42, 60), up=18., eyes='wide', phase=i / 4) for i in range(4)]                         # the end of her sentence
    F['soft'] = [REST | dict(tilt=2, tired=0., la=(-30, 66), up=40., big_=.9, eyes='glad', phase=i / 4) for i in range(4)]; return F
