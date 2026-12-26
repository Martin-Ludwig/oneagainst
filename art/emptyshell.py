"""Empty Shell: nobody is in there. It has kept the manners of the one who walked out, and it lifts its hat to everybody."""
from guffaw import *
from husk import HUSK, husk, inside
from raster import mix

MATS = FAIR | HUSK | {'shed': (R('4c5064', '80849c', 'b4b8c8', 'dce0e4', 'ffffff'), .5, .1), 'bow': (R('7c4c10', 'c88820', 'f8c848', 'fff0a4'), .3, .08), 'grain': (R('b89c6c', 'e4d09c', 'fff4d0'), .1, .05), 'brim': (R('2c2434', '54444c', '846c60', 'b49c7c', 'e4d4a8'), .4, .05)}
SIZE = W, H, OX, OY = 208, 168, 104, 12
REST = BASE | dict(handN=(27, 27, 25), handF=(26, 30, -22), hat=0., tilt=0., gape=0., big=0., lean=0)


def draw(p):
    f = Figure(p, SIZE, 1.14 + .12 * p['big'], yaw=30, pitch=8); c, at = f.c, f.at; K = facing(c); t = p['phase'] * 6.283; V_ = lambda *v: np.array(v, float)
    S = 1.02; o = f.o + V_(2, 41 + .9 * np.sin(t), 0); lean = 80 - p['lean'] + 2 * np.sin(t); g = husk(c, o, S, 'husk2', turn=-12 + p['turn'], tip=lean, tail=False, empty=False, eyes='hollow')
    inside(c, g, S)
    # the slit through which somebody has left: the rim stands open like a coat
    c.tube([g(21.6 * np.cos(a), .4, 21 * np.sin(a)) for a in np.linspace(-1.2, 1.2, 15)], [1.5, 2.3, 1.5], 'brim')
    # it stands on its sting as on a walking stick
    a = g(-30, 4); b = f.o * (1, 0, 1) + V_(-22 - 4 * p['sway'], 1.6, -2); c.tube(bezier([a, (a + b) / 2 + (-3, 3, 0), b], 11), [2.6, 2, 1.2], 'husk2'); [c.tube(bezier([g(-27, 5, 6 * s), f.o + V_(6 - 2 * s, 9, 13 * s), f.o * (1, 0, 1) + V_(9 + 3 * s, 1.4, 12 * s)], 9), [2.1, 1.8, 1.5], 'shed') for s in (-1, 1)]; [c.blob(f.o * (1, 0, 1) + V_(11 + 3 * s, 1.6, 12 * s), (3.8, 1.8, 2.6), 'shed') for s in (-1, 1)]
    # a bow tie at the place where a neck would be
    q = g(-13.6, -2.4); n = K[:, 2] * .2 + K[:, 0] * .4; [c.poly([q, q + V_(1, 4.4, 8 * s), q + V_(1, -4.4, 8 * s)], 'bow', normal=V_(.7, .3, .4 * s)) for s in (-1, 1)]; c.blob(q + (1, 0, 0), 2.1, 'bow')
    # a few grains of sand are the only ones at home
    [c.blob(g(-7 + 1.2 * i, 2 + .8 * abs(i - 2), -6 + 3 * i), 1.1, 'grain') for i in range(5)]
    if p['big']:                                             # the emptiest one: there is another one in it, and nobody is in that one either
        for k_, m in ((.62, 'husk3'), (.36, 'husk')): G = lambda x, y, z=0.: g(x * k_ + 1.5, y * k_ + (1 - k_) * 11, z * k_); c.tube([G(21 * np.cos(a) if np.cos(a) > 0 else 13 * np.cos(a), 0, 21 * np.sin(a)) for a in np.linspace(0, 6.283, 31)], [2 * k_ + .7], m); inside(c, G, S * k_)
    # hollow legs that have been left behind like gloves
    out = []
    for s in (-1, 1):
        for i in (0, 1): a = g(-3 - 5 * i, 1, 13 * s); e = a + V_(8 + 2 * np.sin(t + i), -10 - 3 * i, 4 * s); c.tube(bezier([a, a + V_(8, 1, 5 * s), e], 7), [1.5, 1.2, .5], 'shed', new=True)
        h = V_(*p['handN' if s > 0 else 'handF']) + f.o; a = g(6, 1.5, 15.6 * s); m = (a + h) / 2 + V_(1, -6, 6 * s); L = bezier([a, m, h], 11); c.tube(L[:6], [2.4, 2.1], 'shed', new=True); c.tube(L[5:], [2.6, 1.9], 'shed', new=True); d = L[-1] - L[-3]; d /= np.linalg.norm(d); v = np.cross(d, K[:, 2]); v /= np.linalg.norm(v)
        c.tube([h, h + d * 4 + v * 3, h + d * 9 + v * .8], [2, 1.9, .5], 'shed', new=True); c.tube([h, h + d * 3.4 - v * 2.6, h + d * 7.6 - v * .4], [1.8, 1.5, .5], 'shed', new=True); out.append((h, d))
    (far, _), (near, dn) = out
    # the hat is a smaller one of its kind, and just as empty
    q0 = g(23.4, 6); q = lerp(q0, near + dn * 5 + V_(0, 1, 0), p['hat']); T = -12 - 28 * p['hat']; husk(c, q, .5, 'husk3', turn=-20, tip=T, tail=False, empty=False, eyes='hollow')
    if p['glow'] > 0: [c.blob(at((28 * np.cos(q), 42 + 14 * np.sin(2 * q), 28 * np.sin(q))), 1.5, 'spark') for q in np.arange(7) * .8976 + p['glow']]
    if p['sleep'] >= 0: sleepy(c, g(26, 6), p['sleep'])
    return f.finish(MATS, near, near + (6, 0, 0), far)


def frames():
    s = lambda t: np.sin(6.283 * t); I = [REST | dict(phase=i / 6, handN=(27, 27 + 1.5 * s(i / 6), 25), handF=(26, 30 + 1.5 * s(i / 6 + .2), -22)) for i in range(6)]; first = I[0]; F = dict(idle=I)
    go = lambda a, ks=(.4, .8, 1): [mix(first, a, k) for k in ks]; back = lambda b: [mix(b, first, .5), mix(b, first, .85)]
    a = REST | dict(handN=(8, 68, 26), handF=(12, 26, -26), lean=-10, pos=(-5, 0, 0)); b = REST | dict(handN=(50, 34, 8), handF=(8, 24, -28), lean=24, pos=(12, 0, 0), sway=1.); F['wind'] = go(a); F['slash'] = [b, b | dict(handN=(47, 28, 6), lean=28)] + back(b)
    a = REST | dict(handN=(10, 62, 16), hat=1., lean=-6); b = REST | dict(handN=(52, 40, 6), hat=1., lean=20, pos=(8, 0, 0)); F['draw'] = [mix(first, a, k) | dict(hat=h) for k, h in ((.4, 0), (.8, 1), (1, 1))]; F['stab'] = [b, b | dict(handN=(49, 36, 6))] + [q | dict(hat=h) for q, h in zip(back(b), (1, 0))]              # it lifts its hat a little too fast
    r = REST | dict(handN=(16, 70, 14), hat=1., lean=-8); F['gather'] = [mix(first, r, k) | dict(hat=h, glow=q) for k, h, q in ((.4, 0, 0), (.8, 1, .3), (1, 1, .7), (1, 1, 1))]; F['cast'] = F['stab']
    r = REST | dict(handN=(4, 70, 28), handF=(8, 72, -26), lean=-18, pos=(-8, 0, 0)); F['raise'] = [mix(first, r, k) | dict(glow=q) for k, q in ((.35, 0), (.65, .3), (.9, .7), (1, 1.2))]; x = REST | dict(pos=(18, 0, 0), lean=52, handN=(40, 22, 22), handF=(40, 24, -18), sway=1.4); F['final'] = [REST | dict(pos=(6, 12, 0), lean=10, handN=(20, 66, 24), handF=(22, 66, -22)), x, x | dict(lean=56)] + back(x)                 # it bows, all of it
    h = REST | dict(handN=(10, 54, 34), handF=(14, 56, -30), lean=-20, pos=(-8, 0, 0), sway=-1.); F['hurt'] = [h, mix(h, first, .5)]
    d = REST | dict(lean=74, pos=(4, -26, 0), handN=(34, 28, 24), handF=(32, 28, -22)); F['down'] = [mix(h, d, .5), d, d | dict(sleep=.1), d | dict(sleep=.45)]; return F
