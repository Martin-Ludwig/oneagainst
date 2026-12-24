"""Paints the layers of the Jungle: a hollow under old trees, a waterfall far behind."""
import sys
import numpy as np
from scipy.ndimage import gaussian_filter as gf
from scipy.spatial import cKDTree
from scene import C, G0, GH, W, blur, clamp, crown, noise, over, ramp, save
from scene_cinder import Sheet

BARK = [(0, '0a1218'), (.35, '1c2628'), (.6, '3c3c30'), (.82, '7c6a40'), (1, 'f0cc78')]
LEAF = [(0, '071a1c'), (.30, '0e3432'), (.55, '1c5a40'), (.78, '4c9040'), (1, 'd4dc6c')]
DEEP = [(0, '06141a'), (.5, '0c2a2c'), (1, '1c4c3c')]


def leaf(s, x, y, ang, L, wd, cols, bend=0., gain=1., slits=0, seed=0):
    """A huge leaf from its stalk at x, y in direction ang (degrees, up is positive)."""
    a = np.radians(ang); ux, uy = np.cos(a), -np.sin(a)
    u = ((s.xx - x) * ux + (s.yy - y) * uy) / L; v = ((s.xx - x) * uy - (s.yy - y) * ux) / wd     # v > 0 is above for a leaf to the right
    v = v - bend * u * u
    prof = np.where((u > 0) & (u < 1), np.sin(np.pi * clamp(u) ** .72) ** .8, 0)
    m = (abs(v) < prof) & (u > 0) & (u < 1)
    if slits:   # torn like those of a banana, or cut like a monstera
        k = (u * slits - .35 * abs(v)) % 1; m &= ~((k < .20) & (abs(v) > .34 * prof + .10 * np.sin(np.floor(u * slits) * 5 + seed)))
    lit = np.sign(ux) * v
    t = .40 + .20 * lit * (1 if abs(ux) > .3 else 0) + .14 * u + .10 * np.cos((u * 11 - abs(v) * 2.2) * 2 * np.pi) * (abs(v) > .08) + .10 * (noise(s.h, W, 14, 2, seed + 7) - .5)
    t = t - .20 * (v < 0) * (ux > 0) - .20 * (v > 0) * (ux < 0)
    rib = (abs(v) < .06 + .8 / wd) & (u < .96); t = np.where(rib, t + .26, t)
    s.put(m, ramp(clamp(t * gain), cols))


def vine(s, pts, w, cols, leaves=0, seed=0):
    """A liana through pts, with leaves hanging from it."""
    r = np.random.default_rng(seed); P = np.array(pts, float); t = np.linspace(0, 1, 260); n = len(P) - 1
    from math import comb
    q = sum(comb(n, i) * (t ** i * (1 - t) ** (n - i))[:, None] * P[i] for i in range(n + 1))
    for i, (x, y) in enumerate(q):
        x0, x1, y0, y1 = int(max(x - w - 1, 0)), int(min(x + w + 2, W)), int(max(y - w - 1, 0)), int(min(y + w + 2, s.h))
        if x1 <= x0 or y1 <= y0: continue
        dx, dy = s.xx[y0:y1, x0:x1] - x, s.yy[y0:y1, x0:x1] - y; m = np.hypot(dx, dy) < w
        s.img[y0:y1, x0:x1][m] = ramp(clamp(.42 + .28 * (dx - dy) / w + .14 * np.sin(i * .55)), cols)[m]; s.al[y0:y1, x0:x1][m] = 1
    for _ in range(leaves):
        x, y = q[r.integers(6, 254)]; leaf(s, x, y, -90 + r.normal(0, 40), 9 + 9 * r.random(), 3.4 + 2 * r.random(), LEAF, gain=.7 + .6 * r.random(), seed=int(r.integers(99)))


def far():
    H = 300; yy, xx = np.mgrid[0:H, 0:W].astype(float)
    img = ramp(yy / H, [(0, '5c9484'), (.22, 'a4bc84'), (.48, 'e8cc7c'), (.72, 'f0cc74'), (1, 'd8bc70')])
    img = clamp(img + np.exp(-(((xx - 520) / 170) ** 2 + ((yy - 60) / 100) ** 2))[..., None] * C('ffc860') * .30)
    # the cliff the river falls from
    top = 92 + 26 * (noise(1, W, 70, 4, 31)[0] - .5) + 40 * clamp((np.abs(xx[0] - 372) - 150) / 160) ** 2
    m = clamp((yy - top) / 2); rock = noise(H, W * 3, 26, 4, 32)[:, ::3] * .7 + noise(H, W, 40, 3, 33) * .3
    img = over(img, ramp(clamp(.10 + .75 * rock + .10 * (yy - top) / 120), [(0, '245858'), (.5, '447c6c'), (1, '9cb47c')]), m * .95)
    r = np.random.default_rng(6); al = np.zeros((H, W)); t = img.copy()
    for i in range(34):
        x = i * 22 + r.integers(-8, 8); s = 9 + 10 * r.random()
        if abs(x - 368) < 22: continue
        crown(t, al, x, np.interp(x, np.arange(W), top) - s * .3, s * 1.2, s, C('24605c'), C('4c8c68'), C('b8c874'), 26, 5, 300 + i)
    img = over(img, t, al * .9)
    # the fall itself, in steps, and the cloud where it lands
    c = 366 + 3 * np.sin(yy / 17); wd = 13 + 8 * clamp((yy - 100) / 110) + 5 * (yy > 146)
    st = noise(H, W * 5, 46, 3, 34)[:, ::5]; fall = clamp((wd - abs(xx - c)) / 3) * clamp((yy - 90) / 6) * clamp((216 - yy) / 12)
    img = over(img, ramp(clamp(.35 + 1.1 * (st - .3)), [(0, '7cbcc0'), (.5, 'c8ecec'), (1, 'ffffff')]), fall * .96)
    m = clamp(1.2 - (((xx - 366) / 62) ** 2 + ((yy - 208) / 24) ** 2)) * (.6 + .8 * (noise(H, W, 22, 3, 35) - .3)); img = over(img, np.broadcast_to(C('dcecd0'), img.shape), clamp(m) * .75)
    # giants that stick out of the green sea
    s = Sheet(H); HZ = [(0, '174c4c'), (.5, '2f7060'), (1, 'b4c470')]
    for x, y0, w, L, ln in ((262, 74, 3.5, 46, 5), (486, 64, 3.5, 50, -4), (440, 126, 3, 32, 8), (306, 132, 3, 30, -7), (556, 40, 4, 58, -6), (176, 44, 4, 56, 5)):    # palms above the green sea
        s.post(x - ln * (236 - y0) / 100, w, y0, 236, HZ, lean=ln, flare=.5)
        for i, a in enumerate((-46, -14, 12, 38, 66, 96, 122, 148, 172, 200, 228)): leaf(s, x, y0, a, L * (.86 + .24 * ((i * .618) % 1)), L * .13, HZ, (-.9 if abs(a) < 90 else .9) * L / 18, .8 + .5 * (a < 90), 12, i)
    img = over(img, s.img, s.al * .92)
    haze = np.exp(-((yy - 206) / 36) ** 2); img = over(img, np.broadcast_to(C('ecc878'), img.shape), haze * .34)
    # the wall of the forest closes from both sides
    for dark, mid, light, base, gap, seed, lf in (('123f42', '2c6c50', 'a8b858', 208, 118, 500, 7), ('082a2e', '17493c', '6c8c3c', 228, 166, 600, 8)):
        al = np.zeros((H, W)); t = img.copy()
        for i in range(30):
            x = i * 26 - 10 + r.integers(-8, 8); e = clamp((abs(x - 372) - gap * .52) / 200); s0 = 16 + 80 * e ** .8 + 10 * r.random()
            for y in np.arange(base, base - s0 * 1.9, -26): crown(t, al, x + r.normal(0, 6), y, 24, 20, C(dark), C(mid), C(light) if y < base - s0 else C(mid) * .6 + C(light) * .4, 26, lf, seed + i * 7 + int(y))
        img = over(img, t, al)
    haze = np.exp(-((yy - 226) / 16) ** 2) + .6 * np.exp(-(((xx - 372) / 130) ** 2 + ((yy - 206) / 34) ** 2)); img = over(img, np.broadcast_to(C('fbe090'), img.shape), clamp(haze * .42))
    save('jungle_far', clamp(blur(img, 2.4)), scale=4, quant=3)


def mid():
    H = 300; s = Sheet(H); yy, xx = s.yy, s.xx; r = np.random.default_rng(9)
    al = np.zeros((H, W)); t = np.zeros((H, W, 3))
    P = (C('06181c'), C('0f3834'), C('2c6a3c'))
    # darkness between the trunks, for those who watch
    for i, (x, y, rx, ry, n) in enumerate(((20, 190, 90, 70, 200), (132, 206, 60, 52, 110), (700, 190, 90, 74, 200), (596, 206, 56, 50, 110), (228, 240, 44, 18, 40), (508, 242, 44, 16, 40))): crown(t, al, x, y, rx, ry, *P, n, 13, 700 + i)
    s.img, s.al = t, al
    def giant(x, w, lean, seed):
        s.post(x, w, -5, 262, BARK, lean=lean, flare=.55)
        for k, (dx, hh) in enumerate(((-1.9, 74), (-1.0, 50), (.9, 56), (2.0, 84))):       # roots like walls
            q = clamp((yy - (262 - hh)) / hh); c = x + lean * (262 - yy) / 100 + dx * w * (.35 + 1.0 * q ** 2.2); m = (abs(xx - c) < 4 + 6 * q) & (q > 0) & (yy < 262)
            s.put(m, ramp(clamp(.34 + .36 * (xx - c) / (4 + 6 * q) + .3 * (noise(H, W, 11, 3, seed + k) - .5)), BARK))
        moss = (s.al > 0) & (abs(xx - x - lean * (262 - yy) / 100) < w) & (noise(H, W, 26, 3, seed + 9) > .56) ; s.img[moss] = ramp(clamp(.35 + .5 * (xx - x + w) / (2 * w) + .3 * (noise(H, W, 5, 2, seed) - .5)), LEAF)[moss]
    s.post(196, 7, -5, 252, BARK, lean=-3, flare=.7); s.post(548, 8, -5, 252, BARK, lean=4, flare=.7)
    giant(60, 27, 6, 11); giant(668, 31, -7, 12)
    # an old trunk that lies in the light
    c = 236 - .06 * (xx - 330) + 2 * np.sin(xx / 19); d = (yy - c) / (13 - .022 * (xx - 262)); m = (abs(d) < 1) & (xx > 262 - 6 * (1 - d * d)) & (xx < 446 + 6 * np.sin(yy))
    s.put(m, ramp(clamp(.52 - .30 * d + .3 * (noise(H, W * 1, 9, 3, 21) - .5)), BARK)); mm = m & (d < -.15 + .9 * (noise(H, W, 18, 3, 22) - .5)); s.img[mm] = ramp(clamp(.62 - .30 * d + .4 * (noise(H, W, 5, 2, 23) - .5)), LEAF)[mm]
    # lianas
    vine(s, [(70, 8), (190, 130), (330, -6)], 3.0, BARK, 9, 1); vine(s, [(196, 20), (150, 150), (74, 60)], 2.2, BARK, 6, 2)
    vine(s, [(420, -8), (540, 118), (660, 20)], 3.2, BARK, 9, 3); vine(s, [(548, 30), (610, 130), (672, 84)], 2.2, BARK, 5, 4)
    for x, y1, sd in ((116, 128, 5), (232, 78, 6), (250, 104, 7), (500, 92, 8), (600, 122, 9), (482, 62, 10), (20, 150, 11), (712, 140, 12)):
        vine(s, [(x, -6), (x + 7, y1 * .5), (x - 4, y1)], 1.7, BARK, 5, sd)
        leaf(s, x - 4, y1, -96, 15, 5, LEAF, gain=1.1, seed=sd)
    # leaves as large as boats
    for i, (x, y, a, L, w, b, g, k) in enumerate((
            (-8, 96, 14, 128, 25, -.5, .86, 9), (-10, 150, -14, 122, 24, -.4, 1.05, 8), (-6, 40, -20, 150, 27, -.4, .80, 0), (30, 262, 62, 104, 20, -.5, .92, 8), (6, 262, 38, 120, 20, -.6, .70, 0), (92, 262, 74, 74, 15, -.5, .80, 7), (140, 262, 48, 62, 12, -.6, .96, 0),
            (728, 90, 166, 134, 26, .5, 1.22, 9), (730, 146, 196, 124, 24, .4, .84, 8), (728, 34, 200, 156, 28, .4, .94, 0), (690, 262, 118, 108, 21, .5, 1.25, 8), (716, 262, 142, 120, 20, .6, .80, 0), (622, 262, 104, 76, 15, .5, .96, 7), (578, 262, 134, 60, 12, .6, 1.08, 0),
            (110, -14, -58, 86, 18, .2, 1.1, 0), (170, -16, -80, 66, 15, .2, .84, 7), (238, -16, -66, 58, 13, .1, .90, 0), (318, -14, -84, 40, 11, .1, 1.0, 0), (410, -14, -100, 42, 11, .1, 1.04, 0), (470, -14, -112, 62, 14, .1, 1.0, 0), (546, -16, -98, 74, 16, .2, .98, 7), (612, -14, -122, 88, 18, .2, .90, 0))):
        leaf(s, x, y, a, L, w, LEAF, b, g, k, i)
    for x, n, L, g in ((204, 7, 40, .8), (236, 6, 30, 1.0), (474, 6, 32, 1.05), (516, 7, 42, .95), (300, 5, 20, 1.0), (420, 5, 22, 1.1)):           # ferns at their feet
        for i in range(n): leaf(s, x, 262, 20 + 140 * (i + .5) / n, L * (.8 + .3 * r.random()), 5, LEAF, .3, g * (.8 + .4 * r.random()), 9, i)
    a = gf(s.al, 2.0); img = clamp(blur(s.img * s.al[..., None], 2.0) / np.maximum(a, .02)[..., None])
    for i in range(40):        # the sun comes through in drops
        side = r.random() < .6; x = r.normal(640, 56) if side else r.normal(150, 70); y = abs(r.normal(46, 40)); q = 2.5 + 5 * r.random()
        d = np.hypot(xx - x, yy - y); disc = clamp(q - d + .5) * (.55 + .45 * clamp((d / q) ** 3)) * (.15 + .4 * r.random()) * clamp(a * 1.4); img = clamp(img + disc[..., None] * C('ffdc78'))
    save('jungle_mid', img, clamp(a) * clamp((262 - yy) / 14), scale=2, quant=9)


def ground():
    w, h = W // 2, GH // 2; yh = (212 - G0) / 2; yy, xx = np.mgrid[0:h, 0:w].astype(float); d = 40 / (yy - yh); u, v = (xx - w / 2) * d, d
    line = (290 - G0) / 2; ui, vi = np.clip((u * 3.2 + 600).astype(int), 0, 1199), np.clip((v * 38).astype(int), 0, 399)
    base, fine = noise(400, 1200, 60, 4, 61)[vi, ui], noise(400, 1200, 12, 3, 62)[vi, ui]; r = np.random.default_rng(5)
    moss = np.array([C(c) for c in ('081c20', '0e2e2c', '164434', '2a5e38', '568238', 'a4a848')]); soil = np.array([C(c) for c in ('14141a', '221e22', '342a2a', '4e3c32', '76583c', 'b48c50')])
    sun = np.exp(-(((xx - 215) / 92) ** 2 + ((yy - line + 4) / 22) ** 2)); dap = clamp((noise(h, w, 20, 2, 63) - .55) * 6) * .15
    t = clamp(.26 + .8 * (base - .5) + .5 * (fine - .5) + .24 * sun + dap); img = moss[np.clip((t * 6).astype(int), 0, 5)]
    for y in range(2, h):       # moss is short, a few blades stand out
        size = 1 + (y - yh) / 26
        for _ in range(int(w * .07)):
            x = r.integers(1, w - 1); k = int(np.clip(t[y, x] * 6 + r.normal(.6, .8), 0, 5))
            for j in range(int(size * (.6 + r.random()) + .5)):
                if y - j >= 0: img[y - j, x] = moss[min(k + (j > 1), 5)]
    wob = 6 * (noise(1, w, 46, 3, 64)[0] - .5) * 2
    lane = np.exp(-np.abs((yy - line - .5 - wob) / 7.2) ** 3) * clamp(1.15 - ((xx - w / 2) / (w * .47)) ** 6) * clamp(-.05 + 1.65 * noise(h, w, 15, 3, 65))
    st = clamp(.34 + .55 * (fine - .5) + .26 * sun + dap * 1.6); m = lane > .40 + .18 * r.random((h, w)); img[m] = soil[np.clip((st * 6).astype(int), 0, 5)][m]
    # puddles keep a piece of the sky
    for x, y, a, b in ((178, line - 9, 24, 2.6), (62, line + 8, 20, 2.6), (300, line + 9, 22, 2.8), (252, line - 14, 13, 1.6), (112, line - 12, 12, 1.5)):
        q = ((xx - x) / a) ** 2 + ((yy - y) / b) ** 2 + .9 * (noise(h, w, 8, 2, int(x)) - .5); m = q < 1
        img[m] = ramp(clamp(.80 - .50 * q + .50 * (noise(h, w * 4, 16, 2, int(x) + 1)[:, ::4] - .5) - .25 * (yy < y)), [(0, '123034'), (.5, '2c5c54'), (.78, '7c9c68'), (1, 'f0dc94')])[m]; e = (q >= 1) & (q < 1.5); img[e] = img[e] * .55
    # roots that cross the hollow
    bark = np.array([C(c) for c in ('16141a', '2c2622', '4c3e2c', '745c38', 'a88850', 'e4c478')])
    def root(pts, r0, r1):
        P = np.array(pts, float); T = np.linspace(0, 1, 160); q = np.stack([np.interp(T, np.linspace(0, 1, len(P)), P[:, k]) for k in (0, 1)], -1); q = np.stack([gf(q[:, k], 7, mode='nearest') for k in (0, 1)], -1)
        dist, i = cKDTree(q).query(np.stack([xx, yy], -1).reshape(-1, 2)); dist, i = dist.reshape(h, w), i.reshape(h, w); rad = r0 + (r1 - r0) * T[i]
        m = dist < rad; side = (yy - q[i][..., 1]) / rad; k = clamp(.50 - .42 * side + .5 * (fine - .5) + .2 * sun)
        sh = (dist < rad + 1.6) & (yy > q[i][..., 1]) & ~m; img[sh] = img[sh] * .45
        img[m] = bark[np.clip((k * 6).astype(int), 0, 5)][m]; g = m & (side < -.1) & (noise(h, w, 9, 2, int(pts[0][0]) + 70) > .52); img[g] = moss[np.clip((k * 6 + .6).astype(int), 0, 5)][g]
    root([(-4, 8), (22, 14), (52, 12), (86, 20), (112, 21)], 5.5, .9); root([(-4, 15), (18, 25), (40, 36), (66, 40)], 4.5, .8); root([(40, 13), (62, 7), (96, 9), (126, 6)], 2.6, .6)
    root([(364, 9), (338, 14), (306, 12), (276, 20), (256, 19)], 6, .9); root([(364, 18), (340, 28), (322, 38), (292, 44)], 5, .8); root([(318, 13), (290, 7), (250, 10), (226, 7)], 2.6, .6)
    # leaves that fell
    litter = ('6c3424', 'a05a2c', 'c08c3c', '6c702c', '4c2c28', '98903c')
    for _ in range(230):
        y = int(2 + (h * .62) * r.random() ** 1.1); x = int(r.integers(3, w - 6)); L = 1.6 + (y - yh) / 15; a = r.random() * np.pi; c = C(litter[r.integers(6)]) * (.55 + .5 * st[y, x] + .35 * r.random())
        for j in np.linspace(-1, 1, 7):
            X, Y = x + np.cos(a) * j * L, y + np.sin(a) * j * L * .30 + abs(j) * .4
            if 0 <= int(X) < w and 0 <= int(Y) < h - 1: img[int(Y), int(X)] = clamp(c * (1.15 if j > 0 else .8)); img[int(Y) + 1, int(X)] *= .6
    img = np.kron(img, np.ones((2, 2, 1))); H = GH; Y, X = np.mgrid[0:H, 0:W].astype(float); Y += G0
    shade = np.interp(Y, [226, 300, 326, 350, 480], [1, 1, .62, .30, .11])[..., None]; side = (1 - .42 * clamp((abs(X - 372) - 150) / 190))[..., None]
    img = clamp(img * side * np.array([1.06, 1, .86]) * (shade + (1 - shade) * C('0c2424') * .5) + (1 - shade) * C('08181a') * .4)
    img = over(img, np.broadcast_to(C('e0c070'), img.shape), np.interp(Y, [226, 254], [.42, 0]) * np.exp(-((X - 372) / 260) ** 2))
    focus = np.interp(Y, [226, 246, 264, 276, 308, 322, 345, 380, 480], [2.2, 1.4, .5, 0, 0, .7, 2, 3.2, 4]); lv = [img] + [blur(img, q) for q in (1.2, 2.6, 5, 9)]
    out = sum(l * clamp(1 - np.abs(focus - i))[..., None] for i, l in enumerate(lv))
    save('jungle_ground', clamp(out), clamp((Y - 226) / 16), quant=4, colours=96)


def lava():
    """Sunlight that finds its way to the ground. The game lets it come and go."""
    w, h = W // 2, GH // 2; yy, xx = np.mgrid[0:h, 0:w].astype(float); r = np.random.default_rng(14); v = np.zeros((h, w))
    for _ in range(46):
        x, y = r.normal(212, 78), 4 + 40 * r.random(); a = (3 + 9 * r.random()) * (.5 + y / 40); q = np.hypot((xx - x) / a, (yy - y) / (a * .26)); v = np.maximum(v, clamp((1.05 - q) * 3) * (.35 + .65 * r.random()))
    v *= np.interp(yy, [0, 6, 46, 58], [.2, 1, 1, 0]); v = np.round(v * 3) / 3 * .75 + gf(v, 3) * .5
    save('jungle_lava', clamp(v[..., None] * C('b88c34') * .62 + gf(v, 7)[..., None] * C('806020') * .35), quant=14)


def near():
    H = 200; s = Sheet(H); D = [(0, '030c10'), (.5, '0a2422'), (1, '1c4a34')]
    for i, (x, y, a, L, w, b, k) in enumerate(((-20, 210, 58, 170, 26, -.6, 8), (-10, 214, 28, 170, 22, -.7, 0), (30, 212, 78, 110, 17, -.4, 7), (-30, 130, 16, 110, 18, -.5, 0), (90, 214, 44, 90, 13, -.6, 0),
                                               (742, 210, 122, 176, 27, .6, 8), (730, 214, 152, 170, 22, .7, 0), (690, 212, 100, 112, 17, .4, 7), (752, 126, 166, 112, 18, .5, 0), (628, 214, 136, 90, 13, .6, 0))): leaf(s, x, y, a, L, w, D, b, .9, k, i)
    a = gf(s.al, 4.2); img = clamp(blur(s.img * s.al[..., None], 4.2) / np.maximum(a, .02)[..., None])
    for x, y, q, c in ((70, 104, 7, 'd84838'), (44, 128, 5, 'f08048'), (664, 100, 7, 'd84838'), (694, 132, 5, 'f08048'), (630, 140, 4, 'e8b048')):
        k = clamp(1.3 - np.hypot(s.xx - x, s.yy - y) / q); img = over(img, np.broadcast_to(C(c) * .7, img.shape), k); a = np.maximum(a, k * .8)
    save('jungle_near', img, clamp(a * 1.05), scale=4, quant=3)


def rays():
    h, w = 90, 180; yy, xx = np.mgrid[0:h, 0:w].astype(float); sx, sy = 150, -30
    ang = np.degrees(np.arctan2(yy - sy, sx - xx)); dist = np.hypot(xx - sx, yy - sy); v = np.zeros((h, w))
    for a0, wd, p in ((38, 1.4, .7), (43, 2.4, 1), (50, 1.2, .6), (55, 2.8, 1.0), (63, 1.5, .7), (70, 3.0, .9), (80, 1.8, .6), (92, 2.6, .7), (104, 2, .5)): v += p * np.exp(-((ang - a0) / wd) ** 2)
    v *= np.exp(-dist / 130) * clamp((h - yy) / 30); mist = np.exp(-(((xx - 92) / 60) ** 2 + ((yy - 62) / 11) ** 2)) * .30
    v = gf(v, .8) * .50 + mist * .5; save('jungle_rays', np.broadcast_to(C('ffdc88'), (h, w, 3)) * 1., clamp(v), quant=5)


if __name__ == '__main__':
    for t in sys.argv[1:] or ['far', 'mid', 'ground', 'lava', 'near', 'rays']: globals()[t]()
