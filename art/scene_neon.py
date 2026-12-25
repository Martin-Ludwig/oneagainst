"""Paints the layers of the Neon Alley: a wet back street between shop signs, with towers of
a thousand windows behind it."""
import sys
import numpy as np
from scipy.ndimage import gaussian_filter as gf
from scene import C, G0, GH, W, blur, clamp, noise, over, ramp, save
from scene_cinder import Sheet

BRICK = [(0, '0c0a20'), (.4, '1c1638'), (.72, '3a2852'), (1, '8c5480')]
STEEL = [(0, '0a0c20'), (.4, '1a2042'), (.7, '38446c'), (1, '90a8d0')]
CLOTH = [(0, '3c1038'), (.5, '8c2050'), (1, 'f07080')]
CY, PK, YE, VI, GR = '19f0e0', 'ff2e93', 'ffd84a', '8c5cff', '6cff9c'
CX = 372        # where the alley ends

# The signs: middle, half size, color of the frame, of the picture, and what it shows.
SIGNS = [
    (112, 96, 17, 62, PK, CY, 'glyphs'), (176, 58, 27, 20, YE, PK, 'bowl'), (66, 176, 25, 17, CY, YE, 'cat'), (166, 150, 15, 34, CY, PK, 'glyphs'), (222, 104, 14, 30, VI, YE, 'glyphs'), (212, 172, 19, 12, PK, CY, 'arrow'),
    (612, 88, 18, 58, CY, PK, 'glyphs'), (546, 52, 26, 20, PK, CY, 'eye'), (654, 178, 26, 17, YE, PK, 'fish'), (556, 146, 15, 36, YE, CY, 'glyphs'), (504, 108, 13, 28, PK, GR, 'glyphs'), (510, 172, 18, 12, CY, YE, 'heart'),
]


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
    save('neon_far', clamp(blur(img, 1.9)), scale=2, quant=4)


def mid():
    H = 300; s = Sheet(H); yy, xx = s.yy, s.xx; r = np.random.default_rng(3)
    # houses on both sides, each a step nearer to the end of the alley
    for x0, x1, top, cols, seed in ((196, 268, 46, BRICK, 5), (470, 536, 38, BRICK, 6), (120, 214, 8, STEEL, 7), (520, 616, 14, STEEL, 8), (-5, 138, -5, BRICK, 9), (590, 725, -5, BRICK, 10)):
        m = (xx >= x0) & (xx < x1) & (yy > top); row = np.floor(yy / 6); joint = (yy % 6 < 1) | ((xx + 7 * (row % 2)) % 14 < 1)
        inner = clamp(1 - np.minimum(abs(xx - (x1 if x0 < 300 else x0)), 40) / 40)
        s.put(m, ramp(clamp(.27 + .22 * inner + .26 * (noise(H, W, 24, 3, seed) - .5) - .10 * joint + .05 * np.sin(row * 2.3 + np.floor(xx / 14) * 4)), cols))
        s.put((xx >= x0 - 3) & (xx < x1 + 3) & (abs(yy - top) < 3), ramp(np.full(xx.shape, .6), cols))
        for wy in range(int(max(top, 0)) + 20, 190, 34):      # windows with somebody in some of them
            for wx in range(int(x0) + 14, int(x1) - 8, 25):
                w = (abs(xx - wx) < 7) & (abs(yy - wy) < 9.5); s.put((abs(xx - wx) < 8.6) & (abs(yy - wy) < 11), C('0c0a20'))
                c = r.choice(['ffc870', '58d8d8', 'e060a0', '141238', '141238', '141238']); s.put(w, ramp(clamp(.55 + .45 * (wy + 9 - yy) / 18), [(0, c), (1, c)]) * (.55 + .45 * clamp((yy - wy + 12) / 20))[..., None])
                s.put((abs(xx - wx) < .7) & (abs(yy - wy) < 9.5), C('0c0a20'))
                if r.random() < .3: s.block(wx - 9, wy + 11, wx + 9, wy + 20, STEEL, .30); s.put((abs(xx - wx) < 7) & (abs(yy - wy - 15.5) < 3) & (yy % 2 < 1), C('0c0e20'))
    for x in (8, 146, 262, 474, 596, 712): s.post(x, 3.4, -5, 262, STEEL, bands=((60, 1.5), (150, 1.5)))             # pipes
    for x0, x1, y in ((24, 104, 128), (628, 704, 132)):                                                             # balconies
        s.block(x0, y, x1, y + 3, STEEL, .5); s.put((xx > x0) & (xx < x1) & (yy > y - 15) & (yy < y) & (((xx - x0) % 6 < 1.4) | (yy < y - 13)), ramp(np.full(xx.shape, .55), STEEL))
    # shops at the bottom, warm inside
    for x0, x1, c in ((-5, 128, 'ffb050'), (602, 725, 'ff70a0'), (150, 236, '50d8e0'), (498, 580, 'ffc860')):
        t = clamp((yy - 204) / 50); s.put((xx > x0) & (xx < x1) & (yy > 202) & (yy < 262), ramp(clamp(.9 - .5 * t + .5 * (noise(H, W, 12, 3, int(x0) + 60) - .5)), [(0, '28103c'), (.5, c), (1, 'fff4d0')]))
        for x in range(int(x0) + 6, int(x1), 24): s.put((abs(xx - x) < 2) & (yy > 202) & (yy < 262), C('140c28'))
        s.put((xx > x0) & (xx < x1) & (yy > 243) & (yy < 262), ramp(clamp(.34 + .2 * noise(H, W, 9, 2, 4)), BRICK))
        for i in range(3): x = r.uniform(x0 + 14, x1 - 14); s.put((np.hypot(xx - x, yy - 224) < 6) | (abs(xx - x) < 9 - 4 * clamp((236 - yy) / 8)) & (yy > 230) & (yy < 244), C('1c1030'))
        k = (yy - 193) / 14; s.put((xx > x0 - 4 * k) & (xx < x1 + 4 * k) & (k > 0) & (k < 1 + .22 * (np.sin(xx * .52) > 0)), np.where((np.floor(xx / 11) % 2 == 0)[..., None], ramp(clamp(.75 - .4 * k), CLOTH), ramp(clamp(.95 - .4 * k), [(0, '3c3058'), (1, 'e8d8e8')])))
    # cables from house to house
    for x0, y0, x1, y1, sag in ((130, 20, 604, 34, 40), (196, 62, 536, 48, 30), (100, 8, 520, 70, 52), (262, 96, 478, 88, 14)):
        t = clamp((xx - x0) / (x1 - x0)); y = y0 + (y1 - y0) * t + sag * 4 * t * (1 - t); s.put((abs(yy - y) < 1.1) & (xx > x0) & (xx < x1), C('0c0a1c'))
        if sag in (30, 14):
            for i in range(1, 9):                              # paper lamps
                u = i / 9; x = x0 + (x1 - x0) * u; yl = y0 + (y1 - y0) * u + sag * 4 * u * (1 - u) + 6; d = np.hypot(xx - x, (yy - yl) * .85); s.put(d < 4.6, ramp(clamp(1.1 - d / 6), [(0, 'c02848'), (.6, 'ff7850'), (1, 'fff0b0')]))
    for x, y, w, h, frame, tube, kind in SIGNS:                # boards first
        s.put((abs(xx - x) < w + 3) & (abs(yy - y) < h + 3), C('08061a')); s.put((abs(xx - x) < w) & (abs(yy - y) < h), ramp(clamp(.16 + .2 * (yy - y + h) / (2 * h)), STEEL))
    a = gf(s.al, 1.0); img = clamp(blur(s.img * s.al[..., None], 1.0) / np.maximum(a, .02)[..., None])
    for i, (x, y, w, h, frame, tube, kind) in enumerate(SIGNS):
        box = np.maximum(abs(xx - x) - w + 1, abs(yy - y) - h + 1); img = tubes(img, abs(box), frame, .9); img = tubes(img, picture(kind, xx - x, yy - y, (w, h), i + 40), tube)
        img = clamp(img + (np.exp(-(np.maximum(box, 0) / 26) ** 1.6) * .20)[..., None] * C(frame))
    for x, q in ((150, 7), (590, 11)):                         # steam from the kitchens
        n = noise(H, W, 26, 4, q); p = np.exp(-((xx - x - 8 * np.sin(yy / 24 + q)) / (9 + (262 - yy) * .17)) ** 2) * clamp((262 - yy) / 20) * clamp((yy - 60) / 120) * clamp((n - .30) * 2.4)
        img = over(img, np.broadcast_to(C('d890d0' if q == 7 else '80c8e0'), img.shape), p * .55)
    img = blur(img, .7); a = np.maximum(gf(a, .5), 0)
    save('neon_mid', img, clamp(a) * clamp((262 - yy) / 10), scale=2, quant=6)


def mirrored(h, w, blurred):
    """The light of the signs as wet ground gives it back: long streaks below each of them. In half size."""
    yy, xx = np.mgrid[0:h, 0:w].astype(float); out = np.zeros((h, w, 3)); wob = 3.0 * (noise(h, w, 6, 3, 77) - .5)
    for i, (x, y, sw, sh, frame, tube, kind) in enumerate(SIGNS):
        px = (x - CX) * (1 + .0045 * yy * 2) / 2 + CX / 2; y0 = (236 - G0) / 2 + (200 - y) * .16; L = 13 + sh * .42
        m = np.exp(-(np.abs(xx + wob * (1 + yy / 40) - px) / (sw * .30 * (1 + yy / 110) + blurred)) ** 2.4) * np.exp(-((yy - y0 - L * .6) / L) ** 2)
        ripple = .55 + .45 * np.sin(yy * 1.9 + 4 * noise(h, w, 14, 2, 78 + i)); out = np.maximum(out, (m * ripple)[..., None] * C(frame if i % 3 else tube))
    for x, wd, c in ((60, 34, 'ffa850'), (192, 22, '50d8e0'), (538, 22, 'ffc860'), (664, 34, 'ff70a0'), ):
        px = (x - CX) * (1 + .009 * yy) / 2 + CX / 2; out = np.maximum(out, (np.exp(-((xx + wob - px) / wd) ** 2) * np.exp(-(yy / 20) ** 2) * .8)[..., None] * C(c))
    for x, wd, L, c in ((CX, 70, 44, 'c0509c'), (268, 5, 34, 'ff9050'), (300, 7, 46, 'ffd070'), (330, 4, 30, 'ff7850'), (352, 5, 50, 'ff50a8'), (388, 4, 34, 'ff9050'), (420, 6, 40, '70e0f0'), (446, 4, 30, 'ff7850'), (474, 7, 44, 'ffd070')):    # the street behind and the paper lamps
        px = (x - CX) * (1 + .012 * yy) / 2 + CX / 2; ripple = .5 + .5 * np.sin(yy * 1.7 + 5 * noise(h, w, 12, 2, int(x))); out = np.maximum(out, (np.exp(-((xx + 1.6 * wob - px) / wd) ** 2) * np.exp(-(yy / L) ** 2) * (.62 if wd == 70 else .85 * ripple))[..., None] * C(c))
    return out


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
    img = np.kron(img, np.ones((2, 2, 1))); Y = np.mgrid[0:GH, 0:W][0].astype(float) + G0
    shade = np.interp(Y, [226, 300, 326, 350, 480], [1, 1, .66, .32, .12])[..., None]
    img = clamp(img * (shade + (1 - shade) * C('201438') * .5) + (1 - shade) * C('100c24') * .5)
    img = over(img, np.broadcast_to(C('d8589c'), img.shape), np.interp(Y, [226, 256], [.36, 0]))
    focus = np.interp(Y, [226, 246, 264, 276, 308, 322, 345, 380, 480], [2.2, 1.4, .5, 0, 0, .7, 2, 3.2, 4])
    lv = [img] + [blur(img, k) for k in (1.2, 2.6, 5, 9)]; out = sum(l * clamp(1 - np.abs(focus - i))[..., None] for i, l in enumerate(lv))
    save('neon_ground', clamp(out), clamp((Y - 226) / 16), quant=4, colours=256)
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
    v = gf(glow + fan, 1.4); save('neon_rays', clamp(C('ff5cb0') * (1 - t) + C('60d0ff') * t), clamp(v * .8))


if __name__ == '__main__':
    for t in sys.argv[1:] or ['far', 'mid', 'ground', 'near', 'rays']: globals()[t]()
