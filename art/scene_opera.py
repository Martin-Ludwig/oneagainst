"""Paints the layers of the Mute Opera, seen from the stage: tiers of boxes, rows of seats, and masks that wait.

The house is dark and the curtains are heavy. What light there is falls on the boards between the two
who fight, and in one box a few glasses glow.
"""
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

G0, GH = 216, 270               # where the ground begins and how high its picture is


def tier(img, xx, yy, y0, n, k, r, jars=-1):
    """A balcony that bends around the hall, with n boxes in it. Returns where the box with the jars is."""
    u = (xx - 360) / 360; bend = y0 + 26 * k * u ** 2; tall = 46 * k; v = (yy - bend) / tall                    # 0 at the top of the boxes, 1 at the rail
    ang = np.arcsin(np.clip(u, -1, 1) * .94); q = (ang / 1.225 + 1) / 2 * n; i = np.floor(q); f = q - i - .5
    m = (v > -.22) & (v < 1.62); wall = ramp(clamp(.55 - .3 * v + .2 * np.cos(f * 6.28)), [(0, '1c1238'), (.6, '3c2050'), (1, '6c3c60')]); img[m] = wall[m]
    arch = (np.abs(f) < .36) & (v > .04 + 1.9 * np.maximum(np.abs(f) - .12, 0) ** 2 * 6) & (v < 1); glow = clamp(1 - np.hypot(f * 2.2, (v - .9) * 1.3)); inner = ramp(clamp(.1 + .7 * glow), [(0, '100a24'), (.5, '30163c'), (1, '6c2c44')]); img[arch] = inner[arch]
    drape = arch & (np.abs(f) > .20 + .10 * np.sin(np.clip(v, 0, 1) * 3.1)); fold = .5 + .5 * np.sin(f * 90); img[drape] = ramp(clamp(.25 + .5 * fold - .2 * v), [(0, '30102c'), (.6, '6c1c40'), (1, 'a83c50')])[drape]
    for a, b, c0 in ((-.22, -.10, 'b07848'), (-.10, -.04, '5c3040'), (1.0, 1.10, 'd09858'), (1.52, 1.62, '94603c')): img[(v > a) & (v < b)] = (C(c0) * (.72 + .28 * np.cos(f * 6.28))[..., None])[(v > a) & (v < b)]
    rail = (v >= 1.10) & (v <= 1.52); img[rail] = ramp(clamp(.6 - .8 * (v - 1.1) + .12 * np.cos(f * 6.28)), [(0, '241440'), (.6, '542c5c'), (1, '885070')])[rail]
    orn = rail & (np.hypot(f * 60 * k, (v - 1.31) * tall) < 5.5 * k); img[orn] = C('c08c54')
    post = (np.abs(np.abs(f) - .5) < .045) & (v > -.04) & (v < 1); img[post] = (C('a87450') * clamp(1 - 6 * np.abs(np.abs(f) - .47))[..., None])[post]
    # nobody comes any more, but some have left their masks
    for b in range(n):
        s = np.sin((2 * (b + .5) / n - 1) * 1.225) / .94; x = 360 + 360 * s; y = y0 + 26 * k * s * s + tall * .80; e = max(np.sqrt(max(1 - s * s, 0)), .3)
        if b == jars:
            g = np.exp(-(((xx - x) / 34) ** 2 + ((yy - y + 4) / 26) ** 2)); img[:] = over(img, np.broadcast_to(C('60d8d0'), img.shape), g * .42)
            for j, (dx, h, c0) in enumerate(((-15, 13, '8cf0dc'), (-8, 17, 'ffe08c'), (0, 12, 'ff9cd4'), (7, 18, '8cf0dc'), (15, 13, 'ffe08c'))):
                body = (np.abs(xx - x - dx) < 3) & (yy < y + 9) & (yy > y + 9 - h); img[body] = C(c0); img[body & (yy > y + 9 - h * .45)] = C(c0) * .72; img[(np.abs(xx - x - dx) < 3.6) & (np.abs(yy - y - 8 + h) < 1.6)] = C('6c4470')
            continue
        if r.random() < .5:
            m = (np.hypot((xx - x) / (6 * k * e + 1), (yy - y) / (8 * k)) < 1); img[m] = C('b0a4c0'); img[m & (xx > x + 1)] = C('847898')
            for d in (-1, 1): img[(np.abs(xx - x - d * 2.4 * k * e) < 1.2) & (np.abs(yy - y + 1.4) < 1.1)] = C('201434')


def far():
    H = 300; yy, xx = np.mgrid[0:H, 0:W].astype(float); r = np.random.default_rng(24)
    img = ramp(yy / H, [(0, '140c30'), (.3, '281444'), (.6, '3c1c4c'), (1, '1c1038')])
    # the ceiling: a painted sky with a crack in it
    d = np.hypot((xx - 360) / 300, (yy + 40) / 96); img = over(img, ramp(clamp(d), [(0, '3c4c84'), (.5, '342c68'), (1, '241444')]), clamp((1 - d) * 12)); ring = np.abs(d - 1) < .035; img[ring] = C('8c5c4c')
    for _ in range(46):
        x, y = r.uniform(110, 610), r.uniform(0, 44); m = (np.abs(xx - x) < 1.1) & (np.abs(yy - y) < 1.1) & (d < .94); img[m] = C('c8a878')
    tier(img, xx, yy, 58, 13, 1.0, r); tier(img, xx, yy, 128, 11, 1.06, r, jars=9)
    # the big lamp, which nobody lights
    for y0, w in ((34, 40), (48, 30), (60, 18)):
        m = (np.hypot((xx - 360) / w, (yy - y0) / 5) < 1); img[m] = C('6c4858'); img[m & (yy < y0 - 1)] = C('a87c64')
        for j in range(-4, 5): x = 360 + w * j / 4.3; g = np.hypot(xx - x, (yy - y0 - 6) / 1.7) < 2.4; img[g] = C('7084ac'); img[g & (xx < x)] = C('b8d0e0')
    img[(np.abs(xx - 360) < 1.4) & (yy < 34)] = C('8c6458')
    # seats in rows, all of them turned to the stage
    for q in range(4):
        y0 = 196 + 9 * q; k = .62 + .16 * q; step = 27 * k; off = (q % 2) * step / 2; j = np.floor((xx - 360 + off) / step); f = (xx - 360 + off) / step - j - .5; top = y0 + 7 * (2 * np.abs(f)) ** 4; m = (yy > top) & (np.abs(f) < .45) & (yy < y0 + 26)
        t = np.random.default_rng(30 + q).random(200)[(j.astype(int) + 90) % 200]; img[(yy > y0 + 8) & (yy < y0 + 26)] = C('140a26'); img[m] = ramp(clamp(.72 - (yy - top) / 26 - .2 * np.abs(f)), [(0, '280e2c'), (.5, '581c3c'), (1, '98384c')])[m]; img[m & (yy < top + 1.8)] = C('a4704c')
        for b in range(-16, 17):
            if t.size and np.random.default_rng(q * 100 + b + 50).random() < .16:
                x = 360 - off + (b + .5) * step; h = np.hypot((xx - x) / (6 * k), (yy - y0 + 3) / (8 * k)) < 1; img[h] = C('b4a8c4'); img[h & (xx > x + 1)] = C('8c809c')
                for e in (-1, 1): img[(np.abs(xx - x - e * 2.4 * k) < 1.3) & (np.abs(yy - y0 + 4.4) < 1.2)] = C('201434')
    calm = np.maximum(np.exp(-(((xx - 225) / 92) ** 2 + ((yy - 170) / 84) ** 2)), np.exp(-(((xx - 485) / 108) ** 2 + ((yy - 156) / 92) ** 2))); img = over(img, np.broadcast_to(C('1c1036'), img.shape), calm * .60)
    img = over(img, np.broadcast_to(C('4c2c60'), img.shape), np.exp(-((yy - 220) / 18) ** 2) * .4); img *= (.80 + .24 * np.exp(-((xx - 360) / 150) ** 2))[..., None]
    img = blur(img, .9); img = np.concatenate([np.repeat(img[:1], 20, 0), img]); save('opera_far', clamp(img), np.ones(img.shape[:2]), scale=2, quant=5, colours=170)


MIST = C('241440'), C('54305c')
MATS = clock.METAL | {
    'gold': ([hexc(c) for c in ('3c2034', '74402c', 'b87c38', 'e8b858', 'fce8a0')], .6), 'plush': ([hexc(c) for c in ('300c28', '641838', 'a83048', 'd86058')], .1), 'card': ([hexc(c) for c in ('4c4068', '847498', 'bca8b4', 'f0e4d0')], .1),
    'sea': ([hexc(c) for c in ('14284c', '24507c', '4488a0', '90ccc8')], .1), 'tree': ([hexc(c) for c in ('142c3c', '24544c', '488860', '90bc70')], .1), 'mask': ([hexc(c) for c in ('5c5078', '9c90b0', 'd8ccd8', 'fffaf0')], .3),
    'wood': ([hexc(c) for c in ('24182c', '42303c', '6c4c4c', 'a07c68')], .1), 'moon': ([hexc(c) for c in ('8c6c50', 'd0a868', 'f4dc98', 'fffcd8')], .2), 'flame': ([hexc(c) for c in ('ffc060', 'ffeca0', 'ffffff')], 'glow'), 'black': ([hexc(c) for c in ('140c28', '20143c')], 0)}
CARDS = [(36, .84, 'tree'), (608, .84, 'sea'), (232, .28, 'sea'), (424, .28, 'tree')]          # what is left of the last play
LIGHTS = [(104, .74), (540, .74), (164, .40), (482, .40)]
POLES = [(150, .52, 0), (506, .52, 1), (292, .26, 1), (364, .26, 0)]


def misty(img, k): return depth.misty(img, k, *MIST, C('140c28'), C('a084b0'), .78, .60)


def card(a):
    """Scenery of painted cardboard: a tree that never grew, or two waves and a moon on a string."""
    x, k, kind = a; u = 40 * k; w, h = int(u * 3.0), int(u * 3.2); s = 1 if x < 320 else -1; c = Canvas(w, h, w / 2, 4, yaw=30 * s, pitch=6); P = lambda *v: np.array(v, float) * u; d = .06
    if kind == 'tree':
        c.hull(P(0, .5, 0), slab(.13 * u, .5 * u, d * u), 'wood')
        for y, r in ((1.0, .74), (1.5, .6), (1.95, .42)): c.blob(P(0, y, .02 * y), (r * u, .40 * u, d * u), 'tree')
        for y, z in ((1.05, .3), (1.55, -.22), (1.35, .06)): c.blob(P(z, y, .12), (.09 * u, .09 * u, .04 * u), 'plush')
    else:
        c.tube([P(.2, 3.2, -.2), P(.2, 2.6, -.2)], [.7], 'gold'); c.blob(P(.2, 2.2, -.2), (.42 * u, .42 * u, d * u), 'moon'); c.blob(P(.02, 2.3, -.12), (.07 * u, .09 * u, .03 * u), 'wood')
        for q, (y, z) in enumerate(((.62, -.1), (.30, .16))):
            for i in range(5): c.blob(P(-.96 + .48 * i + .2 * q, y, z), (.30 * u, .40 * u, d * u), 'sea', new=i == 0)
            c.hull(P(0, y * .5, z), slab(1.2 * u, y * .5 * u, d * u), 'sea', new=False)
    c.tube([P(-.5, .02, -.5), P(0, .9, 0)], [1.2 * k], 'wood'); c.cut(h - 3); return (x, k, k, False, misty(c.finish(MATS, front=1, ember=(120, 70, 100))[0], k), w / 2, h - 4)


def light(a):
    """A lamp at the edge of the stage, in a shell that keeps its light from the seats."""
    x, k = a; u = 17 * k; w, h = int(u * 3.2) + 6, int(u * 2.6) + 6; c = Canvas(w, h, w / 2, 4, yaw=200 if x < 320 else 160, pitch=10)
    for i in range(7): t = (i - 3) * .42; c.tube([(0, 1, 0), (-.25 * u, u * np.cos(t) * .8, u * np.sin(t) * .9), (0, 1.5 * u * np.cos(t), 1.2 * u * np.sin(t))], [.22 * u, .30 * u, .16 * u], 'gold')
    c.hull((0, 1.6 * k, 0), slab(.5 * u, 1.6 * k, .9 * u, k), 'wood'); c.blob((.5 * u, .5 * u, 0), .34 * u, 'flame'); c.cut(h - 3)
    return (x, k, k, False, misty(c.finish(MATS, front=1, ember=(200, 130, 80))[0], k), w / 2, h - 4)


def pole(a):
    """A mask on a stand: it laughs or it cries, and it has been doing so for years."""
    x, k, sad = a; u = 30 * k; w, h = int(u * 2.4), int(u * 3.0); c = Canvas(w, h, w / 2, 4, yaw=24 if x < 320 else -24, pitch=6); P = lambda *v: np.array(v, float) * u
    c.hull(P(0, .06, 0), slab(.4 * u, .06 * u, .4 * u, k), 'gold'); c.tube([P(0, .1, 0), P(0, 1.5, 0)], [1.6 * k], 'gold'); c.blob(P(0, 1.95, 0), (.52 * u, .64 * u, .16 * u), 'mask')
    for s in (-1, 1): c.tube([P(.34 * s, 2.08 - .06 * sad, .15), P(.2 * s, 2.12, .2), P(.1 * s, 2.02, .18)], [1.7 * k + .3], 'black'); c.tube([P(.46 * s, 1.9, 0), P(.62 * s, 1.5, 0), P(.52 * s, 1.1, 0)], [1.3 * k, 1.6 * k, .6], 'plush')
    y = 1.6 if sad else 1.76; e = -.12 if sad else .12; c.tube([P(-.24, y - e * .2 + (0 if sad else 0), .16), P(0, y - e, .2), P(.24, y - e * .2, .16)], [1.7 * k + .3], 'black'); c.cut(h - 3)
    return (x, k, k, False, misty(c.finish(MATS, front=1)[0], k), w / 2, h - 4)


@raster.fine(2)                                                                 # its pixels are those of the screen
def mid():
    with ProcessPoolExecutor() as ex:
        jobs = [ex.submit(f, a) for f, l in ((card, CARDS), (light, LIGHTS), (pole, POLES)) for a in l]; write('opera', [j.result() for j in jobs], 'scene_opera.py')


def ground():
    w, h = W // 2, GH // 2; yh = (212 - G0) / 2; yy, xx = np.mgrid[0:h, 0:w].astype(float); d = 40 / (yy - yh); u, v = (xx - w / 2) * d, d * 112; line = (290 - G0) / 2
    # long boards that run to the hall, worn where many have stood
    s = 11.; b = np.floor(u / s); fb = u / s - b; r = np.random.default_rng(25).random((400, 80)); joint = v / 46 + r[b.astype(int) % 400, 0] * 3; t = r[b.astype(int) % 400, np.floor(joint).astype(int) % 80]; fj = joint - np.floor(joint)
    fine, big = noise(h, w, 7, 3, 83), noise(h, w, 60, 3, 84); grain = noise(h, w * 3, 26, 3, 85)[:, ::3]; pool = np.exp(-(((xx - w / 2) / 84) ** 2 + ((yy - line + 6) / 25) ** 2))
    pal = np.array([C(c) for c in ('180e2c', '261638', '3a2142', '56304a', '7c4a58', 'a87468', 'd0a07c')]); v0 = clamp(.24 + .15 * t + .10 * (grain - .5) + .08 * (fine - .5) + .16 * (big - .5) + .44 * pool); img = pal[np.clip((v0 * 7).astype(int), 0, 6)]
    seam = ((np.minimum(fb, 1 - fb) * s / d < .55) | (np.minimum(fj, 1 - fj) * 46 / d < .5)) & (d < 9); img[seam] = img[seam] * .5 + C('100820') * .25
    nail = (np.abs(fj - .06) * 46 / d < .6) & (np.abs(np.abs(fb - .5) - .25) * s / d < .6) & (d < 3); img[nail] = C('8c6c6c')
    img = xbr.double(img); H = GH; Y, X = np.mgrid[0:H, 0:W].astype(float); Y += G0
    # where the stage ends: a gold rim, and behind it the dark of the house
    rim = (Y > 226) & (Y < 231); img[rim] = C('946044') * .9; img[(Y >= 231) & (Y < 233)] = C('24122c')
    shade = np.interp(Y, [226, 300, 326, 350, 480], [.92, 1, .66, .32, .12])[..., None]; img = clamp(img * (shade + (1 - shade) * C('1c1030') * .5) + (1 - shade) * C('100820') * .5)
    side = np.abs(X - 360) / 360; img *= (1 - .34 * clamp((side - .35) / .6))[..., None]
    img = over(img, np.broadcast_to(C('40244c'), img.shape), np.interp(Y, [226, 262], [.42, 0]))
    soft = np.interp(Y, [226, 278, 296], [.6, .5, 0])[..., None]; img = img * (1 - soft) + blur(img, 2.8) * soft
    focus = np.interp(Y, [226, 312, 330, 350, 480], [0, 0, .8, 2, 4]); lv = [img] + [blur(img, k) for k in (1.2, 2.6, 5, 9)]
    save('opera_ground', clamp(sum(l * clamp(1 - np.abs(focus - i))[..., None] for i, l in enumerate(lv))), clamp((Y - 226) / 3), quant=4, colours=200)


def near():
    """The curtain, on both sides and very close."""
    H = 200; s = Sheet(H)
    for x, f in ((-6, 1), (724, -1)):
        q = f * (s.xx - x) / 1.; edge = 62 + 20 * np.sin(s.yy / 60) + 8 * np.sin(s.xx / 5); fold = .5 + .5 * np.sin(s.xx / 5.4 + s.yy / 150); s.put(q < edge, ramp(clamp(.15 + .75 * fold - .25 * (s.yy < 40)), [(0, '10061c'), (.55, '3c1030'), (1, '78284c')]))
        s.put((q < edge + 2) & (np.abs(s.yy - 172 - 3 * np.sin(s.xx / 7)) < 5), ramp(clamp(fold), [(0, '5c3430'), (1, 'b88050')]))
    a = gf(s.al, 4.2); save('opera_near', clamp(blur(s.img * s.al[..., None], 4.2) / np.maximum(a, .02)[..., None]), clamp(a * 1.05), scale=4)


def rays():
    """One lamp from the left and one from the right, and they meet where nobody stands."""
    h, w = 90, 180; yy, xx = np.mgrid[0:h, 0:w].astype(float); img = np.zeros((h, w, 3)); al = np.zeros((h, w))
    for x0, lean, c in ((66, .42, 'ffe0a8'), (114, -.42, 'f0c0ff')):
        m = np.exp(-((xx - x0 - lean * yy * .7) / (4 + .13 * yy)) ** 2) * np.interp(yy, [0, 16, 60, 74], [.5, .9, .8, 0]); img += m[..., None] * C(c); al += m
    save('opera_rays', clamp(img / np.maximum(al, .02)[..., None]), clamp(gf(al, 1.1) * .32))


if __name__ == '__main__':
    for t in sys.argv[1:] or ['far', 'mid', 'ground', 'near', 'rays']: globals()[t]()
