"""King Ant once more, seen by somebody who is small: taller than a hero, with the same crown of yellow paper and a corner of the picnic cloth as a cape.

load: what he holds above himself ('crumb', 'cube', 'riva'), up: 0 to 1. He holds it out in front, not over his crown, because the picture ends there. For 'riva' her picture is laid on top, so the game has to leave her out in her own place."""
from smallstuff import *

W, H, OX, OY = SIZE = (248, 214, 132, 12)
MATS = STOVE | {'antm': (R('141028', '30204c', '543c6c', '8c709c', 'dcc4e4'), .75, .04), 'limbm': (R('141028', '2c2044', '503860', '806488', 'c4a8c4'), .4, .04), 'crownm': (R('8c5010', 'c88818', 'f8c030', 'fce064', 'fff4b0'), .15, .06), 'crum': (R('a8743c', 'd8a868', 'f0d098', 'fcecc8', 'fffbec'), .03, .08), 'crus': (R('4c2414', '84441c', 'b86c2c', 'dc9c50', 'f8d090'), .3, .07), 'cube': (R('8c98c0', 'c4d0e8', 'f0f6ff', 'ffffff'), .5, .06), 'chkw': (R('9cb4b8', 'd4e8e4', 'f8fffc', 'ffffff'), .03, .05), 'chkt': (R('145058', '24848c', '4cb8b4', '9ce4d4'), .03, .05)}
REST = BASE | dict(lean=0, la=(-54, 44), ra=(44, 40), step=0., load='', up=0., feel=0., fall=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, .80, tip=-10); D = T @ rot('z', p['lean']); Q = p['squash'] * (1 - .05 * p['up'] * (p['load'] != '')); k = lambda x, y, z=0.: g(0, 0) + D @ np.array([x, y * Q, z], float); st = p['step']
    # behind: the abdomen, and the cape over it
    c.blob(k(30, 38, -6), (25, 19, 19), 'antm', R=D @ rot('z', 26)); [c.tube([k(30, 38, -6) + D @ rot('z', 26) @ np.array([x, 19.4 * np.cos(a) * r, 19.4 * np.sin(a) * r]) for a in np.linspace(-1.9, 1.9, 11)], [1.2], 'limbm', new=False) for x, r in ((-8, .95), (2, 1.), (12, .88))]
    # four legs
    for x, z, u in ((-20, 10, 14), (-6, 14, 11), (14, 12, 12), (30, -8, 13)): b = g(x * 1.18 - 6 * st * (x < 0), 3, z); a = k(x * .4, 36, z * .5); m = lerp(a, b, .45) + np.array([np.sign(x) * 5, u, 0]); c.tube([a, m], [4, 3.4], 'limbm'); c.tube([m, b], [3.2, 2.2], 'limbm', new=False); c.blob(b + T @ np.array([-3, 0, 1]), (6, 3, 4.4), 'inkn')
    c.blob(k(0, 46), (17, 19, 15), 'antm', R=D); c.blob(k(-3, 68), (10, 10, 9), 'antm', R=D)
    for i in range(4):                                              # squares of the cloth
        for j in range(4): x0, y0 = 6 + 8 * i, 72 - 11 * j; q = lambda x, y: k(x + .25 * (72 - y), y - .12 * (x - 6), 15 - .012 * (x - 14) ** 2 - .1 * (72 - y)); c.poly([q(x0, y0), q(x0 + 8, y0), q(x0 + 8, y0 - 11), q(x0, y0 - 11)], 'chkt' if (i + j) % 2 else 'chkw', normal=tuple(D @ np.array([.2 + .1 * i, .1, 1.])), new=i + j == 0)
    c.tube([k(6, 73, 13), k(-4, 66, 13), k(-12, 68, 9)], [2.4], 'chkt'); c.blob(k(-4, 65.4, 15), 3.2, 'crownm')
    n = D @ rot('z', p['nod']); v = lambda x, y, z=0.: k(-8, 92) + n @ np.array([x, y, z], float); c.blob(v(0, 0), (21, 18, 18), 'antm', R=n)
    [c.tube([v(-8, 13, 7 * s), v(-20 - p['feel'], 24 + 3 * s, 9 * s), v(-32 - p['feel'], 20 + 4 * s, 10 * s)], [2, 1.7, 1.2], 'limbm') for s in (-1, 1)]; [c.tube([v(-13, -11, 6 * s), v(-20, -13 - 2 * p['mouth'], 5 * s), v(-20, -16 - 3 * p['mouth'], 1.5 * s)], [2.2, 1.8, 1], 'limbm') for s in (-1, 1)]
    h = lambda x, y: v(-6 + x, y, 18.4 - .024 * x * x - .02 * y * y); E = p['eyes']; [c.blob(h(7.6 * s, 1), (6, 6.8, 2.2), 'whitew', R=n) for s in (-1, 1) if E not in ('shut', 'glad')]; up = lambda x, y: h(x, y) + n @ np.array([0, 0, 2.]); pale_lids(c, up, E, 7.6, 0, 4.4, 'chkw', 1.1) if E in ('shut', 'glad') else look(c, up, p, 0, 1, 2.9, 7.6, .2); E in ('fierce',) and [c.tube([up(12 * s, 9.4), up(3 * s, 5.6)], [1.6], 'antm') for s in (-1, 1)]; lips(c, h, p, 0, -9, 3.4)
    for i in range(7): a, b = 6.283 * i / 7, 6.283 * (i + 1) / 7; m = (a + b) / 2; q = lambda t, r, y: v(2 + r * np.cos(t), 14 + y, r * np.sin(t)); c.poly([q(a, 14, 0), q(b, 14, 0), q(b, 15, 9), q(m, 16.4, 21), q(a, 15, 9)], 'crownm', normal=tuple(n @ np.array([np.cos(m), .35, np.sin(m)])), new=i == 0)
    # hands, and what lies on them
    H_ = []; top = None
    if p['load']: u = p['up']; o = g(-50, 24 + 74 * u + dict(crumb=14, cube=16, riva=0)[p['load']], 12); w = dict(crumb=22, cube=17, riva=12)[p['load']]; R_ = D @ rot('z', 5 * np.sin(p['phase'] * 6.283)); arm = [(o + R_ @ np.array([w * s, -12, 6])) for s in (-1, 1)]
    if p['load'] == 'crumb':
        r = np.random.default_rng(5); c.blob(o, (25, 14, 16), 'crum', R=R_); [c.blob(o + R_ @ np.array([24 * np.cos(a) * .8, 13 * np.sin(a) * .7, 5]), (r.uniform(7, 11), r.uniform(6, 8), 9), 'crum', R=R_, new=False) for a in np.linspace(0, 6.283, 10)[:-1]]; c.tube([o + R_ @ np.array([x, 13 - .016 * x * x, 6]) for x in np.linspace(-22, 22, 9)], [4, 5.4, 4], 'crus')
    if p['load'] == 'cube': c.hull(o + np.array([0, 3, 0]), slab(17, 15, 15, 2), 'cube', R=R_ @ rot('y', 24)); [c.mark(o + np.array([0, 3, 0]) + R_ @ rot('y', 24) @ np.array([x, y, 15.2]), -1, 2) for x, y in np.random.default_rng(2).uniform(-13, 13, (24, 2))]
    if p['load'] == 'riva': top = o + np.array([0, -7, 0])
    for i, (s, e) in enumerate(((-1, p['la']), (1, p['ra']))):
        b = arm[i] if p['load'] else g(*e, 18); a = k(16 * s - 4, 62, 5); m = lerp(a, b, .5) + np.array([0 if p['load'] else 5 * s, -10 if p['load'] else -5, 6]); c.tube([a, m, b], [4, 3.6, 3.2], 'limbm'); c.blob(b, 5, 'antm'); H_.append(b)
    if p['sleep'] >= 0: sleepy(c, v(24, 26, 4), p['sleep'])
    out = f.finish(MATS, H_[0], H_[1], h(0, 0))
    if top is None: return out
    import partner; F = partner.frames(); im = np.asarray(partner.draw_thimble(F['fist'][0] if not isinstance(F['fist'], dict) else F['fist'])[0]); a = np.array(out[0]); x, y = c.project(top)[:2]; x0, y0 = int(round(x)) - partner.OX, int(round(y)) - (partner.H - partner.OY)
    for j in range(im.shape[0]):
        for i in range(im.shape[1]):
            if im[j, i, 3] and 0 <= y0 + j < a.shape[0] and 0 <= x0 + i < a.shape[1]: a[y0 + j, x0 + i] = im[j, i]
    return (a, *out[1:])


def frames():
    """lifts_*: he picks it up, holds_*: he holds it for two and a half seconds, throws: his empty hands afterwards. drops: it has fallen on his head."""
    s = lambda t: np.sin(6.283 * t); P = lambda **k: REST | k; F = acts(REST, dict(la=(-34, 80), lean=-8, eyes='fierce', pos=(8, 0, 0)), dict(la=(-82, 54), lean=11, eyes='fierce', pos=(-16, 0, 0), step=1., mouth=.6), dict(la=(-50, 134), ra=(44, 130), eyes='fierce', mouth=1.), dict(la=(-84, 24), ra=(26, 72), lean=16, eyes='shut', mouth=1.2, pos=(-18, 0, 0), step=1.), dict(lean=-9, eyes='shut'), (dict(la=(-32, 56), ra=(4, 56), eyes='shut'), dict(la=(-24, 60), ra=(-6, 60), eyes='glad')), dict(lean=-4, squash=.78, eyes='shut', la=(-56, 14), ra=(48, 14)), lambda t: dict(feel=3 * s(t)))
    for l in ('crumb', 'cube', 'riva'): F[f'lifts_{l}'] = [P(load=l, up=u, eyes='shut' if u < 1 else 'open', lean=3 * (1 - u)) for u in (.1, .5, .85, 1.)][l == 'riva':]; F[f'holds_{l}'] = [P(load=l, up=1., phase=i / 4, feel=2 * s(i / 4), squash=1 - .012 * (i % 2), mouth=.3 * (i % 2)) for i in range(4)]
    F['throws'] = [P(la=(-60, 128), ra=(20, 132), lean=-5, eyes='fierce'), P(la=(-86, 82), ra=(-30, 86), lean=15, eyes='fierce', step=1., mouth=.6), P(la=(-70, 50), lean=6, eyes='fierce')]; F['drops'] = [P(squash=.72, eyes='shut', la=(-50, 90), ra=(34, 90)), P(squash=.80, eyes='shut', la=(-52, 60), ra=(38, 60)), P(squash=.94, eyes='wide')]; F['talk'] = [P(mouth=.8), P()]; return F
