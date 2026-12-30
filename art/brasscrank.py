"""The brass crank of the old sun: as tall as the two together. At one end a screw is missing."""
from smallstuff import *

W, H, OX, OY = SIZE = (176, 132, 88, 14)
MATS = STOVE | {'bra': (R('4c2c0c', '94601c', 'd8a038', 'fcd878', 'fffce0'), 1.3, .03), 'hole': (R('1c1018', '34202c'), 0., .02)}
REST = BASE | dict(lift=0., lift2=0.)


def draw(p):
    """lift: how high the left end is, lift2 the right one."""
    f, c, T, g = stand(p, SIZE, 1., tip=-14); a, b = np.array(g(-56, 14 + p['lift'], 0), float), np.array(g(54, 14 + p['lift2'], 0), float); d = b - a; k = lambda t, y=0., z=0.: a + d * t + np.array([0, y, 0]) + T @ np.array([0, 0, z])
    c.tube([k(0), k(.24, 3), k(.76, 3), k(1)], [6.4, 7.4, 7.4, 6.4], 'bra'); c.hull(k(0), drum(9, 15, 28), 'bra', R=T @ rot('x', 78)); c.hull(k(0, 2, 8.4), drum(1.4, 6, 20), 'hole', R=T @ rot('x', 78)); c.tube([k(0, 11 * np.sin(u), 9) + T @ np.array([11 * np.cos(u), 0, 0]) for u in np.linspace(0, 6.283, 25)], [1.6], 'bra')
    c.tube([k(1), k(1, 24), k(1, 30)], [6, 6, 5], 'bra'); c.hull(k(1, 48), drum(16, 9, 26, 7.4), 'walnut', R=T); [c.hull(k(1, y), drum(2, 9.6, 26), 'bra', R=T) for y in (31, 64)]; [c.tube([k(t, 9.6, 3), k(t + .20, 9.4, 3)], [1.5], 'whitew') for t in (.3,)]
    return f.finish(MATS, k(0), k(1, 48), k(.5))


def frames(): return dict(idle=[REST | dict()], one_end=[REST | dict(lift=9.), REST | dict(lift=14.)], both=[REST | dict(lift=24., lift2=24.), REST | dict(lift=26., lift2=22.)])
