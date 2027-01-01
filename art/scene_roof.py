"""Paints the layers of the roof of the clock tower at first light: the only morning in the game.

The sun comes up between the two who fight, so that it never outshines them or the ring: behind
each of them the town and the clouds stay dark.
"""
import sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import xbr
import raster
from scipy.ndimage import gaussian_filter as gf
import another, clock, depth
from depth import HORIZON, write
from raster import Canvas, hexc, rot, slab
from scene import C, W, blur, clamp, noise, over, ramp, save
from scene_cinder import Sheet
from scene_tower import wheel

G0, GH = 216, 270               # where the ground begins and how high its picture is
SUN = (338, 193)                # on the screen
EDGE = .50                      # the scale at which the roof ends


def far():
    """The sky and the town. A row here is ten pixels further down than on the screen, a column forty to the right."""
    H = 300; yy, xx = np.mgrid[0:H, 0:W].astype(float); sx, sy = SUN[0] + 40, SUN[1] + 10; d = np.hypot((xx - sx) * .8, (yy - sy) * 1.15)
    img = ramp(yy / H, [(0, '121a48'), (.22, '272c66'), (.42, '40326c'), (.58, '5c3a6a'), (.70, '7c4a68'), (1, '6c4468')])
    warm = np.exp(-(d / 98) ** 2); img = over(img, ramp(clamp(warm * 1.15), [(0, 'a05878'), (.4, 'e07c70'), (.72, 'ffb468'), (1, 'ffe8a8')]), clamp(warm * 1.5))
    r = np.random.default_rng(5)
    for _ in range(110):
        x, y = r.uniform(0, W), r.uniform(0, 120); k = max(0, 1 - y / 130) * clamp(np.hypot(x - sx, y - sy) / 160 - .5); img[(abs(xx - x) < 1.1) & (abs(yy - y) < 1.1)] += .7 * k
    mx, my = 118, 60; q = np.hypot(xx - mx, yy - my)                          # the old moon, still up
    img = over(img, np.broadcast_to(C('c4cce8'), img.shape), clamp((17 - q) / 1.5) * clamp((np.hypot(xx - mx - 8, yy - my + 4) - 15) / 1.5) * .8)
    cl = noise(H, W * 2, 120, 5, 23)[:, ::2]; up = np.roll(cl, -5, 0); k = clamp((cl - .50) * 6) * np.interp(yy, [10, 60, 140, 190], [.3, .8, .8, 0])       # clouds, lit from below
    img = over(img, ramp(clamp(.30 + (up - cl) * 8 + .6 * np.exp(-(d / 130) ** 2)), [(0, '2c2858'), (.45, '6c4478'), (.75, 'd87478'), (1, 'ffd8a0')]), k * .75)
    img = over(img, np.broadcast_to(C('fff4c8'), img.shape), clamp((21 - np.hypot(xx - sx, yy - sy)) / 1.5))
    # hills, and very small on them what is left of a ship
    ridge = 206 - 9 * (noise(1, W, 130, 3, 3)[0] - .5) * 3; glow = np.exp(-((xx - sx) / 90) ** 2)
    img = over(img, over(np.broadcast_to(C('4e3866'), img.shape), np.broadcast_to(C('c87468'), img.shape), glow), clamp((yy - ridge) / 1.5))
    hx, hy = 306, 204; img[(abs(xx - hx) < 8) & (abs(yy - hy) < 3)] = C('b8a0b0'); img[(xx > hx - 9) & (xx < hx - 4) & (yy > hy - 7) & (yy < hy)] = C('e07058')
    # the town. Its gables are high where somebody fights in front of them, and leave the middle to the sun
    r = np.random.default_rng(31)
    for row, (base, tall, col, sunny, lit, neon) in enumerate(((216, 34, '43305e', 'a85c68', .10, .03), (238, 40, '33264f', '6c3c58', .18, .08), (268, 46, '241c40', '40284a', .22, .10))):
        for i in range(38):
            x = i * 20 + r.integers(-6, 6); low = np.exp(-((x - sx) / 62) ** 2); w = r.integers(8, 15); top = base - r.integers(8, tall) * (1 - .8 * low); roof = r.integers(6, 15) * (1 - .4 * low)
            body = (abs(xx - x) < w) & (yy > top); gable = (abs(xx - x) < (yy - top + roof) * w / roof) & (yy > top - roof) & (yy <= top); m = body | gable
            near_sun = np.exp(-((x - sx) / 95) ** 2); tone = (C(col) * (1 - near_sun) + C(sunny) * near_sun) * (.9 + .2 * r.random())
            face = np.where((((xx - x) * np.sign(sx - x)) > w * .4)[..., None], tone * 1.22 + .02, tone); img[m] = clamp(face)[m]
            for wx in (-.45, .45):
                if r.random() < lit: img[(abs(xx - x - wx * w) < 1.7) & (abs(yy - top - 7) < 2.4)] = C('c88860')
            if r.random() < neon: img[(abs(xx - x) < w * .6) & (abs(yy - top - 13) < 1.5)] = C(r.choice(['a04480', '388c98']))
    haze = np.exp(-((yy - 216) / 15) ** 2) * np.exp(-((xx - sx) / 100) ** 2); img = over(img, np.broadcast_to(C('ffb078'), img.shape), haze * .5)
    img = blur(img, .8); img = np.concatenate([np.repeat(img[:1], 20, 0), img]); save('roof_far', clamp(img), np.ones(img.shape[:2]), scale=2, quant=5, colours=160)


MIST = C('2c2450'), C('5c4070')                          # near and far: the last of the night
SLATE = [hexc(c) for c in ('1c1634', '30284c', '4e4064', '7c6078', 'd8a088')]
MATS = clock.METAL | {'slate': (SLATE, .2), 'seat': ([hexc(c) for c in ('2c1a4c', '4c2e78', '7448a4', 'a478cc')], .2), 'gilt': ([hexc(c) for c in ('3a2230', '6c4438', 'a87448', 'e0b06c')], .4), 'hide': ([hexc(c) for c in ('24161c', '44282c', '6c4038', '98604c', 'c89070')], .2), 'strap': ([hexc(c) for c in ('2c1c18', '5c3c24', '94683c', 'd0a060')], .4),
        'patina': ([hexc(c) for c in ('10242e', '1e4448', '356860', '4c8878', '7cb49c')], .3)}


def misty(img, k): return depth.misty(img, k, *MIST, C('161230'), C('a094b8'), .72, .7)


def hung(c, x, k, ox, oy): return (x, k, k, False, misty(c.finish(MATS, front=1)[0], k), ox, oy)


def rail(x):
    """A piece of the balustrade."""
    c = Canvas(46, 24, 23, 3, yaw=0, pitch=8); k = EDGE
    for y, h, z in ((1.2, 1.4, 3), (14.5, 1.5, 3.2)): c.hull((0, y, 0), slab(20.5, h, z, .4), 'slate')
    for i in range(6): X = -17 + 6.8 * i; c.hull((X, 7.5, 0), clock.drum(5, 1.7, 8), 'slate'); c.blob((X, 6, 0), (2.6, 2.8, 2.6), 'slate')
    return hung(c, x, k, 23, 20)


def pinnacle(a):
    """A post of the balustrade with a pointed copper roof and a ball on top. Some carry a vane: an old clock hand."""
    x, k, tall, vane = a; q = k * 1.0; h = int(tall * q) + 56; c = Canvas(76, h, 38, 3, yaw=24 if x < 320 else -24, pitch=8); r = 14 * q
    c.hull((0, 3 * q, 0), slab(r * 1.3, 3 * q, r * 1.3, 1), 'slate'); c.hull((0, tall * q / 2, 0), slab(r, tall * q / 2, r, r * .3), 'slate'); c.hull((0, tall * q, 0), slab(r * 1.3, 2.4 * q, r * 1.3, 1), 'slate')
    top = tall * q + 2; n = 34 * q; c.hull((0, top, 0), [((0, -1, 0), 0)] + [((np.cos(t) * .92, .39, np.sin(t) * .92), n * .39) for t in np.arange(8) * np.pi / 4], 'patina')
    c.blob((0, top + n, 0), 3.2 * q, 'brass')
    if vane:
        y = top + n; c.tube([(0, y, 0), (0, y + 16, 0)], [.8], 'brass'); T = c.toward(1); R = np.linalg.inv(c.V) @ np.array([1., 0, 0])
        c.tube([R * -14 + (0, y + 13, 0), R * 12 + (0, y + 13, 0)], [.8], 'brass'); c.poly([R * -20 + (0, y + 13, 0), R * -12 + (0, y + 17, 0), R * -12 + (0, y + 9, 0)], 'brass')
    return hung(c, x, k, 38, h - 3)


def bell(a):
    """The house of the bell, with the hammer that strikes the hours."""
    x, k = a; w, h = 124, 136; c = Canvas(w, h, w / 2, 4, yaw=22, pitch=7); q = k
    for px in (-52, 52):
        for pz in (-40, 40): c.hull((px * q, 74 * q, pz * q), slab(6 * q, 74 * q, 6 * q, 1.4), 'slate'); c.hull((px * q, 6 * q, pz * q), slab(9 * q, 6 * q, 9 * q, 1), 'slate')
    c.hull((0, 150 * q, 0), slab(62 * q, 5 * q, 50 * q, 1), 'slate')
    c.hull((0, 155 * q, 0), [((0, -1, 0), 0)] + [((s * .56, .83, 0), 74 * q * .56) for s in (-1, 1)] + [((0, .83, s * .56), 62 * q * .56) for s in (-1, 1)], 'patina'); c.blob((0, 205 * q, 0), 4 * q, 'brass')
    prof = ((0, 10), (4, 17), (14, 21), (30, 24), (44, 30), (52, 38), (56, 40)); y0 = 132
    for (a0, r0), (a1, r1) in zip(prof, prof[1:]):
        for t in np.linspace(0, 1, max(2, int((a1 - a0) * q / 1.2)), endpoint=False): c.hull((0, (y0 - a0 - (a1 - a0) * t) * q, 0), clock.drum(.9, (r0 + (r1 - r0) * t) * q, 20), 'brass', new=a0 == 0 and t == 0)
    c.hull((0, 78 * q, 0), clock.drum(1.4, 41 * q, 20), 'copper'); c.tube([(0, 145 * q, 0), (0, y0 * q, 0)], [2.4 * q], 'black'); c.blob((0, 72 * q, 0), 6 * q, 'copper')
    return hung(c, x, k, w / 2, h - 4)


def chair(a):
    """One of many, all of them empty. They look at the case and not at the fight."""
    x, k = a; q = k * .86; c = Canvas(40, 50, 20, 3, yaw=30, pitch=12)
    for px in (-8, 8):
        for pz in (-8, 8): c.tube([(px * q, 0, pz * q), (px * q, 16 * q, pz * q)], [1.1], 'gilt')
    c.hull((0, 18 * q, 0), slab(9.5 * q, 2.4 * q, 9.5 * q, .5), 'seat')
    for z in (-8, 8): c.tube([(-8 * q, 18 * q, z * q), (-11 * q, 42 * q, z * q)], [1.1], 'gilt')
    c.hull((-10 * q, 36 * q, 0), slab(1.4 * q, 6 * q, 8.5 * q, .5), 'seat', R=rot('z', 7)); c.tube([(-11 * q, 43 * q, -8 * q), (-11 * q, 43 * q, 8 * q)], [1.2], 'gilt')
    return hung(c, x, k, 20, 47)


def case(a):
    """The suitcase of the auctioneer on a folding stand. It is his desk."""
    x, k = a; c = Canvas(56, 56, 28, 3, yaw=-14, pitch=12); q = k
    for z in (-5, 5):
        for s in (-1, 1): c.tube([(-13 * s * q, 0, z * q), (13 * s * q, 21 * q, z * q)], [1.2], 'gilt')
    c.hull((0, 33 * q, 0), slab(21 * q, 12.5 * q, 6 * q, 2), 'hide')
    for px in (-12, 12): c.hull((px * q, 33 * q, 0), slab(1.9 * q, 13 * q, 6.6 * q, .8), 'strap')
    for px in (-20, 20):
        for y in (22, 44): c.blob((px * q, y * q, 4.6 * q), 2.4 * q, 'brass')
    c.tube([(-5 * q, 45.5 * q, 0), (-4 * q, 50 * q, 0), (4 * q, 50 * q, 0), (5 * q, 45.5 * q, 0)], [1.3], 'strap')
    return hung(c, x, k, 28, 53)


def friend(a):
    x, k, size = a; img = another.small(another.stills()['tied'], size)[0]
    return x, k, k, False, misty(img, .94), another.W - another.OX, another.H - another.OY


RAILS = [x for x in range(-60, 720, 41) if not 520 < x < 575]                                # here a piece is missing: the way down
POSTS = [(258, .505, 46, 0), (506, .51, 60, 0), (588, .51, 60, 0), (636, .60, 104, 1), (150, .505, 60, 0)]

CHAIRS = [(x + 10 * i, k) for i, k in enumerate((.70, .58)) for x in (240, 268, 296)]


@raster.fine(2)                                                                 # its pixels are those of the screen
def mid():
    with ProcessPoolExecutor() as ex:
        jobs = [ex.submit(f, a) for f, l in ((rail, RAILS), (pinnacle, POSTS), (bell, [(46, .66)]), (chair, CHAIRS), (case, [(338, .78)]), (friend, [(612, .72, .74)])) for a in l]
        write('roof', [j.result() for j in jobs], 'scene_roof.py')


def ground():
    w, h = W // 2, GH // 2; yh = (212 - G0) / 2; yy, xx = np.mgrid[0:h, 0:w].astype(float); d = 40 / (yy - yh); u, v = (xx - w / 2) * d, d * 112; line = (290 - G0) / 2; vl = 40 / (line - yh) * 112
    row = np.floor(v / 30); off = 21 * (row % 2); col = np.floor((u + off) / 42); r = np.random.default_rng(8); tone = r.random((400, 80))[row.astype(int) % 400, col.astype(int) % 80]
    gu = np.minimum((u + off) % 42, 42 - (u + off) % 42) / d; gv = np.minimum(v % 30, 30 - v % 30) / (d * d) * 1.4; fine = noise(h, w, 6, 3, 43); big = noise(h, w, 46, 3, 44)
    warm = np.exp(-(((xx - 20 - SUN[0] / 2) / 46) ** 2 + ((yy - line + 4) / 30) ** 2))                # what the sun throws between the two
    t = clamp(.20 + .16 * tone + .16 * (fine - .5) + .22 * (big - .5) + .42 * warm)
    pal = np.array([C(c) for c in ('1c1634', '2c2448', '443658', '6c5068', 'b07c74', 'eeb488')]); img = pal[np.clip((t * 6).astype(int), 0, 5)]
    img[(gu < .6) | (gv < .7)] = C('181230')
    # a sundial is let into the roof. It has had nothing to do for a long time
    rad = np.hypot(u, v - vl); an = np.arctan2(u, v - vl); a12 = abs(np.angle(np.exp(1j * an * 12))) / 12 * rad
    ring = (abs(rad - 176) < 5) | (abs(rad - 128) < 2.4) | ((rad > 137) & (rad < 166) & (a12 < 3)); worn = noise(h, w, 9, 3, 47) > .26
    brass = np.array([C(c) for c in ('4a2c30', '7c4a34', 'b07840', 'e8b45c', 'fff0b0')]); shine = clamp(.30 + .5 * (fine - .5) + .5 * warm); m = ring & worn
    img[m] = brass[np.clip((shine[m] * 5).astype(int), 0, 4)]; img[ring & worn & ~np.roll(ring, 1, 0)] = C('241830')
    img = xbr.double(img); Y, X = np.mgrid[0:GH, 0:W].astype(float); Y += G0
    glow = np.exp(-(((X - 40 - SUN[0]) / 70) ** 2 + ((Y - 252) / 34) ** 2)); img = clamp(img + glow[..., None] * C('ff9450') * .26)
    shade = np.interp(Y, [226, 300, 326, 350, 480], [1, 1, .70, .34, .12])[..., None]; img = clamp(img * (shade + (1 - shade) * C('1c1430') * .5) + (1 - shade) * C('140e28') * .5)
    soft = np.interp(Y, [226, 278, 296], [.6, .5, 0])[..., None]; img = img * (1 - soft) + blur(img, 2.8) * soft      # calm behind the fighters
    focus = np.interp(Y, [226, 312, 330, 350, 480], [0, 0, .8, 2, 4]); lv = [img] + [blur(img, k) for k in (1.2, 2.6, 5, 9)]
    save('roof_ground', clamp(sum(l * clamp(1 - np.abs(focus - i))[..., None] for i, l in enumerate(lv))), (Y >= HORIZON + 78 * EDGE - 3) * 1., quant=4, colours=200)


def near():
    H = 200; s = Sheet(H); dark = [(0, '08060f'), (.6, '1c1430'), (1, '4c3454')]
    wheel(s, 30, 206, 66, 18, .2, dark, 5, -.05); s.post(712, 34, 70, 205, dark, flare=.5, bands=((80, 1.5), (150, 1.4)))
    a = gf(s.al, 4.2); img = clamp(blur(s.img * s.al[..., None], 4.2) / np.maximum(a, .02)[..., None]); save('roof_near', img, clamp(a * 1.05), scale=4)


def rays():
    h, w = 90, 180; yy, xx = np.mgrid[0:h, 0:w].astype(float); sx, sy = (SUN[0] + 40) / 4, (SUN[1] + 10) * 90 / 340; ang = np.degrees(np.arctan2(sy - yy, xx - sx)); v = np.zeros((h, w))
    for a0, wd, p in ((20, 4, .5), (42, 4, .9), (62, 3.4, .7), (80, 4, 1), (101, 3.6, .8), (122, 4.4, 1), (141, 4, .7), (163, 4, .5)): v += p * np.exp(-(((ang - a0 + 180) % 360 - 180) / wd) ** 2)
    v *= np.exp(-np.hypot(xx - sx, yy - sy) / 44) * clamp(np.hypot(xx - sx, yy - sy) / 10); save('roof_rays', np.broadcast_to(C('ffb888'), (h, w, 3)) * 1., clamp(gf(v, 1.2) * .5))


if __name__ == '__main__':
    for t in sys.argv[1:] or ['far', 'mid', 'ground', 'near', 'rays']: globals()[t]()
