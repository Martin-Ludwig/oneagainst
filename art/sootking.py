"""The Soot King: an enormous cloud of soot with a crown. He is shy, and in the light he covers his eyes.

cover: how far his hands are over his eyes, 0 to 1. light: he lies in the light, day_ in the names of the moves."""
from smallstuff import *
from dustbunny import fuzz

W, H, OX, OY = SIZE = (280, 212, 144, 12)
MATS = STOVE | {'smok': (R('181830', '2c2c50', '484a78', '7078a8', 'a8b4dc'), .1, .08), 'smol': (R('3c4068', '686ea0', 'a0aad4', 'd4dcf8'), .1, .07), 'smod': (R('3c3448', '64586c', '9c8c90', 'd4c4b4', 'fcf4dc'), .1, .08), 'smodl': (R('7c7080', 'b0a4a4', 'e4d8c8', 'fffaec'), .1, .07)}
REST = BASE | dict(lean=0, la=(-74, 40), ra=(66, 40), sway=0., cover=0., light=False, puff=0.)
LUMPS = [(-52, 26, 0, 28), (52, 26, -4, 28), (-26, 20, 14, 28), (26, 20, 12, 28), (0, 46, 0, 50), (-38, 60, 0, 32), (38, 62, -4, 32), (-18, 92, 0, 31), (20, 94, -4, 30), (0, 78, 6, 38)]


def draw(p):
    f, c, T, g = stand(p, SIZE, .86, tip=-8); D = T @ rot('z', p['lean']); q = p['squash']; a, b = ('smod', 'smodl') if p['light'] else ('smok', 'smol'); k = lambda x, y, z=0.: g(0, 2) + D @ np.array([x, y * q, z], float)
    for i, (x, y, z, r) in enumerate(LUMPS): w = 2.4 * np.sin(6.283 * p['sway'] + i * 1.7); c.blob(k(x + w, y + .5 * w, z), (r, r * .92 * q, r * .8), a, new=i == 0)
    for x, y, r in ((-70, 14, 10), (70, 16, 11), (-62, 56, 9), (66, 60, 10)): c.blob(k(x + 3 * np.sin(6.283 * p['sway'] + x), y, 6), r, a, new=False)
    [c.tube([k(x + 7 * np.cos(t), y + 7 * np.sin(t), z) for t in np.linspace(.4, 3.4, 9)], [1.2, 1.6, 1], b) for x, y, z in ((-44, 72, 27), (44, 76, 21), (-56, 34, 23), (50, 34, 21), (-6, 26, 41), (22, 48, 40))]
    for i in range(int(p['puff'] * 9)): u = i * 2.1; c.blob(g(-50 - 9 * (i % 4) + 8 * np.cos(u), 22 + 15 * (i % 5), 34), 9 + 3 * (i % 3), a)
    n = D @ rot('z', p['nod']); v = lambda x, y, z=0.: k(-4, 86) + n @ np.array([x, y, z], float); e = p['eyes']; H_ = []
    for s in (-1, 1):
        o = v(16 * s, 0, 34 - (2 if s > 0 else 0))
        if e in ('shut', 'glad'): t = 4 if e == 'glad' else -4; c.tube([o + n @ np.array([-9, 0, 2]), o + n @ np.array([0, t, 4]), o + n @ np.array([9, 0, 2])], [1.4, 2, 1.4], 'whitew')
        else: c.blob(o, (11, 12.6 if e != 'fierce' else 9.6, 5), 'whitew', R=n); c.blob(o + n @ np.array([-3.4, -2, 4]), (5, 6, 2.2), 'inkn', R=n); c.blob(o + n @ np.array([-1.8, .8, 6]), 1.7, 'whitew')
        if e in ('open', 'fierce'): t = -5 if e == 'open' else 5; c.tube([o + n @ np.array([-10 * s, 13 - .3 * t, 2]), o + n @ np.array([10 * s, 13 + .8 * t, 0])], [2.4, 2], b)       # worried most of the time
    m = p['mouth']; c.tube([v(-5, -21 - .6, 36), v(0, -20, 37), v(5, -21.6, 36)], [1.4], 'whitew') if m < .2 else c.blob(v(0, -22, 36), (4 + 3 * m, 1.4 + 5 * m, 2), 'inkn', R=n)
    t = n @ rot('z', -7); w = lambda x, y, z=0.: v(6, 33) + t @ np.array([x, y, z], float); c.hull(w(0, 2), drum(4, 21, 30), 'goldn', R=t); [c.tube([w(19.6 * np.cos(u), 4, 19.6 * np.sin(u)), w(22 * np.cos(u), 17, 22 * np.sin(u))], [3.6, 1], 'goldn') for u in np.linspace(.25, 6.533, 9)[:-1]]; [c.blob(w(20.6 * np.cos(u), 2, 20.6 * np.sin(u)), 2.4, 'tealw') for u in np.linspace(.6, 2.6, 4)]
    for s, z in ((-1, p['la']), (1, p['ra'])):
        x, y = z; r = p['cover']; q0 = g(x, y, 40); q1 = v(16 * s, -1, 46); o = q0 * (1 - r) + q1 * r; ends(c, k(56 * s, 50, 8), o, b, (8, 7.4, 7), b, 10.4); [c.tube([o, o + T @ np.array([5 * i * (1 - .4 * r), 11.4 - abs(i) * 1.6, 3])], [4, 3], b, new=False) for i in (-1.2, 0, 1.2)]; H_.append(o)
    if p['sleep'] >= 0: sleepy(c, k(50, 116, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], v(0, 0, 36))


def frames():
    """day_: in the light, his hands over his eyes. sorry: he looks at his fingerprint. smiles: under the kettle."""
    s = lambda t: np.sin(6.283 * t); P = lambda **k: REST | k; F = acts(REST, dict(la=(-54, 74), lean=-5, eyes='fierce', pos=(8, 0, 0)), dict(la=(-104, 50), lean=9, eyes='fierce', pos=(-14, 0, 0), mouth=.5), dict(la=(-66, 116), ra=(64, 114), eyes='wide', mouth=.8), dict(la=(-100, 26), ra=(34, 80), lean=11, eyes='shut', mouth=1., pos=(-14, 0, 0), puff=1.), dict(lean=-7, eyes='shut', mouth=.4), (dict(la=(-28, 48), ra=(20, 48), eyes='shut'), dict(la=(-18, 52), ra=(12, 52), eyes='glad')), dict(lean=-3, squash=.78, eyes='shut', la=(-72, 12), ra=(68, 12)), lambda t: dict(sway=t))
    F |= {f'day_{a}': [q | dict(light=True, cover=1. if a in ('idle', 'hurt') else .55 if a == 'wind' else 0., eyes='shut') for q in F[a]] for a in ('idle', 'wind', 'slash', 'raise', 'final', 'hurt')}
    F['peeks'] = [P(light=True, cover=c_, eyes='open') for c_ in (1., .72, .5)]; F['talk'] = [P(mouth=.6, la=(-66, 56)), P()]; F['sorry'] = [P(la=(-60, 76), nod=7), P(la=(-60, 76), nod=7, eyes='shut')]; F['smiles'] = [P(eyes='glad', la=(-40, 44), ra=(34, 44), sway=i / 4) for i in range(4)]; return F
