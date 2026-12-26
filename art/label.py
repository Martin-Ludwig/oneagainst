"""Label: a tag that has come off and looks for something to belong to. Its string is arms and hair at once."""
from depot import *

MATS = STORE
SIZE = W, H, OX, OY = 150, 126, 78, 12
REST = BASE | dict(handN=(17, 17, 17), handF=(17, 24, -15), aimN=14., lean=2, footN=(3, 0, 5), footF=(1, 0, -5))


def draw(p):
    f = Figure(p, SIZE, 1.14, yaw=54, pitch=9); c, at, T = f.c, f.at, f.T; s0 = p['sway']
    for s in (-1, 1): f.leg(s, (0, 10, 6 * s), 5.4, 5.4, [1.7, 1.6], 'cork', 'plum', (5, 2.4, 3.2))
    bend = lambda y: -3.4 * (s0 + .25 * p['loose']) * (y / 40) ** 2; q = lambda x, y, z: at((x + bend(y), y, z))
    prof = [(9, 14.6), (20, 15), (32, 15), (44, 14.4), (53, 8.4), (57, 5)]                                               # stiff card with two corners cut, thick enough to cast a shadow
    far, _, _ = f.arm(-1, (0, 31, -15), 11, 11, [1.6, 1.5], 'cork'); c.blob(far, 3.4, 'old')
    c.new()
    for (y0, w0), (y1, w1) in zip(prof, prof[1:]):
        for x, m in ((-1.6, 'old'), (1.6, 'paper')): c.poly([q(x, y0, -w0), q(x, y1, -w1), q(x, y1, w1), q(x, y0, w0)], m, normal=(1 if x > 0 else -1, .25, .35), new=False)
        for z in (-1, 1): c.poly([q(-1.6, y0, z * w0), q(1.6, y0, z * w0), q(1.6, y1, z * w1), q(-1.6, y1, z * w1)], 'old', new=False)
    c.poly([q(-1.6, 9, -14.6), q(1.6, 9, -14.6), q(1.6, 9, 14.6), q(-1.6, 9, 14.6)], 'old', new=False)
    rim = [(11.4, 12.4), (43, 12.2), (51, 7.4)]
    for z in (-1, 1): [line(c, q(2, a, z * u), q(2, b, z * v), RED) for (a, u), (b, v) in zip(rim, rim[1:])]              # a thin red frame, printed with care
    line(c, q(2, 11.4, -12.4), q(2, 11.4, 12.4), RED)
    ring(c, q(2, 50.6, 0), (0, 1, 0), T @ np.array([0, 0, 1.]), 3.6, 1.5, 'brass'); c.blob(q(1.6, 50.6, 0), (1, 2.4, 2.4), 'ink')
    w = 2 * np.sin(p['phase'] * 6.28); k = q(1, 51, 0)                                                                     # the string that has come undone still points somewhere
    c.tube(bezier([k, k + (5, 13, 1), k + (-4 - 4 * s0, 21 + w, 3), k + (-17 - 9 * s0, 17 + w, 5), k + (-24 - 10 * s0, 7 - w, 6)], 13), [1.3], 'cork'); c.tube(bezier([k, k + (3, 11, -3), k + (-8 - 5 * s0, 17 - w, -5), k + (-17 - 9 * s0, 8 - w, -5)], 11), [1.2], 'cork')
    e = k + (-24 - 10 * s0, 7 - w, 6); [c.tube([e, e + v], [.7], 'cork') for v in ((-4, 1, 0), (-4, -2, 1), (-2.4, -4, 0))]
    for s in (-1, 1):
        c.blob(q(2, 36, 5.6 * s), (1.6, 5, 4.2), 'white', R=T); eye(c, q(3.6, 36, 5.6 * s), p['eyes'], 3, 5)
        if p['eyes'] != 'shut': lo = p['eyes'] == 'fierce'; c.tube([q(3, 43.4 + (-2 if lo else 1.4), 3.4 * s), q(3, 42.6 + (1 if lo else -1.6), 8.6 * s)], [.9], 'plum')
    c.blob(q(2, 28.4, 0), (1.2, 1.1 + 2.8 * p['mouth'], 2.8), 'stamp', R=T)
    for z in (-10, 10): c.blob(q(1.8, 31, z), (.8, 1.5, 2.2), 'rose', R=T)
    line(c, q(2.2, 22.6, -9), q(2.2, 22.6, 9), PEN)                                                                       # "Belongs to" and then nothing
    for i in range(8): c.mark(q(2.2, 16.6, -9 + 2.6 * i), PEN)
    near, _, _ = f.arm(1, (0, 31, 15), 11, 11, [1.6, 1.5], 'cork'); c.blob(near, 3.6, 'old'); tip = opener(c, near, p['aimN'], 25)
    if p['glow'] > 0:
        for i in range(6): a = i * 1.05 + p['glow']; o = q(14 * np.sin(a * 2), 34 + 26 * np.sin(a), 28 * np.cos(a)); c.hull(o, slab(.5, 3.4, 4.6, .1), 'paper', R=T @ rot('x', 40 * i)); c.mark(o + (1, 0, 0), RED)
    if p['sleep'] >= 0: sleepy(c, q(4, 60, 6), p['sleep'])
    return f.finish(MATS, near, tip, far, ember=GLOW)


def frames(): return moves(REST, reach=25, top=50, low=13, step=10, jump=9, heavy=.8)
