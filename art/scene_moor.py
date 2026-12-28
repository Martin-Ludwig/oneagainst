"""Paints the two ships on one line, high above the clouds, in the morning: python3 art/scene_moor.py [place] [layer]

gangway    the plank between them. gangway_ours and gangway_hers are the same sky once one of them pulls
herdeck    on the white ship: round, soft and wide, and the Tiebreaker lies over there
ourdeck    on the Tiebreaker: narrow, and everything has corners"""
import sys
import numpy as np
from PIL import Image
import agreeable, scene_low as low, ship
from clock import drum
from raster import bezier, hexc, lerp, rot, slab
from scene import C, W, blur, clamp, noise, over
from scene_even import box
from scene_low import H, XX, YY, finish, glow, sky
from gangway import GANG, rope

low.SCRIPT = 'scene_moor.py'
low.SEA = GANG | {k: v for k, v in agreeable.MATS.items() if k in ('milk', 'milk2', 'satin', 'satin2', 'peach', 'bush', 'halo')} | low.SEA


# ---------------------------------------------------------------- what is far away

def morning(): return sky((0, '3c74b8'), (.28, '6ca4d4'), (.5, 'a0c8e0'), (.66, 'f0dcc0'), (.76, 'fce8b8'), (1, 'd0b8c0'))


def bank(img, y, high, col, lite, seed, size=60):
    """A row of clouds, round above and flat below."""
    r = np.random.default_rng(seed); m = np.zeros(XX.shape, bool); l = m.copy(); x = -40
    while x < W + 60: k = r.uniform(.5, 1.) * high; d = np.hypot((XX - x) / (k * 1.35), (YY - y) / k); m |= d < 1; l |= (np.hypot((XX - x + k * .16) / (k * 1.2), (YY - y - k * .2) / k) < .96) & (YY < y - k * .1); x += k * r.uniform(1., 1.7)
    m |= YY >= y; m &= YY < H; img[m] = C(col); up = m & ~np.roll(m, 5, 0); img[up] = C(lite)


def paste(img, im, x, y, wide, tilt=0., haze=.16):
    """A ship over there. x, y is its middle. Its pixels are as large as those of the sky."""
    im = Image.fromarray(np.asarray(im).astype(np.uint8)); k = wide / 2 / im.width; a = np.asarray(im).astype(np.float32); a[..., :3] *= a[..., 3:] / 255; im = Image.fromarray(np.uint8(a)); im = im.rotate(tilt, Image.BICUBIC, expand=True).resize((max(1, int(im.rotate(tilt, expand=True).width * k)), max(1, int(im.rotate(tilt, expand=True).height * k))), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32) / 255; al = a[..., 3:]; a = np.dstack([a[..., :3] / np.maximum(al, .02), al[..., 0] > .5]); a = np.kron(a, np.ones((2, 2, 1), np.float32)); h, w = a.shape[:2]; X, Y = int(x - w / 2) // 2 * 2, int(y - h / 2) // 2 * 2
    x0, y0, x1, y1 = max(X, 0), max(Y, 0), min(X + w, W), min(Y + h, H); q = a[y0 - Y:y1 - Y, x0 - X:x1 - X]; m = q[..., 3] > .5; t = img[y0:y1, x0:x1]; t[m] = (np.clip(q[..., :3], 0, 1) * (1 - haze) + C('a8c8e0') * haze)[m]


def ours(name=True): return ship.finish(ship.ship(ship.ALL, turn=0, name=name, legs=False))
def hers(mirror=True, lean=0., eyes=.45): im = agreeable.finish(agreeable.agreeable(lean=lean, eyes=eyes, legs=False, open_=False, mirror=mirror)); return im[:, ::-1] if mirror else im


def line(img, a, b, sag, r=1.6, col='6c4c34'):
    """The line between them, and one sees in it who pulls."""
    t = clamp((XX - a[0]) / (b[0] - a[0])); y = a[1] + (b[1] - a[1]) * t + sag * 4 * t * (1 - t); s = np.abs(np.gradient(y, axis=1)); m = (XX >= a[0]) & (XX <= b[0]) & (np.abs(YY - y) < r * np.sqrt(1 + s * s)); img[m] = C(col)


def far_gangway(name='gangway', pull=0):
    """pull: -1 our ship pulls, 1 hers does. The one that pulls leans away and has moved, the other one lies still."""
    img = morning(); glow(img, 372, 196, 130, 'fff4c0', .3); bank(img, 214, 26, 'dcdcec', 'f4f0f4', 5); a, b = pull < 0, pull > 0; x0, y0, x1, y1 = 172 - 12 * a, 84 - 8 * a, 560 + 10 * b, 84 - 10 * b
    line(img, (x0 + 74, y0 + 22), (x1 - 70 + 6 * b, y1 + 18 + 4 * b), 26 if not pull else 0); paste(img, ours(), x0, y0, 188, 13 * a); paste(img, hers(), x1, y1, 218, -13 * b)
    for q, x, y in ((a, x0 - 106, y0), (b, x1 + 118, y1)):                                                      # and what it leaves behind it while it pulls
        if q: [box(img, x - 9 - 5 * i, y - 14 + 15 * i, x + 9 - 5 * i, y - 11 + 15 * i, 'f4f8ff') for i in range(3)]
    bank(img, 236, 30, 'f0e4e4', 'fffaf0', 9); finish(img, name, .5, .10)


def far_herdeck():
    img = morning(); glow(img, 420, 190, 130, 'fff4c0', .3); bank(img, 214, 26, 'dcdcec', 'f4f0f4', 3); line(img, (-10, 40), (232, 104), 22); paste(img, ours(), 372, 88, 290, 0, .12); bank(img, 238, 26, 'f0e4e4', 'fffaf0', 7); finish(img, 'herdeck', .5, .22)


def far_ourdeck():
    img = morning(); glow(img, 320, 190, 130, 'fff4c0', .3); bank(img, 214, 26, 'dcdcec', 'f4f0f4', 8); line(img, (500, 116), (730, 50), 22); paste(img, hers(), 380, 82, 340, 0, .22); bank(img, 238, 26, 'f0e4e4', 'fffaf0', 4); finish(img, 'ourdeck', .5, .30)


# ---------------------------------------------------------------- what stands there

def bollard(round_):
    """What the line lies round. Ours has corners, hers has a cushion."""
    def paint(c):
        if round_: c.hull((0, 2, 0), drum(2, 14, 22), 'satin2'); c.hull((0, 13, 0), drum(10, 7, 20, 6), 'milk2'); c.blob((0, 25, 0), (12, 5, 12), 'satin'); c.blob((0, 30, 0), 1.8, 'honey')
        else: c.hull((0, 2, 0), slab(14, 2, 11, .6), 'dark'); c.hull((0, 14, 0), slab(6, 11, 6, .8), 'steel'); c.hull((0, 26, 0), slab(9, 2.4, 9, .8), 'steel'); [c.mark((x, 2.6, 11.2), -2) for x in (-11, 11)]
        for i in range(4): rope(c, [((8.6 if round_ else 9.4) * np.cos(t), 7 + 4.4 * i, (8.6 if round_ else 9.4) * np.sin(t)) for t in np.linspace(-.6, 3.8, 15)], 2.1)
        rope(c, bezier([(8, 20, 0), (18, 18, 4), (24, 4, 8), (30, 1.6, 6)], 9), 2.)
    return 70, 36, 18, 10, paint, None


def rail(round_):
    def paint(c):
        for x in (-27, 0, 27):
            if round_: c.hull((x, 13, 0), drum(13, 2.6, 14), 'milk2'); c.blob((x, 28, 0), 4, 'honey')
            else: c.hull((x, 14, 0), slab(1.8, 14, 1.8, .3), 'steel')
        if round_: [c.blob((x, 24, 0), (6.2, 4.4, 4.6), ('satin', 'satin2')[i % 2]) for i, x in enumerate(np.arange(-32, 33, 8))]
        else: [c.tube([(-32, y, 0), (32, y, 0)], [1.5], 'steel' if y > 20 else 'dark') for y in (27, 15)]
    return 72, 34, 8, 7, paint, None


def buffet(seed):
    """The nine jams, and a table that does not wobble."""
    def paint(c):
        c.hull((0, 2, 0), drum(2, 11, 20, 7), 'milk2'); c.hull((0, 11, 0), drum(9, 3.4, 14), 'milk2'); c.hull((0, 21, 0), drum(1.6, 24, 30), 'milk'); c.hull((0, 18, 0), drum(2, 22.6, 30), 'satin'); m = ('honey', 'plum', 'leaft', 'grape', 'peach', 'water', 'lilac', 'brass', 'mintp')
        for i in range(9): a = .35 + i * .305; c.hull((18 * np.cos(a), 25, 15 * np.sin(a)), drum(2.6, 2.6, 10), m[i] if m[i] in low.SEA else 'honey'); c.blob((18 * np.cos(a), 28, 15 * np.sin(a)), (2.8, 1.2, 2.8), 'creamp')
        c.hull((0, 24, -4), drum(1, 9, 16), 'milk'); [c.hull((x, 29, -4), slab(1.3, 5, 5, 1.4), 'crumbt') for x in (-6, -2, 2, 6)]
    return 60, 40, 14, 12, paint, None


def sofa(seed):
    def paint(c): [c.blob((x, 7, 0), (10, 7, 11), ('satin', 'satin2')[i % 2]) for i, x in enumerate((-17, 0, 17))]; [c.blob((x, 17, -8), (10, 9, 5), ('satin2', 'satin')[i % 2]) for i, x in enumerate((-17, 0, 17))]; c.blob((-15, 17, 1), (6.4, 6, 3), 'peach', R=rot('z', 20)); c.blob((14, 16, 1), (6.4, 6, 3), 'bloom', R=rot('z', -14))
    return 66, 34, 14, 10, paint, None


def shade(seed):
    """A sunshade like a cream bun."""
    def paint(c):
        c.hull((0, 2, 0), drum(2, 9, 18, 7), 'milk2'); c.tube([(0, 2, 0), (0, 66, 0)], [1.8], 'honey')
        for i, (y, r) in enumerate(((58, 25), (64, 20), (70, 13), (75, 6))): c.blob((0, y, 0), (r, 5.4, r), ('milk', 'milk2')[i % 2])
        [c.blob((23.4 * np.cos(a), 56, 23.4 * np.sin(a)), 3, 'satin') for a in np.arange(12) * .5236]
    return 64, 84, 14, 7, paint, None


def pipes(seed):
    """Ours are on deck, because there is no room for them below it."""
    def paint(c):
        c.tube(bezier([(-22, 0, 0), (-22, 26, 0), (-22, 34, 0), (-8, 34, 0), (6, 34, 0)], 12) + [(6, 34, 0), (6, 0, 0)], [4.4], 'orangep' if 'orangep' in low.SEA else 'brass'); c.tube([(20, 0, 2), (20, 22, 2), (30, 30, 2)], [6, 6, 8], 'steel')
        for y in (8, 20): c.hull((-22, y, 0), drum(1.4, 6, 12), 'steel'); c.hull((6, y, 0), drum(1.4, 6, 12), 'steel')
        c.hull((-8, 34, 5.4), slab(5, 5, 1.4, .6), 'steel')
    return 74, 44, 20, 9, paint, None


def crates(seed):
    def paint(c):
        for x, y, z, s, t in ((-10, 9, 0, 9, 0), (11, 8, 3, 8, 8), (-6, 25, 0, 7, -10)):
            q = rot('y', t); c.hull((x, y, z), slab(s, s, s, .6), 'wood', R=q); [c.hull(np.array([x, y, z]) + q @ np.array([0, d * s * .74, s + .3]), slab(s, 1.4, .5, .2), 'trunk', R=q) for d in (-1, 1)]
        c.tube([(18, 0, 10), (18, 13, 10)], [5.4], 'steel')
    return 58, 40, 24, 10, paint, None


def pot(seed):
    """The kettle on our side. There is nothing in it."""
    def paint(c):
        c.hull((0, 6, 0), drum(6, 11, 16), 'dark'); c.hull((0, 13, 0), drum(1, 13, 18), 'steel'); c.blob((0, 22, 0), (11, 9.4, 11), 'brass'); c.hull((0, 31, 0), drum(1, 5, 12), 'steel'); c.blob((0, 33.6, 0), 1.8, 'dark'); c.tube(bezier([(9, 21, 4), (17, 24, 7), (18, 31, 8)], 7), [2.8, 1.8], 'brass'); c.tube(bezier([(-8, 28, 0), (-8, 40, 0), (8, 40, 0), (8, 28, 0)], 9), [1.4], 'dark')
    return 46, 44, 18, 10, paint, None


low.PLACES |= {
    'gangway': ('b0c0d4', 'e0dce4', '343c60', 'c0c4d4', [(bollard, 40, .92, 0), (bollard, 684, .92, 1)]),
    'herdeck': ('c8c4cc', 'e0dce0', '3c3c5c', 'c4c0cc', [(shade, 44, .86, 1), (rail, 150, .40, 1), (rail, 250, .40, 1), (rail, 470, .40, 1), (rail, 570, .40, 1), (buffet, 132, .70, 1), (sofa, 600, .60, 1), (shade, 700, .70, 2)]),
    'ourdeck': ('98a0b8', 'ccd0dc', '282c4c', 'acb0c4', [(pipes, 44, .96, 1), (rail, 154, .44, 0), (rail, 262, .44, 0), (rail, 460, .44, 0), (rail, 568, .44, 0), (pot, 146, .66, 1), (crates, 596, .74, 1), (pipes, 692, .92, 2)]),
}


# ---------------------------------------------------------------- floors

def floor_plank(g):
    """One long plank, and on both sides of it only sky."""
    pick, u, v = g['pick'], g['u'], g['v']; n = noise(*v.shape, 40, 3, 5); img = pick(.3 + .5 * n + .3 * g['big'], 'c8c4d8', 'dcd8e4', 'ece4e8', 'f8f0ec', 'fffaf0'); a, b = 72, 178; m = (v > a) & (v < b); row = np.floor((v - a) / 26.5); col = np.floor(u / 96 + .5 * (row % 2)); t = np.random.default_rng(3).random((8, 90))[row.astype(int) % 8, col.astype(int) % 90]
    grain = noise(v.shape[0] * 3, v.shape[1], 7, 3, 8)[::3]; w = pick(.34 + .20 * t + .30 * (grain - .5) + .22 * g['pool'], '5c3c34', '80563c', 'a07448', 'c0945c', 'dcb880'); e = np.minimum((v - a) % 26.5, 26.5 - (v - a) % 26.5) < 1.1; w[e] = C('4c3030'); x = u / 96 + .5 * (row % 2); w[np.minimum(x % 1, 1 - x % 1) * 96 < .9] = C('4c3030')
    for s in (6, 90): w[(np.abs(u % 96 - s) < 1.3) & (np.abs((v - a) % 26.5 - 13) < 2)] = C('ecd8a8')
    img[m] = w[m]; m = (v > a - 7) & (v <= a); img[m] = C('4c2c34'); m = (v > b) & (v < b + 5); img[m] = C('e4c48c'); return img


def floor_soft(g):
    """Padded cloth in large lozenges, with a button wherever two seams meet. It is darker than she is, so that nobody gets lost on it."""
    pick, u, v = g['pick'], g['u'], g['v']; a, b = (u / 34 + v / 40) % 1, (u / 34 - v / 40) % 1; e = np.minimum(np.minimum(a, 1 - a), np.minimum(b, 1 - b)); img = pick(.30 + .7 * np.sqrt(e) + .10 * (g['fine'] - .5) + .16 * g['pool'], '3c6c7c', '5c949c', '7cb0b0', 'a0ccc0', 'c8e8d8'); img[e < .028] = C('3c6474'); q = np.maximum(np.minimum(a, 1 - a), np.minimum(b, 1 - b)) < .07; img[q] = C('f0cc80')
    m = v > 236; img[m] = pick(.5 + .3 * g['fine'], 'b8a4b0', 'd8c8c8', 'f0e0d0')[m]; return img


def floor_plates(g):
    """Plates of steel with rivets, and a yellow line that one had better not cross."""
    pick, u, v = g['pick'], g['u'], g['v']; row = np.floor(v / 38); a = u / 52 + .5 * (row % 2); t = np.random.default_rng(3).random((60, 90))[row.astype(int) % 60, np.floor(a).astype(int) % 90]; img = pick(.30 + .22 * t + .16 * (g['fine'] - .5) + .20 * g['pool'], '343c58', '4c5878', '6c7c98', '90a0b4', 'b8c8d0'); x, y = np.minimum(a % 1, 1 - a % 1) * 52, np.minimum(v % 38, 38 - v % 38); img[(x < .9) | (y < 1.3)] = C('2c304c')
    img[(np.abs(x - 4) < 1.) & (np.abs(y - 6) < 1.8)] = C('c8d4dc'); w = (u * .8 + v * 1.2 + 60 * t) % 9 < 1.4; m = w & (x > 9) & (y > 8) & (t > .45) & (np.abs(u) < 900); img[m] = img[m] * 1.10
    m = np.abs(v - 206) < 8; img[m] = np.where(((u + v) // 14 % 2 == 0)[..., None], C('dcac44'), C('343c58'))[m]; return img


def front_clouds(s, r, a, b):
    for x, rx, ry in ((6, 120, 62), (716, 128, 66), (128, 74, 30), (590, 80, 34)): s.heap(x, 206, rx, ry, [(0, a), (.6, b), (1, 'f0ecf4')], int(x))


low.FLOORS |= dict(gangway=floor_plank, herdeck=floor_soft, ourdeck=floor_plates)
low.FRONTS |= dict.fromkeys(('gangway', 'herdeck', 'ourdeck'), front_clouds)
low.NEAR |= dict(gangway=('8490b0', 'c0c4d8'), herdeck=('7c84a4', 'b4b8cc'), ourdeck=('6c7494', 'a4a8c0'))
low.RAYS |= dict.fromkeys(('gangway', 'herdeck', 'ourdeck'), ('fff4d0', 90, -30, 50, 11))
SHADE = dict(gangway='9890b0', herdeck='6c8490', ourdeck='545c78'); ALL = tuple(SHADE)


def ground(place): keep = low.PLACES[place]; low.PLACES[place] = (*keep[:2], SHADE[place], *keep[3:]); low.ground(place); low.PLACES[place] = keep
def fars(place): globals()['far_' + place](); place == 'gangway' and (far_gangway('gangway_ours', -1), far_gangway('gangway_hers', 1))


if __name__ == '__main__':
    a = sys.argv[1:]
    for p in [x for x in a if x in ALL] or ALL:
        for t in [x for x in a if x not in ALL] or ['far', 'mid', 'ground', 'near', 'rays']: fars(p) if t == 'far' else ground(p) if t == 'ground' else getattr(low, t)(p)
