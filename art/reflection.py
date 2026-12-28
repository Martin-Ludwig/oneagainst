"""The Reflection: what one sees when a scout stands in front of a lit window and does not want to be seen.

It is as thin and as pale as glass, with three hats one on the other, and they are pulled down so far that no face is left. hats: how many it still has. 0: only a fogged pane is there, and from outside somebody has laid a hand on it."""
from whiteside import *
from mountain import HUSH

W, H, OX, OY = SIZE = (186, 214, 100, 12)
MATS = HUSH | QUIET | {'bluep': HUSH['enamel'], 'gl': (R('40589c', '6c94cc', 'a0c8ec', 'd4ecfc', 'fcffff'), .9, .02), 'gld': (R('2c3c78', '4c68a8', '7098d0', 'a0c4ec'), .7, .02), 'nightp': (R('1c2858', '2c3c78', '40589c'), .1, .02), 'fogp': (R('7c9ccc', 'a8c4e4', 'd0e4f4', 'e8f4fc'), .05, .02), 'framew': (R('4c2c34', '84543c', 'c08c54', 'e8c084', 'fcecb8'), .1, .05)}
REST = BASE | dict(lean=0, hats=3., la=(-20, 40), lb=(18, 38), tilt=0., out=1., horn=0., bob=0., tip=0.)
HAND = ('......XX......', '...XX.XX.XX...', '...XX.XX.XX...', '...XX.XX.XX.XX', '...XX.XX.XX.XX', 'XX.XX.XX.XX.XX', 'XX.XXXXXXXXXXX', 'XXXXXXXXXXXXXX', '.XXXXXXXXXXXXX', '..XXXXXXXXXXX.', '...XXXXXXXXXX.', '....XXXXXXXX..', '.....XXXXXX...')


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-12); G = facing(c); n = p['hats']; u = p['out']; fr = lambda x, y, z=0.: g(x + 3, y, z - 22)
    # a window as tall as a door
    c.hull(fr(0, 74, -2), slab(43, 66, 1, .4), 'nightp' if n > 0 else 'fogp', R=T); [c.hull(fr(s * 44, 74), slab(4.4, 70, 4.4, 1), 'framew', R=T) for s in (-1, 1)]; [c.hull(fr(0, y), slab(48, 4.4, 4.6, 1), 'framew', R=T) for y in (8, 142)]; c.hull(fr(0, 3, 4), slab(53, 3, 10, 1.4), 'framew', R=T); n > 0 or c.hull(fr(0, 98, 0), slab(43, 2.2, 2, .6), 'framew', R=T)
    [c.mark(fr(x + y * .5 + j, 66 + y, .2), hexc('6c8ccc') if n > 0 else hexc('f4fbff'), 1) for x in (-34, -26) for y in np.arange(-14, 24, .5) for j in np.arange(0, 3.4, .5)]
    if n <= 0:
        [c.mark(fr((i - 7) * 3. + a, 62 - j * 3.2 + b_, .4), hexc('44609c'), 6) for j, row in enumerate(HAND) for i, ch in enumerate(row) if ch == 'X' for a in np.arange(0, 3.5, .5) for b_ in np.arange(0, 3.7, .5)]
        return f.finish(MATS, fr(0, 50), fr(0, 50), fr(0, 74))
    # the figure steps out of it, thin and shining, with the same coat
    b = lambda x, y, z=0.: g(x - 6 * u, y, z - 16 + 18 * u); [c.tube([b(5 * s, 42), b(5.6 * s, 6)], [4.4, 3.8], 'gld') for s in (-1, 1)]; [c.blob(b(5.4 * s - .6, 4, 4), (5, 3.6, 7.6), 'gld') for s in (-1, 1)]; c.new()
    for y in np.arange(33, 78, 2.6): q = (y - 33) / 45; c.hull(b(0, y), drum(1.7, np.interp(q, (0, .3, .6, 1), (13.4, 11.4, 10, 11)), 20), 'gl', R=T, new=False)
    c.blob(b(0, 77), (12.6, 5.4, 9), 'gl', new=False); [c.blob(b(0, y, 11), 1.4, 'gld') for y in (48, 57, 66)]; c.tube([b(-9, 77, 6), b(0, 71, 12), b(9, 77, 6)], [2], 'gld')
    H_ = []
    for nme, s in (('la', -1), ('lb', 1)): x, y = p[nme]; a = b(10 * s, 74); e_ = b(x, y, 8 + 6 * (y > 60)); m = lerp(a, e_, .5) + T @ np.array([4 * s, -3, 2]); c.tube(bezier([a, m, m, e_], 10), [4.4, 3.6, 3], 'gl'); c.blob(e_, (3.6, 3.8, 3), 'gld'); H_.append(e_)
    # the head: there is only a mouth. Above it a hat, and a hat, and a hat
    D = T @ rot('z', p['tilt']); o = b(-1, 92, 2); k = lambda x, y, z=0.: o + D @ np.array([x, y, z], float); c.blob(k(0, 0, 0), (11.6, 12.6, 11), 'gl', R=D); h = lambda x, y: k(x, y, 11.4 - .03 * x * x); mo = p['mouth']; [c.mark(h(x, -5.6 + .06 * x * x - y), hexc('24346c'), 12) for x in np.arange(-3.8, 3.9, .5) for y in np.arange(0, .9 + 4 * mo * (1 - (x / 4.6) ** 2), .5)]
    if n < 1.5: [c.mark(h(s * 4.6 + x, .8 + (.8 - abs(x) * .4)), hexc('24346c'), 12) for s in (-1, 1) for x in np.arange(-2, 2.1, .5)]                                                      # under the last one it has its eyes shut
    y = 2.6 if n > 1.4 else 5.4; tp = p['tip']; bb = p['bob']
    def at(y, r, z=0.): E_ = D @ rot('z', r); q = k(0, y, 0); return E_, lambda a, b_, c_=0.: q + E_ @ np.array([a, b_, c_], float)
    E_, m = at(y, 2 * np.sin(p['phase'] * 6.28)); c.blob(m(0, 7, 0), (14, 12.6, 13), 'plum', R=E_); c.hull(m(0, 2.4), drum(3.6, 14.8, 28), 'creamw', R=E_); [c.mark(m(14.9 * np.sin(a), y_, 14.9 * np.cos(a)), hexc('bca49c'), 2) for a in np.linspace(-1.4, 1.4, 11) for y_ in np.arange(-.8, 5.4, .5)]; [c.mark(m(14 * np.sin(a) * .97, 10 + 1.2 * abs(np.sin(a * 6)), 13.2 * np.cos(a) * .97), hexc('f0c860'), 4) for a in np.linspace(-1.5, 1.5, 90)]
    if n < 1.5: c.tube([m(1, 18), m(1 - 3 * bb, 22 + 5 * abs(bb)), m(1 - 13 * bb, 24 + 6 * abs(bb), 6 * abs(bb))], [1.4], 'creamw'); c.blob(m(1 - 13 * bb, 24 + 6 * abs(bb), 6 * abs(bb)), (6.4, 6.2, 6.2), 'creamw')
    if n > 1.5:
        E_, m = at(y + 13, -4 + 2 * np.sin(p['phase'] * 6.28 + 1)); c.hull(m(0, 4), drum(4, 13.6, 26, 14), 'bluep', R=E_); c.hull(m(0, 9.6, -1), drum(2.6, 14, 26, 17.6), 'bluep', R=E_); c.hull(m(0, 12.8, -1), drum(1.4, 17.6, 26, 15), 'bluep', R=E_, new=False); c.hull(m(0, 1.6), drum(1.8, 14.2, 26), 'navyh', R=E_); c.blob(m(0, .6, 13), (11.6, 1.7, 7.4), 'navyh', R=E_); c.tube([m(8 * np.cos(a) * .55, 7 + 3.4 * np.sin(a), 15.6) for a in np.linspace(-.4, 5, 13)], [1.3], 'gold')
    if n > 2.5: E_, m = at(y + 28, 4 + 6 * tp); c.hull(m(0, 0), drum(1.4, 21, 30), 'firm', R=E_); c.hull(m(0, 6.6), drum(6, 13, 26, 10.6), 'firm', R=E_); c.hull(m(0, 13.4), drum(1.6, 10.6, 22, 7), 'firm', R=E_, new=False); c.hull(m(0, 3), drum(1.7, 13.6, 26), 'mustard', R=E_); c.tube([m(11, 4, 9), m(17, 14, 9), m(17, 27, 7), m(12, 35, 6)], [1.2, 3.2, 2.8, .7], 'creamw')
    if p['horn']: q = H_[0]; E_ = T; m = lambda x, y_, z=0.: q + E_ @ np.array([x, y_, z], float); a = np.linspace(0, 6.6, 25); c.tube([m(4, 0, 2)] + [m(-3 + 6.4 * np.cos(t), 1 + 6.4 * np.sin(t), 4) for t in a] + [m(-14, 5, 5)], [1.7], 'gold'); c.tube([m(-13, 5, 5), m(-19, 7, 6), m(-24, 8.6, 7)], [2, 3.4, 6.4], 'gold')
    if p['sleep'] >= 0: sleepy(c, k(14, 14, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[0], o)


def frames():
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(la=(-6, 56), lean=-6), dict(la=(-34, 66), lean=9, pos=(-9, 0, 0)), dict(la=(-16, 92), lb=(18, 90), lean=-4), dict(la=(-38, 58), lb=(-26, 50), lean=13, pos=(-12, 0, 0), mouth=.6), dict(lean=-10, tilt=8, la=(-24, 60), lb=(26, 58)), (dict(la=(-14, 60), lb=(4, 60)), dict(la=(-9, 60), lb=(0, 60))), dict(lean=-4, squash=.93, tilt=-6), lambda t: dict(tilt=1.5 * s(t)))
    return F


def with_hats(n):
    """All moves with n hats. post: it lifts the horn and blows. bobble: the bobble swings round it and catches a blow."""
    F = {a: [q | dict(hats=float(n)) for q in P] for a, P in frames().items()}; R_ = REST | dict(hats=float(n))
    if n == 3: F['tips'] = [R_ | dict(la=(-17, 126 - 6 * i), tip=1. * i, lean=-3 * i) for i in (0, 1)]
    if n == 2: F['post'] = [R_ | dict(la=(-22, 72), horn=1.), R_ | dict(la=(-24, 88), horn=1., lean=-5, mouth=.4), R_ | dict(la=(-26, 88), horn=1., lean=4, mouth=.8)]
    if n == 1: F['bobble'] = [R_ | dict(bob=b, tilt=-9 * b) for b in (-.6, 1., 1.4)]
    if n == 0: return dict(idle=[R_] * 2, hurt=[R_] * 2, down=[R_])
    return F
