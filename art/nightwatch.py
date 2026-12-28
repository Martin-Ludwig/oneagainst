"""The Night Watch: an old crane with a long neck, a cap and one lantern. light: -1 when the lantern hangs over the heroes, 1 when it hangs over himself."""
from yard import *

W, H, OX, OY = SIZE = (252, 188, 138, 14)
MATS = YARD
REST = BASE | dict(lean=0, light=-1., hx=0., hy=0., swing=0., lit=1., nodd=0., la=(-20, 22), lb=(30, 20))


def lantern(c, q, D, lit=1., k=1.):
    """The lantern itself. q is where its ring hangs."""
    h = lambda x, y, z=0.: q + D @ (np.array([x, y, z], float) * k); c.tube([h(3.4 * np.cos(a), -3 + 3.4 * np.sin(a)) for a in np.linspace(0, 6.283, 13)], [1. * k], 'brass'); c.hull(h(0, -8.4), drum(2 * k, 8.4 * k, 14, 4 * k), 'brass', R=D); c.hull(h(0, -18), drum(8 * k, 7.6 * k, 16), 'lampy' if lit > .3 else 'glass', R=D); lit > .3 and c.blob(h(0, -18.4, 6), (2.6 * k, 4.4 * k, 2 * k), 'bloom', R=D)
    [c.tube([h(7.8 * np.sin(a), -10, 7.8 * np.cos(a)), h(7.8 * np.sin(a), -26, 7.8 * np.cos(a))], [.9 * k], 'brass') for a in (-1.1, 0.95, 2.6)]; c.hull(h(0, -27.4), drum(1.8 * k, 9 * k, 16), 'brass', R=D); return h(0, -18)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1.02, tip=-8); D = T; q = p['squash']; L = p['light']
    for s in (-1, 1): c.blob(g(17 * s, 7, 9), (10, 7, 4), 'dark' if 'dark' in MATS else 'slag2', R=D); c.blob(g(17 * s, 7, 12.6), (4, 4, 1.6), 'brass', R=D)                      # he stands on two old wheels and has not moved for a long time
    c.hull(g(0, 15, 0), slab(29, 6, 13, 2), 'nightb', R=D); c.hull(g(0, 22.6, 0), slab(20, 2.4, 10, 1), 'castm', R=D); [c.mark(g(x, 15, 13.4), PALE, 3) for x in np.arange(-24, 25, 6)]
    top = np.array([13., 72 * q, 0]); A = np.array([11., 24, 0])                                                             # the post: two rails and a zigzag between them
    for z, x in ((5, -6), (5, 6), (-5, 6)): c.tube([g(A[0] + x, A[1], z), g(top[0] + x * .7, top[1], z)], [2.1], 'castm')
    n = 5; [c.tube([g(*(lerp(A, top, i / n) + ((-1) ** i * 5.6, 0, 5))), g(*(lerp(A, top, (i + 1) / n) + (-(-1) ** i * 5.2, 0, 5)))], [1.3], 'steel') for i in range(n)]
    head = np.array([-28. + 34 * (L + 1) / 2 + p['hx'], 104 * q + p['hy'] - 2 * (L + 1), 4]); N = bezier([top, top + (22 - 6 * (L + 1), 26, 0), head + (30 - 8 * (L + 1), 14, 0), head], 17)
    c.tube([g(*v) for v in N], [5.4, 5, 4.6, 4.4], 'nightb'); [c.tube([g(*(N[i] + (0, 0, 3))), g(*(N[i + 1] + (0, 0, 3)))], [5.6 - .06 * i], 'castm', new=True) for i in (2, 5, 8, 11)]
    c.blob(g(*top), (8, 8, 8), 'brass'); w = N[12]; c.tube([g(*(w + (5.6 * np.cos(a) * .8, 5.6 * np.sin(a) * .5, 5.6 * np.sin(a + .6)))) for a in np.linspace(0, 6.283, 17)], [3.2], 'shave'); c.tube([g(*(w + (2, -3, 5))), g(*(w + (6, -12, 6))), g(*(w + (4, -20 + p['swing'] * 3, 6)))], [2.8, 2.6, 3], 'shave')         # a scarf against the night air
    E = D @ rot('z', -p['nodd']); o = g(*head); m = lambda x, y, z=0.: o + E @ np.array([x, y, z], float)
    c.hull(m(0, 0, 2), slab(16, 10.4, 10, 3), 'nightb', R=E); c.hull(m(-17, -4, 2), slab(6, 4.6, 6, 1.6), 'castm', R=E); c.hull(m(-1, 1.2, 11.6), slab(11.4, 6.4, 1.2, 2), 'creamp', R=E)                                                # its cab is its head, and one looks in through the window
    face(c, lambda x, y: m(-1 + x, 2.2 + y * .82, 13.4), 5, p['eyes'], p['mouth']); c.hull(m(1, 12, 2), drum(3.4, 12, 18, 10), 'dark' if 'dark' in MATS else 'slag2'); c.hull(m(-8, 9.6, 3), slab(9, 1.2, 8, .8), 'dark' if 'dark' in MATS else 'slag2', R=E); c.blob(m(-4, 12.4, 12.6), (2.6, 2.6, 1.2), 'brass')
    hang = -56. if L < 0 else 46.; hang = -56 + (46 + 56) * (L + 1) / 2; J = m(-19, -5, 2) if L < 0 else m(-19, -5, 2); beam = g(hang * .82 + p['hx'], 88 + p['hy'] * .4, 10)                                      # a second, thin arm carries the lamp, so that he can put it where it is needed
    c.tube(bezier([g(*(top + (0, 4, 6))), g((top[0] + hang) / 2, 112, 8), g(hang * .9, 104, 9), beam], 13) if L > 0 else [J, beam], [2.2, 1.8], 'castm'); s_ = np.sin(np.radians(p['swing'] * 16)); e = beam + T @ np.array([14 * s_, -13, 0]); c.tube([beam, e], [.9], 'steel'); lamp = lantern(c, e, D @ rot('z', p['swing'] * 16), p['lit'], 1.25)
    A_ = mitten(c, g, (*p['la'], 17), (-22, 20, 8), (-4, 3, 4), (2.6, 2.4), 'castm', 'glove', T, 1.15); B = mitten(c, g, (*p['lb'], 14), (24, 20, 8), (4, 3, 4), (2.6, 2.4), 'castm', 'glove', T, 1.15)
    if p['sleep'] >= 0: sleepy(c, m(14, 16, 4), p['sleep'])
    return f.finish(MATS, A_, lamp, B)


def frames():
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(pos=(-5, 0, 0), hx=9, hy=4, nodd=-8, la=(-26, 40), swing=-.6, eyes='fierce'), dict(pos=(6, 0, 0), hx=-12, hy=-12, nodd=12, la=(-58, 22), swing=1.2, eyes='fierce', mouth=1.), dict(pos=(-4, 0, 0), hx=14, hy=8, nodd=-14, la=(-30, 48), lb=(38, 46), swing=-1.2, eyes='fierce'), dict(pos=(8, 0, 0), hx=-20, hy=-40, nodd=20, la=(-52, 14), swing=1.8, eyes='fierce', mouth=1.),
        dict(pos=(-6, 0, 0), hx=8, hy=8, nodd=-18, la=(-30, 40), lb=(38, 40), eyes='shut', mouth=1., swing=-1.6), (dict(la=(-10, 26), lb=(10, 26), eyes='glad'), dict(la=(-4, 26), lb=(4, 26), eyes='glad')), dict(hx=-6, hy=-52, nodd=14, la=(-32, 8), lb=(36, 8), eyes='shut'), lambda t: dict(swing=.22 * s(t), hy=1.2 * s(t)))
    F['right'] = [q | dict(light=1., swing=.22 * s(i / 6)) for i, q in enumerate(F['idle'])]; F['sway'] = [REST | dict(light=v, swing=w, eyes='wide') for v, w in ((-1., .9), (-1., -.9), (-1., 1.4), (-.4, 1.2), (.4, .8), (1., -.8))]; return F
