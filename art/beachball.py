"""Beach Ball: has been in the middle of its flight since the last day of July and would like to land at last."""
from snow import *

MATS = WINTER
SIZE = W, H, OX, OY = 150, 130, 78, 12
REST = BASE | dict(handN=(12, 15, 25), handF=(21, 25, -16), aimN=30., lean=0)
FIELDS = ('sun', 'cream', 'aqua', 'cream', 'candy', 'cream', 'wool', 'cream')


def draw(p):
    f = Figure(p, SIZE, 1.12, yaw=42, pitch=10); c, at = f.c, f.at; fly = 9 + 4 * np.sin(p['phase'] * 6.283) if p['sleep'] < 0 else 1.4; r = 19.; o = at((0, r + fly, 0)); T = f.T @ rot('z', 10 * p['sway'] - 14); q = lambda *v: o + T @ np.array(v, float)
    far, _, _ = f.arm(-1, (2, r + fly - 1, -r + 2), 10, 9, [1.8, 1.7], 'aqua'); c.blob(far, 3.4, 'cream')
    F0 = f.T @ rot('y', -14)                                                                                                     # eight fields from pole to pole, each a little fuller than its seam
    S = lambda a, b: np.array([np.cos(b) * np.cos(a), np.sin(b), np.cos(b) * np.sin(a)])
    for i in range(8):
        A = np.linspace(i, i + 1, 6) * np.pi / 4 - .3; B = np.linspace(-np.pi / 2, np.pi / 2, 19); first = True
        for a, a1 in zip(A, A[1:]):
            for b, b1 in zip(B, B[1:]): c.poly([q(*(S(u, v) * r)) for u, v in ((a, b), (a, b1), (a1, b1), (a1, b))], FIELDS[i], normal=T @ S((a + a1) / 2, (b + b1) / 2), new=first); first = False
        c.tube([q(*(S(A[0], b) * (r - .3))) for b in B[1:-1]], [.7], 'wool')
    c.hull(q(0, r - .4, 0), drum(1, 4, 14), 'cream', R=T); c.tube([q(0, r, 0), q(0, r + 3, 0)], [1.5, 1.2], 'cream')
    Fc = F0; e_ = lambda v: o + Fc @ np.array(v, float)
    for s in (-1, 1): e = e_((r - 3, 3, 6.2 * s)); c.blob(e, (3, 5.4, 4.6), 'white', R=Fc); eye(c, e + Fc @ np.array([3.2, -.6 + 1.4 * (p['eyes'] == 'open'), 0]), p['eyes'], 3, 5)
    c.blob(e_((r - .8, -5.4, 0)), (1.6, 1.6 + 2.4 * p['mouth'], 2.6), 'maw', R=Fc)
    for i, (x, z, k) in enumerate(((-15, 3, 11), (-10, 11, 8), (-17, -5, 7))): c.hull(q(x, -4 + 5 * (i == 1), z), crag(9 + i, k * .5, k * .72, k * .5, 9, .1), 'ice', R=T @ rot('z', 28 + 14 * i))      # a piece of ice still holds it at the back
    for i in range(3): t = p['phase'] * 6.283 + i * 2; c.tube([np.array([-20 - 4 * i, 6 + 8 * i, 8]) + f.o, np.array([-27 - 5 * i, 6 + 8 * i, 8]) + f.o], [.8, .3], 'air')
    near, _, _ = f.arm(1, (2, r + fly - 1, r - 2), 10, 9, [1.8, 1.7], 'aqua'); c.blob(near, 3.8, 'cream')
    if p['sleep'] >= 0: sleepy(c, q(8, r + 4, 6), p['sleep'])
    return f.finish(MATS, near, near + rot('z', p['aimN']) @ np.array([6, 0, 0]), far, ember=GLOW)


def frames(): return moves(REST, reach=27, top=50, low=14, step=14, jump=18, heavy=1.2, sink=0)
