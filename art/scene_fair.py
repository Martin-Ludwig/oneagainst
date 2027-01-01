"""Paints the layers of the Glass Fair: tents and mirrors of desert glass on a floor that shows the sky.

It stands at the warm end of the town. The big wheel does not turn, and the coloured lamps stay at the
edges: where they fight there is only dark glass.
"""
import sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import xbr
import raster
from scipy.ndimage import gaussian_filter as gf
import clock, depth
from depth import HORIZON, write
from raster import Canvas, crag, hexc, rot, slab
from scene import C, W, blur, clamp, noise, over, ramp, save
from scene_cinder import Sheet

G0, GH = 216, 270               # where the ground begins and how high its picture is
LAMPS = ('ff8ad8', '8fe8ff', 'ffe08c')


def sky(yy, xx, H):
    side = xx / W
    img = over(ramp(yy / H, [(0, '14123c'), (.28, '2c1c54'), (.50, '56285e'), (.66, 'a04858'), (.74, 'e48850'), (1, '7c3c50')]),
               ramp(yy / H, [(0, '101038'), (.28, '1c1c54'), (.50, '34286c'), (.66, '54407c'), (.74, '785c8c'), (1, '3c3468')]), clamp((side - .08) / .6))
    cl = noise(H, W * 3, 90, 5, 71)[:, ::3]; up = np.roll(cl, -4, 0); m = clamp((cl - .52) * 6) * np.interp(yy, [16, 70, 150, 200], [.2, .6, .6, 0])
    return over(img, ramp(clamp(.4 + (up - cl) * 9), [(0, '2c1c4c'), (.6, '7c4070'), (1, 'd08088')]), m * .5 * (1 - .4 * side))


def tent(img, xx, yy, x, top, w, base, a, b, lit=0.):
    """A pointed roof in two colours on a round wall."""
    k = clamp((yy - top) / (base - top)); edge = w * (.10 + .90 * k ** 1.5) * (yy < base) + w * .9 * (yy >= base); inside = (abs(xx - x) < edge) & (yy > top)
    lane = np.floor(np.arcsin(np.clip((xx - x) / np.maximum(edge, 1), -1, 1)) / np.pi * 9 + .5) % 2; shade = clamp(1.05 - .5 * ((xx - x) / np.maximum(edge, 1) + .35) ** 2 - .35 * (yy >= base) + lit)
    img[inside] = (np.where(lane[..., None] > 0, C(a), C(b)) * shade[..., None])[inside]
    hem = (abs(xx - x) < w * 1.02) & (yy > base - 2) & (yy < base + 3 + 3 * abs(np.sin((xx - x) / w * 14))); img[hem] = C(b) * 1.15
    img[(abs(xx - x) < 1.2) & (yy > top - 12) & (yy < top + 2)] = C(b); fl = (yy > top - 12) & (yy < top - 5) & (xx < x) & (xx > x - 12 + 1.4 * abs(yy - top + 8.5)); img[fl] = C(a) * 1.3


def far():
    H = 300; yy, xx = np.mgrid[0:H, 0:W].astype(float); img = sky(yy, xx, H)
    calm = np.exp(-(((xx - 350) / 210) ** 2 + ((yy - 190) / 90) ** 2)); img *= (1 - .30 * calm)[..., None]
    r = np.random.default_rng(16)
    for _ in range(140): x, y = r.uniform(60, W), r.uniform(0, 150); img[(abs(xx - x) < 1.1) & (abs(yy - y) < 1.1)] += .6 * max(0, 1 - y / 160) * r.uniform(.4, 1)
    # sand that melted once: waves of glass
    for q, (y0, a, b) in enumerate(((206, 'f0a050', '84405c'), (218, 'a85464', '4c2c5c'))):
        dune = y0 - 8 * np.sin(xx / 53 + 2 * q) - 4 * np.sin(xx / 19 + q); m = clamp((yy - dune) / 1.5) * clamp((330 - 80 * q - xx) / 120); img = over(img, ramp(clamp((yy - dune) / 24), [(0, 'fff0b8'), (.10, a), (1, b)]), m * .9)
    # the big wheel. Nobody rides, so it stands still. It fills the gap between those who fight, as dim as the sky
    cx, cy, R = 336, 128, 78; d = np.hypot(xx - cx, yy - cy); ang = np.arctan2(yy - cy, xx - cx); steel = C('2a2254'); edge = C('5c4888')
    for f in (-1, 1): leg = abs(xx - cx - f * (yy - cy) * .42) < 3; img[leg & (yy > cy) & (yy < 262)] = steel
    spoke = (d < R) & (abs(((ang / (np.pi / 6)) + .5) % 1 - .5) * d * (np.pi / 6) < .9); img[spoke] = steel * 1.25
    for q, w in ((R, 2.2), (R - 12, 1.3), (R * .42, 1.2)): img[abs(d - q) < w] = steel * 1.3; img[(abs(d - q + w * .6) < .7) & (ang < -.3) & (ang > -2.6)] = edge
    img[d < 9] = steel * 1.6; img[d < 5] = C('d09050')
    for i in range(12):
        t = i * np.pi / 6; gx, gy = cx + R * np.cos(t), cy + R * np.sin(t) + 9; c = C(('74346a', '2c5878', '745a44')[i % 3]); cab = (np.abs((xx - gx) / 8) ** 3 + np.abs((yy - gy) / 7) ** 3) < 1; img[cab] = c; img[cab & (yy < gy - 1) & (yy > gy - 5)] = C('1c1c44'); img[(abs(xx - gx) < 9) & (abs(yy - gy + 7) < 1.4)] = c * 1.5
        lx, ly = cx + (R - 6) * np.cos(t + .26), cy + (R - 6) * np.sin(t + .26); g = np.exp(-((xx - lx) ** 2 + (yy - ly) ** 2) / 9); img = over(img, np.broadcast_to(C(LAMPS[i % 3]), img.shape), g * .55)
    for x, top, w, base, a, b in ((232, 176, 34, 224, '442c60', '342450'), (392, 170, 38, 226, '34305c', '28244c'), (300, 186, 26, 226, '3c2858', '2c2048'), (474, 178, 32, 226, '3c2c60', '2c2450')): tent(img, xx, yy, x, top, w, base, a, b)
    for x, top, w, base, a, b in ((70, 92, 92, 206, '9c3c6c', 'c89478'), (160, 146, 50, 222, '2c6480', '6c5480'), (520, 150, 46, 226, '74346c', '54487c'), (626, 128, 60, 220, '285c80', '6c5c88')): tent(img, xx, yy, x, top, w, base, a, b, .06)
    # strings of lamps, low at the sides and high in the middle
    for x0, y0, x1, y1, sag in ((-10, 70, 70, 82, 24), (70, 82, 232, 150, 30), (392, 152, 520, 140, 22), (520, 140, 650, 100, 26)):
        for i in range(40):
            t = i / 39; x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t + 4 * sag * t * (1 - t); img[(abs(xx - x) < 2.4) & (abs(yy - y) < .7)] = C('1c1440')
            if i % 4 == 2: g = (xx - x) ** 2 + (yy - y - 3) ** 2; img = over(img, np.broadcast_to(C(LAMPS[i // 4 % 3]), img.shape), clamp(np.exp(-g / 5) + .28 * np.exp(-g / 60)))
    haze = np.exp(-((yy - 226) / 16) ** 2); img = over(img, np.broadcast_to(C('7c4878'), img.shape), haze * .28)
    img = blur(img, .8); img = np.concatenate([np.repeat(img[:1], 20, 0), img]); save('fair_far', clamp(img), np.ones(img.shape[:2]), scale=2, quant=5, colours=170)


MIST = C('301c50'), C('5c3c6c')
MATS = clock.METAL | {
    'gold': ([hexc(c) for c in ('3c2034', '74402c', 'b87c38', 'e8b858', 'fce8a0')], .6), 'glass': ([hexc(c) for c in ('141c48', '244070', '3c70a0', '78b4cc', 'd8fcff')], 1.),
    'pink': ([hexc(c) for c in ('401848', '7c2c68', 'b8508c', 'e890b4')], .4), 'teal': ([hexc(c) for c in ('10304c', '1c5870', '34889c', '80c4c8')], .3), 'cream': ([hexc(c) for c in ('5c4868', '94809c', 'ccb8bc', 'f8ecdc')], .1),
    'wood': ([hexc(c) for c in ('24182c', '42303c', '6c4c4c', 'a07c68')], .1), 'bulb': ([hexc(c) for c in ('ffb0e0', 'ffe0f0', 'ffffff')], 'glow'), 'bulbs': ([hexc(c) for c in ('80e0ff', 'd0f8ff', 'ffffff')], 'glow')}
MIRRORS = [(38, .82, 20, 66), (606, .80, 19, 62), (142, .46, 17, 54), (514, .44, 17, 58), (246, .30, 14, 46), (414, .30, 15, 44)]    # place, scale, half width, height
STALLS = [(92, .56, 'pink'), (566, .54, 'teal'), (330, .24, 'teal')]
SHARDS = [(10, .95, 1), (634, .96, 2), (196, .36, 3), (468, .36, 4)]


def misty(img, k): return depth.misty(img, k, *MIST, C('141030'), C('a088bc'), .78, .60)


def mirror(a):
    """A tall mirror on a foot. It shows the evening and nobody in front of it."""
    x, k, r, tall = a; r, tall = r * k * 1.3, tall * k * 1.3; w, h = int(r * 3.4) + 10, int(tall + r) + 16; c = Canvas(w, h, w / 2, 4, yaw=62 if x < 320 else -62, pitch=6); e = np.eye(3); mid = tall * .56; s = 1.2 * k + .4
    c.hull((0, 2 * k, 0), slab(r * .5, 2 * k, r * .8, k), 'gold'); f = lambda y: c.blob((0, y, 0), (2.2 * k, tall * .46, r), 'gold')
    for z in (-1, 1): c.tube([(0, 3, z * r * .7), (0, mid * .5, z * r * 1.12), (0, mid, z * r * 1.12)], [1.8 * k], 'gold')
    side = 1 if x < 320 else 1; f(mid); c.blob((1.6 * k * side, mid, 0), (2 * k, tall * .40, r * .82), 'glass')
    for q in (-.35, .1): c.tube([(4 * k, mid + tall * .2, (q + .3) * r), (4 * k, mid - tall * .1, (q - .3) * r)], [.7 * s], 'steel')
    for i in range(7): t = np.pi * (i / 6); c.blob((2 * k, mid + np.sin(t) * tall * .47, np.cos(t) * r * 1.02), 1.5 * k + .5, 'bulb' if i % 2 else 'bulbs')
    c.cut(h - 3); return (x, k, k, False, misty(c.finish(MATS, front=1, ember=(120, 70, 140))[0], k), w / 2, h - 4)


def stall(a):
    """A stall for candy floss under a striped roof. The last cloud is still there."""
    x, k, mat = a; u = 30 * k; w, h = int(u * 3.4), int(u * 3.1) + 8; c = Canvas(w, h, w / 2, 4, yaw=54 if x < 320 else -54, pitch=9); P = lambda *v: np.array(v, float) * u
    c.hull(P(0, .42, 0), slab(.5 * u, .42 * u, u, 2 * k), mat); c.hull(P(.1, .88, 0), slab(.66 * u, .06 * u, 1.1 * u, k), 'cream')
    for s in (-1, 1): c.tube([P(.4, .9, .9 * s), P(.4, 1.9, .9 * s)], [1.3 * k], 'gold')
    for i in range(7): z = (i - 3) * .32; c.hull(P(.1, 2.02, z), [((.35, .94, 0), .12 * u), ((-.35, .94, 0), .12 * u), ((0, -1, 0), .1 * u), ((1, 0, 0), .8 * u), ((-1, 0, 0), .8 * u), ((0, 0, 1), .16 * u), ((0, 0, -1), .16 * u)], 'cream' if i % 2 else mat); c.blob(P(.86, 1.86, z), .16 * u, 'cream' if i % 2 else mat)
    for z, q in ((-.5, .2), (.1, .26)): c.tube([P(.3, .95, z), P(.3, 1.2, z)], [.7 * k], 'cream'); c.blob(P(.3, 1.3, z), q * u, 'pink')
    for i in range(4): c.blob(P(.98, 1.7, (i - 1.5) * .55), 1.3 * k + .5, 'bulbs' if i % 2 else 'bulb')
    c.cut(h - 3); return (x, k, k, False, misty(c.finish(MATS, front=1, ember=(140, 80, 130))[0], k), w / 2, h - 4)


def shards(a):
    """What is left when somebody gets cross: glass that grew out of the sand."""
    x, k, seed = a; u = 34 * k; w, h = int(u * 2.4), int(u * 2.2); c = Canvas(w, h, w / 2, 4, yaw=24, pitch=8); r = np.random.default_rng(seed)
    for i in range(6):
        z = (i - 2.5) * .26 * u; tall = u * r.uniform(.5, 1.5) * (1 - abs(i - 2.5) * .16); D = rot('z', r.uniform(-16, 16)) @ rot('x', (i - 2.5) * 9); c.hull(D @ np.array([0, tall * .5, 0]) + (0, 0, z), crag(seed * 9 + i, u * .2, tall * .62, u * .18, 14, .1), 'pink' if (i + seed) % 3 == 0 else 'glass', R=D)
    c.cut(h - 3); return (x, k, k, False, misty(c.finish(MATS, front=1)[0], k), w / 2, h - 4)


@raster.fine(2)                                                                 # its pixels are those of the screen
def mid():
    with ProcessPoolExecutor() as ex:
        jobs = [ex.submit(f, a) for f, l in ((mirror, MIRRORS), (stall, STALLS), (shards, SHARDS)) for a in l]; write('fair', [j.result() for j in jobs], 'scene_fair.py')


def ground():
    w, h = W // 2, GH // 2; yh = (212 - G0) / 2; yy, xx = np.mgrid[0:h, 0:w].astype(float); d = 40 / (yy - yh); u, v = (xx - w / 2) * d, d * 112; line = (290 - G0) / 2
    # big plates of dark glass, laid like a diamond
    s = 34.; a, b = (u + v) / s, (u - v) / s; ia, ib = np.floor(a), np.floor(b); fa, fb = a - ia, b - ib; tone = np.random.default_rng(18).random((400, 400)); t = tone[ia.astype(int) % 400, ib.astype(int) % 400]
    fine, big = noise(h, w, 7, 3, 73), noise(h, w, 70, 3, 74); pool = np.exp(-(((xx - w / 2) / 125) ** 2 + ((yy - line + 4) / 24) ** 2))
    pal = np.array([C(c) for c in ('14102c', '20183e', '302454', '44346c', '5c4c88', '8478ac')]); v0 = clamp(.26 + .20 * t + .10 * (fine - .5) + .22 * (big - .5) + .20 * pool); img = pal[np.clip((v0 * 6).astype(int), 0, 5)]
    # what is above, upside down and a little unsure
    Hs = 300; Y, X = np.mgrid[0:Hs, 0:W].astype(float); up = sky(Y, X, Hs); wob = 5 * (noise(h, w, 9, 2, 75) - .5); sy = np.clip(205 - (yy - 5) * 2.0 + wob * 3, 0, 205).astype(int); sx = np.clip(xx * 2 - 40 + wob * 2 + (t - .5) * 8, 0, W - 1).astype(int); img = over(img, up[sy, sx], .40 + .14 * t)
    lam = np.zeros((h, w, 3))
    for i, (x, k) in enumerate(((38, .82), (606, .8), (142, .46), (514, .44), (92, .56), (566, .54), (20, .9), (628, .9))):
        fy = (HORIZON + 78 * k - G0) / 2; m = np.exp(-(((xx * 2 - 40 - x + wob * 4) / (13 * k)) ** 2)) * clamp((yy - fy) / 3) * clamp(1 - (yy - fy) / (46 * k)); lam += m[..., None] * C(LAMPS[i % 3]) * .42
    img = clamp(img + np.round(lam * 6) / 6)
    seam = (np.minimum(np.minimum(fa, 1 - fa), np.minimum(fb, 1 - fb)) * s / d < .62) & (d < 9); img[seam] = img[seam] * .45 + C('100c24') * .3
    lit = (np.minimum(fa, 1 - fb) * s / d < 1.6) & ~seam & (d < 4) & (fine > .5); img[lit] = clamp(img[lit] * 1.2 + .05)
    img = xbr.double(img); H = GH; Y, X = np.mgrid[0:H, 0:W].astype(float); Y += G0; side = X / W
    img = clamp(img + (np.interp(Y, [226, 262, 310], [1, .6, 0]) * clamp(1 - side * 2.4))[..., None] * .12 * C('ff9850'))
    shade = np.interp(Y, [226, 300, 326, 350, 480], [.95, 1, .66, .32, .12])[..., None]; img = clamp(img * (shade + (1 - shade) * C('181430') * .5) + (1 - shade) * C('100c24') * .5)
    img = over(img, np.broadcast_to(C('5c3c70'), img.shape), np.interp(Y, [226, 262], [.5, 0]))
    soft = np.interp(Y, [226, 278, 296], [.6, .5, 0])[..., None]; img = img * (1 - soft) + blur(img, 2.8) * soft
    focus = np.interp(Y, [226, 312, 330, 350, 480], [0, 0, .8, 2, 4]); lv = [img] + [blur(img, k) for k in (1.2, 2.6, 5, 9)]
    save('fair_ground', clamp(sum(l * clamp(1 - np.abs(focus - i))[..., None] for i, l in enumerate(lv))), clamp((Y - 226) / 3), quant=4, colours=200)


def near():
    """The hem of a tent on either side and lamps that hang from it, out of focus."""
    H = 200; s = Sheet(H)
    for x, c in ((-6, '44204c'), (724, '1c2c50')):
        q = np.abs(s.xx - x) / 104 + clamp((140 - s.yy) / 220); s.put((q < 1) & (s.yy > 96 + 8 * np.abs(np.sin(s.xx / 11))), ramp(clamp(.5 + .3 * np.sign(np.sin(s.xx / 11)) - .4 * (s.yy - 96) / 104), [(0, '0a0816'), (.6, c), (1, '5c3c68')]))
    a = gf(s.al, 4.2); img = clamp(blur(s.img * s.al[..., None], 4.2) / np.maximum(a, .02)[..., None])
    for x, y, q, c in ((30, 118, 6, 'ff8ad8'), (62, 128, 5, 'ffe08c'), (90, 146, 4, '8fe8ff'), (690, 116, 6, '8fe8ff'), (656, 128, 5, 'ffe08c'), (628, 146, 4, 'ff8ad8')):
        d = np.hypot(s.xx - x, s.yy - y); k = clamp(1.3 - d / q); img = over(img, np.broadcast_to(C(c), img.shape), k); a = np.maximum(a, k * .7)
    save('fair_near', img, clamp(a * 1.05), scale=4)


def rays():
    """Two search lights that look for guests, one pink and one blue."""
    h, w = 90, 180; yy, xx = np.mgrid[0:h, 0:w].astype(float); img = np.zeros((h, w, 3)); al = np.zeros((h, w))
    for x0, lean, c in ((22, .42, 'ff8ad8'), (158, -.40, '8fe8ff')):
        y = h - yy; m = np.exp(-((xx - x0 - lean * y) / (3 + .10 * y)) ** 2) * np.interp(yy, [0, 20, 62, 72], [0, .7, 1, 0]); img += m[..., None] * C(c); al += m
    save('fair_rays', clamp(img / np.maximum(al, .02)[..., None]), clamp(gf(al, 1.1) * .30))


if __name__ == '__main__':
    for t in sys.argv[1:] or ['far', 'mid', 'ground', 'near', 'rays']: globals()[t]()
