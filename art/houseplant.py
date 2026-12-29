"""House Plant: it stands there, and it does that well. Whoever says goodbye to it gets a wave from its largest leaf."""
from whiteside import *

W, H, OX, OY = SIZE = (160, 150, 82, 12)
MATS = QUIET | {'pleaf': (R('143c34', '24644c', '40946a', '78c490', 'c8f0b8'), .5, .05), 'pleaf2': (R('285030', '488048', '80b464', 'bce094'), .3, .04)}
REST = BASE | dict(tilt=0., lean=0, droop=0., wave=0., sway=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1.04, tip=-14); G = facing(c); D = T @ rot('z', p['tilt']); o = g(0, 3); k = lambda x, y, z=0.: o + D @ np.array([x, y * p['squash'], z], float); r_ = lambda y: np.interp(y, (0, 34), (17, 25))
    c.hull(g(0, 2, 0), drum(2, 27, 28, 25), 'icing_', R=T); c.new(); [c.hull(k(0, y, 0), drum(2.2, r_(y), 24), 'terra', R=D, new=False) for y in range(5, 33, 3)]; c.hull(k(0, 36, 0), drum(4, 28, 26), 'terra', R=D); c.hull(k(0, 40.4, 0), drum(.8, 25, 24), 'planks2', R=D)
    e = p['eyes']; z = lambda x, y: r_(y) * np.sqrt(max(.02, 1 - (x / 26) ** 2)) + 1.2; h = lambda x, y: k(x - 1, 19 + y, z(x, 19)); mini(c, h, 0, 3, e if e != 'wide' else 'open', .3 if e not in ('fierce', 'glad') else 0, 1.9 if e != 'wide' else 2.5, 7); [c.mark(h(x, -5 + .08 * x * x - y), INK, 12) for x in np.arange(-3, 3.1, .5) for y in np.arange(0, .7 + 2.4 * p['mouth'], .5)]; [c.blob(k(s * 13 - 1, 14, z(13, 14) - .3), (3, 1.8, 1), 'terra', R=D) for s in (-1, 1)]
    # seven leaves like spoons. Few, large, and each of them has its own opinion about the light
    dr, tip = p['droop'], None
    for i, (a, L, zz) in enumerate(((-24, 66, -8), (20, 70, -8), (-58, 52, -2), (54, 54, -2), (2, 58, 3), (-40, 40, 11), (38, 38, 11))):
        w = p['wave'] if i == 2 else 0.; a = a + 5 * np.sin(6.283 * p['sway'] + i) + (38 * dr * np.sign(a or 1)) ; a, L, zz = (-84 + 34 * w, 70, 16) if w > 0 else (a, L, zz); t = np.radians(a); u = np.array([np.sin(t), np.cos(t), 0.]); s0 = k(3 * np.sin(t), 40, zz * .6); s1 = k(L * .42 * u[0], 40 + L * .42 * u[1], zz); s2 = k(L * u[0], 40 + L * u[1] - 24 * dr, zz + 5); c.tube([s0, s1], [2, 1.7], 'pleaf2')
        ax = s2 - s1; ln = np.linalg.norm(ax); v = ax / ln; F = G; sd = np.cross(F[:, 2], v); sd /= np.linalg.norm(sd); mat = 'pleaf' if i % 2 == 0 else 'pleaf2'; c.new(); wd = 12.5 if i < 5 else 10
        for q in np.linspace(0, 1, 17): r = wd * np.sin(np.pi * (q * .92 + .05)) ** .7; c.blob(s1 + ax * q, 1, mat, new=False) if r < 1 else [c.blob(s1 + ax * q + sd * r * x, (2.4, 2.4, 1.2), mat, new=False) for x in np.linspace(-1, 1, 11)]
        [c.mark(s1 + ax * q + F[:, 2] * 1.6, hexc('d8f4b0') if i % 2 == 0 else hexc('508448'), 5) for q in np.linspace(.04, .9, 60)]
        if i == 2: tip = s2
    if p['sleep'] >= 0: sleepy(c, k(16, 74, 14), p['sleep'])
    return f.finish(MATS, tip, tip, k(20, 40))


def frames():
    s = lambda t: np.sin(6.283 * t)
    F = acts(REST, dict(lean=-4, sway=.2), dict(lean=5, sway=.6), dict(squash=1.05, sway=.3, eyes='wide'), dict(lean=6, sway=.7), dict(lean=-12, droop=.4, eyes='shut'), (dict(sway=.1, eyes='glad'), dict(sway=.6, eyes='glad')), dict(eyes='shut', droop=1.), lambda t: dict(sway=t))
    F['wave'] = [REST | dict(wave=(.3, 1.)[i % 2], eyes='glad', tilt=2 * (-1) ** i) for i in range(4)]; return F
