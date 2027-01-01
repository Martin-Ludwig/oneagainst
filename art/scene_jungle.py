"""Paints the layers of the Jungle: a hollow under old trees, a waterfall far behind.

The light falls on the water between the two who fight. Behind each of them is the shade of the
forest, and what grows large and close stands at the edges.
"""
import sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import xbr
import raster
from scipy.ndimage import gaussian_filter as gf
from scipy.spatial import cKDTree
import depth
from depth import HORIZON, write
from raster import Canvas, crag, hexc
from scene import C, W, blur, clamp, crown, noise, over, ramp, save
from scene_cinder import Sheet

G0, GH = 216, 270           # where the ground begins and how high its picture is

BARK = [(0, '0a1218'), (.35, '1c2628'), (.6, '3c3c30'), (.82, '7c6a40'), (1, 'f0cc78')]
LEAF = [(0, '071a1c'), (.30, '0e3432'), (.55, '1c5a40'), (.78, '4c9040'), (1, 'd4dc6c')]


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
    for dark, mid, light, base, gap, seed, lf in (('123f42', '2c6c50', 'a8b858', 208, 96, 500, 7), ('082a2e', '17493c', '6c8c3c', 228, 112, 600, 8)):
        al = np.zeros((H, W)); t = img.copy()
        for i in range(30):
            x = i * 26 - 10 + r.integers(-8, 8); e = clamp((abs(x - 372) - gap * .52) / 200); s0 = 16 + 80 * e ** .8 + 10 * r.random()
            for y in np.arange(base, base - s0 * 1.9, -26): crown(t, al, x + r.normal(0, 6), y, 24, 20, C(dark), C(mid), C(light) if y < base - s0 else C(mid) * .6 + C(light) * .4, 26, lf, seed + i * 7 + int(y))
        img = over(img, t, al)
    haze = np.exp(-((yy - 226) / 16) ** 2) + .6 * np.exp(-(((xx - 372) / 130) ** 2 + ((yy - 206) / 34) ** 2)); img = over(img, np.broadcast_to(C('fbe090'), img.shape), clamp(haze * .34))
    shade = clamp((abs(xx - 368) - 44) / 80)[..., None] * np.interp(yy, [0, 60, 150], [.42, .76, .90])[..., None]      # behind the fighters it is dark
    img = img * (1 - shade) + (C('0e2c30') + img * .16) * shade; img = blur(img, .8); img = np.concatenate([np.repeat(img[:1], 20, 0), img]); save('jungle_far', clamp(img), np.ones(img.shape[:2]), scale=2, quant=5, colours=160)


MIST = C('0c2428'), C('1c4640')                          # near and far: the shade, and the damp light in it
R = lambda *c: [hexc(x) for x in c]
MATS = {'leaf': (R('0c2c30', '16443c', '266444', '4c8c44', '94b44c', 'e4dc74'), .2), 'blade': (R('0c3034', '144c40', '247048', '48983c', '9cc048', 'e8e47c'), .2), 'bark': (R('16161e', '2c2828', '4c4030', '786040', 'd0a868'), .2),
        'moss': (R('14383a', '2a5c40', '548044', '98a850'), .1), 'stone': (R('20303a', '3a4c50', '5c7068', '8c9c80', 'ccd0a0'), .2)}
GIANTS = [(40, .90, 1), (606, .86, 2), (134, .56, 3), (524, .54, 4), (206, .40, 5), (446, .39, 6), (250, .28, 7), (404, .275, 8)]
BUSHES = [(86, .60, 1, 60, 74), (566, .60, 2, 58, 72), (10, .70, 3, 60, 90), (636, .68, 4, 56, 84), (176, .44, 5, 60, 66), (480, .43, 6, 62, 64), (226, .33, 7, 60, 60), (424, .32, 8, 60, 62), (120, .38, 9, 70, 96), (530, .37, 10, 70, 92), (268, .235, 11, 54, 50), (388, .23, 12, 54, 50)]
PLANTS = [(6, .88, 1, 6, 80), (632, .88, 2, 6, 78), (84, .80, 3, 7, 50), (566, .78, 4, 7, 52), (150, .52, 5, 6, 40), (500, .50, 6, 6, 40), (288, .30, 7, 6, 36), (366, .30, 8, 6, 34)]
VINES = [(96, .84, 120), (150, .70, 74), (560, .82, 104), (506, .68, 84), (228, .46, 62), (420, .46, 52), (16, .80, 160), (628, .78, 140)]


def finish(c, x, k, ox, oy, sways=False):
    img = c.finish(MATS, front=1)[0]; return (x, k, k, sways, depth.misty(img, k, *MIST, C('0a1e24'), C('74948c'), .80, .62), ox, oy)


def rough(c, seed, much=1.3):
    """Roughens the round shapes, so that they read as leaves."""
    H, W_ = c.m.shape; m = c.m == c.names.index('leaf')
    for i in range(3): c.n[..., i][m] += much * (noise(H, W_, int(9 * c.S / 4), 2, seed * 7 + i) - .5)[m]
    c.n /= np.linalg.norm(c.n, axis=-1, keepdims=True) + 1e-9; edge = gf((c.m >= 0) * 1., 5 * c.S / 4); c.m[m & (edge < .40 + .42 * noise(H, W_, int(9 * c.S / 4), 2, seed + 90))] = -1


def blade(c, foot, a, L, wide, side=0., droop=.6, mat='blade'):
    """A huge leaf that rises in direction a (0 is up) and bends down under its own weight."""
    a0 = a; p = np.array(foot, float); n = 9; rim = []
    for i in range(n + 1):
        u = i / n; rim.append((p.copy(), a, wide * np.sin(np.pi * min(u ** .75 * .96 + .04, 1)) ** .8)); a += np.sign(a0 if a0 else 1) * droop * 1.6 / n * (.4 + u); p = p + L / n * np.array([np.sin(a), np.cos(a), side])
    c.new(); keep = c.parts
    for s in (-1, 1):
        for (p0, a0_, w0), (p1, a1, w1) in zip(rim, rim[1:]):
            o0, o1 = np.array([np.cos(a0_), -np.sin(a0_), .35]) * s * w0, np.array([np.cos(a1), -np.sin(a1), .35]) * s * w1
            c.poly([p0, p0 + o0, p1 + o1, p1], mat, normal=(.55 * s * np.cos(a1) - .2, .75 - .5 * s * np.sin(a1) * np.sign(a1), .5), new=False)
    c.parts = keep; c.tube([q[0] + c.toward(.6) for q in rim], [max(wide * .10, .5), .4], mat, new=True)


def giant(a):
    """The foot of an old tree with roots like walls. Its crown is somewhere above."""
    x, k, seed = a; r = np.random.default_rng(seed); h = int((HORIZON + 78 * k + 34) / 2); q = k; w = int(150 * q) + 10; c = Canvas(w, h, w / 2, 3, yaw=0, pitch=6); t = 15 * q; lean = r.normal(0, 5) * q + (-6 if x < 320 else 6) * q
    c.tube([(0, 0, 0), (lean * .2, 60 * q, 0), (lean, h, 0)], [t * 1.25, t * .95, t * .82, t * .80, t * .78], 'bark', step=max(.6, t * .12))
    for i, d in enumerate((-1.7, -.8, .75, 1.8)):
        c.tube([(d * t * .35, (52 - 9 * abs(d)) * q, t * .5), (d * t * .8, 22 * q, t * .8), (d * t * 1.9, 0, t * 1.2)], [t * .22, t * .32, t * .22], 'bark', step=max(.6, t * .1))
    for i in range(5): y = r.uniform(.05, .8) * h; c.blob((lean * y / h + r.uniform(-.7, .5) * t, y, t * .72), (t * .5, t * r.uniform(.3, .7), t * .4), 'moss')
    side = 1 if x < 320 else -1
    c.tube([(lean * .5 + side * t * .3, h * .52, t), (lean + side * t * 1.0, h * .7, t * .8), (lean + side * t * .2, h * .9, t)], [max(1.6 * q, .6)], 'bark')
    c.cut(h - 2); return finish(c, x, k, w / 2, h - 3)


def bush(a):
    x, k, seed, wide, tall = a; W_, T_ = wide * k, tall * k; w, h = int(W_ * 2.6) + 8, int(T_ * 1.5) + 8; c = Canvas(w, h, w / 2, 3, yaw=0, pitch=8); r = np.random.default_rng(seed)
    for i in range(20): u = r.uniform(-1, 1); q = W_ * r.uniform(.20, .32); c.blob((W_ * u * .85, T_ * (1 - .8 * u * u) * r.uniform(.1, .92), W_ * r.uniform(-.3, .4)), (q * 1.1, q * .9, q), 'leaf')
    rough(c, seed, 1.5 if k > .5 else .9); c.cut(h - 2); return finish(c, x, k, w / 2, h - 3, True)


def plant(a):
    x, k, seed, n, L = a; L *= k; w, h = int(L * 2.5) + 10, int(L * 1.35) + 8; c = Canvas(w, h, w / 2, 3, yaw=0, pitch=8); r = np.random.default_rng(seed)
    for i in np.argsort(-abs(np.linspace(-1, 1, n)))[::-1]: u = np.linspace(-1, 1, n)[i]; blade(c, (u * 2 * k, 0, 0), u * 1.15 + r.normal(0, .08), L * r.uniform(.8, 1.1) * (1 - .15 * abs(u)), L * .15, .15 + .3 * abs(u), .55 + .4 * abs(u))
    c.cut(h - 2); return finish(c, x, k, w / 2, h - 3, True)


def palm(a):
    x, k, seed, tall, lean = a; T_ = tall * k; w, h = int(150 * k) + 12, int(T_ + 60 * k) + 8; c = Canvas(w, h, w / 2, 3, yaw=0, pitch=6); X = lean * k
    c.tube([(0, 0, 0), (X * .25, T_ * .5, 0), (X, T_, 0)], [4.4 * k, 3 * k, 2.6 * k], 'bark')
    for i, u in enumerate((-2.2, 2.1, -1.6, 1.5, -1.0, .95, -.45, .4)): blade(c, (X, T_, 0), u, 52 * k, 5.5 * k, .2 * (-1) ** i, .9)
    c.cut(h - 2); return finish(c, x, k, w / 2, h - 3)


def vine(a):
    """It hangs from above; a few leaves grow on it."""
    x, k, y = a; h = int((y + 34) / 2); w = 30; c = Canvas(w, h, w / 2, 8, yaw=0, pitch=0); r = np.random.default_rng(int(x))
    X = lambda t: 2.4 * np.sin(t * 5 + x); c.tube([(X(t), t * h, 0) for t in np.linspace(0, 1, 9)], [.9 * k + .2], 'bark')
    for i in range(int(h / 9)): t = r.uniform(0, .9); s = r.choice([-1, 1]); blade(c, (X(t), t * h, 1), s * 2.0, 8 * k, 2.2 * k, .2, .5)
    blade(c, (X(0), 1, 1), 3.0, 9 * k, 2.6 * k, .1, .1); return (x, k, k, False, finish(c, x, k, 0, 0)[4], w / 2, h - 8 + (HORIZON + 78 * k - y) / 2)


def log(a):
    """An old trunk that lies in the light."""
    x, k = a; q = k; w, h = int(120 * q) + 12, int(40 * q) + 10; c = Canvas(w, h, w / 2, 4, yaw=0, pitch=12)
    c.tube([(-48 * q, 9 * q, 0), (0, 10 * q, 2), (48 * q, 8 * q, 0)], [9 * q, 10 * q, 7 * q], 'bark'); r = np.random.default_rng(3)
    for i in range(9): c.blob((r.uniform(-44, 40) * q, 16 * q, 4 * q), (9 * q, 4 * q, 7 * q), 'moss')
    c.tube([(20 * q, 14 * q, 0), (30 * q, 30 * q, 0)], [2.4 * q, 1.4 * q], 'bark'); c.cut(h - 3); return finish(c, x, k, w / 2, h - 4)


def stone(a):
    x, k, seed, wide, tall = a; w, h = int(wide * k * 3) + 6, int(tall * k * 3) + 6; c = Canvas(w, h, w / 2, 3, yaw=20, pitch=10); c.hull((0, tall * k * .6, 0), crag(seed, wide * k, tall * k, wide * k * .8, 14, .2), 'stone')
    for i in range(3): c.blob((wide * k * (-.6 + .5 * i), tall * k * 1.2, wide * k * .3), (wide * k * .4, tall * k * .3, wide * k * .4), 'moss')
    c.cut(h - 2); return finish(c, x, k, w / 2, h - 3)


@raster.fine(2)                                                                 # its pixels are those of the screen
def mid():
    with ProcessPoolExecutor() as ex:
        jobs = [ex.submit(f, a) for f, l in ((giant, GIANTS), (bush, BUSHES), (plant, PLANTS), (vine, VINES), (log, [(330, .40)]), (stone, [(556, .68, 5, 20, 13), (108, .70, 6, 18, 11)]), (palm, [(286, .24, 1, 120, -22), (376, .25, 2, 130, 18), (170, .34, 3, 150, 24), (482, .33, 4, 160, -26)])) for a in l]
        write('jungle', [j.result() for j in jobs], 'scene_jungle.py')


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
    img = xbr.double(img); H = GH; Y, X = np.mgrid[0:H, 0:W].astype(float); Y += G0
    shade = np.interp(Y, [226, 262, 300, 326, 350, 480], [.72, .74, 1, .62, .30, .11])[..., None]; side = (1 - .42 * clamp((abs(X - 372) - 150) / 190))[..., None]
    img = clamp(img * side * np.array([1.06, 1, .86]) * (shade + (1 - shade) * C('0c2424') * .5) + (1 - shade) * C('08181a') * .4)
    img = over(img, np.broadcast_to(C('e0c070'), img.shape), np.interp(Y, [226, 254], [.42, 0]) * np.exp(-((X - 366) / 70) ** 2))
    soft = np.interp(Y, [226, 278, 296], [.6, .5, 0])[..., None]; img = img * (1 - soft) + blur(img, 2.8) * soft      # calm behind the fighters
    focus = np.interp(Y, [226, 312, 330, 350, 480], [0, 0, .8, 2, 4]); lv = [img] + [blur(img, q) for q in (1.2, 2.6, 5, 9)]
    out = sum(l * clamp(1 - np.abs(focus - i))[..., None] for i, l in enumerate(lv))
    save('jungle_ground', clamp(out), clamp((Y - 226) / 3), quant=4, colours=96)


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
