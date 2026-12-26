"""The Surveyor: an inchworm that measures the world with its own body. It has grown on the way, so no number is right.
Long it stands up like a rule, short it is an arch."""
import numpy as np
from paper import *

MATS = DESK | {'skin2': (R('1c3c2c', '3c7c38', '7cbc44', 'bce868', 'f4ffb4'), .3, .06), 'belly': (R('6c7c34', 'a8b850', 'e0e480', 'fcfcc0', 'ffffec'), .2, .08)}
SIZE = W, H, OX, OY = 236, 176, 122, 14
REST = BASE | dict(handN=(30, 60, 16), handF=(34, 70, -14), aimN=70., lean=0)
SHORT = BASE | dict(handN=(34, 34, 16), handF=(37, 42, -14), aimN=70., lean=0, short=True)


def draw(p):
    f = Figure(p, SIZE, 1.); c = f.c; o = np.array(f.o, float); q = f.q; k = p['lean'] * 1.0; sw = p['sway']
    a = lambda v: o * (1, 0, 1) + np.array(v, float) * (1, q, 1) + (0, o[1], 0) + (k * .55 * (v[1] / 60), 0, 0)
    if p.get('short'): path = bezier([a((-30, 8, 0)), a((-42, 78, 0)), a((14 + k * .3, 92, 0)), a((12 + k * .3, 30, 0))], 40); head = a((15 + k * .4, 40, 0)); path = path[:36]; r0 = 13.4
    else: path = bezier([a((-34, 8, 0)), a((-6, 6, 0)), a((-26 - 3 * sw, 52, 0)), a((4 + k * .5, 98, 0))], 40); head = a((9 + k * .6, 106, 0)); r0 = 10.4
    n = 13; L = np.linspace(0, len(path) - 1, n)
    for i, t in enumerate(L):                                              # one ring after the other, every fourth one with a mark
        j = int(round(t)); d = path[min(j + 1, len(path) - 1)] - path[max(j - 1, 0)]; d /= np.linalg.norm(d) + 1e-6; m = 'skin2' if i % 4 != 2 else 'belly'
        up = np.array([-d[1], d[0], 0]); B = np.stack([d, up, [0, 0, 1]], 1); r = r0 * (1 - .1 * (i / n)); c.blob(path[j], (r * (.82 if p.get('short') else 1.0), r, r), m, R=B, new=True)
    foot = path[0]
    for x in (-9, 1, 10):
        for s in (-1, 1): c.blob(np.array([foot[0] + x, 3.4, 8.5 * s]), (4.6, 3.6, 3.8), 'belly')
    chest = path[-1] if not p.get('short') else path[-1]

    def limb(s):
        sh = chest + (4, -8, 7 * s); hand = np.array(p['handN' if s > 0 else 'handF'], float) + o; el = lerp(sh, hand, .5) + (-2, -7, 5 * s); c.tube([sh, el, hand], [3.4, 2.8], 'skin2'); c.blob(hand, 4, 'yellow'); return hand
    far = limb(-1); c.hull(far + (3, 5, 0), slab(8, 10, 1, .4), 'paper', R=rot('y', -30) @ rot('z', -10))
    for i in range(4): c.dot(far + np.array([3, 10 - 3 * i, 2.4]), 6, 1, LINE)
    F = rot('z', -p['lean'] * .5) @ rot('y', -16 + p['turn']) @ rot('z', -p['nod']); h = lambda v: head + F @ np.array(v, float)
    c.blob(h((0, 0, 0)), (14, 13, 13.6), 'skin2', R=F); c.blob(h((6, -5, 0)), (9, 7, 9), 'belly', R=F)
    for s in (-1, 1):
        c.blob(h((10.4, 3, 6 * s)), (4, 6, 5), 'white', R=F); eye(c, h((14, 2.6, 6 * s)), p['eyes'], 4, 6); ring(c, h((13, 3, 6 * s)), F @ np.array([.2, 1, 0]), F @ np.array([0, 0, 1.]), 7, .8, 'brass', 15)
    c.tube([h((13.6, 3.4, -1)), h((13.6, 3.4, 1))], [.8], 'brass'); c.dot(h((15, -6, 0)), 4, 1 + int(3 * p['mouth']), INK)
    K = F @ rot('z', 8); kk = lambda v: h((-1, 8, 0)) + K @ np.array(v, float)                                  # the hard hat
    c.hull(kk((3, 0, 0)), drum(1.3, 18, 18), 'yellow', R=K); c.blob(kk((0, 1, 0)), (14.6, 12, 14.6), 'yellow', R=K); c.tube([kk((-13, 6, 0)), kk((-5, 13.4, 0)), kk((6, 12.6, 0)), kk((13.6, 5, 0))], [2.4], 'white')
    near = limb(1); D = rot('z', p['aimN']); g = lambda v: near + D @ np.array(v, float)                          # a folding rule, half open
    pts = [(-12, 0), (10, 0), (28, 9), (47, 1)]
    for i, (u, v) in enumerate(zip(pts, pts[1:])):
        A, B = g((*u, 0)), g((*v, 0)); d = (B - A) / np.linalg.norm(B - A); m = (A + B) / 2; Q = np.stack([d, np.array([-d[1], d[0], 0]), [0, 0, 1]], 1); c.hull(m, slab(np.linalg.norm(B - A) / 2 + 1, 2.7, 1.3, .3), 'paper' if i % 2 else 'yellow', R=Q)
        for t in np.linspace(.12, .88, 6): c.dot(A + (B - A) * t + c.toward(2.4), 1, 2, INK)
        c.blob(B, 2, 'brass')
    tip = g((47, 1, 0))
    if p['glow'] > 0: [c.tube([tip + rot('z', b * 57.3) @ np.array([5, 0, 0]), tip + rot('z', b * 57.3) @ np.array([6 + 9 * p['glow'], 0, 0])], [1.5, .5], 'spark') for b in np.arange(6) * 1.047 + p['glow']]
    if p['sleep'] >= 0: sleepy(c, h((10, 26, 10)), p['sleep'])
    return f.finish(MATS, near, tip, far)


def frames(): return moves(REST, reach=42, top=92, low=34, step=9, jump=2, heavy=.8, sink=3, down=dict(lean=26, handN=(38, 30, 16), handF=(42, 34, -14), aimN=-20.))
def frames_short(): return moves(SHORT, reach=44, top=60, low=18, step=9, jump=2, heavy=.8, sink=3, down=dict(lean=12, handN=(36, 14, 18), handF=(38, 16, -14), aimN=0.))
