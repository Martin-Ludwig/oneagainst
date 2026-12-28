"""Ball and Chain: a ball that wants to stay and a chain that wants to go. They have not spoken to each other for a year."""
from nest import *

W, H, OX, OY = SIZE = (184, 140, 94, 12)
MATS = NEST | {'iron_': (R('181c2c', '343c54', '5c6884', '94a4bc', 'dce8f4'), .8, .04), 'link_': (R('3c3040', '6c5c68', 'a4949c', 'd8ccd0', 'ffffff'), .9, .02), 'cuff': (R('5c3414', '9c6420', 'dca038', 'fcd870', 'fffad0'), 1., .03)}
REST = BASE | dict(roll=0., head=(42, 96), whip=0., turn=0., away=1.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-12); o = g(-16, 30 * p['squash']); D = T @ rot('z', p['roll']); k = lambda x, y, z=0.: o + D @ np.array([x, y * p['squash'], z], float)
    c.blob(k(0, 0), (30, 30, 30), 'iron_', R=D); c.hull(k(4, 30, 0), drum(2.6, 7, 16, 5), 'iron_', R=D); [c.blob(k(29 * np.cos(a), 29 * np.sin(a) * .7 - 8, 18), 2.2, 'link_') for a in (-.2, 3.3)]
    # the chain: it rises from the ball, and its end is a cuff with a face
    a, b = k(4, 34), g(*p['head'], 6); m = lerp(a, b, .5) + np.array([10 + 12 * p['whip'], 20, -4]); P = bezier([a, m, b], 8)
    for i, (u, v) in enumerate(zip(P, P[1:])):
        q = lerp(u, v, .5); d = v - u; L = np.linalg.norm(d); t = d / max(L, 1e-6); n = np.array([-t[1], t[0], 0]) if i % 2 else np.array([0, 0, 1.]); r = 3.4; c.tube([q + t * (L * .62) * np.cos(w) + n * r * np.sin(w) for w in np.linspace(0, 6.283, 13)], [1.7], 'link_')
    B = T @ rot('z', p['turn']); z = lambda x, y, d=0.: b + B @ np.array([x, y, d], float); c.tube([z(17 * np.cos(w), 14 * np.sin(w)) for w in np.linspace(-1.2, 4.4, 20)], [4.6], 'cuff'); c.hull(z(0, -1, -1), drum(3, 11, 20), 'cuff', R=B @ rot('x', 90))
    h = lambda x, y: z(x, y - 1, 3.4); look(c, h, p, -1, 1, 1.8, 4.6, 0); lips(c, h, p, -1, -5, 2.4, .04)
    e = lambda x, y: k(-7 * p['away'] + x, 2 + y, 28.8 - .018 * (x - 7) ** 2); look(c, e, p, 0, 0, 2.8, 8., 1.); lips(c, e, p, 0, -11, 4.2, -.06)
    if p['sleep'] >= 0: sleepy(c, k(-10, 38, 4), p['sleep'])
    return f.finish(MATS, z(-16, 0), k(-28, 0), e(0, 0))


def frames():
    s = lambda t: np.sin(6.283 * t); return acts(REST, dict(roll=-14, head=(50, 88), eyes='fierce', pos=(10, 0, 0), turn=-10), dict(roll=16, head=(-52, 82), whip=-1.4, turn=40, eyes='fierce', pos=(-14, 0, 0)), dict(roll=-22, head=(48, 108), turn=-20, eyes='fierce', pos=(14, 0, 0), mouth=.4), dict(roll=40, head=(-62, 58), whip=-1.8, turn=60, eyes='shut', mouth=1., pos=(-24, 0, 0), squash=.94), dict(roll=-12, head=(50, 62), eyes='shut', turn=-30), (dict(head=(14, 92), eyes='shut'), dict(head=(20, 96), eyes='glad', mouth=.4)), dict(roll=10, head=(46, 14), whip=.4, turn=-70, eyes='shut', squash=.93), lambda t: dict(head=(42 + 3 * s(t), 96 + 2 * s(2 * t)), turn=6 * s(t)))
