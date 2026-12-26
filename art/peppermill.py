"""Pepper Mill: turns the crank on its own head whenever it thinks, and then everybody has to sneeze. It is sorry every time."""
from snow import *

MATS = WINTER
SIZE = W, H, OX, OY = 150, 136, 78, 12
REST = BASE | dict(handN=(15, 26, 17), handF=(14, 24, -16), aimN=30., lean=1)


def draw(p):
    f = Figure(p, SIZE, 1.1, yaw=42, pitch=10); c, at, T = f.c, f.at, f.T
    for s in (-1, 1): f.leg(s, (0, 9, 6 * s), 5, 5, [2.6, 2.4], 'walnut', 'brass', (5, 2.4, 3.4))
    far, _, _ = f.arm(-1, (0, 34, -9), 11, 11, [2, 1.8], 'brass'); c.blob(far, 3.4, 'cream')
    for y0, y1, r0, r1, m in ((9, 13, 12.4, 12.4, 'brass'), (13, 23, 12, 9.4, 'walnut'), (23, 30, 9.4, 7.6, 'walnut'), (30, 39, 7.6, 10, 'walnut'), (39, 42, 11, 11, 'brass')): c.hull(at((0, (y0 + y1) / 2, 0)), drum((y1 - y0) / 2, r0, 20, r1), m, R=T)     # turned on a lathe: a column with a waist
    for y, r in ((16, 11.4), (28, 8.6), (34, 9.6)): line_ = [at((r * np.cos(a), y, r * np.sin(a))) for a in np.linspace(-1.5, 1.9, 14)]; [line(c, u, v, 1) for u, v in zip(line_, line_[1:])]
    hd, F, h = f.head((0, 52, 0)); c.blob(h((0, 0, 0)), (12.4, 11, 12.4), 'walnut', R=F)
    for s in (-1, 1): e = h((10, 1.4, 5 * s)); c.blob(e, (2.6, 4.6, 3.8), 'white', R=F); eye(c, e + F @ np.array([2.6, -.4, 0]), p['eyes'], 3, 5); c.tube([h((12, 7 + 1.4 * (p['eyes'] == 'open'), 2 * s)), h((10.4, 6.4, 8 * s))], [1], 'soot')      # its brows say sorry
    c.blob(h((13.6, -2.6, 0)), (2.4, 2, 2.6), 'brass'); c.tube([h((12.4, -6 + (2 if p['mouth'] < .4 else 0) * 0, -2.6)), h((12.8, -5.2, 0)), h((12.4, -6, 2.6))], [.8], 'soot')
    c.hull(h((0, 11.4, 0)), drum(1.8, 7, 16), 'brass', R=F); a = p['phase'] * 6.283 + 1.9 + 5 * p['glow'] + 1.6 * p['sway']; k = h((14 * np.cos(a), 18, 14 * np.sin(a)))
    c.tube([h((0, 12, 0)), h((0, 17, 0)), h((7 * np.cos(a), 19, 7 * np.sin(a))), k], [1.7, 1.7, 1.5, 1.4], 'brass'); c.tube([k, k + F @ np.array([0, 5, 0])], [1.2], 'brass'); c.blob(k + F @ np.array([0, 7, 0]), 3.2, 'walnut')
    c.hull(h((-3, 13, -3)), crag(3, 6.4, 2.6, 6.4, 18, .08), 'snow', R=F)
    if p['glow'] > 0 or p['mouth'] > .5:                                                                              # and there it goes
        for i in range(22): u = i * 2.4; r = 8 + 1.5 * i; c.blob(at((12 + r * .9 * abs(np.cos(u * .37)), 20 + 13 * np.sin(u), 13 * np.cos(u))), 1.1 if i % 3 else 1.6, 'soot')
    near, _, _ = f.arm(1, (0, 34, 9), 11, 11, [2, 1.8], 'brass'); D = rot('z', p['aimN']); g = lambda *v: near + D @ np.array(v, float); c.blob(near, 3.6, 'cream')
    c.poly([g(1, 1, 0), g(12, 6, 2), g(15, -1, 0), g(11, -9, -2), g(3, -5, 0)], 'aqua'); c.poly([g(1, 1, .6), g(12, 6, 2.6), g(8, -1, 1.4)], 'cream'); [c.blob(g(8 + 2 * i, -4 + 2.6 * i, 2), .9, 'cream') for i in range(3)]      # a handkerchief for the others
    if p['sleep'] >= 0: sleepy(c, h((6, 24, 8)), p['sleep'])
    return f.finish(MATS, near, g(13, 0, 0), far, ember=GLOW)


def frames(): return moves(REST, reach=23, top=46, low=15, step=9, jump=8, heavy=.8)
