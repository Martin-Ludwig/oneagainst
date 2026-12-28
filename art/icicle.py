"""Icicle: it holds its breath so that it does not drip, and it has been doing that for months."""
from mountain import *

W, H, OX, OY = SIZE = (150, 150, 78, 12)
MATS = HUSH
REST = BASE | dict(lean=0, big=0., la=(-15, 22), lb=(16, 22), puff=.6, shield=0., drop=0.)


def spire(c, h, x, top, low, r, mat='icem', new=True, z=0.):
    """One that hangs: thick at the top, with rings where it once froze over again."""
    Y = np.linspace(top, low, 15); q = (Y - low) / (top - low); c.tube([h(x + .5 * np.sin(y * .5), y, z) for y in Y], list(.7 + (r - .7) * q ** .8 + .5 * np.sin(Y * 1.25) * q), mat, new=new)


def draw(p):
    b = p['big']; k = 1 + .12 * b; f, c, T, g = stand(p, SIZE, 1.04 * k, tip=-10); hop = 3 * max(0, np.sin(p['phase'] * 6.283)) * (p['sleep'] < 0); o = g(0, 3 + hop); q = p['squash']; h = lambda x, y, z=0.: o + T @ np.array([x, y * q, z], float)
    for s in (-1, 1): spire(c, h, 11.5 * s, 52, 27 - 3 * s, 5.4, 'icedp', z=-3)
    spire(c, h, 0, 54, 0, 13.5)
    pf = p['puff']; [c.blob(h(8.2 * s, 30, 8.4), (4.4 + 2.4 * pf, 3.8 + 2.2 * pf, 4 + pf), 'icem', R=T, new=False) for s in (-1, 1)]                  # its cheeks
    cap(c, h(0, 55), T, (20, 6.6 + 2 * b, 14), 5); [c.blob(h(x, 60, 2), (r, r * .7, r), 'snowm', R=T, new=False) for x, r in ((-6, 7), (6, 6))]
    [c.mark(h(-7 + .1 * i, 49 - i * .9, 10.4), SNOW[3], 5) for i in np.arange(0, 9, .4)]
    F = lambda x, y: h(x, 37 + y * .8, 12.6); eyes(c, F, 4.6, p['eyes']); w = 1.2 if p['mouth'] < .3 else 2.6; [c.mark(F(x, -8.4 + y), INK, 9) for x in np.arange(-w, w + .1, .5) for y in np.arange(-w, w + .1, .5) if x * x + y * y <= w * w]
    if p['drop'] > 0: c.blob(h(-1, 1 - 3 * p['drop'], 3), (1.6, 2.4, 1.6), 'icem')
    A = mitten(c, g, (*p['la'], 14), (-9, 27, 6), (-3, -3, 2), (2, 1.7), 'icedp', 'mustard', T, .85); B = mitten(c, g, (*p['lb'], 12), (9, 27, 6), (3, -3, 2), (2, 1.7), 'icedp', 'mustard', T, .85)
    if p['shield'] > 0:                                                      # a curtain of ice, as it hangs from a gutter
        E = facing(c); e = g(-24, 6, 22); u = lambda x, y, z=0.: e + E @ np.array([x, y, z], float)
        c.tube([u(-12, 40), u(12, 40)], [4.4], 'snowm'); [spire(c, u, x, 38, lo, 3.6, 'icem' if i % 2 else 'icedp', z=2 * (i % 2)) for i, (x, lo) in enumerate(((-10, 8), (-5, -2), (0, 5), (5, -3), (10, 9)))]
    if p['sleep'] >= 0: sleepy(c, h(14, 56, 6), p['sleep'])
    return f.finish(MATS, A, A, B)


def frames():
    s = lambda t: np.sin(6.283 * t)
    F = acts(REST, dict(pos=(-5, 0, 0), lean=-10, puff=1.1, la=(-17, 34), lb=(13, 18), eyes='fierce'), dict(pos=(14, 0, 0), lean=30, puff=0., la=(-27, 24), lb=(12, 14), eyes='fierce', mouth=1.), dict(pos=(-4, 12, 0), lean=-6, puff=1.4, la=(-20, 44), lb=(20, 44), eyes='fierce'),
             dict(pos=(17, 0, 0), lean=38, squash=.95, puff=0., la=(-28, 14), lb=(16, 40), eyes='fierce', mouth=1.), dict(pos=(-6, 1, 0), lean=-16, puff=.1, la=(-24, 38), lb=(24, 38), eyes='shut', mouth=1., drop=1.),
             (dict(la=(-11, 20), lb=(11, 20), eyes='glad'), dict(la=(-3, 20), lb=(3, 20), eyes='glad')), dict(pos=(0, -9, 0), lean=-6, squash=.8, puff=0., la=(-22, 9), lb=(22, 9), eyes='shut', drop=.6), lambda t: dict(puff=.6 + .14 * s(t)))
    F['guard'] = [REST | dict(shield=1., puff=1.2, la=(-18, 26), lb=(9, 20), lean=-4, eyes='fierce', phase=i / 6) for i in range(4)]; F['shield'] = F['guard'][:2]; return F
