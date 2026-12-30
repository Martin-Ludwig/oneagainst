"""The Night Light: a small glowing mushroom with a plug. She stands in the middle of the corridor and looks after everybody who sleeps. She whispers."""
from smallstuff import *

W, H, OX, OY = SIZE = (250, 210, 128, 14)
MATS = STOVE | {'nlc': (R('a0542c', 'd87c34', 'f4a444', 'fcc868', 'ffe49c'), .3, .0), 'nls': (R('d8a878', 'f8dcb0', 'fff4d4', 'ffffff'), .1, .0), 'nld': (R('f8e0b0', 'fffae0', 'ffffff'), .2, .0), 'nlp': (R('3c4468', '64709c', '9cacd0', 'd8e4f8'), .3, .0), 'nlg': (R('d49038', 'f8c868', 'fff0b0'), .0, .0), 'nlr': (R('4c5c80', '7c90b4', 'b4c8dc'), .1, .06), 'nlm': (R('8c98b0', 'd4e0ec', 'ffffff'), .8, .0)}
REST = BASE | dict(lean=0, la=(-26, 26), ra=(26, 26), step=0., plug=0., cap=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1.62, tip=-10); D = T @ rot('z', p['lean']); q = p['squash']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x, y * q, z], float)
    # the cable with the plug lies behind her like a tail
    P = [k(10, 12, -8), g(30, 4, -14), g(44, 6 + 6 * p['plug'], -12), g(48, 14 + 12 * p['plug'], -8)]; c.tube(bezier(P, 14), [1.7], 'nlp'); e = P[-1]; c.hull(e + np.array([0, 3, 0]), slab(4.6, 4.4, 3.4, .7), 'nlp'); [c.tube([e + np.array([x, 7, 0]), e + np.array([x, 12, 0])], [1.1], 'nlm') for x in (-2.3, 2.3)]
    for s in (-1, 1): b = g(7 * s + 6 * p['step'] * s, 3.2 + p['hop'] * .6, 5); c.tube([k(6 * s, 11), b], [3], 'nls'); c.blob(b + T @ np.array([-2.6, 0, 1]), (7, 4, 5.4), 'nlr'); c.blob(b + T @ np.array([-7, 1.6, 2]), 1.8, 'nld')
    c.hull(k(0, 11), drum(3, 13, 28, 15), 'nls', R=D); c.hull(k(0, 27), drum(16, 14, 30, 16.4), 'nls', R=D, new=False)
    # hat: a broad warm lamp with round spots
    y = 47 + 2 * p['cap']; c.hull(k(0, y - 1.4), drum(2.2, 28, 40, 30), 'nlg', R=D); c.blob(k(0, y + 1), (33, 22 + 2 * p['cap'], 31), 'nlc', R=D)
    for x, v, z, r in ((-17, 9, 23, 4.6), (4, 15, 21, 5.4), (20, 6, 21, 4), (-5, 20.4, 7, 4), (-28, 3, 12, 3.4)): n = np.array([x / 33 ** 2, v / 22 ** 2, z / 31 ** 2]); c.blob(k(x, y + 1 + v, z), (r, r, 1.7), 'nld', R=D @ basis_(n))
    h = lambda x, v: k(-2 + x, 26 + v, np.sqrt(max(15.6 ** 2 - (x - 2) ** 2, 1)) + .7); look(c, h, p, 0, 2, 2.6, 6.4, .3); lips(c, h, p, 0, -4.4, 2.2); [c.blob(h(9 * s, -2.4), (2.6, 2, .8), 'coral') for s in (-1, 1)]; H_ = []
    for s, e in ((-1, p['la']), (1, p['ra'])): b = g(e[0], e[1] + p['hop'], 13); ends(c, k(14 * s, 22, 3), b, 'nls', (2.6, 2.4, 2.2), 'nld', 3.8, bend=(0, -5, 3)); H_.append(b)
    if p['sleep'] >= 0: sleepy(c, k(22, 62, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def basis_(n):
    """Turns the z axis towards n."""
    n = n / np.linalg.norm(n); u = np.cross((0, 1, 0), n); u /= np.linalg.norm(u); return np.stack([u, np.cross(n, u), n], 1)


def frames():
    """hush: a finger before nobody's face, beside it. still: nobody moves. talk, tiptoe: go on, but quietly."""
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(lean=-8, la=(-18, 40), eyes='fierce', pos=(8, 0, 0), plug=.6), dict(lean=16, la=(-46, 30), eyes='fierce', pos=(-14, 0, 0), step=1., plug=1.), dict(la=(-32, 44), ra=(32, 44), hop=5., eyes='wide', cap=1., plug=1.4), dict(lean=20, hop=4., la=(-44, 22), ra=(24, 40), eyes='shut', mouth=.8, pos=(-14, 0, 0), step=1., cap=1.6, plug=1.4), dict(lean=-10, eyes='shut', cap=-1.), (dict(la=(-13, 27), ra=(8, 27), eyes='shut'), dict(la=(-7, 29), ra=(3, 29), eyes='glad')), dict(lean=-6, squash=.88, eyes='shut', la=(-28, 9), ra=(28, 9)), lambda t: dict(cap=.4 * s(t), plug=.2 + .2 * s(t)))
    F['hush'] = [REST | dict(la=(-25, 30), eyes='fierce', mouth=m) for m in (.0, .2)]; F['still'] = [REST | dict(la=(-30, 34), ra=(30, 34), eyes='wide', squash=.96)]; F['talk'] = [REST | dict(mouth=.5, la=(-32, 32)), REST | dict()]; F['tiptoe'] = [REST | dict(la=(-34, 30), eyes='glad', hop=h) for h in (0., 1.5)]; return F
