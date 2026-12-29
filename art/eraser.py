"""The Eraser: a snowplough, and its whole body is an eraser. It drives every path twice, once backwards, and behind it nothing has ever happened.

The two colors of a real one: pink for pencil, blue for ink. The front corner is worn round. Its shield goes down when it rubs something out."""
from whiteside import *

W, H, OX, OY = SIZE = (236, 164, 124, 13)
MATS = QUIET | {'rubp': (R('8c4468', 'c87494', 'f0a4b8', 'fccad4', 'fff0f0'), .15, .04), 'rubb': (R('2c4474', '4c70a8', '7ca0d0', 'b0ccec', 'e4f0fc'), .15, .04), 'sleeve': (R('9c8ca4', 'd4c8d4', 'f8f0f0', 'ffffff'), .1, .03), 'blade': (R('6c4c1c', 'b0802c', 'e8b84c', 'fce08c', 'fffbd4'), .7, .03), 'track': (R('1c1c2c', '34344c', '545470', '7c7c98'), .3, .05)}
REST = BASE | dict(lean=0, down=0., roll=0., tilt=0., crumbs=0., rub=0., stop=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-10); D = T @ rot('z', p['tilt']); o = g(12, 26, 0); k = lambda x, y, z=0.: o + D @ np.array([x, y, z], float); r_ = p['roll'] * 6.283
    # two tracks, a chain of plates over four wheels
    for z in (-22, 24):
        for x in np.linspace(-42, 44, 4): c.hull(g(12 + x, 13, z), drum(5, 10, 18), 'track', R=T @ rot('x', 90)); c.hull(g(12 + x, 13, z + 5.6), drum(1, 5, 14), 'blade', R=T @ rot('x', 90))
        L = 236.; n = 22
        for i in range(n):
            s = ((i / n + p['roll'] / n) % 1) * L; x, y, a = (-43 + s, 25, 0) if s < 86 else (43 + 12 * np.sin((s - 86) / 32 * np.pi), 13 + 12 * np.cos((s - 86) / 32 * np.pi), (s - 86) / 32 * 180) if s < 118 else (43 - (s - 118), 1.4, 180) if s < 204 else (-43 - 12 * np.sin((s - 204) / 32 * np.pi), 13 - 12 * np.cos((s - 204) / 32 * np.pi), 180 + (s - 204) / 32 * 180); c.hull(g(12 + x, y, z), slab(4.4, 1.6, 7, .8), 'track', R=T @ rot('z', -a), new=i % 2 == 0)
    # the eraser: pink in front, blue behind, a paper sleeve between them with a stripe. The front corner is round
    c.new()
    for x in np.arange(-52, 4, 2.): t = np.clip((x + 52) / 30, 0, 1); hi = 39 - 17 * (1 - t) ** 2.2; c.hull(k(x, 6 + hi, 0), slab(1.7, hi, 26 - 6 * (1 - t) ** 2, 1.2), 'rubp', R=D, new=False)
    c.hull(k(38, 45, 0), slab(24, 39, 26, 3), 'rubb', R=D); c.hull(k(14, 45, 0), slab(13, 41, 28, 1.4), 'sleeve', R=D); [c.hull(k(x, 45, 28.4), slab(2.2, 40, .5, .2), 'mustard', R=D) for x in (6, 22)]
    # the driver looks out of the sleeve, and he is the eraser himself
    e = p['eyes']; h = lambda x, y: k(-27 + x, 46 + y, 24.8 + .06 * min(0, x)); mini(c, h, 0, 5, e if e != 'wide' else 'open', .8 if e not in ('fierce', 'glad') else 0, 3.6 if e != 'wide' else 4.5, 9); [c.mark(h(x, -9 + .035 * x * x - y), INK, 12) for x in np.arange(-6, 6.1, .5) for y in np.arange(0, 1.4 + 6 * p['mouth'], .5)]
    c.hull(k(14, 88, 0), drum(2.4, 9, 20), 'blade', R=D); c.hull(k(14, 94, 0), drum(4.4, 6.4, 18, 5), 'glowy' if p['down'] > .2 else 'mustard', R=D)                                        # the lamp on its roof burns while the shield goes down
    # the shield on two arms
    dn = p['down']; y0 = 46 - 34 * dn; b = g(-62 - 4 * dn, y0, 0); B = T @ rot('z', 10 - 14 * dn)
    [c.tube([k(-30, 14, z), b + B @ np.array([8, 0, z])], [3.6, 3], 'track') for z in (-18, 20)]; c.new()
    for y in np.arange(-22, 23, 2.8): q = y / 22; c.hull(b + B @ np.array([-9 * q * q + 2 * q, y, 0]), slab(3, 1.9, 37, .8), 'blade', R=B, new=False)
    c.hull(b + B @ np.array([-9, -23, 0]), slab(3.6, 2, 38, .8), 'icing_', R=B); [c.mark(b + B @ np.array([-3.4 - 9 * (y / 22) ** 2 + 0, y, z]), hexc('7c5418'), 6) for z in (-20, 0, 20) for y in np.arange(-18, 18, .5)]
    r = np.random.default_rng(5)
    if p['rub'] or p['crumbs']: [c.blob(g(-66 + r.uniform(-14, 30), 2 + r.uniform(0, 18) * p['rub'], r.uniform(20, 44)), (4.4, 2, 2.4), ('rubp', 'rubb')[i % 3 == 0]) for i in range(int(4 + 8 * p['rub']))]                      # crumbs, pink and blue
    if p['sleep'] >= 0: sleepy(c, k(-20, 92, 6), p['sleep'])
    return f.finish(MATS, b, b, h(0, 0))


def frames():
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(pos=(6, 0, 0), roll=-.6, lean=-3, eyes='fierce'), dict(pos=(-16, 0, 0), roll=.8, lean=4, eyes='fierce', down=.4, mouth=.4), dict(lean=-7, eyes='wide', roll=-1., tilt=-3), dict(pos=(-22, 0, 0), lean=6, roll=1.6, down=.7, mouth=1., eyes='fierce', rub=.6), dict(lean=-5, eyes='shut', tilt=-3), (dict(eyes='glad', squash=1.03), dict(eyes='glad', squash=.98)), dict(eyes='shut', down=1., lean=3, squash=.94), lambda t: dict(tilt=.7 * s(t)))
    F['lowers'] = [REST | dict(down=u, eyes='open' if u < .9 else 'half' if False else 'open') for u in (.3, .65, 1.)]; F['rubs'] = [REST | dict(down=1., rub=1., roll=.5 * i, pos=(-6 + 6 * (i % 2), 0, 0), eyes='shut' if i % 2 else 'open') for i in range(4)]; F['lifts'] = [REST | dict(down=0., eyes='glad', crumbs=1.), REST | dict(down=0., eyes='glad', lean=-3)]; return F
