"""Fragile: a vase that travels in its box and keeps the box on. It has been dropped seven times, somebody
has mended every crack with gold, and it is prouder of them than of anything that was there before."""
from guffaw import *
from raster import mix

MATS = FAIR | {'china': (R('6c78b0', 'a8b4dc', 'e0e8f8', 'ffffff', 'ffffff'), .9, .08), 'blue': (R('243c80', '3c64ac', '6c98d4', 'b4d4f4'), .8, .05), 'kraft': (R('5c3c24', '946440', 'c4925c', 'e4bc84', 'fce4b4'), .08, .06), 'kraft2': (R('4c3020', '7c5234', 'a87c4c', 'cca470', 'ecd0a0'), .08, .06), 'straw': (R('8c6428', 'c89c40', 'f0d070', 'fff0a8'), .1, .1), 'plaster_': (R('b08860', 'dcb488', 'f4d8b0', 'fff0d8'), .1, .06)}
SIZE = W, H, OX, OY = 162, 150, 78, 12
REST = BASE | dict(handN=(8, 28, 23), handF=(8, 28, -23), lean=1, big=0., lid=0., shake=0.)


def draw(p):
    f = Figure(p, SIZE, 1.06 + .18 * p['big'], yaw=36, pitch=11); c, T = f.c, f.T; K = facing(c); t = p['phase'] * 6.283; jit = p['shake'] * np.sin(t * 4) * .8; u = lambda x, y, z=0.: f.at((x + jit, y, z)); r = np.random.default_rng(3)
    for s in (-1, 1): foot = np.array(p['footN' if s > 0 else 'footF'], float) * (1, 1, 1) + f.o; c.tube([u(0, 14, 6 * s), foot + (0, 6, 0), foot + (3, 1.6, 0)], [2.2, 1.7, 1.5], 'china'); c.blob(foot + (4, 1.4, 0), (3.4, 1.5, 2.2), 'blue')
    # the box: open at the top, its flaps hang out like the skirt of a coat
    X = 13.4; c.hull(u(0, 19), slab(X, 9, X + 1, .8), 'kraft', R=T)
    for ax, z, k in ((0, 1, 1), (2, 1, 1), (0, -1, 1), (2, -1, 1)):
        d = np.array([z, 0, 0.]) if ax == 0 else np.array([0, 0, z * 1.]); e = np.array([0, 0, 1.]) if ax == 0 else np.array([1., 0, 0]); a, w = d * (X + .4) + np.array([0, 28, 0]), e * (X - .6); o_ = a + d * 7 + np.array([0, -4 + .8 * np.sin(t + z), 0]); c.poly([u(*(a - w)), u(*(a + w)), u(*(o_ + w * .94)), u(*(o_ - w * .94))], 'kraft2' if ax else 'kraft', normal=T @ (d * .5 + np.array([0, 1., 0])))
    for x in (-7, 6): c.tube([u(x, 12.6, X + 1.4), u(x, 21, X + 1.4)], [.9], 'black'); [c.tube([u(x, 22.4, X + 1.4), u(x + 2.6 * s, 19, X + 1.4)], [.9], 'black', new=False) for s in (-1, 1)]                            # this side up
    for i in range(26): a = i * 2.4; q = u(9.6 * np.cos(a), 28, 9.6 * np.sin(a)); c.tube([q, q + T @ np.array([5 * np.cos(a) + r.uniform(-2, 2), r.uniform(1, 6), 5 * np.sin(a) + r.uniform(-2, 2)])], [.9, .6], 'straw', new=i % 3 == 0)
    # the vase. A round belly, a narrow neck, a wide lip, and a blue band with a hill on it
    prof = [(27, 9), (32, 12.4), (38, 14), (44, 13), (49, 9.6), (53, 6.4), (57, 5.8), (61, 7.2), (63, 9.2)]
    for (y0, r0), (y1, r1) in zip(prof, prof[1:]):
        m = (y0 + y1) / 2; h_ = (y1 - y0) / 2 + .25; c.hull(u(0, m), drum(h_, r0, 22, r1), 'blue' if y0 in (49, 61) else 'china', R=T, new=y0 in (27, 49, 57))
    c.hull(u(0, 63.6), drum(.6, 7.4, 20), 'black', R=T)
    for a in np.linspace(-1.5, 2.8, 90):                                                                                                      # painted by hand
        for y, amp, fr in ((33.4, 0, 1), (35, .9, 9)): v = 13 + .4; c.mark(u(v * np.cos(a), y + amp * np.sin(a * fr), v * np.sin(a)), hexc('3c64ac'), 3)
    for path in ([(5.2, 50.6), (5.6, 48), (4.2, 46), (6, 43.6), (5, 41)], [(5, 41), (7.6, 39.4)], [(-8.6, 49), (-7, 47), (-8.4, 45), (-6.4, 43.6)], [(-3, 34), (-1, 32.6), (1.4, 33.6), (3, 31)], [(6, 43.6), (8.6, 45), (9.8, 44)], [(-7, 47), (-4.6, 48), (-3.4, 50)]):      # its cracks
        for (a0, b0), (a1, b1) in zip(path, path[1:]): [c.mark(u(0, 0) * 0 + u(np.sqrt(max(13.4 ** 2 - (a0 + (a1 - a0) * k) ** 2, 1)) * .55, b0 + (b1 - b0) * k, 11.6 + (a0 + (a1 - a0) * k) * .12) + K[:, 0] * -(a0 + (a1 - a0) * k), hexc('d8982c'), 6) for k in np.linspace(0, 1, 9)]
    # the face, in the middle of the belly
    fc = lambda x, y, z=14.2: u(0, 40) + K @ np.array([x, y, z]); D = 5.2
    for s in (-1, 1):
        e = fc(D * s + 2.4, 3)
        if p['eyes'] == 'shut': stamp(c, e, ['##  #', '  ## ', '##  #'] if p['nod'] < -6 else ['#   #', ' ### '], 6)
        else: c.blob(e - K[:, 2] * 1.4, (3.4, 4.2, 1.6), 'white', R=K); c.blob(e + K @ np.array([.6, -.2, .2]), (1.3 if p['eyes'] != 'fierce' else 1.8, 1.9, .9), 'black', R=K)
        c.tube([e + K @ np.array([-3 * s, 5.6, 0]), e + K @ np.array([3 * s, 7, 0])], [.8], 'blue')                                                   # its brows are up
    stamp(c, fc(2.6, -4), ['#      #', ' #    # ', '  ####  '] if p['mouth'] < .5 else [' #### ', '#~~~~#', ' #### '], 6)
    v = fc(-8.4, -3.4, 12.6); [c.tube([v + K @ (rot('z', a) @ np.array([-3.2, 0, 0])), v + K @ (rot('z', a) @ np.array([3.2, 0, 0]))], [1.3], 'plaster_') for a in (35, -55)]                 # a plaster
    H_ = []
    for s in (-1, 1):                                                          # the two handles are its arms
        sh = u(0, 47, 11.4 * s); hnd = np.array(p['handN' if s > 0 else 'handF'], float) + f.o + (jit, 0, 0); el, hnd = ik(sh, hnd, 14, 13, (-.1, .5, 1.6 * s)); c.tube(bezier([sh, el * 1.12 - sh * .12, el, hnd], 9), [2.5, 2.2, 2.4], 'china'); c.blob(hnd, 3.5, 'blue'); H_.append(hnd)
    if p['lid'] > .5: G = K @ rot('z', 8); q = (H_[0] + H_[1]) / 2 + K[:, 0] * 5; c.hull(q, slab(17, 15, 1.4, .8), 'kraft', R=G); [c.tube([q + G @ np.array([a, b, 2]) for a, b in l], [1.], 'black') for l in ([(-5, 7), (5, 7), (3, 0), (-3, 0), (-5, 7)], [(0, 0), (0, -6)], [(-4, -6), (4, -6)], [(1, 7), (-1, 4), (1, 2)])]
    if p['big']:                                                                                                                             # Most Fragile carries its whole set on its head
        y = 64
        for i, m in enumerate(('blue', 'china', 'blue')): d = np.array([1.4 * np.sin(t + i) + i * .6, 0, 0]); c.hull(u(0, y) + d, drum(.6, 8 - i, 18), 'china', R=T); c.hull(u(0, y + 3.4) + d, drum(2.8, 3.4 - .3 * i, 16, 5 - .5 * i), m, R=T); ring(c, u(5.4 - .5 * i, y + 3.6) + d, T @ np.array([1, 0, 0]), T @ np.array([0, 1, 0]), 1.9, .7, m, 9); y += 6.6
    if p['glow'] > 0: [c.blob(u(22 * np.cos(a), 44 + 10 * np.sin(2 * a), 22 * np.sin(a)), 1.3, 'spark') for a in np.arange(7) * .8976 + p['glow']]
    if p['sleep'] >= 0: sleepy(c, u(4, 70, 6), p['sleep'])
    return f.finish(MATS, H_[0], H_[0] + (4, 0, 0), H_[1])


def frames():
    s = lambda t: np.sin(6.283 * t); F = moves(REST, reach=24, top=56, low=20, step=9, jump=6, heavy=.6, sink=6, idle=lambda t: dict(lean=1 + 2 * s(t), shake=.5, handN=(9, 28 + s(t), 23), handF=(9, 28 - s(t), -23)))
    F['guard'] = [REST | dict(lid=1., handN=(23, 34, 12), handF=(23, 34, -10), lean=-7, shake=1., phase=i / 6) for i in range(6)]; return F
