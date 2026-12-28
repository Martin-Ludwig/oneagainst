"""Blankets, as everybody in Aunt Winter's house throws them. Drawn over whoever has one.

one, two, three: how many lie on Tau or Riva. The first is a shawl, the second goes round the hips, and with the third only the nose looks out.
fly: a blanket on its way, over: it lies on a foe, off: it slides down."""
from inside import *

W, H, OX, OY = SIZE = (130, 96, 65, 10)
MATS = HOUSE
REST = BASE | dict(n=0, fly=0., over=0., off=0.)
CHECK = {'mustard': ('fcf4dc', 'dcb044'), 'uphol': ('c4e8d0', '408478'), 'mauve': ('f8e0ec', '9c749c')}


def wrap(c, h, y0, y1, r0, r1, mat, open_=0., n=0):
    """A band of cloth round somebody, from y0 to y1, with checks and a fringe. open_: how far it gapes in front."""
    A = np.arange(-2.1, 2.11, .17); fo = lambda a, y: .9 * np.cos(a * 10 + n) * (1 - .6 * (y - y0) / (y1 - y0)); R_ = lambda y: np.interp(y, (y0, y1), (r0, r1)); P = lambda a, y, e=0.: h((R_(y) + fo(a, y) + e) * np.sin(a), y, (R_(y) + fo(a, y) + e) * .74 * np.cos(a)); lo = lambda a: y0 + open_ * max(0, 1 - abs(a + .1) / .5)
    c.new(); [c.tube([P(a, y) for y in np.linspace(lo(a), y1, 5)], [2.8, 3., 3., 2.8, 2.2], mat, new=False) for a in A]; hi, dk = (hexc(q) for q in CHECK[mat])
    for a in np.arange(-1.7, 1.71, .018):
        for y in np.arange(lo(a) + 1, y1 - 1, .45):
            u, v = int((a + 3) * R_(y) // 6.4) % 2, int((y - y0) // 6) % 2
            if u and v: c.mark(P(a, y, 3.), hi, 3)
            elif u or v: c.mark(P(a, y, 3.), -.8, 3)
    [c.tube([P(a, lo(a), 1), P(a, lo(a) - 4, 1.6)], [1.1, .7], 'creamw', new=a < -1.6) for a in np.arange(-1.7, 1.71, .2)]


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-14); h = lambda x, y, z=0.: g(x, y, z); G = facing(c); n = p['n']
    if n > 1: wrap(c, h, 5, 25, 19, 16, 'uphol', 0, 2)
    if n > 0: wrap(c, h, 18, 37, 18.4, 11.4, 'mustard', 9 if n < 3 else 0, 0); c.blob(h(-2, 37, 10), 3.2, 'mustard')
    if n > 2: wrap(c, h, 31, 48, 17.6, 15, 'mauve', 0, 1)
    if p['fly'] or p['over']:
        o = p['over']; sp = 27 * (.55 + .45 * max(p['fly'], o)); top = 44; hi, _ = CHECK['mustard'], 0; q = lambda u, v: h(-34 * (1 - p['fly']) * (o == 0) + sp * u, top - (34 * abs(u) ** 2.6 + 11 * v * v) * o * 1. + (8 * np.sin(3 * u + 1) - 10 * v + 14 * u * (1 - p['fly'])) * (1 - o) - 26 * p['off'] - 30 * o * max(0, v) ** 1.3 * (1 - .3 * abs(u)), 15 * v * (1 - .3 * o * (v > 0))); c.new()
        for u in np.linspace(-1, 1, 23): c.tube([q(u, v) for v in np.linspace(-1, 1, 13)], [2.6], 'mustard', new=False)
        for u in np.arange(-1, 1.01, .012):
            for v in np.arange(-1, 1.01, .03):
                a, b = int((u + 1) * 5) % 2, int((v + 1) * 3.4) % 2
                if a and b: c.mark(q(u, v) + G @ np.array([0, 1.4, 2.2]), hexc('fcf4dc'), 2.4)
                elif a or b: c.mark(q(u, v) + G @ np.array([0, 1.4, 2.2]), -.8, 2.4)
        [c.tube([q(s, v), q(s, v) + G @ np.array([1.4 * s, -4.4, 0])], [1.2, .7], 'creamw', new=v < -.9) for s in (-1, 1) for v in np.linspace(-1, 1, 7)]
    A = h(0, 20); return f.finish(MATS, A, A, A)


def frames():
    F = {n: [REST | dict(n=i + 1)] for i, n in enumerate(('one', 'two', 'three'))}; F['fly'] = [REST | dict(fly=u) for u in (.2, .6, 1.)]; F['over'] = [REST | dict(over=u) for u in (.7, 1.)]; F['off'] = [REST | dict(over=1., off=u, lean=12 * u) for u in (.4, 1.)]; F['idle'] = F['one']; return F
