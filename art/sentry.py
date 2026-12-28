"""The Sentry: a pear on tiptoe with a whistle. It finds everything dangerous by now, and in the middle of a sentence it is gone."""
from mountain import *

W, H, OX, OY = SIZE = (180, 165, 90, 14)
MATS = HUSH
REST = BASE | dict(lean=0, la=(-5, 31), lb=(6, 30), gone=0., blow=0., tilt=0., burst=0., tall=0., worry=1.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1.05, tip=-14); y0 = -88 * p['gone']; q = p['squash']; tl = p['tall']; h = lambda x, y, z=0.: g(x, y + y0, z); G = facing(c)
    if p['gone'] < 1:
        c.tube(bezier([h(12, 10, -8), h(22, 6, -8), h(31, 10, -6), h(35, 20, -6)], 9), [5, 5.6, 4.6, 2.6], 'marm')
        for s in (-1, 1): c.tube([h(8 * s, 13 + 3 * tl, 2), h(8.4 * s, 6 + 3 * tl, 3), h(7.6 * s, 2.4, 6)], [5.4, 3.4, 2.6], 'marm'); c.blob(h(7.6 * s, 2, 8), (3.6, 2, 4.6), 'nose')
    w = 1 - .06 * tl; c.blob(h(0, 26 + 2 * tl, 0), (22.5 * w, 20, 18.5 * w), 'marm', R=T); c.blob(h(0, 42 + 4 * tl, 0), (15.4, 18, 13.4), 'marm', R=T, new=False); c.blob(h(0, 27 + 2 * tl, 5.4), (15.6, 17.4, 14.6), 'belly', R=T); [c.mark(h(x, 30 + 2 * tl - .05 * x * x + y, 19), -1, 9) for x, y in ((-5, -8), (0, -11), (5, -8), (-9, 2), (8, 3))]
    D = T @ rot('z', p['tilt']); o = h(0, 62 + 7 * tl, 2); k = lambda x, y, z=0.: o + D @ np.array([x, y, z], float)
    for s in (-1, 1): c.blob(k(11.4 * s, 13.5, -2), (4.4, 5, 2.8), 'marm', R=D); c.blob(k(11.4 * s, 13.4, .4), (2.4, 3, 1.4), 'belly', R=D, new=False)
    c.blob(k(0, 3, 0), (15.4, 14, 13), 'marm', R=D); bl = p['blow']
    for s in (-1, 1): c.blob(k(7 * s, -4.4, 8), (6.6 + 3 * bl, 5.4 + 2.4 * bl, 5.6 + bl), 'belly', R=D, new=s < 0)
    c.blob(k(0, .2, 13), (3, 2.2, 2), 'nose', R=D)
    look(c, lambda x, y: k(x, 6.4 + y, 12.4), 7.4, p['eyes'], (2.2, 2.9), worry=p['worry'])
    if not bl:
        for s in (-1, 1): c.hull(k(1.7 * s, -8.8 - 1 * p['mouth'], 13), slab(1.5, 3, .8, .3), 'creamw', R=D)                                # the two teeth that it chews its nails with
    c.tube([k(-13, -9, 4), k(-6, -13, 11), k(6, -13, 11), k(13, -9, 4)], [4], 'mustard'); c.tube([k(11, -11, 8), k(15, -20, 9), k(13 + 2 * p['sway'], -28, 9)], [3.6, 4.2, 3.6], 'mustard')   # a scarf, as cold is dangerous as well
    A = mitten(c, lambda x, y, z=0.: h(x, y, z), (*p['la'], 19), (-14, 48 + 4 * tl, 6), (-7, -5, 4), (4, 3.4), 'marm', 'marm', T, .8); B = mitten(c, lambda x, y, z=0.: h(x, y, z), (*p['lb'], 18), (14, 48 + 4 * tl, 6), (7, -5, 4), (4, 3.4), 'marm', 'marm', T, .8)
    m = k(-3, -10, 18) if bl else k(-3, -25, 14); c.tube([k(-9, -12, 10), m], [.8], 'nose'); E = D @ rot('z', 0 if bl else -70)               # the whistle
    c.hull(m + E @ np.array([-3, 0, 0]), slab(5, 2.2, 2.4, .6), 'gold', R=E); c.hull(m + E @ np.array([-8.4, -1.6, 0]), [(np.array(n)[[2, 1, 0]], d) for n, d in disc(2.6, 4.6, 16)], 'gold', R=E); [c.mark(m + E @ np.array([-8.4 + x, 1 + y, 3.2]), INK, 3) for x in np.arange(-2, 2.1, .5) for y in (0, .6)]
    if bl > .5:
        for i in range(3): r = 7 + 6 * i; w0 = m + E @ np.array([-13, 0, 2]); c.tube([w0 + E @ np.array([-r * np.cos(a), r * np.sin(a), 0]) for a in np.linspace(-.55, .55, 9)], [1.3 - .2 * i], 'lampy')                    # three waves that one can nearly hear
    if p['gone'] > 0 or p['burst'] > 0:                                            # the heap into which it vanishes
        s = lambda x, y, z=0.: g(x, y, z); r = min(1., .55 + p['gone']); c.blob(s(0, 2, 8), (30 * r, 9 * r, 20), 'snowm'); c.blob(s(-15 * r, 1, 13), (15, 6 * r, 12), 'snowm', new=False); c.blob(s(17 * r, 1, 12), (14, 7 * r, 11), 'snowm', new=False)
    if p['gone'] >= 1:                                                      # only two ears are left, and what turns its whistle
        t = 2 * np.sin(p['phase'] * 6.283); [(c.blob(g(9 * s_, 13 + t, 9), (4.6, 5.6, 2.8), 'marm'), c.blob(g(9 * s_, 13 + t, 11.4), (2.6, 3.4, 1.4), 'belly', new=False)) for s_ in (-1, 1)]
    if p['burst'] > 0: flakes(c, g, 18, 46, p['burst'], 6, 2.6)
    if p['sleep'] >= 0: sleepy(c, k(16, 16, 6), p['sleep'])
    return f.finish(MATS, A, m, B)


def frames():
    s = lambda t: np.sin(6.283 * t)
    F = acts(REST, dict(pos=(-4, 0, 0), lean=-8, la=(-15, 68), lb=(10, 34), eyes='fierce', worry=0., tall=1.), dict(pos=(13, 0, 0), lean=16, la=(-37, 40), lb=(10, 30), eyes='fierce', worry=0., mouth=1.), dict(pos=(0, 3, 0), tall=1.6, lean=-9, la=(-18, 74), lb=(20, 72), eyes='wide', blow=1.),
             dict(pos=(17, 0, 0), lean=22, squash=.9, la=(-38, 24), lb=(-24, 22), eyes='fierce', worry=0., mouth=1., burst=.45), dict(pos=(-7, 1, 0), lean=-15, la=(-26, 58), lb=(26, 56), eyes='shut', tilt=-8), (dict(la=(-14, 44), lb=(13, 44), eyes='glad'), dict(la=(-4, 44), lb=(4, 44), eyes='glad')),
             dict(pos=(0, -7, 0), lean=5, squash=.8, la=(-22, 12), lb=(22, 12), tilt=10, eyes='shut'), lambda t: dict(tall=.25 + .25 * s(t), sway=s(t), tilt=2 * s(t)))
    F['whistle'] = [REST | dict(blow=u, tall=1.2 * u, la=(-9, 50 + 5 * u), eyes='wide' if u < 1 else 'shut', lean=-4 * u) for u in (.5, 1., 1., .9)]
    F['dive'] = [REST | dict(gone=u, eyes='wide', mouth=1., la=(-12, 50), lb=(12, 50), burst=.3 * (u > .4)) for u in (.15, .45, .8, 1.)]                                    # in the middle of its own sentence
    F['hidden'] = [REST | dict(gone=1., phase=i / 6) for i in range(6)]
    F['pop'] = [REST | dict(gone=u, burst=b, eyes='wide', la=(-24, 66), lb=(24, 66), tall=1., pos=(0, y, 0)) for u, b, y in ((.6, .2, 0), (.15, .5, 0), (0, .8, 8), (0, .95, 2))]; return F
