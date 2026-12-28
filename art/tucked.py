"""The blanket that Aunt Winter lays round somebody. It is drawn over the hero, and the head stays free."""
from auntwinter import *

W, H, OX, OY = SIZE = (90, 80, 45, 8)
MATS = HUSH


def draw(p):
    f, c, T, g = stand(BASE | dict(lean=2) | p, SIZE, 1., tip=-14); o = g(0, 0); D = T; s = p.get('slip', 0.); h = lambda x, y, z=0.: o + D @ np.array([x, y - 14 * s, z], float); R = lambda y: (16.6 - .05 * y + .8 * np.sin(y * .5)) * min(1, np.sqrt(max(.05, (39 - y) / 9)))
    fold = lambda a: .8 * np.cos(a * 11); W_ = lambda a, y: h((R(y) + fold(a) * (1 - y / 44)) * np.sin(a), y, (R(y) + fold(a)) * .74 * np.cos(a)); A = np.arange(-2., 2.01, .19)
    for n, a in enumerate(A): c.tube([W_(a, y) * 1. for y in (37, 34, 26, 14, 5)], [2.4, 3.2, 3.6, 3.6, 3.4], 'mustard', new=n == 0)
    for a in np.arange(-1.6, 1.61, .02):
        for y in np.arange(4, 35, .5):
            u, v = int((a + 2) * 17 // 7) % 2, int((y + 2) // 7) % 2; q = W_(a, y) + (h(0, 0, 3.4) - h(0, 0)) * np.cos(a) + (h(3.4, 0) - h(0, 0)) * np.sin(a)
            if u and v: c.mark(q, hexc('fcf4dc') if np.cos(a * 11) > -.2 else hexc('dcc8a4'), 3)
            elif u or v: c.mark(q, .8, 3)
            elif np.cos(a * 11) < -.8: c.mark(q, -.8, 3)
    [c.tube([h(R(2) * np.sin(a), 3, R(2) * .72 * np.cos(a)), h(R(2) * 1.04 * np.sin(a), -.6, R(2) * .75 * np.cos(a))], [1.2, .8], 'creamw', new=a < -1.3) for a in np.arange(-1.5, 1.51, .23)]
    c.blob(h(-6, 34, 9), 3.4, 'mustard'); return f.finish(MATS, o, o, o)


def frames(): return dict(idle=[dict(slip=0.)] * 6, slip=[dict(slip=u, lean=-8 * u) for u in (.3, .7, 1.)])
