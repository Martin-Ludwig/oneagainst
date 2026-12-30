"""What the figures of the seven courses have in common: vegetables, bread, glass and herbs. Before the finale all food is a little grey."""
from smallstuff import *

FOOD = STOVE | {
    'pink': (R('6c3050', 'a85878', 'd48ca0', 'f0bcc4', 'fce4e4'), .4, .03), 'pale': (R('9c8c90', 'd8ccc4', 'f4ece0', 'ffffff'), .2, .03), 'herb': (R('24443c', '447058', '78a078', 'b0cca0', 'e4f0cc'), .1, .05), 'silv': (R('4c5470', '8c98b4', 'ccd4e4', 'ffffff'), 1.1, .02),
    'on5': (R('643c2c', 'a06c44', 'cc9c64', 'ecc890', 'fff0cc'), .4, .03), 'on4': (R('6c3c4c', 'a46870', 'd09890', 'f0c8b4', 'fff0e0'), .4, .03), 'on3': (R('5c3868', '8c6494', 'b894b8', 'dcc4d8', 'f8ecf4'), .5, .02), 'on2': (R('787098', 'a8a4c4', 'd0d0e0', 'f0f0f8', 'ffffff'), .5, .02), 'on1': (R('8c9c88', 'bccab0', 'e0e8d0', 'f8fcec', 'ffffff'), .5, .02), 'on0': (R('7c9c50', 'b0cc70', 'dcec9c', 'f8fcd4', 'ffffff'), .6, .02),
    'crst': (R('6c4430', 'a87448', 'd0a068', 'ecc898', 'fff0d4'), .3, .08), 'crsc': (R('6c6468', '9c9490', 'c4bcb0', 'e0dccc', 'f8f4e8'), .1, .06), 'crsg': (R('7c4010', 'cc7c18', 'f8b434', 'fce080', 'fffbd8'), .8, .05), 'crmb': (R('b49470', 'e8d0a4', 'fff4d4', 'ffffff'), .05, .06),
    'glss': (R('5c88a0', '94c4d4', 'd4f0f4', 'ffffff'), 1.1, .0), 'velv': (R('3c2c68', '6450a0', '9480cc', 'c8b8f0'), .15, .05), 'gold_': (R('5c3414', 'a86c20', 'e8b040', 'fce08c', 'fffbd8'), 1.0, .03), 'pead': (R('2c5434', '509050', '88bc68', 'c4e494', 'f4fcd0'), .6, .02), 'papk': (R('a08c74', 'd8c4a0', 'f8ecd0', 'ffffff'), .05, .04), 'strp': (R('1c5458', '34908c', '70c4b4', 'b8ecd8'), .1, .04), 'crea': (R('a89c8c', 'e0d4bc', 'fff8e4', 'ffffff'), .05, .04), 'woo_': (R('4c3024', '885c3c', 'bc8c5c', 'ecc490'), .1, .08), 'leat': (R('4c2430', '84485c', 'b87888', 'e8b4b4'), .5, .03)}


def ring_(c, D, o, R_, m, n=20, w=1.2): c.tube([o + D @ np.array([R_ * np.cos(a), 0, R_ * np.sin(a)]) for a in np.linspace(0, 6.283, n)], [w], m)


def bow(c, o, D, m, k=1.):
    """A ribbon with two loops and two ends."""
    q = lambda x, y, z=0.: o + D @ np.array([x * k, y * k, z * k], float)
    for s in (-1, 1): c.blob(q(4.6 * s, 1.2, 0), (4.4 * k, 3. * k, 1.8 * k), m, R=D @ rot('z', 16 * s)); c.tube([q(0, 0, -.4), q(2.6 * s, -4, 0), q(4.4 * s, -8, 0)], [1.6 * k, 1.8 * k, 1.2 * k], m)
    c.blob(q(0, 0, 1), (2.2 * k, 2.2 * k, 1.8 * k), m)


def feet(c, k, g, p, m, x=8, y=14, w=2.6, shoe=None):
    for s in (-1, 1): b = g(x * s + 8 * p['step'] * s, 3.2 + p['hop'] * .6, 6); c.tube([k(x * .8 * s, y), b], [w], m); c.blob(b + np.array([-2.6, 0, 1.]), (7, 3.8, 5), shoe or m)


def arms(c, k, g, p, m, x, y, z=6, w=(2.6, 2.4, 2.2), hand='whitew', rh=4.4, far=20):
    H_ = []
    for s, e in ((-1, p['la']), (1, p['ra'])): b = g(e[0], e[1] + p['hop'], far); ends(c, k(x * s, y, z), b, m, w, hand, rh); H_.append(b)
    return H_


def moves(REST, reach=52, up=72, rest_=34, **extra):
    """The usual moves of a small one with two arms."""
    f = lambda **k: k; return acts(REST, f(lean=-9, la=(-reach * .4, rest_ + 18), eyes='fierce', pos=(8, 0, 0)), f(lean=15, la=(-reach, rest_ + 4), eyes='fierce', pos=(-14, 0, 0), step=1.), f(la=(-34, up), ra=(34, up), hop=7., eyes='wide'), f(lean=19, hop=6., la=(-reach + 2, rest_ - 8), ra=(24, up - 8), eyes='shut', mouth=1., pos=(-14, 0, 0), step=1.), f(lean=-10, eyes='shut'), (f(la=(-17, rest_ + 2), ra=(11, rest_ + 2), eyes='shut'), f(la=(-10, rest_ + 6), ra=(4, rest_ + 6), eyes='glad')), f(lean=-6, squash=.84, eyes='shut', la=(-34, 12), ra=(34, 12)), extra.get('sway', lambda t: {}))
