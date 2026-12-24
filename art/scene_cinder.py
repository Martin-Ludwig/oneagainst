"""Paints the layers of the Cinder Works: an abandoned foundry at the edge of a lava field."""
import sys
import numpy as np
from scipy.ndimage import gaussian_filter as gf
from scipy.spatial import cKDTree
from scene import C, G0, GH, W, blur, clamp, noise, over, ramp, save


class Sheet:
    """A layer with alpha on which soot-black iron is drawn, lit from the upper right."""
    def __init__(s, h):
        s.h = h; s.img = np.zeros((h, W, 3)); s.al = np.zeros((h, W)); s.yy, s.xx = np.mgrid[0:h, 0:W].astype(float)

    def put(s, m, col):
        s.img[m] = (col if np.ndim(col) == 1 else col[m]); s.al[m] = 1

    def post(s, x, w, top, foot, cols, lean=0., flare=0., bands=()):
        """A round post or chimney, wider at its foot by flare."""
        c = x + lean * (foot - s.yy) / 100; ww = w * (1 + flare * clamp((s.yy - top) / max(foot - top, 1)) ** 2)
        d = (s.xx - c) / ww; m = (abs(d) < 1) & (s.yy > top) & (s.yy < foot)
        v = clamp(.30 + .40 * d + .30 * np.exp(-((d - .62) / .16) ** 2) + .16 * (noise(s.h, W, 11, 3, int(x) + 5) - .5))
        s.put(m, ramp(v, cols))
        for y, k in bands:
            m = (abs(s.xx - c) < ww * k) & (abs(s.yy - y) < w * .22 + 1.2)
            s.put(m, ramp(clamp(v + .13 - .1 * (s.yy > y)), cols))

    def block(s, x0, y0, x1, y1, cols, v=.35):
        m = (s.xx >= x0) & (s.xx < x1) & (s.yy >= y0) & (s.yy < y1)
        s.put(m, ramp(clamp(v + .25 * (s.xx - x0) / (x1 - x0) + .2 * (noise(s.h, W, 13, 3, int(abs(x0))) - .5)), cols))

    def heap(s, x, foot, rx, ry, cols, seed, hot=0.):
        """A heap of broken slag, facet by facet, with fire in some of its cracks."""
        r = np.random.default_rng(seed); n = int(rx * ry / 26) + 6
        px = x + rx * r.uniform(-1, 1, n) ; py = foot - ry * r.random(n) * np.maximum(1 - ((px - x) / rx) ** 2, 0)
        prof = foot - ry * np.maximum(1 - ((s.xx - x) / rx) ** 2, 0) ** .8 * (.80 + .4 * noise(1, W, 17, 3, seed)[0])
        m = (s.yy > prof) & (s.yy < foot) & (abs(s.xx - x) < rx)
        q = np.stack([s.xx[m], s.yy[m] * 1.3], -1); d, i = cKDTree(np.stack([px, py * 1.3], -1)).query(q, k=2)
        t = r.random(n); face = .22 + .5 * t[i[:, 0]] + .30 * clamp((px[i[:, 0]] - s.xx[m]) * -.06) - .25 * clamp((s.yy[m] - prof[m]) / ry)
        col = ramp(clamp(face), cols); gap = d[:, 1] - d[:, 0] < 1.5
        glow = r.random(n)[i[:, 0]] < hot
        col[gap] = C('0e0a14'); col[gap & glow] = C('ff8a30')
        s.img[m] = col; s.al[m] = 1


IRON = [(0, '0c0914'), (.35, '221a2a'), (.62, '473644'), (.85, '8a5a4a'), (1, 'ffb878')]
HAZE = [(0, '3c2436'), (.5, '6c3a44'), (1, 'd87a50')]
SLAG = [(0, '120d18'), (.4, '2c2230'), (.75, '544250'), (1, 'b08478')]


def crucible(s, x, y, r, tilt, cols, hot=1.):
    """A casting crucible, r wide at its rim, turned by tilt degrees."""
    a = np.radians(tilt); u = (s.xx - x) * np.cos(a) + (s.yy - y) * np.sin(a); v = -(s.xx - x) * np.sin(a) + (s.yy - y) * np.cos(a)
    half = r * (1 - .32 * clamp(v / (1.7 * r)) ** 1.5); m = (abs(u) < half) & (v > 0) & (v < 1.7 * r - .3 * r * (u / half) ** 2)
    d = u / half; light = d * np.cos(a) - (v / r - .8) * .5 * np.sin(a)
    s.put(m, ramp(clamp(.30 + .42 * light + .2 * (noise(s.h, W, 9, 3, int(x)) - .5)), cols))
    for v0 in (.42, .95):
        k = m & (abs(v - v0 * r) < r * .055); s.put(k, ramp(clamp(.42 + .45 * light), cols))
    rim = (u / (r * 1.1)) ** 2 + (v / (r * .30)) ** 2 < 1; s.put(rim, ramp(clamp(.45 + .5 * light), cols))
    hole = (u / (r * .93)) ** 2 + (v / (r * .21)) ** 2 < 1
    s.put(hole, C('ff9a38') if hot else C('160e18'))
    return hole


def far():
    H = 300; yy, xx = np.mgrid[0:H, 0:W].astype(float)
    img = ramp(yy / H, [(0, '241c34'), (.20, '3f2a42'), (.42, '6e3c4a'), (.58, 'a4543e'), (.70, 'd47c42'), (.76, 'eea458'), (1, 'e08a40')])
    sun = np.hypot(xx - 556, yy - 78)
    img = clamp(img + np.exp(-(sun / 120) ** 2)[..., None] * C('e08050') * .45)
    img = over(img, np.broadcast_to(C('ffc488'), img.shape), clamp((23 - sun) / 3) * .55)
    # smoke, lit from below by the lava
    n = noise(H, W * 2, 120, 5, 3)[:, ::2]; cl = clamp((n - .47) * 5) * clamp(1.2 - yy / 185)
    img = over(img, ramp(clamp(yy / 170 + 1.1 * (noise(H, W, 36, 3, 4) - .5)), [(0, '1e1a30'), (.5, '543448'), (1, 'e0744a')]), cl * .80)
    r = np.random.default_rng(8)
    s = Sheet(H)
    # the works, far away in the haze
    for i in range(16):
        x = i * 48 + r.integers(-14, 14); w = r.integers(16, 34); top = 204 - r.integers(16, 44); s.block(x - w, top, x + w, 226, HAZE, .22)
        for k in range(3):  # saw-tooth roofs
            x0 = x - w + k * 2 * w / 3; m = (s.xx >= x0) & (s.xx < x0 + 2 * w / 3) & (s.yy > top - (s.xx - x0) * .55) & (s.yy <= top); s.put(m, ramp(np.full(m.shape, .3), HAZE))
    for x, w, top in ((60, 5, 96), (92, 4, 122), (236, 6, 78), (262, 5, 104), (352, 4, 128), (438, 6, 88), (505, 4, 118), (642, 6, 92), (676, 5, 110)):
        s.post(x, w, top, 226, HAZE, flare=.6, bands=((top + 3, 1.3),))
    img = over(img, s.img, s.al * .80)
    for x, top, seed in ((60, 96, 1), (236, 78, 2), (438, 88, 3), (642, 92, 4)):  # their smoke drifts to the left
        t = clamp((top - yy) / 90); c = x - 74 * t ** 1.3 + 7 * np.sin(yy / 10 + seed); wd = 5 + 34 * t
        p = np.exp(-((xx - c) / wd) ** 2) * (yy < top) * clamp(1.15 - t) * (.6 + .8 * (noise(H, W, 14, 3, seed + 60) - .3))
        img = over(img, np.broadcast_to(C('4a3042'), img.shape), clamp(p) * .75)
    haze = np.exp(-((yy - 206) / 26) ** 2); img = over(img, np.broadcast_to(C('ff9c4c'), img.shape), haze * .30)
    # nearer and darker, open in the middle where the lava shines
    s = Sheet(H)
    for x, w, top, h in ((24, 40, 150, 0), (128, 46, 166, 1), (214, 26, 184, 0), (560, 40, 164, 1), (650, 52, 146, 0), (716, 30, 160, 0)):
        s.block(x - w, top, x + w, 232, IRON, .12)
        for k in range(4): m = (abs(s.xx - (x - w * .7 + k * w * .46)) < 3) & (abs(s.yy - top - 16) < 5); s.put(m, C('ffa040') if (k + h) % 2 else C('4a2a30'))
    for x, w, top in ((100, 9, 60), (188, 7, 116), (596, 9, 52), (628, 7, 96)): s.post(x, w, top, 232, IRON, flare=.5, bands=((top + 4, 1.3), (top + 40, 1.12)))
    img = over(img, s.img, s.al)
    lake = np.exp(-((yy - 226) / 13) ** 2) * (.55 + .45 * np.exp(-((xx - 340) / 190) ** 2))
    img = over(img, ramp(clamp(.4 + 1.2 * (noise(H, W, 22, 3, 14) - .3)), [(0, 'e0501c'), (.5, 'ff9830'), (1, 'ffe890')]), clamp(lake * .9))
    glow = np.exp(-(((xx - 340) / 200) ** 2 + ((yy - 214) / 50) ** 2))
    img = clamp(img + glow[..., None] * C('ff6a28') * .14)
    save('cinder_far', clamp(blur(img, 3.4)), scale=4)


def mid():
    H = 300; s = Sheet(H); yy, xx = s.yy, s.xx
    # what holds up the roof that is no longer there
    s.post(54, 21, -5, 264, IRON, lean=5, flare=.5, bands=((40, 1.12), (118, 1.12), (196, 1.2)))
    s.post(150, 8, -5, 262, IRON, lean=-6, bands=((70, 1.4), (150, 1.4)))
    s.post(668, 24, -5, 264, IRON, lean=-5, flare=.5, bands=((58, 1.12), (140, 1.12), (214, 1.2)))
    s.post(576, 7, 26, 262, IRON, lean=7, bands=((96, 1.4), (178, 1.4)))
    v = clamp(.30 + .35 * np.sin(xx / 23) ** 8 + .25 * (noise(H, W, 15, 3, 2) - .5))
    for x0, x1, y0, sl, w in ((-5, 262, 12, .10, 7), (30, 158, 60, -.30, 4), (470, 725, 30, -.09, 8), (560, 660, 96, .32, 4)):   # girders, broken off
        end = x1 + 9 * (noise(H, W, 6, 2, 5) - .5) if x0 < 0 else x1; beg = x0 + 14 * (noise(H, W, 6, 2, 6) - .5) if x0 == 470 else x0
        d = yy - (y0 + sl * (xx - x0)); m = (abs(d) < w) & (xx > beg) & (xx < end); s.put(m, ramp(clamp(v - .10 * np.sign(d) * (abs(d) < w - 2) + .26 * (d < 2.2 - w)), IRON))
    def chain(x, y0, y1):
        for i, y in enumerate(range(int(y0), int(y1), 8)):
            m = abs(np.hypot((xx - x) / (1 if i % 2 else .45), (yy - y - 4) / 1.5) - 3) < 1.2; s.put(m, ramp(clamp(.5 + .3 * (xx - x) / 4), IRON))
    chain(206, 34, 96); chain(100, 24, 74); chain(608, 26, 82); chain(528, 32, 66); chain(516, 34, 100)
    m = abs(np.hypot((xx - 206) / .8, yy - 103) - 7) < 2; s.put(m & ~((xx < 204) & (yy < 104)), ramp(clamp(.5 + .1 * (xx - 206)), IRON))
    crucible(s, 608, 86, 25, 5, IRON)
    # slag at the foot of it all, and what fell over
    for x, foot, rx, ry, sd, hot in ((20, 262, 84, 74, 1, .5), (150, 262, 62, 36, 2, .35), (216, 262, 52, 31, 3, .4), (310, 262, 40, 25, 8, .5), (384, 262, 60, 26, 4, .6), (478, 262, 66, 33, 5, .4), (704, 262, 86, 80, 6, .5), (604, 262, 66, 44, 7, .4)):
        s.heap(x, foot, rx, ry, SLAG, sd, hot)
    hole = crucible(s, 110, 208, 30, -110, IRON)
    t = clamp((250 - yy) / 44); c = 101 - 15 * (1 - t); m = (yy > 210) & (yy < 262) & (abs(xx - c) < 9 + 12 * (1 - t) ** 2)
    s.put(m, ramp(clamp(.5 + .9 * (noise(H, W, 9, 3, 77) - .5) + .3 * (1 - abs(xx - c) / 14)), [(0, 'd84818'), (.6, 'ffa038'), (1, 'fff0a0')]))
    hot = (s.img[..., 0] > .85) & (s.al > 0) & (s.img[..., 2] < .65)
    a = gf(s.al, 2.2); img = clamp(blur(s.img * s.al[..., None], 2.2) / np.maximum(a, .02)[..., None])
    halo = gf(hot * 1., 9) * 2.4 + gf(hot * 1., 3) * .5; img = clamp(img + halo[..., None] * C('ff6420') * .8)
    # sparks out of focus
    r = np.random.default_rng(9)
    for i in range(34):
        x = r.normal(655, 60) if r.random() < .5 else r.normal(120, 80); y = r.uniform(20, 230); q = 2 + 4 * r.random()
        d = np.hypot(xx - x, yy - y); disc = clamp(q - d + .5) * (.55 + .45 * clamp((d / q) ** 3)) * (.25 + .5 * r.random()); img = clamp(img + disc[..., None] * C('ff9a48')); a = np.maximum(a, disc * .8)
    save('cinder_mid', img, clamp(a) * clamp((262 - yy) / 12), scale=2, quant=6)


def ground():
    w, h = W // 2, GH // 2
    yh = (212 - G0) / 2; yy, xx = np.mgrid[0:h, 0:w].astype(float); d = 40 / (yy - yh)
    u, v = (xx - w / 2) * d, d * 112; line = (290 - G0) / 2
    # plates of cooled lava
    r = np.random.default_rng(31); gx, gy = np.meshgrid(np.arange(-1300, 1300, 36.), np.arange(-30, 760, 32.))
    pts = np.stack([(gx + 18 * (np.arange(gy.shape[0]) % 2)[:, None] + r.normal(0, 10, gx.shape)).ravel(), (gy + r.normal(0, 8.5, gy.shape)).ravel()], -1)
    n1 = noise(400, 1300, 9, 3, 41); wob = n1[np.clip((v * .5).astype(int), 0, 399), np.clip((u * .5 + 650).astype(int), 0, 1299)] - .5
    dist, idx = cKDTree(pts).query(np.stack([u + wob * 16, v + wob * 14], -1).reshape(-1, 2), k=2)
    gap = (dist[:, 1] - dist[:, 0]).reshape(h, w) / d; cell = idx[:, 0].reshape(h, w)
    tone = r.random(len(pts))[cell]; toward = ((u - pts[cell][..., 0]) / 36 - (v - pts[cell][..., 1]) / 40)
    big = noise(400, 1300, 70, 3, 42)[np.clip((v * .5).astype(int), 0, 399), np.clip((u * .5 + 650).astype(int), 0, 1299)]
    fine = noise(h, w, 5, 3, 43)
    slag = np.array([C(c) for c in ('17121e', '261d2a', '392b38', '513e48', '70565a', '9a7870')])
    ash = np.array([C(c) for c in ('33262e', '4a3840', '665050', '836a60', 'a38772', 'c8a68a')])
    sunlit = np.exp(-(((xx - 215) / 110) ** 2 + ((yy - line + 5) / 24) ** 2))
    t = clamp(.16 + .26 * tone + .20 * clamp(.5 + toward) + .34 * (fine - .5) + .13 * sunlit)
    img = slag[np.clip((t * 6).astype(int), 0, 5)]
    edge = (gap > 1.1) & (gap < 2.4) & (toward > .1); img[edge] = slag[np.clip((t[edge] * 6).astype(int) + 1, 0, 5)]
    # ash has drifted over the line where they fight
    wave = 15 * (noise(1, w, 60, 3, 5)[0] - .5); wide = 5.2 + 7 * (noise(1, w, 38, 3, 6)[0] - .4)
    lane = np.exp(-np.abs((yy - line - 1 - wave) / wide) ** 2) * clamp(1.2 - ((xx - w / 2) / (w * .48)) ** 6)
    m = lane > .30 + 1.0 * (noise(h * 2, w, 9, 3, 44)[::2] - .4); at = clamp(.12 + .55 * lane * (.6 + .8 * noise(h * 2, w, 12, 3, 45)[::2]) + .16 * sunlit + .42 * (fine - .5) - .10 * (noise(h * 3, w, 6, 2, 48)[::3] > .56))
    m &= ~((tone > .72) & (noise(h * 2, w, 8, 3, 49)[::2] > .47))   # some plates stand out
    img[m] = ash[np.clip((at[m] * 6).astype(int), 0, 5)]
    thin = (~m) & (r.random((h, w)) < .03); img[thin] = slag[np.clip((t[thin] * 6).astype(int) + 1, 0, 5)]
    crack = (gap < 1.15) & ~(m & (noise(h, w, 7, 2, 46) > .42))
    img[crack] = C('0d0911')
    # some cracks still burn: they go into a layer of their own, so that it can pulse
    heat = clamp((noise(400, 1300, 44, 3, 47)[np.clip((v * .5).astype(int), 0, 399), np.clip((u * .5 + 650).astype(int), 0, 1299)] - .47) * 5) * np.interp(yy, [0, 10, line - 7, line, line + 7, line + 18, line + 30], [1, 1, .9, .6, 1, .7, 0])
    hot = crack * heat
    pebbles = 40
    for _ in range(pebbles):
        x, y = r.integers(4, w - 4), int(r.normal(line, 7))
        if not crack[y, x]: img[y, x:x + 2] = slag[4]; img[y + 1, x:x + 2] = slag[0]
    warm = gf(hot, 5) * 3.0
    img = np.kron(img, np.ones((2, 2, 1))); warm = np.kron(warm, np.ones((2, 2)))
    H = GH; Y, X = np.mgrid[0:H, 0:W].astype(float); Y += G0
    img = clamp(img + warm[..., None] * C('a03010') * .35)
    shade = np.interp(Y, [226, 300, 326, 350, 480], [1, 1, .66, .32, .12])[..., None]
    img = clamp(img * (shade + (1 - shade) * C('1a1020') * .5) + (1 - shade) * C('140c18') * .5)
    img = over(img, np.broadcast_to(C('ff8c40'), img.shape), np.interp(Y, [226, 262], [.50, 0]))
    focus = np.interp(Y, [226, 246, 264, 276, 308, 322, 345, 380, 480], [2.2, 1.4, .5, 0, 0, .7, 2, 3.2, 4])
    lv = [img] + [blur(img, s) for s in (1.2, 2.6, 5, 9)]
    out = sum(l * clamp(1 - np.abs(focus - i))[..., None] for i, l in enumerate(lv))
    save('cinder_ground', clamp(out), clamp((Y - 226) / 16), quant=4, colours=256)
    # light only, half as large: the game adds it to the ground
    core = hot[..., None] * (C('ffb040') * clamp(hot * 1.6 - .5)[..., None] + C('ff4a14') * clamp(1.5 - hot * 1.6)[..., None])
    lit = clamp(core * .95 + gf(hot, 2.2)[..., None] * C('ff5a18') * .85 + gf(hot, 6)[..., None] * C('d03810') * .9)
    lit = np.stack([lit, blur(lit, 1.3)]); k = np.clip(np.interp(yy, [0, 12, line - 8, line + 12, line + 30], [1, .6, 0, .1, 1]), 0, 1)[..., None]
    lit = (lit[0] * (1 - k) + lit[1] * k) * np.interp(yy, [0, 8], [.2, 1])[..., None]
    save('cinder_lava', clamp(lit), quant=12)


def near():
    H = 200; s = Sheet(H); r = np.random.default_rng(12)
    for i in range(60):
        x = r.random() * W; e = abs(x - W / 2) / (W / 2)
        if r.random() > .10 + 1.0 * e ** 2: continue
        L = 14 + 92 * e ** 2.4 + 16 * r.random(); wd = 9 + 14 * r.random(); lean = r.normal(0, 16); t = clamp((H - s.yy) / L); c = x + lean * t
        m = (abs(s.xx - c) < wd * (1 - t) ** .8) & (s.yy > H - L); k = clamp(.10 + .16 * (s.xx - c) / wd + .1 * r.random())
        s.put(m, ramp(k * 1.6, [(0, '08060c'), (.6, '1c1420'), (1, '4a2c30')]))
    for x, y0, y1 in ((22, 0, 128), (700, 0, 118)):  # chains that hang close to the eye
        for i, y in enumerate(range(y0, y1, 22)): s.put(abs(np.hypot((s.xx - x) / (1 if i % 2 else .5), (s.yy - y - 11) / 1.5) - 8.5) < 2.8, C('120c16'))
    a = gf(s.al, 4.2); img = clamp(blur(s.img * s.al[..., None], 4.2) / np.maximum(a, .02)[..., None])
    for x, y, q, c in ((60, 150, 6, 'ff7a28'), (96, 172, 4, 'ffb050'), (668, 146, 6, 'ff7a28'), (634, 170, 4, 'ff9838'), (40, 118, 3, 'ff5a18'), (700, 132, 4, 'ffb050')):
        d = np.hypot(s.xx - x, s.yy - y); k = clamp(1.3 - d / q) ; img = over(img, np.broadcast_to(C(c), img.shape), clamp(k)); a = np.maximum(a, clamp(k) * .8)
        k = np.exp(-(d / (q * 3.2)) ** 2); img = clamp(img + k[..., None] * C(c) * .30)
    save('cinder_near', img, clamp(a * 1.05), scale=4)


def rays():
    """The heat of the lava field, and what gets through the smoke from above."""
    h, w = 90, 180; yy, xx = np.mgrid[0:h, 0:w].astype(float)
    glow = np.exp(-(((xx - 86) / 62) ** 2 + ((yy - 58) / 13) ** 2)) * .62
    up = np.zeros((h, w))
    for x, wd, p in ((40, 7, .5), (66, 5, .8), (84, 9, 1), (108, 5, .7), (131, 8, .5)): up += p * np.exp(-((xx - x - (x - 86) * (58 - yy) / 120) / wd) ** 2)
    up *= np.exp(-clamp((58 - yy) / 90) * 4.2) * (yy < 60) * .42
    ang = np.degrees(np.arctan2(yy + 22, 172 - xx)); beam = sum(p * np.exp(-((ang - a) / q) ** 2) for a, q, p in ((30, 3, .7), (42, 4, .9), (55, 3, .6)))
    beam *= np.exp(-np.hypot(xx - 172, yy + 22) / 90) * clamp((h - yy) / 40) * .55
    v = gf(glow + up, 1.6); col = (v[..., None] * C('ff7a2c') + beam[..., None] * C('ffc890')) / np.maximum(v + beam, 1e-3)[..., None]
    save('cinder_rays', clamp(col), clamp(v * .8 + beam * .5))


if __name__ == '__main__':
    for t in sys.argv[1:] or ['far', 'mid', 'ground', 'near', 'rays']: globals()[t]()
