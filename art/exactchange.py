"""The Exact Change: two towers of coins that speak in turns. They are never more than a coin apart.

a and b say what the left and the right one are doing: talk (mouth), tilt (how far it has been pushed over), fall (0 to 1: its coins slide apart)."""
from nest import *

W, H, OX, OY = SIZE = (232, 168, 116, 12)
MATS = NEST | {'copperc': (R('54281c', '94502c', 'd08850', 'f4bc88', 'ffe8cc'), .9, .03), 'feltx': (R('1c2c54', '34508c', '6484bc', 'a4c0e0'), .1, .04), 'feltp': (R('3c245c', '644490', '9474bc', 'c8acdc'), .1, .04)}
REST = BASE | dict(lean=0, la=(-68, 44), ra=(72, 42), step=0., ta=0., tb=0., fa=0., fb=0., ma=0., mb=0., ha=0., hb=0.)


def tower(c, T, g, x0, p, n, metal, tilt, fall, mouth, hop, hat, eyes):
    """n coins, one on the other. Each lies a little differently, and none of them would admit it."""
    r = np.random.default_rng(n); D = T @ rot('z', -tilt); F = facing(c); mid = []
    for i in range(n):
        dx = r.uniform(-1.4, 1.4) + fall * (i - n / 2) * 2.4 + tilt * .012 * i * i; y = 5 + 6.4 * i * p['squash'] * (1 - .25 * fall); o = g(x0 + dx, y + hop, 0) if tilt == 0 else g(x0, 4 + hop, 0) + D @ np.array([dx, y - 4, 0]); mid.append(o)
        m = metal if i % 5 != 3 else 'golds'; c.hull(o, drum(3, 21, 30), m, R=D @ rot('z', r.uniform(-2, 2) + 7 * fall * np.sin(i * 2.4))); c.hull(o + D @ np.array([0, 0, 0]), drum(1.1, 21.7, 30), 'golds' if m != 'golds' else metal, R=D)
    top = mid[-1]; j = int(n * .68); q = mid[j]; h = lambda x, y: q + D @ np.array([x - 2, y, 21.4 - .022 * x * x]); c.hull(q + D @ np.array([-2, -1, 16]), slab(15, 12.6, 5, 4), 'papern', R=D); look(c, h, p | dict(eyes=eyes), 0, 1.4, 2.9, 7.4, .3); lips(c, h, p | dict(mouth=mouth), 0, -7, 3.4)
    t = lambda x, y, z=0.: top + D @ np.array([x, y, z], float)
    if hat == 'bowler': c.hull(t(0, 5), drum(1.6, 18, 26), 'feltx', R=D); c.blob(t(0, 9), (12.4, 10, 12.4), 'feltx', R=D); c.hull(t(0, 7.4), drum(1.8, 12.9, 24), 'goldn', R=D)
    else: c.hull(t(0, 5), drum(1.6, 16, 26), 'feltp', R=D); c.hull(t(0, 14), drum(8, 11, 24, 12.4), 'feltp', R=D); c.hull(t(0, 8), drum(1.8, 11.6, 24), 'goldn', R=D)
    return mid


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-6); e = p['eyes']; ea = 'shut' if p['fa'] or p['ta'] > 12 else e; eb = 'shut' if p['fb'] or p['tb'] > 12 else e
    B = tower(c, T, g, 33, p, 14, 'copperc', p['tb'], p['fb'], p['mb'], p['hb'], 'top', eb); A = tower(c, T, g, -27, p, 13, 'goldn', p['ta'], p['fa'], p['ma'], p['ha'], 'bowler', ea); H_ = []
    for s, a, m in ((-1, p['la'], A), (1, p['ra'], B)): b = g(*a, 16); ends(c, m[6] + T @ np.array([20 * s, 0, 5]), b, 'feltx' if s < 0 else 'feltp', (3.6, 3, 2.8), 'papern', 5.4); H_.append(b)
    if p['sleep'] >= 0: sleepy(c, g(64, 108, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], A[8])


def frames():
    """idle: both. left and right: who speaks. slash_right and so on: the other one strikes. knocked_left, knocked_right, knocked: pushed over, the bar stands still."""
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(ta=-7, la=(-54, 72), eyes='fierce'), dict(ta=11, la=(-92, 48), pos=(-8, 0, 0), eyes='fierce', ma=.5), dict(la=(-60, 104), ra=(66, 108), eyes='fierce', ma=.7, mb=.7, ha=5., hb=5.), dict(la=(-88, 24), ra=(52, 70), ta=14, tb=12, pos=(-14, 0, 0), eyes='shut', ma=1., mb=1.), dict(ta=-9, tb=-10, eyes='shut'), (dict(la=(-12, 46), ra=(14, 48), eyes='shut'), dict(la=(-6, 50), ra=(6, 52), eyes='glad')), dict(fa=.7, fb=.8, squash=.8, eyes='shut', la=(-66, 12), ra=(74, 10)), lambda t: dict(ha=1.6 * max(0, s(t)), hb=1.6 * max(0, -s(t))))
    P = lambda **k: REST | k; F['left'] = [P(ma=.8, la=(-70, 58)), P(la=(-68, 50))]; F['right'] = [P(mb=.8, ra=(74, 58)), P(ra=(72, 50))]
    F['wind_right'] = [P(tb=-4 * i, ra=(72 - 3 * i, 50 + 9 * i), eyes='fierce') for i in (1, 2)]; F['slash_right'] = [P(tb=13, ra=(20, 62), hb=3., eyes='fierce', mb=.5)] * 2 + [P(tb=5, ra=(48, 52))]
    K = dict(ta=-15, fa=.6, la=(-62, 86)); L = dict(tb=-15, fb=.6, ra=(80, 88)); F['knocked_left'] = [P(**K), P(**K, ma=.4)]; F['knocked_right'] = [P(**L), P(**L, mb=.4)]; F['knocked'] = [P(**K, **L), P(**K, **L, ma=.4, mb=.4)]; return F
