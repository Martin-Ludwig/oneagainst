"""Sleep Mask: it walks through the train on its two straps and looks for somebody who closes both eyes."""
from nighttrain import *

W, H, OX, OY = SIZE = (142, 116, 72, 12)
MATS = TRAIN
REST = BASE | dict(tilt=0., lean=0, big=0., la=(-22, 0), lb=(20, 0), fold=0., up=0.)


def draw(p):
    b = p['big']; f, c, T, g = stand(p, SIZE, 1.06 + .13 * b, tip=-12); q = p['squash']; h = lambda x, y, z=0.: g(x, y * q, z); u = p['fold']; o = h(0, 47 + 10 * p['up']); P = T @ rot('z', p['tilt']); k = lambda x, y, z=0.: o + P @ np.array([x * (1 - .2 * u), y, z], float); E = []
    for s, e in ((-1, p['la']), (1, p['lb'])):                                 # its straps are its legs, and in a fight also its arms
        a = k(27 * s, -2); t = f.o + T @ np.array([e[0], e[1] + 3, 7 if e[1] < 4 else 14]); m = lerp(a, t, .5) + T @ np.array([15 * s, 3, 0]); c.tube(bezier([a, m, m + T @ np.array([-2 * s, -8, 2]), t], 13), [3.4, 2.8, 3], 'liner'); c.blob(t, (6, 3.6, 7), 'gold' if b else 'livery'); E.append(t)
    c.new()
    for s in (-1, 1): c.blob(k(13.6 * s, 0, -2 + 4 * u), (18, 16, 7), 'satin', R=P @ rot('z', 8 * s) @ rot('y', 18 * s * u), new=s < 0)
    c.blob(k(0, 6, -1), (12, 9, 6), 'satin', R=P, new=False)
    for t in np.linspace(0, 6.283, 90):                                        # a seam all the way round
        x, y = 30 * np.cos(t), 13.4 * np.sin(t) + (3 * np.cos(2 * t) - 2); c.mark(k(x * .98, y, 4), hexc('f8ecff') if int(t * 14) % 2 else -1, 4)
    [c.blob(k(13.4 * s, -1, 1.6), (12.6, 11, 4.6), 'liner', R=P) for s in (-1, 1)]; c.tube([k(-2, 1, 5), k(0, 2.6, 6), k(2, 1, 5)], [1.2], 'gold')
    face = lambda x, y: k(x, y, 7.6)
    if p['eyes'] in ('fierce', 'wide'):                                        # when it opens them, one sees that nobody sleeps behind them
        for s in (-1, 1): c.blob(k(13.4 * s, -1, 4), (9.6, 8.6, 3), 'glowy', R=P)
        look(c, face, 13.4, p['eyes'], (3.2, 4.4), brow=5., worry=.3)
    else:
        for s in (-1, 1):
            up = 1 if p['eyes'] == 'glad' else -1
            for x in np.arange(-7, 7.1, .4): y = up * (3.4 - (x / 7) ** 2 * 5.4); [c.mark(face(13.4 * s + x, y - 1 + v), INK, 9) for v in (0, .8, 1.5)]
            for x in (-6, -2, 2, 6): d = np.array([x * .3, -3.6]); y = up * (3.4 - (x / 7) ** 2 * 5.4); [c.mark(face(13.4 * s + x + d[0] * t, y - 1 + d[1] * t), INK, 9) for t in np.linspace(0, 1, 9)]
    if p['mouth'] > .2: c.blob(k(0, -9, 6), (2.6, 1.4 + 2.4 * p['mouth'], 1), 'nose')
    if b: c.tube([k(-4, 15, 0), k(-2, 24, 0), k(4, 29, 0)], [1.2], 'gold'); c.blob(k(6, 31, 0), 4.6, 'glowy')
    if p['sleep'] >= 0: sleepy(c, k(20, 16, 4), p['sleep'])
    return f.finish(MATS, E[0], E[0], E[1])


def frames():
    s = lambda t: np.sin(6.283 * t)
    F = acts(REST, dict(pos=(6, 0, 0), lean=-9, la=(-30, 58), eyes='fierce'), dict(pos=(-10, 0, 0), lean=11, la=(-50, 30), eyes='fierce'), dict(pos=(0, 2, 0), up=1.2, la=(-24, 0), eyes='wide', mouth=.8), dict(pos=(-20, 6, 0), lean=16, la=(-44, 26), lb=(-30, 52), fold=.6, eyes='fierce', mouth=.8),
             dict(pos=(7, 1, 0), lean=-14, la=(-26, 6), lb=(22, 8), tilt=-8), (dict(la=(-12, 46), eyes='glad'), dict(la=(-24, 40), eyes='glad')), dict(up=-3.1, squash=1., la=(-40, 0), lb=(40, 0), tilt=6), lambda t: dict(up=.18 * s(t), tilt=2 * s(t)))
    F['guard'] = [REST | dict(fold=1., la=(-7, 40), lb=(16, 0), lean=3, pos=(3, 0, 0)) for _ in range(2)]; F['shield'] = F['guard']; return F
