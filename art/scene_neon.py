"""Paints the layers of the Neon Alley: a wet back street between shop signs, with towers of
a thousand windows at its end.

The walls run away from the viewer in true perspective. Behind the fighters they are dark and
the shops closed: the light is at the end of the street, above the heads and at the edges.
"""
import sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import xbr
import raster
from scipy.ndimage import gaussian_filter as gf
import clock, depth
from depth import HORIZON, write
from raster import Canvas, hexc, slab
from scene import C, W, blur, clamp, noise, over, ramp, save
from scene_cinder import Sheet

BRICK = [(0, '0c0a20'), (.4, '1c1638'), (.72, '3a2852'), (1, '8c5480')]
STEEL = [(0, '0a0c20'), (.4, '1a2042'), (.7, '38446c'), (1, '90a8d0')]
CLOTH = [(0, '3c1038'), (.5, '8c2050'), (1, 'f07080')]
CY, PK, YE, VI, GR = '19f0e0', 'ff2e93', 'ffd84a', '8c5cff', '6cff9c'
G0, GH = 216, 270
CX = 360        # where the alley ends

# The signs: middle on the screen, half size, color of the frame, of the picture, what it shows, and the scale of its distance.
SIGNS = [
    (88, 66, 17, 56, PK, CY, 'glyphs', .84), (158, 40, 26, 19, YE, PK, 'bowl', .68), (212, 74, 14, 36, CY, YE, 'glyphs', .50), (240, 118, 16, 10, PK, CY, 'arrow', .39), (268, 150, 9, 22, VI, YE, 'glyphs', .28), (30, 176, 25, 17, CY, YE, 'cat', .92),
    (560, 60, 27, 20, PK, CY, 'eye', .80), (498, 62, 15, 42, CY, PK, 'glyphs', .62), (446, 88, 18, 12, YE, PK, 'fish', .47), (402, 128, 9, 26, PK, GR, 'glyphs', .37), (380, 168, 9, 7, CY, YE, 'heart', .27), (612, 170, 14, 40, YE, CY, 'glyphs', .90),
]
# The houses from front to back: how far the wall is from the middle of the street, scale where it begins and ends, height, colors, light in the shop, how many windows are lit.
HOUSES = {-1: [(262, 1.06, .74, 900, 'b', 'ffb050', .4), (236, .74, .54, 760, 's', None, .10), (258, .54, .40, 520, 'b', None, .12), (228, .40, .295, 560, 's', '50d8e0', .3), (246, .295, .205, 430, 'b', 'ffc860', .5)],
          1: [(256, 1.06, .78, 900, 's', 'ff70a0', .4), (272, .78, .56, 700, 'b', None, .10), (234, .56, .42, 600, 's', None, .12), (262, .42, .30, 470, 'b', 'ffc860', .3), (238, .30, .205, 520, 's', 'ff70a0', .5)]}


def seg(xx, yy, x0, y0, x1, y1):
    """Distance to a line."""
    dx, dy = x1 - x0, y1 - y0; t = clamp(((xx - x0) * dx + (yy - y0) * dy) / (dx * dx + dy * dy + 1e-6))
    return np.hypot(xx - x0 - t * dx, yy - y0 - t * dy)


def picture(kind, u, v, q, seed):
    """How far a point is from the tubes of a sign. u, v count from its middle, q is its half size."""
    w, h = q; d = np.full(u.shape, 1e3)
    add = lambda *p: np.minimum(d, seg(u, v, *p))
    if kind == 'glyphs':                                      # letters of an alphabet nobody here can read
        r = np.random.default_rng(seed); n = max(int(h / 11), 2); s = w * .52; e = (h - 5) / n * .72
        for i in range(n):
            y = -h + 5 + (2 * i + 1) * (h - 5) / n; pts = [(-s, -e), (0, -e), (s, -e), (-s, 0), (0, 0), (s, 0), (-s, e), (0, e), (s, e)]
            pick = [(0, 2), (3, 5), (6, 8), (1, 7), (0, 6), (2, 8), (4, 6), (4, 8)]
            for k in r.choice(len(pick), 4, replace=False): a, b = pts[pick[k][0]], pts[pick[k][1]]; d = np.minimum(d, seg(u, v, a[0], y + a[1], b[0], y + b[1]))
    if kind == 'bowl':
        d = np.where(v > 1, abs(np.hypot(u, (v - 1) * 1.25) - 14), 1e3); d = np.minimum(d, seg(u, v, -15, 1, 15, 1))
        for x in (-6, 0, 6): d = np.minimum(d, np.where((v < -3) & (v > -13), abs(u - x - 2 * np.sin(v * .9)), 1e3))
        d = np.minimum(d, seg(u, v, 6, 0, 19, -13))
    if kind == 'cat':
        d = np.where(v > -5, abs(np.hypot(u / 1.25, v - 1) - 9.5), 1e3)
        for s in (-1, 1): d = np.minimum(d, np.minimum(seg(u, v, 10.5 * s, -4, 9 * s, -13), seg(u, v, 9 * s, -13, 3 * s, -7))); d = np.minimum(d, np.maximum(np.hypot(u - 4.5 * s, v + 1) - 1, 0)); d = np.minimum(d, seg(u, v, 9 * s, 4, 19 * s, 2 + 2 * s))
        d = np.minimum(d, seg(u, v, -3, -7, 3, -7))
    if kind == 'eye':
        z = clamp(1 - (u / 19) ** 2); d = np.minimum(abs(v - 11 * z), abs(v + 11 * z)) + 4 * (abs(u) > 19); d = np.minimum(d, abs(np.hypot(u, v) - 5.5)); d = np.minimum(d, np.maximum(np.hypot(u, v) - 1.5, 0))
    if kind == 'fish':
        z = clamp(1 - ((u + 4) / 14) ** 2) ** .8; d = np.minimum(abs(v - 9 * z), abs(v + 9 * z)) + 4 * (abs(u + 4) > 14)
        for s in (-1, 1): d = np.minimum(d, seg(u, v, 10, 0, 19, 8 * s))
        d = np.minimum(np.minimum(d, seg(u, v, 19, -8, 19, 8)), np.maximum(np.hypot(u + 11, v + 2) - 1, 0))
    if kind == 'arrow':
        for a in ((-13, 0, 12, 0), (12, 0, 5, -6), (12, 0, 5, 6)): d = np.minimum(d, seg(u, v, *a))
    if kind == 'heart':
        x = abs(u); d = np.where(v < 0, abs(np.hypot(x - 4.5, v + 1) - 4.6), 1e3); d = np.minimum(d, seg(u, v, 9, 0, 0, 9)); d = np.minimum(d, seg(u, v, -9, 0, 0, 9))
    return d


def tubes(img, d, col, k=1.):
    """Light: a white core, its color around it, a glow on the wall."""
    img = clamp(img + (np.exp(-(d / 6.5) ** 2) * .42 * k)[..., None] * C(col))
    img = over(img, np.broadcast_to(C(col), img.shape), clamp(2.3 - d) * k)
    return over(img, np.broadcast_to(C('ffffff') * .8 + C(col) * .2, img.shape), clamp(1.15 - d) * .85 * k)


def far():
    H = 300; yy, xx = np.mgrid[0:H, 0:W].astype(float)
    img = ramp(yy / H, [(0, '0e0c30'), (.28, '241a5c'), (.52, '5c2c84'), (.68, 'b83c8c'), (.76, 'f0709c'), (1, 'a04c8c')])
    cl = noise(H, W * 2, 100, 5, 31)[:, ::2]; k = clamp((cl - .46) * 4.5) * np.interp(yy, [0, 60, 170], [.7, .8, .2])
    img = over(img, ramp(clamp(yy / 190 + .8 * (noise(H, W, 30, 3, 14) - .5)), [(0, '1c1848'), (.6, '6c3484'), (1, 'f07ca4')]), k * .7)
    r = np.random.default_rng(12)
    lamps = ('ffd890', 'ffd890', 'ffe8b8', '8cf4f0', 'ff8cc0')
    for n, tall, wide, top, bot, lit in ((26, 120, 22, '5c3c94', 'b44c94', .30), (20, 150, 26, '34286c', '6c3888', .36), (15, 168, 30, '181444', '3c2464', .42)):
        for i in range(n):
            x = (i + .5) * W / n + r.uniform(-14, 14); w = wide * r.uniform(.55, 1.1); near = np.exp(-((x - CX) / 95) ** 2)
            y = 226 - tall * r.uniform(.45, 1.12) * (1 - .30 * near)
            body = (abs(xx - x) < w) & (yy > y); step = r.random()
            if step < .4: body |= (abs(xx - x) < w * .55) & (yy > y - 14)
            if step < .7: body |= (abs(xx - x - w * .2) < 1.2) & (yy > y - 34)
            f = clamp((yy - y) / 170)[..., None]; img = np.where(body[..., None], C(top) * (1 - f) + C(bot) * f + .05 * ((xx - x) / w)[..., None], img)
            ux, uy = np.floor((xx - x + w) / 5), np.floor((yy - y) / 6); on = r.random((80, 60))[np.clip(uy, 0, 79).astype(int), np.clip(ux, 0, 59).astype(int)]
            pane = (abs(xx - x) < w - 2.5) & (yy > y + 4) & ((xx - x + w) % 5 > 1.6) & ((yy - y) % 6 > 2.6)
            img[pane & (on < lit)] = C(lamps[r.integers(len(lamps))]) * r.uniform(.72, 1)
            if step < .7: d = np.hypot(xx - x - w * .2, yy - y + 34); img = clamp(img + np.exp(-(d / 5) ** 2)[..., None] * C('ff3060'))
            if r.random() < .30 and tall > 130:                # a screen as high as ten floors
                sx, sy = x + r.uniform(-.2, .2) * w, y + r.uniform(22, 60); c = r.choice([CY, PK, VI, YE]); m = (abs(xx - sx) < w * .5) & (abs(yy - sy) < 17)
                img[m] = (C(c) * (.62 + .38 * np.sin(yy * .8) ** 2)[..., None])[m]; img = clamp(img + np.exp(-(np.hypot(xx - sx, yy - sy) / 34) ** 2)[..., None] * C(c) * .22)
        haze = np.interp(yy, [120, 215], [.02, .34]); img = over(img, np.broadcast_to(C('e8609c'), img.shape), haze)
    for y, x0, x1, c in ((84, 250, 470, 'fff0c0'), (104, 300, 520, 'ff5080'), (62, 330, 640, '90f8f0')):    # traffic between the towers
        for _ in range(16): x = r.uniform(x0, x1); d = np.hypot((xx - x) / 2.4, yy - y - (x - CX) * .05 - r.normal(0, 1.2)); img = clamp(img + np.exp(-(d / 1.6) ** 2)[..., None] * C(c) * .9)
    img = blur(img * .86, .8); img = np.concatenate([np.repeat(img[:1], 20, 0), img]); save('neon_far', clamp(img), np.ones(img.shape[:2]), scale=2, quant=5, colours=160)


MIST = C('1a1440'), C('3a2464')                          # near and far
NW, NH = 420, 270                                        # a picture as large as the screen, in sprite pixels
X, Y = (np.arange(NW) - 50) * 2 + 1., (np.arange(NH)[:, None] - 10) * 2 + 1.        # where its pixels are on the screen


def night(img, light, k, keep=.75):
    """The dark between the lights. light tells which pixels shine by themselves."""
    out = depth.misty(img, k, *MIST, C('0c0a22'), C('9088b8'), .74, .6); l = light[..., None] * keep
    out[..., :3] = np.clip(img[..., :3] * l + out[..., :3] * (1 - l), 0, 255); return out


def lay(rgb, solid): return np.dstack([np.clip(rgb * 255, 0, 255), solid * 255.]).astype(np.uint8)


def house(a):
    """A wall along the street and the side that faces the viewer, seen pixel by pixel where they are."""
    s, i = a; U, k0, k1, tall, mat, shop, lit = HOUSES[s][i]; cols = {'b': BRICK, 's': STEEL}[mat]; r = np.random.default_rng(20 * i + s + 1)
    x, y = np.broadcast_arrays(X, Y); side = (x - 320) * s; kw = side / U; wall = (kw > k1) & (kw <= k0); front = (side > U * k0) & (side < U * k0 + 330 * k0)
    k = np.where(wall, np.maximum(kw, .05), k0); up = (HORIZON + 78 * k - y) / k; along = np.where(wall, 300 / k - 300 / k0, side / k0 - U)      # height above the street, way along the wall
    solid = (wall | front) & (up > 0) & (up < tall); px = 2 / k                        # one pixel in the measure of the wall
    n = noise(NH, NW, 14, 3, i + 9 + s); floor = np.floor((up - 130) / 118); f = (up - 130) % 118; w = 78; cell = np.floor(along / w); c = along % w - w / 2
    course = (up % 26 < px * .6) & (px < 5)
    v = .36 + .16 * (n - .5) - .07 * course + .10 * front - .10 * clamp(up / tall) + .12 * ((f < 9) & (up > 130)) + .22 * (tall - up < 14) - .16 * clamp(1 - up / 26)
    v += .22 * (along < px * 1.2) * wall                                              # the edge catches the light of the street
    img = ramp(clamp(v), cols); light = np.zeros(img.shape[:2])
    pane = (abs(c) < 21) & (f > 30) & (f < 96) & (up > 130) & (up < tall - 26); frame = (abs(c) < 21 + px) & (f > 30 - px) & (f < 96 + px) & (up > 130) & (up < tall - 26)
    img[frame] = C('0a0820'); dice = r.random((40, 40)); on = dice[floor.astype(int) % 40, cell.astype(int) % 40] < lit
    tone = np.array([C(c) for c in ('ffc870', '58d8d8', 'e060a0')])[(dice[cell.astype(int) % 40, floor.astype(int) % 40] * 3).astype(int)]
    glass = ramp(clamp(.2 + .5 * (f - 30) / 66 + .2 * (n - .5)), [(0, '141238'), (1, '2c2a58')]); m = pane & (abs(c) > px * .55); img[m] = np.where(on[..., None], tone * (.55 + .4 * ((f - 30) / 66)[..., None]), glass)[m]; light[m & on] = .8
    street = (up < 104) & (up > 6) & (along > 12) & ((along < 300 / k1 - 300 / k0 - 8) | front)
    if shop:                                                                          # open, warm inside, with somebody at the counter
        img[street] = ramp(clamp(.35 + .6 * (up - 30) / 74 + .4 * (n - .5)), [(0, '3c1848'), (.6, shop), (1, 'fff0c8')])[street]; light[street] = .75
        bars = street & (along % 46 < px * 1.2); img[bars] = C('140c28'); low = street & (up < 34); img[low] = ramp(clamp(.4 + .3 * n), BRICK)[low]; light[bars | low] = 0
        guest = street & (np.hypot(along % 97 - 50, up - 66) < 11) | street & (abs(along % 97 - 50) < 15) & (up < 56) & (up > 34); img[guest] = C('1c1030'); light[guest] = 0
        aw = (up > 100) & (up < 122) & (along > 4) & wall; img[aw] = np.where((np.floor(along / 13) % 2 == 0)[..., None], ramp(clamp(.55 + (up - 100) / 60), CLOTH), C('b8a8c4'))[aw]; light[aw] = .3
    else: img[street] = ramp(clamp(.26 + .16 * (up % 9 < 4.5) + .10 * (n - .5)), STEEL)[street]      # shutters
    pipe = wall & (abs(along - 30) < 3 + px * .4); img[pipe] = ramp(np.full(pipe.shape, .62), STEEL)[pipe]
    x0 = 320 + s * U * k0; ox, oy = (x0 - 1) / 2 + 50, (HORIZON + 78 * k0 - 1) / 2 + 10
    return (x0, k0, k0, False, night(lay(img, solid), light * solid, k0), round(ox), round(oy))


def hung(x, y, k, img, light, ox, oy, keep=.9): return (x, k, k, False, night(img, light, k, keep), ox, oy + (HORIZON + 78 * k - y) / 2)


def sign(i):
    x, y, w, h, frame, tube, kind, k = SIGNS[i]; nw, nh = w // 2 * 2 + 9, h // 2 * 2 + 9; yy, xx = np.mgrid[0:nh, 0:nw].astype(float); u, v = (xx - nw // 2) * 2, (yy - nh // 2) * 2
    box = np.maximum(abs(u) - w, abs(v) - h); img = np.broadcast_to(C('0a0820'), (nh, nw, 3)) + clamp(v / h * .5 + .5)[..., None] * .05
    big = (27, 20) if kind not in ('glyphs',) else (w, h); f = min(1, w / {'bowl': 25, 'eye': 25, 'cat': 24, 'fish': 24, 'arrow': 17, 'heart': 12}.get(kind, w)); d = picture(kind, u / f, v / f, big, i + 40) * f
    glow = np.exp(-(d / 5) ** 2) * .30; img = img + glow[..., None] * C(tube); img[d < 1.9] = C(tube); img[d < .8] = C('ffffff') * .55 + C(tube) * .45
    m = abs(box) < 1.5; img[m] = C(frame); light = clamp((d < 1.9) + m + glow * 1.5); solid = box < 4
    arm = (abs(v) < 1.5) & (box >= 4) & ((u < 0) == (x < 320)); img[arm] = C('0a0820')
    k0 = min(h[1] for h in HOUSES[-1 if x < 320 else 1] if h[1] >= k) + .001           # it moves with the wall that it hangs on
    return hung(x, y, k0, lay(clamp(img), solid | arm), light * solid, nw // 2, nh // 2)


def lamps(a):
    """Paper lamps on a cable from house to house."""
    k, y0, sag, n = a; half = 240 * k / 2; w, h = int(half * 2) + 6, int(sag) + 14; img = np.zeros((h, w, 3)); solid = np.zeros((h, w), bool); light = np.zeros((h, w)); yy, xx = np.mgrid[0:h, 0:w]
    line = 2 + sag * (1 - ((xx - w / 2) / half) ** 2); m = (abs(yy - line) < .6) & (abs(xx - w / 2) < half); img[m] = C('0c0a1c'); solid |= m; q = max(5 * k, 1.6)
    for i in range(n):
        x = w / 2 - half + half * 2 * (i + .5) / n; y = 2 + sag * (1 - ((x - w / 2) / half) ** 2) + q + 1; d = np.hypot(xx - x, (yy - y) * .85); m = d < q; img[m] = ramp(clamp(1.1 - d / q * .8), [(0, 'c02848'), (.6, 'ff7850'), (1, 'ffe8a0')])[m]; solid |= m; light[m] = 1
    return hung(320, y0, k, lay(img, solid), light, w // 2, 2, .8)


def bin_(a):
    """What stands around in a back street: a bin, crates, bags."""
    x, k, kind = a; w, h = 60, 54; c = Canvas(w, h, w / 2, 4, yaw=24 if x < 320 else -24, pitch=11); q = k
    if kind == 0:
        c.hull((0, 24 * q, 0), slab(20 * q, 23 * q, 15 * q, 2), 'steel'); c.hull((0, 49 * q, 0), slab(22 * q, 3 * q, 17 * q, 1), 'black'); c.hull((0, 30 * q, 15 * q), slab(9 * q, 5 * q, .5), 'copper')
    else:
        for dx, dy, dz in ((-11, 10, 0), (12, 10, 2), (1, 31, 0)): c.hull((dx * q, dy * q, dz * q), slab(11 * q, 10 * q, 10 * q, 1), 'crate'); c.hull((dx * q, dy * q, (dz + 10) * q), slab(9 * q, 1.4 * q, .5), 'black')
    c.cut(h - 3); img = c.finish(clock.METAL | {'crate': ([hexc(q) for q in ('1c1434', '34224c', '583a64', '8c5c80', 'd098a8')], .1)}, front=1, ember=(120, 30, 90))[0]; return (x, k, k, False, night(img, np.zeros(img.shape[:2]), k), w / 2, h - 4)


@raster.fine(2)                                                                 # its pixels are those of the screen
def mid():
    with ProcessPoolExecutor() as ex:
        jobs = [ex.submit(f, a) for f, l in ((house, [(s, i) for s in (-1, 1) for i in range(5)]), (sign, range(len(SIGNS))), (lamps, [(.52, 22, 16, 9), (.33, 86, 12, 8)]), (bin_, [(66, .84, 1), (582, .82, 0), (122, .62, 0), (536, .60, 1)])) for a in l]
        write('neon', [j.result() for j in jobs], 'scene_neon.py')


def mirrored(h, w, blurred):
    """The light of the signs as wet ground gives it back: long streaks below each of them. In half size."""
    yy, xx = np.mgrid[0:h, 0:w].astype(float); out = np.zeros((h, w, 3)); wob = 3.0 * (noise(h, w, 6, 3, 77) - .5)
    for i, (x, y, sw, sh, frame, tube, kind, _) in enumerate(SIGNS):
        x += 40; px = (x - CX) * (1 + .0045 * yy * 2) / 2 + CX / 2; y0 = (236 - G0) / 2 + (200 - y) * .16; L = 13 + sh * .42
        m = np.exp(-(np.abs(xx + wob * (1 + yy / 40) - px) / (sw * .30 * (1 + yy / 110) + blurred)) ** 2.4) * np.exp(-((yy - y0 - L * .6) / L) ** 2)
        ripple = .55 + .45 * np.sin(yy * 1.9 + 4 * noise(h, w, 14, 2, 78 + i)); out = np.maximum(out, (m * ripple)[..., None] * C(frame if i % 3 else tube))
    for x, wd, c in ((60, 34, 'ffa850'), (192, 22, '50d8e0'), (538, 22, 'ffc860'), (664, 34, 'ff70a0'), ):
        px = (x - CX) * (1 + .009 * yy) / 2 + CX / 2; out = np.maximum(out, (np.exp(-((xx + wob - px) / wd) ** 2) * np.exp(-(yy / 20) ** 2) * .8)[..., None] * C(c))
    for x, wd, L, c in ((CX, 70, 44, 'c0509c'), (320, 5, 34, 'ff9050'), (338, 7, 46, 'ffd070'), (352, 5, 50, 'ff50a8'), (376, 4, 34, 'ff9050'), (396, 6, 40, '70e0f0')):    # the street behind and the paper lamps
        px = (x - CX) * (1 + .012 * yy) / 2 + CX / 2; ripple = .5 + .5 * np.sin(yy * 1.7 + 5 * noise(h, w, 12, 2, int(x))); out = np.maximum(out, (np.exp(-((xx + 1.6 * wob - px) / wd) ** 2) * np.exp(-(yy / L) ** 2) * (.62 if wd == 70 else .85 * ripple))[..., None] * C(c))
    calm = 1 - .62 * np.exp(-((abs(xx - w / 2) - 72) / 34) ** 4) * np.interp(yy, [30, 42], [1, .35]); return out * calm[..., None]      # behind the fighters


def wet(h, w):
    """Where the puddles are, 0 to 1."""
    yy, xx = np.mgrid[0:h, 0:w].astype(float); out = np.zeros((h, w)); n = (noise(h, w, 26, 4, 91) - .5) * 1.5 + (noise(h, w, 7, 2, 92) - .5) * .35
    for x, y, rx, ry in ((40, 13, 62, 5), (108, 27, 50, 6.5), (34, 40, 44, 8), (178, 16, 40, 3.6), (252, 25, 46, 5.5), (330, 14, 56, 5), (318, 38, 52, 9), (176, 44, 46, 6), (100, 62, 60, 9), (268, 64, 60, 9)):
        out = np.maximum(out, clamp((1 + n - np.hypot((xx - x) / rx, (yy - y) / ry)) * ry * .8))
    return out


def ground():
    w, h = W // 2, GH // 2; yh = (212 - G0) / 2; yy, xx = np.mgrid[0:h, 0:w].astype(float); d = 40 / (yy - yh); u, v = (xx - w / 2) * d, d * 112; line = (290 - G0) / 2
    # slabs of stone, laid in rows across the alley
    row = np.floor(v / 17); c = u + 15 * (row % 2) + 400; col = np.floor(c / 30); r = np.random.default_rng(16); tone = r.random((300, 200))[row.astype(int) % 300, col.astype(int) % 200]
    across = np.minimum(c % 30, 30 - c % 30) / d; along = np.minimum(v % 17, 17 - v % 17) * (yy - yh) ** 2 / 4480
    fine = noise(h, w * 3, 5, 3, 43)[:, ::3]; soft = noise(h, w * 3, 30, 3, 41)[:, ::3]; far_ = clamp((yy - 5) / 14)
    pool = np.exp(-(((xx - w / 2) / 130) ** 2 + ((yy - line + 4) / 24) ** 2))
    stone = np.array([C(x) for x in ('14122c', '1e1a3c', '2c2652', '3e346c', '564884', '7864a8')])
    t = clamp(.20 + .24 * (tone - .3) * far_ + .34 * (soft - .5) + .22 * (fine - .5) + .30 * pool); img = stone[np.clip((t * 6).astype(int), 0, 5)]
    joint = (across < .6) | (along < .5); lip = ((along >= .5) & (along < 1.5) & (v % 17 > 8)) & ~joint
    img = np.where(joint[..., None], over(img, np.broadcast_to(C('0e0c22'), img.shape), .35 + .5 * far_), img); img[lip] = clamp(img[lip] * 1.22)
    p = wet(h, w); shine = mirrored(h, w, 1.5); shine /= np.maximum(shine.max(-1, keepdims=True), 1)
    img = clamp(img * (1 - .66 * p)[..., None] + C('1a1244') * (.40 * p)[..., None] + shine * (.16 + .66 * p)[..., None])
    rim = clamp(p - np.roll(p, 1, 0)) + .5 * clamp(p - np.roll(p, -1, 0)); img = clamp(img + rim[..., None] * C('9878d8') * .40)
    # a drain in the middle of the way
    D = 40 / (17 - yh); gx, gy = (xx - 186), (yy - 17); m = (abs(gx) < 15) & (abs(gy) < 2.6); img[(abs(gx) < 16.2) & (abs(gy) < 3.6)] = C('4c4078'); img[m] = C('0a0818'); img[m & (gx % 4 < 1.1)] = C('3c3264')
    img = xbr.double(img); Y, X = np.mgrid[0:GH, 0:W].astype(float); Y += G0
    shade = np.interp(Y, [226, 300, 326, 350, 480], [1, 1, .66, .32, .12])[..., None]
    img = clamp(img * (shade + (1 - shade) * C('201438') * .5) + (1 - shade) * C('100c24') * .5)
    img = over(img, np.broadcast_to(C('d8589c'), img.shape), np.interp(Y, [226, 256], [.30, 0]) * np.exp(-((X - CX) / 90) ** 2))
    soft = np.interp(Y, [226, 278, 296], [.6, .5, 0])[..., None]; img = img * (1 - soft) + blur(img, 2.8) * soft      # calm behind the fighters
    focus = np.interp(Y, [226, 312, 330, 350, 480], [0, 0, .8, 2, 4])
    lv = [img] + [blur(img, k) for k in (1.2, 2.6, 5, 9)]; out = sum(l * clamp(1 - np.abs(focus - i))[..., None] for i, l in enumerate(lv))
    save('neon_ground', clamp(out), clamp((Y - 226) / 3), quant=4, colours=256)
    # what the puddles give back when the signs flare up
    lit = shine * (.10 + .75 * p)[..., None] * np.interp(yy, [0, 8, line, 60, 100], [.3, 1, 1, .6, 0])[..., None]
    lit = blur(lit, .9); save('neon_lava', clamp(lit), scale=2, quant=10)


def near():
    H = 200; s = Sheet(H); yy, xx = s.yy, s.xx; dark = [(0, '06050e'), (.6, '16122c'), (1, '40305c')]
    s.block(-5, 118, 40, 205, dark, .30); s.block(-5, 110, 46, 120, dark, .5); s.block(676, 132, 725, 205, dark, .30); s.block(668, 124, 725, 134, dark, .5)   # bins
    for x, y, q in ((62, 188, 26), (96, 200, 20), (654, 194, 24), (628, 204, 18)): s.put(np.hypot(xx - x, (yy - y) * 1.1) < q, ramp(clamp(.25 + .4 * (xx - x) / q), dark))    # bags
    for x0, x1, sag in ((-20, 210, 34), (520, 745, 40)): t = clamp((xx - x0) / (x1 - x0)); s.put(abs(yy - sag * 4 * t * (1 - t) + 6) < 3, C('06050e'))
    a = gf(s.al, 4.2); img = clamp(blur(s.img * s.al[..., None], 4.2) / np.maximum(a, .02)[..., None])
    for x, y, q, c in ((70, 118, 6, PK), (112, 152, 4, CY), (30, 84, 5, VI), (648, 110, 6, CY), (612, 158, 4, PK), (694, 92, 5, YE)):
        d = np.hypot(xx - x, yy - y); k = clamp(1.3 - d / q); img = over(img, np.broadcast_to(C(c), img.shape), k); a = np.maximum(a, k * .6)
    save('neon_near', img, clamp(a * 1.05), scale=4)


def rays():
    """The light of the street behind, caught in rain and steam."""
    h, w = 90, 180; yy, xx = np.mgrid[0:h, 0:w].astype(float); cx = CX / 4
    glow = np.exp(-(((xx - cx) / 34) ** 2 + ((yy - 56) / 24) ** 2)) * .55; ang = np.degrees(np.arctan2(xx - cx, 74 - yy)); fan = np.zeros((h, w))
    for a0, wd, p in ((-52, 4, .5), (-30, 5, .8), (-9, 4, .7), (12, 5, .9), (34, 4, .8), (57, 5, .5)): fan += p * np.exp(-((ang - a0) / wd) ** 2)
    fan *= np.exp(-np.hypot(xx - cx, yy - 74) / 46) * .6 * (yy < 74); t = clamp(xx / w)[..., None]
    v = gf(glow + fan, 1.4) * .8; img = v[..., None] * (C('ff5cb0') * (1 - t) + C('60d0ff') * t)
    for x, y, sw, sh, frame, tube, kind, k in SIGNS:          # the signs shine into the wet air
        d = np.maximum(np.hypot(np.maximum(abs(xx * 4 - 40 - x) - sw, 0), np.maximum(abs(yy * 3.78 - 10 - y) - sh, 0)), 0); img += (np.exp(-(d / 22) ** 1.4) * .34)[..., None] * C(frame)
    a = np.maximum(img.max(-1), 1e-3); save('neon_rays', clamp(img / a[..., None]), clamp(a))


if __name__ == '__main__':
    for t in sys.argv[1:] or ['far', 'mid', 'ground', 'near', 'rays']: globals()[t]()
