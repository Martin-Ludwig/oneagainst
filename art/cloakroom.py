"""The Cloakroom Attendant: a lady made of nothing but coat hangers, behind a counter with numbers. She has never mixed up a coat in her life."""
from nest import *

W, H, OX, OY = SIZE = (188, 178, 98, 12)
MATS = NEST | {'hangw': (R('4c2c28', '84543c', 'bc8854', 'e4bc84', 'fce8bc'), .3, .06), 'hangt': (R('144048', '20686c', '3c9c94', '84d0bc', 'd4f4dc'), .3, .05), 'counter': (R('2c1c38', '4c3058', '745080', 'a07cac', 'd0b0d4'), .25, .05), 'faceh': (R('b08c80', 'dcc0a8', 'f8e8d0', 'fffaf0'), .05, .05)}
REST = BASE | dict(lean=0, la=(-34, 74), ra=(34, 74), tag=0., hook=0., counter=True)
DIGIT = {'9': ('###', '# #', '###', '  #', '###'), '4': ('# #', '# #', '###', '  #', '  #'), '7': ('###', '  #', '  #', ' # ', ' # '), '2': ('###', '  #', '###', '#  ', '###')}


def plate_(c, o, Q, d, r=6.4, m='goldn'):
    c.blob(o, (r, r, 1.6), m, R=Q); F = facing(c)
    for j, row in enumerate(DIGIT[d]):
        for i, ch in enumerate(row):
            if ch == '#': [c.mark(o + Q @ np.array([(i - 1) * .27 * r + u, (2 - j) * .25 * r + w, 1.9]), hexc('3c1c30'), 12) for u in np.arange(-.12 * r, .13 * r, .28) for w in np.arange(-.12 * r, .13 * r, .28)]


def hanger_(c, o, Q, w, m, drop=.42):
    """One hanger: two shoulders, a bar, and it is as wide as w on each side."""
    q = lambda x, y, z=0.: o + Q @ np.array([x, y, z], float); c.tube([q(-w, -drop * w), q(-w * .4, -.10 * w), q(0, 0), q(w * .4, -.10 * w), q(w, -drop * w)], [2.4, 3., 3.2, 3., 2.4], m); c.tube([q(-w * .96, -drop * w), q(w * .96, -drop * w)], [1.1], 'goldn')


def draw(p):
    f, c, T, g = stand(p, SIZE, .92, tip=-14); D = T @ rot('z', p['lean']); k = lambda x, y, z=0.: g(6, 10) + D @ np.array([x, y * p['squash'], z], float)
    # a gown of hangers, each one wider than the one above it
    c.tube([k(0, 0), k(0, 112)], [2.6], 'silvern')
    for i in range(7): y = 22 + 11 * i; w = 34 - 3.1 * i if i < 5 else (19, 24)[i - 5]; hanger_(c, k(0, y + 8, 2 * (i % 2)), D @ rot('y', 7 * (-1) ** i), w, ('hangw', 'hangt')[i % 2])
    n = D @ rot('z', p['nod']); h0 = k(0, 116); v = lambda x, y, z=0.: h0 + n @ np.array([x, y, z], float); c.blob(v(0, 0), (13, 14.6, 12.6), 'faceh', R=n); c.tube([v(-12, 6, 2), v(-6, 13, 7), v(3, 15, 6), v(12, 7, 1)], [4, 5, 5, 4], 'hangw'); c.blob(v(3, 20), (8, 6, 7), 'hangw', R=n)
    a = np.linspace(-1.2, 3.6, 16); c.tube([v(3, 25), v(3, 31), *[v(-3 + 7 * np.cos(u), 38 + 7 * np.sin(u)) for u in a[2:]]], [1.8], 'silvern')           # the hook as her hairdo
    F = lambda x, y: v(-2 + x, y, 12.6 - .03 * x * x); look(c, F, p, 0, 0, 2.7, 9.6, .2); lips(c, F, p, 0, -7, 2.4); [c.tube([v(-2 + 5 * s - 3, 5.4, 12.6), v(-2 + 5 * s + 3, 5.8, 12.6)], [.9], 'hangw') for s in (-1, 1)]; c.tube([v(-10, -13, 7), v(-2, -15, 11), v(8, -13, 7)], [2], 'goldn'); [c.blob(v(12.4 * s, -4, 3), 1.8, 'gem') for s in (-1, 1)]
    A, B = g(*p['la'], 20), g(*p['ra'], 18)
    for s, e in ((-1, A), (1, B)): o = k(20 * s, 84, 4); m = lerp(o, e, .5) + T @ np.array([6 * s, -8, 4]); c.tube([o, m], [3], 'hangw'); c.blob(m, 3.4, 'goldn'); c.tube([m, e], [2.8], 'hangt'); c.tube([e, e + T @ np.array([0, 5, 1]), e + T @ np.array([-5, 8, 1]), e + T @ np.array([-8, 4, 1])], [1.8], 'silvern')
    if p['tag']: q = A + T @ np.array([-8, -4, 5]); c.tube([A + T @ np.array([-7, 5, 2]), q], [.8], 'silvern'); plate_(c, q + T @ np.array([0, -5, 0]), facing(c), '9', 9)
    if p['counter']:
        K = facing(c, 0, -14); o = lambda x, y, z=0.: f.o + K @ np.array([x, y, z], float); c.hull(o(0, 22, 24), slab(50, 22, 8, 1), 'counter', R=K); c.hull(o(0, 46, 24), slab(54, 2.8, 12, 1), 'hangw', R=K); c.hull(o(0, 2, 24), slab(51, 2.4, 9, .6), 'inkn', R=K); [plate_(c, o(x, 25, 33.4), K, d, 7.4) for x, d in ((-33, '2'), (-11, '4'), (11, '7'))]; c.blob(o(33, 31, 33), 2, 'silvern'); c.tube([o(33, 31, 33), o(33, 24, 35), o(37, 22, 35), o(39, 26, 35)], [1.4], 'silvern')
        c.blob(o(40, 51, 25), (5.4, 4.4, 5.4), 'goldn'); c.blob(o(40, 56, 25), 1.6, 'goldn')                                                         # a bell to ring for somebody
    if p['sleep'] >= 0: sleepy(c, v(20, 22, 4), p['sleep'])
    return f.finish(MATS, A, B, v(0, 0, 12))


def frames():
    s = lambda t: np.sin(6.283 * t)
    F = acts(REST, dict(la=(-26, 104), lean=-6, eyes='fierce', pos=(6, 0, 0)), dict(la=(-72, 78), lean=9, eyes='fierce', pos=(-10, 0, 0)), dict(la=(-40, 126), ra=(46, 124), lean=-6, eyes='fierce', mouth=.6), dict(la=(-74, 62), ra=(20, 100), lean=14, eyes='shut', mouth=1., pos=(-14, 0, 0)), dict(lean=-10, eyes='shut'), (dict(la=(-16, 84), ra=(20, 84), eyes='shut'), dict(la=(-8, 88), ra=(12, 88), eyes='glad')), dict(lean=-4, squash=.86, nod=16, eyes='shut', la=(-32, 60), ra=(38, 60)), lambda t: dict(lean=1.2 * s(t), nod=1.5 * s(t)))
    F['takes'] = [REST | dict(la=(-70, 84), lean=8, eyes='open'), REST | dict(la=(-34, 94), tag=1., mouth=.6)]; F['holds'] = [REST | dict(la=(-34, 92), tag=1., nod=1.5 * s(i / 4)) for i in range(4)]; return F
