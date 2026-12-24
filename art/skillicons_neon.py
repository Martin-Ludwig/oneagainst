"""Icons of the Neon set."""
from skillparts import *

PAINT = {}


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


CY = ramp('0a4a5a 0f9aa0 19f0e0 a0fff4 ffffff')
MG = ramp('5a0a3a b01a68 ff2e93 ff9acb ffe6f2')


def pulse(c, x, y, L=9, w=5):
    m = line([(x, y), (x + L, y)], [w * .5, w, w]); c.fire(m, E_CYAN, .9, halo='19f0e0', hr=5, hk=.7)


@icon('neon_pistol')
def f(c):
    c.bg(B_NEON, 40, 18, 34, .75, seed=1); chip_grid(c)
    with at(0, 0):
        c.put(poly((7, 22), (18, 22), (16, 43), (4, 43)), DARKM, 3); c.put(line([(18, 26), (22, 32), (15, 32)], 2.6), DARKM, 1.4); c.flat(line([(18.6, 25), (18, 29)], 1.7), 'ff2e93', .4)
        c.put(blob((2, 10), (24, 9), (28, 12), (28, 22), (22, 25), (3, 25), (1, 18)), DARKM, 5, v=.06)
        c.put(rect(25, 10.6, 31, 21.4, 1.4), DARKM, 2, v=.12); c.fire(rect(30, 12.6, 32.6, 19.4), E_CYAN, .8)
        c.flat(rect(5, 16, 22, 18.4, 1), '19f0e0'); c.flat(rect(5, 16, 22, 17), 'a0fff4', .5)
        for x in (7, 11, 15): c.flat(line([(x, 11.4), (x + 2, 13.8)], 1.5), 'ff2e93', .4)
        c.put(rect(6, 6.6, 15, 10, 1), DARKM, 1.6, v=.1)
        for y in (30, 34, 38): c.flat(line([(7, y), (14, y)], 1.1), DARKM[0], .4)
    c.glow(32, 16, 9, '19f0e0', .8)
    pulse(c, 35, 16, 3, 6); pulse(c, 42.4, 16, 4, 5)
    c.flat(line([(33, 24), (40, 28)], [1.6, .4]), '19f0e0', .4); c.flat(line([(33, 8), (40, 4)], [1.6, .4]), '19f0e0', .4)


@icon('neon_patch')
def f(c):
    c.bg(B_NEON, 24, 24, 34, .55, seed=2); chip_grid(c)
    g = np.random.default_rng(5); c.glow(24, 24, 27, '19f0e0', .6)
    with at(24, 24, 45): c.flat(rect(-23, -11, 23, 11, 5) | rect(-11, -23, 11, 23, 5), '06222e')
    for i in range(11):
        for j in range(11):
            x, y = 2 + 4 * i, 2 + 4 * j; u, v = (i + j - 10) / 1.414, (i - j) / 1.414; r = g.random()
            if not ((abs(u) < 5.5 and abs(v) < 2.6) or (abs(v) < 5.5 and abs(u) < 2.6)): continue
            if max(abs(u), abs(v)) > 4.8 and r < .25: continue
            pad = max(abs(i - 5), abs(j - 5)) <= 2; cross = pad and (i == 5 or j == 5) and abs(i - 5) + abs(j - 5) < 2
            col = 'ff2e93' if cross else mix('c8fffa', 'ffffff', r) if pad else mix('0f9aa0', '19f0e0', .1 + .9 * r)
            c.flat(rect(x, y, x + (4 if pad else 3), y + (4 if pad else 3)), col)
            if not cross: c.flat(rect(x, y, x + 3, y + 1), mix(col, 'ffffff', .4))
    for x, y in ((2, 21), (44, 25), (22, 2), (26, 44)): c.flat(rect(x, y, x + 2, y + 2), '19f0e0')


@icon('neon_drone')
def f(c):
    c.bg(B_NEON, 24, 34, 34, .8, seed=3); chip_grid(c)
    c.glow(24, 45, 13, '19f0e0', .5)
    for s in (-1, 1):
        with at(24, 0, 0, sx=s):
            c.put(line([(9, 24), (17, 17)], 3.6), DARKM, 1.8); c.put(rect(14.6, 11, 19.4, 19, 1.4), DARKM, 2)
            c.flat(ell(17, 10, 11, 2.2), 'a0fff4', .4, .45); c.flat(line([(7, 10), (27, 10)], [.6, 1.8, .6]), 'd8fffa', .4); c.put(ell(17, 10, 1.8, 1.4), DARKM, 1)
            c.put(line([(7, 37), (10, 43)], 2.4), DARKM, 1.2)
    c.put(ell(24, 28, 13), DARKM, 10, v=.08)
    c.flat(arc(24, 28, 11.4, 25, 155, 1.6), '19f0e0', .4)
    c.put(ell(24, 27, 7.6), ramp('0c0b1a 1e1c38 353358'), 2); c.fire(ell(24, 27, 5.8), ramp('8a0f50 ff2e93 ff8ac4 ffffff'), 1.6, halo='ff2e93', hr=6, hk=.7)
    c.px(26, 24, 'ffffff'); c.px(27, 25, 'ffffff')


@icon('neon_emp')
def f(c):
    c.bg(B_NEON, 24, 26, 34, .75, seed=4); chip_grid(c)
    R = ring(24, 27, 19.6, 3.6); c.fire(R, E_CYAN, .9, halo='19f0e0', hr=6, hk=.7)
    for a in range(20, 380, 60):
        u = math.radians(a); c.flat(line([(24 + 22 * math.cos(u), 27 + 22 * math.sin(u)), (24 + 26 * math.cos(u), 27 + 26 * math.sin(u))], [1.8, .6]), 'a0fff4', .4)
    c.put(rect(20, 8, 28, 16, 1.4), DARKM, 2, v=.1); c.put(line([(27, 9), (34, 11), (35, 20)], 2.8), IRON, 1.4); c.put(ring(17, 10, 3, 1.9), MG, 1)
    c.put(ell(24, 27, 13), DARKM, 10, v=.08); c.flat(line([(12, 25), (24, 23), (36, 25)], 1.2), DARKM[0], .4)
    z = bolt([(28, 15), (20, 26), (27, 27), (20, 39)], 5); c.halo(z, 'ffe14a', 5, .6); c.fire(z, ramp('ffe14a fff6b0 ffffff'), .9, out='0c0b1a')


@icon('neon_redline')
def f(c):
    c.bg(ramp('0a0917 14122b 241636 451a44 7a1c48 c02848 ff4a4a ff9a7a'), 24, 28, 36, .85, seed=5); chip_grid(c)
    H = ramp('5a0a20 a81428 f0303a ff6a3a ffb04a ffe99a')
    for k in range(5):
        q = 13 + k * 5.4
        for r in (rect(q - 1.4, 9, q + 1.4, 45), rect(5, q + 1.6, 43, q + 4.4)): c.put(r, ramp('6a5a70 a89ab0 e0d8e8 ffffff'), 1.2, v=-.05)
    c.halo(rect(10, 13, 38, 41), 'ff4a4a', 6, .8)
    c.put(rect(10, 13, 38, 41, 2), H, 4, v=-.1); c.fire(rect(15, 18, 33, 36, 1), ramp('ff6a3a ffb04a ffe99a ffffff'), 2.1, out='a81428')
    c.flat(ell(13.4, 37.6, 1.3), '5a0a20', .4)
    for p in ([(33, 20), (29, 24), (31, 28)], [(17, 34), (21, 31), (20, 27)]): c.flat(line(p, 1.1, False), 'ff6a3a', .36)
    for x, s in ((12, 1), (24, -1), (36, 1)):
        m = line([(x, 11), (x + s * 3, 7), (x - s * 2, 3), (x + s * 2, -2)], [2, 4, 4.4, 3]); c.flat(m, 'b8a8bc', .42, .85); c.flat(np.roll(m, (-2, 6), (0, 1)) & m, 'e6dce8', .6, .8)


def cross(c, r, w, col, gap=0., ticks=True):
    c.flat(ring(24, 24, r, w), col, .36)
    for a in (0, 90, 180, 270):
        with at(24, 24, a):
            c.flat(line([(0, -r - 5), (0, -r + 5)], w * 1.1, False), col, .36)
            if ticks: c.flat(line([(-r * .7 - 5, -r * .7 - 1), (-r * .7 - 5, -r * .7 - 5), (-r * .7 - 1, -r * .7 - 5)], w, False), col, .36)


@icon('neon_rail', 0)
def f(c):
    c.bg(B_NEON, 24, 24, 28, .5, seed=6); chip_grid(c)
    cross(c, 14, 1.3, 'ff2e93'); c.flat(ring(24, 24, 7, 1.1), 'a01460', .36); c.flat(ell(24, 24, 1.4), 'ff8ac4', .4)


@icon('neon_rail', 1)
def f(c):
    c.bg(B_NEON, 24, 24, 40, 1.1, rays=12, seed=7)
    c.fire(line([(-3, 37), (24, 24), (51, 11)], [15, 13, 15], False), ramp('ff2e93 ff8ac4 ffe0f0 ffffff'), 1.5, halo='ff8ac4', hr=8, hk=.8)
    c.flat(ring(24, 24, 15, 5), '14122b', .4); cross(c, 15, 3.2, 'ff2e93'); c.flat(ring(24, 24, 15, 1), 'ffc0e0', .36)
    c.fire(line([(8, 31.8), (24, 24), (40, 16.2)], [9, 10, 9], False), ramp('ffe0f0 ffffff'), 1.2)
    c.fire(star(24, 24, 13, 5, 4), ramp('ff8ac4 ffffff'), .9)
    c.motes(9, 'ffffff 19f0e0', 4)


@icon('neon_glitch')
def f(c):
    c.bg(B_NEON, 24, 22, 34, .75, seed=8); chip_grid(c)
    m = ell(24, 8, 5.4, 6) | rect(21.4, 12, 26.6, 18) | blob((15, 16.6), (24, 15), (33, 16.6), (32, 24), (30.4, 32), (17.6, 32), (16, 24))
    for s in (-1, 1): m |= line([(24 + s * 8, 18.6), (24 + s * 12, 25), (24 + s * 12.6, 34)], [5, 4.6, 4], False) | line([(24 + s * 3.6, 30), (24 + s * 5, 39), (24 + s * 5.4, 47)], [6.6, 6, 5.4], False)
    out = np.zeros_like(m)
    for (a, b), d in (((0, 16), 4), ((16, 32), -4), ((32, 49), 4)):
        q = np.zeros_like(m); q[a * SS:b * SS - 7] = np.roll(m, d * SS, 1)[a * SS:b * SS - 7]; out |= q
    split_light(c, out, 2)
    c.put(out, ramp('3a3478 6a60b8 a8a0ee dcd8ff ffffff'), 5, v=.1, out=None)
    for y in range(3, 47, 3): r = c.fig[y]; c.a[y, r] *= .84
    for x, y, w, col in ((5, 7, 9, '19f0e0'), (38, 21, 8, 'ff2e93'), (3, 38, 8, 'ffe14a'), (40, 10, 5, 'ff2e93')): c.flat(rect(x, y, x + w, y + 2), col)
