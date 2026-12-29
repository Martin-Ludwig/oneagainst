"""The hat in the middle of the ballroom: it lies on its back, and every big hit throws a coin into it. With four it wobbles, the fifth tips it over."""
from nest import *
from clink import coin_

W, H, OX, OY = SIZE = (88, 84, 44, 12)
MATS = NEST | {'silkh': (R('140f28', '28204c', '48407c', '8078b4', 'c8c4ec'), .8, .02), 'silki': (R('3c1c50', '64347c', '9458a8', 'c494d0'), .1, .03), 'bandh': (R('1c5058', '2c8084', '5cb8b0', 'b4ecdc'), .3, .02)}
REST = BASE | dict(n=0, lean=0, tip=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-20); tip = p['tip']; D = T @ rot('z', p['lean'] + 100 * tip); o = g(-6 * tip, 14 * tip + 1); k = lambda x, y, z=0.: o + D @ np.array([x, y, z], float)
    c.hull(k(0, 13), drum(13, 17, 26, 13.6), 'silkh', R=D); c.hull(k(0, 22.4), drum(2.6, 17.4, 26), 'bandh', R=D); c.hull(k(0, 27), drum(1.4, 26, 30), 'silkh', R=D); c.hull(k(0, 28.6), drum(.4, 24, 30), 'silkh', R=D); c.hull(k(0, 28.9), drum(.7, 15.6, 26), 'silki', R=D)
    P = ((-6, 5, 10), (6, 3, -14), (0, -5, 4), (-3, 9, 22), (4, 8, -20)); n = int(p['n'])
    for i, (x, z, a) in enumerate(P[:int(n)]): q = k(x, 33 + 2.6 * (i > 1) + 4.4 * (i > 2), z) if tip < .5 else g(-24 - 8 * i + 20 * (1 - tip), 5 + 3 * (i % 2) + 26 * (1 - tip), 18 - 2 * i); coin_(c, q, T @ rot('z', a) @ rot('x', -24), 7)
    return f.finish(MATS, k(0, 40), k(0, 40), k(0, 20))


def frames():
    F = {f'coins{n}': [REST | dict(n=n)] for n in range(6)}; F['idle'] = F['coins0']; F['wobbles'] = [REST | dict(n=4, lean=a) for a in (-7, 0, 7, 0)]; F['tips'] = [REST | dict(n=5, lean=14), REST | dict(n=5, tip=.45), REST | dict(n=5, tip=1.)]; return F
