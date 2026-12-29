"""Admiral Puddle: a very small crab under a very large hat, in a bath that holds all that is left of the sea."""
import numpy as np
from raster import slab
from tide import BASE, SEA, Figure, bezier, disc, drum, eye, frames as moves, ik, lerp, ring, rot, sleepy

MATS = SEA | {'tub': (SEA['white'][0], .7, .1), 'foot': SEA['gold'], 'shell': SEA['coral'], 'hat': SEA['navy'], 'water': (SEA['ice'][0][:-1] + SEA['ice'][0][-2:-1], .8, .08), 'foam': SEA['snow'], 'duck': SEA['gold']}
SIZE = W, H, OX, OY = 250, 172, 128, 14
REST = BASE | dict(handN=(37, 45, 24), handF=(36, 66, -14), aimN=12., lean=0)


def draw(p):
    f = Figure(p, SIZE, 1.); c = f.c; o = f.o; t = p['phase'] * 6.283; rock = rot('z', -p['lean'] * .5); q = lambda v: o * (1, .6, 1) + rock @ np.array(v, float)
    for x in (-22, 22):                                      # the tub, on lion's feet and with little wheels
        for z in (-13, 13): c.tube([q((x * .9, 14, z)), q((x * 1.1, 8, z * 1.1)), q((x, 4, z * 1.1))], [4.4, 3, 4], 'foot'); c.hull(q((x, 3, z * 1.1)), disc(1.6, 3.4, 10), 'dark', R=rot('y', 90))
    for i in range(10):
        u = i / 9; y = 9 + 26 * u; L, B = 27 + 13 * u ** .6, 15 + 8 * u ** .6
        c.tube([q((L * np.sign(np.cos(a)) * abs(np.cos(a)) ** .75, y, B * np.sin(a))) for a in np.linspace(0, 2 * np.pi, 33)], [3], 'tub', new=i == 0, step=1.6)
    c.tube([q((42 * np.sign(np.cos(a)) * abs(np.cos(a)) ** .75, 37, 24.4 * np.sin(a))) for a in np.linspace(0, 2 * np.pi, 37)], [3], 'foot', step=1.4)
    for i in range(9):                                       # water up to the brim, and foam that spills over
        x = -32 + 8 * i; w = 1.6 * np.sin(t + i) + 3 * p['sway'] * (i - 4) / 4; c.blob(q((x, 37 + w * .5, 0)), (7.4, 3.6, 19), 'water', new=i == 0)
    for i in range(12): a = i * .5236; c.blob(q((36 * np.cos(a), 40 + 1.4 * np.sin(t + 2 * i), 19 * np.sin(a))), 4.4 + 1.5 * np.sin(i * 1.7), 'foam', new=i % 3 == 0)
    for x, l in ((-14, 12), (9, 16), (26, 9)): c.tube([q((x, 38, 25)), q((x + 1, 38 - l, 24.4))], [3.4, 2.2], 'foam')
    d = q((-27, 45 + 1.5 * np.sin(t), 9)); c.blob(d, (6, 4.4, 4.6), 'duck'); c.blob(d + (3.4, 5.6, 0), 3.6, 'duck'); c.tube([d + (6, 5, 0), d + (9, 4.6, 0)], [1.5, .8], 'coral'); c.dot(d + (5.4, 6.4, 3), 1, 2, (28, 18, 48))

    at = lambda v: q(np.array((4, 40, 0)) + f.T @ (np.array(v, float) * (f.w, f.q, f.w)) * 1.0)

    def claw(s, r):
        a = at((3, 9, 9 * s)); hand = np.array(p['handN' if s > 0 else 'handF'], float) + o; el, hand = ik(a, hand, 16, 16, (-.2, -.8, .9 * s)); c.tube([a, el, hand], [3, 2.8, 3.4], 'shell')
        D = rot('z', p['aimN'] if s > 0 else p['aimF']); g = lambda v: hand + D @ (np.array(v, float) * r); op = 2.4 + 2 * max(p['loose'], 0)
        c.blob(g((4, 0, 0)), (6.4 * r, 5.4 * r, 4.6 * r), 'shell', R=D); c.tube([g((7, 2.6, 0)), g((13, 3 + op, 0)), g((17, 1 + op * .4, 0))], [3.2 * r, 2.8 * r, .8], 'shell', new=False); c.tube([g((7, -3, 0)), g((12, -3 - op * .6, 0)), g((15, -1.6, 0))], [2.4 * r, 2 * r, .7], 'shell', new=False)
        return g((9, 0, 0))
    far = claw(-1, .84)
    c.blob(at((0, 9, 0)), (13, 9.6, 14.4), 'shell'); c.blob(at((5, 6.6, 0)), (10, 6.4, 11), 'cream')
    for s in (-1, 1): c.hull(at((0, 14, 13 * s)), drum(1.2, 4.8, 10), 'foot', R=f.T @ rot('x', 20 * s))              # epaulettes
    F = f.T @ rot('y', -10 + p['turn']) @ rot('z', -p['nod']); h = lambda v: at((4, 19, 0)) + F @ np.array(v, float)
    for s in (-1, 1): c.tube([h((3, -4, 4 * s)), h((6, 3, 5.4 * s))], [1.7], 'shell'); c.blob(h((7, 4.4, 5.6 * s)), (4, 4.6, 4.4), 'white', R=F); eye(c, h((10.6, 4.2, 5.8 * s)), p['eyes'], 3, 5)
    m = p['mouth']; lips = at((14.6, 9, 0)); Q = np.linalg.inv(c.V @ c.world)
    for i in range(6):                                       # hidden by a claw in front of it
        for j in range(1 + int(3 * m)): c.mark(lips + Q @ np.array([i - 2.5, -j, 0.]), (28, 18, 48), 6)
    # his hat is larger than he is
    u = 3 * max(p['loose'], 0) * (p['eyes'] != 'fierce'); K = F @ rot('z', 5 + 3 * p['sway']); k = lambda v: h((-1, 9 + u, 0)) + K @ np.array(v, float)
    for i in range(9): z = -24 + 6 * i; hgt = 22 * np.sqrt(max(1 - (z / 29) ** 2, .05)); c.tube([k((-3, 2 + abs(z) * .12, z)), k((-2, 2 + hgt, z * .94))], [5.4, 3.4], 'hat', new=i == 0)
    c.tube([k((3.4, 5 + abs(z) * .16 + 20 * np.sqrt(max(1 - (z / 30) ** 2, .02)), z)) for z in np.linspace(-27, 27, 15)], [1.7], 'foot'); c.tube([k((3.4, 1.4 + abs(z) * .16, z)) for z in np.linspace(-28, 28, 9)], [1.7], 'foot')
    b = k((5, 13, 0)); c.tube([b + K @ np.array([0, 4, 0]), b + K @ np.array([0, -5, 0])], [1.3], 'foot'); c.tube([b + K @ np.array([0, -4 + 5 * np.cos(a) * -1 + 4, 5 * np.sin(a)]) for a in np.linspace(-1.3, 1.3, 7)], [1.2], 'foot')
    for z in (-28, 28): c.tube([k((0, 4, z)), k((-1, -1 - 2 * abs(p['sway']), z * 1.04))], [2.2, 1.4], 'foot')
    c.tube(bezier([k((-2, 22, 4)), k((-6, 34, 6)), k((-14 - 5 * p['sway'], 36, 8)), k((-20 - 7 * p['sway'], 28, 9))], 7), [2.4, 3.8, 1.4], 'red')
    near = claw(1, 1.15); D = rot('z', p['aimN']); g = lambda v: near + D @ np.array(v, float); c.tube([g((-6, 0, 3)), g((16, 0, 3))], [1.3], 'steel'); c.blob(g((20, 0, 3)), (5.4, 4, 1.8), 'steel', R=D); tip = g((20, 0, 3))   # a teaspoon
    if p['glow'] > 0:
        for i in range(8):                                    # bubbles rise beside the tub, never in front of him
            a = i * .785 + p['glow']
            if abs(np.cos(a)) > .72: c.blob(q((48 * np.cos(a), 46 + 24 * p['glow'] * (.6 + .4 * np.sin(3 * a)), 28 * np.sin(a))), 2.4 + 2.4 * p['glow'], 'water')
    if p['sleep'] >= 0: sleepy(c, h((6, 36, 12)), p['sleep'])
    return f.finish(MATS, near, tip, far)


FACE = np.array([10., 61.])      # its middle, seen from the side


def clear(p):
    """The near claw keeps away from his face: below it in front, or up behind it."""
    x, y, z = p['handN']; d = np.array([x, y]) - FACE; up = d[1] > 6
    if up: x = min(x, -16.)
    else: x, y = max(x, 36.), min(y, 46.)
    return p | dict(handN=(x, y, z), aimN=p['aimN'] if up else min(p['aimN'], 12.))


def frames():
    F = moves(REST, reach=40, top=88, low=44, step=8, jump=5, heavy=.7, sink=1, down=dict(handN=(30, 42, 22), handF=(30, 48, -14), aimN=-20., aimF=-20.), slam=dict(handN=(48, 40, 14), handF=(48, 44, -10)))
    return {a: [clear(p) for p in ps] for a, ps in F.items()}
