"""Whisk: cannot stand still. In its cage of wire sits the yolk that it once beat too long, and that one does the looking around."""
from oven import MATS as BAKERY
from snow import *

MATS = BAKERY | {'wire': (R('3c4868', '7080a0', 'b0c0d4', 'e8f0f8', 'ffffff'), .8, .08), 'yolk': (R('c0701c', 'f0a02c', 'ffd048', 'fff098', 'fffcd8'), .7, .12), 'grip': (R('3c2420', '744430', 'b4784c', 'e4b07c'), .3, .05)}
SIZE = W, H, OX, OY = 150, 156, 80, 12
REST = BASE | dict(handN=(15, 26, 13), handF=(16, 32, -12), aimN=78., footN=(4, 0, 5), footF=(1, 0, -5), lean=5, spin=0.)


def draw(p):
    f = Figure(p, SIZE, 1.2); c, at = f.c, f.at; j = p['sway']; t = p['phase'] * 6.283; sp = p['spin'] + p['phase'] * 1.2
    for s in (-1, 1): f.leg(s, (0, 14, 3.4 * s), 7.4, 7.4, [1.7, 1.5], 'wire', 'grip', (4.6, 2.2, 2.8))
    far, _, _ = f.arm(-1, (0, 36, -5), 10, 10, [1.5, 1.3], 'wire'); c.blob(far, 3, 'cream')
    c.tube([at((0, 12, 0)), at((0, 20, 0)), at((0, 34, 0)), at((0, 40, 0))], [5.8, 5, 4.6, 5.6], 'grip'); [c.hull(at((0, y, 0)), drum(.9, r, 14), 'brass', R=f.T) for y, r in ((13, 6.4), (41, 6.6))]; [c.mark(at((5.2 * np.cos(a), y, 5.2 * np.sin(a))), -1) for y in (22, 28, 34) for a in np.linspace(-1.2, 2.6, 16)]
    c.hull(at((0, 43, 0)), drum(2, 5.4, 14, 4.2), 'steel', R=f.T)
    B = f.T @ rot('z', -7 * j); base = at((0, 44, 0)); h = lambda *v: base + B @ np.array(v, float); F = B @ rot('y', -26 + p['turn'])
    wires = []; n = 5
    for i in range(n):                                                                             # loops of wire, wide in the middle
        a = i * np.pi / n + sp; ca, sa = np.cos(a), np.sin(a)
        for s in (-1, 1): wires.append(([h(r * ca * s, y, r * sa * s) for r, y, _ in bezier([(1.6, 0, 0), (9, 12, 0), (22, 22, 0), (20, 46, 0), (0, 44, 0)], 18)], sa * s))
    y0 = h(1.6 * j, 21 + 1.4 * np.sin(2 * t), 0); c.blob(y0, (9.4, 9 - .8 * np.sin(2 * t), 9.4), 'yolk', R=B); c.blob(y0 + F @ np.array([-3, 6, 4.4]), (2.4, 1.4, 2.4), 'white', R=F)
    for s in (-1, 1): eye(c, y0 + F @ np.array([9.6, 1.4, 4 * s]), p['eyes'], 3, 5)
    c.dot(y0 + F @ np.array([9.6, -3.6, 0]), 3, 2 + int(3 * p['mouth']), (112, 44, 32))
    for q, _ in wires: c.tube(q, [1.05], 'wire', new=True)
    c.blob(h(0, 44.6, 0), 2, 'steel'); c.blob(h(-9, 36, 10), (3.4, 2.4, 2.8), 'snow'); c.tube([h(-9, 35, 11), h(-9.4, 31, 12)], [1.2, 1.6], 'snow')                                    # a last bit of beaten egg white
    near, _, _ = f.arm(1, (0, 36, 5), 10, 10, [1.5, 1.3], 'wire'); D = rot('z', p['aimN']); g = lambda *v: near + D @ np.array(v, float); c.tube([g(-4, 0, 0), g(11, 0, 0)], [1.3], 'wood'); c.blob(g(15, .4, 0), (5, 1.6, 4), 'wood', R=D); c.blob(near, 3.2, 'cream')
    if p['spin'] > .3: [c.tube([h((17 + 3 * k) * np.cos(a), 20 + 9 * k, (17 + 3 * k) * np.sin(a)) for a in np.linspace(sp * 3 + 2 * k, sp * 3 + 2 * k + 1.9, 9)], [.4, 1.1, .3], 'white') for k in range(3)]
    if p['sleep'] >= 0: sleepy(c, h(8, 46, 8), p['sleep'])
    return f.finish(MATS, near, g(19, 0, 0), far, ember=hexc('d0dcf0'))


def frames():
    F = moves(REST, reach=26, top=54, low=16, step=14, jump=10, heavy=1.2, idle=lambda t: dict(pos=(1.6 * np.sin(12.566 * t), 0, 0), spin=.1 * np.sin(6.283 * t)))
    for k in ('slash', 'stab', 'final', 'cast', 'gather', 'raise'): F[k] = [q | dict(spin=.5 + .5 * i) for i, q in enumerate(F[k])]
    return F
