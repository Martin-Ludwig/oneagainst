"""Clip: a paper clip as tall as a child. It would like to hold everything together, people as well."""
import numpy as np
from paper import *

MATS = DESK
SIZE = W, H, OX, OY = 136, 124, 72, 12
REST = BASE | dict(handN=(16, 20, 13), handF=(18, 24, -13), lean=0)


def bend(x0, x1, y0, y1, r, n=9):
    """Half a turn between two upright wires."""
    a = np.linspace(0, np.pi, n); return [((x0 + x1) / 2 + r * np.cos(t), y0 + y1 * np.sin(t), 0) for t in a]


def draw(p):
    f = Figure(p, SIZE, 1.2); c, at = f.c, f.at
    for s in (-1, 1): f.leg(s, (0, 9, 5 * s), 5.4, 5.4, [2.4, 2.2], 'steel', 'ink', (5.6, 2.4, 3.2))
    far, _, _ = f.arm(-1, (0, 30, -7), 10, 11, [2.2, 2], 'steel'); c.blob(far, 3.8, 'paper')
    k = p['sway']; w = lambda v: at((v[0] - (3 * k + .8 * p['loose']) * (v[1] / 50) ** 2, v[1], v[2]))
    wire = [(-13, 40, -3)] + [(x, y, -3) for x, y, _ in bend(-13, 13, 17, -9, -13)] + [(13, 52, -2)] + [(x, y, 0) for x, y, _ in bend(9, -9, 52, 10, 11)][:0]
    wire += [(13 * np.cos(t), 52 + 12 * np.sin(t), -2 + 2 * t / 3.14) for t in np.linspace(.2, np.pi, 9)] + [(-13 + .01, 50, 1), (-8, 26, 2)]
    wire += [(-1 + 7.4 * np.cos(t), 25 - 7 * np.sin(t), 3) for t in np.linspace(np.pi, 2 * np.pi - .001, 1)] + [(-1 - 7.2 * np.cos(t), 25 - 7 * np.sin(t), 3) for t in np.linspace(0.1, np.pi, 8)] + [(6.4, 44, 4)]
    c.tube([w(v) for v in wire], [3], 'copper'); c.blob(w((6.4, 44, 4)), 3.1, 'copper', new=False)
    c.blob(w((-13, 40, -3)), 3.1, 'copper', new=False)
    F = f.T; g = lambda v: w((0, 0, 0)) * 0 + w(v)
    for s, x, y in ((-1, 9.6, 47), (1, 2.4, 45.6)):                      # two eyes that rest on the wire
        z = 7 * s if s > 0 else -1; q = g((x, y, z)); c.blob(q, (5, 6.6, 5), 'white', R=F); eye(c, q + F @ np.array([3.8, -.2, 2.6]), p['eyes'], 3, 5)
        up = 9.4 if p['eyes'] != 'fierce' else 7.4; tilt = -2.6 if p['eyes'] != 'fierce' else 2.8; c.tube([g((x - 4.4, y + up + tilt * s * .6, z + 2)), g((x + 4.4, y + up - tilt * s * .2 + 1, z + 2))], [1.9, 1.5], 'black')
    if p['mouth'] > .2: c.blob(g((9, 36, 6)), (1.8, 1 + 2.4 * p['mouth'], 2.4), 'black')
    # one sheet that it has already caught
    a, b = w((-3, 36, -1)), w((-9, 12, 0)); s = F @ np.array([7, 0, 3]); c.poly([a - s, a + s, b + s * 1.1, b - s * 1.1], 'paper')
    for t in (.25, .45, .65): q = a + (b - a) * t + c.toward(1.5); c.dot(q, 7 - int(4 * (t > .6)), 1, LINE)
    near, _, _ = f.arm(1, (0, 30, 8), 10, 11, [2.2, 2], 'steel'); c.blob(near, 4, 'paper')
    if p['glow'] > 0: [c.tube([g((24 * np.cos(a), 36 + 24 * np.sin(a), 8)), g((29 * np.cos(a), 36 + 29 * np.sin(a), 8))], [1.4], 'spark') for a in np.arange(8) * .785 + p['glow']]
    if p['sleep'] >= 0: sleepy(c, g((8, 66, 8)), p['sleep'])
    return f.finish(MATS, near, near, far)


def frames(): return moves(REST, reach=24, top=46, low=11, step=9, jump=9)
