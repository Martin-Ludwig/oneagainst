"""Colour ramps and reusable motifs (blade, fist, flame, drop, skull ...) for the skill icons."""
import math
import numpy as np
from skillpaint import *

# --- colour ramps, dark to light -------------------------------------------
STEEL = ramp('2b2d42 4a5270 74809f a5b2c9 d5deea ffffff')
IRON = ramp('1e1c2b 37384c 575b70 828799 b3b9c4 e4e9ec')
GOLD = ramp('3f1f1c 7a3b1e b8692a e6a03c ffd271 fff3bd')
WOOD = ramp('2a1518 4a2620 71402a 9a6237 c48a4f e3b679')
LEATHER = ramp('2a1220 4f2126 7b3a2c a85a38 d0824b f0b276')
SKIN = ramp('4a1f2e 8a4238 c0704c e6a071 f8cb9b ffecc9')
CREAM = ramp('4b3a4c 857087 b9a6a6 e0d3bf f6eeda ffffff')
BONE = ramp('3b2f3a 6f6058 a4937a d2c4a0 f0e7ca ffffff')
GREEN = ramp('0f2b2b 1c5236 35853d 6abf45 a8e86a ecffb4')
RED = ramp('3a0c22 6f1429 a92532 dd4740 ff8262 ffd0a8')
PINK = ramp('3f0f3c 7a1d62 bd3688 f763ae ffa3cf ffe6f2')
STONE = ramp('23202c 403c4a 66616c 908a8e b9b3ac e2dccb')
BROWN = ramp('21130f 43271c 6a3f28 925d38 bb8450 deb27c')
BLUE = ramp('141b3a 22386b 2f63a3 4b9ad4 8fd0f2 e2f8ff')
SMOKE = ramp('221e2a 3a3542 57525e 7d7880 a9a4a6 d6d2cc')
# energy ramps run from the rim of the light to its core
E_FIRE = ramp('9c1f14 dc3a1a ff6a1f ff9c2a ffcf4a fff3a6 ffffff')
E_WHITE = ramp('b9b2d6 ece8f6 ffffff')
E_GREEN = ramp('1c6b3a 35a845 7be35a c8ff8c ffffff')
E_PINK = ramp('9c2478 e2479f ff8ac8 ffd0ea ffffff')
E_RED = ramp('7d1230 c2203a ff4d4d ff9a7a ffe2c4')
# backgrounds, dark to light
B_DUSK = ramp('17121f 231a2c 33253a 4a3345 66454d 8a5d54 b57d5c dba56c')
B_AMBER = ramp('1c1019 311820 51242a 7c3a2c b05a2c e08a34 ffc05c ffe9a0')
B_GREEN = ramp('0e1420 12232a 173a33 20573a 2f7c42 56a84c 90d465 d2f59a')
B_PINK = ramp('170f22 2a1535 451c4a 6b2560 9a3577 cf5593 f58cb8 ffd0e0')
B_WARM = ramp('1a1220 2c1c2e 452b3c 684149 936055 c18a68 e6b984 fae6bd')
B_COOL = ramp('10121f 1a2034 27324c 3a4b69 57708c 82a0b0 b3cdd0 e4f3ec')
B_FIRE = ramp('170c14 2b1014 4a1514 7a1e12 b0341a e0561c ff8a26 ffc44a')


# --- blades ----------------------------------------------------------------
def sword(c, L=30, w=8, blade=STEEL, hilt=GOLD, grip=LEATHER, glow=None, rim=None):
    """Points up, the guard sits at the origin."""
    c.put(line([(0, 1), (0, 9)], 3.8), grip, 2)
    c.put(ell(0, 10.8, 2.6), hilt, 2.4)
    b = poly((-w / 2, 0), (-w / 2, -L + w * .9), (0, -L), (w / 2, -L + w * .9), (w / 2, 0))
    if glow: c.halo(b, glow, 7, .8)
    facets(c, b, blade, w, L, rim)
    c.put(rect(-w * .95, -1.6, w * .95, 2, 1.8), hilt, 2)
    return b


def facets(c, b, cols, w, L, rim=None):
    """Two faces of a blade that points up: the one towards the light is bright whatever way it is turned."""
    c.put(b, cols, w / 2, sharp=True, v=-.10, rim=rim)
    n = tr([(1, 0), (0, 0)]); n = n[0] - n[1]
    side = 1 if n[0] * LIGHT[0] + n[1] * LIGHT[1] > 0 else -1
    c.put(b & rect(0, -L - 1, side * w, 1), cols, w / 2, sharp=True, v=.16, lines=False, rim=rim)


def dagger(c, L=26, w=6, blade=STEEL, hilt=IRON, grip=LEATHER, edge=None, glow=None):
    b = blob((-w / 2, 0), (-w * .42, -L * .5), (0, -L), (0, -L), (w * .55, -L * .45), (w / 2, 0))
    if glow: c.halo(b, glow, 5, .8)
    c.put(line([(0, 1), (0, 8)], 3.2), grip, 2)
    c.put(ell(0, 9.4, 2), hilt, 2)
    facets(c, b, blade, w, L, edge)
    c.put(line([(-w * .9, .4), (0, -.4), (w * .9, .4)], 2.6), hilt, 1.5)
    return b


def sickle(c, R=15, blade=PINK, glow=None, handle=LEATHER, thin=.80, rim=None):
    """A curved blade around the origin, opening to the lower left, with its handle at the bottom right."""
    b = ell(0, 0, R) & ~ell(-R * .30, R * .16, R * thin) & ~poly((-R * 1.5, R * 2), (-R * 1.5, -R * .2), (-R * .62, -R * .38), (R * .5, R * .5), (R * .2, R * 2))
    h0 = (R * .62, R * .55)
    c.put(line([h0, (R * .98, R * 1.12)], 3.6), handle, 2)
    if glow: c.halo(b, glow, 7, .85)
    c.put(b, blade, 3.4, sharp=True, rim=rim)
    with at(*h0, rot=-30): c.put(rect(-3.4, -1.4, 3.4, 1.4, 1), GOLD, 1.4)
    return b


def cut(c, p, q, w=3, cols=E_WHITE, bend=0, halo=None, step=.8):
    """A slash of light, pointed at both ends."""
    p, q = np.array(p, float), np.array(q, float); d = q - p
    m = (p + q) / 2 + np.array([-d[1], d[0]]) * bend
    k = line([p, m, q], [0, w * .7, w, w * .7, 0])
    c.fire(k, cols, step, th=.36, halo=halo)
    return k


# --- drops, flames, smoke --------------------------------------------------
def drop(r=6):
    """Mask of a drop with its round part at the origin and the tip up."""
    return blob((0, -2.15 * r), (.30 * r, -1.35 * r), (.80 * r, -.55 * r), (r, .12 * r), (.72 * r, .74 * r), (0, r),
                (-.72 * r, .74 * r), (-r, .12 * r), (-.80 * r, -.55 * r), (-.30 * r, -1.35 * r))


def droplet(c, x, y, r, cols=RED, rot=0, glint=True):
    with at(x, y, rot):
        c.put(drop(r), cols, r * .8, gloss=.3)
    if glint and r >= 2.4 and not rot: c.px(x - r * .4, y - .2 * r, cols[-1]); c.px(x - r * .4, y - .2 * r - 1, cols[-1])


def tongue(w, h, lean=0):
    """Mask of one flame tongue, its foot at the origin."""
    return blob((-w * .5, -h * .16), (-w * .47, -h * .40), (-w * .16 + lean * .35, -h * .68), (lean, -h), (lean, -h), (w * .20 + lean * .5, -h * .66),
                (w * .46, -h * .42), (w * .5, -h * .15), (w * .24, 0), (-w * .24, 0))


def flames(w, h, n=5, seed=1, lean=0):
    """Mask of a fire of n tongues, foot at the origin, highest in the middle."""
    r = np.random.default_rng(seed); m = ell(0, -h * .14, w * .46, h * .17)
    for i in range(n):
        t = 0 if n == 1 else 2 * i / (n - 1) - 1
        hh = h * (1 - .52 * abs(t) ** 1.3) * (r.uniform(.72, 1) if t else 1)
        with at(t * w * .34, -h * .03): m |= tongue(w * (.62 if n < 4 else .46), hh, lean + t * w * .12 + r.uniform(-.07, .07) * w)
    return m


def swirl(cx, cy, r, turns=1.4, a0=0, w=3, end=.4, flip=1):
    """Mask of a spiral that gets thinner towards its centre."""
    p = [(cx + flip * r * (1 - t * .92) * math.cos(math.radians(a0) + t * turns * 2 * math.pi),
          cy + r * (1 - t * .92) * math.sin(math.radians(a0) + t * turns * 2 * math.pi)) for t in np.linspace(0, 1, 40)]
    return line(p, [w * .3, w, w * .9, w * .7, w * end], False)


def puff(*balls):
    """Mask of a cloud out of round balls (x, y, r)."""
    m = ell(*balls[0])
    for b in balls[1:]: m |= ell(*b)
    return m


def crack(c, pts, w=1.6, col=INK, light=None):
    if light: c.halo(line(pts, w, False), light, 3, .8)
    c.flat(line(pts, [w, w, w * .4], False), col, .34)


# --- body parts ------------------------------------------------------------
def fist(c, cols=SKIN, bands=None, arm=True):
    """A fist punching at the viewer, about 30 wide, centre at the origin."""
    if arm: c.put(line([(-14, 17), (-3, 5)], [15, 17]), bands or cols, 7, v=-.16)
    c.put(blob((-14, -3), (-12, -10), (0, -12), (12, -10), (15, -2), (13, 8), (5, 12), (-6, 12), (-13, 7)), cols, 5, v=-.08)
    for i, (x, y) in enumerate(((-11, -5.6), (-3.8, -7.4), (3.6, -7.2), (10.6, -5.2))):
        c.put(rect(x - 3.7, y - 1, x + 3.7, y + 13, 3), cols, 3, v=-.10)
        c.put(rect(x - 3.8, y - 6, x + 3.8, y + 3.5, 3.4), bands or cols, 3.4)
    c.put(line([(13, 7), (7, 9.6), (-3, 9)], [7, 7.4, 6.4]), cols, 3.6)
    if not bands: return
    for y in (-1.4,):
        for x in (-11, -3.8, 3.6, 10.6): pass


def open_hand(c, cols=SKIN, spread=1., cuff=None, back=False):
    """A flat hand, fingers up, palm centre at the origin, about 26 wide and 34 high."""
    if cuff: c.put(rect(-6.5, 8, 6.5, 20, 2), cuff, 3, v=-.05)
    else: c.put(rect(-5, 6, 5, 20, 2), cols, 4, v=-.10)
    for x, top, lean, w in ((-6.4, -12, -5, 4.2), (-2.2, -16, -1.6, 4.6), (2.4, -15.5, 1.8, 4.6), (6.6, -11.5, 5, 4)):
        c.put(line([(x, 0), (x + lean * .45 * spread, top * .55), (x + lean * spread, top)], [w * 1.12, w, w * .9]), cols, 2.6)
    c.put(line([(7, 6), (12, 0), (15, -5)], [5.6, 5, 4]), cols, 2.6)
    c.put(blob((-8.6, -2), (-3, -4), (4, -4), (8.6, -1), (9, 5), (5.5, 10), (-5, 10), (-8.4, 5)), cols, 4, lines=False)
    if not back:
        c.flat(line([(-6, 1.5), (0, 3.4), (5, 1.6)], 1.1), cols[1], .4)
        c.flat(line([(4.4, 9), (2.8, 5), (6, 1)], 1.1), cols[1], .4)


def eye(c, w=16, iris=GOLD, slit=False, white=CREAM, lid=None, pupil=INK):
    """A wide open eye around the origin."""
    m = blob((-w, 0), (-w, 0), (-w * .5, -w * .46), (0, -w * .60), (w * .55, -w * .44), (w, w * .04), (w, w * .04), (w * .45, w * .44), (0, w * .52), (-w * .5, w * .40))
    if lid: c.put(grow(m, 2.6), lid, 2.6)
    c.put(m, white, w * .4, v=.05)
    c.put(ell(0, -w * .04, w * .44), iris, w * .25, clip=m)
    c.flat((blob((0, -w * .46), (w * .12, 0), (0, w * .40), (-w * .12, 0)) if slit else ell(0, -w * .04, w * .20)) & m, pupil)
    c.flat(ell(w * .16, -w * .20, max(w * .09, 1)), 'ffffff')
    return m


def skull(c, cols=BONE, r=12, sockets=INK, light=None, jaw=True, out=INK):
    """Seen from the front, the brow at the origin."""
    if jaw: c.put(rect(-r * .52, r * .5, r * .52, r * 1.18, r * .2), cols, 2.4, v=-.06, out=out)
    c.put(blob((-r, -r * .1), (-r * .78, -r * .82), (0, -r * 1.08), (r * .78, -r * .82), (r, -r * .1), (r * .82, r * .5), (r * .5, r * .82), (-r * .5, r * .82), (-r * .82, r * .5)),
          cols, r * .6, out=out)
    e = ell(-r * .42, r * .16, r * .29, r * .33, 14) | ell(r * .42, r * .16, r * .29, r * .33, -14)
    c.flat(e, sockets)
    if light:
        for s in (-1, 1): c.flat(ell(s * r * .42, r * .18, r * .13), light)
    c.flat(poly((0, r * .38), (r * .15, r * .64), (-r * .15, r * .64)), sockets, .4)
    if jaw:
        for x in (-.26, 0, .26): c.flat(line([(x * r, r * .84), (x * r, r * 1.12)], max(.09 * r, 1)), sockets, .4)


def heart(r=10):
    return blob((0, r * .98), (0, r * .98), (-r * .62, r * .38), (-r * 1.0, -r * .22), (-r * .74, -r * .80), (-r * .28, -r * .80), (0, -r * .42), (0, -r * .42),
                (r * .28, -r * .80), (r * .74, -r * .80), (r * 1.0, -r * .22), (r * .62, r * .38))


def boot(c, cols=LEATHER, sole=IRON, trouser=None):
    """Side view, toe to the right, heel under the origin."""
    c.put(blob((-6, -26), (6, -26), (6.4, -14), (8, -8), (16, -6), (20, -1), (19, 3.5), (6, 3.5), (-6, 3.5), (-7, -6), (-6, -16)), cols, 5)
    c.put(rect(-8, 2.6, 21, 7, 1.6), sole, 2.2)
    c.put(rect(-8.4, 4, 0, 9.4, 1), sole, 2.2)
    c.put(rect(-7.6, -28, 7.6, -21.6, 2), trouser or BROWN, 2.4)
    for y in (-15, -10): c.flat(line([(0, y), (6.6 + (y + 15) * .3, y + 1)], 1.3), GOLD[4], .4)


# --- things ----------------------------------------------------------------
def leaf(c, L=16, w=8, cols=GREEN, stem=True, vein=True):
    """Points up from the origin."""
    if stem: c.put(line([(0, 5), (0, -2)], 1.6), cols, 1)
    m = blob((0, 0), (-w * .5, -L * .34), (-w * .38, -L * .66), (0, -L), (0, -L), (w * .38, -L * .66), (w * .5, -L * .34))
    c.put(m, cols, w * .42)
    if vein: c.flat(line([(0, 0), (0, -L * .8)], 1), cols[1], .4)
    return m


def gear(c, r=12, teeth=8, cols=GOLD, hole=.32, turn=0, tooth=.26):
    p = []
    for i in range(teeth):
        a = 2 * math.pi * i / teeth + math.radians(turn); s = math.pi / teeth
        for da, q in ((-s * .95, 1 - tooth), (-s * .55, 1 - tooth), (-s * .42, 1), (s * .42, 1), (s * .55, 1 - tooth), (s * .95, 1 - tooth)):
            p.append((r * q * math.cos(a + da), r * q * math.sin(a + da)))
    m = poly(*p) & ~ell(0, 0, r * hole)
    c.put(m, cols, 2.2)
    if r > 8:
        c.put(ring(0, 0, r * .52, r * .10), cols, 1, v=.12, out=None)
    return m


def crystal(c, pts, cols, ridge):
    """Cut stone: a polygon with a ridge line, two flat facets."""
    c.put(poly(*pts), cols, 4, sharp=True)
    c.flat(line(ridge, 1, False), cols[-1], .4)


def board(c, x0, y0, x1, y1, cols=WOOD, seed=1, bevel=1.6, r=.8, across=False):
    """A plank with grain along its long side."""
    c.put(rect(x0, y0, x1, y1, r), cols, bevel, tex=.22, seed=seed, grain=(.6, 5) if across else (5, .6))


def bolt(pts, w=5):
    """Mask of a jagged lightning bolt that ends in a point."""
    return line(pts, [w * .75, w, w * .8, w * .5, 0], False)


def rays(c, x, y, r0, r1, n, w, col, a0=0, k=1.):
    for i in range(n):
        a = math.radians(a0) + 2 * math.pi * i / n; u = np.array([math.cos(a), math.sin(a)])
        c.flat(line([(x + u[0] * r0, y + u[1] * r0), (x + u[0] * r1, y + u[1] * r1)], [w, 0], False), col, .36, k)


# --- parts of the themed sets ----------------------------------------------
B_WILD = ramp('1a0f12 2e1714 4a2418 733820 a3552a cf8034 eeb25a f8e0a4')
B_EARTH = ramp('14100f 231b1a 382b25 544135 7a6045 a5835a cfae7a ecd8a8')
B_FOREST = ramp('0c1614 14261c 1f3b25 2f572f 477a3a 6fa24a a7d65b e8f2c2')
B_RITUAL = ramp('0c1015 141a26 211f38 35284e 4d3766 4a6480 55a29c 7fe0c3')
TIGER = ramp('4a1a18 8a3a1c c9641f f08f30 ffbd62 ffe6b0')
FUR = ramp('1f1216 3c2220 5f3626 85502f ad7340 d9a56a')
GHOST = ramp('1c5560 38958f 7fe0c3 b8f5e0 e8fff6 ffffff')
CLAY = ramp('3a1a1a 6a3026 98503a c27a54 dfa67a f7d8ae')
CROC = ramp('142a20 25462a 3f6b34 669140 97b757 d3dc90')
CLAW = ramp('6b5a48 b09a78 e6d4a8 fff6dc ffffff')


def paw(c, cols=TIGER, claws=0.):
    """A tiger's paw reaching down, wrist at the origin, toes at y = 18."""
    c.put(blob((-9, -44), (9, -44), (9, -8), (11.6, 3), (11, 13), (0, 15), (-11, 13), (-11.6, 3), (-9, -8)), cols, 7)
    for y, w in ((-28, 7), (-20, 6), (-12, 6.6), (-4, 6), (3.6, 5)):
        for s in (-1, 1):
            yy = y + (1.6 if s > 0 else 0); c.flat(blob((s * 11.6, yy - 1.8), (s * 5, yy - .6), (s * (11 - w * 1.3), yy + 2), (s * 6, yy + 1.8), (s * 11.6, yy + 1.8)), '2a0f16', .42)
    pale = ramp('6a3420 b06a38 ecb270 ffdfa8 fff6dc')
    if claws:
        for x in (-9.4, -3.2, 3.2, 9.4): c.put(blob((x - 2, 15), (x + 2, 15), (x + 1.5, 19 + claws * .6), (x - 1.6, 20 + claws), (x - 1.6, 20 + claws), (x - 1.9, 18)), CLAW, 1.6)
    for x, y in ((-9.6, 12.4), (9.6, 12.4), (-3.3, 14.4), (3.3, 14.4)): c.put(ell(x, y, 3.7, 4.8), pale, 3.2)


def wolf(c, cols, eye_col='ffd271', mouth='7a1424'):
    """Head in profile, muzzle to the right, origin between the ears and the jaw."""
    c.put(blob((6, 5), (13, 9), (15, 10.6), (13, 12.6), (5, 12), (-3, 13), (-6, 6)), cols, 3, v=-.1)
    c.flat(poly((4, 4), (15, 3), (13, 10), (5, 9)), mouth)
    c.put(poly((-9, -2), (-13, -17), (-1, -8)), cols, 3, v=-.12)
    c.put(blob((-13, 2), (-8, -7), (-1, -9.6), (5, -7), (9, -3.6), (18, -2.6), (20.6, -.4), (19.6, 3), (12, 4.6), (5, 5.6), (0, 11), (-9, 14)), cols, 5)
    c.put(poly((-7, -5), (-7, -20), (2, -8)), cols, 3)
    c.flat(ell(19.4, -1, 2, 1.8), INK)
    c.flat(line([(1, -2), (5, -.4)], [1.4, 2.2]), INK); c.flat(ell(4, -1.2, 1), eye_col, .3)
    for x in (16, 10.5): c.flat(poly((x - 1.2, 3), (x + 1.4, 3), (x, 7)), 'fff6dc', .4)


def rock(c, x, y, r, cols=STONE, seed=1, tex=.14, v=0.):
    g = np.random.default_rng(seed); n = 8; a0 = g.uniform(0, 1)
    p = [(x + r * g.uniform(.82, 1.08) * math.cos((i + a0) * 2 * math.pi / n), y + r * g.uniform(.76, 1.0) * math.sin((i + a0) * 2 * math.pi / n)) for i in range(n)]
    m = poly(*p); c.put(m, cols, r * .55, sharp=True, tex=tex, seed=seed, v=v)
    if r > 5:
        q = [(x + (a - x) * .45, y + (b - y) * .45) for a, b in p]
        c.flat(line([p[1], q[1], q[4], p[5]], .9, False) & grow(m, -1), cols[1], .38)
        c.flat(line([(q[6][0], q[6][1]), (q[7][0], q[7][1]), (q[0][0], q[0][1])], 1.1, False), cols[-1], .4)
    return m


def box(c, w, h, d, cols, tex=.14, seed=2, dx=.6, dy=-.5):
    """Block seen from the front with its top and right side; front face centred on the origin."""
    a, b, e, f = -w / 2, w / 2, -h / 2, h / 2; u, t = d * dx, d * dy
    c.put(poly((a, e), (a + u, e + t), (b + u, e + t), (b, e)), cols, 1.2, sharp=True, v=.24, k=.6, tex=tex, seed=seed)
    c.put(poly((b, e), (b + u, e + t), (b + u, f + t), (b, f)), cols, 1.2, sharp=True, v=.05, k=.6, tex=tex, seed=seed + 1)
    c.put(poly((a, e), (b, e), (b, f), (a, f)), cols, 1.6, sharp=True, v=-.10, k=.8, tex=tex, seed=seed + 2)


def petal(w, L, tip=.5):
    """Mask of a petal pointing up from the origin."""
    return blob((0, 0), (-w * .34, -L * .3), (-w * .5, -L * .66), (-w * .22, -L * .95), (0, -L * (1 - .06 * tip)), (w * .22, -L * .95), (w * .5, -L * .66), (w * .34, -L * .3))


def thorn(c, x, y, a, L=5, w=3.6, cols=GREEN):
    with at(x, y, a): c.put(poly((-w / 2, .6), (w * .1, -L), (w / 2, .6)), cols, 1.4, sharp=True, v=.1)


def wisp(c, r=9, cols=GHOST, tail=1.2, lean=0., halo='7fe0c3', hk=.6, mouth=False):
    """A small ghost light with two dark eyes, its body at the origin."""
    m = blob((r, 0), (r * .74, r * .74), (0, r), (-r * .74, r * .74), (-r, 0), (-r * .8, -r * .7), (-r * .3 + lean * r * .5, -r * 1.25), (lean * r, -r * (1 + tail)), (lean * r, -r * (1 + tail)),
             (r * .34 + lean * r * .4, -r * 1.1), (r * .84, -r * .62))
    c.fire(m, cols, r * .22, halo=halo, hr=r * .8, hk=hk)
    for s in (-1, 1): c.flat(ell(s * r * .38, r * .02, max(r * .17, .9), max(r * .27, 1.3)), '10262c', .42)
    if mouth: c.flat(ell(0, r * .52, r * .16, r * .14), '10262c', .4)
    return m


def hand_mask():
    """Mask of a flat open hand, about 22 wide and 30 high, palm at the origin."""
    m = blob((-8, -2), (0, -3), (8, -2), (8, 5), (5, 11), (-5, 11), (-8, 5))
    for x, top, l in ((-6.3, -11, -2.4), (-2.1, -15, -.6), (2.3, -14.4, .8), (6.4, -10.6, 2.6)): m |= line([(x, 2), (x + l, top)], 3.6)
    return m | line([(5, 7), (11, 1), (13, -3)], [5, 4.4, 3.6])


def bone(c, p, q, w=3, cols=BONE, knob=1.45):
    p, q = np.array(p, float), np.array(q, float)
    c.put(line([p, q], [w, w * .8, w], False) | ell(*p, w * knob / 2) | ell(*q, w * knob / 2), cols, w * .6)


B_FROST = ramp('0a1020 101c36 17304f 1f4a74 3272a8 5aa9e6 94d4f7 d8f6ff')
B_SHADOW = ramp('0b0915 151127 1f1937 2e2654 463a86 6d5bd0 a79cec dcd8fa')
ICE = ramp('16305a 2a63a6 5aa9e6 94d6fb cdf2ff ffffff')
SNOW = ramp('3f6fa8 74a8d8 aed6f2 dcf2fc ffffff')
SHADE = ramp('120f20 2a2340 463a78 6d5bd0 a59af0 e8e5ff')
NIGHT = ramp('0c0a16 1a1630 2a2340 463a78 7a6cc8 c9c4f0')
VIOLET = ramp('2a1a50 4a34a0 6d5bd0 9a8af0 c9c4f0 ffffff')


def snowflake(c, x, y, r, col='ffffff', w=1.1, a0=0, branch=True):
    m = np.zeros((W, W), bool)
    for i in range(6):
        with at(x, y, a0 + i * 60):
            m |= line([(0, 0), (0, -r)], w, False)
            if branch and r > 4: m |= line([(-r * .3, -r * .92), (0, -r * .56), (r * .3, -r * .92)], w * .9, False)
    c.flat(m, col, .36)
    return m


def dissolve(m, seed, x0, y0, x1, y1, grain=.9):
    """Lets a mask fall apart into pixels from (x0, y0), whole, to (x1, y1), gone."""
    d = np.array([x1 - x0, y1 - y0], float); t = ((X - x0) * d[0] + (Y - y0) * d[1]) / (d @ d)
    keep = np.random.default_rng(seed).random((M, M)) * grain + (1 - grain) / 2 > t
    return m & np.kron(keep, np.ones((CELL, CELL), bool))


def mitten(c, cols=RED, cuff=None):
    """Palm up, thumb to the right, wrist at the bottom."""
    c.put(blob((-9, -8), (0, -11), (9, -8), (10, 2), (6, 11), (-6, 11), (-10, 2)), cols, 5)
    c.put(line([(7, 5), (13, 0), (14, -5)], [7, 7, 6]), cols, 3.4)
    c.put(rect(-8.4, 9, 8.4, 16, 3), cuff or SNOW, 3)


def man(cx=0, stride=0, arm=0):
    """Mask of a small standing or running man, feet at the origin, 20 high."""
    m = ell(cx + stride * .8, -17.6, 2.7, 2.9) | line([(cx + stride * .6, -14), (cx, -7)], [5.6, 4.6], False)
    m |= line([(cx, -8), (cx + 1.6 + stride * 2.4, -4), (cx + 1.8 + stride * 1.4, 0)], [3, 2.6, 2.2], False)
    m |= line([(cx, -8), (cx - 1.6 - stride * 1.4, -4), (cx - 1.8 - stride * 4, -.4 - stride * 1.6)], [3, 2.6, 2.2], False)
    m |= line([(cx + stride * .6 - 1, -13), (cx - 3.6, -9.6), (cx - 2.6 - stride * 1.8, -7)], [2.4, 2.2, 2], False)
    m |= line([(cx + stride * .6 + 1, -13), (cx + 3.8, -10 - arm), (cx + 3.4 + stride * 2, -8 - arm * 3)], [2.4, 2.2, 2], False)
    return m


B_ILLUSION = ramp('120f28 1e1a42 37306b 584a96 8a66bc c488d8 f5b0e6 ffe9f6')
B_STORM = ramp('0a0d1e 121832 1b2447 2c3a72 4655ac 6c7bff a5b4ff e8f0ff')
PRISM = ramp('37306b 5a6fb0 8fe8ff c8f6ff ffffff')
RAINBOW = ramp('ff5a7a ff9a4a ffe75a 7be878 5ad8ff 8a8aff e07aff')
E_BOLT = ramp('6c7bff ffe74a fff8b0 ffffff')
CLOUD = ramp('2c3a72 4e5fa8 8a9ae0 c4cff8 ffffff')


def hero(c, stride=1., cols=None):
    """The hero of the game as a small figure looking right, feet at the origin, 30 high.
    cols: ramps for skin, hair, tunic, scarf and trousers."""
    skin, hair, tunic, scarf, legs = cols or (SKIN, ramp('2a1210 54281c 8a4a2a b8703c'), BLUE, RED, BROWN)
    k = stride
    c.put(line([(-1, -10), (-3 - 2 * k, -6), (-3 - 6 * k, -2 - 2 * k)], [5, 4.6, 4.4]), legs, 2, v=-.12)
    c.put(line([(1, -10), (3 + 2.6 * k, -6), (3 + 2.4 * k, -1)], [5, 4.6, 4.4]), legs, 2)
    c.put(line([(3 + 2 * k, -.6), (6.4 + 2.4 * k, -.6)], 3), legs, 1.4, v=-.1)
    c.put(blob((-4.6, -17), (4.4, -17), (5, -9), (-4.6, -9)), tunic, 3.4)
    c.put(line([(-2, -16), (-9, -16), (-14, -12.6)], [4, 4.4, 1.6]), scarf, 2)
    c.put(line([(0, -15.4), (3, -12), (7, -12.6 - k)], [4, 3.6, 3.4]), tunic, 1.8, v=.08); c.put(ell(7.6, -13 - k, 2), skin, 1.6)
    c.put(ell(1, -22, 6, 5.8), skin, 4)
    c.put(blob((-6, -19), (-7, -25), (-3, -30), (3, -30.4), (8, -27.6), (7.6, -24.6), (2, -25), (0, -22), (-1.6, -18.6)), hair, 3)
    c.flat(rect(4, -23, 5.4, -20.4), INK, .4)
    c.put(line([(-3, -16.6), (4, -16.4)], 3.4), scarf, 1.6)


def ghosted(c, draw, alpha, tint=None, k=.5):
    """Paints with draw(), but see-through."""
    a, g = c.a.copy(), c.fig.copy(); c.fig[:] = False; draw(); n = c.a.copy(); m = wider(c.fig)
    if tint: n = n * (1 - k) + np.array(hx(tint)) * k * (.35 + n.mean(-1, keepdims=True) / 255)
    c.a = np.where(m[..., None], a * (1 - alpha) + n * alpha, a); c.fig = g | m


def cup(c, cols, liquid=None):
    """Teacup, the rim's centre at the origin, 28 wide, 15 high."""
    c.put(line([(12, 2), (19, 1.6), (18.6, 7.4), (10, 9.4)], 3), cols, 1.6)
    c.put(blob((-14, 0), (-12, 8), (-6, 14), (0, 15), (6, 14), (12, 8), (14, 0)), cols, 7)
    c.put(ell(0, 0, 14, 3.8), cols, 1.6, v=.1)
    if liquid: c.put(ell(0, .4, 11.4, 2.4), liquid, 2)




B_CLOCK = ramp('0e151b 17232c 22343f 2f4858 4c6a74 7f8f80 c2b27c f5ebd0')
B_MESMER = ramp('14071f 240c34 3a1550 5c2480 8a3ab8 b96be6 e8a2ee fbe2fb')
B_NEON = ramp('0a0917 14122b 1e1c44 2c2a68 4a2f88 a02c90 ff2e93 ff8ac4')
BRASS = ramp('3a2016 6e4322 a8712e d9a441 f5cf78 fff4cf')
HOT = ramp('8a3414 d9642a ff9c3a ffcf62 fff0b0 ffffff')
RIBBON = ramp('3a1550 6a2596 b455e6 dc8cf8 ffc4ea fff0fa')
E_VIOLET = ramp('6a2596 b455e6 e8a2ee ffe0fa ffffff')
PALE = ramp('5a3a78 9a80b8 cfc0e2 f0e8fa ffffff')
DARKM = ramp('0c0b1a 1e1c38 353358 565680 8a8ab0 c8c8e4')
E_CYAN = ramp('0a7a8a 19f0e0 a0fff4 ffffff')
E_NEON = ramp('a01460 ff2e93 ff8ac4 ffe0f0')


def key(c, turn=1., cols=BRASS):
    """Winding key, its shaft ends at the origin; turn is how wide the wings look."""
    c.put(rect(-1.6, -9, 1.6, 2), cols, 1.4)
    for s in (-1, 1): c.put(ell(s * 5.4 * turn, -10, 4.6 * max(turn, .5), 4.2) & ~ell(s * 5.6 * turn, -10, 1.7 * turn, 1.6), cols, 1.8)
    c.put(rect(-2, -12, 2, -7.6, 1), cols, 1.4)


def coil(c, y0, y1, turns, w, wire, cols=BRASS, x=24, bend=0.):
    """Upright coil spring between y0 and y1."""
    p = (y1 - y0) / turns; X0 = lambda y: x + bend * math.sin((y - y0) / (y1 - y0) * math.pi)
    for i in range(turns + 1): # the far side first
        y = y0 + i * p
        if i < turns: c.put(line([(X0(y) + w, y + p * .5), (X0(y), y + p * .55), (X0(y) - w, y + p)], wire * .9), cols, wire * .4, v=-.32)
    for i in range(turns + 1):
        y = y0 + i * p; c.put(line([(X0(y) - w, y), (X0(y), y + p * .42 + wire * .25), (X0(y) + w, y + p * .5)], wire), cols, wire * .5, v=.05)


def brain(c, cols):
    """Seen from the side, about 30 wide, centre at the origin."""
    m = blob((-15, 2), (-14, -7), (-7, -12), (2, -13), (11, -9), (15.4, -1), (13, 6), (6, 8), (-4, 9), (-12, 8))
    c.put(blob((3, 6), (9, 5), (8, 13), (3, 14)), cols, 2.4, v=-.14); c.put(ell(9.4, 7.6, 5.4, 3.8), cols, 3, v=-.08)
    c.put(m, cols, 7)
    for p in ([(-13, 1), (-8, -2), (-9, -7), (-4, -8)], [(-8, 7), (-4, 3), (-5, -2), (0, -4), (-1, -10)], [(-4, 3), (2, 4), (6, 1)], [(3, -12), (4, -7), (9, -5), (8, 0), (13, 2)], [(0, -4), (4, -2)]):
        c.flat(line(p, 1.7) & m, cols[1], .4); c.flat(line([(a + .4, b + 1.3) for a, b in p], 1) & m, cols[-2], .5)
    return m


def chip_grid(c, k=.12):
    """Faint scan lines and circuit traces for the Neon backgrounds."""
    y, x = np.arange(M) % (4 * F) < 1, np.arange(M) % (12 * F) < 1
    c.a[y] = c.a[y] * (1 - k) + np.array([25, 240, 224]) * k * .6
    c.a[:, x] = c.a[:, x] * (1 - k) + np.array([255, 46, 147]) * k


def split_light(c, mask, d=1.4):
    """Cyan edge on the left, pink edge on the right, as on a badly tuned screen."""
    q = int(d * SS); c.flat(np.roll(mask, -q, 1), '19f0e0', .45); c.flat(np.roll(mask, q, 1), 'ff2e93', .45); c.fig[:] = False
