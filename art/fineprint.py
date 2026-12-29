"""Fine Print: a very small note with a very large amount of text. It would like somebody to read it, once."""
from nest import *

W, H, OX, OY = SIZE = (128, 118, 68, 12)
MATS = NEST
REST = BASE | dict(lean=0, tilt=0., step=0., roll=0., wave=0., long_=1.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-8); D = T @ rot('z', p['tilt']); o = g(0, 17); L = 58 * p['long_'] * p['squash']; st, r_ = p['step'], p['roll']; w = 19
    b = lambda x, y, z=0.: o + D @ np.array([x + 3 * p['wave'] * np.sin(y / 13), y, z + 3.4 * np.sin(y / 11 + .5) + 16 * r_ * (y / 58) ** 3], float)
    for s in (-1, 1): leg(c, g(7 * s, 18, 0), g(8 * s + 7 * st * s, 4 + 5 * max(0, st * s), 5), 1.7, 'inkn', (5.4, 2.8, 4), 'inkn')
    c.new(); Y = np.arange(0, L, 2.); [c.hull(b(0, y), slab(w, 1.6, 1.1, .4), 'papern', R=D, new=False) for y in Y]; c.tube([b(-w, L + 1), b(w, L + 1)], [3.2], 'papern'); c.tube([b(-w, L + 1), b(w, L + 1)], [1.1], 'sackn') if r_ > .3 else None
    [c.hull(b(x, -2.6 + .8 * (i % 2)), slab(2, 2.4, 1.1, .3), 'papern', R=D @ rot('z', 45)) for i, x in enumerate(np.arange(-w + 3, w - 1, 5.2))]                    # torn off
    rg = np.random.default_rng(4)                               # line after line, and none of them is large enough
    for i, y in enumerate(np.arange(3, L - 2, 2.7)):
        x = -w + 3
        while x < w - 3.4:
            n = rg.uniform(1.6, 5); skip = 27 < y < 45 and abs(x + n / 2) < 14.5
            if not skip: [c.mark(b(u, y) + D @ np.array([0, 0, 1.7]), hexc('5c5474' if i % 5 else '34508c'), 5) for u in np.arange(x, min(x + n, w - 3), .45)]
            x += n + 1.4
    h = lambda x, y: b(x, 36 + y) + D @ np.array([0, 0, 2.]); [c.mark(h(u, v) - D @ np.array([0, 0, .3]), hexc('fcf6e0'), 6) for u in np.arange(-13, 13.1, .5) for v in np.arange(-9, 8.6, .5) if np.hypot(u / 13, v / 9) < 1]
    look(c, h, p, 0, 1, 1.9, 5.6, 1.); lips(c, h, p, 0, -5.4, 2.)
    F = facing(c); [[c.mark(h(5.6 * s + 4.2 * np.cos(a), 1 + 4.4 * np.sin(a)), hexc('b07c30'), 9) for a in np.arange(0, 6.3, .12)] for s in (-1, 1)]; [c.mark(h(u, 1.6), hexc('b07c30'), 9) for u in np.arange(-1.4, 1.5, .4)]                         # it reads itself, with glasses
    for s in (-1, 1): e = b(s * (w + 9), 22 + 7 * p['wave'] * s, 5); c.tube([b(s * (w - 1), 28), e], [1.6, 1.4], 'inkn'); c.blob(e, (2.9, 2.8, 2.8), 'inkn')
    if p['sleep'] >= 0: sleepy(c, b(4, L + 14, 6), p['sleep'])
    return f.finish(MATS, b(-w - 9, 24, 5), b(-w - 9, 24, 5), h(0, 0))


def frames():
    s = lambda t: np.sin(6.283 * t); return acts(REST, dict(tilt=-14, step=-.6, eyes='fierce', wave=.4), dict(tilt=22, pos=(-14, 0, 0), step=1., eyes='fierce', wave=-.6), dict(long_=1.34, eyes='wide', wave=.8), dict(tilt=34, long_=1.4, pos=(-16, 0, 0), eyes='fierce', mouth=1., step=1., roll=.5), dict(tilt=-16, eyes='shut', wave=1.), (dict(tilt=6, eyes='glad', wave=.7), dict(tilt=-6, eyes='glad', wave=-.7)), dict(long_=.62, eyes='shut', roll=1., tilt=-6), lambda t: dict(wave=.5 * s(t), tilt=2 * s(t)))
