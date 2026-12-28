"""Paints The Long Queue, where everybody lets everybody go first: python3 art/scene_pass.py [place] [layer]

passroad   a road over a pass with tents, washing and tea, all of it in one line that ends at an open tunnel
passback   the same line from behind the tents, for whoever pushes past
Both have three far layers: the tunnel grows with every place one moves up (_far, _far2 and _far3 as passroad_far, passroad2_far, passroad3_far)."""
import sys
import numpy as np
import scene_even as even, scene_house as house, scene_low as low
from clock import drum
from evenfield import EVEN, clipped, flower
from picnic import R
from raster import bezier, hexc, lerp, rot, slab
from scene import C, W, blur, clamp, noise, ramp
from scene_even import box
from scene_low import H, XX, YY, finish, glow, sky

low.SCRIPT = 'scene_pass.py'
low.SEA = low.SEA | {'canvas': EVEN['bloom'], 'sand': (R('6c5038', 'a88458', 'd8b880', 'f4dca8', 'fff8dc'), .1, .04), 'sage': (R('3c5458', '64888c', '94b8b0', 'c8e0d0', 'f4fff4'), .1, .04)}
MOUTH = (360, 214)                                              # where the way into the mountain begins


# ---------------------------------------------------------------- what is far away

def mountain(img, base, peaks, dark, mid, lite, snow, seed, haze=0., hc='e4e4ec'):
    """Few large faces, half of them in the sun."""
    x = XX[0]; top = np.full(W, 999.); n = noise(H, W, 26, 3, seed)
    for px, py, s in peaks: top = np.minimum(top, py + np.abs(x - px) * s + 5 * (noise(1, W, 14, 3, seed + 1)[0] - .5) * 2)
    best = np.argmin([py + np.abs(x - px) * s for px, py, s in peaks], 0); px = np.array([q[0] for q in peaks])[best]; sun = (x[None] - px[None] + 26 * (n - .5) + (YY - top[None]) * .22) < 0
    m = (YY > top[None]) & (YY < base); d = clamp((YY - top[None]) / 120); col = np.where(sun[..., None], C(lite) * (1 - d[..., None]) + C(mid) * d[..., None], C(mid) * (1 - d[..., None]) * .92 + C(dark) * d[..., None] + C(mid) * d[..., None] * .06); w = m & ((YY - top[None]) < 17 + 16 * n) & (top[None] < 96); col = np.where((w & sun)[..., None], C(snow), np.where(w[..., None], C(snow) * .84, col)); img[m] = (col * (1 - haze) + C(hc) * haze)[m]


def tunnel(img, k, at=MOUTH, xx=XX, yy=YY):
    """A round mouth of cut stone with a door that stands open. k: how near it is by now."""
    x, y = at; X, Y = (xx - x) / k, (yy - y) / k; arch = lambda r, h: np.where(Y > -h, np.abs(X) < r, np.hypot(X, Y + h) < r) & (Y < 0)
    q = np.where(Y > -34, np.abs(X), np.hypot(X, Y + 34)); a = np.where(Y > -34, Y / 11, np.arctan2(X, -(Y + 34)) * 3.2); m = arch(39, 34); img[m] = C('b8a898'); m2 = m & (q > 29); st = (np.floor(a) % 2)[..., None]; img[m2] = (C('e4d4b8') * (.92 + .10 * st))[m2]; m3 = m2 & ((np.abs(a - np.round(a)) < .06) | (q < 30.2)); img[m3] = C('8c7c80'); img[arch(40.6, 34) & ~m] = C('6c6078')
    m = arch(29, 34); img[m] = ramp(clamp(q / 29), [(0, '141830'), (.7, '242848'), (1, '383c60')])[m]; far = np.hypot(X, (Y + 24)) < 3.4; img[far] = C('fff8dc')                       # and at its other end it is day
    for s in (-1, 1):                                                                                                                                       # both wings are open as far as they go
        u = s * X; m = (u > 29) & (u < 47) & (Y < 0) & (Y > -52 + (u - 29) * .5); img[m] = (C('74bcac') * np.where(s < 0, 1.06, .86) * (1 - .1 * (np.floor(u / 4.5) % 2))[..., None])[m]; m &= (np.abs(Y + 14) < 1.8) | (np.abs(Y + 38) < 1.8) | (u > 45.4); img[m] = C('3c8480'); m = (np.abs(u - 42) < 1.6) & (np.abs(Y + 24) < 1.6); img[m] = C('fcdc6c')
    m = (np.abs(X) < 5) & (np.abs(Y + 69) < 4.6); img[m] = C('fcdc6c')


def crowd(img, pts, seed=1, back=False):
    """People from very far: a coat, a head, now and then a hat. They stand well, there is no hurry."""
    r = np.random.default_rng(seed); coats = ('3c8480', '7458ac', 'c89030', '4c6c9c', 'e8dcc8', '6c9c5c', 'a88cd8'); skins = ('f0c8a0', 'c89068', '8c5c44', 'e4b088')
    for i, (x, y, k) in enumerate(pts):
        h = r.uniform(.86, 1.12) * k; c = coats[r.integers(7)]; m = (np.hypot((XX - x) / (4.6 * h), (YY - y + 7 * h) / (8.4 * h)) < 1) & (YY < y); img[m] = C(c); m &= XX < x - 1.4 * h; img[m] = C(c) * 1.16; m = np.hypot(XX - x, YY - y + 17.4 * h) < 3.6 * h; img[m] = C(skins[r.integers(4)])
        t = r.integers(6)
        if t == 0: box(img, x - 6 * h, y - 20.6 * h, x + 6 * h, y - 19.2 * h, 'e0b454'); box(img, x - 3.4 * h, y - 24 * h, x + 3.4 * h, y - 20 * h, 'f8dc84')
        elif t < 4: m = (np.hypot(XX - x, YY - y + 18.6 * h) < 3.9 * h) & (YY < y - 18.4 * h); img[m] = C(('4c3440', 'c4b8b8', '7c5438')[t - 1])


def camp(img, x, y, k, col):
    """A tent from afar."""
    X, Y = (XX - x) / k, (YY - y) / k; m = (Y < 0) & (np.abs(X) < 15 + Y * .62) & (Y > -22); img[m] = np.where((X < 3)[..., None], C(col), C(col) * .82)[m]; m &= np.abs(X + 3) < -Y * .0 + 4 + Y * .2; img[m] = C('4c4460')


def hills(k):
    """The sky, the mountains and the meadow beside the road, without anybody."""
    img = sky((0, '88b4dc'), (.35, 'b8d4e4'), (.6, 'f0e4d8'), (.8, 'fcf0d4'), (1, 'dcd0c0')); r = np.random.default_rng(3)
    for x, y, s in ((96, 54, 1.), (610, 40, 1.2)):
        for d, h in ((-30, 8), (-12, 14), (8, 17), (26, 10)): m = (np.hypot((XX - x - d * s) / (19 * s), (YY - y) / (h * s)) < 1) & (YY < y + 3); img[m] = C('fffaf4')
    mountain(img, 230, ((80, 84, .55), (250, 66, .62), (500, 58, .6), (668, 92, .5)), '8c98b4', 'a8b4c8', 'd0d8e0', 'fcfcff', 5, .30)
    g = 34 + 26 * (k - .5); mountain(img, 236, ((360, 150 - 112 * k, .55 + .12 * (1 - k)), (150, 186 - 14 * k, .32), (590, 180 - 14 * k, .32)), '6c6c88', '9c94a0', 'd0c0b4', 'fcf8f4', 11)
    n = noise(H, W, 5, 2, 8)
    for side in (-1, 1):                                                                                                                                 # green shoulders left and right of the road
        top = 214 - 24 * clamp((side * (XX - 360) - 60 - 40 * k) / 220) ** .8; m = (YY > top) & (side * (XX - 360) > 46 * k + 8); img[m] = ((C('84ac7c') + (C('b8d094') - C('84ac7c')) * clamp(1 - (YY - top) / 14)[..., None]) * (.94 + .12 * n)[..., None])[m]
    m = YY > 213; img[m] = ((C('d8c4a0')) * (.94 + .1 * n)[..., None])[m]
    return img


def pass_far(name, k, back=False):
    img = hills(k); tunnel(img, k); glow(img, MOUTH[0], MOUTH[1] - 24 * k, 26 * k, 'fff4d0', .16)
    # the line: it comes from the left, in one row, up to the door
    L = [(MOUTH[0] - 20 * k - 10 - i * (18 + .5 * i) , 217 + min(i * .55, 9), .72 * k ** .6 + .46 + i * .02) for i in range(24)]
    if back: L = [(720 - x, y, s) for x, y, s in L]
    s_ = 1 if not back else -1
    for x, y, q, c in ((250, 213, .9, 'b4e4d0'), (196, 214, 1.1, 'f8ecc4'), (128, 216, 1.3, 'd4c0f4'), (52, 218, 1.6, 'b4e4d0')): camp(img, x if not back else 720 - x, y, q, c)
    crowd(img, L[::-1], 4); img_ = img; glow(img, 360, 120, 200, 'fff4d0', .12); finish(img_, name, .7, .16)


def far_passroad(): [pass_far('passroad' + n, k) for n, k in (('', .42), ('2', .78), ('3', 1.25))]
def far_passback(): [pass_far('passback' + n, k, True) for n, k in (('', .42), ('2', .78), ('3', 1.25))]


# ---------------------------------------------------------------- what stands there

def tent(mat, seed=1, back=False):
    """Somebody has lived in it for a while: a mat, slippers, a lamp."""
    def paint(c):
        A, B_ = np.array([0, 44., 14]), np.array([0, 44., -22])
        for s in (-1, 1): c.poly([A, B_, (30 * s, 0, -24), (30 * s, 0, 18)], mat, normal=(.7 * s, .7, .2))
        if back: c.poly([A + (0, 0, .4), (-30, 0, 18), (30, 0, 18)], mat, normal=(0, .3, 1)); c.tube([(0, 43, 15), (0, 1, 19)], [.7], 'trunk'); c.hull((9, 12, 18.6), slab(6, 6, .5, .4), 'honey')
        else:
            c.poly([(0, 40, 4), (-22, 0, 4), (22, 0, 4)], 'plum', normal=(0, .2, 1))
            for s in (-1, 1): c.poly([A, (30 * s, 0, 18), (13 * s, 0, 20), (6 * s, 18, 18)], mat, normal=(.5 * s, .3, 1)); c.tube([(6 * s, 18, 19), (9 * s, 17, 20)], [1.3], 'honey')
            c.hull((0, .8, 20), slab(12, .8, 7), 'honey'); [c.blob((x, 2.4, 22), (1.8, 1.4, 3.4), 'lilac') for x in (-3, 2)]; c.blob((0, 30, 8), (2.8, 3.4, 2.8), 'lampy')
        c.tube([A, B_], [1.4], 'trunk'); c.tube([A, A + (0, 6, 2)], [1.4], 'trunk'); c.blob(A + (0, 7, 2), 2, 'honey'); [c.tube([(0, 44, 14), (38 * s, 0, 24)], [.5], 'canvas') for s in (-1, 1)]
    return 86, 60, 20, 8, paint, (90, 70, 30) if not back else None


def teatime():
    """A low table with a large pot, and one cup more than there are chairs."""
    def paint(c):
        c.hull((0, 17, 0), drum(1.4, 19, 24), 'trunk'); [c.tube([(13 * s, 16, 3), (15 * s, 0, 4)], [1.5], 'trunk') for s in (-1, 1)]; c.blob((-3, 26, 2), (8, 7, 7), 'mintp'); c.hull((-3, 33, 2), drum(1, 4, 14), 'honey'); c.blob((-3, 35, 2), 1.6, 'honey'); c.tube(bezier([(-10, 24, 3), (-16, 26, 4), (-17, 32, 4)], 7), [2, 1.2], 'mintp'); c.tube(bezier([(4, 30, 2), (11, 30, 2), (10, 22, 2), (4, 22, 2)], 9), [1.1], 'honey')
        [c.hull((x, 21, z), drum(2.6, 3, 14, 3.4), 'bloom') for x, z in ((10, 8), (14, -2), (-13, 9))]
        for s in (-1, 1): c.hull((29 * s, 9, 2), slab(6, 1.6, 6, .8), 'lilac'); [c.tube([(29 * s + d, 8, 5), (29 * s - d, 0, 5)], [1.2], 'trunk') for d in (-5, 5)]
    return 82, 46, 16, 6, paint, None


def game():
    """A board for two. It has been nobody's turn since spring."""
    def paint(c):
        c.hull((0, 14, 0), slab(15, 1.4, 12, .5), 'honey'); [c.hull((-10.5 + 7 * i, 15.8, -7.5 + 5 * j), slab(3.4, .5, 2.4), ('bloom', 'mintp')[(i + j) % 2]) for i in range(4) for j in range(4)]; [c.tube([(12 * s, 13, 6), (12 * s, 0, 6)], [1.6], 'trunk') for s in (-1, 1)]
        for x, z, m in ((-10, -7, 'plum'), (-3, 3, 'plum'), (4, -2, 'bloom'), (11, 7, 'bloom')): c.hull((x, 19, z), drum(2.4, 1, 10, 2.2), m); c.blob((x, 22.6, z), 1.8, m)
        for s in (-1, 1): c.hull((25 * s, 6, 3), slab(6, 6, 6, 1), 'trunk'); c.blob((25 * s, 13, 3), (6.4, 2, 6.4), 'sage')
    return 74, 38, 16, 6, paint, None


def stall():
    """The market is one stall long, and it moves up with the line on its own wheels."""
    def paint(c):
        c.hull((0, 14, 0), slab(27, 9, 9, .8), 'trunk'); c.hull((0, 14, 9.4), slab(25, 6.4, .6), 'sage'); c.hull((0, 24, 2), slab(29, 1.4, 12, .5), 'honey'); [c.tube([(26 * s, 24, 0), (26 * s, 62, 0)], [1.5], 'trunk') for s in (-1, 1)]; [low.house.ring(c, np.array([17. * s, 7, 11]), (1, 0, 0), (0, 1, 0), 6, 1.4, 'trunk', 21) if hasattr(low, 'house') else c.hull((17 * s, 7, 11), rot_disc(), 'trunk', R=rot('y', 90)) for s in (-1, 1)]
        for i in range(6): x = -27.5 + 11 * i; m = ('canvas', 'mintp')[i % 2]; c.poly([(x - 5.5, 68, -4), (x + 5.5, 68, -4), (x + 5.5, 58, 16), (x - 5.5, 58, 16)], m, normal=(0, .8, .5)); c.hull((x, 56, 16), slab(5.4, 2.6, .6, .4), m); 
        for i, (x, m) in enumerate(((-19, 'tea2'), (-8, 'honey'), (4, 'lilac'), (17, 'tea2'))): c.hull((x, 27, 5), slab(4.6, 2, 5, .5), 'sand'); [c.blob((x + dx, 31, 5 + dz), 2.4, m) for dx, dz in ((-2, -2), (2.2, 0), (0, 3))]
    return 78, 78, 14, 6, paint, None


def rot_disc():
    from clock import disc
    return disc(1.6, 6.6, 20)


def rocks(seed, s=1.):
    from raster import crag
    def paint(c):
        g = np.random.default_rng(seed)
        for i, (x, r) in enumerate(((-13, 12), (8, 17), (25, 8))): c.hull((x * s, r * .6 * s, g.uniform(-3, 5)), crag(seed + i, r * s, r * .9 * s, r * .8 * s, 13), 'stone')
        clipped(c, (-22 * s, 5, 8), (8, 6, 6), 'box2', seed, n=12)
    return int(84 * s), int(44 * s), 16, 8, paint, None


def baskets():
    def paint(c):
        for x, h, m in ((-14, 11, 'sand'), (4, 15, 'sand')): c.hull((x, h / 2, 2), drum(h / 2, 8, 18, 9.4), m); c.hull((x, h, 2), drum(1.2, 10, 18), 'trunk'); c.blob((x, h + 2, 2), (8, 4, 8), 'canvas' if x < 0 else 'mintp')
        c.hull((22, 6, 3), slab(8, 6, 6, 1), 'lilac'); c.tube([(17, 12, 3), (22, 16, 3), (27, 12, 3)], [1.1], 'trunk')
    return 66, 34, 14, 6, paint, None


linen = even.linen
low.PLACES |= {
    'passroad': ('ecdcc4', 'dce0e4', '4c4c64', 'd0c8c4', [(rocks, 700, .92, 3, 1.2), (tent, 36, .86, 'mintp', 1), (stall, 634, .52), (tent, 128, .52, 'canvas', 2), (linen, 520, .40, 1), (teatime, 566, .60), (game, 676, .74)]),
    'passback': ('dcd4cc', 'd0d8e4', '444860', 'c4c4cc', [(tent, 44, .92, 'lilac', 1, True), (tent, 150, .58, 'mintp', 2, True), (linen, 232, .42, 1), (linen, 566, .46, 2), (rocks, 690, .96, 7, 1.3), (tent, 640, .62, 'canvas', 3, True), (baskets, 108, .70), (rocks, 14, .80, 4, .8)]),
}


# ---------------------------------------------------------------- floors

def floor_road(g, back=False):
    """A road that so many feet have made smooth. Beside it grows grass."""
    pick, u, v = g['pick'], g['u'], g['v']; n = g['fine']; img = pick(.40 + .2 * (n - .5) + .24 * g['pool'] + .22 * (g['big'] - .5), 'a08c80', 'b8a48c', 'd0bc9c', 'e4d4b0', 'f4e8cc'); r = np.random.default_rng(5)
    for i in range(46): x, y = r.uniform(-250, 250), 20 + 260 * r.random(); q = np.hypot(u - x, (v - y) * 1.3) / r.uniform(2, 5); m = q < 1; img[m] = C('f0e4cc' if i % 3 else '9c8c84')
    w = 74 + 8 * np.sin(u / 31) + 5 * np.sin(u / 13) - (26 if back else 0); m = np.abs(v - 156) > w; img[m] = even.grass(g, ('54785c', '6c9468', '8cb078', 'acc88c', 'ccdca8'), blooms=70)[m]; m = np.abs(np.abs(v - 156) - w) < 1.6; img[m] = C('8c8470'); return img


low.FLOORS |= dict(passroad=floor_road, passback=lambda g: floor_road(g, True))
low.FRONTS |= {p: house.front_garden for p in ('passroad', 'passback')}
low.NEAR |= dict(passroad=('54605c', '8ca07c'), passback=('4c5860', '7c9478'))
low.RAYS |= dict(passroad=('fff4d8', 90, -30, 50, 11), passback=('f4f4ff', 90, -30, 50, 11))
SHADE = dict(passroad='a89888', passback='94948c')
ALL = tuple(SHADE)


def ground(place): keep = low.PLACES[place]; low.PLACES[place] = (*keep[:2], SHADE[place], *keep[3:]); low.ground(place); low.PLACES[place] = keep


if __name__ == '__main__':
    a = sys.argv[1:]
    for p in [x for x in a if x in ALL] or ALL:
        for t in [x for x in a if x not in ALL] or ['far', 'mid', 'ground', 'near', 'rays']:
            if t == 'far': globals()['far_' + p]()
            elif t == 'ground': ground(p)
            else: getattr(low, t)(p)
