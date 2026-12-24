"""Icons of the Illusion set."""
from skillparts import *

PAINT = {}


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


def rainbow(c, pts, w=1.6):
    """An edge that runs through all colours."""
    q = tr(pts); d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(q, axis=0).T))]); s = np.linspace(0, d[-1], 29)
    x, y = np.interp(s, d, q[:, 0]), np.interp(s, d, q[:, 1])
    for i in range(28):
        im = Image.new('L', (W, W), 0); ImageDraw.Draw(im).line([(x[i] * SS, y[i] * SS), (x[i + 1] * SS, y[i + 1] * SS)], fill=1, width=int(w * SS))
        c.flat(np.asarray(im).astype(bool), RAINBOW[i * len(RAINBOW) // 28], .3)


@icon('illusion_shard')
def f(c):
    c.bg(B_ILLUSION, 32, 14, 34, .8, seed=1)
    for p in ([(8, 6), (15, 10), (9, 20)], [(40, 30), (44, 38), (35, 44)]): c.put(poly(*p), PRISM, 3, sharp=True, v=-.12)
    P = [(35, 2), (44, 16), (8, 46), (35, 2)]
    m = poly(*P[:3]); c.halo(m, '8fe8ff', 5, .6)
    c.put(m, PRISM, 7, sharp=True)
    c.flat(poly((35, 5), (37, 15), (12, 42)), 'e4fbff'); c.flat(poly((37, 17), (41, 16), (18, 37)), '8fe8ff')
    rainbow(c, P, 1.7); c.twinkle(36, 13, 4, 'ffffff')


@icon('illusion_tea')
def f(c):
    c.bg(B_ILLUSION, 24, 14, 34, .95, seed=2)
    P = ramp('6a5a9a b09ad0 e8d8f0 fff6fa ffffff')
    c.put(ell(23, 22.6, 19, 3), P, 1.6, v=-.12)
    with at(22, 8.4, 0, .98): cup(c, P, ramp('a8502a e0924a ffd08a'))
    c.flat(line([(12, 15), (18, 18.4), (27, 18.4), (33, 14.6)], 1.7), 'ff8ad8', .4)
    for x in (17, 26): c.flat(line([(x, 6.6), (x + 2, 4), (x - .4, 1.6), (x + 1, 0)], [1.6, 1.8, 1]), 'ffffff', .4)
    a = c.a[23::-1].copy(); k = np.array([.55, .78, 1.0])
    for i in range(24): c.a[24 + i] = np.roll(a[i], int(round(math.sin(i * 1.1) * (.4 + i * .05))), 0) * k + np.array([14, 26, 50])
    c.a[24] = hx('fff3b0'); c.a[23, 2:46] = c.a[23, 2:46] * .5 + 90


@icon('illusion_double')
def f(c):
    c.bg(B_ILLUSION, 24, 20, 34, .9, seed=3)
    c.flat(rect(0, 43, 48, 48), '1e1a42'); c.fig[:] = False
    def a():
        with at(36, 43.4, 0, 1.12): hero(c, 1.1)
    def b():
        with at(18, 43.4, 0, 1.12): hero(c, 1.1)
    ghosted(c, a, .74, 'a5ecff', .8)
    b()
    for y in (12, 24, 33): c.flat(line([(1, y), (8, y)], [.4, 1.6], False), 'ff8ad8', .4)


@icon('illusion_glass')
def f(c):
    c.bg(B_ILLUSION, 20, 18, 34, .8, seed=4)
    m = ell(21, 11, 7.6, 8.4) | blob((17, 17), (25, 17), (27, 21), (37, 25), (40, 34), (39, 47), (32, 47), (31, 38), (31, 48), (11, 48), (11, 38), (10, 47), (3, 47), (3, 33), (6, 25), (16, 21))
    g = np.random.default_rng(12); s = np.stack([g.uniform(3, 41, 26), g.uniform(3, 47, 26)], 1)
    y, x = np.mgrid[0:W, 0:W] / SS; k = np.argmin([(x - a) ** 2 + (y - b) ** 2 for a, b in s], 0)
    c.halo(m, '8fe8ff', 4, .5)
    for i in np.argsort(s[:, 0] + s[:, 1]):
        a, b = s[i]; far = max(0, (a - 17) / 18 + (b - 20) / 32 - .35); p = grow(m & (k == i), -.35)
        if not p.any(): continue
        if far > 0:
            p = nd.rotate(p.astype(float), g.uniform(-40, 40) * min(far, 1), reshape=False, order=1) > .5 if far > .5 else p
            p = nd.shift(p.astype(float), (far * 5 * SS, far * 9 * SS), order=0) > .5
        c.put(p, PRISM, 2.4, sharp=True, v=g.uniform(-.22, .2), th=.45)
    for q in ([(41, 8), (46, 10), (42, 16)], [(34, 5), (37, 9), (33, 11)], [(43, 22), (47, 25), (43, 28)]): c.put(poly(*q), PRISM, 1.4, sharp=True, v=.1)
    c.twinkle(26, 7, 3, 'ffffff'); c.motes(6, 'ff8ad8 ffffff', 5, big=0)


@icon('illusion_door')
def f(c):
    c.bg(B_ILLUSION, 26, 24, 34, 1.05, seed=5, swirl=.35)
    D = ramp('3a1430 7a2f5a b8528a f08ac4 ffc6e6')
    with at(28, 25, 7):
        c.put(rect(-15, -23, 15, 23, 1), ramp('6a4a2a a8804a e0bc78 fff3b0'), 3)
        c.flat(rect(-11, -19, 11, 23.4), '0c0a24')
        c.glow(27, 36, 12, '5a4ad0', .5)
        for x, y, r in ((-5, -13, 2), (6, -9, 3), (-1, -3, 1), (8, 4, 1), (-6, 6, 3), (3, 13, 2), (8, 17, 1), (-7, -5, 1), (1, -16, 1)):
            q = tr([(x, y)])[0]; c.twinkle(*q, r, 'c8f6ff' if r < 3 else 'fff3b0')
        c.put(poly((-11, -19), (-25, -24), (-25, 27), (-11, 23)), D, 2.4)
        for a, b in ((-15, -2), (3, 18)): c.put(poly((-13.4, a), (-22.4, a - 2.4), (-22.4, b + 1), (-13.4, b)), D, 1.4, v=-.2, sharp=True)
        c.put(ell(-13.6, 1, 1.8), GOLD, 1.4)


@icon('illusion_mirage')
def f(c):
    c.bg(B_ILLUSION, 28, 18, 36, 1.0, rays=9, seed=6)
    G = (ramp('8a66bc f5b0e6 ffe0f6 ffffff'), ramp('37306b 6a5ab0 a08ae0 d0c0ff'), ramp('3a5a9a 5ab0d8 8fe8ff d8faff'), ramp('8a3a90 e070c8 ff8ad8 ffd0f0'), ramp('37306b 5a6fb0 8ab8e8 c8f6ff'))
    def big():
        with at(28, 58, 0, 1.92): hero(c, .5, G)
    c.halo(ell(29, 20, 14), '8fe8ff', 8, .5)
    ghosted(c, big, .82)
    for y in range(1, 47, 4): # the picture flickers in lines
        r = c.fig[y] ; c.a[y, r] = c.a[y, r] * .72 + 60
    for y, d in ((14, 2), (15, 2), (30, -2), (31, -2)): c.a[y] = np.roll(c.a[y], d, 0)
    c.dim(ell(11, 46, 9, 2), .5); c.fig[:] = False
    with at(11, 46, 0, .62): hero(c, .5)
    c.motes(7, 'ffffff 8fe8ff', 3, (3, 3, 45, 24), behind=False, big=0)


def card(c, x, y, a, face, sym, glow=None, back=False):
    with at(x, y, a, 1.1):
        r = rect(-8.6, -13, 8.6, 13, 2)
        if glow: c.halo(r, glow, 6, .9)
        c.put(r, ramp('b0a08a e8dcc8 fff8ea ffffff'), 1.6)
        c.put(rect(-6.8, -11.2, 6.8, 11.2, 1.2), face, 4, out=None, k=.6)
        if sym == 'flame':
            with at(0, 7): c.fire(flames(11.4, 15, 3, 2), ramp('ff9c2a ffd25a ffffff'), 1.5)
        if sym == 'drop':
            with at(0, 2.4): c.put(drop(4.8), ramp('45b53f a8f070 eaffb8 ffffff'), 3, out='0f3a24')
        if sym == 'star': c.put(star(0, 0, 7.4, 3.2), ramp('c8c0f0 ffffff ffffff'), 2, out=None)


C_RED, C_GREEN, C_BLACK = ramp('6a1020 a81c30 d8364a f06a70'), ramp('0f3a24 1f6a3a 2f9448 5cc070'), ramp('08060e 14101f 241c38 40346a')


@icon('illusion_cards', 0)
def f(c):
    c.bg(B_ILLUSION, 24, 22, 30, .6, seed=7)
    card(c, 24, 24, -6, C_RED, 'flame')


@icon('illusion_cards', 1)
def f(c):
    c.bg(B_ILLUSION, 24, 22, 34, .85, seed=8)
    card(c, 16, 23, -17, C_RED, 'flame')
    card(c, 29, 25, 11, C_GREEN, 'drop')


@icon('illusion_cards', 2)
def f(c):
    c.bg(B_ILLUSION, 26, 22, 38, 1.15, rays=10, seed=9)
    card(c, 12, 26, -32, C_RED, 'flame'); card(c, 21, 22, -12, C_GREEN, 'drop')
    card(c, 32, 25, 12, C_BLACK, 'star', 'fff3b0')
    c.twinkle(42, 7, 4, 'fff3b0'); c.motes(7, 'fff3b0 ff8ad8', 3)
