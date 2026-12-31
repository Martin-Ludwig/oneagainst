"""Miss Thyme: a bundle of herbs with a handbag and a long shopping list. She has nine twigs and one bag, and she is never late."""
from kitchenfolk import *

W, H, OX, OY = SIZE = (270, 214, 144, 12)
MATS = FOOD
REST = BASE | dict(lean=0, la=(-44, 48), ra=(40, 34), step=0., list_=1., bag=0., wag=0., basket=0)


def draw(p):
    """list_: 0 without the list, 1 with it. bag: how far the handbag swings (degrees)."""
    f, c, T, g = stand(p, SIZE, 1.24, tip=-10); D = T @ rot('z', p['lean']); q = p['squash']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x, y * q, z], float); w = p['wag']
    for s in (-1, 1): b = g(7 * s + 9 * p['step'] * s, 3.2 + p['hop'] * .6, 5); c.tube([k(6 * s, 22), b], [2.2], 'herb'); c.blob(b + np.array([-2.6, 0, 1.]), (6.4, 3.6, 4.6), 'leat')
    # nine twigs, tied in the middle: below they are a skirt, above a head full of leaves
    for i in range(9): a = i * .698 + .2; e = np.array([np.cos(a), np.sin(a)]); c.tube([k(19 * e[0] + w, 15 + 2 * (i % 2), 15 * e[1]), k(9 * e[0], 32, 7 * e[1]), k(5.4 * e[0], 45, 5 * e[1])], [3.4, 3.4, 2.8], 'woo_' if i % 3 == 0 else 'herb')
    for y in (43, 46, 49): c.tube([k(8 * np.cos(a), y, 7.6 * np.sin(a)) for a in np.linspace(0, 6.283, 18)], [1.5], 'crea', new=y == 43)
    c.blob(k(0, 57), (12, 9 * q, 10), 'herb'); c.blob(k(0, 74), (17, 15.4 * q, 15), 'herb'); r = np.random.default_rng(4)
    for i in range(52):
        a = i * 2.4; y = 1 - 2 * (i + .5) / 52; e = np.sqrt(1 - y * y); n = np.array([e * np.cos(a), y, e * np.sin(a)])
        if n[2] > .55 and -.62 < n[1] < .55: continue
        c.blob(k(0, 76) + D @ (n * (20 + 2 * (i % 3)) + np.array([w * max(y, 0), 0, 0])), (5.2, 3., 3.4), 'herb', R=D @ rot('z', np.degrees(np.arctan2(n[1], n[0]))), new=i % 2 == 0)
    for x, l in ((-11, 15), (-2, 21), (8, 17), (16, 9)): c.tube([k(x * .5, 88), k(x + 2 * w, 92 + l)], [1.6, .8], 'herb'); [c.blob(k(x * .5 + (x * .5 + 2 * w) * t + s * 3, 88 + (4 + l) * t, 1), (3.4, 1.9, 1.8), 'herb', R=D @ rot('z', 30 * s)) for t in (.45, .85) for s in (-1, 1)]
    c.blob(k(0, 73, 6), (13.4, 12.4 * q, 11), 'on1'); h = lambda x, y: k(-1 + x, 73 + y, 17.4 - .02 * x * x); look(c, h, p, 0, 2, 3.2, 8, -.1); lips(c, h, p, 0, -6, 2.6, -.02); [c.tube([h(s * 4.2 + 3.6 * np.cos(a), 2 + 3.8 * np.sin(a)) + D @ np.array([0, 0, .6]) for a in np.linspace(0, 6.283, 14)], [.55], 'gold_') for s in (-1, 1)]
    H_ = arms(c, k, g, p, 'herb', 10, 55, 5, (2.6, 2.4, 2.2), 'crea', 4.4, 22); lh, rh = H_
    # the handbag hangs on her right arm, or on the left one once the list is gone
    o = rh if p['list_'] else lh; A = T @ rot('z', p['bag']); b = lambda x, y, z=0.: o + A @ np.array([x, y, z], float); c.tube([b(-6, -9), b(-5, -2), b(0, 1), b(5, -2), b(6, -9)], [1.3], 'gold_'); c.hull(b(0, -17), slab(11, 8.6, 5, 2.), 'leat', R=A); c.hull(b(0, -12, 1), slab(11.4, 3.4, 5.2, 1.4), 'leat', R=A); c.blob(b(0, -14.6, 6.4), (2., 2., 1.2), 'gold_')
    if p['list_']:
        n = D @ np.array([0, .1, 1.]); P = [lh + np.array([1.4 * np.sin(i * .9 + 6.28 * p['phase']) - (6 if i > 6 else 0) * (i - 6) * .5, 9 - 6.6 * i if 9 - 6.6 * i + lh[1] > 4 else 4 - lh[1] , 3. + (i > 6) * 2 * (i - 6)]) for i in range(9)]
        for i, (a, e) in enumerate(zip(P, P[1:])): c.poly([a + np.array([-7.5, 0, 0]), a + np.array([7.5, 0, 0]), e + np.array([7.5, 0, 0]), e + np.array([-7.5, 0, 0])], 'papk', normal=n, new=i == 0); [c.mark(lerp(a, e, .5) + np.array([x, 0, 1.4]), hexc('5c6084'), 6) for x in np.arange(-5, 4.4 - 2 * (i % 3), .6)]
    if p['sleep'] >= 0: sleepy(c, k(20, 94, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """n_ in front of every pose: the list is gone, and she fights with the handbag. reads, crosses: one line less, turns: at the stove, stops: where does one buy that? folds."""
    f = lambda **k: REST | k; F = moves(REST, 66, 92, 44, sway=lambda t: dict(wag=.8 * np.sin(6.283 * t), bag=6 * np.sin(6.283 * t))); base = {a: F[a] for a in ('idle', 'wind', 'slash', 'raise', 'final', 'hurt', 'down')}; F |= {f'n_{a}': [q | dict(list_=0.) for q in v] for a, v in base.items()}
    F['n_slash'] = [f(list_=0., lean=-10, la=(20, 84), bag=60, eyes='fierce'), f(list_=0., lean=8, la=(-50, 70), bag=-70, eyes='fierce', step=1., pos=(-12, 0, 0)), f(list_=0., lean=16, la=(-62, 40), bag=-30, eyes='fierce', step=1., pos=(-14, 0, 0)), f(list_=0., lean=6, la=(-46, 40), bag=10)]
    F['reads'] = [f(la=(-34, 62), eyes='open', lean=4), f(la=(-34, 63), eyes='shut', lean=4)]; F['crosses'] = [f(la=(-36, 60), ra=(-22, 52)), f(la=(-36, 60), ra=(-38, 50))]; F['turns'] = [f(ra=(-20, 30), lean=8), f(ra=(-26, 26), lean=10)]; F['stops'] = [f(la=(-28, 64), eyes='wide'), f(la=(-28, 64), eyes='wide', mouth=.4)]; F['folds'] = [f(list_=0., la=(-12, 50), ra=(10, 34), eyes='shut')]; F['talk'] = [f(mouth=.4), REST]; return F
