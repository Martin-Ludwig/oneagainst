"""The Bucket Chain: eight grey coats who move as one. The hit that one of them gets is passed along the row.

dot: which of them has it now, -1 for none. fall: how many have gone over, like dominoes. The third one has half a fish in the coat.
bucket: which of them holds it, water: whether it is full."""
from smallstuff import *

W, H, OX, OY = SIZE = (300, 160, 176, 12)
MATS = STOVE | {'fleshw': (R('a06048', 'd89870', 'f8cca0', 'ffe8cc'), .1, .02), 'coat': (R('3c4058', '64687c', '9498a8', 'c8ccd8'), .05, .05), 'coau': (R('34384c', '585c70', '848898', 'b8bcc8'), .05, .05), 'hatg': (R('24283c', '44485c', '6c7084', '9ca0b0'), .1, .04), 'coll': (R('9c98a4', 'd4d0d8', 'f8f4f8'), .1, .02), 'fish': (R('2c6484', '5ca4bc', 'a8dce0', 'f0ffff'), .5, .03), 'dott': (R('d86c1c', 'fcb048', 'fff0a0', 'ffffff'), .6, .0), 'buck': (R('3c4868', '6c7c9c', 'a8b8d0', 'e4ecf8'), .8, .03), 'watr': (R('1c5c94', '3c94c8', '78cce8', 'd8f8fc'), .5, .0)}
REST = BASE | dict(lean=0, arm=0., step=0., hop=0., dot=-1, fall=0, bucket=0, water=1., wave=0., fish=1., hats=1.)


def draw(p):
    f, c, T, g = stand(p | dict(lean=0, twist=0), SIZE, .84, tip=-10); q = p['squash']; H_ = []
    X = [-84 + 24 * i for i in range(8)]; face = None
    for i in range(7, -1, -1):
        gone = i < round(p['fall']); ph = np.sin(6.283 * p['phase'] - .5 * i); D = T @ rot('z', p['lean'] + (0 if not gone else -62 + 5 * i)); z = 8 * (i % 2) - 4; o = g(X[i] + (10 if gone else 0), p['hop'] + p['wave'] * 5 * max(ph, 0), z)
        k = lambda x, y, zz=0.: o + D @ np.array([x, y * q, zz], float); m = 'coat' if i % 2 else 'coau'
        for s in (-1, 1): b = k(6 * s - 5 * p['step'] * (1 if s < 0 else -1), 3); c.tube([k(5 * s, 16), b], [3.6], 'inkn'); c.blob(b + D @ np.array([-3, -.4, 2]), (6.6, 3.2, 4), 'inkn')
        c.tube([k(0, 14), k(0, 34), k(0, 54)], [13.5, 12.4, 10], m); c.tube([k(-10, 20, 9), k(-9, 50, 9)], [1], 'inkn', new=False); [c.blob(k(-12.5, y, 5), 1.5, 'tinm') for y in (28, 38, 48)]
        c.hull(k(0, 57), drum(2.6, 9.4, 16), 'coll', R=D); n = D @ rot('z', p['nod']); v = lambda x, y, zz=0.: k(0, 70) + n @ np.array([x, y, zz], float); c.blob(v(0, 0), (10, 11, 10), 'fleshw', R=n)
        h = lambda x, y: v(-3 + x, y, 9.6 - .05 * x * x); e = p['eyes'] if not gone else 'shut'; look(c, h, p | dict(eyes=e), -1, 0, 2.2, 4.4, .2); lips(c, h, p, -1, -5.4, 2)
        if p['hats']: c.hull(v(0, 8), drum(1, 14, 22), 'hatg', R=n); c.hull(v(0, 12), drum(4, 9, 22, 10), 'hatg', R=n); c.hull(v(0, 9.6), drum(1.2, 10.4, 22), 'inkn', R=n)
        if i == 2 and p['fish']:                                   # the half fish: only the tail looks out
            c.tube([k(4, 40, 13), k(7, 50, 15), k(8, 57, 16)], [4.6, 3.8, 2.2], 'fish'); [c.tube([k(8, 57, 16), k(8 + 7 * s, 66, 16)], [1.8, 3.4], 'fish') for s in (-1, 1)]
        a = p['arm'] + .25 * p['wave'] * ph
        for s in (-1, 1): b = k(-15 + 4 * a * s * 0 - 4 * a, 34 + 34 * a, 9 * s + 2); c.tube([k(-2, 50, 11 * s), k(-8, 38 + 18 * a, 13 * s), b], [5, 4.6, 4], m); c.blob(b, 3.6, 'coll'); i == 0 and H_.append(b)
        if i == round(p['bucket']):
            b = k(-20 - 4 * a, 22 + 38 * a, 13); c.hull(b, drum(9, 7.4, 26, 10.6), 'buck', R=D); c.hull(b + D @ np.array([0, 8, 0]), drum(1.2, 11, 26), 'buck', R=D); p['water'] and c.hull(b + D @ np.array([0, 9, 0]), drum(.8, 9.6, 24), 'watr', R=D); c.tube([b + D @ np.array([10 * np.cos(t), 9 + 9 * np.sin(t), 0]) for t in np.linspace(0, 3.1416, 9)], [1], 'tinm')
        if i == round(p['dot']): c.blob(k(-4, 40, 17), 6.4, 'dott'); c.blob(k(-5, 42, 22), 2, 'whitew')
        if i == 0: face = h(0, 0)
    if p['sleep'] >= 0: sleepy(c, g(-76, 100, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[-1], face)


def frames():
    """pass0 to pass7: the dot goes along the row. still: they all stand. empty_: the same with an empty bucket. domino: over they go. fishes: he drops it."""
    s = lambda t: np.sin(6.283 * t); P = lambda **k: REST | k; F = acts(REST, dict(lean=-9, arm=.5, eyes='fierce', pos=(8, 0, 0)), dict(lean=13, arm=.7, eyes='fierce', pos=(-14, 0, 0), step=1., mouth=.4), dict(arm=1.25, hop=4., eyes='wide', mouth=.7), dict(lean=20, arm=1., hop=4., eyes='shut', mouth=1., pos=(-14, 0, 0), step=1., water=0.), dict(lean=-10, eyes='shut', dot=0), (dict(arm=.5, eyes='shut', bucket=-1), dict(arm=.62, eyes='glad', bucket=-1)), dict(fall=8, eyes='shut', bucket=-1, fish=0.), lambda t: dict(wave=1.)); F['idle'] = [P(wave=1., bucket=i, phase=i / 8) for i in range(8)]
    F |= {f'pass{i}': [P(dot=i, eyes='wide', bucket=-1)] for i in range(8)}; F['still'] = [P(eyes='shut', bucket=-1), P(eyes='open', bucket=-1)]; F['domino'] = [P(fall=n, eyes='wide', bucket=-1, mouth=.4) for n in (1, 3, 5, 8)]; F |= {f'empty_{a}': [q | dict(water=0.) for q in F[a]] for a in ('idle', 'wind', 'raise', 'final')}; F['talk'] = [P(mouth=.6, bucket=-1), P(bucket=-1)]; F['bare'] = [P(hats=0., bucket=-1, eyes='glad')]; return F
