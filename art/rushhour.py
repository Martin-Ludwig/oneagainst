"""Rush Hour: hundreds of minutes that all want to go home, and all of them want to go first. A heap of cases, umbrellas, cake, snow and confetti, larger than both heroes together, with two large eyes.

It does not take turns: spin rolls the heap, burst lets it fly apart, calm is how it stands when nobody pushes."""
from smallstuff import *

W, H, OX, OY = SIZE = (330, 270, 176, 12)
MATS = STOVE | {'cas1': (R('5c3420', '94582c', 'd08c48', 'f4c484'), .2, .05), 'cas2': (R('1c4c5c', '2c8088', '5cbcb4', 'b0ecdc'), .2, .05), 'cas3': (R('4c3468', '7c589c', 'b08ccc', 'e0c8f0'), .2, .05), 'strp': (R('8c5c14', 'd8a034', 'fce080'), .6, .0), 'umb1': (R('14487c', '2c7cb8', '6cb8e4', 'c4ecfc'), .2, .03), 'umb2': (R('8c6414', 'd4a42c', 'fcdc64', 'fff8bc'), .2, .03), 'snoe': (R('8c9cc8', 'd0dcf0', 'ffffff'), .1, .05), 'cakc': (R('8c5030', 'cc8850', 'f4c08c'), .1, .05), 'cakf': (R('d0a8a0', 'fce4d8', 'fffaf4'), .1, .0), 'heap': (R('54549c', '8484cc', 'b8bcf0', 'e8ecff'), .1, .03), 'heaq': (R('5c4c94', '9478c4', 'ccb0ec', 'f4e8ff'), .1, .03), 'rain': (R('2c6ca4', '64b0dc', 'c0ecfc'), .6, .0), 'glow_': (R('f8942c', 'fcc854', 'fff0a0', 'ffffff'), .1, .0)}
REST = BASE | dict(lean=0, la=(-74, 60), ra=(66, 66), step=0., hop=0., spin=0., burst=0., conf=0., bars=0, lost=0, small=0)
# kind, where on the heap (angle from the right, how far out), size, material
HEAP = [('case', 200, .84, 1.1, 'cas1'), ('case', 338, .84, 1.15, 'cas2'), ('umb', 128, .96, 1.1, 'umb1'), ('umb', 42, 1., 1., 'umb2'), ('cake', 84, .98, 1.1, ''), ('snow', 160, .98, 1.2, ''), ('snow', 14, .98, 1., ''), ('case', 262, .9, 1., 'cas3'), ('cup', 232, .96, 1.1, ''), ('clock', 300, .92, 1.1, ''), ('snow', 104, 1.04, .8, ''), ('case', 62, .80, .9, 'cas1'), ('case', 146, .76, .9, 'cas3')]
GONE = {1: (3, 5, 6, 10), 2: (4, 8, 11), 3: (0, 1, 9)}                             # what is fetched first (the rain and the snow), then the breakfast, then the landing


def draw(p):
    f, c, T, g = stand(p, SIZE, .88 * (.36 if p['small'] else 1 - .10 * round(p['lost'])), tip=-6); D = T @ rot('z', p['lean']); q = p['squash']; o = g(0, p['hop'] + 76 * q); k = lambda x, y, z=0.: o + D @ np.array([x, y * q, z], float)
    for s in (-1, 1): b = g(26 * s + 10 * p['step'] * s, 4 + p['hop'] * .7, 8); c.tube([k(22 * s, -52), b], [4.6], 'inkn'); c.blob(b + T @ np.array([-5, 0, 1]), (12, 5.6, 7.6), 'walnut' if s < 0 else 'tealw')
    c.blob(k(0, 0), (52, 50, 38), 'heap', R=D); [c.blob(k(46 * np.cos(e), 44 * np.sin(e), 10 + 8 * np.sin(5 * e)), (21 + 4 * np.sin(3 * e), 20, 17), 'heap' if i % 2 else 'heaq', new=False) for i, e in enumerate(np.linspace(0, 6.283, 12)[:-1])]    # one large cloud of days
    gone = {j for n in range(1, round(p['lost']) + 1) for j in GONE[n]}
    for i, (kind, a, r, z, m) in enumerate(HEAP):
        if i in gone or p['small'] and i != 2: continue
        t = np.radians(a + p['spin']); d = r * (1 + .36 * p['burst'] * (1 + .3 * (i % 3))); u = k(62 * d * np.cos(t), 60 * d * np.sin(t), 16 + 6 * (i % 3)); u[1] = max(u[1], 15 * z); A = D @ rot('z', a + p['spin'] - 90 + 11 * ((i * 7) % 5 - 2)); v = lambda x, y, e=0.: u + A @ (np.array([x, y, e], float) * z)
        if kind == 'case': c.hull(u, slab(17 * z, 11.4 * z, 8 * z, 2), m, R=A); [c.hull(v(x, 0, 1), slab(1.8 * z, 11.8 * z, 8 * z, .4), 'strp', R=A) for x in (-9, 9)]; c.tube([v(-5, 11), v(-4, 16), v(4, 16), v(5, 11)], [1.6], 'walnut')
        if kind == 'umb': c.tube([v(0, -14), v(0, 16)], [1.4], 'walnut'); c.hull(v(0, 13), drum(6 * z, 22 * z, 10, 3 * z), m, R=A); c.hull(v(0, 7.4), drum(1 * z, 22.4 * z, 10), 'whitew', R=A); c.blob(v(0, 21), 1.8, 'goldn')
        if kind == 'cake': c.hull(v(0, 2), drum(5 * z, 14 * z, 24), 'cakc', R=A); c.hull(v(0, 8), drum(1.8 * z, 14.6 * z, 24), 'cakf', R=A); c.hull(v(0, 13), drum(3.6 * z, 8 * z, 20), 'cakc', R=A); c.hull(v(0, 17.4), drum(1.4 * z, 8.4 * z, 20), 'cakf', R=A); c.tube([v(0, 18), v(0, 24)], [1.2], 'tealw'); c.blob(v(0, 27.4), (2.2, 3.4, 2), 'glow_')
        if kind == 'snow': [c.blob(v(*e), r_ * z, 'snoe', new=j == 0) for j, (e, r_) in enumerate((((0, 0, 3), 10), ((-10, -2, 2), 7), ((10, -1, 2), 7.4), ((3, 6, 1), 7)))]
        if kind == 'cup': c.hull(u, drum(8 * z, 9 * z, 24), 'whitew', R=A); c.tube([v(9, 4), v(15, 3), v(14, -4), v(8, -5)], [1.6], 'whitew'); c.hull(v(0, 8), drum(.6, 7.6 * z, 20), 'cakc', R=A)
        if kind == 'clock': c.blob(u, (12 * z, 12 * z, 5 * z), 'goldn'); c.hull(v(0, 0, 4), drum(1, 9 * z, 24), 'whitew', R=A @ rot('x', 90)); c.tube([v(0, 0, 6), v(0, 6, 6)], [1], 'inkn'); c.tube([v(0, 0, 6), v(4, 2, 6)], [1], 'inkn'); [c.blob(v(8 * s, 10), 3.4, 'goldn') for s in (-1, 1)]
    h = lambda x, y: k(-6 + x, 4 + y, 42 - .012 * (x - 6) ** 2 - .012 * y * y); [c.blob(h(20 * s, 6), (15.4, 17, 5), 'heaq') for s in (-1, 1)]; [c.blob(h(20 * s, 6) + D @ np.array([0, 0, 2.]), (13, 14.6, 4.6), 'whitew') for s in (-1, 1)]
    e = p['eyes']; op = 0 if e in ('shut', 'glad') else 1
    for s in (-1, 1):
        w = h(20 * s, 6) + D @ np.array([-2.4, -1, 6.4])
        if op: c.blob(w, (6.4 if e != 'wide' else 4.6, 8 if e != 'wide' else 5.8, 2), 'inkn'); c.blob(w + D @ np.array([-2, 3, 2.]), 1.9, 'whitew')
        else: c.blob(h(20 * s, 6) + D @ np.array([0, 0, 2.6]), (13.4, 15, 4.8), 'heap'); c.tube([h(20 * s + x, 6 + (2.4 if e == 'glad' else -2.4) * (1 - (x / 9) ** 2)) + D @ np.array([0, 0, 7.6]) for x in np.linspace(-9, 9, 7)], [1.9], 'inkn')
        if e == 'fierce': c.tube([h(20 * s - 14 * s, 15) + D @ np.array([0, 0, 8.]), h(20 * s + 14 * s, 25) + D @ np.array([0, 0, 7.])], [4.4, 3.2], 'walnut')
    m = p['mouth']; lips(c, lambda x, y: h(x, y) + D @ np.array([0, 0, 5.]), p | dict(mouth=min(m, 1.)), 0, -17, 7.4); H_ = []
    for s, a in ((-1, p['la']), (1, p['ra'])): b = g(a[0] * 1.12, a[1] + p['hop'], 30); ends(c, k(54 * s, -4, 10), b, 'cas3' if s < 0 else 'cas1', (6, 5.4, 5), 'whitew', 8); H_.append(b)
    if p['conf']: [c.hull(k((78 + 9 * (i % 4)) * np.cos(i * 1.1), (74 + 8 * (i % 3)) * np.sin(i * 1.1), 20), slab(2.6, 2, .8, .2), ('umb2', 'tealw', 'snoe', 'cas3')[i % 4], R=D @ rot('z', 50 * i)) for i in range(round(12 * p['conf']))]
    if p['sleep'] >= 0: sleepy(c, k(50, 74, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """up: it stands up out of the heap. shouts: me first. now0 to now2: the three blows. calm: nobody pushes any more. opens: it falls apart into minutes."""
    s = lambda t: np.sin(6.283 * t); P = lambda **k: REST | k; F = acts(REST, dict(lean=-6, spin=-14., la=(-52, 92), eyes='fierce', pos=(10, 0, 0)), dict(lean=11, spin=16., la=(-90, 56), eyes='fierce', pos=(-16, 0, 0), step=1., mouth=.7, conf=.6), dict(la=(-66, 128), ra=(62, 126), hop=6., eyes='wide', mouth=1., burst=.4), dict(lean=14, spin=30., burst=.8, hop=6., la=(-84, 40), ra=(48, 110), eyes='fierce', mouth=1., pos=(-18, 0, 0), step=1., conf=1.), dict(lean=-7, spin=-8., eyes='shut', burst=.3), (dict(la=(-34, 54), ra=(24, 54), eyes='shut'), dict(la=(-20, 58), ra=(12, 58), eyes='glad')), dict(squash=.8, eyes='shut', la=(-66, 16), ra=(64, 16), burst=.3), lambda t: dict(spin=4 * s(t), burst=.05 + .05 * s(2 * t)))
    F['up'] = [P(squash=q, eyes=e, la=(-66, 20 + 40 * (q - .6) * 2.5), ra=(64, 20 + 40 * (q - .6) * 2.5)) for q, e in ((.6, 'shut'), (.75, 'wide'), (.95, 'wide'), (1.05, 'fierce'), (1., 'fierce'))]; F['shouts'] = [P(mouth=1., eyes='wide', la=(-70, 104), conf=.7, burst=.2), P(mouth=.4, eyes='fierce', la=(-72, 92))]
    F['now0'] = [F['wind'][-1], F['slash'][-1]]; F['now1'] = [P(lean=-8, ra=(48, 118), eyes='fierce'), P(lean=13, la=(-60, 40), ra=(-70, 74), eyes='fierce', mouth=.8, pos=(-14, 0, 0), conf=.6)]; F['now2'] = [F['raise'][-1], F['final'][-1]]; F['calm'] = [P(eyes='open', la=(-60, 30), ra=(58, 30), spin=1.4 * s(t)) for t in (0., .25, .5, .75)]; F['opens'] = [P(burst=b, eyes=e, conf=1., la=(-70, 80), ra=(66, 80), mouth=.3) for b, e in ((.3, 'wide'), (.8, 'glad'), (1.6, 'glad'), (2.4, 'glad'))]
    # m1_ to m3_: as much of it has been fetched. little: what is left at the end, with an umbrella
    F |= {f'm{n}_{a}': [q | dict(lost=n) for q in F[a]] for n in (1, 2, 3) for a in ('idle', 'wind', 'slash', 'raise', 'final', 'hurt', 'down')}; F['little'] = [P(small=1, la=(-58, 40), ra=(56, 40), eyes=e, hop=h) for e, h in (('open', 0.), ('open', 1.), ('glad', 0.))]; F['bows'] = [P(small=1, eyes='shut', lean=l, la=(-50, 34), ra=(50, 34)) for l in (0, 9)]; return F
