"""Paints the layers of Marrow Bay: python3 art/scene_bay.py [place] [layer]

beach    paper that nobody has painted yet: sun, clouds and sea are thin ink, and only a few things have got their coat of Almost
town     houses on steps, all in Almost; the windows are the only warm thing in it
skies    the quay below the town for the last fight. skies_blue_far is the same view after the blue has come back: the game wipes from one to the other

The hard road at the beach is under water (beach_deep_ground), in town the paint is still wet (town_wet_ground)."""
import sys
import numpy as np
import raster
import bay
import depth
import scene_low as low
from bay import BAY, bucket, casa, drips, ladder
from clock import drum
from raster import Canvas, crag, rot, slab
from scene import C, W, clamp, noise, over, ramp, save
from scene_low import H, XX, YY, finish, glow, sky
from snow import WINTER

low.SEA = WINTER | BAY
low.SCRIPT = 'scene_bay.py'
INK, FAINT = C('6c6068'), C('c4b8ac')


def pen(img, m, k=1., col=INK): img[m] = img[m] * (1 - k) + col * k


def calm(): return 1 - .82 * np.exp(-(((XX - 360) / 190) ** 2))                     # nothing is drawn boldly behind the fighters


def paper(tone='f8f2e4'):
    g = noise(H, W, 3, 2, 1); f = noise(H, W, 70, 3, 2); return C(tone) * (.965 + .035 * g + .03 * (f - .5))[..., None]


def cloud(img, cx, cy, w, k=1.):
    d = np.minimum.reduce([np.hypot(XX - cx - a * w, YY - cy + b * w) / (c * w) for a, b, c in ((-.7, 0, .36), (-.2, .26, .46), (.36, .16, .42), (.8, -.02, .3))]); pen(img, (np.abs(d - 1) < 1.1 / (w * .4)) & (YY < cy + 3), k); pen(img, (np.abs(YY - cy - 3.4) < .8) & (np.abs(XX - cx) < w * 1.02), k)
    for i in range(4): pen(img, (np.abs(YY - cy + 2 + 2.6 * i - .5 * (XX - cx)) % 60 < .9) & (d < .92) & (np.abs(XX - cx - w * .3) < w * .3), k * .4)


def waves(img, y0, y1, n, seed, k=1.):
    """The sea is only the lines that somebody would have drawn first."""
    r = np.random.default_rng(seed); q = calm()
    for i in range(n):
        y = y0 + (y1 - y0) * ((i + r.random()) / n) ** 1.3; z = (y - y0) / (y1 - y0); L = r.uniform(16, 60) * (.5 + z); x = r.uniform(-10, W - 10); a = 1 + 2.2 * z; t = (XX - x) / L; m = (t > 0) & (t < 1) & (np.abs(YY - y + a * np.abs(np.sin(t * np.pi * 2))) < .5 + .4 * z); img[m] = img[m] * (1 - (.9 * k * q[m])[:, None]) + INK * (.9 * k * q[m])[:, None]


def brush(edge, y, seed=5): return edge + 26 * (noise(H, W, 26, 3, seed) - .5) * 2 + 8 * np.sin(YY / 5.) * (noise(H, W, 9, 2, seed + 1) > .5) - (YY - y) * .25


def almost_sky(shift=0.):
    f, n = noise(H * 2, W, 40, 3, 2)[H:], noise(H * 2, W, 120, 3, 3)[H:]; wash = clamp(.26 + (n - .5) * .5 + YY / 480 + .07 * np.sin((YY + 14 * f) / 4.) + shift); img = ramp(wash, [(0, '6a546c'), (.4, '8a788a'), (.7, 'aca0a6'), (1, 'd0c8c6')]); q = np.sin((YY + 26 * f + XX * .08) / 13.) > .84; k = (.42 * calm())[..., None]; return np.where(q[..., None], img * (1 - k) + C('b2bfa8') * k, img)


def stamp(img, c, x, y, haze=0., hc=None):
    a = c.finish(low.SEA, front=1)[0].astype(float) / 255; h, w = a.shape[:2]; X, Y = int(x - c.ox), int(y - (c.h - c.oy)); X0, Y0, X1, Y1 = max(X, 0), max(Y, 0), min(X + w, W), min(Y + h, H); p = a[Y0 - Y:Y1 - Y, X0 - X:X1 - X]; col = p[..., :3] * (1 - haze) + (0 if hc is None else hc) * haze; img[Y0:Y1, X0:X1] = img[Y0:Y1, X0:X1] * (1 - p[..., 3:]) + col * p[..., 3:]


# ---------------------------------------------------------------- what is far away

def far_beach():
    img = paper(); d = np.hypot(XX - 118, YY - 58); pen(img, np.abs(d - 24) < 1.)
    for i, a in enumerate(np.arange(12) * .5236): pen(img, (np.abs(np.sin(a) * (XX - 118) - np.cos(a) * (YY - 58)) < .9) & (np.cos(a) * (XX - 118) + np.sin(a) * (YY - 58) > 31) & (d < 39 + 6 * (i % 2)))
    cloud(img, 226, 46, 36, .8); cloud(img, 560, 74, 44, .9); cloud(img, 420, 34, 28, .35); m = XX > brush(664, 100); img[m] = almost_sky()[m]; pen(img, m & ~np.roll(m, 3, 1), 1, C('58425a'))        # the painted sky begins at the edge of the picture
    pen(img, (np.abs(YY - 186) < .8) & ~m, .75); waves(img, 190, 236, 34, 4)
    r = np.random.default_rng(8)
    for x, s in ((300, 1.), (452, .8)): pen(img, (np.abs(XX - x) < .7) & (YY < 186) & (YY > 186 - 16 * s), .5); pen(img, (np.abs(YY - 186 + 15 * s - (XX - x) * 1.3) < .9) & (XX >= x) & (XX < x + 9 * s), .5); pen(img, (np.abs(YY - 188 - 2 * s * np.sqrt(np.clip(1 - ((XX - x) / (11 * s)) ** 2, 0, 1))) < .7) & (np.abs(XX - x) < 11 * s), .5)
    finish(img, 'beach', .35, .03)


def terrace(img, rows, haze, hc, seed=1):
    """Rows of small houses, the ones behind stand higher."""
    r = np.random.default_rng(seed); kinds = (('almost', 'deep'), ('pale', 'almost'), ('deep', 'pale'), ('almost', 'pale'))
    for j, (y, x0, x1, s) in enumerate(rows):
        x = x0
        while x < x1:
            w, h = r.uniform(9, 14), r.uniform(10, 17); m, rf = kinds[int(r.integers(4))]; c = Canvas(int(44 * s) + 10, int(76 * s) + 10, int(22 * s) + 5, 5, yaw=-20 if x > 360 else 20, pitch=8); c.world = np.eye(3) * s; c.stretched = True; casa(c, 0, 0, 0, w, h, 8, m, rf, int(r.integers(90)), 2 + (h > 14), on=.55); stamp(img, c, x + w * s, y + r.uniform(-3, 3), haze * (1 - .25 * j), hc); x += (2 * w + r.uniform(1, 5)) * s


def far_town():
    """Steps full of houses on both sides, a street between them and calm sky over it."""
    img = almost_sky(.05); hc = C('b0a2ae'); hill = lambda x: 196 - 78 * clamp((np.abs(x - 360) - 60) / 290) ** .9; m = YY > hill(XX) - 6 + 8 * (noise(H, W, 40, 3, 12) - .5); img[m] = (C('78647c') * (.9 + .2 * noise(H, W, 8, 2, 13))[..., None])[m]
    for j, (dy, s) in enumerate(((2, .58), (24, .74), (46, .92), (70, 1.1))):
        r = np.random.default_rng(40 + j)
        for side in (-1, 1):
            x = 360 + side * (76 + 16 * j)
            while abs(x - 360) < 372:
                w, h = r.uniform(10, 15), r.uniform(11, 18); x += side * w * s; mat, rf = (('almost', 'deep'), ('pale', 'almost'), ('deep', 'pale'), ('almost', 'pale'))[int(r.integers(4))]; c = Canvas(int(46 * s) + 10, int(78 * s) + 10, int(23 * s) + 5, 5, yaw=-side * 18, pitch=8); c.world = np.eye(3) * s; c.stretched = True; casa(c, 0, 0, 0, w, h, 8, mat, rf, int(r.integers(90)), 2 + (h > 14), on=.7); stamp(img, c, x, min(hill(x) + dy + r.uniform(-3, 3), 214), .34 - .06 * j, hc); r.random() < .22 and glow(img, x, hill(x) + dy - 8, 16, 'ffb860', .16); x += side * (w + r.uniform(0, 3)) * s
    m = (np.abs(XX - 360) < 74) & (YY > 196); img[m] = C('8e7c90')
    for y in range(6): k = 198 + 5 * y; img[(YY >= k) & (YY < k + 2.4) & (np.abs(XX - 360) < 52 + 9 * y)] = C('b8acb2')                         # and up a stair
    finish(img, 'town', .40, .12)


def far_skies(blue=False):
    if blue:
        n, f = noise(H, W, 110, 4, 23), noise(H, W, 40, 3, 24); img = ramp(clamp(YY / 200 + (n - .5) * .3), [(0, '1c50c0'), (.4, '3c8cec'), (.8, '8cc8fc'), (1, 'd0ecff')]); c = clamp((noise(H * 3, W, 110, 5, 27)[::3] - .54) * 6) * np.interp(YY, [0, 30, 140, 180], [.3, .8, .7, 0]); img = over(img, np.broadcast_to(C('f0faff'), img.shape), c)
        s = YY > 184; img[s] = ramp(clamp((YY - 184) / 60 + .10 * np.sin(YY / 2.4 + 6 * f)), [(0, '64b4fc'), (.4, '2c80ec'), (1, '1c50c0')])[s]; q = s & (np.sin(YY / 1.7 + 9 * f + XX / 40) > .93); img[q] = C('c0ecff')
    else:
        img = almost_sky(.06); s = YY > 184; f = noise(H, W, 40, 3, 24); img[s] = ramp(clamp((YY - 184) / 60 + .08 * np.sin(YY / 2.4 + 6 * f)), [(0, 'c4b8ba'), (.5, '98869a'), (1, '765f76')])[s]; q = s & (np.sin(YY / 1.7 + 9 * f + XX / 40) > .93); img[q] = C('b2bfa8')
    terrace(img, ((196, -16, 150, .8), (196, 600, 716, .8), (182, 60, 190, .55), (184, 548, 660, .55)), .30 if not blue else .16, C('9c8c9c') if not blue else C('a8c8ec'), 7); finish(img, 'skies_blue' if blue else 'skies', .5, .14)


# ---------------------------------------------------------------- what stands there

def hut(seed):
    """A bathing hut on wheels. He got as far as its shoulders."""
    def paint(c):
        r = np.random.default_rng(seed); done = seed % 3 != 1
        for x in (-13, 13): [c.tube([np.array([x + 6 * np.cos(a), 6 + 6 * np.sin(a), 13]) for a in np.linspace(0, 6.283, 19)], [1.1], 'timber'), [c.tube([(x, 6, 13), (x + 6 * np.cos(a), 6 + 6 * np.sin(a), 13)], [.6], 'timber') for a in np.arange(6) * 1.047]]
        for i in range(9): x = -16 + 4 * i; k = 26 if done else 0; c.hull((x, 31, 0), slab(1.9, 20, 11, .3), 'paper'); k and c.hull((x, 10 + k * .5 + r.uniform(-2, 2), .3), slab(1.95, k * .5 - 1 + r.uniform(0, 3), 11.2, .3), 'almost')
        c.hull((0, 9.6, 0), slab(19, 1.4, 13), 'timber'); bay.gable(c, 0, 51, 0, 20, 13, 12, 'paper' if not done else 'pale'); c.hull((-2, 28, 11.8), slab(6, 15, .6), 'paper'); c.hull((-2, 28, 12.4), slab(5, 14, .4), 'deep' if done else 'paper'); [c.tube([(-7, y, 13), (3, y, 13)], [.4], 'ink') for y in (20, 28, 36)]; c.blob((2, 27, 13.4), .9, 'tin'); c.hull((11.5, 36, 11.8), slab(3, 4, .5), 'ink'); drips(c, -14, 15, 24, 11.9, seed, 6, 6) if done else None
        for y in range(3): c.hull((-2, 2 + 3 * y, 17 - 2 * y), slab(6, .8, 1.6), 'timber')
        bucket(c, 25, 0, 8, 1.1)
    return 74, 74, 26, 8, paint, None


def boat(seed):
    """Drawn, but not painted: one still sees the ribs that the pen began with."""
    def paint(c):
        n = 9
        for s in (-1, 1):
            for j in range(4): c.tube([np.array([-32 + 64 * u, 4 + 4.4 * j + 9 * (2 * u - 1) ** 4, s * (5 + 2.6 * j) * np.sin(np.pi * np.clip(u * .92 + .04, 0, 1)) ** .6]) for u in np.linspace(0, 1, 17)], [2.4], 'paper' if (j + seed) % 4 else 'almost', new=True)
        for x in (-14, 2, 16): c.hull((x, 17, 0), slab(2.4, .8, 11), 'timber')
        c.tube([(-20, 20, 14), (30, 26, 12)], [1], 'timber'); c.hull((33, 26.6, 12), slab(5, .6, 2.6), 'paper', R=rot('z', 7)); c.tube([(34, 15, 0), (46, 4, 8), (56, 1, 10)], [.7], 'rope'); c.hull((58, 1.4, 10), crag(4, 5, 4, 5), 'paper'); [c.tube([(x, 0, 12), (x, 9, 9)], [1.2], 'timber') for x in (-18, 20)]
    return 104, 50, 24, 9, paint, None


def tower(seed):
    """The foot of the lighthouse, and the line that he has reached."""
    def paint(c):
        A = np.arange(18) * .349; ring_ = lambda y0, y1, r, m: c.hull((0, (y0 + y1) / 2, 0), [((0, 1, 0), (y1 - y0) / 2), ((0, -1, 0), (y1 - y0) / 2)] + [((np.cos(a), .09, np.sin(a)), r - (y0 + y1) * .045) for a in A], m)
        ring_(0, 104, 22, 'paper'); ring_(0, 40, 22.7, 'almost'); drips(c, -15, 16, 40, 19.6, 4, 9, 7); c.hull((0, 106, 0), drum(1.6, 18, 18), 'paper'); [c.tube([(16.6 * np.cos(a), 107, 16.6 * np.sin(a)), (16.6 * np.cos(a), 115, 16.6 * np.sin(a))], [.7], 'ink') for a in np.arange(12) * .5236]; c.tube([(16.6 * np.cos(a), 115, 16.6 * np.sin(a)) for a in np.linspace(0, 6.283, 25)], [.7], 'ink'); c.hull((0, 114, 0), drum(8, 10, 12), 'lit'); c.hull((0, 126, 0), drum(5, 13, 14, 1), 'paper')
        c.hull((0, 11, 20.6), slab(5.6, 11, 1), 'timber'); [c.hull((x, y, 20.6 - y * .08), slab(2.4, 3.6, .8), 'ink') for x, y in ((-6, 56), (4, 82))]; ladder(c, (19, 0, 26), (12, 54, 16)); bucket(c, 30, 0, 20, 1.2); bucket(c, -26, 0, 18, 1); c.tube([(27, 9.6, 21), (35, 11, 23)], [.8], 'timber')
        for y in range(46, 104, 9): [c.mark((x, y + .6 * np.sin(x), 21 - y * .09), -1) for x in np.arange(-16, 17, .8) if (int(x) + y) % 7 > 2]                                            # courses of stone, in ink
    return 96, 140, 20, 6, paint, None


def posts(seed):
    """What is left of a pier."""
    def paint(c):
        r = np.random.default_rng(seed)
        for i in range(6): x = -30 + 12 * i; h = 22 + 8 * np.sin(i * 1.9 + seed); c.tube([(x, 0, -4 * (i % 2)), (x + r.uniform(-1, 1), h, -4 * (i % 2))], [3, 2.8], 'paper'); [c.tube([(x + 2.8 * np.cos(a), h * .3, 2.8 * np.sin(a) - 4 * (i % 2)), (x + 2.8 * np.cos(a), h * .8, 2.8 * np.sin(a) - 4 * (i % 2))], [.3], 'ink') for a in (.6, 1.4, 2.2)]
        c.tube([(-30, 18, 3), (-6, 11, 4), (30, 17, 3)], [.9], 'rope'); c.blob((6, 38, 0), (5, 3.4, 3.4), 'paper'); c.blob((10, 41.4, 0), 2.4, 'paper'); c.tube([(12, 41, 0), (15, 40.4, 0)], [.8, .4], 'lit'); c.dot((11, 42, 2), 1, 1, (40, 30, 40))
    return 84, 54, 14, 8, paint, None


def painted(seed):
    """A tall house with a balcony. A window is lit where somebody mixes the next tin."""
    def paint(c):
        m, rf = (('almost', 'deep'), ('pale', 'almost'), ('deep', 'pale'), ('almost', 'pale'))[seed % 4]; casa(c, 0, 0, 0, 24, 31, 15, m, rf, seed, 3, on=.8); c.hull((9, 24, 21), slab(11, .9, 5), 'timber'); [c.tube([(x, 24, 25.6), (x, 32, 25.6)], [.5], 'ink') for x in np.arange(-1, 20, 2.6)]; c.tube([(-1.6, 32, 25.6), (19.6, 32, 25.6)], [.8], 'timber')
        for i, x in enumerate((1, 7, 13, 18)): c.blob((x, 27, 23), (2.6, 3, 2.4), 'leaf'); c.blob((x + .6, 30 + i % 2, 24), 1.3, 'pale')
        c.tube([(-20, 45, 16), (-20, 45, 25)], [.7], 'ink'); c.hull((-20, 39.6, 25), slab(2.2, 3.4, 2.2), 'lit'); c.hull((-20, 43.4, 25), slab(2.8, .6, 2.8), 'ink'); (ladder(c, (20, 0, 32), (17, 48, 19)), bucket(c, 27, 0, 28, 1.1), bucket(c, 12, 0, 33, .8)) if seed % 2 else (c.hull((18, 5, 24), slab(7, 5, 5), 'timber'), [c.blob((12 + 4 * i, 11.6, 24), (2.4, 2, 2.4), 'pale') for i in range(4)])
    return 88, 100, 26, 8, paint, None


def shop(seed):
    """Forty tins on a rack, and one colour in all of them."""
    def paint(c):
        for x in (-26, 26): c.hull((x, 24, 0), slab(1.6, 24, 8), 'timber')
        for j in range(4):
            c.hull((0, 4 + 13 * j, 0), slab(27, .9, 8.6), 'timber')
            for i in range(7): x = -21 + 7 * i; c.hull((x, 9 + 13 * j, 2), drum(4, 3, 12), 'tin'); c.hull((x, 13.2 + 13 * j, 2), drum(.5, 3.2, 12), ('wet', 'almost', 'pale')[(i + j) % 3]); c.hull((x, 9 + 13 * j, 5), slab(1.7, 1.8, .4), 'paper'); (i * 3 + j) % 4 == 0 and c.tube([(x + 1.6, 13 + 13 * j, 5), (x + 1.6, 8 + 13 * j, 5.4)], [.7, .5], 'wet')
        for i in range(8): c.poly([(-29 + 7.3 * i, 58, -4), (-22 + 7.3 * i, 58, -4), (-22 + 7.3 * i, 51, 14), (-29 + 7.3 * i, 51, 14)], 'pale' if i % 2 else 'deep', normal=(0, .8, .6), new=i == 0)
        bucket(c, 34, 0, 8, 1.2); c.tube([(31, 8, 9), (42, 20, 9)], [1], 'timber')
    return 92, 66, 24, 9, paint, None


def trestle(seed):
    """A fence that is painted again every day, and the trestle beside it."""
    def paint(c):
        for i in range(9): x = -34 + 8 * i; c.hull((x, 13, 0), slab(2.9, 13, 1, .4), ('almost', 'pale')[i % 2]); c.hull((x, 27, 0), [((.7, .7, 0), 1.6), ((-.7, .7, 0), 1.6), ((0, -1, 0), 1), ((0, 0, 1), 1), ((0, 0, -1), 1)], 'almost' if i % 2 else 'pale'); drips(c, x - 2, x + 2, 22, 1.2, seed + i, 2, 8)
        c.hull((0, 8, 1.4), slab(37, 1.3, .7), 'deep'); [c.tube([(x + k * 5, 0, 13), (x, 17, 11)], [1.1], 'timber') for x in (-8, 20) for k in (-1, 1)]; c.hull((6, 18, 11), slab(20, .9, 4), 'timber'); bucket(c, 0, 19, 11, .9); bucket(c, 15, 19, 11, .7)
    return 90, 44, 20, 9, paint, None


def quaypost(seed):
    def paint(c):
        c.hull((0, 7, 0), drum(7, 5, 14, 6), 'deep'); c.hull((0, 15, 0), drum(2, 7, 14), 'deep'); [c.tube([(6 * np.cos(a), 5 + 1.6 * k, 6 * np.sin(a)) for a in np.linspace(0, 6.283, 19)], [1.1], 'rope') for k in range(3)]; c.tube([(5, 6, 4), (18, 2, 8), (34, 1, 6)], [1.1], 'rope'); c.hull((-18, 5, 3), slab(8, 5, 6), 'timber'); [c.blob((-24 + 4 * i, 11, 3 + (i % 2) * 2), (2.6, 1.8, 2.4), 'tin') for i in range(4)]
    return 70, 30, 20, 9, paint, None


low.PLACES |= {   # near and far air, darkest tone, tone in the shade, then what stands where
    'beach': ('d8ccc0', 'f4ecdc', '4c3c4c', 'c4b8b4', [(tower, 48, .92, 1), (hut, 676, .86, 1), (boat, 142, .62, 1), (hut, 604, .56, 2), (posts, 196, .40, 2), (hut, 560, .34, 4), (posts, 662, .44, 5), (boat, 506, .24, 2), (posts, 246, .24, 7)]),
    'town': ('9c8a9c', 'b8acb4', '5c4660', '8c788c', [(painted, 40, .90, 1), (painted, 676, .78, 2), (shop, 128, .64, 1), (trestle, 604, .66, 3), (painted, 186, .46, 4), (painted, 566, .44, 7), (trestle, 86, .50, 9), (painted, 236, .30, 6), (painted, 502, .28, 5)]),
    'skies': ('9c8a9c', 'b8acb4', '5c4660', '8c788c', [(painted, 30, .84, 5), (painted, 694, .84, 8), (quaypost, 130, .70, 1), (quaypost, 602, .74, 2), (trestle, 92, .46, 4), (quaypost, 222, .40, 3), (quaypost, 520, .38, 4), (shop, 650, .52, 2)]),
}
low.PLACES |= {'beach_deep': low.PLACES['beach'], 'town_wet': low.PLACES['town']}


@raster.fine(2)                                                                 # its pixels are those of the screen
def mid(place):
    """As in scene_low, but lit windows stay lit in the haze and in the shade."""
    near, away, dark, shade, all_ = low.PLACES[place]; rows = []
    for fn, x, k, seed in all_:
        _, _, img, ox, oy = low.thing(fn, (x, k, seed)); a = img.astype(float) if img.dtype != np.uint8 else img.astype(float) / 255; out = depth.misty(img, k, C(near), C(away), C(dark), C(shade), .80, .62)
        q = 255. if out.dtype == np.uint8 or out.max() > 2 else 1.; b = a / a.max(); warm = (b[..., 0] > .75) & (b[..., 1] > .5) & (b[..., 0] - b[..., 2] > .18) & (b[..., 3] > .5); o = out.astype(float); o[warm, :3] = o[warm, :3] * .15 + C('ffc874') * q * .85; rows.append((x, k, k, False, o.astype(out.dtype), ox, oy))
    low.write(place, rows, low.SCRIPT)


def floor_beach(g, deep=False):
    pick, u, v = g['pick'], g['u'], g['v']; img = pick(.55 + .3 * (g['fine'] - .5) + .16 * g['pool'], 'd4c4b0', 'e0d2be', 'ecdfca', 'f4ead8'); r = np.random.default_rng(6); q = 1 - .7 * g['pool']
    for i in range(7): c = 60 + 46 * i; m = (np.abs(v - c - 7 * np.sin(u / 26 + i)) < .8 * g['d'] ** .5) & (np.sin(u / 9 + 3 * i) > -.4); img[m] = img[m] * (1 - .45 * q[m])[:, None] + INK * (.45 * q[m])[:, None]          # ripples in the sand
    m = (g['fine'] > .72) & (g['pool'] < .5); img[m] = img[m] * .8 + INK * .2
    if deep:
        s = noise(g['h'] * 3, g['w'], 40, 4, 23)[::3]; img = img * .55 + C('fcf8ee') * .42
        for i in range(16): c = 40 + 20 * i; m = (np.abs(v - c - 8 * np.abs(np.sin(u / 20 + i * 1.3))) < 1.1 * g['d'] ** .5) & (np.sin(u / 23 + 2.2 * i) > -.5); img[m] = img[m] * (1 - .8 * q[m])[:, None] + INK * (.8 * q[m])[:, None]
        for x, y in ((-34, 146), (-20, 150), (46, 148)): w = np.hypot((u - x) / 9, (v - y) / 20); [img.__setitem__(np.abs(w - k) < .09, C('8c7e84')) for k in (1., 1.6)]                                                       # rings round whoever stands in it
    return img


def floor_town(g, wet=False):
    pick, u, v = g['pick'], g['u'], g['v']; t, a, b, *_ = g['tiles'](10, 12, .5); img = pick(.24 + .40 * t + .22 * (g['fine'] - .5) + .22 * g['pool'], '5c485e', '725c72', '8a788a', 'a0929c', 'b4a8ac'); img[np.minimum(a, b) < 1.] = C('4c3a50'); s = noise(g['h'] * 3, g['w'], 50, 4, 33)[::3]; m = s > .64; img[m] = img[m] * .72 + C('b2bfa8') * .24
    if wet:
        m = s > .50; z = pick(clamp((g['yy'] - g['yh']) / 80 + .3 * (g['fine'] - .5)), 'c4c4bc', 'a899a6', '806a82', '6a526c'); img[m] = z[m]; img[(s > .488) & (s <= .50)] = C('3c2c40'); k = m & (noise(g['h'] * 3, g['w'], 22, 3, 71)[::3] > .64); img[k] = C('d2dcc6')
    return img


def floor_skies(g):
    pick, u, v = g['pick'], g['u'], g['v']; t, a, b, *_ = g['tiles'](26, 13, .5); img = pick(.3 + .36 * t + .2 * (g['fine'] - .5) + .22 * g['pool'], '5c485e', '725c72', '8a788a', 'a0929c', 'b4a8ac'); img[np.minimum(a, b) < 1.] = C('4c3a50'); e = v < 58; img[e] = C('d0c8c6') * .92; img[(v >= 58) & (v < 64)] = C('40304a'); return img


low.FLOORS |= {'beach': floor_beach, 'beach_deep': lambda g: floor_beach(g, True), 'town': floor_town, 'town_wet': lambda g: floor_town(g, True), 'skies': floor_skies}


def front(s, r, a, b):
    for x, rx, ry in ((6, 100, 60), (714, 106, 66), (112, 56, 24), (606, 62, 28)): s.heap(x, 206, rx, ry, [(0, a), (.6, b), (1, 'b2bfa8')], int(x))


low.FRONTS |= dict.fromkeys(('beach', 'town', 'skies'), front)
low.NEAR |= {'beach': ('54424e', 'a89a98'), 'town': ('30203a', '6a526c'), 'skies': ('30203a', '6a526c')}
low.RAYS |= {'beach': ('fff8e0', 20, -10, 40, 12), 'town': ('ffe0b0', 90, -16, 46, 12), 'skies': ('e8f0d8', 90, -16, 46, 12)}
FAR = dict(beach=far_beach, town=far_town, skies=far_skies)

if __name__ == '__main__':
    for p in [a for a in sys.argv[1:] if a in FAR] or FAR:
        for t in [a for a in sys.argv[1:] if a not in FAR] or ['far', 'mid', 'ground', 'near', 'rays']: FAR[p]() if t == 'far' else mid(p) if t == 'mid' else getattr(low, t)(p)
        if 'far' in sys.argv[1:] + ['far'] and p == 'skies': far_skies(True)
        if p != 'skies' and not set(sys.argv[1:]) & {'far', 'mid', 'near', 'rays'}: low.ground(dict(beach='beach_deep', town='town_wet')[p])
