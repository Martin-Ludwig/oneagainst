"""Boot Rack: it stands there in its socks and would like you to take your shoes off first. Whoever does not gets a boot against the shin."""
from mountain import *

W, H, OX, OY = SIZE = (190, 145, 104, 12)
MATS = HUSH
REST = BASE | dict(lean=0, big=0., la=(-25, 26), lb=(24, 22), horn=60., shield=0., thrown=0., wobble=0.)


def wellie(c, p, D, mat, k=1., cuff='creamw'):
    """A winter boot that stands at p with its toe to the left."""
    q = lambda x, y, z=0.: p + D @ (np.array([x, y, z], float) * k); c.tube([q(1.6, 12.5), q(1.4, 5), q(.8, 3.4)], [3.7 * k, 3.5 * k, 3.6 * k], mat); c.blob(q(-2.6, 2.8), (6 * k, 2.9 * k, 3.6 * k), mat, R=D, new=False); c.hull(q(-1.6, .5), slab(7.2 * k, 1 * k, 3.7 * k, .6 * k), 'soot', R=D); c.tube([q(1.6, 12.6), q(1.6, 13)], [4. * k], cuff)


def draw(p):
    b = p['big']; k = 1 + .1 * b; f, c, T, g = stand(p, SIZE, 1.04 * k, tip=-8); o = g(0, 5); q = p['squash']; D = T @ rot('z', p['wobble']); h = lambda x, y, z=0.: o + T @ np.array([x, y * q, z], float)
    for s in (-1, 1):                                                         # striped socks below two posts
        c.tube([f.o + T @ np.array([15 * s, 3, 1]), h(15 * s, 7, 0)], [3.6, 3.2], 'plum'); c.blob(f.o + T @ np.array([15 * s - 2.2, 2.4, 3]), (5, 2.8, 3.6), 'plum', R=T, new=False); [c.mark(h(15 * s + x, y, 4), hexc('f0c860'), 6) for y in (1.5, 2, 4.5, 5) for x in np.arange(-3, 3.1, .5)]
        c.hull(h(16.4 * s, 27, 0), slab(2.2, 24, 8, 1), 'planks', R=T); c.blob(h(16.4 * s, 52, 0), 3, 'planks')
    for y in (9, 27): c.hull(h(0, y, 2), slab(16, 1.5, 8.6, .6), 'planks2', R=T)
    c.hull(h(0, 46.5, 1), slab(19, 7.4, 7.6, 2), 'planks', R=T); [c.mark(h(x, 46.5 + 5.4 * s, 8.8), -1, 2) for s in (-1, 1) for x in np.arange(-16, 16, .5)]
    if b: c.hull(h(0, 57, 0), slab(12, 3.4, 1.2, .6), 'mustard', R=T); [c.mark(h(x, 57 + y, 1.6), INK, 4) for x in np.arange(-9, 9.1, .5) for y in (-1, 1) if int(x + 20) % 4 < 3]
    face(c, lambda x, y: h(x, 48 + y * .8, 9), 5.4, p['eyes'], p['mouth'])
    B_ = ((-8.4, 28.6, 'teal'), (6.6, 28.6, 'teal'), (-8.4, 10.6, 'mustard'), (6.6, 10.6, 'mustard'))
    hidden = 2 * (p['shield'] > 0)
    for i, (x, y, m) in enumerate(B_):
        if i < hidden or (i == 0 and p['thrown'] > 0): continue
        t = 0 if b else (0, 5, -4, 9)[i]; wellie(c, h(x, y, 5 + (i % 2)), T @ rot('z', t) @ rot('y', (0, 14, 180, 0)[i] if not b else 0), m, .94)
    A = mitten(c, g, (*p['la'], 14), (-18, 40, 4), (-5, -4, 3), (2.6, 2.2), 'planks2', 'creamw', T, .9); B = mitten(c, g, (*p['lb'], 12), (18, 40, 4), (5, -4, 3), (2.6, 2.2), 'planks2', 'creamw', T, .9)
    if p['thrown'] > 0: wellie(c, A + T @ np.array([-8, -4, 5]), T @ rot('z', 26), 'teal', 1.05); tip = A + T @ np.array([-12, 0, 4])
    else: V = T @ rot('z', p['horn']); tip = A + V @ np.array([19, 0, 0]); c.tube([A + V @ np.array([-6, 0, 2]), A + V @ np.array([10, 0, 2])], [1.7], 'gold'); c.blob(A + V @ np.array([15, 0, 2]), (7, 3.6, 1.6), 'gold', R=V)                 # a long shoehorn
    if p['shield'] > 0: s_ = g(-25, 12, 20); E = facing(c); [wellie(c, s_ + E @ np.array([x, 0, 0]), E, 'teal', 1.9) for x in (3, -9)]
    if p['sleep'] >= 0: sleepy(c, h(20, 54, 6), p['sleep'])
    return f.finish(MATS, A, tip, B)


def frames():
    s = lambda t: np.sin(6.283 * t)
    F = acts(REST, dict(pos=(-5, 0, 0), lean=-9, la=(-14, 58), lb=(20, 26), horn=60, eyes='fierce'), dict(pos=(12, 0, 0), lean=15, la=(-33, 24), lb=(18, 24), horn=190, eyes='fierce', mouth=1.), dict(pos=(-4, 5, 0), lean=-10, la=(-14, 62), lb=(22, 44), eyes='fierce', thrown=1.),
             dict(pos=(16, 0, 0), lean=20, squash=.94, la=(-36, 34), lb=(20, 20), eyes='fierce', mouth=1., thrown=1.), dict(pos=(-6, 1, 0), lean=-14, la=(-28, 48), lb=(28, 44), horn=100, eyes='shut', mouth=1.),
             (dict(la=(-12, 34), lb=(12, 34), eyes='glad', horn=100), dict(la=(-4, 34), lb=(4, 34), eyes='glad', horn=100)), dict(pos=(0, -5, 0), lean=9, squash=.84, la=(-28, 6), lb=(28, 6), horn=170, eyes='shut'), lambda t: dict(horn=60 + 5 * s(t)))
    F['guard'] = [REST | dict(shield=1., la=(-20, 24), lb=(22, 24), horn=70, lean=-4, eyes='fierce', phase=i / 6) for i in range(4)]; F['shield'] = F['guard'][:2]; return F
