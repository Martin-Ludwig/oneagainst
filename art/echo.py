"""The Echo: a mouth of dust rings with two ears of crystal. It has repeated others all its life and would like to be first for once.

There is no body of a person in it on purpose: nothing of it may look like the hero. ears, 0 to 1: folded or up and spread, open: how far the mouth
stands open. The sign of a skill that it has heard lies in its mouth until the answer: draw returns the place as sign, with two of them they stand side by side."""
from cavern import *

MATS = CAVE
SIZE = W, H, OX, OY = 250, 200, 134, 14
REST = BASE | dict(lean=0, open=.42, wide=1., ears=0., rest=1., scatter=0., hold=0., ring=-1., tail=1., low=0., shout=0.)
MID = 54
R0 = 27.


def oval(y, z, n=24):
    """Planes around an ellipse that stands across the x axis."""
    return [((0, np.sin(a) / y / q, np.cos(a) / z / q), 1 / q) for a in np.linspace(0, 6.283, n, endpoint=False) for q in [np.hypot(np.sin(a) / y, np.cos(a) / z)]]


def draw(p):
    f = Figure(p, SIZE, 1.24, yaw=34, pitch=7); c, at = f.c, f.at; t = p['phase'] * 6.283; rng = np.random.default_rng(4)
    F = f.T @ rot('y', -30 + p['turn']) @ rot('z', -p['nod']); o = at((4, MID - 34 * p['low'], 0)); h = lambda *v: o + F @ np.array(v, float); op = p['open']; ry, rz = R0 * (.16 + .92 * op), R0 * p['wide'] * (1.04 - .12 * op)
    # behind the mouth the rings get smaller and sink to the ground, like a call that fades
    n = 7; way = bezier([(0, 0, 0), (-26, 4, 0), (-46, -8, -4), (-44, -36, 2), (-26, -50 + 34 * p['low'], 4)], n + 2)
    for i in range(n, 0, -1):
        k = i / (n + 1); q = way[i]; d = way[min(i + 1, n + 1)] - way[i - 1]; d = d / np.linalg.norm(d); u = np.array([-d[1], d[0], 0]); r = (1 - k) ** .8; y, z = lerp(ry, 15, min(1, 2.2 * k)) * r + 2.4, lerp(rz, 15, min(1, 2.2 * k)) * r + 2.4; sh = 1.4 * np.sin(t - i * .9) + p['scatter'] * 9 * np.sin(i * 2.4)
        dust(c, lambda a: h(*(q + u * (y * np.sin(a) + sh) + np.array([0, 0, 1.]) * z * np.cos(a))), 1.9 - .8 * k, 'dust' if i < 4 else 'dusk', i, 6 * p['scatter'], t)
        if 1 < i < n: c.blob(h(*(q + u * sh)), (min(y * .86, 9), y * .92, z * .92), 'veil', R=F @ rot('z', np.degrees(np.arctan2(d[1], d[0])) + 180))
    # the mouth: an outer lip, an inner lip, and a throat where it is dark
    back = 0 - 3 * p['shout']; c.new(); c.hull(h(back, 0, 0), [((1, 0, 0), .6), ((-1, 0, 0), 5)] + oval(ry, rz), 'throat', R=F)
    if op > .2: c.hull(h(back + 1, 0, 0), [((1, 0, 0), .5), ((-1, 0, 0), 2)] + oval(ry * .62, rz * .62), 'deepest', R=F)
    dust(c, lambda a: h(-2, (ry - 3.6 * min(op * 2, 1)) * np.sin(a), (rz - 3.6) * np.cos(a)), 1.7, 'dust', 30, 5 * p['scatter'], t); wave = lambda a: 1 + .03 * np.sin(3 * a + t)
    dust(c, lambda a: h(2 + 4 * p['shout'], ry * wave(a) * np.sin(a), rz * wave(a) * np.cos(a)), 3.1, 'lip', 31, 7 * p['scatter'], t, grains=26)
    if op > .3 and p['scatter'] == 0: [crystal(c, h(1, (ry - 1.5) * (1 - .5 * (z / rz) ** 2), z), F @ rot('x', 180 + 6 * z / 5), 9 + 2 * (z > 0), 2.6, 'crystal') for z in (-5.4, 1.4)]        # two teeth, like a child
    if p['shout'] > 0: [dust(c, lambda a, k=k: h(10 + 15 * k, (ry + 5 * k) * np.sin(a), (rz + 5 * k) * np.cos(a)), 1.7 - .35 * k, 'ringing', 40 + k, 0, t) for k in range(1, 1 + int(3 * p['shout'] + .5))]
    # two ears: a fan of five crystals each, folded flat backwards, or up and spread like the ears of a bat
    e = p['ears']
    for s in (-1, 1):
        root = h(-5, ry * .74 + 3, rz * .62 * s); c.hull(root, crag(5 + s, 6, 5, 6, 16, .14), 'rock', R=F)
        for j, (deg, long) in enumerate(((-34, .64), (-17, .86), (0, 1.), (17, .84), (34, .6))):
            K = F @ rot('x', s * lerp(52, 17, e)) @ rot('z', lerp(76, 4, e)) @ rot('x', deg * lerp(.34, 1.12, e)); L = lerp(23, 40, e) * long; w = lerp(3.4, 4.3, e)
            crystal(c, root + K @ np.array([0, 2, 0]), K, L, w, ('crystal', 'crystal2')[j % 2] if e < .5 else ('lit', 'lit2')[j % 2])
    if p['ring'] >= 0:                                                                           # what comes to its ears
        k = p['ring']; [dust(c, lambda a, g=g: h(74 - 40 * k + 9 * g, 8 + (20 - 5 * g) * np.sin(a), (20 - 5 * g) * np.cos(a)), 1.2, 'ringing', 50 + g, 0, t) for g in range(2)]
    for i in range(int(16 + 30 * p['scatter'])):                                                  # loose grains around it
        a, b = rng.uniform(0, 6.283), rng.uniform(.7, 1.5 + p['scatter']); c.blob(at((-14 + 46 * b * np.cos(a) - 8, max(3, MID - 34 * p['low'] + 40 * b * np.sin(a) + 2 * np.sin(t + i)), rng.uniform(-14, 14))), rng.uniform(.6, 1.3), 'dust')
    if p['sleep'] >= 0: sleepy(c, h(6, 26, 10), p['sleep'])
    img, twin, spots = f.finish(MATS, h(6, 0, 0), h(12, 0, 0), h(0, 0, 0), ember=GLOW); return img, twin, spots | dict(sign=(lambda q: [q[0] - OX, q[1] - (H - OY)])(c.project(h(4, -.12 * ry, 0))))


def frames():
    P = lambda **kw: pose(REST, **kw); idle = [P(phase=i / 6, open=.40 + .05 * np.sin(i * 1.047), pos=(0, 1.6 * np.sin(i * 1.047), 0), ears=.04 + .04 * np.cos(i * 1.047)) for i in range(6)]; first = idle[0]; go, back = sheet(first, mix)
    up = P(open=.02, wide=.62, ears=1., nod=-4, pos=(3, 1, 0)); loud = P(open=1.12, wide=1.08, shout=1., ears=.12, pos=(8, 0, 0), nod=4); wide = P(open=1., ears=.1)
    F = dict(idle=idle, rise=[mix(first, up, .4), mix(first, up, .8)], listen=[up | dict(phase=i / 6, ring=i / 5, pos=(3, 1 + np.sin(i), 0)) for i in range(6)], hold=[wide | dict(phase=i / 6, open=.98 + .04 * np.sin(i * 1.047), hold=1.) for i in range(6)])
    F['two'] = [f_ | dict(hold=2., wide=1.34, open=.94) for f_ in F['hold']]
    a = P(open=.08, wide=.8, pos=(-10, 2, 0), nod=-10, ears=.3); F['wind'] = go(a); F['slash'] = [loud | dict(pos=(12, 0, 0)), loud | dict(pos=(14, -1, 0), shout=.7)] + back(loud, shout=0)
    F['gather'] = go(P(open=.05, wide=.7, ears=.5, nod=-14, pos=(-6, 3, 0))); F['cast'] = [loud, loud | dict(phase=.4)] + back(loud, shout=0)
    hurt = P(open=.7, scatter=.7, pos=(-10, 2, 0), nod=-14, ears=.2); F['hurt'] = [hurt, mix(hurt, first, .5)]
    d = P(open=.10, wide=.9, low=.86, ears=-.1, nod=2); F['down'] = [mix(first, d, .4) | dict(scatter=.3), mix(first, d, .8), d | dict(sleep=.1), d | dict(sleep=.5)]; return F
