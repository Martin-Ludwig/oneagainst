"""Drip: a drop that holds on to a thin thread of water with both hands, for it is afraid of falling. The thread runs beside it, never at its head. It has the color of the paper behind it, because the blue is gone; a dark edge and a grey belly keep it apart.

lift, 0 to 1: how far it has pulled itself up. tea: it drinks to calm down.
landed: it has let go at last. It sits in a small puddle and is relieved, for falling was not bad at all."""
from bay import BAY
from snow import *

MATS = WINTER | BAY | {'drop': (R('54485c', '8c8490', 'c4bcbc', 'f0eae0', 'fffdf6'), .5, .02), 'strand': (R('8c8898', 'c8c8d0', 'f0f4f4', 'ffffff'), .8, .05), 'puddle': (R('7c7484', 'aca4ac', 'd8d4d4', 'fffdf6'), .6, .1), 'inside': (R('b4a8ac', 'e4dcd4', 'fffaf0'), .3, .15), 'blush': (R('c08878', 'e8b4a0', 'fcd8c4'), 0, .2)}
SIZE = W, H, OX, OY = 130, 190, 66, 12
REST = BASE | dict(handN=(6, 72, 5), handF=(4, 80, -4), lean=0, lift=0., tea=0., landed=0, grip=0, eyes='wide')


def draw(p):
    p = dict(p)
    f = Figure(p, SIZE, 1.2); c, at, o = f.c, f.at, f.o; t = p['phase'] * 6.283; sw = 2.2 * p['sway']; up = 1 if p['landed'] else 9 + 7 * p['lift']; q = lambda x, y, z=0: at((x, y + up, z))
    c.sunk = True                                            # its eyes lie deep in the head and are painted over it
    loose = p['landed']; top = V(o[0] * .3 + 27, 172, 6); end = q(19 + sw * .5, 42, 2)
    if loose: c.hull(V(2, 1, 0) + o, [((0, 1, 0), 1), ((0, -1, 0), 1)] + [((np.cos(a), 0, np.sin(a)), 25 + 2.4 * np.sin(3 * a)) for a in np.arange(20) * .314], 'puddle'); [c.blob(V(2 + 30 * np.cos(a), 1.4, 26 * np.sin(a)) + o, (2.6, 1.2, 2), 'puddle') for a in (.4, 2.7, 3.9)]
    else:
        n = 26; c.tube([lerp(end, top, i / n) + (.5 * np.sin(i * .8 + t), 0, 0) for i in range(n + 1)], [1.0 + .5 * (i % 6 == 2) for i in range(n + 1)], 'strand'); c.blob(end + V(0, -2.4, 0), (1.9, 2.8, 1.9), 'strand', new=False)
    for s in (-1, 1):
        k = 3 * np.sin(t + s)
        if loose: c.tube([q(6, 5, 6 * s), q(15, 3.4, 8 * s), q(22, 4, 9 * s)], [2.4, 2.1], 'drop'); c.blob(q(24, 6, 9.4 * s), (2.4, 4, 3), 'drop')
        else: c.tube([q(1, 5, 6 * s), q(2 + k * .4, -1, 7 * s), q(3 + k, -6, 7 * s)], [2.4, 2.1], 'drop'); c.blob(q(5.4 + k, -7.4, 7.4 * s), (4.2, 2.3, 3), 'drop')
    rope = lambda y: lerp(end, top, y / (top[1] - end[1]))
    if not loose: p['handF'] = tuple(rope(17) - o); p['grip'] and p.update(handN=tuple(rope(10) + V(0, 0, 1) - o))
    far, _, _ = f.arm(-1, (2, 24 + up, -11), 22, 22, [2.4, 2.1], 'drop'); c.blob(far, 3.1, 'drop')
    b = 1 + .02 * np.sin(t); c.blob(q(0, 15), (15.5 * b, 14.4, 15.5 * b), 'drop', R=f.T)
    c.tube([q(sw * u ** 2 * .5, 20 + 28 * u) for u in np.linspace(0, 1, 15)], [14.6 * (1 - u) ** .86 + 1 for u in np.linspace(0, 1, 15)], 'drop', new=False)
    F = f.T @ rot('y', -30 + p['turn']) @ rot('z', -p['nod'] * .5); h = lambda *v: q(0, 17) + F @ np.array(v, float)
    c.blob(h(6, -5, 0), (9.8, 8, 10.4), 'inside', R=F); [c.tube([h(12.8 - k, 12 + 6 * k, -5 + 1.2 * k), h(13.8 - k, 4 + 6 * k, -8.4 + 2 * k)], [1.3, .8], 'white', new=k == 0) for k in (0,)]                            # what shines on it
    for s in (-1, 1): eye(c, h(15.4, 1.6, 5.4 * s), p['eyes'], 4, 7); c.tube([h(13, 9.6, 3 * s), h(12, 7.6 if p['eyes'] != 'fierce' else 11, 8.4 * s)], [.9], 'ink'); c.blob(h(13.4, -4.4, 8.8 * s), (1.2, 1.7, 2.4), 'blush', R=F)
    if loose: m = [h(15.4, -3.6, -4), h(16.2, -6, -1.6), h(16.2, -6, 1.6), h(15.4, -3.6, 4)]; c.tube(m, [.8], 'ink')
    else: c.dot(h(16, -5.4, 0), 4, 2 + int(3 * p['mouth']), (76, 52, 68))
    near, _, _ = f.arm(1, (0, 24 + up, 12), 22, 22, [2.4, 2.1], 'drop')
    if p['tea'] > 0: g = near + V(2, 1, 1); c.hull(g, drum(3.2, 4, 12, 4.6), 'pale'); c.hull(g + V(0, 3.1, 0), drum(.3, 3.8, 12), 'timber'); c.tube([g + V(3.8, 1.6, 0), g + V(6.8, .6, 0), g + V(3.8, -1.6, 0)], [.8], 'pale'); [c.tube([g + V(k, 5, 0), g + V(k + 1, 8, 0), g + V(k, 11, 0)], [.6], 'white') for k in (-1.4, 1.6)]
    c.blob(near, 3.2, 'drop'); [c.tube([near + V(1.6, d, 1.4), near + V(-.4, d - .3, 3)], [1], 'drop', new=True) for d in (-1.4, .6)]
    if p.get('big') and not loose:                                 # Same Drip: the one before it still hangs on the same thread, and the one before that
        for u, r in ((.42, 5), (.62, 3.6), (.78, 2.6)): m = lerp(end, top, u); c.blob(m + (0, -r, 0), (r, r, r), 'drop'); c.tube([m + (0, -r * .4, 0), m + (0, r * 1.4, 0)], [r * .8, .8], 'drop', new=False); [c.dot(m + (r, -r, r * .4 * s), 1, 2 if r > 4 else 1, (28, 18, 48)) for s in (-1, 1)]
    if p['glow'] > 0: [c.blob(q(24 * np.cos(i * .9 + p['glow']), 20 + 16 * np.sin(i * 1.7), 18 * np.sin(i * .9)), 1 + p['glow'], 'white') for i in range(8)]
    if p['sleep'] >= 0: sleepy(c, h(8, 26, 8), p['sleep'])
    return f.finish(MATS, near, near, far, ember=hexc('fff4d8'))


def V(*v): return np.array(v, float)


def frames():
    F = moves(REST, reach=23, top=58, low=16, step=13, jump=10, heavy=1.2)                                                     # one hand always stays at the thread, draw sees to it
    F['idle'] = [f | dict(handN=REST['handN'], handF=REST['handF'], grip=1, eyes='wide' if i % 6 else 'open', lift=.12 * np.sin(i * 1.05)) for i, f in enumerate(F['idle'])]; F['tea'] = [F['idle'][i] | dict(handN=(19, 17 + i, 15), grip=0, tea=1., eyes='shut' if i > 1 else 'open') for i in range(4)]; F['hurt'] = [f | dict(grip=1, lift=.8, eyes='wide', mouth=1.) for f in F['hurt']]; F['raise'] = [f | dict(grip=1) for f in F['raise']]; sits = REST | dict(landed=1, eyes='shut', handN=(-10, 5, 17), handF=(-8, 5, -16), nod=-14, turn=-14); F['down'] = [F['idle'][0] | dict(mouth=1., lift=-.4), REST | dict(landed=1, eyes='wide', mouth=1., handN=(12, 44, 18), handF=(10, 46, -18)), sits, sits | dict(phase=.5)]; return F
