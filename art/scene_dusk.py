"""Paints the layers of the Dusk Rooftops: roofs as round as pillows, and an evening that never ends.

The desert glows on the left, the ice shines on the right. Where they fight it stays calm and dark,
and the wind always blows to the left, from the ice to the desert. The Night Mayor cuts nights out of
the sky and hires them out: they hang on a line, and the day looks in where they were.
"""
import sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import xbr
import raster
from scipy.ndimage import gaussian_filter as gf
import clock, depth
from depth import HORIZON, write
from raster import Canvas, bezier, hexc, rot, slab
from scene import C, W, blur, clamp, noise, over, ramp, save
from scene_cinder import Sheet

G0, GH = 216, 270               # where the ground begins and how high its picture is


def pillow(xx, yy, x, top, w, h):
    """The outline of a roof that looks like a pillow: 1 at its rim, less inside."""
    return np.abs((xx - x) / w) ** 2.6 + np.abs((yy - top - h) / h) ** 2.2


def evening():
    """The sky and the town far away, still in one piece."""
    H = 300; yy, xx = np.mgrid[0:H, 0:W].astype(float); side = xx / W
    warm = ramp(yy / H, [(0, '1c1844'), (.28, '40265c'), (.50, '78365e'), (.66, 'c0604c'), (.74, 'f09c50'), (1, 'a04c50')])
    cold = ramp(yy / H, [(0, '141a46'), (.28, '242c64'), (.50, '40407c'), (.66, '6c749c'), (.74, '94b0c4'), (1, '505c88')])
    k = clamp((side - .22) / .56); k = k * k * (3 - 2 * k); img = over(warm, cold, k)
    calm = np.exp(-(((xx - 360) / 210) ** 2 + ((yy - 190) / 90) ** 2)); img *= (1 - .30 * calm)[..., None]
    r = np.random.default_rng(6)
    for _ in range(120):
        x, y = r.uniform(150, W), r.uniform(0, 150); img[(abs(xx - x) < 1.1) & (abs(yy - y) < 1.1)] += .65 * max(0, 1 - y / 160) * clamp((x - 120) / 300) * r.uniform(.5, 1)
    cl = noise(H, W * 3, 100, 5, 27)[:, ::3]; up = np.roll(cl, -4, 0); m = clamp((cl - .50) * 6) * np.interp(yy, [16, 70, 150, 200], [.2, .7, .8, 0])         # long clouds, torn by the wind
    img = over(img, over(ramp(clamp(.4 + (up - cl) * 9), [(0, '48264c'), (.6, 'b0545c'), (1, 'ffb070')]), ramp(clamp(.4 + (up - cl) * 9), [(0, '26305e'), (.6, '54689c'), (1, 'a8c8dc')]), k), m * .62)
    # dunes that melt, ice that stands
    dune = 212 - 7 * np.sin(xx / 47) - 4 * np.sin(xx / 21 + 1); img = over(img, ramp(clamp((yy - dune) / 26), [(0, 'ffc060'), (.2, 'd0683c'), (1, '6c3048')]), clamp((yy - dune) / 1.5) * clamp((210 - xx) / 90))
    peak = np.min([226 - 46 * q + np.abs(xx - a) * s for a, q, s in ((512, .5, .9), (560, .9, 1.1), (604, .7, .8), (652, 1.1, 1.2), (700, .8, .9))], 0)
    lit = noise(H, W, 14, 2, 9) + .35 * np.sign(np.sin(xx / 9 + yy / 30)); img = over(img, ramp(clamp(lit), [(0, '4c6494'), (.5, '7898bc'), (1, 'd0ecf4')]), clamp((yy - peak) / 1.5) * clamp((xx - 470) / 60) * .85)
    # the town: three rows of pillows with a chimney on each, small windows with somebody awake
    r = np.random.default_rng(17)
    for row, (base, tall, wide, a, b, light) in enumerate(((232, 30, 30, '6c3c5c', '4c4c7c', .5), (250, 36, 36, '4c2c54', '363a6c', .5), (276, 44, 46, '32204a', '262a58', .6))):
        for i in range(-1, 30):
            x = i * wide * 1.02 + r.integers(-5, 6); w = wide * r.uniform(.52, .72); top = base - r.integers(tall // 2, tall); h = w * r.uniform(.52, .7); t = clamp((x / W - .22) / .56)
            col = (C(a) * (1 - t) + C(b) * t) * r.uniform(.9, 1.1); wall = (abs(xx - x) < w * .82) & (yy > top + h); img[wall] = col * .74
            cx = x + w * r.uniform(-.5, .5); pot = (abs(xx - cx) < 3.2) & (yy > top - 8) & (yy < top + h); img[pot] = col * .86; img[(abs(xx - cx) < 4.6) & (abs(yy - top + 8) < 1.6)] = col * 1.1
            q = pillow(xx, yy, x, top, w, h); v = clamp(.74 + .5 * (top + h * .8 - yy) / h * .6 + .22 * (np.sin((yy - top) / 3.4) > .72) * -1)[..., None]
            img[q < 1] = (col * v * 1.25)[q < 1]; rim = (q < 1) & (q > .80) & (yy < top + h * .8); img[rim] = (col * 1.45 + .03)[None]
            for d in (-.4, .05, .5):
                if r.random() < light * .5: wx, wy = x + d * w, top + h * 2 + 6; img[((xx - wx) / 2.4) ** 2 + ((yy - wy) / 3) ** 2 < 1] = C('ffc070') * r.uniform(.7, 1)
    haze = np.exp(-((yy - 226) / 16) ** 2); img = over(img, over(np.broadcast_to(C('c87060'), img.shape), np.broadcast_to(C('6c84ac'), img.shape), k), haze * .26)
    img = blur(img, .8); return clamp(np.concatenate([np.repeat(img[:1], 20, 0), img]))


CUTS = [(108, 54, 56, 40), (268, 58, 46, 34), (530, 58, 36, 44)]            # left, top, width and height on the screen: over the heads of those who fight and beside them
NIGHTS = [(112, 24, 30), (262, 22, 26), (308, 26, 28), (536, 24, 30)]       # middle, width, height


def cut(img):
    """What the Night Mayor does all day. Everything lies on pixels as big as those of the picture in the game."""
    img = img.copy(); H = len(img); yy, xx = np.mgrid[0:H, 0:W]; yy, xx = yy // 2 * 2 - 30, xx // 2 * 2 - 40; r = np.random.default_rng(12)
    for n, (x, y, w, h) in enumerate(CUTS):
        whole = img.copy(); glow = np.exp(-(np.maximum(np.abs(xx - x - w / 2) - w / 2, 0) ** 2 + np.maximum(np.abs(yy - y - h / 2) - h / 2, 0) ** 2) / 260); img = clamp(img + glow[..., None] * .16 * C('ff9c60'))
        rough = lambda along: 2 * r.choice(3, 400, p=(.62, .28, .10))[np.clip(along, 0, 799) // 2]          # scissors never cut quite straight
        m = (xx >= x + rough(yy)) & (xx < x + w - rough(yy)) & (yy >= y + rough(xx)) & (yy < y + h - rough(xx)); img[m] = ramp((yy - y) / h, [(0, 'd87c60'), (.5, 'e89c70'), (1, 'f4c08c')])[m]
        img[m & ~(np.roll(m, 2, 0) & np.roll(m, 2, 1))] = C('8c4c64')                                      # the sky is as thick as a blanket
        right = n != 1; u, v = (x + w - xx - 2 if right else xx - x), yy - y; size = 16                     # a corner that folds over and shows the back of the sky
        lap = (u >= 0) & (v >= 0) & (u + v < 2 * size) & (np.maximum(u, v) < size); img[lap & (u + v < size)] = whole[lap & (u + v < size)]; fold = lap & (u + v >= size); img[fold] = C('6474b8'); img[fold & (u + v < size + 4)] = C('98a4dc'); img[fold & (np.maximum(u, v) >= size - 2)] = C('3c4684')
        for a, side in ((.3, -1), (.68, 1), (.46, 0)):                                                       # stars that lost their other half
            at = m & ((xx == x + int(a * w) // 2 * 2) if side else (yy == y + int(a * h) // 2 * 2)); q = np.argwhere(at); by, bx = (q[q[:, 0].argmin()] - (2, 0)) if side < 0 else (q[q[:, 0].argmax()] + (1, 0)) if side else (q[q[:, 1].argmin()] - (0, 2)) if right else (q[q[:, 1].argmax()] + (0, 1))
            by, bx = by // 2 * 2, bx // 2 * 2; img[by:by + 2, bx:bx + 2] = C('fffce8')
            for d in (-2, 2): yy0, xx0 = (by, bx + d) if side else (by + d, bx); img[yy0:yy0 + 2, xx0:xx0 + 2] = C('b8a8dc')
    x, y, w, h = CUTS[1]; k = (yy - y - h) / 18; m = (k >= 0) & (k < 1) & (xx >= x + 6 * k) & (xx < x + w + 8 * k); img[m] = C('242a70'); img[m & ((k < .12) | (k > .88))] = C('5868b4')           # this one still hangs by its lower edge
    line = lambda x: 100 + 26 * (1 - ((x - 320) / 250) ** 2); at = np.round(line(xx) / 2) * 2; img[(yy == at) & (xx > 60) & (xx < 580)] = C('8c7898')
    for x, w, h in NIGHTS:
        y = np.round(line(x) / 2) * 2; m = (np.abs(xx + 1 - x) < w / 2) & (yy >= y) & (yy < y + h + 2 * np.round(np.sin(xx / 5))); fold = np.sin((xx - x) / w * 9)
        rim = (np.abs(xx + 1 - x) < w / 2 + 2) & (yy >= y - 2) & (yy < y + h + 2 + 2 * np.round(np.sin(xx / 5))); img[rim] = C('5868b4'); img[m] = np.where(fold[..., None] > .5, C('26307c'), C('161c54'))[m]
        for _ in range(5): u, v = int(x + r.uniform(-.38, .3) * w) // 2 * 2, int(y + r.uniform(.2, .8) * h) // 2 * 2; img[(xx == u) & (yy == v)] = C('f4ecd0')
        for q in (-.32, .32): img[(xx == int(x + q * w) // 2 * 2) & (abs(yy - y) <= 4)] = C('ecc490')          # pegs
        u, v = int(x + w * .26) // 2 * 2, int(y + h) // 2 * 2; img[(xx >= u) & (xx < u + 12) & (yy >= v) & (yy < v + 10)] = C('f0dcb0'); img[(xx >= u + 2) & (xx < u + 10) & ((yy == v + 4))] = C('70405c')      # what it costs
    return img


def far(): img = cut(evening()); save('dusk_far', img, np.ones(img.shape[:2]), scale=2, quant=5, colours=200)


MIST = C('3a2450'), C('6c4468')                          # near and far
MATS = clock.METAL | {
    'brick': ([hexc(c) for c in ('2a1630', '4a2844', '744254', 'a4686c', 'e0a08c')], .1), 'plaster': ([hexc(c) for c in ('34284c', '5c4a70', '8c7898', 'bca8bc', 'ecd8dc')], .1),
    'roof': ([hexc(c) for c in ('24183c', '3e2a5c', '604484', '8c68ac', 'c8a4dc')], .2), 'wood': ([hexc(c) for c in ('24182c', '42303c', '6c4c4c', 'a07c68')], .1),
    'cloth': ([hexc(c) for c in ('143c4c', '206874', '40989c', '88ccc0')], .1), 'cream': ([hexc(c) for c in ('5c4c74', '9484a4', 'ccbccc', 'f8ecec')], .1), 'rose': ([hexc(c) for c in ('4c1c44', '843460', 'bc5c7c', 'eca4a8')], .1)}
CHIMNEYS = [(34, .84, 15, 74, 1), (612, .80, 14, 84, 2), (128, .55, 13, 66, 2), (536, .52, 12, 58, 1), (236, .36, 11, 52, 1), (430, .34, 11, 60, 2), (328, .27, 10, 40, 1)]      # place, scale, radius, height, pots
DORMERS = [(76, .40, 25), (588, .38, 23), (376, .30, 19)]
HAMMOCKS = [(186, .45, 56, 'cloth'), (482, .43, 52, 'rose')]


def misty(img, k): return depth.misty(img, k, *MIST, C('181234'), C('a094bc'), .80, .62)


def chimney(a):
    """Fat and round, with a hat on each pot."""
    x, k, r, tall, pots = a; r, tall = r * k * 1.4, tall * k * 1.4; w, h = int(r * 3.4) + 12, int(tall + r * 1.6) + 16; c = Canvas(w, h, w / 2, 4, yaw=26 if x < 320 else -26, pitch=8)
    c.hull((0, tall / 2, 0), slab(r, tall / 2, r * .85, r * .35), 'brick'); c.hull((0, tall * .08, 0), slab(r * 1.2, tall * .08, r * 1.05, r * .3), 'plaster'); c.hull((0, tall, 0), slab(r * 1.25, r * .16, r * 1.1, r * .1), 'plaster')
    n = np.random.default_rng(int(x))
    for _ in range(int(tall / 5)): y, z = n.uniform(tall * .2, tall * .9), n.uniform(-.7, .7) * r; c.hull((r, y, z), slab(.5, 1.1, r * .2, .2), 'plaster')
    for i in range(pots):
        d = (i - (pots - 1) / 2) * r * 1.1; q = r * (.42 if pots > 1 else .6); c.hull((0, tall + r * .5, d), clock.drum(r * .45, q, 12, q * .8), 'rose'); c.hull((0, tall + r * 1.15, d), clock.drum(r * .14, q * 1.3, 12, q * .3), 'black')
    c.cut(h - 3); return (x, k, k, False, misty(c.finish(MATS, front=1)[0], k), w / 2, h - 4)


def dormer(a):
    """A round window under a small pillow of its own."""
    x, k, r = a; r = r * .8; w, h = int(r * 3.4), int(r * 2.6); c = Canvas(w, h, w / 2, 4, yaw=52 if x < 320 else -40, pitch=10)
    c.hull((0, r * .6, 0), slab(r * .8, r * .7, r * .8, r * .2), 'plaster'); c.blob((0, r * 1.42, 0), (r * 1.1, r * .55, r * 1.1), 'roof')
    face = np.eye(3); c.hull((r * .8, r * .72, 0), clock.disc(1.4, r * .46, 16), 'wood', R=face); c.hull((r * .8 + 1.2, r * .72, 0), clock.disc(1., r * .34, 16), 'lamp', R=face)
    for v in ((0, r * .34, 0), (0, 0, r * .34)): c.tube([(r * .8 + 2.6, r * .72 - v[1], -v[2]), (r * .8 + 2.6, r * .72 + v[1], v[2])], [.6], 'wood')
    c.cut(h - 3); return (x, k, k, False, misty(c.finish(MATS, front=1, ember=(150, 90, 40))[0], k), w / 2, h - 4)


def hammock(a):
    """Between two posts, with a pillow in it and nobody asleep."""
    x, k, wide, mat = a; w, h = wide + 14, 46; q = wide / 2; c = Canvas(w, h, w / 2, 4, yaw=0, pitch=16)
    for s in (-1, 1): c.tube([(s * q, 0, 0), (s * q, 31, 0)], [1.6, 1.2], 'wood'); c.blob((s * q, 32, 0), 2.1, 'brass')
    sag = lambda t, d=0: np.array([(2 * t - 1) * (q - 6), 24 - 15 * (1 - (2 * t - 1) ** 2) + d, 0])
    for s, t in ((-1, 0), (1, 1)):
        for z in (-3, 3): c.tube([(s * q, 29, 0), sag(t) + (0, 0, z)], [.5], 'cream')
    for i in range(14): t0, t1 = i / 14, (i + 1) / 14; c.tube([sag(t0), sag(t1)], [3.4], mat if i // 2 % 2 == 0 else 'cream', new=i % 2 == 0)
    c.blob(sag(.2) + (0, 4.6, 0), (6, 3, 4.4), 'cream', R=rot('z', -34)); c.tube([sag(.72, 1), sag(.78, -8) + (0, 0, 3), sag(.8, -12) + (0, 0, 3)], [3, 3.4, 2.6], 'roof')
    c.cut(h - 3); return (x, k, k, False, misty(c.finish(MATS, front=1)[0], k), w / 2, h - 4)


@raster.fine(2)                                                                 # its pixels are those of the screen
def mid():
    with ProcessPoolExecutor() as ex:
        jobs = [ex.submit(f, a) for f, l in ((chimney, CHIMNEYS), (dormer, DORMERS), (hammock, HAMMOCKS)) for a in l]
        write('dusk', [j.result() for j in jobs], 'scene_dusk.py')


def ground():
    w, h = W // 2, GH // 2
    yh = (212 - G0) / 2; yy, xx = np.mgrid[0:h, 0:w].astype(float); d = 40 / (yy - yh); u, v = (xx - w / 2) * d, d * 112; line = (290 - G0) / 2
    # tiles like scales, every row lies on the one before
    size, deep = 17., 15.; row = np.floor(v / deep); b = v / deep - row; a = ((u / size + .5 * (row % 2)) % 1) * 2 - 1; col = np.floor(u / size + .5 * (row % 2))
    edge = np.sqrt(np.clip(1 - a * a, 0, 1)) * .62 + .30; under = (1 - b) > edge            # the round end points to the viewer
    r = np.random.default_rng(8); tone = r.random((500, 300)); t0 = tone[row.astype(int) % 500, (col.astype(int) + 150) % 300]; t1 = tone[(row.astype(int) - 1) % 500, (np.floor(u / size + .5 * ((row - 1) % 2)).astype(int) + 150) % 300]; t = np.where(under, t1, t0)
    fine, big = noise(h, w, 5, 3, 43), noise(h, w, 60, 3, 44); pool = np.exp(-(((xx - w / 2) / 125) ** 2 + ((yy - line + 4) / 24) ** 2))
    pal = np.array([C(c) for c in ('1c1432', '2c1e44', '43305e', '5c447a', '7c6296', 'ac90bc')])
    v0 = clamp(.24 + .24 * t + .22 * (fine - .5) + .22 * (big - .5) + .22 * pool + np.where(under, .10, .06 * (1 - b)))
    img = pal[np.clip((v0 * 6).astype(int), 0, 5)]
    gap = np.abs((1 - b) - edge); near_edge = (gap * deep / d < .75) & (d < 9); img[near_edge] = C('140e26'); img[(np.abs(a) > .93) & ~under & (d < 6)] = C('1a1230')
    shine = ((1 - b) - edge < -.02) & ((1 - b) - edge > -.02 - .55 * d / deep) & (d < 5); img[shine & (fine > .44)] = C('9478ac')
    moss = (noise(h, w, 22, 3, 45) > .64) & (fine > .42); img[moss] = img[moss] * .45 + C('3c6c70') * .42
    img = xbr.double(img); H = GH; Y, X = np.mgrid[0:H, 0:W].astype(float); Y += G0; x = X - 40
    # shadows of the chimneys, long as every evening. They all fall to the right but one
    for cx, k, rad, tall, _ in CHIMNEYS:
        foot = HORIZON + 78 * k; s = -1 if cx == 536 else 1; L = 150 * k; along = (x - cx) * s; m = clamp(1 - np.abs(Y - foot - along * .10) / (rad * k * 1.0 + 1)) * clamp(along / 6 + 1) * clamp((L - along) / 40); img *= (1 - .42 * clamp(gf(m, 1.2) * 1.6))[..., None]
    side = clamp(X / W); glow = np.interp(Y, [226, 262, 310], [1, .6, 0]); img = clamp(img + glow[..., None] * .13 * (clamp(1 - side * 2.6)[..., None] * C('ff9850') + clamp(side * 2.6 - 1.6)[..., None] * C('90c8f0')))
    shade = np.interp(Y, [226, 300, 326, 350, 480], [1, 1, .66, .32, .12])[..., None]
    img = clamp(img * (shade + (1 - shade) * C('141830') * .5) + (1 - shade) * C('120c24') * .5)
    img = over(img, np.broadcast_to(C('7c5074'), img.shape), np.interp(Y, [226, 268], [.55, 0]))
    soft = np.interp(Y, [226, 278, 296], [.6, .5, 0])[..., None]; img = img * (1 - soft) + blur(img, 2.8) * soft      # calm behind the fighters
    focus = np.interp(Y, [226, 312, 330, 350, 480], [0, 0, .8, 2, 4])
    lv = [img] + [blur(img, k) for k in (1.2, 2.6, 5, 9)]
    out = sum(l * clamp(1 - np.abs(focus - i))[..., None] for i, l in enumerate(lv))
    save('dusk_ground', clamp(out), clamp((Y - 226) / 3), quant=4, colours=200)


def near():
    """Two pillows on the edge of the roof in front, out of focus."""
    H = 200; s = Sheet(H)
    for x, y, w, h, c in ((20, 118, 96, 62, '241838'), (704, 124, 104, 66, '1a1c3e'), (134, 170, 52, 34, '1c1430'), (592, 172, 56, 34, '181834')):
        q = pillow(s.xx, s.yy, x, y, w, h); s.put(q < 1, ramp(clamp(.4 + .5 * (y + h * .6 - s.yy) / h + .3 * (q > .8)), [(0, '0a0816'), (.5, c), (1, '4c3860')]))
    a = gf(s.al, 4.2); img = clamp(blur(s.img * s.al[..., None], 4.2) / np.maximum(a, .02)[..., None])
    for x, y, q, c in ((104, 128, 5, 'ffb060'), (128, 152, 4, 'ffb060'), (626, 132, 5, '90c0ff'), (600, 156, 4, '90c0ff')):
        d = np.hypot(s.xx - x, s.yy - y); k = clamp(1.3 - d / q); img = over(img, np.broadcast_to(C(c), img.shape), k); a = np.maximum(a, k * .7)
    save('dusk_near', img, clamp(a * 1.05), scale=4)


def rays():
    """The last light, flat over the roofs from the left, and it never gets less."""
    h, w = 90, 180; yy, xx = np.mgrid[0:h, 0:w].astype(float); v = np.zeros((h, w))
    ang = np.degrees(np.arctan2(yy - 40, xx + 40))
    for a0, wd, p in ((-13, 2.4, .6), (-6, 2.8, .9), (1, 2.2, 1), (8, 3, .8), (16, 2.6, .5)): v += p * np.exp(-((ang - a0) / wd) ** 2)
    v *= np.interp(xx, [0, 20, 90, 150], [.9, .8, .3, 0]) * np.interp(yy, [0, 16, 60, 88], [.2, .8, .7, 0])
    save('dusk_rays', np.broadcast_to(C('ffb070'), (h, w, 3)) * 1., clamp(gf(v, 1.1) * .42))


if __name__ == '__main__':
    for t in sys.argv[1:] or ['far', 'mid', 'ground', 'near', 'rays']: globals()[t]()
