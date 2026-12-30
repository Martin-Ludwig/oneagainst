"""The Smalls: a whole people behind the stove, as tall as a bean. Here they are as tall as Tau.

speck    a captain with half a walnut as a hat           child    Harbour Child, a pot lid for a cap, always barefoot
old      Old Small, the cap of an acorn, a long beard     farmer   Farmer Small, a hat of straw and a fork made of a comb
countess Countess Crumb, a thimble as her dress, on her finger a brass screw      a to e  the others"""
from smallstuff import *

W, H, OX, OY = SIZE = (112, 118, 56, 10)
MATS = STOVE | {'straws': (R('7c5820', 'b88c38', 'e4c060', 'f8e498', 'fffcd4'), .05, .08), 'hairb': (R('241420', '442430', '6c4040', '945c50'), .2, .05), 'hairg': (R('6c3c14', 'a8681c', 'dc9c34', 'f8d070'), .2, .05)}
WHO = {'speck': ('skina', 'navyw', 'mustw', 'hairg', 'walnut'), 'child': ('skinb', 'mustw', 'tealw', 'hairb', 'lid'), 'old': ('skina', 'leafw', 'walnut', 'whitew', 'acorn'), 'farmer': ('skinb', 'tealw', 'straws', 'hairb', 'straw'), 'countess': ('skina', 'tinm', 'plumw', 'whitew', 'crown'),
       'a': ('skina', 'plumw', 'boxp', 'hairb', 'cap'), 'b': ('skinb', 'leafw', 'mustw', 'hairb', 'scarf'), 'c': ('skina', 'mustw', 'navyw', 'whitew', 'scarf'), 'd': ('skinb', 'boxb', 'whitew', 'hairg', 'cap'), 'e': ('skina', 'tealw', 'plumw', 'hairg', 'acorn')}
REST = BASE | dict(lean=0, la=(-20, 27), ra=(20, 26), step=0., who='speck', k=1., hat=True, hold='', tiny=False, sooty=0.)


def draw(p):
    who = p['who']; skin, coat, trim, hair, hat = WHO[who]; f, c, T, g = stand(p, SIZE, 1., tip=-18); D = T @ rot('z', p['lean']); st = p['step']; K = p['k'] * (.72 if who == 'child' else .9 if who == 'old' else 1.); k = lambda x, y, z=0.: g(0, 0) + D @ (np.array([x, y * p['squash'], z], float) * K); gown = who == 'countess'
    for s in () if gown and not p['tiny'] else (-1, 1): b = g((7 * s + 6 * st * s) * K, (2.4 + 4 * max(0, st * s)) * K, 4); c.tube([k(6 * s, 14), b], [3.2 * K], coat if who != 'child' else skin); c.blob(b + T @ np.array([-2.4, 0, 1]), (6 * K, 3 * K, 4 * K), 'walnut' if who != 'child' else skin)
    # a bean in a coat
    if gown and not p['tiny']:
        c.hull(k(0, 20), drum(20 * K, 23 * K, 30, 15 * K), 'tinm', R=D); [c.hull(k(0, y), drum(1.5 * K, r * K, 30), 'goldn', R=D) for y, r in ((1.6, 24.4), (39, 15.8))]; c.blob(k(0, 40), (15 * K, 7 * K, 14 * K), 'plumw', R=D)
        for i, y in enumerate((8, 14, 20, 26, 32)): [c.mark(k((22.6 - .19 * y) * np.sin(a) + dx, y + dy, (23.4 - .19 * y) * np.cos(a)), hexc('4c5c7c'), 9) for a in np.arange(-1.2 + .13 * (i % 2), 1.3, .27) for dx in (-.7, 0, .7) for dy in (-.7, 0, .7)]
        c.tube([k(16 * np.cos(a), 43, 14 * np.sin(a)) for a in np.linspace(-.4, 3.6, 17)], [4 * K], 'whitew')
    else:
        c.blob(k(0, 25), (14 * K, 17 * K, 12.6 * K), coat, R=D); c.hull(k(0, 13), drum(1.7 * K, 13.6 * K, 26), trim, R=D); c.tube([k(12.4 * np.cos(a), 39, 11.4 * np.sin(a)) for a in np.linspace(0, 6.283, 21)], [2.7 * K], trim)
        if who == 'speck': [c.blob(k(-5 + dx, y, 12.6), 1.5 * K, 'goldn') for dx in (0, 8) for y in (19, 26, 33)]
        else: c.hull(k(5, 20, 12), slab(4 * K, 3.6 * K, 1 * K, .5), trim, R=D @ rot('z', 6))
    n = D @ rot('z', p['nod']); v = lambda x, y, z=0.: k(-1, 53) + n @ (np.array([x, y, z], float) * K); c.blob(v(0, 0), (14 * K, 13.4 * K, 13 * K), skin, R=n); c.blob(v(-12.6, -2, 5), (2.8 * K, 2.6 * K, 2.6 * K), skin)
    # hair, and what is on it
    B = lambda q, r, m, **kw: c.blob(v(*q), tuple(i * K for i in r), m, R=n, **kw)
    if hat == 'crown' and not p['tiny']: B((3, 9, -2), (14, 9, 13.4), 'whitew'); B((4, 20, -2), (9.6, 10, 9), 'whitew'); B((4, 31, -2), (6, 6, 6), 'whitew'); c.hull(v(3, 14), drum(1.4 * K, 12 * K, 26), 'goldn', R=n); [c.tube([v(3 + 11 * np.cos(a), 15, 11 * np.sin(a)), v(3 + 12.4 * np.cos(a), 21, 12.4 * np.sin(a))], [1.4 * K, .5 * K], 'goldn') for a in np.linspace(0, 6.283, 9)[:-1]]
    else:
        B((4, 3.4, -3), (13.8, 12.4, 13.4), hair); hat in ('walnut', 'scarf') and [B((5 + 3 * i, -3 - 4 * i, 7), (4.4, 5, 4), hair, new=False) for i in range(3)]
    if who == 'old': c.tube([v(-8, -7, 9), v(-10, -18, 11), v(-7, -30, 11)], [5.4 * K, 5 * K, 1.4 * K], 'whitew'); B((-11, -5, 8), (5, 2.4, 3), 'whitew')
    if p['hat']:
        t = n @ rot('z', -8)
        if hat == 'walnut': B((2, 10, 0), (17.4, 11.4, 16.4), 'walnut'); c.tube([v(-15.4 + 1, 8.6, 0), v(-6, 18, 6), v(6, 21, 6), v(18, 11, 2)], [1.4 * K], 'acorn'); c.hull(v(2, 6), drum(1.7 * K, 17 * K, 28), 'goldn', R=t); [c.tube([v(4 + dx, 12, 14), v(8 + dx, 19, 9)], [.9 * K], 'hairb') for dx in (-9, 2)]
        if hat == 'acorn': B((2, 10, 0), (16.4, 9, 15.6), 'acorn'); c.tube([v(2, 18), v(5, 25)], [1.9 * K, 1.4 * K], 'walnut'); [c.mark(v(2 + 15 * np.cos(a) * np.cos(b), 11 + 8.6 * np.sin(b), 15.4 * np.sin(a) * np.cos(b)), hexc('4c3c20'), 6) for b in (.1, .5, .9) for a in np.arange(0, 3.2, .22)]
        if hat == 'lid': c.hull(v(2, 11), drum(1.8 * K, 16 * K, 28, 13 * K), 'tinm', R=t); B((2, 15, 0), (3, 3, 3), 'headm')
        if hat == 'straw': c.hull(v(2, 9), drum(1.5 * K, 23 * K, 30), 'straws', R=t); B((2, 12, 0), (12.6, 9, 12), 'straws'); c.hull(v(2, 11), drum(1.7 * K, 13.4 * K, 26), 'plumw', R=t)
        if hat == 'cap': B((2, 9, 0), (14.6, 8, 14), trim); c.hull(v(-12, 7, 4), slab(6.4 * K, 1.2 * K, 7 * K, .8), trim, R=n)
        if hat == 'scarf': B((3, 5, -1), (15.4, 13, 14.6), trim); B((-9, -11, 6), (3.4, 3, 3), trim)
    q = p['mouth']; h = lambda x, y: v(-5 + x, y - 1, 12.6 - .05 * x * x); look(c, h, p, 0, 1, 2.1 * K ** .5, 4.8 * K, .3 if who in ('old', 'child') else 0.)
    if who == 'countess': [c.mark(h(s * 4.8 + u, 5 + .1 * u), hexc('8c58b0'), 12) for s in (-1, 1) for u in np.arange(-2, 2.1, .4)]; c.blob(h(7.4, -4), (1.8 * K, 1.2 * K, .8 * K), 'blush')
    lips(c, h, p, 0, -5.4, 2.2)
    H_ = []
    for s, e in ((1, p['ra']), (-1, p['la'])): b = g(e[0] * K, e[1] * K, 13 if s < 0 else 8); ends(c, k(11 * s, 34, 4), b, 'plumw' if gown else coat, (3.8 * K, 3.4 * K, 3 * K), skin, 3.7 * K, (0, -4, 3)); H_.insert(0, b)
    if gown and not p['tiny']: b = H_[0]; c.tube([b + T @ np.array([-2, 2.6, 4]), b + T @ np.array([-4.4, 7.4, 5])], [1.7], 'goldn'); c.hull(b + T @ np.array([-5, 9, 5.4]), drum(1.5, 4.6, 18), 'goldn', R=T @ rot('z', 26)); c.tube([b + T @ np.array([-8, 11, 7]), b + T @ np.array([-1.6, 9.6, 8])], [.7], 'inkn')
    o = p['hold']; a = H_[0]; w = lambda x, y, z=2.: a + T @ np.array([x, y, z], float)
    if o == 'fork': c.tube([w(0, -26), w(0, 30)], [1.5], 'matchw'); c.hull(w(0, 32), slab(8, 1.6, 1.4, .6), 'walnut', R=T); [c.tube([w(x, 32), w(x, 42)], [1.1, .7], 'walnut') for x in (-7, -3.5, 0, 3.5, 7)]
    if o == 'lamp': c.tube([w(0, 0), w(-1, -6)], [.7], 'inkn'); c.hull(w(-1, -13), drum(5.4, 4.4, 16), 'flamem', R=T); [c.hull(w(-1, y), drum(1, 5, 16), 'goldn', R=T) for y in (-7, -19)]
    if o == 'basket': c.hull(w(4, -4, 6), drum(5.4, 7, 22, 9.6), 'straws', R=T); c.hull(w(4, 1.4, 6), drum(1, 10.4, 22), 'acorn', R=T)
    if o == 'candle': c.hull(w(0, 8), drum(8, 2.8, 16), 'whitew', R=T); c.blob(w(0, 20), (2.6, 4.6, 2.6), 'flamem')
    if o == 'snuffed': c.hull(w(0, 8), drum(8, 2.8, 16), 'whitew', R=T); c.tube([w(0, 15), w(1, 19)], [.8], 'inkn'); c.tube([w(1 + 3 * np.sin(t * 6), 21 + 15 * t) for t in np.linspace(0, 1, 9)], [1.2, 1.6, .5], 'whitew')
    if p['sleep'] >= 0: sleepy(c, v(14, 14, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames(who='speck'):
    """What everybody here can do. hands: they hold on to each other."""
    s = lambda t: np.sin(6.283 * t); P = lambda **k: REST | dict(who=who) | k; I = [P(squash=1 + .02 * s(i / 6), nod=2 * s(i / 6)) for i in range(6)]
    return dict(idle=I, talk=[P(mouth=.9, la=(-24, 34)), P(la=(-22, 30))], calls=[P(mouth=1.2, la=(-16, 48), ra=(16, 46), nod=-6), P(mouth=.8, la=(-17, 46), ra=(17, 44), nod=-6)], points=[P(la=(-32, 46), mouth=.5), P(la=(-31, 45))], up=[P(nod=-22, eyes='wide')], glad=[P(eyes='glad', la=(-22, 48 + 5 * (i % 2)), ra=(22, 50 - 5 * (i % 2)), mouth=.8) for i in range(4)], sad=[P(nod=14, la=(-6, 26), ra=(8, 25))], hands=[P(la=(-25, 26), ra=(25, 26), eyes='shut'), P(la=(-25, 26), ra=(25, 26), nod=-16)], shy=[P(la=(-4, 30), ra=(5, 29), nod=8)], waves=[P(la=(-24, 54), eyes='glad'), P(la=(-28, 50), eyes='glad')], holds=[P(hold=dict(farmer='fork', countess='candle').get(who, 'lamp'), la=(-24, 34))])
