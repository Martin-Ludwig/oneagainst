"""Paints the layers of the Cinder Works: an abandoned foundry at the edge of a lava field.

The rails lead between the two who fight to a furnace that never went out. It is the light of
this place: towards the sides everything sinks into soot.
"""
import sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import xbr
import raster
from scipy.ndimage import gaussian_filter as gf
from scipy.spatial import cKDTree
import clock, depth
from depth import HORIZON, write
from raster import Canvas, crag, hexc, slab
from scene import C, W, blur, clamp, noise, over, ramp, save

G0, GH = 216, 270           # where the ground begins and how high its picture is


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


def far():
    H = 300; yy, xx = np.mgrid[0:H, 0:W].astype(float)
    img = ramp(yy / H, [(0, '241c34'), (.20, '3f2a42'), (.42, '6e3c4a'), (.58, 'a4543e'), (.70, 'd47c42'), (.76, 'eea458'), (1, 'e08a40')])
    sun = np.hypot(xx - 404, yy - 74)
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
    soot = clamp((abs(xx - 372) - 40) / 100)[..., None] * np.interp(yy, [0, 90, 200], [.45, .62, .80])[..., None]      # behind the fighters it is dark
    img = img * (1 - soot) + (C('2c1c34') + img * .10) * soot; img = blur(img, .8); img = np.concatenate([np.repeat(img[:1], 20, 0), img]); save('cinder_far', clamp(img), np.ones(img.shape[:2]), scale=2, quant=5, colours=160)


MIST = C('281a30'), C('58303c')                          # near and far: soot, and the glow in it
R = lambda *c: [hexc(x) for x in c]
MATS = clock.METAL | {
    'iron': (R('1c1426', '36263a', '58404c', '8c6058', 'e8a47c'), .3), 'rust': (R('28141e', '4c2628', '783e30', 'ac6440', 'eca86c'), .2), 'slag': (R('1a121e', '30222e', '4c3a44', '745a58', 'c09078'), .1),
    'brick': (R('24141e', '40242c', '643c3c', '905c4c', 'd89c70'), .1), 'fire': (R('d8401c', 'ff7c2c', 'ffb84c', 'fff0a4'), 'glow'),
}
CHIMNEYS = [(14, .84, 14, 900, 0), (634, .78, 14, 900, 0), (128, .50, 12, 420, 1), (536, .46, 13, 470, 1), (196, .36, 12, 380, 0), (452, .34, 11, 420, 1), (252, .27, 10, 330, 1), (404, .265, 9, 300, 0)]     # place, scale, radius, height, whether it smokes no more but glows
GANTRIES = [(.62, 330), (.36, 330)]                       # frames over the rails: scale, height
SHEDS = [(92, .40, 1), (548, .38, 2), (168, .29, 3), (470, .285, 4)]
HEAPS = [(66, .72, 1, 30, 22), (584, .70, 2, 32, 24), (12, .60, 3, 30, 26), (632, .60, 4, 28, 22), (142, .44, 5, 26, 15), (506, .43, 6, 28, 16), (222, .31, 7, 24, 14), (428, .31, 8, 24, 13)]


def finish(c, x, k, ox, oy):
    img = c.finish(MATS, front=1, ember=(150, 54, 14))[0]; out = depth.misty(img, k, *MIST, C('160e1c'), C('80708c'), .78, .6)
    lit = (img[..., :3][:, :, None] == np.array(MATS['fire'][0])).all(-1).any(-1); out[lit, :3] = img[lit, :3] * .8 + out[lit, :3] * .2; return (x, k, k, False, out, ox, oy)


def chimney(a):
    x, k, r, tall, hot = a; h = min(int(tall * k / 2), int((HORIZON + 78 * k + 34) / 2)); w = int(r * k * 3) + 10; c = Canvas(w, h + 6, w / 2, 3, yaw=0, pitch=5); q = r * k
    n = 7
    for i in range(n): u = i / n; c.hull((0, tall * k / 2 * (u + .5 / n), 0), clock.drum(tall * k / 4 / n + .5, q * (1.35 - .5 * u), 12), 'brick' if hot else 'iron', new=False)
    for u in (.12, .34, .56, .78, .985): c.hull((0, tall * k / 2 * u, 0), clock.drum(max(1.6 * k, .8), q * (1.35 - .5 * u) * 1.12, 12), 'iron')
    if hot: c.hull((0, q * 1.1, q * 1.2), slab(q * .42, q * .6, q * .3, .4), 'fire')
    c.cut(h + 3); return finish(c, x, k, w / 2, h + 2)


def gantry(a):
    """Two posts, a beam, and from it hangs on chains what was poured here."""
    k, tall = a; half = 236 * k / 2; h = min(int(tall * k / 2) + 14, int((HORIZON + 78 * k + 40) / 2)); w = int(half * 2 + 40); c = Canvas(w, h, w / 2, 3, yaw=0, pitch=5); q = k; top = tall * q / 2
    for s in (-1, 1):
        c.hull((s * half, top / 2, 0), slab(5 * q, top / 2, 5 * q), 'iron'); c.hull((s * half, 3 * q, 0), slab(9 * q, 4 * q, 8 * q), 'iron')
        c.tube([(s * half, top * .74, 0), (s * (half - 26 * q), top * .97, 0)], [2.4 * q], 'rust')
        for u in (.25, .5): c.hull((s * half, top * u, 0), slab(6.4 * q, 1.6 * q, 6.4 * q), 'rust')
    c.hull((0, top, 0), slab(half + 12 * q, 5.5 * q, 5 * q), 'iron'); c.hull((0, top + 5.5 * q, 0), slab(half + 13 * q, 1.2 * q, 7 * q), 'rust')
    for i in range(-6, 7): c.hull((i * half / 6.6, top, 5 * q), slab(1.1 * q, 4 * q, .5), 'rust')
    cx = 20 * q if k > .5 else -26 * q; y = top - 46 * q; r = 14 * q
    for s in (-1, 1): c.tube([(cx + s * r, y, 0), (cx, y + 18 * q, 0)], [.7], 'steel')
    c.tube([(cx, y + 18 * q, 0), (cx, top, 0)], [.8], 'steel')
    for i, u in enumerate((0, .33, .66)): c.hull((cx, y - r * (.25 + u * 1.3), 0), clock.drum(r * .26, r * (1 - .13 * i), 14), 'iron', new=i == 0)
    c.hull((cx, y, 0), clock.drum(1.4 * q, r * 1.12, 14), 'rust'); c.hull((cx, y + 1.6 * q, 0), clock.drum(.6, r * .95, 14), 'fire')
    c.cut(h - 2); return finish(c, 320, k, w / 2, h - 3)


def furnace(a):
    """It never went out."""
    x, k = a; q = k; w, h = 110, 110; c = Canvas(w, h, w / 2, 4, yaw=0, pitch=7)
    for y, half, r0 in ((24, 24, 62), (70, 24, 54), (116, 24, 44), (160, 22, 32), (196, 16, 22)): c.hull((0, y * q, 0), clock.drum(half * q, r0 * q, 16), 'brick', new=False)
    for y, r0 in ((47, 64), (93, 56), (139, 46), (181, 34), (211, 25)): c.hull((0, y * q, 0), clock.drum(3 * q, r0 * q, 16), 'iron')
    for s in (-1, 1):
        c.tube([(s * 60 * q, 0, 0), (s * 78 * q, 60 * q, 0), (s * 66 * q, 130 * q, 0), (s * 30 * q, 172 * q, 4)], [6 * q], 'rust'); c.hull((s * 104 * q, 26 * q, -4), slab(34 * q, 26 * q, 24 * q), 'iron'); c.hull((s * 104 * q, 26 * q, 24 * q), slab(5 * q, 9 * q, 1), 'fire'); c.hull((s * 120 * q, 26 * q, 24 * q), slab(5 * q, 9 * q, 1), 'fire')
    c.hull((0, 26 * q, 56 * q), slab(27 * q, 28 * q, 9 * q, 6 * q), 'iron'); c.hull((0, 22 * q, 66 * q), slab(18 * q, 21 * q, 2, 6 * q), 'fire')
    for X in (-26, 0, 26): c.hull((X * q, 80 * q, 54 * q), slab(4 * q, 6 * q, 2), 'fire')
    c.cut(h - 3); return finish(c, x, k, w / 2, h - 4)


def shed(a):
    """A hall with a roof like a saw."""
    x, k, seed = a; q = k; w, h = int(230 * q) + 20, int(120 * q) + 12; c = Canvas(w, h, w / 2, 3, yaw=16 if x < 320 else -16, pitch=6); r = np.random.default_rng(seed)
    c.hull((0, 34 * q, 0), slab(84 * q, 34 * q, 30 * q), 'brick')
    for i in range(4): c.hull(((-63 + 42 * i) * q, 68 * q, 0), slab(21 * q, 60 * q, 30 * q) + [((0, -1, 0), 0), ((-.5, .866, 0), 11 * q)], 'iron')
    for i in range(6): c.hull(((-68 + 27 * i) * q, 40 * q, 30 * q), slab(7 * q, 10 * q, .6), 'fire' if r.random() < .3 else 'black')
    c.cut(h - 2); return finish(c, x, k, w / 2, h - 3)


def heap(a):
    """Broken slag. Some of it still glows inside."""
    x, k, seed, wide, tall = a; wide, tall = wide * k, tall * k; w, h = int(wide * 3) + 8, int(tall * 2.6) + 8; c = Canvas(w, h, w / 2, 3, yaw=20, pitch=11); r = np.random.default_rng(seed)
    c.blob((0, 0, -2), (wide * .8, tall * .62, wide * .4), 'fire')
    for i in range(15):
        u = r.uniform(-1, 1); s = wide * r.uniform(.18, .34); c.hull((wide * u, tall * (1 - u * u) * r.uniform(.05, .9), wide * r.uniform(-.1, .5)), crag(seed * 20 + i, s, s * .8, s, 12), 'slag')
    c.cut(h - 2); return finish(c, x, k, w / 2, h - 3)


@raster.fine(2)                                                                 # its pixels are those of the screen
def mid():
    with ProcessPoolExecutor() as ex:
        jobs = [ex.submit(f, a) for f, l in ((chimney, CHIMNEYS), (gantry, GANTRIES), (furnace, [(326, .26)]), (shed, SHEDS), (heap, HEAPS)) for a in l]
        write('cinder', [j.result() for j in jobs], 'scene_cinder.py')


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
    k = (yy - yh) / 39; far_ = k < .93
    for z in np.arange(1.0, 4.4, .16): m = far_ & (abs(1 / np.maximum(k, .05) - z) < .035) & (abs(u) < 21); img[m] = slag[1]      # sleepers and rails that run to the furnace
    for s in (-1, 1): m = far_ & (abs(u - s * 15) / d < .5 + .7 * k); img[m] = C('8c6058'); img[m & (u * s < 15)] = C('d89060')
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
    img = xbr.double(img); warm = np.kron(warm, np.ones((2, 2)))
    H = GH; Y, X = np.mgrid[0:H, 0:W].astype(float); Y += G0
    img = clamp(img + warm[..., None] * C('a03010') * .35)
    shade = np.interp(Y, [226, 300, 326, 350, 480], [1, 1, .66, .32, .12])[..., None]
    img = clamp(img * (shade + (1 - shade) * C('1a1020') * .5) + (1 - shade) * C('140c18') * .5)
    img = over(img, np.broadcast_to(C('ff8c40'), img.shape), np.interp(Y, [226, 262], [.50, 0]) * np.exp(-((X - 366) / 70) ** 2))
    soft = np.interp(Y, [226, 278, 296], [.6, .5, 0])[..., None]; img = img * (1 - soft) + blur(img, 2.8) * soft      # calm behind the fighters
    focus = np.interp(Y, [226, 312, 330, 350, 480], [0, 0, .8, 2, 4])
    lv = [img] + [blur(img, s) for s in (1.2, 2.6, 5, 9)]
    out = sum(l * clamp(1 - np.abs(focus - i))[..., None] for i, l in enumerate(lv))
    save('cinder_ground', clamp(out), clamp((Y - 226) / 3), quant=4, colours=256)
    # light only, half as large: the game adds it to the ground
    core = hot[..., None] * (C('ffb040') * clamp(hot * 1.6 - .5)[..., None] + C('ff4a14') * clamp(1.5 - hot * 1.6)[..., None])
    lit = clamp(core * .95 + gf(hot, 2.2)[..., None] * C('ff5a18') * .85 + gf(hot, 6)[..., None] * C('d03810') * .9)
    lit = np.stack([lit, blur(lit, 1.3)]); k = np.clip(np.interp(yy, [0, 12, line - 8, line + 12, line + 30], [1, .6, 0, .1, 1]), 0, 1)[..., None]
    lit = (lit[0] * (1 - k) + lit[1] * k) * np.interp(yy, [5, 14], [0, 1])[..., None]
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
