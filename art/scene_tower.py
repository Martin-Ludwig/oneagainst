"""Paints the layers of the Midnight Tower: the clock room high above a sleeping town, with
the moon behind the glass of the great dial."""
import sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import xbr
import raster
from scipy.ndimage import gaussian_filter as gf
import clock, depth
from depth import HORIZON, write
from raster import Canvas, hexc, rot, slab
from scene import C, W, blur, clamp, noise, over, ramp, save
from scene_cinder import Sheet

BRASS = [(0, '180f20'), (.35, '3c2434'), (.62, '7c4c38'), (.85, 'c88c48'), (1, 'ffe6a0')]
STEEL = [(0, '0c0e20'), (.4, '1e2444'), (.7, '3c4a78'), (1, 'a8c8f0')]
STONE = [(0, '0e0e20'), (.4, '1e2040'), (.72, '3a3e68'), (1, '8c9cd0')]
WOOD = [(0, '120c1c'), (.4, '2a1a2e'), (.72, '58363c'), (1, 'b87c58')]
G0, GH = 216, 270            # where the ground begins and how high its picture is
DIAL = (360, 122, 118)      # where the great dial is, and its radius


def wheel(s, x, y, r, teeth, turn, cols, spokes=5, light=0., rim=.20):
    """A toothed wheel that one can look through, lit from the upper right."""
    dx, dy = s.xx - x, s.yy - y; d = np.hypot(dx, dy); a = np.arctan2(dy, dx)
    tooth = np.clip((np.cos(teeth * a + turn) + .25) * 3, 0, 1) * r * (.55 * 2 * np.pi / teeth)
    m = (d < r + tooth) & (d > r * (1 - rim)) | (d < r * .24)
    m |= (np.abs(np.sin(spokes * a / 2 + turn)) * d * 2 / spokes < r * .055) & (d < r)
    m &= d > r * .09
    v = .34 + .26 * (dx - dy) / (r * 1.5) + .22 * np.exp(-((d - r * .97) / (r * .035 + .6)) ** 2) - .20 * np.exp(-((d - r * (1.01 - rim)) / (r * .04 + .6)) ** 2)
    s.put(m, ramp(clamp(v + light + .14 * (noise(s.h, W, 10, 3, int(x + r)) - .5)), cols))


def town(img, xx, yy):
    """The town at night, far below, as one sees it through the glass."""
    r = np.random.default_rng(21)
    for row, (base, tall, col, lit) in enumerate(((196, 46, '34508c', .20), (212, 38, '243870', .32), (228, 30, '182450', .42))):
        for i in range(34):
            x = i * 22 + r.integers(-7, 7); w = r.integers(8, 15); top = base - r.integers(6, tall); roof = r.integers(5, 13)
            body = (abs(xx - x) < w) & (yy > top); gable = (abs(xx - x) < (yy - top + roof) * w / roof) & (yy > top - roof) & (yy <= top)
            img[body | gable] = C(col) * (.86 + .26 * r.random())
            if r.random() < .25: img[(abs(xx - x) < 2.4) & (yy > top - roof - 16) & (yy <= top)] = C(col)
            for wx in (-.45, .45):
                for k in range(3):
                    if r.random() < lit: img[(abs(xx - x - wx * w) < 1.9) & (abs(yy - top - 7 - 10 * k) < 2.6)] = C('ffcc70')
    return img


def far():
    H = 300; yy, xx = np.mgrid[0:H, 0:W].astype(float); cx, cy, R = DIAL
    img = ramp(yy / H, [(0, '101a48'), (.25, '1e3878'), (.5, '3c68ac'), (.66, '7ca4cc'), (.76, 'b8c8d0'), (1, '7898c0')])
    r = np.random.default_rng(4)
    for _ in range(150):
        x, y = r.uniform(0, W), r.uniform(0, 170); img[(abs(xx - x) < 1.1) & (abs(yy - y) < 1.1)] = C('f0f8ff') * r.uniform(.6, 1)
    mx, my = 326, 78; d = np.hypot(xx - mx, yy - my)
    img = clamp(img + (np.exp(-(d / 95) ** 2) * .42 + np.exp(-(d / 46) ** 2) * .3)[..., None] * C('c8e4ff'))
    face = ramp(clamp(.72 + .5 * (noise(H, W, 20, 3, 8) - .5) + .1 * (xx - mx) / 34), [(0, 'c0cce0'), (.6, 'f4f4e4'), (1, 'fffdf0')])
    img = over(img, face, clamp((35 - d) / 1.5))
    cl = noise(H, W * 2, 90, 5, 13)[:, ::2]; k = clamp((cl - .50) * 5) * np.interp(yy, [30, 110, 190], [.25, .8, .2])
    img = over(img, ramp(clamp(.55 + .8 * (noise(H, W, 30, 3, 14) - .5)), [(0, '486cac'), (1, 'd4e4f4')]), k * .6)
    img = town(img, xx, yy) * .80       # the fighters are brighter than the window
    haze = np.exp(-((yy - 206) / 22) ** 2); img = over(img, np.broadcast_to(C('a8c8e8'), img.shape), haze * .30)
    # the wall around the dial: dark stone, a little light in its joints
    d = np.hypot(xx - cx, yy - cy); wall = d > R
    row = np.floor(yy / 15); joint = (yy % 15 < 1.6) | ((xx + 19 * (row % 2)) % 38 < 1.6)
    v = clamp(.26 + .22 * np.exp(-((d - R) / 60) ** 2) + .28 * (noise(H, W, 26, 3, 3) - .5) + .09 * np.sin(row * 2.7 + np.floor((xx + 19 * (row % 2)) / 38) * 4.1) - .2 * joint)
    img = np.where(wall[..., None], ramp(v, STONE), img)
    # numerals and ribs of the dial, against the light
    s = Sheet(H); a = np.arctan2(xx - cx, cy - yy)
    bars = (abs(d - R * .985) < 5.5) | (abs(d - R * .72) < 2.6)
    for i in range(12):
        t = i * np.pi / 6; u = (xx - cx) * np.sin(t) - (yy - cy) * np.cos(t); w = (xx - cx) * np.cos(t) + (yy - cy) * np.sin(t)
        for o in ((-3.6, 0, 3.6) if i % 3 == 0 else (-2, 2) if i % 3 == 1 else (0,)): bars |= (abs(w - o) < 1.5) & (u > R * .78) & (u < R * .93)
        bars |= (abs(w) < 1.1) & (u > R * .20) & (u < R * .72)
    bars |= d < R * .07
    s.put(bars & (yy < 236), ramp(clamp(.16 + .16 * (xx - cx) / R + .55 * np.exp(-((d - R * 1.02) / 2.2) ** 2)), BRASS))
    for t, L, w0 in ((-.10, .66, 5), (.012, .90, 3.6)):       # it is always just before midnight
        u = (xx - cx) * np.sin(t) - (yy - cy) * np.cos(t); w = (xx - cx) * np.cos(t) + (yy - cy) * np.sin(t)
        s.put((u > -R * .16) & (u < R * L) & (abs(w) < w0 * (1.25 - u / (R * L)) + .8), C('100c1e'))
    img = over(img, s.img, s.al)
    img = blur(img, .8); foot = np.exp(-((yy - 238) / 9) ** 2)[..., None]; img = img * (1 - .55 * foot)      # where the wall meets the floor
    img = np.concatenate([np.repeat(img[:1], 20, 0), img]); save('tower_far', clamp(img), np.ones(img.shape[:2]), scale=2, quant=5, colours=160)


MIST = C('2a3868'), C('48649c')                          # near and far: the cold air of the night, the fighters are warm
WOODEN = [hexc(c) for c in ('1c1428', '32223a', '523646', '7c5250', 'b08468')]
MATS = clock.METAL | {'stone': ([hexc(c) for c in ('1c1c34', '343858', '565c84', '8890b4', 'c8d4ec')], .2), 'wood': (WOODEN, .1), 'rope': ([hexc(c) for c in ('2a2034', '56404c', '907058')], .1)}
PILLARS = [(16, .84), (632, .82), (104, .56), (556, .54), (164, .39), (504, .38), (202, .29), (468, .285)]      # two rows that run towards the dial
WHEELS = [(64, 66, 62, .64, 'brass', 20, 4), (146, 26, 34, .47, 'steel', 14, 40), (38, 190, 40, .50, 'steel', 14, 9), (606, 62, 68, .62, 'brass', 22, 12), (524, 20, 34, .45, 'steel', 14, 30), (612, 188, 36, .48, 'copper', 13, 0)]
WEIGHTS = [(182, 96, 11, .44), (224, 62, 8, .33), (446, 58, 8, .32), (486, 104, 11, .43)]
CRATES = [(58, .70, 17, 15, 9), (594, .68, 19, 13, 9), (130, .47, 13, 10, 7), (540, .46, 12, 12, 7)]              # place, scale, half width, half height, clock on top

PEDESTAL = [(320, .44)]                                   # under the dial, between the two who fight


def misty(img, k):
    return depth.misty(img, k, *MIST, C('141830'), C('a8a8c8'), .84, .6)


def hung(img, x, y, cx, cy, k):
    """Something in the air at x, y on the screen, which cx, cy of its picture shows."""
    return (x, k, k, False, misty(img, k), cx, cy + (HORIZON + 78 * k - y) / 2)


def pillar(a):
    x, k = a; w, h = int(40 * k) + 12, int((HORIZON + 78 * k + 40) / 2); c = Canvas(w, h, w / 2, 3, yaw=26 if x < 320 else -26, pitch=4); r = 11 * k
    c.hull((0, h / 2, 0), slab(r, h, r, r * .3), 'wood'); c.hull((0, r * .7, 0), slab(r * 1.35, r * .8, r * 1.35, r * .3), 'black')
    for y in (.30, .62): c.hull((0, h * y, 0), slab(r * 1.12, r * .28, r * 1.12), 'brass')
    c.cut(h - 2); return hung(c.finish(MATS, front=1)[0], x, HORIZON + 78 * k, w / 2, h - 3, k)


def cogwheel(a):
    """A great wheel one can look through, turned a little to the middle of the room."""
    x, y, r, k, mat, teeth, turn = a; r = r / 2; n = int(r * 2.5) + 6; c = Canvas(n, n, n / 2, n / 2, yaw=0, pitch=0); T = rot('y', -90 + (22 if x < 320 else -22))
    ring = lambda q: [T @ np.array([0, q * np.cos(t), q * np.sin(t)]) for t in np.linspace(0, 2 * np.pi, 41)]
    c.tube(ring(r * .90), [r * .10], mat, step=.8)
    for i in range(teeth):
        D = T @ rot('x', turn + i * 360 / teeth); c.hull(D @ np.array([0, r * 1.04, 0]), slab(r * .09, r * .10, r * 1.6 / teeth, .3), mat, R=D, new=False)
    for i in range(6): c.tube([(0, 0, 0), T @ rot('x', turn + 60 * i) @ np.array([0, r * .86, 0])], [r * .085, r * .06], mat, new=i == 0)
    c.hull((0, 0, 0), clock.disc(r * .16, r * .24, 12), 'copper', R=T)
    return hung(c.finish(MATS, front=1)[0], x, y, n / 2, n / 2, k)


def weight(a):
    x, y, r, k = a; h = int((y + 40) / 2 + r * 2) + 4; w = int(r * 2) + 6; c = Canvas(w, h, w / 2, 2, yaw=20, pitch=8); q = r / 2
    c.tube([(0, q * 3, 0), (0, h, 0)], [.8], 'rope')
    c.hull((0, q * 1.6, 0), clock.drum(q * 1.5, q), 'brass')
    for f in (.4, 2.8): c.hull((0, q * f, 0), clock.drum(q * .22, q * 1.16), 'copper')
    return hung(c.finish(MATS, front=1)[0], x, y, w / 2, h - 2 - q * 1.6, k)


def crate(a):
    x, k, wide, tall, q = a; w, h = wide * 3 + 4, tall * 2 + q * 2 + 14; c = Canvas(w, h, w / 2, 4, yaw=24 if x < 320 else -24, pitch=12)
    c.hull((0, tall, 0), slab(wide, tall, wide * .7, 1), 'wood')
    for s in (-1, 1): c.hull((s * wide * .8, tall, wide * .72), slab(1.2, tall, .6), 'brass')
    f = np.array([0, tall * 2 + q * .9, 0]); T = rot('y', -90)
    c.hull(f, clock.disc(2.4, q * .9, 14), 'brass', R=T); c.hull(f + (0, 0, 1.6), clock.disc(1.4, q * .68, 14), 'lamp', R=T)
    for v in ((0, q * .5, 0), (q * .34, 0, 0)): c.tube([f + (0, 0, 3.6), f + (0, 0, 3.6) + np.array(v)], [.5], 'black')
    c.cut(h - 3); return (x, k, k, False, misty(c.finish(MATS, front=1, ember=(120, 70, 20))[0], k), w / 2, h - 4)


def pedestal(a):
    """Nobody stands on it: the plate still waits for a name."""
    x, k = a; w, h = 50, 46; c = Canvas(w, h, w / 2, 6, yaw=-14, pitch=12)
    for y, r, q in ((1.6, 15, 1.6), (4.4, 12.5, 1.4), (15, 9, 10), (26, 11.5, 1.6), (28.6, 10, 1.2)): c.hull((0, y, 0), slab(r, q, r * .8, .8), 'stone')
    c.hull((0, 15, 7.6), slab(5.6, 3.4, .6), 'brass'); c.hull((0, 15, 8.4), slab(4.2, 2.2, .4), 'black')
    c.cut(h - 5); return (x, k, k, False, misty(c.finish(MATS, front=1)[0], k), w / 2, h - 6)


@raster.fine(2)                                                                 # its pixels are those of the screen
def mid():
    with ProcessPoolExecutor() as ex:
        jobs = [ex.submit(f, a) for f, l in ((pillar, PILLARS), (cogwheel, WHEELS), (weight, WEIGHTS), (crate, CRATES), (pedestal, PEDESTAL)) for a in l]
        write('tower', [j.result() for j in jobs], 'scene_tower.py')


def ground():
    w, h = W // 2, GH // 2
    yh = (212 - G0) / 2; yy, xx = np.mgrid[0:h, 0:w].astype(float); d = 40 / (yy - yh); u, v = (xx - w / 2) * d, d * 112; line = (290 - G0) / 2
    # boards that run away from the viewer
    board = np.floor(u / 15); end = np.floor((v + 61 * (board % 3) + 23 * (board % 2)) / 92); r = np.random.default_rng(6)
    tone = r.random((400, 40))[(board.astype(int) + 200) % 400, end.astype(int) % 40]
    gap = np.minimum(u % 15, 15 - u % 15) / d; cross = ((v + 61 * (board % 3) + 23 * (board % 2)) % 92) / (d * d) * 1.4
    n = noise(500, 1600, 60, 3, 41); grain = n[np.clip((v * .5).astype(int), 0, 499), np.clip((u * 4 + 800).astype(int), 0, 1599)]
    fine = noise(h, w, 5, 3, 43)
    plank = np.array([C(c) for c in ('1a1428', '2c2036', '463044', '684450', '92625a', 'c49470')])
    pool = np.exp(-(((xx - w / 2) / 125) ** 2 + ((yy - line + 4) / 24) ** 2))
    t = clamp(.20 + .22 * tone + .5 * (grain - .5) + .22 * (fine - .5) + .26 * pool)
    img = plank[np.clip((t * 6).astype(int), 0, 5)]
    img[(gap < .62) | (cross < .8)] = C('100c1c')
    nail = (cross > 1.2) & (cross < 2.6) & (abs(u % 15 - 7.5) / d > 2) & (abs(u % 15 - 7.5) / d < 3.1); img[nail] = C('8890b8')
    # a ring of brass is let into the floor where they fight: the shadow side of a dial
    vl = 40 / (line - yh) * 112; ru, rv = u, (v - vl) * 1.0; rad = np.hypot(ru, rv); an = np.arctan2(ru, rv)
    brass = np.array([C(c) for c in ('4a2c30', '7c4a34', 'b87c40', 'e8b45c', 'fce49c')]); shine = clamp(.34 + .5 * (fine - .5) + .5 * pool)
    ring = (abs(rad - 176) < 5) | (abs(rad - 128) < 2.4) | ((rad > 137) & (rad < 166) & (abs(np.angle(np.exp(1j * an * 12))) / 12 * rad < np.where(np.round(an / (np.pi / 2)) * np.pi / 2 - an < .06, 3.4, 3.4)))
    worn = noise(h, w, 9, 3, 44) > .28; m = ring & worn; img[m] = brass[np.clip((shine[m] * 5).astype(int), 0, 4)]
    edge = ring & ~np.roll(ring, 1, 0); img[edge & worn] = C('241628')
    img = xbr.double(img); H = GH; Y, X = np.mgrid[0:H, 0:W].astype(float); Y += G0
    # the moon throws the ribs of the great dial on the boards
    D = 40 / ((Y - 212) / 2); U = (X - W / 2) / 2 * D; V = D * 112 - vl
    q = np.hypot(U * .74, (V + 34) * .55); a = np.arctan2(U * .74, V + 34)
    beam = clamp((97 - q) / 7) * (1 - .8 * (abs(q - 66) < 3)) * (1 - .75 * (abs(np.sin(6 * a)) * q / 6 < 2.6) * (q > 14)); beam = gf(beam, 1.5)
    img = clamp(img * (.80 + .62 * beam)[..., None] + beam[..., None] * C('345a98') * .34)
    shade = np.interp(Y, [226, 300, 326, 350, 480], [1, 1, .66, .32, .12])[..., None]
    img = clamp(img * (shade + (1 - shade) * C('141830') * .5) + (1 - shade) * C('0e1024') * .5)
    img = over(img, np.broadcast_to(C('6c94c8'), img.shape), np.interp(Y, [226, 270], [.50, 0]))
    soft = np.interp(Y, [226, 278, 296], [.6, .5, 0])[..., None]; img = img * (1 - soft) + blur(img, 2.8) * soft      # calm behind the fighters
    focus = np.interp(Y, [226, 312, 330, 350, 480], [0, 0, .8, 2, 4])
    lv = [img] + [blur(img, k) for k in (1.2, 2.6, 5, 9)]
    out = sum(l * clamp(1 - np.abs(focus - i))[..., None] for i, l in enumerate(lv))
    save('tower_ground', clamp(out), clamp((Y - 226) / 3), quant=4, colours=200)


def near():
    H = 200; s = Sheet(H); dark = [(0, '06060e'), (.6, '141428'), (1, '3c3450')]
    wheel(s, 18, 196, 82, 22, .2, dark, 5, -.05); wheel(s, 706, 204, 92, 24, .6, dark, 5, -.05); wheel(s, 128, 206, 34, 13, .1, dark, 5, 0); wheel(s, 598, 208, 30, 12, .4, dark, 5, 0)
    a = gf(s.al, 4.2); img = clamp(blur(s.img * s.al[..., None], 4.2) / np.maximum(a, .02)[..., None])
    for x, y, q, c in ((70, 128, 5, 'ffc868'), (110, 158, 4, '90c8ff'), (650, 118, 5, 'ffc868'), (620, 160, 4, '90c8ff')):
        d = np.hypot(s.xx - x, s.yy - y); k = clamp(1.3 - d / q); img = over(img, np.broadcast_to(C(c), img.shape), k); a = np.maximum(a, k * .7)
    save('tower_near', img, clamp(a * 1.05), scale=4)


def rays():
    """Moonlight that falls in through the dial."""
    h, w = 90, 180; yy, xx = np.mgrid[0:h, 0:w].astype(float); v = np.zeros((h, w))
    ang = np.degrees(np.arctan2(xx - 100, yy + 34))
    for a0, wd, p in ((-34, 3, .5), (-25, 3.4, .8), (-15, 2.6, .9), (-6, 3.6, 1), (4, 2.6, .9), (13, 3.4, .8), (24, 3, .55)): v += p * np.exp(-((ang - a0) / wd) ** 2)
    v *= np.interp(yy, [0, 14, 50, 88], [.25, .8, .6, 0])
    save('tower_rays', np.broadcast_to(C('a8d0ff'), (h, w, 3)) * 1., clamp(gf(v, 1.1) * .42))


if __name__ == '__main__':
    for t in sys.argv[1:] or ['far', 'mid', 'ground', 'near', 'rays']: globals()[t]()
