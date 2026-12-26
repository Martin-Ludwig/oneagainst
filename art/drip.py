"""Drip: a drop on a thread, and it will not let go. It has the color of the paper behind it, because the blue is gone; a dark edge and a grey belly keep it apart.

lift, 0 to 1: how far it has pulled itself up. tea: it drinks to calm down."""
from bay import BAY
from snow import *

MATS = WINTER | BAY | {'drop': (R('54485c', '8c8490', 'c4bcbc', 'f0eae0', 'fffdf6'), .5, .02), 'inside': (R('b4a8ac', 'e4dcd4', 'fffaf0'), .3, .15), 'blush': (R('c08878', 'e8b4a0', 'fcd8c4'), 0, .2)}
SIZE = W, H, OX, OY = 130, 190, 66, 12
REST = BASE | dict(handN=(6, 72, 5), handF=(4, 80, -4), lean=0, lift=0., tea=0., grip=0, eyes='wide')


def draw(p):
    p = dict(p)
    f = Figure(p, SIZE, 1.2); c, at, o = f.c, f.at, f.o; t = p['phase'] * 6.283; sw = 2.2 * p['sway']; up = 9 + 7 * p['lift']; q = lambda x, y, z=0: at((x, y + up, z)); fall = p['down_'] if 'down_' in p else 0
    top = np.array([o[0] * .3 + 2, 170, 0]); knot = q(1 + sw * .4, 47)
    c.tube([knot, lerp(knot, top, .5) + (sw, 0, 0), top], [.8], 'rope')
    if p['sleep'] < 0 and not p.get('loose_'): [c.tube([np.array(knot) + (np.cos(a) * 2, 3 + i * 1.1, np.sin(a) * 2) for a in np.linspace(0, 6.283, 9)], [.7], 'rope', new=i == 0) for i in range(3)]
    for s in (-1, 1): k = 3 * np.sin(t + s); c.tube([q(1, 5, 6 * s), q(2 + k * .4, -1, 7 * s), q(3 + k, -6, 7 * s)], [2.4, 2.1], 'drop'); c.blob(q(5.4 + k, -7.4, 7.4 * s), (4.2, 2.3, 3), 'drop')
    rope = lambda y: lerp(knot, top, y / (top[1] - knot[1])); p['handF'] = tuple(rope(25) - o); p['grip'] and p.update(handN=tuple(rope(17) + V(0, 0, 1) - o))
    far, _, _ = f.arm(-1, (2, 24 + up, -11), 22, 22, [2.4, 2.1], 'drop'); c.blob(far, 3.1, 'drop')
    b = 1 + .02 * np.sin(t); c.blob(q(0, 15), (15.5 * b, 14.4, 15.5 * b), 'drop', R=f.T)
    c.tube([q(sw * u ** 2 * .5, 20 + 28 * u) for u in np.linspace(0, 1, 15)], [14.6 * (1 - u) ** .86 + 1 for u in np.linspace(0, 1, 15)], 'drop', new=False)
    F = f.T @ rot('y', -30 + p['turn']) @ rot('z', -p['nod'] * .5); h = lambda *v: q(0, 17) + F @ np.array(v, float)
    c.blob(h(6, -5, 0), (9.8, 8, 10.4), 'inside', R=F); [c.tube([h(12.8 - k, 12 + 6 * k, -5 + 1.2 * k), h(13.8 - k, 4 + 6 * k, -8.4 + 2 * k)], [1.3, .8], 'white', new=k == 0) for k in (0,)]                            # what shines on it
    for s in (-1, 1): eye(c, h(15.4, 1.6, 5.4 * s), p['eyes'], 4, 7); c.tube([h(13, 9.6, 3 * s), h(12, 7.6 if p['eyes'] != 'fierce' else 11, 8.4 * s)], [.9], 'ink'); c.blob(h(13.4, -4.4, 8.8 * s), (1.2, 1.7, 2.4), 'blush', R=F)
    c.dot(h(16, -5.4, 0), 4, 2 + int(3 * p['mouth']), (76, 52, 68))
    near, _, _ = f.arm(1, (0, 24 + up, 12), 22, 22, [2.4, 2.1], 'drop')
    if p['tea'] > 0: g = near + V(2, 1, 1); c.hull(g, drum(3.2, 4, 12, 4.6), 'pale'); c.hull(g + V(0, 3.1, 0), drum(.3, 3.8, 12), 'timber'); c.tube([g + V(3.8, 1.6, 0), g + V(6.8, .6, 0), g + V(3.8, -1.6, 0)], [.8], 'pale'); [c.tube([g + V(k, 5, 0), g + V(k + 1, 8, 0), g + V(k, 11, 0)], [.6], 'white') for k in (-1.4, 1.6)]
    c.blob(near, 3.2, 'drop'); [c.tube([near + V(1.6, d, 1.4), near + V(-.4, d - .3, 3)], [1], 'drop', new=True) for d in (-1.4, .6)]
    if p['glow'] > 0: [c.blob(q(24 * np.cos(i * .9 + p['glow']), 20 + 16 * np.sin(i * 1.7), 18 * np.sin(i * .9)), 1 + p['glow'], 'white') for i in range(8)]
    if p['sleep'] >= 0: sleepy(c, h(8, 26, 8), p['sleep'])
    return f.finish(MATS, near, near, far, ember=hexc('fff4d8'))


def V(*v): return np.array(v, float)


def frames():
    F = moves(REST, reach=23, top=58, low=16, step=13, jump=10, heavy=1.2, down=dict(handN=(8, 60, 8), handF=(6, 66, -6), lift=-1.1))                                                     # one hand always stays at the thread, draw sees to it
    F['idle'] = [f | dict(handN=REST['handN'], handF=REST['handF'], grip=1, eyes='wide' if i % 6 else 'shut', lift=.12 * np.sin(i * 1.05)) for i, f in enumerate(F['idle'])]; F['tea'] = [F['idle'][i] | dict(handN=(16, 32 + i, 9), grip=0, tea=1., eyes='shut' if i > 1 else 'open') for i in range(4)]; F['hurt'] = [f | dict(grip=1, lift=.8, eyes='shut') for f in F['hurt']]; F['raise'] = [f | dict(grip=1) for f in F['raise']]; F['down'] = [f | dict(grip=1) for f in F['down']]; return F
