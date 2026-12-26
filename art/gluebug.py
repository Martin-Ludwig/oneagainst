"""Glue Bug: a beetle that lives in a pot of glue. Whatever it has carried once stays on its back, and it calls that a collection."""
from guffaw import *
from picnic import leg
from raster import mix

MATS = FAIR | {'pot': (R('2c3c5c', '486890', '7ca0c4', 'b4d4e8', 'f0fcff'), .8, .05), 'glue': (R('94601c', 'd49838', 'f4c45c', 'ffe49c', 'fffce0'), .9, .08), 'shell': (R('241c40', '44366c', '6c5c98', '9c8cc4', 'd4c8ec'), .7, .05), 'bristle': (R('5c3c24', '94643c', 'c89c64', 'ecd098'), .1, .06), 'limb': (R('1c1630', '3c3054', '64547c', '9484ac'), .4, .04), 'kraft': (R('5c3c24', '946440', 'c4925c', 'e4bc84', 'fce4b4'), .08, .06)}
SIZE = W, H, OX, OY = 166, 126, 82, 12
REST = BASE | dict(handN=(26, 5, 13), handF=(26, 5, -13), lean=0, brush=0., big=0., pull=0.)


def draw(p):
    f = Figure(p, SIZE, 1.12 + .2 * p['big'], yaw=40, pitch=11); c, at, T = f.c, f.at, f.T; K = facing(c); t = p['phase'] * 6.283; u = lambda x, y, z=0.: at((x, y, z))
    for s in (-1, 1):
        for i, x in enumerate((-15, -3, 9)): lift = max(0, np.sin(t + i * 2 + s)) * 1.2; c.tube([u(x, 11, 9 * s), u(x + (i - 1) * 4, 17, 19 * s), f.o * (1, 0, 1) + np.array([x + (i - 1) * 7, 1.6 + lift, 23. * s])], [2.4, 2, 1.4], 'limb'); c.blob(f.o * (1, 0, 1) + np.array([x + (i - 1) * 7 + 1.4, 1.4 + lift, 23.6 * s]), (3, 1.5, 2.2), 'glue')
    # the pot lies on its back like a shell, and the glue runs out below the rim
    P = T @ rot('z', 17); q = lambda x, y, z=0.: u(-6, 20) + P @ np.array([x, y, z], float); c.hull(q(0, 0), drum(12, 18, 24, 15.6), 'pot', R=P); c.hull(q(0, 12), drum(1.8, 16.8, 24), 'pot', R=P); c.hull(q(0, -11), drum(1.6, 19, 24), 'pot', R=P); c.hull(q(0, 13.4), drum(.8, 15, 24), 'glue', R=P)
    r = np.random.default_rng(5)
    for a, l in ((.2, 13), (.75, 7), (1.35, 17), (1.9, 9), (2.5, 14), (3.1, 6), (4.4, 9), (5.3, 12)): b = [q(16.6 * np.cos(a), 13, 16.6 * np.sin(a)), q(17.6 * np.cos(a), 6, 17.6 * np.sin(a)), q((17 + .13 * l) * np.cos(a), 12 - l, (17 + .13 * l) * np.sin(a))]; c.tube(b, [2.7, 2., 2.6], 'glue')
    c.hull(q(4, -2, 17.4), slab(6.6, 4.6, 1.4, .5), 'cream', R=P @ rot('y', -13)); [c.tube([q(-.4 + .4 * i, .2 - 2.6 * i, 19.3), q(7.6 - i * 2, .2 - 2.6 * i, 18.6)], [.5], 'black') for i in (0, 1)]
    # what has stayed on it: letters, a stamp, and a spoon
    for x, y, z, a, b, m, w, h in [(-9, 18, 5, 24, 20, 'cream', 7, 4.6), (3, 19, -4, -16, -14, 'kraft', 6.4, 4.4), (-3, 20, 8, 62, 30, 'mint', 3, 3.4)] + ([(-10, 25, -6, -34, 24, 'cream', 7, 4.6), (6, 25, 6, 28, 12, 'mustard', 6, 4.2), (-1, 31, 0, 8, 0, 'kraft', 8, 5)] if p['big'] else []):
        G = P @ rot('y', b) @ rot('z', a); c.hull(q(x, y, z), slab(w, h, .7), m, R=G); m == 'cream' and [c.mark(q(x, y, z) + G @ np.array([k * i, 4 - 4.6 * i, .9]), hexc('b08c70'), 4) for i in np.linspace(0, 1, 9) for k in (-6.4, 6.4)]
    c.tube([q(9, 13, 2), q(13, 25, 3)], [.9], 'tin'); c.blob(q(14, 28, 3), (2.4, 3.8, 1.4), 'tin', R=P)
    for i in range(3): b = f.o * (1, 0, 1) + np.array([-26. - 7 * i, .6, 5 * np.sin(i * 2)]); c.blob(b, (4 - i * .7, .9, 3 - .5 * i), 'glue')                                   # it leaves a trail, and it means to
    # its head: a brush for a horn, and eyes that are glad about everything that comes near
    F = T @ rot('y', -14 + p['turn']) @ rot('z', -p['nod']); hd = u(17, 16); h = lambda x, y, z=0.: hd + F @ np.array([x, y, z], float); c.blob(hd, (9.4, 8.8, 10.4), 'shell', R=F)
    N = rot('z', -p['brush']); w = lambda s_, z=0., e=0.: h(4, 6) + F @ (N @ np.array([4 + .34 * s_ + e, s_, z])); c.tube([w(0), w(13)], [2.2, 2.6], 'bake'); c.hull(w(15.4), slab(3.4, 2.6, 5, .6), 'tin', R=F @ N @ rot('z', -19))
    for z in np.linspace(-4.4, 4.4, 6): c.tube([w(17, z), w(24, z * 1.1, .6 * np.sin(z + t)), w(29 + np.cos(z * 2), z * 1.2, 1.4)], [1.7, 1.6, .9], 'bristle', new=z < -4)
    c.blob(w(28.6), (2.6, 2.6, 5), 'glue'); c.tube([w(29, 3), w(29, 3) - (0, 5 + 1.6 * np.sin(t), 0)], [1.6, .9], 'glue')
    for s in (-1, 1):
        e = h(7.6, 2.4, 5 * s)
        if p['eyes'] == 'shut': stamp(c, e + K[:, 2] * 2 + K[:, 0], ['#   #', ' ### '] if p['nod'] < 9 else ['#####'], 6, tones={'#': WHITE})
        else: c.blob(e, (3, 4.2, 3.8), 'white', R=F); c.blob(e + F @ np.array([2.4, 0, .4]), (1.4, 2.4, 2), 'black', R=F); c.blob(e + F @ np.array([3.4, 1.4, 0]), .8, 'white')
        if p['eyes'] == 'fierce': c.tube([e + F @ np.array([2, 5, -3 * s]) - (0, 1.6, 0), e + F @ np.array([1, 5, 3.4 * s]) + (0, .8, 0)], [1.2], 'shell')
    stamp(c, h(9.4, -4.4), ['#      #', ' #~~~~# ', '  ####  '], 5, tones=TONES | {'#': hexc('140c24')}); H_ = []
    for s in (-1, 1):                                                          # two front legs, and glue that pulls threads between them
        hnd, el, d = f.arm(s, (11, 11, 8 * s), 11, 12, [2.6, 2.2, 1.8], 'limb', bend=(-.2, 1., .8)); c.blob(hnd, (3.6, 3.2, 3.4), 'glue'); H_.append(hnd)
    if p['pull'] > .05: [c.tube(bezier([H_[0], (H_[0] + H_[1]) / 2 - (0, 3 + 3 * i, 0), H_[1]], 7), [1.2, .6, 1.2], 'glue') for i in range(2)]
    if p['glow'] > 0: [c.blob(u(24 * np.cos(a), 26 + 9 * np.sin(2 * a), 24 * np.sin(a)), 1.8, 'glue') for a in np.arange(6) * 1.047 + p['glow']]
    if p['sleep'] >= 0: sleepy(c, h(4, 16, 6), p['sleep'])
    return f.finish(MATS, H_[0], H_[0] + (4, 0, 0), H_[1])


def frames():
    s = lambda t: np.sin(6.283 * t); F = moves(REST, reach=33, top=34, low=8, step=9, jump=6, heavy=.55, sink=0, idle=lambda t: dict(brush=5 * s(t), handN=(26, 5 + 1.6 * max(0, s(t)), 13), handF=(26, 5 + 1.6 * max(0, -s(t)), -13)))
    for k, a in (('wind', -34), ('draw', -34), ('raise', -46)): F[k] = [q | dict(brush=a * (i + 1) / len(F[k])) for i, q in enumerate(F[k])]
    for k, a in (('slash', 46), ('stab', 46), ('final', 62), ('cast', 30)): n = len(F[k]); F[k] = [q | dict(brush=a * (1 - max(0, i - 1) / (n - 1))) for i, q in enumerate(F[k])]
    F['hold'] = [REST | dict(handN=(29, 24, 15), handF=(29, 26, -13), pull=1., brush=-20, phase=i / 6) for i in range(6)]; return F          # its guard: a net of glue
