"""Napkin: starched, folded and firmly convinced of being a swan. The plate is its lake."""
from guffaw import *
from raster import mix

MATS = FAIR | {'linen': (R('8088b0', 'b8c0d8', 'e8ecf0', 'fffcf4', 'ffffff'), .05, .08), 'under': (R('5c6494', '8c98bc', 'bcc8dc', 'dce4ec', 'f8f8ff'), .05, .04), 'trimb': (R('1c3c68', '2c5c8c', '4c88b0', '90c4d8'), .05, .05), 'plate': (R('7c84a4', 'b4bcd0', 'e4e8ec', 'ffffff', 'ffffff'), .8, .06), 'gold': FAIR['gold']}
SIZE = W, H, OX, OY = 176, 128, 90, 12
REST = BASE | dict(fan=0., neck=0., reach=0., hopup=0., big=0., lean=0, wrap=0.)


def draw(p):
    """fan: how far it spreads its folds, reach: how far the neck strikes, wrap: it hides in itself."""
    f = Figure(p, SIZE, 1.22 + .2 * p['big'], yaw=38, pitch=12); c, T = f.c, f.T; K = facing(c); t = p['phase'] * 6.283; at = lambda x, y, z=0.: f.o + T @ np.array([x, y * f.q, z], float); w = p['wrap']
    g = f.o * (1, 0 if f.o[1] < 0 else 1, 1); c.hull(g + (0, 1.6, 0), drum(1.2, 20, 26, 15), 'plate'); c.hull(g + (0, 3, 0), drum(.5, 21, 26), 'plate', new=False); c.tube([g + (20.2 * np.cos(a), 3.4, 20.2 * np.sin(a)) for a in np.linspace(0, 6.283, 33)], [.7], 'trimb'); [c.blob(g + (12 * np.cos(a), .4, 9 * np.sin(a)), (2.4, 1.6, 2.4), 'plate') for a in (.7, 2.4, 3.9, 5.5)]
    # the fan behind, pleat by pleat
    n = 9; spread = 62 + 18 * p['fan'] - 44 * w; root = at(-7, 9); rows = []
    for i in range(n):
        a = np.radians(lerp(-spread, spread, i / (n - 1))); l = (25 + 5 * np.cos(a) + 4 * p['fan']) * (1 - .1 * w); d = T @ np.array([-.40 - .06 * np.sin(t), np.cos(a), np.sin(a)]); tip = root + d * l; rows.append((tip, a))
        nx = np.radians(lerp(-spread, spread, (i + 1) / (n - 1))); d2 = T @ np.array([-.40, np.cos((a + nx) / 2), np.sin((a + nx) / 2)]); val = root + d2 * (l - 5) + T @ np.array([3.4, 0, 0])
        if i < n - 1: nt = root + T @ np.array([-.40, np.cos(nx), np.sin(nx)]) * (25 + 5 * np.cos(nx) + 4 * p['fan']) * (1 - .1 * w); c.poly([root, tip, val], 'linen', normal=T @ np.array([1, .5, -.7])); c.poly([root, val, nt], 'under', normal=T @ np.array([1, .3, .8])); c.tube([tip, val], [.8], 'trimb'); c.tube([val, nt], [.8], 'trimb')
    # the body: a boat out of cloth with one corner that lies over the other
    P = lambda x, y, z: at(x, y, z)
    for s in (-1, 1):
        c.poly([P(-14, 5, 0), P(-11, 15, 9 * s), P(9, 13, 10 * s), P(15, 6, 0)], 'linen', normal=T @ np.array([.2, .3, s])); c.poly([P(-14, 5, 0), P(9, 4, 5 * s), P(15, 6, 0), P(9, 13, 10 * s)], 'linen', normal=T @ np.array([.2, -.1, s])); c.poly([P(-11, 15, 9 * s), P(9, 13, 10 * s), P(-1, 19 + 5 * p['fan'], 11.5 * s)], 'linen', normal=T @ np.array([.1, .8, s])); c.tube([P(-11, 15, 9 * s), P(-1, 19 + 5 * p['fan'], 11.5 * s), P(9, 13, 10 * s)], [.8], 'trimb')
    c.poly([P(-11, 15, 9), P(-11, 15, -9), P(9, 13, -10), P(9, 13, 10)], 'under', normal=T @ np.array([.3, 1, 0]))
    # the neck: one long corner, rolled up, and it takes care that one sees it from the side
    r = p['reach']; a0, a1 = P(10, 10, 0), P(17 + 9 * r, 20 - 4 * r, 0); a2 = P(9 + 21 * r - 8 * w, 35 - 12 * r - 10 * w, 1); a3 = P(17 + 21 * r - 5 * w, 43 - 19 * r + 1.4 * np.sin(t) - 14 * w, 1); L = bezier([a0, a1, a2, a3], 17); c.tube(L, [5.2, 4.4, 3.2, 2.7, 2.6], 'linen')
    for i in range(3, 15, 3): c.mark(L[i] + K[:, 2] * 4, hexc('b0b8d4')); c.mark(L[i] + K[:, 2] * 4 + K[:, 0], hexc('b0b8d4'))
    F = T @ rot('z', -p['nod'] - 14 * r + 8 * w) @ rot('y', -14); h = lambda x, y, z=0: a3 + F @ np.array([x, y, z], float); c.blob(h(.6, .6), (4.8, 4, 3.8), 'linen', R=F, new=False); m = p['mouth'] * 24
    for s, k in ((1, 1), (-1, .8)): G = F @ rot('z', (m * .5) * s - 8); e = lambda x, y, z: h(3.4, 0) + G @ np.array([x, y, z], float); c.poly([e(0, 1.8 * (s > 0), -2.6), e(0, 1.8 * (s > 0), 2.6), e(8.6 * k, -.6, 0)], 'linen', normal=(.2, s, .5)); c.poly([e(0, 1.8 * s, 2.6), e(0, 0, 2.6), e(8.6 * k, -.6, 0)], 'trimb', normal=(.2, .3 * s, 1))
    v = h(1.6, 1.4, 3.6)
    if p['eyes'] == 'shut': stamp(c, v, ['#  #', ' ## '], 5)
    else: stamp(c, v, ['o##', '###', ' ##'], 5); p['eyes'] == 'fierce' and c.tube([h(-1, 4.8, 3), h(4.4, 3, 3)], [.9], 'trimb')
    for y in (4.2,): c.poly([h(-2, 3.6), h(-6.4, 8.4 + np.sin(t)), h(1, 4.6)], 'linen', normal=(.1, .4, 1))                                                     # one corner sticks out. It calls that a crown
    if p['big']: q = L[9]; d = (L[11] - L[7]) / np.linalg.norm(L[11] - L[7]); c.tube([q - d * 2.4, q + d * 2.4], [5.4], 'gold'); [c.blob(q + K[:, 2] * 5.4 + K[:, 0] * x, 1., 'mint') for x in (-2.4, 0, 2.4)]; [c.tube([h(x, 4, 0), h(x * 1.4 - 1, 9 - abs(x), 0)], [1.2, .6], 'gold') for x in (-2.4, 0, 2.4)]
    if p['glow'] > 0: [c.blob(at(26 * np.cos(q), 28 + 9 * np.sin(2 * q), 26 * np.sin(q)), 1.3, 'spark') for q in np.arange(7) * .8976 + p['glow']]
    if p['sleep'] >= 0: sleepy(c, h(4, 8, 4), p['sleep'])
    return f.finish(MATS, a3, h(11, 0), rows[0][0])


def frames():
    s = lambda t: np.sin(6.283 * t); I = [REST | dict(phase=i / 6, fan=.25 * s(i / 6), nod=4 * s(i / 6 + .2), squash=1 + .02 * s(i / 6)) for i in range(6)]; first = I[0]; F = dict(idle=I)
    def blow(a, b): return [mix(first, a, k) for k in (.4, .8, 1.)], [b, b | dict(nod=10), mix(b, first, .5), mix(b, first, .85)]
    F['wind'], F['slash'] = blow(REST | dict(pos=(-7, 0, 0), lean=-12, fan=1., reach=-.3, eyes='fierce'), REST | dict(pos=(9, 0, 0), lean=9, reach=1., mouth=1., fan=.4, eyes='fierce')); F['draw'], F['stab'] = F['wind'], F['slash']
    F['gather'] = [mix(first, REST | dict(fan=1.4, eyes='shut', nod=-14), k) | dict(eyes='shut', glow=u) for k, u in ((.4, 0), (.8, .3), (1, .7), (1, 1))]; F['cast'] = F['slash']
    r = REST | dict(pos=(-5, 9, 0), lean=-14, fan=1.7, eyes='fierce', glow=1.2, nod=-12); F['raise'] = [mix(first, r, k) | dict(eyes='fierce', glow=u) for k, u in ((.35, 0), (.65, .3), (.9, .7), (1, 1.2))]; F['final'] = [REST | dict(pos=(4, 12, 0), fan=1.4, reach=.4, eyes='fierce')] + blow(first, REST | dict(pos=(15, 0, 0), lean=16, reach=1.2, fan=1., mouth=1., eyes='fierce'))[1]
    g = REST | dict(wrap=1., eyes='shut', nod=16, squash=.94); F['guard'] = [mix(first, g, k) | dict(eyes='shut') for k in (.5, 1)] + [g, g | dict(lean=-5)]; F['shield'] = [g, g | dict(lean=-7)]
    h = REST | dict(pos=(-8, 1, 0), lean=-15, reach=-.4, fan=1.2, mouth=1., eyes='shut'); F['hurt'] = [h, mix(h, first, .5) | dict(eyes='shut')]; d = REST | dict(wrap=.9, reach=.6, squash=.72, nod=24, fan=-1.2, eyes='shut'); F['down'] = [mix(h, d, .6) | dict(eyes='shut'), d, d | dict(sleep=.1), d | dict(sleep=.5)]; return F
