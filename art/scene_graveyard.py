"""Paints the layers of the Graveyard: a full moon behind a chapel without a roof, and crooked
stones on both sides of the way that leads there.

The moon, the windows and the way are the bright places. They lie between the two who fight,
behind each of them the night stays dark and calm.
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
from raster import Canvas, hexc, rot, slab
from scene import C, W, blur, clamp, noise, over, ramp, save
from scene_cinder import Sheet

G0, GH = 216, 270           # where the ground begins and how high its picture is
MOON = (366, 88, 33)        # where it stands and how large it is, on the far layer
SOUL = C('5cf0d8')
NIGHT = [(0, '0c1030'), (.4, '1c2450'), (.7, '3a4880'), (1, '9cb4d8')]      # wood and iron close by
HAZE = [(0, '3a4684'), (.5, '5868a4'), (1, 'a4b8dc')]                       # the same far away
STONE = [(0, '1e2654'), (.35, '38447c'), (.65, '6070a4'), (.88, '98acd0'), (1, 'dce8ec')]


def limb(s, x0, y0, x1, y1, w0, w1, cols, v=.30):
    """A branch or a beam from one point to another, moonlit from the upper right."""
    dx, dy = x1 - x0, y1 - y0; L = dx * dx + dy * dy + 1e-6; r = max(w0, w1) + 2
    X0, X1, Y0, Y1 = int(max(min(x0, x1) - r, 0)), int(min(max(x0, x1) + r + 1, W)), int(max(min(y0, y1) - r, 0)), int(min(max(y0, y1) + r + 1, s.h))
    if X1 <= X0 or Y1 <= Y0: return
    xx, yy = s.xx[Y0:Y1, X0:X1], s.yy[Y0:Y1, X0:X1]
    t = clamp(((xx - x0) * dx + (yy - y0) * dy) / L); px, py = xx - x0 - t * dx, yy - y0 - t * dy
    w = w0 + (w1 - w0) * t; m = np.hypot(px, py) < w
    s.img[Y0:Y1, X0:X1][m] = ramp(clamp(v + .42 * (px * .75 - py * .65) / w), cols)[m]; s.al[Y0:Y1, X0:X1][m] = 1


def tree(s, x, y, w, L, ang, cols, seed, depth=6, crook=20, v=.30):
    """A bare tree. ang 0 points up, positive to the right."""
    r = np.random.default_rng(seed)
    def grow(x, y, w, L, a, d):
        n = 3; b = a
        for i in range(n):
            b = a + r.normal(0, crook * .55); w1 = w * .88; q = L / n
            x1, y1 = x + q * np.sin(np.radians(b)), y - q * np.cos(np.radians(b))
            limb(s, x, y, x1, y1, w, w1, cols, v); x, y, w = x1, y1, w1
            if d and r.random() < .45 and i: grow(x, y, w * .42, L * .55, b + r.choice([-1, 1]) * r.uniform(35, 70), d - 2 if d > 1 else 0)
        if d <= 0 or w < .5: return
        side = r.choice([-1, 1])
        grow(x, y, w * .80, L * r.uniform(.72, .9), b + side * r.uniform(8, 28), d - 1)
        grow(x, y, w * .58, L * r.uniform(.6, .8), b - side * r.uniform(22, 50), d - 1)
    if w > 6:                                                 # its roots
        for k in (-1.5, -.8, .8, 1.6): limb(s, x + k * w * .4, y - 12, x + k * w * 1.6, y + 3, w * .5, w * .18, cols, v)
    grow(x, y, w, L, ang, depth)


def headstone(s, x, foot, w, h, lean, kind, cols, v=.34):
    """A stone: 0 round, 1 pointed, 2 a slab, 3 a pillar with a ball."""
    a = np.radians(lean); u = (s.xx - x) * np.cos(a) + (s.yy - foot) * np.sin(a); t = -(s.xx - x) * -np.sin(a) * -1 - (s.yy - foot) * np.cos(a)
    top = h - w * (1 - np.sqrt(clamp(1 - (u / w) ** 2))) if kind == 0 else h - abs(u) * .8 if kind == 1 else np.full(u.shape, h * 1.)
    half = w * (.55 + .35 * (t < h * .16) + .30 * ((t > h * .80) & (t < h * .88))) if kind == 3 else w
    m = (abs(u) < half) & (t > -3) & (t < top); ball = kind == 3 and (np.hypot(u, t - h - w * .45) < w * .55)
    if kind == 3: m |= ball
    face = v + .16 * u / w + .20 * (noise(s.h, W, 7, 3, int(x) + 3) - .5) + .36 * (u / w > .72) + .30 * (t > top - max(h * .05, 1.6)) - .16 * clamp(1 - t / 9)
    if kind == 3: face = np.where(ball, v + .5 * clamp((u - t + h) / w), face)
    s.put(m, ramp(clamp(face), cols))


def far():
    """A row here is ten pixels further down than on the screen, a column forty to the right."""
    H = 300; yy, xx = np.mgrid[0:H, 0:W].astype(float); mx, my, mr = MOON
    img = ramp(yy / H, [(0, '10163c'), (.25, '1a2658'), (.5, '2c3c74'), (.68, '40548c'), (1, '3c4c80')])
    r = np.random.default_rng(3)
    for _ in range(80):
        x, y = r.integers(0, W), int(r.integers(2, 130)); img[y:y + 2, x:x + 2] = np.maximum(img[y:y + 2, x:x + 2], C('d8e4fc') * (.35 + .4 * r.random()))
    d = np.hypot(xx - mx, yy - my)
    img = clamp(img + np.exp(-(d / 40) ** 1.2)[..., None] * C('b8d0f0') * .46 + np.exp(-(d / 88) ** 2)[..., None] * C('6c8cd0') * .32)
    # clouds with silver edges, torn towards the left
    n = noise(H, W * 2, 90, 5, 11)[:, ::2] * .6 + noise(H * 3, W, 60, 4, 12)[::3] * .4; cl = clamp((n - .50) * 7) * clamp(1.25 - abs(yy - 92) / 88)
    edge = clamp(np.exp(-(d / 74) ** 2) * 1.3 + .10) * clamp(1.2 - 1.1 * cl)
    img = over(img, ramp(clamp(edge), [(0, '222c5c'), (.5, '5868a4'), (1, 'e8f0f4')]), cl * .72)
    moon = ramp(clamp(.86 - 1.3 * clamp(noise(H, W, 19, 3, 5) - .50) - .10 * (xx - mx + my - yy < -14)), [(0, '8c9cc0'), (.6, 'd4dcdc'), (1, 'fffdec')])
    img = over(img, moon, clamp(mr - d + .5) * (1 - .55 * cl * (yy > my + 8)))
    # hill behind hill, with stones and trees on them, darker towards the edges
    lit = np.exp(-((xx - mx) / 95) ** 2)
    for i, (base, amp, c0, c1, sd) in enumerate(((196, 24, '34447c', '2c3a6c', 21), (212, 18, '28346a', '26325e', 22))):
        ridge = base - amp * (noise(1, W, 130, 3, sd)[0] - .5) * 3; s = Sheet(H); cols = [(0, c0), (1, '6478b0')]
        for k in range(26):
            x = r.integers(4, W - 4); headstone(s, x, ridge[x] + 3, r.uniform(3, 5.5), r.uniform(9, 17), r.normal(0, 7), int(r.integers(0, 4)), cols, .10)
        for x in ((90, 262, 640) if i else (30, 196, 330, 604, 700)): tree(s, x, ridge[x] + 3, 3.4 + i, 22 + 8 * i, r.normal(0, 8), cols, 60 + x, 5, 22, .08)
        img = over(img, s.img, s.al); img = over(img, ramp(clamp((yy - ridge) / 46), [(0, c0), (1, c1)]), clamp((yy - ridge) / 2))
        fog = np.exp(-((yy - base - 16) / 10) ** 2) * (.45 + .8 * (noise(H, W, 70, 3, sd + 5) - .3)) * (.25 + .75 * lit); img = over(img, np.broadcast_to(C('8098cc'), img.shape), clamp(fog) * .7)
    img = blur(img, .8); img = np.concatenate([np.repeat(img[:1], 20, 0), img]); save('graveyard_far', clamp(img), np.ones(img.shape[:2]), scale=2, quant=5, colours=160)


R = lambda *c: [hexc(x) for x in c]
MIST = C('1e2850'), C('2c3a6a')                          # near and far: the night between the stones
BARK = R('12142c', '20244a', '343c68', '505c8c', '98acd0')
MATS = clock.METAL | {
    'stone': (R('20264e', '3a4474', '5c6a9c', '8c9cc4', 'd8e4ec'), .2), 'bark': (BARK, .1), 'moss': (R('1c3c4c', '2c5c5c', '4c8474', '88b494'), .1),
    'roof': (R('181a38', '282e58', '3e4878', '6474a4', 'a8bcdc'), .2), 'soul': (R('24a8a8', '48d4c4', '80f0d8', 'b8fce8'), 'glow'), 'dusk': (R('103048', '1c5870', '2c8c98', '60ccc4'), 'glow'),
}
TREES = [(18, .86, 4), (632, .82, 23), (118, .50, 9), (548, .47, 12), (222, .30, 7), (446, .28, 15)]          # place, scale, seed
STONES = [  # place, scale, kind, half width, height, how far it leans: large ones only at the edges
    (72, .84, 0, 15, 42, -8), (584, .80, 1, 14, 46, 7), (110, .70, 3, 9, 50, 4), (626, .62, 0, 14, 36, -6), (40, .60, 2, 13, 34, 8), (560, .62, 2, 12, 28, -12), (150, .54, 1, 13, 38, -5),
    (520, .50, 0, 13, 36, 9), (186, .43, 0, 13, 34, 9), (484, .42, 3, 9, 46, -4), (212, .38, 2, 12, 26, -10), (456, .36, 1, 13, 38, 6), (92, .40, 0, 13, 38, 5), (600, .40, 3, 9, 46, 5), (238, .32, 3, 9, 44, 5), (426, .31, 0, 13, 34, -8),
    (170, .29, 1, 13, 38, 6), (500, .28, 0, 13, 36, 7), (134, .27, 0, 12, 34, -6), (540, .27, 2, 13, 30, 5), (268, .26, 0, 13, 34, -7), (392, .25, 1, 13, 38, 5), (60, .28, 2, 13, 34, -6), (640, .27, 1, 13, 36, 6)]
FENCE = [.66, .55, .47, .41, .365, .33, .30, .275]          # posts of the fence on both sides of the way
LAMPS = [(264, .44), (376, .44)]


def misty(img, k): return depth.misty(img, k, *MIST, C('10163a'), C('9098c0'), .80, .6)


def finish(c, x, k, ox, oy):
    img = c.finish(MATS, front=1, ember=(20, 90, 90))[0]; out = misty(img, k)
    lit = (img[..., :3][:, :, None] == np.array(MATS['soul'][0])).all(-1).any(-1); out[lit, :3] = img[lit, :3] * .5 + out[lit, :3] * .5      # a light shines through the night
    return (x, k, k, False, out, ox, oy)


def bare(a):
    """A tree without leaves."""
    x, k, seed = a; S = 150 * k; w, h = int(S * 1.5), int(S * 1.25); c = Canvas(w, h, w / 2, 3, yaw=0, pitch=5); r = np.random.default_rng(seed)
    def grow(p, a, q, L, w0, d):
        n = 3
        for i in range(n):
            a += r.normal(0, .20); q += r.normal(0, .2); e = p + L / n * np.array([np.sin(a), np.cos(a), np.sin(q) * .4]); c.tube([p, e], [w0, w0 * .88], 'bark', new=False, step=max(.6, w0 * .3)); p, w0 = e, w0 * .88
            if i and d > 1 and r.random() < .5: grow(p, a + r.choice([-1, 1]) * r.uniform(.6, 1.2), q, L * .55, w0 * .45, d - 2)
        if d <= 0 or w0 < .42: return
        s = r.choice([-1, 1]); grow(p, a + s * r.uniform(.15, .5), q + .8, L * r.uniform(.72, .9), w0 * .80, d - 1); grow(p, a - s * r.uniform(.4, .9), q - .8, L * r.uniform(.6, .8), w0 * .58, d - 1)
    t = S * .052; c.new(); grow(np.array([0, 0, 0.]), r.normal(0, .08), 0., S * .34, t, 6 if k > .4 else 4)
    for d in (-1, .2, 1): c.tube([(0, t * 1.6, 0), (d * t * 1.6, t * .5, t * .7), (d * t * 2.7, -t * .3, t)], [t * .8, t * .5, t * .2], 'bark', new=False)
    c.cut(h - 2); return finish(c, x, k, w / 2, h - 3)


def stone(a):
    """0 round, 1 pointed, 2 broken off, 3 a pillar with a ball."""
    x, k, kind, wide, tall, lean = a; q = k; W_, T_ = wide * q, tall * q; w, h = int(W_ * 4) + 12, int(T_ * 1.5) + 12
    c = Canvas(w, h, w / 2, 4, yaw=24 if x < 320 else -24, pitch=9); deep = max(5 * q, 1.4)
    c.hull((0, 0, 0), slab(W_ * 1.25, 2.4 * q + .6, deep * 1.7), 'stone'); c.world = rot('z', lean)
    if kind == 0:
        c.hull((0, (T_ - W_) / 2, 0), slab(W_, (T_ - W_) / 2, deep), 'stone'); c.hull((0, T_ - W_, 0), clock.disc(deep, W_, 20), 'stone', R=rot('y', 90), new=False)
    elif kind == 1: c.hull((0, T_ / 2, 0), slab(W_, T_ / 2, deep) + [((s * .7, .714, 0), T_ * .36 + W_ * .16) for s in (-1, 1)], 'stone')
    elif kind == 2: c.hull((0, T_ / 2, 0), slab(W_, T_ / 2, deep) + [((-.34, .94, 0), T_ * .36), ((.62, .78, 0), T_ * .42)], 'stone')
    else:
        for y, r, z in ((.10, 1.2, .10), (.46, .62, .36), (.84, .95, .05)): c.hull((0, T_ * y, 0), slab(W_ * r, T_ * z, W_ * r, .3), 'stone')
        c.blob((0, T_ * .89 + W_ * .6, 0), W_ * .62, 'stone')
    if k > .5:
        for y in (.62, .50, .38): c.hull((0, T_ * y, deep), slab(W_ * (.55 if y > .4 else .3), .5, .3), 'black')      # an inscription nobody can read any more
    for i in (-.8, -.1, .7): c.blob((W_ * i, .6, deep), (W_ * .4, 1.4 + 2.2 * q, 2), 'moss')
    c.cut(h - 3); return finish(c, x, k, w / 2, h - 4)


def pointed(half, tall, thin):
    """Planes of a pointed window that stands on its foot."""
    return slab(half, tall / 2, thin) + [((s * .83, .56, 0), tall * .28 + half * .20) for s in (-1, 1)]


def chapel(a):
    """Small and open to the sky; somebody still lights the candles."""
    x, k = a; q = k; w, h = 116, 104; ox = 70; c = Canvas(w, h, ox, 4, yaw=26, pitch=6)
    c.hull((-34 * q, 34 * q, 0), slab(78 * q, 34 * q, 40 * q), 'stone')
    c.hull((-82 * q, 68 * q, 0), slab(30 * q, 80 * q, 60 * q) + [((0, .70, s * .714), 30 * q) for s in (-1, 1)] + [((0, -1, 0), 0)], 'roof')     # what is left of the roof
    for i in range(5):                                       # and rafters where it is gone
        X = (-40 + 17 * i) * q
        for s in (-1, 1): c.tube([(X, 68 * q, s * 40 * q), (X, 108 * q, 0)], [.75], 'roof')
    c.tube([(-50 * q, 108 * q, 0), (32 * q, 108 * q, 0)], [.8], 'roof')
    c.hull((66 * q, 82 * q, 0), slab(25 * q, 82 * q, 25 * q), 'stone')
    for y in (76, 162): c.hull((66 * q, y * q, 0), slab(28 * q, 3 * q, 28 * q), 'stone')
    c.hull((66 * q, 165 * q, 0), [((0, -1, 0), 0)] + [((s * .955, .296, 0), 26 * q) for s in (-1, 1)] + [((0, .296, s * .955), 26 * q) for s in (-1, 1)] + [((0, 1, 0), 90 * q)], 'roof')
    c.tube([(66 * q, 244 * q, 0), (66 * q, 278 * q, 0)], [.6], 'brass'); T = c.toward(1); X = np.linalg.inv(c.V) @ np.array([1., 0, 0]); c.tube([X * -3 + (66 * q, 264 * q, 0), X * 3 + (66 * q, 264 * q, 0)], [.7], 'brass')
    for X in (-88, -58, -28, 2): c.hull((X * q, 38 * q, 40 * q), pointed(8 * q, 40 * q, 1), 'soul')
    c.hull((66 * q, 24 * q, 25 * q), pointed(11 * q, 46 * q, 1), 'soul'); c.hull((66 * q, 122 * q, 25 * q), pointed(9 * q, 40 * q, 1), 'soul')
    c.cut(h - 3); return finish(c, x, k, ox, h - 4)


def lamp(a):
    """A lantern on a post, with one of the lights in it that never burn down."""
    x, k = a; q = k; w, h = 24, int(66 * q) + 12; c = Canvas(w, h, w / 2, 3, yaw=20, pitch=8)
    c.hull((0, 2 * q, 0), slab(7 * q, 3 * q, 7 * q), 'black'); c.tube([(0, 0, 0), (0, 44 * q, 0)], [1.1], 'black')
    c.hull((0, 52 * q, 0), slab(5.5 * q, 7 * q, 5.5 * q), 'soul'); c.hull((0, 44 * q, 0), slab(7.5 * q, 1.4 * q, 7.5 * q), 'black'); c.hull((0, 60 * q, 0), [((0, -1, 0), 0)] + [((s * .7, .714, 0), 6 * q) for s in (-1, 1)] + [((0, .714, s * .7), 6 * q) for s in (-1, 1)], 'black')
    c.cut(h - 2); return finish(c, x, k, w / 2, h - 3)


def fence(a):
    """The iron bars from one post to the next one, which is further away."""
    side, i = a; k0, k1 = FENCE[i], FENCE[i + 1]; at = lambda k: 320 + side * 232 * k; img = np.zeros((64, 180, 4), np.uint8); ox, oy = 90, 58
    def bar(x, y0, y1, tone, w=1): img[int(round(y1)):int(round(y0)) + 1, int(round(x)):int(round(x)) + w] = (*BARK[tone], 255)
    for t in np.linspace(0, 1, 7)[:-1]:
        k = 1 / (1 / k0 + (1 / k1 - 1 / k0) * t); x, y = ox + (at(k) - at(k0)) / 2, oy + (k - k0) * 39; tall = 34 * k
        if t == 0: bar(x - 1, y, y - tall * 1.15, 1, 3); bar(x + 1, y, y - tall * 1.15, 3)
        else: bar(x, y, y - tall * (1.06 if round(t * 6) % 2 else .96), 2 if k > .4 else 1)
    for f in (.30, .84):
        a_, b_ = (ox, oy - 34 * k0 * f), (ox + (at(k1) - at(k0)) / 2, oy + (k1 - k0) * 39 - 34 * k1 * f); n = int(abs(b_[0] - a_[0]) * 2) + 2
        for t in np.linspace(0, 1, n): img[int(round(a_[1] + (b_[1] - a_[1]) * t)), int(round(a_[0] + (b_[0] - a_[0]) * t))] = (*BARK[2], 255)
    return (at(k0), k0, k0, False, misty(img, k0), ox, oy)


@raster.fine(2)                                                                 # its pixels are those of the screen
def mid():
    with ProcessPoolExecutor() as ex:
        jobs = [ex.submit(f, a) for f, l in ((bare, TREES), (stone, STONES), (chapel, [(312, .30)]), (lamp, LAMPS), (fence, [(s, i) for s in (-1, 1) for i in range(len(FENCE) - 1)])) for a in l]
        write('graveyard', [j.result() for j in jobs], 'scene_graveyard.py')


def ground():
    w, h = W // 2, GH // 2
    yh = (212 - G0) / 2; yy, xx = np.mgrid[0:h, 0:w].astype(float); d = 40 / (yy - yh); u, v = (xx - w / 2) * d, d; line = (290 - G0) / 2
    ui, vi = np.clip((u * 3.2 + 600).astype(int), 0, 1199), np.clip((v * 38).astype(int), 0, 399)
    base, fine = noise(400, 1200, 60, 4, 51)[vi, ui], noise(400, 1200, 14, 3, 52)[vi, ui]
    G = np.array([C(c) for c in ('121a40', '1c2c54', '2a4264', '3e5e74', '5e8088', '8ca8a4')])
    E = np.array([C(c) for c in ('201c40', '363260', '565482', '7e80a8', 'aab0cc', 'dce4e4')])
    moonlit = np.exp(-(((xx - 180) / 62) ** 2 + ((yy - line + 4) / 24) ** 2))
    t = clamp(.34 + .9 * (base - .5) + .35 * (fine - .5) + .22 * moonlit); img = G[np.clip((t * 6).astype(int), 0, 5)]
    r = np.random.default_rng(6); wob = 11 * (noise(1, w, 50, 3, 55)[0] - .5)
    lane = np.exp(-np.abs((yy - line - .5 - wob * .7) / 6.8) ** 3) * clamp(1.15 - ((xx - w / 2) / (w * .48)) ** 6) * clamp(.10 + 1.6 * noise(h, w, 18, 3, 58))
    k = (yy - yh) / 39; way = clamp((13 * k + 1.5 * (fine - .5) * 8 * k - abs(xx - w / 2)) / 1.5) * (k < .92)      # the way to the chapel
    img[way > .5] = E[np.clip((clamp(.42 + .5 * (fine - .5) + .16 * moonlit) * 6).astype(int), 0, 4)][way > .5] * .86; lane = np.maximum(lane, way)
    for y in range(3, h):                                       # short, dry grass
        size = 1 + (y - yh) / 19
        for _ in range(int(w * .24)):
            x = r.integers(0, w)
            if r.random() < lane[y, x] * 1.7: continue
            k = int(np.clip(t[y, x] * 6 + r.normal(.1, .7), 0, 5)); L = int(size * (.6 + .8 * r.random()) + .5); s = r.choice([-1, -1, 0, 1])
            for j in range(L):
                X, Y = x + (s if j > L * .5 else 0), y - j
                if 0 <= X < w and 0 <= Y: img[Y, X] = G[min(k + (j >= L - 1), 5)] * (.78 + .22 * j / max(L - 1, 1))
    # an old path of flagstones, sunk into the ground
    gx, gy = np.meshgrid(np.arange(-700, 700, 21.), np.arange(line - 14, line + 17, 6.4))
    pts = np.stack([(gx + 10 * (np.arange(gy.shape[0]) % 2)[:, None] + r.normal(0, 4.2, gx.shape)).ravel() + w / 2, (gy + r.normal(0, .9, gy.shape)).ravel()], -1)
    q = np.stack([xx + 3 * (fine - .5), (yy - wob * .7)], -1).reshape(-1, 2) * (1, 3.0); dist, idx = cKDTree(pts * (1, 3.0)).query(q, k=2)
    gap = (dist[:, 1] - dist[:, 0]).reshape(h, w); cell = idx[:, 0].reshape(h, w); tone = r.random(len(pts))[cell]; there = r.random(len(pts))[cell] < .84
    m = (lane > .34 + .20 * r.random((h, w))) & (way < .5); et = clamp(.36 + .30 * (tone - .5) + .45 * (fine - .5) + .26 * moonlit)
    soil = np.clip((et * 6 - 1.2 + (r.random((h, w)) < .06)).astype(int), 0, 5); img[m] = E[soil[m]]
    flag = m & there & (gap > 2.4); up = clamp((pts[cell][..., 1] - (yy - wob * .7)) / 3)
    img[flag] = E[np.clip((et * 6 + .5 + 1.0 * (up > .55)).astype(int), 0, 5)][flag]; img[m & there & (gap <= 2.4)] = E[0] * .9
    moss = flag & (noise(h, w, 7, 3, 61) > .60); img[moss] = G[np.clip((t * 6).astype(int) + 1, 0, 4)][moss]
    for _ in range(60):                                         # leaves from last autumn
        x, y = r.integers(4, w - 4), int(r.normal(line + 2, 11))
        if 2 < y < h - 2: img[y, x:x + 2] = C(r.choice(['7c5c80', '9c7088', '6c5880'])); img[y + 1, x] = C('2a2450')
    img = xbr.double(img); H = GH; Y, X = np.mgrid[0:H, 0:W].astype(float); Y += G0
    shade = np.interp(Y, [226, 300, 326, 350, 480], [.68, .88, .68, .34, .12])[..., None]
    img = clamp(img * (shade + (1 - shade) * C('141a40') * .5) + (1 - shade) * C('0c1028') * .5)
    fog = clamp(np.interp(Y, [226, 244, 268], [.50, .28, 0]) * (.6 + .9 * (noise(H, W, 60, 3, 62) - .2))); img = over(img, np.broadcast_to(C('46588e'), img.shape), clamp(fog))
    soft = np.interp(Y, [226, 278, 296], [.6, .5, 0])[..., None]; img = img * (1 - soft) + blur(img, 2.8) * soft      # calm behind the fighters
    lv = [img] + [blur(img, k) for k in (1.2, 2.6, 5, 9)]
    focus = np.interp(Y, [226, 312, 330, 350, 480], [0, 0, .8, 2, 4])
    save('graveyard_ground', clamp(sum(l * clamp(1 - np.abs(focus - i))[..., None] for i, l in enumerate(lv))), clamp((Y - 226) / 3), quant=5, colours=144)


def lava():
    """Light only, half as large, added to the ground: the glow of the candles and the fog it hangs in."""
    w, h = W // 4, GH // 4; yy, xx = np.mgrid[0:h, 0:w].astype(float); x, y = xx * 4, yy * 4 + G0; v = np.zeros((h, w))
    for a, b, k, q in ((126, 268, .8, 52), (304, 246, .6, 40), (416, 246, .6, 40), (360, 238, .25, 60), (560, 264, .7, 50), (642, 276, .8, 50), (52, 262, .7, 50), (40, 312, .45, 46), (674, 316, .45, 46)):
        v += k * (np.exp(-(((x - a) / q) ** 2 + ((y - b) / (q * .20)) ** 2)) * .55 + np.exp(-(((x - a) / (q * .3)) ** 2 + ((y - b) / (q * .08)) ** 2)) * .5)
    drift = clamp(noise(h * 5, w, 26, 4, 81)[::5] - .40) * 2.4 * np.interp(y, [226, 238, 262, 284, 300, 326], [.2, 1, .8, .32, .35, 0])
    img = v[..., None] * C('1c8c88') + drift[..., None] * C('5474b8') * .55
    save('graveyard_lava', clamp(img * np.interp(y, [226, 240, 320, 345], [0, 1, 1, 0])[..., None]), quant=4)


def near():
    H = 200; s = Sheet(H); r = np.random.default_rng(14); DARK = [(0, '060818'), (.6, '101838'), (1, '2c3c68')]
    headstone(s, 26, 206, 34, 92, 9, 0, DARK, .20); headstone(s, 700, 206, 32, 80, -11, 1, DARK, .24); headstone(s, 648, 206, 18, 44, 7, 2, DARK, .18)
    for i in range(190):
        x = r.random() * W; e = abs(x - W / 2) / (W / 2)
        if r.random() > .10 + 1.0 * e ** 2: continue
        L = 14 + 66 * e ** 2.2 + 22 * r.random(); lean = r.normal(-6, 16); limb(s, x, H, x + lean, H - L, 2.6, .5, DARK, .3 + .3 * r.random())
    tree(s, 760, 40, 6, 44, -64, DARK, 31, 4, 24, .2)
    a = gf(s.al, 4.2); img = clamp(blur(s.img * s.al[..., None], 4.2) / np.maximum(a, .02)[..., None])
    for x, y, q in ((84, 150, 6), (112, 172, 4), (620, 158, 5), (56, 104, 3.5), (676, 104, 4.5), (590, 178, 3.5)):
        d = np.hypot(s.xx - x, s.yy - y); k = clamp(1.3 - d / q); img = over(img, np.broadcast_to(SOUL, img.shape), k); a = np.maximum(a, k * .8)
        img = clamp(img + np.exp(-(d / (q * 3.2)) ** 2)[..., None] * C('2c9c98') * .35)
    save('graveyard_near', img, clamp(a * 1.05), scale=4)


def rays():
    """Moonlight that falls through the fog."""
    h, w = 90, 180; yy, xx = np.mgrid[0:h, 0:w].astype(float); mx, my = MOON[0] / 4, (MOON[1]) / 3.78
    ang = np.degrees(np.arctan2(yy - my, xx - mx)); d = np.hypot(xx - mx, yy - my)
    beam = sum(p * np.exp(-((ang - a) / q) ** 2) for a, q, p in ((38, 4, .6), (57, 5, .8), (76, 5, 1), (92, 5, .9), (109, 5, 1), (127, 5, .8), (145, 4, .6)))
    beam *= np.exp(-d / 62) * clamp((d - 7) / 10) * clamp((h - yy) / 34) * .62
    glow = np.exp(-(d / 13) ** 1.3) * .34 * clamp((d - 5.5) / 5)
    v = gf(beam, 1.2) + glow
    save('graveyard_rays', clamp((beam[..., None] * C('a8c8f8') + glow[..., None] * C('d0e0ff')) / np.maximum(beam + glow, 1e-3)[..., None]), clamp(v * .8))


if __name__ == '__main__':
    for t in sys.argv[1:] or ['far', 'mid', 'ground', 'lava', 'near', 'rays']: globals()[t]()
