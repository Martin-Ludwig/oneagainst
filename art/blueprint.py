"""The Blueprint: a huge blue plan that folds itself. fold: 0 when it lies open, 1 when nobody may look at it."""
from yard import *

W, H, OX, OY = SIZE = (236, 172, 120, 14)
MATS = YARD
REST = BASE | dict(lean=0, fold=0., la=(-58, 34), lb=(58, 34), curl=0., wave=0., hand=0.)
WIDE, TALL, N = 26., 92., 4


def draw(p):
    k = float(np.clip(p['fold'], 0, 1)); f, c, T, g = stand(p, SIZE, 1., tip=0); q = p['squash']; a = np.radians(80 * k); tall = TALL * (1 - .40 * k) * q; w = WIDE * np.cos(a); d = WIDE * np.sin(a); X0 = -w * N / 2; y0 = 12
    def at(u, v, z=0.):
        """A place on the sheet: u from 0 to 4, v from 0 to 1. The panels go back and forth like a fan."""
        i = min(int(u), N - 1); t = u - i; zz = d * (t if i % 2 == 0 else 1 - t) - d / 2; bend = 3.2 * p['wave'] * np.sin(6.283 * (p['phase'] + u / 4)) * v; e = p['curl'] * max(0, v - .72) * 40; return g(X0 + w * u, y0 + tall * v - e * .4, zz + bend + z + e)
    for i in range(N):
        n = 6
        for j in range(n): v0, v1 = j / n, (j + 1) / n; u1 = i + .9999; c.poly([at(i, v0), at(u1, v0), at(u1, v1), at(i, v1)], ('plan', 'plan2')[i % 2], normal=T[:, 2], new=j == 0)
    L = lambda P, t=PALE, s=.5: [c.mark(at(*(np.array(A) + (np.array(B) - A) * m)), t, 3) for A, B in zip(P, P[1:]) for m in np.linspace(0, 1, max(2, int(np.hypot((B[0] - A[0]) * WIDE, (B[1] - A[1]) * TALL) / s)))]
    circ = lambda x, y, r, a0=0, a1=6.283: [(x + r / WIDE * np.cos(t), y + r / TALL * np.sin(t)) for t in np.linspace(a0, a1, 25)]
    if k < .7:
        L([(.12, .04), (3.86, .04), (3.86, .96), (.12, .96), (.12, .04)]); faint = hexc('8cb8f0')
        for v in (.35, .5, .65, .8): L([(.2, v), (3.8, v)], hexc('4c88d8'), .8)
        [L([(u, .1), (u, .94)], hexc('4c88d8'), .8) for u in (.5, 1.5, 2.5, 3.5)]
        L([(.40, .36), (.62, .24), (1.0, .19), (2.9, .19), (3.35, .26), (3.6, .36), (3.35, .43), (2.9, .47), (1.0, .47), (.62, .43), (.40, .36)]); L([(.40, .36), (.18, .46), (.18, .27), (.40, .36)]); L([(2.35, .47), (2.35, .54), (2.62, .54), (2.62, .47)]); L([(3.0, .46), (3.25, .36), (3.6, .36)]); [L(circ(u, .37, 2.8)) for u in (.85, 2.85)]                    # a ship: a tail, a chimney, a nose of glass
        L([(1.2, .33), (2.4, .33)], s=.35); L([(1.2, .345), (2.4, .345)], s=.35); [L([(u, .33), (u, .22)]) for u in (1.35, 2.25)]; [L(circ(u, .37, 1.6, 0, 3.15)) for u in (1.5, 1.8, 2.1)]                                                                           # and in the middle of it a table with three bowls
        L([(.45, .12), (3.55, .12)]); [L([(u, .145), (u + e, .12), (u, .095)]) for u, e in ((.55, -.1), (3.45, .1))]; [L([(3.0, .10 - .0 + .0 * i), (3.0, .10)]) for i in (0,)]
    if k < .3: E1, E2, E3 = at(3.45, 1.), at(3.99, .84), at(3.5, .85, 3); c.poly([E1 + T @ np.array([0, .6, .6]), at(3.999, 1.) + T @ np.array([1, 1, .6]), E2 + T @ np.array([1, 0, .6])], 'plan2', normal=T[:, 2]); c.poly([E1 + T @ np.array([0, 1, 2]), E2 + T @ np.array([1, 0, 2]), E3], 'creamp', normal=T[:, 2])                                              # one corner never lies flat
    m = 2.; F = lambda x, y: at(m + x / WIDE / max(np.cos(a), .28), .70 + .10 * k + y / tall, 1.2)
    blk = lambda x, y, t: c.mark(F(x, y), t, 9)                               # its eyes are two figures in the plan, a circle each with a cross in it
    for s in (-1, 1):
        x0 = 10. * s * (1 - .28 * k)
        if p['eyes'] in ('shut', 'glad'): [blk(x0 + x, (.10 * x * x - 1.6) * (1 if p['eyes'] == 'shut' else -1) + e, PALE) for x in np.arange(-5.4, 5.5, .4) for e in (0, .8)]
        else:
            [blk(x0 + x, y, PALE) for x in np.arange(-6.4, 6.5, .4) for y in np.arange(-6.4, 6.5, .4) if x * x + y * y <= 40]; [blk(x0 - 1.4 + x, y - .4, hexc('142c6c')) for x in np.arange(-3, 3.1, .4) for y in np.arange(-3.4, 3.5, .4) if x * x + y * y <= (9.6 if p['eyes'] != 'wide' else 4)]
            if p['eyes'] == 'fierce': [blk(x0 + x, 7.4 + x * s * .5 + e, PALE) for x in np.arange(-6, 6.1, .4) for e in (0, .8, 1.6)]
    [blk(x, -10 + e, PALE) for x in np.arange(-5, 5.1, .4) for e in ((0, .8) if p['mouth'] < .3 else np.arange(-2.4, 2.5, .6))]
    for s, u in ((-1, .5 + .8 * k), (1, 3.5 - .8 * k)):                       # it stands on two corners that it has folded down
        e = g(X0 + w * u, 0, 6); a_ = at(min(max(u, 0.), 3.99), .02); c.poly([a_ + T @ np.array([-6, 0, 0]), a_ + T @ np.array([6, 0, 0]), e + T @ np.array([3, 1, 0]), e + T @ np.array([-5, 1, 0])], 'plan2', normal=T[:, 2]); c.poly([e + T @ np.array([-7, 1, 3]), e + T @ np.array([4, 1, 1]), e + T @ np.array([3, 4, 0]), e + T @ np.array([-5, 4, 1])], 'plan', normal=T[:, 2])
    E = []
    for s, e in ((-1, p['la']), (1, p['lb'])):                                # arms: strips of paper, folded like a fan
        ex = np.array(e, float) * ((1 - .52 * k), (1 - .22 * k)); a_ = at(.06 if s < 0 else 3.94, .52); b_ = g(*ex, 14); n = 5; prev = None; up = T[:, 1]
        for i in range(n): t0, t1 = i / n, (i + 1) / n; z = lambda j: T @ np.array([0, 2.4 * (j % 2), 5 * (j % 2)]); A0, A1 = lerp(a_, b_, t0) + z(i), lerp(a_, b_, t1) + z(i + 1); c.poly([A0 - up * 3.6, A1 - up * 3.6, A1 + up * 3.6, A0 + up * 3.6], ('plan', 'plan2')[i % 2], normal=T[:, 2])
        c.poly([b_ + T @ np.array(v) for v in ((0, -6, 1), (s * 9, -3, 1), (s * 11, 1, 1), (s * 7, 6, 1), (0, 6, 1))], 'plan', normal=T[:, 2]); E.append(b_)
    if p['sleep'] >= 0: sleepy(c, at(3.4, .96, 6), p['sleep'])
    return f.finish(MATS, E[0], E[0], E[1])


def frames():
    s = lambda t: np.sin(6.283 * t); F = acts(REST | dict(wave=.35), dict(pos=(-6, 0, 0), lean=-6, la=(-48, 62), lb=(56, 40), eyes='fierce', wave=1.), dict(pos=(12, 0, 0), lean=9, la=(-86, 40), lb=(52, 30), eyes='fierce', mouth=1.), dict(pos=(-8, 0, 0), fold=.62, la=(-50, 54), lb=(50, 54), eyes='fierce'), dict(pos=(16, 0, 0), lean=14, curl=1., la=(-84, 50), lb=(50, 62), eyes='fierce', mouth=1.),
        dict(pos=(-6, 1, 0), lean=-10, la=(-56, 60), lb=(58, 60), eyes='shut', mouth=1., wave=2.), (dict(la=(-40, 24), lb=(40, 24), eyes='glad'), dict(la=(-34, 24), lb=(34, 24), eyes='glad')), dict(squash=.62, lean=-3, curl=.8, la=(-62, 6), lb=(62, 6), eyes='shut'), lambda t: dict(la=(-58, 34 + 1.6 * s(t))))
    F['folded'] = [REST | dict(fold=1., phase=i / 6, squash=1 + .015 * s(i / 6)) for i in range(6)]; F['unfold'] = [REST | dict(fold=v, eyes='wide') for v in (.92, .72, .45, .2)]; return F
