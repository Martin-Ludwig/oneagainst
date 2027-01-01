"""Paint Pot: a tin with a handle over its head and a brush that is longer than itself. It holds its color for the only right one, and splashes it about.

full, 0 to 1: the fullest one of all. Its lid swims, and it cannot take a step without spilling."""
from bay import BAY
from snow import *

MATS = WINTER | BAY | {'label': (R('a89c8c', 'e0d4c0', 'fff8e8'), 0, .1), 'bristle': (R('5c4430', '94744c', 'ccac74', 'f0dca4'), .1, .05)}
SIZE = W, H, OX, OY = 196, 156, 100, 12
REST = BASE | dict(handN=(-7, 21, 25), handF=(17, 20, -15), aimN=99., lean=2, full=0.)


def draw(p):
    f = Figure(p, SIZE, 1.36); c, at = f.c, f.at; t = p['phase'] * 6.283; u = p['full']; sl = 1.6 * p['sway'] + .8 * np.sin(t); r = np.random.default_rng(3)
    c.sunk = True                                            # its eyes lie deep in the head and are painted over it
    for s in (-1, 1): f.leg(s, (0, 9, 6.6 * s), 4.5, 4.5, [2, 1.8], 'timber', 'timber', (4.6, 2.2, 3.2))
    far, _, _ = f.arm(-1, (4, 24, -14), 9, 9, [1.9, 1.7], 'timber'); c.blob(far, 2.9, 'timber')
    c.hull(at((0, 21, 0)), drum(14, 14, 20, 15), 'tin', R=f.T); [c.hull(at((0, y, 0)), drum(.9, q, 20), 'tin', R=f.T) for y, q in ((8.4, 14.8), (30, 15.5))]; c.hull(at((0, 35, 0)), drum(1.2, 16, 20), 'tin', R=f.T); c.hull(at((0, 36, 0)), drum(.5, 14, 20), 'almost', R=f.T)
    c.blob(at((sl, 36, 0)), (14, 2.4 + 5 * u, 14), 'wet', R=f.T, new=True)
    F = f.T @ rot('y', -30 + p['turn']); h = lambda a, y, k=15.4: at((0, y, 0)) + F @ np.array([k * np.cos(a), 0, k * np.sin(a)])
    for i, a in enumerate(np.linspace(-1.05, 1.05, 12)):                                                               # its label goes halfway round
        c.poly([h(a - .1, 10.4), h(a + .1, 10.4), h(a + .1, 18), h(a - .1, 18)], 'label', normal=F @ np.array([np.cos(a), 0, np.sin(a)]), new=i == 0)
    [c.tube([h(a, y, 16), h(a + .14, y, 16)], [.45], 'deep') for a in (-.55, -.3, -.05, .2, .45) for y in (15.6, 12.8)]
    long = [(-2.6, 15), (-2.1, 9), (-1.5, 13), (-1.02, 6), (.98, 10), (1.5, 17), (2.2, 8), (2.8, 12)] + ([(-.5, 5), (0, 3.4), (.5, 5), (.76, 13), (-.76, 14), (1.8, 22), (-1.8, 23)] if u else [])
    for a, l in long: q = h(a, 36, 16.2); l = l * (1 + .3 * u); c.tube([h(a, 36.6, 14), q, h(a, 36 - l, 16)], [2.2, 2, 1.6], 'wet', new=True); c.blob(h(a, 35.4 - l, 16), (2, 2.6, 2), 'wet', new=False)
    if u: [c.blob(np.array([x, .8, z]), (rr, 1, rr * .8), 'wet') for x, z, rr in ((-14, 12, 9), (12, 16, 7), (2, -14, 10), (-24, 0, 5))]; K = f.T @ rot('z', 14 + 5 * np.sin(t)); c.hull(at((-1, 43, -2)), drum(1, 13, 20), 'tin', R=K); c.hull(at((-1, 44.4, -2)), drum(.7, 10, 20), 'tin', R=K)
    for s in (-1, 1):
        e = h(.36 * s, 25.4, 15.8); eye(c, e, p['eyes'], 4, 6); c.tube([h(.14 * s, 30.4 - (2 if p['eyes'] == 'fierce' else 0), 16.4), h(.62 * s, 30.2 + (1.4 if p['eyes'] == 'fierce' else -.4), 16)], [1], 'deep')
    c.dot(h(0, 20.6, 16.2), 5, 1 + int(3 * p['mouth']), (64, 40, 60))
    A = f.T @ rot('y', 62) @ rot('z', 10 * p['sway'] - 6); c.tube([at((0, 33, 0)) + A @ np.array([-3 * np.sin(b), 20 * np.sin(b), 16.6 * np.cos(b)]) for b in np.linspace(0, np.pi, 21)], [.9], 'ink'); c.tube([at((0, 33, 0)) + A @ np.array([-3, 20.4, z], float) for z in (-4, 4)], [1.9], 'timber'); [c.blob(at((0, 33, 0)) + A @ np.array([0, 0, 16.6 * s]), 2.2, 'tin') for s in (-1, 1)]
    near, _, _ = f.arm(1, (-1, 24, 15), 9, 9, [1.9, 1.7], 'timber'); D = rot('z', p['aimN']); g = lambda *v: near + D @ np.array(v, float)
    c.tube([g(-14, 0, 0), g(0, 0, 0), g(12, 0, 0)], [1.3, 1.7, 1.4], 'timber'); c.hull(g(15, 0, 0), slab(3.4, 2.2, 5.4, .7), 'tin', R=D); [c.tube([g(18, 0, z), g(25, .5, z * 1.15)], [1.7, 1.5], 'bristle', new=z == -5) for z in (-5, -2.5, 0, 2.5, 5)]; [c.tube([g(24, .5, z * 1.15), g(30 + (z % 2), .8, z * 1.0)], [2.1, 1.1], 'wet', new=z == -5) for z in (-5, -2.5, 0, 2.5, 5)]; c.blob(near, 3, 'timber')
    if p['glow'] > 0: [c.blob(at((26 * np.cos(i * .9 + 2 * p['glow']), 30 + 11 * np.sin(i * 2.1), 22 * np.sin(i * .9 + 2 * p['glow']))), 1.3 + p['glow'], 'wet') for i in range(8)]
    if p['sleep'] >= 0: sleepy(c, h(0, 56, 8), p['sleep'])
    return f.finish(MATS, near, g(29, 0, 0), far, ember=hexc('cce0b8'))


def frames(full=0.): return moves(REST | dict(full=full), reach=25, top=46, low=14, step=11, jump=13, heavy=1.1)
