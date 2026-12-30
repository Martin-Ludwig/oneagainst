"""The Broom: a broom as wide as a street. One sees its bristles and a piece of its handle, and it is no villain: it does not know that there was a fight.

It has no face. lift: how high it hangs. bent: how many bristles are broken, 0 to 2. sway: which way the bristles drag."""
from smallstuff import *

W, H, OX, OY = SIZE = (288, 236, 148, 14)
MATS = STOVE | {'brist': (R('5c4018', 'a07830', 'd8b058', 'f4dc98', 'fff4cc'), .1, .06), 'bristd': (R('3c2810', '6c4c1c', 'a07830'), .05, .06), 'oakb': (R('4c2c1c', '84543c', 'c08c60', 'ecc498', 'fff0d4'), .2, .06), 'pole': (R('1c3c4c', '30687c', '5ca0ac', 'a8dcd8'), .4, .04), 'dustg': (R('5c5678', '867ea2', 'b0a8c6', 'dcd4ec'), .05, .10)}
REST = BASE | dict(lean=0, lift=0., bent=0, sway=0., dust=.3, spill=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, .84, tip=-10); D = T @ rot('z', p['lean']); u = p['lift']; w = p['sway']; k = lambda x, y, z=0.: g(0, u) + D @ np.array([x, y * p['squash'], z], float)
    # the handle goes up out of the picture
    c.tube([k(4, 78, 0), k(14, 128, -10), k(28, 200, -24)], [8, 7.4, 7.4], 'pole'); c.hull(k(4, 80), drum(8, 11, 24, 9), 'oakb', R=D @ rot('z', -9)); c.hull(k(7, 92, -2), drum(2.4, 9.6, 24), 'goldn', R=D @ rot('z', -10))
    c.hull(k(0, 66), slab(72, 10, 20, 5), 'oakb', R=D); [c.blob(k(x, 67, 20.4), 2.6, 'goldn') for x in (-58, -20, 20, 58)]; c.tube([k(-66, 60, 20.6), k(66, 60, 20.6)], [1.4], 'bristd')
    r = np.random.default_rng(4); bad = {1: (7,), 2: (7, 15)}.get(p['bent'], ())
    for z, m in ((-12, 'bristd'), (2, 'bristd'), (14, 'brist')):
        for i in range(23):
            x = -66 + 6 * i + r.uniform(-1.2, 1.2); a = r.uniform(-3, 3); L = 56 + r.uniform(-3, 2); e = np.array([x * 1.10 + a + 16 * w, 58 - L, z * 1.3])
            if z == 14 and i in bad: c.tube([k(x, 58, z), k(x + 1, 36, z + 4), k(x + 15, 26, z + 9), k(x + 20, 34, z + 9)], [3.4, 3.2, 2.8, 1.6], 'headm'); continue
            c.tube([k(x, 58, z), k(x + (e[0] - x) * .3, 34, z * 1.1), k(*e)], [3.3, 3.1, 1.5], m)
    # what it stirs up, and bristles that fall
    q = np.random.default_rng(9)
    for i in range(int(4 + 22 * p['dust'])): x = q.uniform(-1, 1) * (84 + 24 * p['dust']) - 34 * w; a = q.uniform(3, 7) * (.6 + .7 * p['dust']); c.blob(g(x, a * .6 + q.uniform(0, 16) * p['dust'], q.uniform(18, 34)), (a * 1.3, a, a), 'dustg')
    if p['spill']: [c.tube([g(x, y - 40 * p['spill'], 30), g(x - 8, y - 22 - 40 * p['spill'], 32), g(x - 11, y - 44 - 40 * p['spill'], 30)], [2.8, 2.8, 1.2], 'brist') for x, y in ((-72, 104), (-94, 88), (-52, 92))]
    return f.finish(MATS, k(-60, 20), k(60, 20), k(0, 60))


def frames():
    """b1_ and b2_: with one and with two broken bristles. rests: she has stopped sweeping. falls: over, as slowly as a tree. gone_by: the next sweep fails."""
    s = lambda t: np.sin(6.283 * t); P = lambda **k: REST | k
    F = dict(idle=[P(sway=.35 * s(i / 6), dust=.25 + .1 * abs(s(i / 6)), lift=2 * abs(s(i / 6))) for i in range(6)], wind=[P(lift=a, sway=-.4 * a / 16, lean=-a / 4) for a in (6, 12, 16, 16)], slash=[P(lift=8, lean=5, sway=.5, spill=.2, pos=(-10, 0, 0)), P(lift=5, lean=3, sway=.3, spill=.6, pos=(-10, 0, 0)), P(spill=.9, dust=.5), P()], **{'raise': [P(lift=a, sway=-.5, lean=-a / 5, dust=.1) for a in (10, 22, 32, 36)]},
             final=[P(lean=9, sway=1.2, dust=1., pos=(-26, 0, 0)), P(lean=12, sway=1.5, dust=1.3, pos=(-44, 0, 0)), P(lean=6, sway=.8, dust=1., pos=(-26, 0, 0)), P(sway=.2, dust=.6, pos=(-8, 0, 0))], hurt=[P(lift=8, lean=-8, sway=-.6, spill=.3), P(lift=3, lean=-4, sway=-.2)], ovation=[P(), P(lift=1)], down=[P(lean=-6, dust=.4), P(lean=-13, dust=.7), P(lean=-15, dust=.5)])
    for n in (1, 2): F |= {f'b{n}_{a}': [q | dict(bent=n) for q in F[a]] for a in ('idle', 'wind', 'slash', 'raise', 'final', 'hurt')}
    F['rests'] = [P(dust=0.), P(dust=.1)]; F['falls'] = [P(lean=-a, lift=0, dust=d, squash=1.) for a, d in ((3, .1), (8, .1), (14, .3), (20, .6), (24, 1.))]; return F
