"""Quarry Prince, aged six: the king of quarryking.py when he was three stones high. His crown was made for later, and his castle never gets finished."""
from guffaw import *
from raster import mix
from tide import SEA, eye

MATS = FAIR | {k: SEA[k] for k in ('stone', 'dark', 'sand', 'leaf')} | {'crown': FAIR['gold'], 'short': (R('183c5c', '2c6488', '4c98b8', '8cd0dc', 'd8f8f8'), .1, .06), 'spade': (R('0c4454', '1c7c8c', '3cb8b8', '8ce8dc', 'e0fff8'), .5, .06), 'pail': (R('7c4c10', 'c08420', 'f4bc3c', 'ffe480', 'fffbd0'), .5, .06), 'wet': (R('4c3034', '785040', 'a87c54', 'd0a878', 'f4dcb0'), .3, .02)}
SIZE = W, H, OX, OY = 190, 130, 100, 12
REST = BASE | dict(handN=(20, 22, 17), handF=(13, 19, -17), footN=(5, 0, 7.4), footF=(-3, 0, -7.4), aimN=-58., aimF=0., lean=2, crown=0., sad=0., bare=0., pail=1., full=.6)


def tower(c, o, share=1., wet=0., T=np.eye(3)):
    """A tower of sand in three storeys. Each third of its life takes one away, and the crumbs lie around it."""
    n = int(np.ceil(share * 3 - 1e-6)); q = lambda x, y, z=0: o + T @ np.array([x, y, z], float); m = 'wet' if wet else 'sand'; g = np.random.default_rng(3)
    [c.blob(q(g.normal(0, 13), 1, g.normal(0, 12)), (2.6 + 2 * g.random(), 1.7, 2.6), m) for _ in range(8 + 6 * (3 - n))]; c.blob(q(0, 0, 0), (19, 3.4, 18), m)
    y = 1.
    for i in range(n):
        r, h = 15.4 - 3.6 * i, 7.4 - .5 * i; top = i == n - 1; c.hull(q(0, y + h, 0), drum(h, r, 18, r * .9), m)
        for k in range(8 if i == 0 else 6):                          # battlements, each out of a thimble
            a = k * 6.283 / (8 if i == 0 else 6) + .3 * i; (top and share < 1 and k % 2) or c.hull(q((r * .84) * np.cos(a), y + 2 * h + 1.4, r * .84 * np.sin(a)), slab(1.8, 1.8, 1.8, .4), m, R=T @ rot('y', -np.degrees(a)))
        for a in np.arange(5) * 1.2566 + i: w = q(r * .97 * np.cos(a), y + h, r * .97 * np.sin(a)); [c.mark(w + (0, j, 0), -2) for j in (-1, 0, 1)]
        for yy in (.55, 1.4): [c.mark(q(r * .96 * np.cos(a), y + h * yy, r * .96 * np.sin(a)), -1) for a in np.arange(0, 6.283, .3)]
        y += 2 * h
    if n == 3: c.tube([q(0, y, 0), q(0, y + 12, 0)], [.7], 'bake'); c.poly([q(0, y + 12, 0), q(9, y + 9.4, 1), q(0, y + 6.6, 0)], 'spade', normal=(.2, .4, 1)); c.blob(q(13.4, 7, 8), (1.6, 2.6, 2.6), 'white')
    if n: c.hull(q(11.4, 6, 10.4), slab(1.4, 5, 3.4, 1.2), 'void', R=T @ rot('y', -42))                                       # the gate


def draw(p):
    f = Figure(p, SIZE, 1.2, yaw=36, pitch=9); c, at, T = f.c, f.at, f.T; K = facing(c); t = p['phase'] * 6.283
    stone = lambda v, x, y, z, m='stone', turn=0., R_=None: c.hull(np.array(v, float), slab(x, y, z, 2), m, R=T @ rot('y', turn) if R_ is None else R_)
    for s in (-1, 1):
        ft = np.array(p['footN' if s > 0 else 'footF'], float) + f.o * (1, 0 if f.o[1] < 0 else 1, 1); hip = at((0, 18, 6 * s)); kn = lerp(ft + (0, 5, 0), hip, .5)
        c.hull(ft + (1.8, 3, 0), slab(6.4, 3, 4.6, 1.6), 'dark'); c.tube([ft + (0, 5, 0), kn], [3.4], 'stone'); c.tube([lerp(kn, hip, -.1), hip], [6.2, 5.8], 'short')
    stone(at((0, 20, 0)), 9, 4.6, 10.4, 'short', 2); stone(at((0, 28, 0)), 9.6, 5.6, 11.4, 'stone', -3); c.hull(at((8.4, 26, 6)), slab(2.6, .7, 3, .3), 'leaf', R=T)
    for s in (-1, 1): c.tube([at((9.8, 23, 4.6 * s)), at((9.4, 33, 5.2 * s)), at((-4, 34.4, 5.6 * s))], [1.3], 'short'); c.blob(at((10.8, 23.6, 4.6 * s)), 1.4, 'pail')
    far, _, _ = f.arm(-1, (0, 30, -12), 9.4, 9.4, [4, 3.4, 3], 'dark'); stone(far, 3.8, 3.6, 3.6, 'stone')
    if p['pail'] > 0:
        B = rot('z', p['aimF']); g = lambda x, y, z=0: far + B @ np.array([x, y, z], float); c.hull(g(1, -10, 0), drum(5.4, 5.2, 16, 6.6), 'pail', R=B); c.hull(g(1, -5, 0), drum(.7, 7.2, 16), 'white', R=B); c.tube([g(1 + 6.4 * np.cos(a), -5 + 6.6 * np.sin(a), 0) for a in np.linspace(0, 3.14, 11)], [.6], 'tin')
        if p['full'] > 0: c.blob(g(1, -4.8, 0), (5.8, 3.4 * p['full'], 5.8), 'sand', R=B)
        stamp(c, g(1, -10, 6.2), ['#  #', '    ', '#  #', ' ## '], 6)
    o, F, h = f.head((2, 43.4, 0), -22); c.hull(o, slab(10.4, 8.8, 11, 3), 'stone', R=F); c.hull(h((2.4, -7.4 - 1.6 * p['mouth'], 0)), slab(8.6, 2.4, 9, 1.2), 'dark', R=F); c.hull(h((-2, 5, 11)), slab(4, 1, .6, .2), 'leaf', R=F)
    for s in (-1, 1):
        e = h((10.6, .8, 5 * s)); c.hull(e, slab(1, 4.2, 3.6, 1), 'cream', R=F); w = e + F @ np.array([1.4, 0, 0]); c.blob(h((10.2, -4, 7.8 * s)), (1, 1.2, 1.7), 'custard', R=F)
        if p['eyes'] == 'shut': stamp(c, w, ['#   #', ' ### '], 5)
        elif p['sad']: stamp(c, w, ['   ', ' ##', ' ##', 'o##'], 5, flip=s > 0); c.hull(h((11.8, 5, 5 * s)), slab(1, 1, 3.8, .4), 'dark', R=F @ rot('x', 22 * s)); s > 0 and c.blob(e + F @ np.array([2, -5.6 - 3 * (p['phase'] % 1), 1]), (1.2, 2, 1.4), 'glass')
        else: eye(c, w, p['eyes'], 3, 5); c.hull(h((11.8, 5.6 if p['eyes'] != 'fierce' else 4, 5 * s)), slab(1, 1, 3.6, .4), 'dark', R=F @ rot('x', -14 * s if p['eyes'] == 'fierce' else 6 * s))
    if p['sad']: stamp(c, h((11.4, -6.4, 0)), [' ### ', '#   #'], 5)
    # the crown of his grandfather: it only stops at his brows, and on one side a bit later
    a = p['crown']; G = F @ rot('z', 6 + 10 * a) @ rot('x', -13); k = lambda *v: h((-.6, 7.6 + 5 * a, 0)) + G @ np.array(v, float)
    c.hull(k(0, 0, 0), drum(2.4, 14, 20), 'crown', R=G); c.hull(k(0, 2.8, 0), drum(.8, 12.4, 20), 'void', R=G)
    for i in range(8): v = i * .7854 + .2; c.hull(k(12.4 * np.cos(v), 5.4, 12.4 * np.sin(v)), slab(1.6, 3.6, 3, .5), 'crown', R=G @ rot('y', -np.degrees(v))); i in (0, 1, 7) and c.blob(k(14.2 * np.cos(v), .2, 14.2 * np.sin(v)), 1.6, 'spade')
    near, _, _ = f.arm(1, (0, 30, 12.4), 9.4, 9.4, [4.2, 3.6, 3.2], 'stone'); D = rot('z', p['aimN']); g = lambda x, y=0, z=0: near + D @ np.array([x, y, z], float)
    if not p['bare']:                                              # a shovel as tall as himself
        c.tube([g(-12), g(15)], [1.5], 'bake'); c.tube([g(-12, -3.4), g(-12, 3.4)], [1.6], 'bake'); c.hull(g(20), slab(6, 5.8, 1.1, 1), 'spade', R=D); c.hull(g(26.4), slab(1.8, 3.6, 1, .8), 'spade', R=D, new=False); c.tube([g(13), g(20, 0, 1)], [1.9, .9], 'spade')
        if p['full'] > .8: c.blob(g(20, 3, 0), (5, 3.4, 4), 'sand', R=D)
    stone(near, 4.4, 4.2, 4.2, 'stone')
    if p['mouth'] > .7 and p['eyes'] == 'fierce':
        r = np.random.default_rng(2); [c.blob(g(26 + 13 * r.random(), 10 * r.normal() * .6, 7 * r.normal()), 1.4 + r.random(), 'sand') for _ in range(12)]
    if p['sleep'] >= 0: sleepy(c, h((4, 20, 8)), p['sleep'])
    if p.get('tower') is not None: tower(c, np.array([38., 0, -4]), p['tower'], p.get('wet', 0))
    return f.finish(MATS, near, g(26), far)


def frames():
    F = moves(REST, reach=21, top=50, low=14, step=9, jump=6, heavy=.8); s = lambda t: np.sin(6.283 * t); I = F['idle'][0]
    a = REST | dict(pos=(-5, 0, 0), lean=-10, handN=(-6, 38, 17), aimN=130, eyes='fierce', full=1.); b = REST | dict(pos=(8, 0, 0), lean=12, handN=(24, 22, 11), aimN=-8, eyes='fierce', mouth=1., full=.6)
    F['wind'] = [mix(I, a, k) for k in (.4, .8, 1)]; F['slash'] = [b, b | dict(aimN=4, handN=(25, 28, 10)), mix(b, I, .5), mix(b, I, .85)]
    r = REST | dict(pos=(-3, 0, 0), lean=-10, handF=(4, 53, -10), aimF=20, handN=(4, 42, 17), aimN=-100, eyes='fierce', full=1., crown=.3, nod=-8); x = REST | dict(pos=(9, 0, 0), lean=14, handF=(27, 40, -8), aimF=116, eyes='fierce', mouth=1., full=.3, crown=-.2)
    F['raise'] = [mix(I, r, k) for k in (.35, .65, .9, 1)]; F['final'] = [mix(r, x, .5), x, x | dict(full=0.), mix(x, I, .5), mix(x, I, .85)]
    u = REST | dict(lean=17, nod=8, handN=(22, 21, 9), aimN=-40, handF=(22, 20, -6), pail=0., pos=(-12, -2, 0), squash=.94, eyes='open'); F['build'] = [u | dict(tower=k, handN=(22, 21 + 3 * (i % 2), 9), aimN=-40 + 24 * (i % 2)) for i, k in enumerate((.3, .6, 1., 1.))]
    v = REST | dict(sad=1., lean=5, nod=9, handN=(13, 17, 17), aimN=-82, handF=(9, 15, -14), full=0., crown=-.2); F['stare'] = [v | dict(phase=i / 4, squash=.97 + .012 * s(i / 4), tower=.0, wet=1) for i in range(4)]
    h = F['hurt'][0] | dict(crown=1.); F['hurt'] = [h, mix(h, I, .5) | dict(eyes='shut')]
    d = REST | dict(pos=(0, -4, 0), squash=.86, lean=6, nod=16, eyes='shut', handN=(15, 13, 15), aimN=-10, handF=(12, 14, -12), pail=0., crown=-.5); F['down'] = [mix(h, d, .6) | dict(eyes='shut'), d, d | dict(sleep=.1), d | dict(sleep=.5)]; return F
