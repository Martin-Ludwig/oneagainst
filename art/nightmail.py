"""Night Mail: a glowworm with a postman's cap on a handcar. Its own light is the lantern. That shines backwards,
so it only ever sees where it has already been.

The whole car leans, tips and jumps: tilt turns it in the picture, roll away from the viewer. pump is the angle of the lever.
rush draws the wind behind it, sparks the fire at its wheels, off lays the car beside the rails."""
from guffaw import *
from raster import mix

MATS = FAIR | {'worm': (R('2c3420', '546434', '8c9c4c', 'c4cc74', 'f0f4b4'), .25, .07), 'belly': (R('8c7c48', 'c4b470', 'ece0a0', 'fff8d0', 'ffffff'), .1, .08), 'light': (R('c8e850', 'e8fc80', 'f8ffc0', 'ffffff'), 'glow'), 'navy': (R('10183c', '1c2c5c', '304c88', '5078b4', '98bce0'), .2, .05),
    'post': (R('5c3414', 'a86c1c', 'e8ac30', 'ffd860', 'fff4b4'), .4, .05), 'plank': (R('3c2430', '6c4440', 'a4785c', 'd0a880', 'f4d8b0'), .1, .06), 'iron': (R('1c1c30', '383c54', '606880', '98a4b4', 'dce4ec'), .7, .04), 'sack': (R('6c5840', '9c8460', 'ccb488', 'ecdcb4', 'fff8e0'), .05, .07), 'spark': (R('f0a020', 'ffd840', 'fff490', 'ffffff'), 'glow'), 'wind': (R('a8b8e0', 'dce8ff', 'ffffff'), 'glow')}
SIZE = W, H, OX, OY = 250, 180, 112, 16
REST = BASE | dict(lean=0, tilt=0., roll=0., pump=0., turnw=0., rush=0., sparks=0., off=0., cap=1., letters=0., back=0., smile=1., handN=(22, 40, 7), handF=(22, 40, -7), look=0., light=1.)


def letter(c, p, a, b, k=1.):
    """An envelope in the air."""
    T = rot('z', a) @ rot('y', b); c.hull(p, slab(5.4 * k, 3.6 * k, .5), 'cream', R=T); [c.mark(np.array(p) + T @ np.array([x * k, y * k, .9]), hexc('b08c70'), 3) for t in np.linspace(0, 1, 12) for x, y in ((-5 + 5 * t, 3.2 - 3.4 * t), (5 - 5 * t, 3.2 - 3.4 * t))]


def wheel(c, m, F, a, near):
    """An iron wheel with a flange and five spokes that show how fast it turns."""
    c.hull(m, [((0, 0, s), 1.3) for s in (-1, 1)] + [((np.cos(q), np.sin(q), 0), 7.6) for q in np.arange(18) * .349], 'iron', R=F)
    if near:
        c.hull(m + F @ np.array([0, 0, 1.2]), [((0, 0, s), .5) for s in (-1, 1)] + [((np.cos(q), np.sin(q), 0), 5.6) for q in np.arange(16) * .3927], 'black', R=F)
        for k in range(5): q = a + k * 1.2566; c.tube([m + F @ np.array([0, 0, 2.2]), m + F @ np.array([5.4 * np.cos(q), 5.4 * np.sin(q), 2.2])], [.9], 'post')
        c.blob(m + F @ np.array([0, 0, 2.4]), 1.9, 'post')


def draw(p):
    f = Figure(p, SIZE, 1.18, yaw=26, pitch=9); c = f.c; K = facing(c); t = p['phase'] * 6.283; T = rot('z', -p['tilt']) @ rot('x', p['roll']); o = f.o; g = lambda x, y, z=0.: o + T @ np.array([x, y, z], float); M = lambda x, y: K[:, 0] * x + np.array([0, y, 0])
    # the car: four wheels, planks, an A of iron, and the lever that goes up and down
    for z in (-12, 12): [wheel(c, g(x, 7.6, z), T, -p['turnw'] * 6.283, z > 0) for x in (-23, 23)]
    for x in (-23, 23): c.tube([g(x, 7.6, -12), g(x, 7.6, 12)], [1.4], 'black')
    for z in (-10, -3.4, 3.4, 10): c.hull(g(0, 13.4, z), slab(35, 1.6, 3.1, .5), 'plank', R=T)
    for x in (-34, 34): c.hull(g(x, 12.8, 0), slab(1.6, 2.8, 14, .5), 'post', R=T)
    c.hull(g(0, 11.4, 13.8), slab(33, 1.1, .5), 'post', R=T)
    [c.mark(g(x, 13.8, 13.6), hexc('fff4b4'), 3) for x in range(-30, 31, 10)]
    for z in (-5, 5): c.tube([g(4, 15, z), g(10, 33, z * .4)], [1.4], 'iron'); c.tube([g(17, 15, z), g(11, 33, z * .4)], [1.4], 'iron')
    a = np.radians(p['pump']); hub = np.array([10.5, 34., 0]); u = np.array([np.cos(a), -np.sin(a), 0]); L = lambda s, z=0., k=17.: g(*(hub + u * s * k + (0, 0, z)))
    c.tube([L(-1), L(1)], [2.], 'post'); c.blob(g(*hub), 3, 'iron'); [c.tube([L(s, -9), L(s, 9)], [1.7], 'plank') for s in (-1, 1)]
    # sacks of letters at the back, and one that is not quite closed
    for x, y, z, r, i in ((-27, 21, -4, 7.6, 0), (-18, 20, 6, 6.6, 1)):
        if p['off'] and i: continue
        c.blob(g(x, y, z), (r, r * 1.05, r), 'sack', R=T); c.tube([g(x, y + r, z), g(x + .6, y + r + 3.6, z)], [2.4, 3.6], 'sack', new=False); c.tube([g(x - 2, y + r + .4, z + 1.6), g(x + 2.4, y + r + .4, z + 1.6)], [.9], 'black')
    # the glowworm. On the car it stands behind the lever and works it; beside the rails it sits on the floor
    if p['off']: B = rot('z', -6); O = o + np.array([-47., -o[1], 14.]); b = lambda x, y, z=0.: O + B @ np.array([x, y, z], float)
    else: B = T @ rot('z', -p['lean']); O = g(-11, 15); b = lambda x, y, z=0.: O + B @ np.array([x, y, z], float)
    s_ = np.sin(t); dip = .5 * np.sin(a); path = bezier([b(-3, 6), b(-7, 14), b(-3 + 3 * dip, 24 - 2 * dip), b(3 + 4 * dip, 33 - 3 * dip)], 6); R_ = (8.4, 9, 8.8, 8.2, 7.6, 6.6)
    for i, (q, r) in enumerate(zip(path, R_)): c.blob(q, (r, r * .72, r), 'worm', R=B, new=i in (0, 2, 4)); c.blob(q + B @ np.array([r * .5, 0, 0]), (r * .62, r * .60, r * .74), 'belly', R=B, new=False)
    # its tail curls up behind and holds the light out to the back
    tail = bezier([b(-6, 6), b(-19, 3 + s_), b(-22, 18), b(-14, 42 + 1.4 * s_), b(-27, 60 + 1.6 * s_), b(-37, 50 + 1.6 * s_)] if not p['off'] else [b(-6, 6), b(-20, 2), b(-24, 14), b(-14, 34), b(-28, 46), b(-36, 36)], 9)
    for i, q in enumerate(tail[:-1]): r = 7.6 - .5 * i; c.blob(q, r, 'worm', new=i % 2 == 0)
    e = tail[-1]; k = .55 + .45 * p['light']; E = B @ rot('z', 128); l = lambda x, y, z=0.: e + E @ np.array([x, y, z], float); c.hull(l(0, 1), drum(1.6, 4, 12, 7), 'post', R=E); c.blob(l(0, 8), (6.4 * k + .8, 7 * k + .8, 6.4 * k + .8), 'light', R=E); c.hull(l(0, 15), drum(.9, 5, 12), 'post', R=E); [c.tube([l(6.6 * np.cos(q), 2, 6.6 * np.sin(q)), l(7.4 * np.cos(q), 8, 7.4 * np.sin(q)), l(4.6 * np.cos(q), 14.6, 4.6 * np.sin(q))], [.6], 'post') for q in np.arange(5) * 1.2566]
    # a satchel strap, and the head
    n = path[-1]; c.tube([n + B @ np.array([4, -2, 6]), path[3] + B @ np.array([5, 0, 6]), path[2] + B @ np.array([-2, -2, 9])], [1.2], 'navy')
    F = B @ rot('y', -16 + p['turn']) @ rot('z', -p['nod']); hd = n + B @ np.array([2., 9.4, 0]); h = lambda x, y, z=0.: hd + F @ np.array([x, y, z], float); c.blob(hd, (10, 9.4, 10), 'belly', R=F); c.blob(h(-3, 1.6), (9, 9, 10), 'worm', R=F)
    for z, w in ((-4.6, 1), (5.2, 1)):
        q = h(8.2, 1.2, z)
        if p['eyes'] == 'shut': stamp(c, q + F @ np.array([2, 0, 0]), ['#    #', ' #### '], 5)
        else: c.blob(q, (2.4, 4.4, 4), 'white', R=F); c.blob(q + F @ np.array([2, .2 + p['look'], .3]), (1.1, 2.6, 2.2), 'black', R=F); c.blob(q + F @ np.array([3, 1.4 + p['look'], -.4]), .9, 'white')
    if p['smile'] > .5: stamp(c, h(9.6, -4.8, .6), ['#      #', '#~~~~~~#', ' #~**~# ', '  ####  '], 5)
    else: stamp(c, h(9.6, -4.8, .6), [' ### ', '#~~~#', '#~~~#', ' ### '], 5)
    for z in (-7, 7): c.tube([h(3, 7, z * .7), h(6, 15, z), h(11 + s_, 19, z * 1.3)], [.8], 'black'); c.blob(h(11 + s_, 19, z * 1.3), 1.8, 'worm')
    if p['cap']: Q, G = h(-2, 7.6), F @ rot('z', 9)
    else: Q, G = np.array([-79., 3.4, 24.]) * (1, 1, 1) + (o[0], 0, 0), rot('z', 0)
    m = lambda x, y, z=0.: Q + G @ np.array([x, y, z], float); c.hull(m(0, 1.6), drum(2.4, 9, 18, 9.8), 'navy', R=G); c.hull(m(0, 6), drum(2.2, 9.8, 18, 12.6), 'navy', R=G); c.hull(m(0, 8.8), drum(.8, 12.4, 18, 11), 'navy', R=G); c.tube([m(9.4 * np.cos(q), 1.6, 9.4 * np.sin(q)) for q in np.linspace(-1.6, 1.6, 9)], [1.1], 'post'); c.hull(m(9.6, -.4), slab(5.4, .8, 7.4, 2), 'black', R=G @ rot('z', -8)); c.hull(m(9.8, 5.6), slab(.8, 3, 3.6, .8), 'post', R=G)
    # arms: on the lever, unless it is looking for its cap
    H_ = []
    for s in (-1, 1):
        sh = path[4] + B @ np.array([2, 0, 6.6 * s]); w = L(-1, 6 * s) if not p['off'] and p['back'] < .5 else (o + np.array(p['handN' if s > 0 else 'handF'], float)) if not p['off'] else O + np.array([-19. + 4 * s, 5 + 1.6 * s_ * s, 16. + 5 * s]); q1, w = ik(sh, w, 11, 11, (-.4, -.9, .5 * s)); c.tube([sh, q1, w], [2.6, 2.3], 'worm'); c.blob(w, 3.4, 'cream'); H_.append(w)
    for s in (-1, 1):
        for i in (1, 2): q = path[i] + B @ np.array([5, -1, 5 * s]); c.tube([q, q + B @ np.array([5, -2 + np.sin(t + i), 2 * s])], [1.5, 1.], 'black')
    if p['off']: [c.tube([O + (4, 5, 6 * s), O + (14, 3, 8 * s)], [3.4, 2.8], 'worm') for s in (-1, 1)]
    if p['rush'] > .05:                                                         # wind: straight strokes behind the car
        for i, (x, y, l) in enumerate(((-54, 9, 20), (-50, 22, 28), (-47, 36, 18), (-42, 62, 24), (-34, 78, 16), (-56, 48, 22))): d = l * p['rush']; x -= 5 * np.sin(t + i * 2); c.tube([o + M(x, y), o + M(x - d, y)], [.95, .4], 'wind')
    if p['sparks'] > .05:                                                       # fire: at both near wheels, in fans that point backwards
        r = np.random.default_rng(int(p['phase'] * 6) + 3)
        for x in (-23, 23):
            for i in range(9): q = np.radians(r.uniform(4, 62)); d0 = r.uniform(2, 9); d1 = d0 + r.uniform(4, 13) * p['sparks']; w = g(x - 5, 1.6, 15); e = lambda d: w + M(-d * np.cos(q), d * np.sin(q) * .8); c.tube([e(d0), e(d1)], [1.1, .5], 'spark')
            c.blob(g(x - 4, 1.8, 15), 2.6, 'spark')
    if p['letters'] > .05:
        for i, (x, y, a_, b_) in enumerate(((-8, 58, 24, 30), (22, 70, -38, 10), (44, 46, 62, 40), (-34, 66, -16, 50), (6, 84, 80, 20), (34, 24, 12, 30), (-60, 50, 40, 0))): letter(c, o * (1, 0, 1) + M(x, y * p['letters'] + 3 * np.sin(t + i)) + K[:, 2] * 12, a_ + 40 * p['letters'], b_)
    if p['glow'] > 0: [c.blob(e + M(13 * np.cos(q), 13 * np.sin(q)), 1.3, 'light') for q in np.arange(8) * .785 + p['glow']]
    if p['sleep'] >= 0: sleepy(c, hd + (4, 14, 8), p['sleep'])
    return f.finish(MATS, H_[1], H_[1] + (4, 0, 0), H_[0])


def frames():
    s = lambda t: np.sin(6.283 * t); I = lambda f, n=6: [REST | dict(phase=i / n) | f(i / n) for i in range(n)]; first = REST
    ride = lambda k, **kw: I(lambda t: dict(pump=24 * s(t), turnw=k * t / 5, pos=(0, .8 * abs(s(t * (1 + k // 2))), 0)) | kw)
    F = dict(idle=ride(1), slow=ride(1), fast=ride(2, lean=9, rush=1., tilt=1.5, nod=-3), curve=I(lambda t: dict(tilt=-19 + 1.5 * s(2 * t), roll=-7, pos=(-2, 1, 0), pump=-24, lean=-14, sparks=1., turnw=.02 * t, smile=0., nod=-4)), off=I(lambda t: dict(off=1., cap=0., tilt=22, roll=34, pos=(20, -1, -4), pump=-28, turnw=t, letters=1., smile=0., look=-1.4, nod=16, turn=0, light=.7)))
    F['brake'] = [q | dict(sparks=1., lean=-10, pump=-24, tilt=-3 - 2 * i, nod=-4, smile=0.) for i, q in enumerate(ride(1)[:3])]                                              # before the curve
    a = REST | dict(pos=(-9, 0, 0), lean=-8, pump=-26, eyes='fierce', nod=-6); b = REST | dict(pos=(16, 1, 0), lean=14, pump=26, rush=1.2, tilt=3., nod=2, turnw=.5)
    F['wind'] = [mix(first, a, k) for k in (.4, .8, 1.)]; F['slash'] = [b, b | dict(pump=20, turnw=.62), mix(b, first, .5), mix(b, first, .85)]
    r = REST | dict(pos=(-12, 7, 0), tilt=-19, lean=-6, pump=-30, glow=1., nod=-12, turnw=.4); x = REST | dict(pos=(26, 0, 0), tilt=9, lean=18, pump=30, rush=1.6, letters=.6, sparks=.7, nod=4, turnw=.8)
    F['raise'] = [mix(first, r, k) | dict(glow=k) for k in (.35, .65, .9, 1.)]; F['final'] = [mix(r, x, .55) | dict(glow=0), x, x | dict(turnw=.92), mix(x, first, .5), mix(x, first, .85)]
    F['draw'], F['stab'], F['gather'], F['cast'] = F['wind'], F['slash'], [q | dict(eyes='shut') for q in F['raise'][:3]], F['slash']
    h = REST | dict(pos=(-10, 2, 0), tilt=-7, lean=-16, nod=-12, eyes='shut', smile=0., pump=-10); F['hurt'] = [h, mix(h, first, .5) | dict(eyes='shut')]
    d = REST | dict(lean=16, nod=22, eyes='shut', pump=24, light=.35); F['down'] = [mix(h, d, .6), d, d | dict(sleep=.1), d | dict(sleep=.45)]; return F
