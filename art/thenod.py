"""The Nod: the envoy of the white ship, a head on a spring, as big as a haystack. It agrees with everything."""
from evenfield import *
from agreeable import MATS as SHIP

W, H, OX, OY = SIZE = (216, 188, 122, 12)
MATS = EVEN | {k: SHIP[k] for k in ('milk', 'milk2', 'satin', 'satin2', 'peach')} | {'coil': (R('4c5470', '8490a8', 'bcc4d0', 'e8ecf0', 'ffffff'), .95, -.04)}
# crook: how crooked the spring is, 0 to 3; tall: how far it is stretched; limp: 1 the spring has given up; nod: degrees; lids: how far they are shut; dim: its light
REST = BASE | dict(lean=0, crook=0., tall=1., limp=0., lids=.35, swing=0., blur=0., smile=1.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-22); t = p['phase'] * 6.283; o = f.o; U = facing(c, 0, -22); u = lambda x, y, z=0.: o * (1, 0, 1) + U @ np.array([x, y, z], float); L = p['limp']; k = p['crook']
    c.hull(u(0, 4, 0), drum(4, 31, 32, 29), 'milk', R=U); ring(c, u(0, 2.6, 0), U[:, 0], U[:, 2], 30, 2.6, 'satin', 45); ring(c, u(0, 8, 0), U[:, 0], U[:, 2], 25, 1.2, 'honey', 41); c.blob(u(0, 8, 0), (22, 4, 22), 'satin2', R=U)                                # a cushioned foot, like the belt of the ship
    for i in range(14): a = i / 14 * 6.283; np.sin(a) > -.3 and c.blob(u(31 * np.cos(a), 5, 31 * np.sin(a)), 1.2, 'honey')
    if L: P = bezier([u(0, 10), u(20, 34, 4), u(-34, 40, 12), u(-52, 34, 14)], 80); top = u(-56, 34, 16); N = U @ rot('z', 62)
    else:
        a, h_ = np.radians(p['lean']), 44 * p['tall']; side = lambda v: k * (6.5 * np.sin(v * 6.283 * .92) + 2.4 * np.sin(v * 15)); P = [u(-np.sin(a) * h_ * v ** 1.4 + side(v), 9 + h_ * v * np.cos(a * .6), 2 * v) for v in np.linspace(0, 1, 80)]; top = P[-1] + U @ np.array([-4 * np.sin(a), 24, 3.]); N = U @ rot('z', p['lean'] * .8 + k * 6) @ rot('x', p['nod'])
    turns = 5.5; r = lambda v: 13 - 4 * v; W0, W1 = [], []
    for i, q in enumerate(P): v = i / 79; b = v * turns * 6.283; W0.append(q + U @ np.array([r(v) * np.cos(b), (0 if not L else r(v) * .5 * np.sin(b)), r(v) * np.sin(b)]))
    c.tube(W0, [2.5, 2.1], 'coil')
    h = lambda x, y, z=0.: top + N @ np.array([x, y, z], float); c.hull(h(0, -26, 0), drum(2.4, 12, 24, 14), 'honey', R=N); c.blob(h(0, 0), (39, 32, 33), 'milk', R=N); c.blob(h(0, -8, 5), (35, 22, 29), 'milk', R=N, new=False)
    S = [h(39 * np.sin(a) * .985, 13 + 0 * a, 30 * np.cos(a)) for a in np.linspace(-1.3, 1.3, 21)]
    for s in (-1, 1): c.blob(h(37 * s, -2, 2), (5.4, 8.4, 7), 'satin', R=N); c.blob(h(41 * s, -2, 2), (2.4, 4.4, 4), 'honey', R=N)                                                                                                # ears like the arms of a chair
    seam = lambda x, y: h(x, y, 33 * np.sqrt(max(0, 1 - (x / 39) ** 2 - (y / 32) ** 2))); [c.mark(seam(x, 20 - .006 * x * x), -1, 3) for x in np.arange(-26, 27, 2)]; [c.mark(seam(s * (27 + .02 * y * y), y), -1, 3) for s in (-1, 1) for y in np.arange(-14, 14, 2)]
    for x in (-18, 0, 18): c.blob(seam(x, 20 - .006 * x * x), 1.5, 'honey')
    curl = [h(3 + 2 * q * np.cos(6.283 * 1.5 * q) * 3, 30 + 15 * q, 2 + 4 * np.sin(6.283 * 1.5 * q) * (1 - q * .4)) for q in np.linspace(0, 1, 14)]; c.tube(curl, [6, 4.6, 3.4, 1.4], 'milk2')                                             # the cream on the roof of the ship
    lid = 1. if p['eyes'] == 'shut' else p['lids']
    for s in (-1, 1):
        q = seam(14 * s - 3, 3); c.blob(q, (8, 8.6, 3), 'bloom', R=N); z = N[:, 2]; e = lambda x, y: q + N @ np.array([x, y, 0.]) + z * 3.6
        if p['eyes'] == 'glad': [c.mark(e(x, 1 - abs(x) * .6) + z * 2, INK, 8) for x in range(-6, 7)]; [c.mark(e(x, 2 - abs(x) * .6) + z * 2, INK, 8) for x in range(-5, 6)]
        elif p['eyes'] != 'shut': c.blob(e(-1, -1.4), (4.6, 5.2, 1.6), 'berry', R=N); [c.mark(e(x, y) + z * 2, WHITE, 6) for x, y in ((-3, 2), (-2, 2), (-3, 1), (1, -3))]
        if p['eyes'] != 'glad': y1 = 9 - 18 * lid; [c.tube([e(-7.6 * np.sqrt(max(0, 1 - (y / 9) ** 2)), y), e(7.6 * np.sqrt(max(0, 1 - (y / 9) ** 2)), y)], [1.7], 'satin' if y > y1 + 2 else 'satin2', new=y > 7) for y in np.arange(y1, 8.8, 1.2)]; [c.mark(e(x, y1 - 1.4) + z * 2, INK, 8) for x in range(-7, 8)]
        c.blob(seam(21 * s - 3, -9), (4.6, 2.8, 1.4), 'peach', R=N)
    m = p['mouth']; sm = p['smile']
    if m > .4: c.blob(seam(-3, -13), (6, 5, 3), 'berry', R=N); c.blob(seam(-3, -15) + N[:, 2] * 1.4, (3.6, 2.2, 1.6), 'peach', R=N)
    else: [c.mark(seam(x - 3, -14 + sm * .06 * x * x - y) + N[:, 2] * 1, INK, 5) for x in range(-8, 9) for y in (0, 1)]
    if p['blur']:                                                                                                                                 # it nods so fast that one sees where it was
        for s in (-1, 1): [c.tube([h(s * (47 + 6 * i) , 13 * np.sin(a) * (1 - .2 * i), 8 + 4 * np.cos(a)) for a in np.linspace(-1, 1, 7)], [1.5], 'satin') for i in range(2)]
    if p['sleep'] >= 0: sleepy(c, h(8, 34, 8), p['sleep'])
    return f.finish(MATS, h(-30, -10, 24), h(-34, -14, 24), h(30, 0, 0))


def frames():
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(lean=-13, nod=-18., tall=1.15, eyes='fierce', lids=.2), dict(lean=30, nod=26., tall=.95, mouth=1., lids=.1, pos=(5, 0, 0)), dict(lean=-16, nod=-26., tall=1.45, lids=.0, smile=1.4), dict(lean=48, nod=30., tall=.85, mouth=1., lids=0., pos=(8, 0, 0)),
        dict(lean=-22, nod=-14., tall=.9, eyes='shut', mouth=1.), (dict(nod=-16., tall=1.1, eyes='glad'), dict(nod=22., tall=.86, eyes='glad')), dict(limp=0., tall=.6, eyes='shut'), lambda t: dict(nod=14 * s(t) + 4, tall=1 + .06 * np.cos(6.283 * t)))
    F['down'] = F['down'][:1] + [REST | dict(crook=3., tall=.6, eyes='wide', lids=0., lean=20), REST | dict(limp=1., eyes='open', lids=.6), REST | dict(limp=1., eyes='shut')]; F['fast'] = [q | dict(blur=1., nod=30 * s(i / 3), crook=1., eyes='glad') for i, q in enumerate(F['idle'])]
    for k in (1, 2, 3): F[f'crook{k}'] = [q | dict(crook=float(k), tall=1 - .05 * k) for q in F['idle']]
    return F
