"""A small old lady at a ball, without any jewelry. Whoever knows her later sees the same eyes and the same beak.

plain: as she dances, in a grey dress and a cap, her hands in white mittens. Otherwise as she sits at home, with a high collar. The mouth never smiles."""
from nest import *

W, H, OX, OY = SIZE = (128, 116, 66, 12)
SEAT = (150, 138, 80, 12)        # with her armchair
MATS = NEST | {'oldf': (R('181c34', '2c3454', '4c587c', '8490ac', 'c8d0e0'), .3, .06), 'oldw': (R('8c90ac', 'c0c4d4', 'e8e8ec', 'ffffff'), .1, .06), 'beako': (R('3c3444', '6c5c64', 'a4908c', 'd8c8b8'), .5, .03), 'eyeo': (R('b07c2c', 'e4b850', 'fce89c', 'ffffff'), .8, .02), 'velvo': (R('2c1840', '4c2c68', '7c4c98', 'a87cc0', 'd8b8e4'), .2, .04), 'velvs': (R('143c44', '1c5c60', '34888c', '6cb8b0', 'b4e4d4'), .15, .05), 'shawl': (R('54607c', '8494ac', 'b4c4d0', 'e0ecec'), .05, .10), 'bago': (R('3c2830', '6c4844', '9c705c', 'cca484'), .3, .03), 'lace': (R('a09cb4', 'd4d0dc', 'f8f4f4', 'ffffff'), .05, .08)}
REST = BASE | dict(lean=5, plain=True, la=(-20, 34), ra=(15, 27), step=0., lid=.22, tool='', sit=False, bag=True, chair=False, big=1., crate=False, count=11)
RINGS = ('gem', 'plum', 'mint', 'mustard')


def armchair(c, T, g):
    """It has wings, buttons in its back, and the shape of somebody who has been sitting in it for a long time."""
    k = lambda x, y, z=0.: g(x, y, z); [c.blob(k(x, 4, z), (4, 5, 4), 'bago') for x in (-22, 26) for z in (-12, 16)]; c.hull(k(2, 14, 0), slab(28, 9, 20, 4), 'velvs', R=T); c.hull(k(8, 50, -14), slab(27, 42, 7, 7), 'velvs', R=T); [c.blob(k(-10 + 18 * i, 66 + 14 * j, -6), 1.8, 'goldn') for i in (0, 1, 2) for j in (0, 1)]
    for x in (-24, 33): c.tube([k(x, 30, -10), k(x, 32, 18)], [7.6, 8], 'velvs'); c.blob(k(x, 32, 22), (6, 6, 3), 'goldn')


def draw(p):
    f, c, T, g = stand(p, SEAT if p['chair'] else SIZE, p['big'], tip=-12); p['chair'] and armchair(c, T, g); D = T @ rot('z', p['lean']); k = lambda x, y, z=0.: g(0, 0) + D @ np.array([x, y * p['squash'], z], float); st = p['step']; pl = p['plain']; m = 'flannel' if pl else 'velvo'
    pl or c.tube([k(12, 12, -6), k(26, 7, -8), k(38, 3, -8)], [6, 4.4, 2], 'oldf')                                                                                # the tail
    for s in (-1, 1): c.blob(g(6 * s + 6 * st * s - 3, 3 + 3 * max(0, st * s), 7 * s), (7, 3, 4.4), 'inkn' if pl else 'beako')
    c.hull(k(0, 16), drum(13, 23, 26, 15), m, R=D); c.tube([k(0, 27), k(-1, 38), k(-2, 46)], [16, 15, 11], m); c.blob(k(-9, 36, 6), (8, 10, 9), 'oldw'); c.hull(k(0, 4), drum(1.4, 22.4, 26), 'flannell' if pl else 'goldn', R=D); c.hull(k(0, 27.4), drum(1.6, 16.4, 24), 'flannell' if pl else 'goldn', R=D)
    if pl: c.hull(k(-1, 40), drum(5, 17.4, 24, 11), 'shawl', R=D); [c.tube([k(17 * np.sin(a), 35, 17 * np.cos(a)), k(18.4 * np.sin(a), 30.6, 18.4 * np.cos(a))], [1.1, .7], 'shawl') for a in np.linspace(-2., 1.9, 12)]; c.hull(k(-2, 47), drum(1.6, 11, 20, 9), 'lace', R=D)
    else: c.hull(k(-2, 50), drum(5, 11, 20, 13), 'lace', R=D); c.blob(k(-9, 44, 10), 3, 'gem')
    n = D @ rot('z', p['nod']); h0 = k(-6, 62); v = lambda x, y, z=0.: h0 + n @ np.array([x, y, z], float); c.blob(v(0, 0), (16, 15, 14.6), 'oldf', R=n); c.blob(v(-5, -6, 4), (9, 7, 9.4), 'oldw', R=n)
    q = p['mouth']; c.tube([v(-11, -1, 4), v(-18, -2, 6), v(-24, -6, 7)], [5.2, 3.8, .8], 'beako'); c.tube([v(-10, -4 - q, 4), v(-17, -6 - 2.4 * q, 6)], [2.6, .8], 'beako')
    if True: c.hull(v(4, 9), drum(4, 13.6, 22, 10), 'lace', R=n @ rot('z', -18)); [c.blob(v(2 + 12.6 * np.cos(a), 7 + 2 * np.sin(a), 13 * np.sin(a)), 3, 'lace') for a in np.linspace(.2, 3., 7)]
    if not pl: [c.tube([v(9 + 2 * i, 15, 0), v(14 + 5 * i, 23 - 3 * i, 0)], [2.2, .8], 'oldw') for i in range(3)]
    # the eyes: round, golden, half shut, one brow of white feathers over each. They stay
    h = lambda x, y: v(-5 + x, 3 + y, 14 - .04 * x * x); Fc = facing(c)
    for s in (-1, 1):
        o = h(5.4 * s, 0); shut = p['eyes'] in ('shut', 'glad')
        if shut: [c.mark(o + Fc @ np.array([x, -.9 + .12 * x * x, 1.]), INK, 12) for x in np.arange(-3, 3.1, .4)]
        else: [c.mark(o + Fc @ np.array([x, y, 1.]), hexc('fce08c') if np.hypot(x + .5, y + .2) > 2.05 else INK, 12) for x in np.arange(-3.2, 3.3, .35) for y in np.arange(-3.2, 3.3 - 5 * p['lid'], .35) if np.hypot(x, y) < 3.3]; [c.mark(o + Fc @ np.array([x, 3.4 - 5 * p['lid'], 1.]), INK, 13) for x in np.arange(-3.4, 3.5, .35)]
        c.tube([h(5.4 * s - 3.4, 4.6), h(5.4 * s + 3.4, 5.4)], [1.3, 1.], 'oldw')
    R_ = 0; H_ = []
    for s, e, z, cnt in ((1, p['ra'], 9, 5), (-1, p['la'], 14, 6)):
        b = g(*e, z); ends(c, k(9 * s - 2, 42, 5), b, m, (4.6, 4, 3.6), 'lace' if pl else 'beako', 4.2, (2 * s, -7, 4)); H_.append(b)
        if not pl: [(c.tube([b, b + T @ np.array([-8 + 1.4 * i, -3 + 3.4 * i, 3])], [1.7, .8], 'beako'), c.blob(b + T @ np.array([-3.6 + .8 * i, -1.2 + 1.8 * i, 5]), 1.7, RINGS[(i + R_) % 4])) for i in range(3)]; R_ += 1
    if pl or p['bag']: q = H_[0]; c.tube([q + (-4, 0, 3), q + (-4, -8, 4), q + (5, -8, 4), q + (5, 0, 3)], [.9], 'bago'); c.hull(q + (.6, -14, 4), slab(7.4, 5.6, 3.4, 1.6), 'bago', R=T); c.blob(q + (.6, -8.6, 7), 1.5, 'goldn')
    b = H_[1]
    if p['tool'] == 'spoon': c.tube([b + T @ np.array([4, -4, 4]), b + T @ np.array([-14, 14, 4])], [1.3], 'silvern'); c.blob(b + T @ np.array([-17, 17, 4]), (4.4, 5.4, 2), 'silvern', R=T @ rot('z', 45))
    if p['tool'] == 'pencil': c.tube([b + T @ np.array([6, 8, 4]), b + T @ np.array([-7, -8, 4])], [1.7], 'goldn'); c.tube([b + T @ np.array([-7, -8, 4]), b + T @ np.array([-10, -12, 4])], [1.6, .4], 'papern')
    if p['tool'] == 'book': q = b + T @ np.array([-7, 3, 6]); c.hull(q, slab(9, 11, 1.4, .6), 'papern', R=T @ rot('z', 12)); c.hull(q - T @ np.array([0, 0, 1.4]), slab(10, 12, .8, .6), 'velvs', R=T @ rot('z', 12)); [c.mark(q + T @ rot('z', 12) @ np.array([x, y, 1.9]), hexc('3c4c84'), 9) for y in (6, 2, -2) for x in np.arange(-6, 6 - y * .3, .4)]; w = H_[1] if False else b + T @ np.array([-17 + 4 * np.sin(9 * p['nod']), 9, 9]); c.tube([w, w + T @ np.array([9, 13, 1])], [1.5], 'goldn')
    if p['crate']: [c.hull(g(16, 6 + 9 * i, -10), slab(15, 4, 12, .8), 'bago', R=T) for i in range(2)]
    if p['sleep'] >= 0: sleepy(c, v(14, 16, 4), p['sleep'])
    return f.finish(MATS, H_[1], H_[0], h(0, 0))


def frames():
    s = lambda t: np.sin(6.283 * t); return dict(idle=[REST | dict(nod=1.5 * s(i / 6), squash=1 + .01 * s(i / 6)) for i in range(6)], asks=[REST | dict(la=(-34, 42), lean=8)], talk=[REST | dict(mouth=.8), REST], dances=[REST | dict(step=q, lean=5 + 5 * q, la=(-30, 48 + 5 * q), ra=(20, 40)) for q in (-1., 0., 1., 0.)], reads=[REST | dict(la=(-26, 46), ra=(-14, 42), nod=9, lid=.2)], home=[REST | dict(plain=False, lean=2, nod=1.2 * s(i / 6)) for i in range(6)], sits=[REST | dict(plain=False, lean=1, chair=True, bag=False, squash=.93, la=(-24, 38), ra=(22, 38), nod=1.2 * s(i / 6)) for i in range(6)], sits_talk=[REST | dict(plain=False, lean=1, chair=True, bag=False, squash=.93, la=(-28, 46), ra=(22, 38), mouth=m) for m in (.8, 0.)], home_talk=[REST | dict(plain=False, lean=2, mouth=.8), REST | dict(plain=False, lean=2)])


def boss():
    """As she stands on the roof: rings and a teaspoon. spoon: she strikes with it. takes: she keeps what suits her better. writes: a present has to go into the book. Her last phase is `bare`: only a pencil. She is not beaten, she sits down."""
    s = lambda t: np.sin(6.283 * t); from evenfield import acts; Q = REST | dict(plain=False, bag=True, lean=2, big=1.16, tool='spoon', la=(-24, 40), ra=(-17, 28)); K = dict(eyes='open')
    F = acts(Q, dict(ra=(4, 52), lean=-4, pos=(6, 0, 0)) | K, dict(ra=(-34, 40), lean=10, pos=(-12, 0, 0), step=1.) | K, dict(ra=(6, 76), la=(-30, 60), lean=-3, nod=-6, mouth=.5) | K, dict(ra=(-36, 24), la=(-34, 34), lean=14, pos=(-16, 0, 0), step=1., mouth=.8) | K, dict(lean=-7, eyes='shut'), (dict(la=(-20, 40), ra=(-10, 38)), dict(la=(-17, 41), ra=(-12, 40))), dict(squash=.84, lean=1, crate=True, tool='', la=(-14, 28), ra=(16, 26)) | K, lambda t: dict(nod=1.5 * s(t)))
    P = lambda **k: Q | k; F['down'] = F['down'][:-1] + [F['down'][-2]]; F['down'][-1]['sleep'] = -1.
    F['takes'] = [P(la=(-38, 46), tool='', mouth=.4), P(la=(-26, 58), tool=''), P(la=(-14, 48), tool='', nod=6)]; F['writes'] = [P(tool='book', ra=(-10, 34), la=(8, 30), nod=v, lid=.3) for v in (8., 9., 10., 9.)]; F['sits'] = [P(squash=.84, lean=1, crate=True, tool='', la=(-14, 28), ra=(16, 26), nod=v) for v in (0., 1., 2., 1.)]; F['counts'] = [P(squash=.84, crate=True, tool='', la=(-20, 34 + 3 * i), ra=(-12, 36), nod=10) for i in range(2)]
    for a in ('idle', 'wind', 'slash', 'raise', 'final', 'hurt'): F[a + '_bare'] = [q | dict(tool='pencil') for q in F[a]]
    return F
