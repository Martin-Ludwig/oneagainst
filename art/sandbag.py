"""Sandbag: plump, warm and slow. It has crossed its two lower corners, and it would like you to stay."""
from yard import *

W, H, OX, OY = SIZE = (160, 120, 84, 12)
MATS = YARD
REST = BASE | dict(lean=0, big=0., la=(6, 15), lb=(-6, 17), shield=0., sag=0.)


def cloth(c, h, pts):
    """The weave, a few short stitches."""
    for x, y, z in pts: [c.mark(h(x + u, y - u * .3, z), -1, 1.6) for u in np.arange(0, 4, .5)]


def draw(p):
    b = p['big']; k = 1 + .22 * b; f, c, T, g = stand(p, SIZE, 1.04, tip=-12); D = T; o = g(0, 20 * k); q = p['squash']; h = lambda x, y, z=0.: o + D @ np.array([x * k / q ** .5, y * k * q, z * k], float)
    for s in (-1, 1): boot(c, f.o + T @ np.array([10 * s * k, 2, 5]), T, 'sackc2', 1.2)
    c.blob(h(0, -3 - p['sag'], 0), (22 * k, 17 * k * q, 16 * k), 'sackc', R=D); c.blob(h(0, 8, 0), (17 * k, 13 * k * q, 13 * k), 'sackc', R=D, new=False)
    for s in (-1, 1): c.tube([h(6 * s, 18, 0), h(15 * s, 24, 0), h(20 * s, 31 - 2 * p['sag'], 0)], [5.4 * k, 3.8 * k, 1.6], 'sackc')                                       # the two corners at the top
    c.tube([h(12 * np.sin(a), 18.6, 10 * np.cos(a)) for a in np.linspace(-1.7, 1.7, 17)], [1.7 * k], 'hemp')                                                       # tied up below them
    [c.mark(h(x, -13 + .02 * x * x, 14.8 - .014 * x * x), hexc('7c5838'), 3) for x in np.arange(-16, 16.1, .5) if int(x + 40) % 4 < 2]; cloth(c, h, ((-15, 6, 9), (10, -8, 14), (13, 4, 10), (-12, -10, 13)))
    face(c, lambda x, y: h(x / k, 8.4 + y * .8 / k, 13.4), 5, p['eyes'], p['mouth'])
    if b: c.tube([h(23 * np.sin(a), -6, 17 * np.cos(a)) for a in np.linspace(-1.6, 1.6, 23)], [2.4], 'hemp'); c.hull(h(13, -9, 14), slab(6, 5, 1.2, 1), 'castm', R=D); [c.tube([h(9 + 2 * i, -7 - i, 17), h(10 + 2 * i, -11 - i, 17)], [.6], 'hot') for i in (0, 1, 2)]           # an iron weight hangs from it as well
    def corner(e, s, z): a = h(19 * s, -4, 6); e = g(*e, z); m = lerp(a, e, .5) + D @ np.array([3 * s, -5, 6]); c.tube(bezier([a, m, m, e], 9), [6.6 * k, 5.6 * k, 3.], 'sackc2'); c.blob(e, 3.2, 'sackc2', new=False); return e
    A, B = corner(p['la'], -1, 21), corner(p['lb'], 1, 24); tip = A
    if p['shield'] > 0: s_ = g(-23, 20, 22); E = facing(c) @ rot('z', 8); [(c.hull(s_ + E @ np.array([1.5 * (i % 2), y, 0]), slab(13, 6.6, 7, 5), ('sackc2', 'sackc', 'sackc2')[i], R=E), c.tube([s_ + E @ np.array([13 + 1.5 * (i % 2), y - 3, 2]), s_ + E @ np.array([13 + 1.5 * (i % 2), y + 3, 2])], [1.6], 'hemp')) for i, y in enumerate((-12.6, 0, 12.6))]; tip = s_                     # three smaller ones
    if p['sleep'] >= 0: sleepy(c, h(12, 22, 6), p['sleep'])
    return f.finish(MATS, A, tip, B)


def frames():
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(pos=(-5, 0, 0), lean=-8, la=(-16, 30), lb=(4, 17), eyes='fierce'), dict(pos=(11, 0, 0), lean=12, la=(-40, 20), lb=(4, 15), eyes='fierce', mouth=1.), dict(pos=(-3, 5, 0), lean=-8, la=(-28, 36), lb=(28, 36), squash=1.12, eyes='fierce'), dict(pos=(14, 0, 0), lean=20, la=(-36, 10), lb=(-24, 14), squash=.8, eyes='fierce', mouth=1.),
        dict(pos=(-5, 1, 0), lean=-12, la=(-28, 28), lb=(28, 28), eyes='shut', mouth=1.), (dict(la=(-12, 18), lb=(12, 18), eyes='glad'), dict(la=(-3, 18), lb=(3, 18), eyes='glad')), dict(squash=.68, sag=2., la=(-28, 5), lb=(28, 5), eyes='shut'))
    F['guard'] = [REST | dict(shield=1., la=(-16, 18), lb=(4, 14), lean=-4, eyes='fierce', phase=i / 6) for i in range(4)]; F['shield'] = F['guard'][:2]; return F
