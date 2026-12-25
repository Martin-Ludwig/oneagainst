"""Paints the roof of the clock tower at first light, in the same layers as every other area: far, mid, ground, near, rays.
They go to the folder given on the command line, not into the game."""
import os, sys
import numpy as np
from scipy.ndimage import gaussian_filter as gf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..'))
import scene
from scene import C, G0, GH, W, blur, clamp, noise, over, ramp, save
from scene_cinder import Sheet
from scene_tower import BRASS, wheel

SUN = (548, 196)            # it comes up behind the one who waits
SLATE = [(0, '141028'), (.35, '2c2244'), (.62, '544064'), (.85, 'a87478'), (1, 'ffd0a0')]
COPPER = [(0, '10202c'), (.4, '1e4448'), (.7, '4c8478'), (1, 'ffe0b0')]


def far():
    H = 300; yy, xx = np.mgrid[0:H, 0:W].astype(float); sx, sy = SUN
    img = ramp(yy / H, [(0, '1c2456'), (.2, '43407c'), (.38, '96588c'), (.52, 'e47c7c'), (.63, 'ffb070'), (.70, 'ffdc94'), (1, 'f0a884')])
    night = clamp(1 - np.hypot((xx - 30) / 420, (yy + 10) / 190)); img = over(img, np.broadcast_to(C('101a4c'), img.shape), night * .8)
    r = np.random.default_rng(5)
    for _ in range(90):
        x, y = abs(r.normal(0, 170)), r.uniform(0, 110); img[(abs(xx - x) < 1.1) & (abs(yy - y) < 1.1)] += .8 * max(0, 1 - x / 380 - y / 160)
    mx, my = 96, 62; d = np.hypot(xx - mx, yy - my)                         # the old moon, still up
    img = over(img, np.broadcast_to(C('dce4f4'), img.shape), clamp((19 - d) / 1.5) * clamp((np.hypot(xx - mx - 9, yy - my + 4) - 17) / 1.5) * .85)
    d = np.hypot(xx - sx, (yy - sy) * 1.15)
    img = clamp(img + (np.exp(-(d / 230) ** 2) * .30 + np.exp(-(d / 80) ** 2) * .40)[..., None] * C('ffc070'))
    # banks of cloud, lit from below
    cl = noise(H, W * 2, 120, 5, 23)[:, ::2]; cl2 = np.roll(cl, -5, 0); k = clamp((cl - .50) * 6) * np.interp(yy, [10, 70, 150, 196], [.3, .9, .8, 0])
    img = over(img, ramp(clamp(.45 + (cl2 - cl) * 9 + .35 * np.exp(-(d / 260) ** 2)), [(0, '58407c'), (.5, 'c8688c'), (1, 'ffd8a0')]), k * .8)
    img = over(img, np.broadcast_to(C('fff4c8'), img.shape), clamp((25 - d) / 1.5))
    # hills with the meadow, and very small in it, what is left of a ship
    for base, amp, c0, c1, sd in ((196, 13, 'b8708c', 'e8a088', 3), (205, 10, '785080', 'a86c80', 8)):
        ridge = base - amp * (noise(1, W, 130, 3, sd)[0] - .5) * 3; img = over(img, ramp(clamp((yy - ridge) / 30), [(0, c1), (1, c0)]), clamp((yy - ridge) / 1.5))
    hx, hy = 262, 199
    img[(abs(xx - hx) < 9) & (abs(yy - hy) < 3)] = C('f0d8c8'); img[(xx - hx > -10) & (xx - hx < -4) & (yy - hy > -8 - (xx - hx + 10) * -.9) & (yy < hy)] = C('f07858')
    # the town, its gables against the light; the signs of the alley go out
    r = np.random.default_rng(31)
    for row, (base, tall, col, lit, neon) in enumerate(((212, 26, '8c5880', .10, .06), (226, 27, '5c3c6c', .20, .14), (246, 30, '33264f', .22, .26))):
        for i in range(36):
            x = i * 21 + r.integers(-7, 7); w = r.integers(8, 15); top = base - r.integers(5, tall); roof = r.integers(6, 15)
            body = (abs(xx - x) < w) & (yy > top); gable = (abs(xx - x) < (yy - top + roof) * w / roof) & (yy > top - roof) & (yy <= top)
            tone = np.where((xx > x + w * .35)[..., None], C(col) * 1.0 + C('ff9a60') * .16, C(col)) * (.9 + .2 * r.random()); m = body | gable; img[m] = clamp(tone)[m]
            for wx in (-.45, .45):
                if r.random() < lit: img[(abs(xx - x - wx * w) < 1.7) & (abs(yy - top - 7) < 2.4)] = C('ffd080')
            if r.random() < neon: img[(abs(xx - x) < w * .6) & (abs(yy - top - 13) < 1.5)] = C(r.choice(['ff5cb8', '3cf0e4']))
    haze = np.exp(-((yy - 203) / 11) ** 2); img = over(img, np.broadcast_to(C('ffc090'), img.shape), haze * .42)
    save('roof_far', clamp(blur(img, 1.7)), scale=2, quant=4)


def mid():
    H = 300; s = Sheet(H); yy, xx = s.yy, s.xx; r = np.random.default_rng(3)
    # the little house of the bell on the left, with the hammer that strikes the hours
    for x in (38, 176): s.post(x, 9, 74, 264, SLATE, flare=.25, bands=((82, 1.4), (200, 1.35), (252, 1.5)))
    m = (yy > 26 + abs(xx - 107) * .52) & (yy < 82) & (abs(xx - 107) < 98); tile = (np.floor(yy / 7) % 2) * 6
    s.put(m, ramp(clamp(.34 + .36 * (xx - 107) / 98 - .16 * (yy % 7 < 1.4) - .10 * ((xx + tile) % 12 < 1.4) + .5 * np.exp(-((yy - 27 - abs(xx - 107) * .52) / 2.4) ** 2) * (xx > 107) + .1 * (noise(H, W, 20, 3, 2) - .5)), COPPER))
    s.block(10, 76, 204, 84, SLATE, .42); s.post(107, 3, 4, 32, BRASS); s.put(np.hypot(xx - 107, yy - 6) < 5, C('ffe0a0'))
    v = (yy - 98) / 62; half = 18 + 25 * clamp(v) ** 2.2 + 4 * clamp((v - .88) * 9); m = (v > 0) & (v < 1) & (abs(xx - 107) < half) | (np.hypot(xx - 107, (yy - 100) * 1.4) < 18) & (yy <= 100)
    s.post(107, 4, 82, 96, BRASS)
    s.put(m, ramp(clamp(.40 + .42 * (xx - 107) / 44 + .30 * np.exp(-((xx - 107 - half * .55) / 6) ** 2) - .22 * (abs(v - .80) < .025) - .2 * (abs(v - .2) < .025)), BRASS))
    s.post(107, 3, 160, 172, SLATE); s.put(np.hypot(xx - 107, yy - 174) < 7, C('d89c50'))
    # the balustrade, with gaps, and pinnacles that carry small clocks
    s.block(-5, 232, 730, 238, SLATE, .52); s.block(-5, 254, 730, 263, SLATE, .30)
    for x in range(6, 725, 17):
        if 404 < x < 474: continue                                          # here a piece is missing: the way down
        s.post(x, 4.2, 238, 255, SLATE, bands=((246, 1.5),))
    gap = (xx > 404) & (xx < 472) & (yy > 228) & (yy < 254); s.al[gap] = 0
    for x, top in ((252, 170), (398, 196), (478, 196), (650, 150)):
        s.post(x, 11, top + 22, 263, SLATE, bands=((top + 26, 1.4), (228, 1.25), (258, 1.5)))
        m = (abs(xx - x) < (yy - top + 14) * .32) & (yy > top - 14) & (yy < top + 24); s.put(m, ramp(clamp(.34 + .5 * (xx - x) / 12), COPPER)); s.put(np.hypot(xx - x, yy - top + 15) < 3.4, C('ffe0a0'))
    # a wind vane, a clock hand that somebody turned into one
    s.post(650, 2.4, 84, 140, BRASS); s.put((abs(yy - 98) < 1.8) & (xx > 612) & (xx < 688), ramp(clamp(.5 + .3 * (xx - 650) / 40), BRASS)); s.put((abs(yy - 98) < (xx - 604) * .55) & (xx > 604) & (xx < 618), C('e0a050')); s.put((abs(yy - 98) < 7) & (xx > 680) & (xx < 692), C('e0a050'))
    a = gf(s.al, 1.1); img = clamp(blur(s.img * s.al[..., None], 1.1) / np.maximum(a, .02)[..., None])
    sx, sy = SUN; d = np.hypot(xx - sx, yy - sy)
    lit = clamp(gf(s.al, 1.0) - np.roll(gf(s.al, 1.0), -4, 1)) * 1.0; img = clamp(img + lit[..., None] * C('ffb060') * (.4 + .9 * np.exp(-(d / 260) ** 2))[..., None])
    img = clamp(img + np.exp(-(d / 130) ** 2)[..., None] * C('ff9858') * .30)
    save('roof_mid', img, clamp(a) * clamp((264 - yy) / 5), scale=2, quant=6)


def ground():
    w, h = W // 2, GH // 2; yh = (212 - G0) / 2; yy, xx = np.mgrid[0:h, 0:w].astype(float)
    d = 40 / (yy - yh); u, v = (xx - w / 2) * d, d * 112; line = (290 - G0) / 2; vl = 40 / (line - yh) * 112
    row = np.floor(v / 30); off = 21 * (row % 2); col = np.floor((u + off) / 42); r = np.random.default_rng(8)
    tone = r.random((400, 80))[row.astype(int) % 400, col.astype(int) % 80]
    gu = np.minimum((u + off) % 42, 42 - (u + off) % 42) / d; gv = np.minimum(v % 30, 30 - v % 30) / (d * d) * 1.4; fine = noise(h, w, 6, 3, 43); big = noise(h, w, 46, 3, 44)
    warm = np.exp(-(((xx - w * .60) / 150) ** 2 + ((yy - line + 6) / 26) ** 2))
    t = clamp(.24 + .20 * tone + .24 * (fine - .5) + .3 * (big - .5) + .30 * warm)
    pal = np.array([C(c) for c in ('1c1634', '30264a', '4e3c60', '7c5870', 'b47c78', 'eeb488')]); img = pal[np.clip((t * 6).astype(int), 0, 5)]
    img[(gu < .6) | (gv < .7)] = C('161028')
    edge = (gu >= .6) & (gu < 1.6) & ((u + off) % 42 > 21); img[edge] = clamp(img[edge] * 1.25 + .03)      # the sides that face the sun
    # a sundial is let into the roof. It has had nothing to do for a long time
    rad = np.hypot(u, v - vl); an = np.arctan2(u, v - vl); a12 = abs(np.angle(np.exp(1j * an * 12))) / 12 * rad
    ring = (abs(rad - 122) < 4) | (abs(rad - 84) < 2.2) | ((rad > 91) & (rad < 113) & (a12 < 2.6)); worn = noise(h, w, 9, 3, 47) > .22
    brass = np.array([C(c) for c in ('5c3034', '94543c', 'd08c48', 'f8c868', 'fff0b0')]); shine = clamp(.36 + .5 * (fine - .5) + .5 * warm); m = ring & worn
    img[m] = brass[np.clip((shine[m] * 5).astype(int), 0, 4)]; img[ring & worn & ~np.roll(ring, 1, 0)] = C('2c1830')
    img = np.kron(img, np.ones((2, 2, 1))); Y, X = np.mgrid[0:GH, 0:W].astype(float); Y += G0
    # long shadows of the balustrade, away from the sun
    D = 40 / ((Y - 212) / 2); U = (X - W / 2) / 2 * D; V = D * 112; s = (U + V * .55) % 46; bar = gf(((s < 13) & (V > vl * 1.42)).astype(float), 1.4)
    img = clamp(img * (1 - .34 * bar)[..., None])
    glow = np.exp(-(((X - SUN[0] - 10) / 120) ** 2 + ((Y - 250) / 40) ** 2)); img = clamp(img + glow[..., None] * C('ff9450') * .34)
    shade = np.interp(Y, [226, 300, 326, 350, 480], [1, 1, .74, .36, .12])[..., None]; img = clamp(img * (shade + (1 - shade) * C('1c1430') * .5) + (1 - shade) * C('140e28') * .5)
    focus = np.interp(Y, [226, 246, 264, 276, 308, 322, 345, 380, 480], [1.6, 1, .4, 0, 0, .7, 2, 3.2, 4]); lv = [img] + [blur(img, k) for k in (1.2, 2.6, 5, 9)]
    save('roof_ground', clamp(sum(l * clamp(1 - np.abs(focus - i))[..., None] for i, l in enumerate(lv))), clamp((Y - 226) / 16), quant=4, colours=256)


def near():
    H = 200; s = Sheet(H); dark = [(0, '08060f'), (.6, '1c1430'), (1, '58385c')]
    for x, w in ((-2, 26), (716, 30)): s.post(x, w, 60, 205, dark, flare=.5, bands=((70, 1.5), (150, 1.4)))
    for x in (4, 716): m = (abs(s.xx - x) < (s.yy - 6) * .5) & (s.yy > 6) & (s.yy < 62); s.put(m, ramp(clamp(.3 + .4 * (s.xx - x) / 30), dark))
    wheel(s, 104, 214, 44, 15, .2, dark, 5, 0)
    a = gf(s.al, 4.2); img = clamp(blur(s.img * s.al[..., None], 4.2) / np.maximum(a, .02)[..., None]); save('roof_near', img, clamp(a * 1.05), scale=4)


def rays():
    h, w = 90, 180; yy, xx = np.mgrid[0:h, 0:w].astype(float); sx, sy = SUN[0] / 4, (SUN[1] - 0) / 4; ang = np.degrees(np.arctan2(yy - sy, sx - xx)); v = np.zeros((h, w))
    for a0, wd, p in ((-62, 5, .5), (-44, 4, .8), (-30, 5, .9), (-17, 3.4, .8), (-5, 4, 1), (9, 4, .7), (150, 6, .5), (190, 7, .6), (-120, 7, .4), (-95, 6, .5)): v += p * np.exp(-(((ang - a0 + 180) % 360 - 180) / wd) ** 2)
    v *= np.exp(-np.hypot(xx - sx, yy - sy) / 62); save('roof_rays', np.broadcast_to(C('ffc888'), (h, w, 3)) * 1., clamp(gf(v, 1.2) * .5))


if __name__ == '__main__':
    scene.OUT = sys.argv[1]; os.makedirs(scene.OUT, exist_ok=True)
    for t in sys.argv[2:] or ['far', 'mid', 'ground', 'near', 'rays']: globals()[t]()
