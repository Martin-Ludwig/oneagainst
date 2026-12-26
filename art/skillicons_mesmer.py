"""Icons of the Mesmer set."""
from skillparts import *

PAINT = {}


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


HANDLE = ramp('1c0a2a 3a1550 6a3a80 a878b8 e6c8ea')


@icon('mesmer_whip', 0)
def f(c):
    c.bg(B_MESMER, 26, 20, 30, .55, seed=1)
    c.put(line([(12, 36), (20, 27), (33, 25), (39, 15), (30, 7), (20, 11), (21, 22), (31, 33), (42, 36)], [4.4, 5, 5.4, 5, 4.4, 1.6]), RIBBON, 2.4, sharp=True)
    c.put(line([(4, 45), (12, 36)], 5, False), HANDLE, 2.4); c.put(ell(12.6, 35.4, 3), GOLD, 2)


@icon('mesmer_whip', 1)
def f(c):
    c.bg(B_MESMER, 30, 18, 34, .85, seed=2)
    s = line([(12, 36), (45, 3)], [6.4, 6.4, 5.4], False); c.halo(s, 'b455e6', 6, .8)
    for k in (-7, 7): c.flat(line([(18 + k, 30 + k), (36 + k, 12 + k)], [0, 1.8, 0], False), 'e8a2ee', .36)
    c.put(s, RIBBON, 3, sharp=True, v=.06)
    c.put(line([(2, 46), (12, 36)], 6, False), HANDLE, 2.6); c.put(ell(12.6, 35.4, 3.6), GOLD, 2)
    c.twinkle(41, 7, 5, 'ffc4ea')


@icon('mesmer_whip', 2)
def f(c):
    c.bg(B_MESMER, 24, 22, 38, 1.15, rays=10, seed=3)
    c.halo(ell(24, 22, 12), 'ff9ad5', 11, .8)
    R = ramp('6a2596 b455e6 dc8cf8 ffc4ea fff0fa ffffff')
    c.put(line([(1, 47), (13, 36), (24, 24)], [6, 6.4, 6]), R, 3, sharp=True, v=-.1); c.put(line([(24, 24), (36, 36), (46, 45)], [6, 6.4, 3]), R, 3, sharp=True, v=-.1)
    for s in (-1, 1): # a pretzel of two loops, tied in the middle
        with at(24, 0, 0, sx=s): c.put(line([(0, 23), (9, 28), (18, 22), (17, 10), (8, 7), (0, 17)], 6.6), R, 3, sharp=True, v=.02 * s)
    c.put(rect(17.4, 14, 30.6, 28, 5), R, 4, v=.10); c.flat(line([(20.4, 24), (27.6, 17)], 1.4), R[1], .4)
    c.twinkle(24, 20, 6, 'fff0fa'); c.motes(9, 'ffffff ffc4ea', 5, big=.2)


@icon('mesmer_sip')
def f(c):
    c.bg(B_MESMER, 24, 28, 34, .95, rays=9, seed=4)
    P = ramp('5a1a7a 8a30b4 c460ea ee94ea ffc4ea fff0fa')
    c.halo(ell(23, 30, 15, 11), 'ff9ad5', 8, .8)
    with at(22, 31, 0, 1.16): brain(c, P)
    straw = line([(25, 25), (33, 7), (44, 3)], 4.4, False); c.put(straw, ramp('b0a0c0 e8e0f0 ffffff'), 2)
    for x, y, a in ((27, 20, 24), (29.4, 14.6, 24), (31.8, 9.2, 24), (38, 5.2, 75)):
        with at(x, y, a): c.flat(rect(-4, -1.1, 4, 1.1) & straw, 'ff4fa8', .5)
    c.put(ell(24.8, 25.6, 3.6, 1.6), P, 1, v=-.35, out=None); c.put(line([(24.4, 26), (26.4, 21)], 4.4, False), ramp('b0a0c0 e8e0f0 ffffff'), 2, out=None)
    c.twinkle(9, 14, 3, 'fff0fa'); c.twinkle(41, 40, 2, 'fff0fa')


@icon('mesmer_hush')
def f(c):
    F = ramp('4a1a56 7a3a80 b0689e d898b4 f4c6c8 ffe8e0'); L = ramp('5a0a44 a01a68 dc3c90 ff86bc ffd0e4')
    c.bg(B_MESMER, 24, 24, 34, 1., seed=5)
    c.put(blob((-8, -6), (56, -6), (52, 22), (42, 42), (24, 49), (6, 42), (-4, 22)), F, 12, v=-.02)
    c.put(blob((17, -4), (31, -4), (32, 6), (28, 10), (24, 11), (20, 10), (16, 6)), F, 4, out=None, v=.06)
    for x in (20.6, 27.4): c.flat(ell(x, 9, 1.6, 1), F[0], .4)
    c.put(blob((6, 23), (14, 17), (21, 14.6), (24, 16.6), (27, 14.6), (34, 17), (42, 23), (24, 25)), L, 4, out=F[1], v=-.05)
    c.put(blob((6, 23), (24, 24), (42, 23), (35, 30), (24, 33), (13, 30)), L, 4.6, out=F[1], v=.05, gloss=.4)
    c.flat(line([(5, 23), (15, 23.6), (24, 22.8), (33, 23.6), (43, 23)], [.8, 1.8, .8]), '3a0830', .4)
    H = ramp('5a2a50 9a5470 d08a8a f0b89e ffdcc0 fff4e4')
    c.put(line([(31, 54), (26, 40), (24, 12)], [13, 11, 9]), H, 5)
    c.put(blob((20.8, 14), (22, 9.6), (24, 8.6), (26, 9.6), (27.2, 14), (26, 17), (22, 17)), ramp('b0386a f06aa8 ffb0d4 fff0f8'), 2.4)
    for y in (26, 38): c.flat(line([(21.8, y), (24.6, y + .8), (28, y)], 1.1), H[1], .4)


@icon('mesmer_echo')
def f(c):
    c.bg(B_MESMER, 34, 20, 36, .85, seed=6)
    F = ramp('2a1040 4a2a6a 7a5a98 aa8ec0 d6c4e2 f6e7ff')
    c.put(blob((-4, 52), (3, 40), (-1, 28), (2, 17), (11, 11), (21, 12), (27, 18), (28, 23), (32.6, 28), (28.6, 30.6), (28, 33), (23, 34.6), (28, 38), (26, 43), (18, 44), (17, 52)), F, 7)
    c.flat(poly((22, 33.4), (30, 32.6), (29, 37.4)), '2a0838'); c.flat(line([(20, 22), (26, 22.4)], [1, 1.8]), '2a1040', .4); c.flat(line([(19, 18.4), (25, 18)], [1, 1.8]), '2a1040', .4)
    for k, (col, w) in enumerate(((ramp('6a2596 b455e6 e8a2ee'), 3.4), (ramp('a0287c ff6ac0 ffd0ea ffffff'), 4))):
        d = 6.4 * (1 - k)
        s = line([(32, 35), (40 + d * .5, 30), (43 + d * .6, 19 - d * .3), (35 + d * .5, 8 - d), (21, 5 - d), (10, 10 - d), (9.6, 18)] if k else [(33, 38), (45, 32), (47, 17), (38, 3), (22, 0)], [2, w, w, w])
        c.fire(s, col, .95, out='240c34', halo='ff9ad5' if k else None, hr=3, hk=.5)
    c.fire(poly((3.6, 16), (16.4, 15), (10.6, 23)), ramp('ff6ac0 ffd0ea ffffff'), 1, out='240c34')
    c.put(blob((7, 24), (11, 21), (15, 24), (14, 29), (10, 33), (8, 30)), F, 2, v=.1); c.flat(arc(11, 26, 2, 160, 330, 1.2), F[0], .4)


@icon('mesmer_fright')
def f(c):
    c.bg(ramp('0c0414 180822 240c34 34124a 4a1a68'), 24, 40, 32, .8, seed=7)
    C = ramp('1c0628 3a0f4a 5c1c70 842c98 b050c0')
    for s in (-1, 1):
        with at(24, 0, 0, sx=s):
            for i, x in enumerate((24, 19.6, 15.4)): c.put(blob((x - 3 - i * .4, -4), (x + 3, -4), (x + 3 + i * .8, 26), (x + 4, 50), (x - 1, 50), (x - 1.6, 24)), C, 3, v=-.1 - .03 * i)
    c.put(ell(24, 41.6, 15, 4.6), ramp('8a3ab8 d49af0 f6e7ff'), 5, out=None, v=.2)
    a = low(poly((21, -1), (27, -1), (39, 42), (9, 42)).astype(float))[..., None] * (.34 + .3 * Y / 48)[..., None]
    c.a = c.a * (1 - a) + np.array(hx('ffe6ff')) * a; c.fig[:] = False
    c.dim(ell(24, 42.4, 7, 1.8), .5)
    c.put(poly((20, -2), (28, -2), (29.6, 3), (18.4, 3)), IRON, 2)
    with at(24, 33.4, -5):
        c.put(blob((-8, -8.6), (0, -7), (8, -8.6), (8.6, 0), (5, 7), (0, 9.4), (-5, 7), (-8.6, 0)), PALE, 4, v=.06)
        for s in (-1, 1): c.flat(blob((s * 1.8, -1.4), (s * 4, -4), (s * 6.4, -3), (s * 5, .4)), '240c34', .42); c.flat(line([(s * 4.4, 1.6), (s * 4.4, 4)], 1.2), '6aa8ff', .36)
        c.flat(line([(-3.4, 6), (-1.6, 4.4), (0, 5.8), (1.6, 4.4), (3.4, 6)], 1.2, False), '240c34', .36)
    for s in (-1, 1):
        for k in (0, 3): c.flat(line([(24 + s * (11.4 + k), 27), (24 + s * (12.8 + k), 30.6), (24 + s * (11.4 + k), 34), (24 + s * (12.8 + k), 37.6)], 1, False), '5c2480', .34)


@icon('mesmer_debt')
def f(c):
    c.bg(B_MESMER, 24, 34, 36, 1.0, seed=8)
    with at(25, 51): c.fire(flames(46, 42, 5, 5), ramp('4a1a78 7a34b8 b455e6 e8a2ee'), 1.7, up=.1, halo='b455e6', hr=5, hk=.5)
    P = ramp('8a6a7a c0a49a ecdcc4 fff6e6 ffffff')
    c.put(blob((12, 7), (35, 7), (34, 18), (37, 28), (34, 40), (30, 37), (27, 42), (23, 37), (19, 41), (15, 36), (12, 38), (13, 27), (10, 17)), P, 3, k=.6, v=.06)
    for i, y in enumerate((14, 18.6, 23.2, 27.8, 32)): c.flat(line([(15, y + .4), (20, y - .4), (25, y + .4), ((31, 28, 32, 24, 28)[i], y)], 1.2), '7a4a78', .36)
    c.put(rect(8, 2.6, 39, 9.4, 3), P, 3, v=-.05); c.put(ell(9, 6, 2.4, 3.6), P, 1.4, v=-.2); c.put(ell(38, 6, 2.4, 3.6), P, 1.4, v=-.1)
    c.flat(line([(11, 34), (15, 32), (19, 37), (23, 33.6), (27, 38), (30, 33.6), (35, 36)], 1.6, False), '5a1a5a', .4)
    for x, h, w, l in ((13, 17, 10, -2), (24, 21, 13, 2), (35, 18, 11, 2)):
        with at(x, 50): c.fire(tongue(w, h, l), ramp('b455e6 e8a2ee ffe0fa ffffff'), 1.3, halo='ff9ad5', hr=3, hk=.4)
    with at(39, 30): c.fire(tongue(8, 17, 2), ramp('8a3ad0 c878f0 ffd0fa'), 1.3)
    c.motes(9, 'ffd0fa e8a2ee', 3, (4, 4, 46, 30), behind=False, big=.2)


@icon('mesmer_calm')
def f(c):
    c.bg(B_MESMER, 24, 16, 34, .95, seed=9)
    G2 = ramp('4a3468 8268a4 b4a0d0 dccfee f6eeff')
    with at(33, 29, 24, .98):
        with at(0, 0, 0, sx=-1): open_hand(c, G2, .6, cuff=HANDLE, back=True)
    with at(15.6, 30, -10, 1.04):
        open_hand(c, PALE, .5, cuff=HANDLE, back=True)
        for x in (-3.4, 0, 3.4): c.flat(line([(x, 0), (x * 1.1, 6)], 1.1), PALE[1], .4)
        c.put(ell(0, 14, 1.6), GOLD, 1.2)
    for p, q in (((24, 9), (24, 2)), ((17, 9), (13, 3)), ((31, 9), (36, 3))): c.flat(line([p, q], [2.4, .8]), 'ffe0fa', .4)


@icon('diva_note')
def f(c):
    c.bg(B_MESMER, 24, 22, 38, 1.05, rays=12, seed=21)
    for r, k in ((21, .25), (16, .4)): c.flat(ring(23, 24, r, 1.6), 'ffc4ea', k)
    note = ell(16, 35, 8, 6.4, -20) | line([(22.4, 34), (22.4, 7)], 3.4, False) | blob((21, 6), (32, 11), (38, 20), (33, 29), (33, 20), (28, 16), (21, 15))
    c.halo(note, 'ff9ad5', 9, .9); c.put(note, ramp('6a2596 b455e6 dc8cf8 ffc4ea fff0fa ffffff'), 3, sharp=True, v=.08)
    c.twinkle(39, 8, 5, 'fff0fa'); c.motes(9, 'ffffff ffc4ea', 21, big=.2)


B_HUSH = ramp('0e1030 1a1c48 2c2c68 443c88 6858a8 9480c8 c4b4e8')
SOFT = ramp('6858a0 a498cc d4cce8 f4eef8 ffffff')


@icon('hush_slipper')
def f(c):
    c.bg(B_HUSH, 30, 20, 36, 1., rays=9, seed=31)
    for x, y, k in ((6, 14, .3), (3, 22, .45), (7, 31, .3)): c.flat(line([(x, y), (x + 11, y - 1)], 1.6), 'e4dcff', k)
    with at(27, 25, -24, 1.1):
        c.put(blob((-14, 6), (-14, 1), (-6, 0), (2, -7), (12, -6), (16, 1), (14, 7), (0, 8.6)), PINK, 4, v=.05); c.flat(blob((-12, 2), (-5, 1.6), (0, -2), (-4, 5), (-11, 5)), '5a1444', .6)
        for x, y, r in ((8, -7, 4.4), (4, -8, 3), (11.4, -6, 3)): c.put(ell(x, y, r), SOFT, 1.6)
        c.flat(line([(-13, 7.4), (0, 9.4), (14, 7.6)], 1.4), 'ffd8ec', .6)
    c.twinkle(39, 11, 4, 'ffffff')


@icon('hush_dust')
def f(c):
    c.bg(B_HUSH, 22, 26, 36, 1., seed=32)
    with at(22, 23):
        for s in (-1, 1):
            c.put(blob((0, -4), (s * 8, -14), (s * 17, -13), (s * 17, -3), (s * 9, 4), (0, 3)), ramp('2c2468 4c3c98 7864c4 b0a0e8 e8e0ff'), 3); c.put(blob((0, 2), (s * 9, 4), (s * 12, 11), (s * 6, 15), (0, 7)), ramp('2c2468 4c3c98 7864c4 b0a0e8 e8e0ff'), 2.4)
            c.flat(ring(s * 11, -7, 3.6, 1.4), 'ffe8a0', .7); c.flat(line([(s * 1, -8), (s * 5, -15)], 1), 'f4eef8', .7)
        c.put(ell(0, 0, 3, 8), SOFT, 2)
    c.motes(26, 'ffe8a0 fff8e0 ffd070', 33, big=.3); c.twinkle(35, 37, 5, 'fff0b0')


@icon('hush_may')
def f(c):
    c.bg(B_HUSH, 24, 15, 34, 1.05, rays=10, seed=34)
    c.halo(ell(24, 13, 7), 'ffe08c', 9, .9); c.put(blob((24, 5), (26.4, 10.4), (32, 11), (27.8, 14.8), (29, 20.4), (24, 17.4), (19, 20.4), (20.2, 14.8), (16, 11), (21.6, 10.4)), GOLD, 2)
    with at(17, 36, 40, .9): open_hand(c, SOFT, .8, cuff=PINK)
    with at(33, 37, -38, .8): open_hand(c, SOFT, .6, cuff=PINK)


@icon('hush_lullaby')
def f(c):
    c.bg(B_HUSH, 24, 22, 38, 1.1, seed=35)
    for r, k in ((22, .22), (17, .36), (12, .5)): c.flat(ring(24, 25, r, 1.5), 'c8b8ff', k)
    lid = ramp('2c2468 4c3c98 7864c4 b0a0e8 e8e0ff')
    with at(24, 24):
        for x in (-11, -5.6, 0, 5.6, 11): c.put(line([(x * .92, 6 - abs(x) * .3), (x * 1.24, 14 - abs(x) * .42)], 2, False), SOFT, 1)
        c.put(blob((-16, 1), (-9, -8), (0, -11), (9, -8), (16, 1), (8, 7), (0, 8.6), (-8, 7)), lid, 5); c.flat(blob((-16, 1), (-8, 5), (0, 6), (8, 5), (16, 1), (8, 7.4), (0, 9), (-8, 7.4)), '1a1448', .8)
    for x, y, z in ((33, 13, 5), (40, 6, 3.4)): c.flat(line([(x, y), (x + z, y), (x, y + z), (x + z, y + z)], 1.5, False), 'ffffff', .95)
