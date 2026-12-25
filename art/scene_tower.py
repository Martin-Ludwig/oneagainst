"""Paints the layers of the Midnight Tower: the clock room high above a sleeping town, with
the moon behind the glass of the great dial."""
import sys
import numpy as np
from scipy.ndimage import gaussian_filter as gf
from scene import C, G0, GH, W, blur, clamp, noise, over, ramp, save
from scene_cinder import Sheet

BRASS = [(0, '180f20'), (.35, '3c2434'), (.62, '7c4c38'), (.85, 'c88c48'), (1, 'ffe6a0')]
STEEL = [(0, '0c0e20'), (.4, '1e2444'), (.7, '3c4a78'), (1, 'a8c8f0')]
STONE = [(0, '0e0e20'), (.4, '1e2040'), (.72, '3a3e68'), (1, '8c9cd0')]
WOOD = [(0, '120c1c'), (.4, '2a1a2e'), (.72, '58363c'), (1, 'b87c58')]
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
    mx, my = 418, 74; d = np.hypot(xx - mx, yy - my)
    img = clamp(img + (np.exp(-(d / 95) ** 2) * .42 + np.exp(-(d / 46) ** 2) * .3)[..., None] * C('c8e4ff'))
    face = ramp(clamp(.72 + .5 * (noise(H, W, 20, 3, 8) - .5) + .1 * (xx - mx) / 34), [(0, 'c0cce0'), (.6, 'f4f4e4'), (1, 'fffdf0')])
    img = over(img, face, clamp((35 - d) / 1.5))
    cl = noise(H, W * 2, 90, 5, 13)[:, ::2]; k = clamp((cl - .50) * 5) * np.interp(yy, [30, 110, 190], [.25, .8, .2])
    img = over(img, ramp(clamp(.55 + .8 * (noise(H, W, 30, 3, 14) - .5)), [(0, '486cac'), (1, 'd4e4f4')]), k * .6)
    img = town(img, xx, yy)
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
    save('tower_far', clamp(blur(img, 2.3)), scale=2, quant=4)


def mid():
    H = 300; s = Sheet(H); yy, xx = s.yy, s.xx
    # posts, beams and the works on both sides
    wheel(s, 118, 84, 66, 26, .3, BRASS, 6, -.06); wheel(s, 36, 168, 50, 20, .8, STEEL, 5, .02); wheel(s, 196, 26, 34, 15, .2, STEEL, 5, 0)
    wheel(s, 640, 70, 74, 28, .1, BRASS, 6, -.04); wheel(s, 700, 176, 46, 18, .5, BRASS, 5, -.10); wheel(s, 540, 14, 40, 17, .9, STEEL, 5, .02)
    s.post(20, 15, -5, 264, WOOD, bands=((52, 1.16), (206, 1.2))); s.post(702, 17, -5, 264, WOOD, bands=((40, 1.16), (214, 1.2)))
    v = clamp(.30 + .22 * np.sin(yy * 1.1) ** 2 + .25 * (noise(H, W, 40, 3, 2) - .5))
    s.put((yy < 13 + 3 * np.sin(xx / 90)) & (yy > -1), ramp(clamp(v + .3 * (yy > 9)), WOOD))
    for x, sl in ((60, .9), (662, -.9)):                         # braces under the beam
        dd = (yy - 10) + (xx - x) * sl * (1 if x < 300 else 1); m = (abs(dd - 20 * np.sign(sl) * (1 if x < 300 else -1)) < 6) & (yy < 74) & (yy > 8); s.put(m, ramp(clamp(v), WOOD))
    # shafts with small wheels, seen from the side
    for x, y0, y1 in ((168, 150, 262), (584, 142, 262)):
        s.post(x, 4, y0, y1, STEEL)
        for y, w in ((y0 + 8, 17), (y0 + 22, 11), (y0 + 62, 20)):
            m = (abs(xx - x) < w) & (abs(yy - y) < 4.5); s.put(m, ramp(clamp(.40 + .4 * (xx - x) / w + .28 * (np.sin(xx * 1.5) > .2) - .15 * (yy > y + 2)), BRASS))
    # weights on their chains
    for x, y1, q in ((232, 128, 12), (258, 92, 10), (486, 112, 12), (508, 150, 10)):
        for i, y in enumerate(range(8, y1, 7)):
            m = abs(np.hypot((xx - x) / (1 if i % 2 else .45), (yy - y - 3.5) / 1.4) - 2.5) < 1.1; s.put(m, ramp(clamp(.5 + .3 * (xx - x) / 4), BRASS))
        s.post(x, q, y1, y1 + 3.6 * q, BRASS, bands=((y1 + 3, 1.12), (y1 + 3.4 * q, 1.12)))
    # crates, books and clocks nobody came back for
    s.block(-5, 214, 64, 262, WOOD, .22); s.block(66, 232, 112, 262, WOOD, .30); s.block(642, 220, 725, 262, WOOD, .20); s.block(604, 238, 642, 262, WOOD, .32)
    for x0, y0, x1 in ((-5, 214, 64), (66, 232, 112), (642, 220, 725), (604, 238, 642)): s.block(x0, y0, x1, y0 + 4, BRASS, .42)
    lamps = []
    for x, y, q in ((90, 220, 11), (30, 201, 12), (676, 206, 13), (622, 227, 10)):
        d = np.hypot(xx - x, yy - y); s.put(d < q + 2.5, ramp(clamp(.4 + .4 * (xx - x - yy + y) / (2 * q)), BRASS)); s.put(d < q, C('ffe2a0') * .92)
        s.put((abs(xx - x) < .9) & (yy > y - q * .75) & (yy < y + 1), C('241830')); s.put((abs(yy - y) < .9) & (xx > x - 1) & (xx < x + q * .55), C('241830')); lamps.append((x, y))
    a = gf(s.al, 1.7); img = clamp(blur(s.img * s.al[..., None], 1.7) / np.maximum(a, .02)[..., None])
    cx, cy, R = DIAL                                            # moonlight along the edges that face the dial
    edge = clamp(gf(s.al, 1.2) * 2 - gf(s.al, 5) * 1.6) * np.exp(-((np.hypot(xx - cx, yy - cy) - R) / 150) ** 2); img = clamp(img + edge[..., None] * C('5c90e0') * .42)
    for x, y in lamps: img = clamp(img + np.exp(-(((xx - x) ** 2 + (yy - y) ** 2) / 30 ** 2))[..., None] * C('ff9c40') * .38)
    r = np.random.default_rng(9)                                # sparks out of focus
    for i in range(26):
        x = r.normal(650, 55) if r.random() < .5 else r.normal(90, 60); y = r.uniform(20, 230); q = 2 + 3.5 * r.random()
        d = np.hypot(xx - x, yy - y); disc = clamp(q - d + .5) * (.55 + .45 * clamp((d / q) ** 3)) * (.15 + .4 * r.random()); img = clamp(img + disc[..., None] * C('ffd890' if i % 3 else '90c8ff')); a = np.maximum(a, disc * .7)
    save('tower_mid', img, clamp(a) * clamp((262 - yy) / 10), scale=2, quant=6)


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
    img = np.kron(img, np.ones((2, 2, 1))); H = GH; Y, X = np.mgrid[0:H, 0:W].astype(float); Y += G0
    # the moon throws the ribs of the great dial on the boards
    D = 40 / ((Y - 212) / 2); U = (X - W / 2) / 2 * D; V = D * 112 - vl
    q = np.hypot(U * .74, (V + 34) * .55); a = np.arctan2(U * .74, V + 34)
    beam = clamp((97 - q) / 7) * (1 - .8 * (abs(q - 66) < 3)) * (1 - .75 * (abs(np.sin(6 * a)) * q / 6 < 2.6) * (q > 14)); beam = gf(beam, 1.5)
    img = clamp(img * (.80 + .62 * beam)[..., None] + beam[..., None] * C('345a98') * .34)
    shade = np.interp(Y, [226, 300, 326, 350, 480], [1, 1, .66, .32, .12])[..., None]
    img = clamp(img * (shade + (1 - shade) * C('141830') * .5) + (1 - shade) * C('0e1024') * .5)
    img = over(img, np.broadcast_to(C('6c94c8'), img.shape), np.interp(Y, [226, 258], [.42, 0]))
    focus = np.interp(Y, [226, 246, 264, 276, 308, 322, 345, 380, 480], [2.2, 1.4, .5, 0, 0, .7, 2, 3.2, 4])
    lv = [img] + [blur(img, k) for k in (1.2, 2.6, 5, 9)]
    out = sum(l * clamp(1 - np.abs(focus - i))[..., None] for i, l in enumerate(lv))
    save('tower_ground', clamp(out), clamp((Y - 226) / 16), quant=4, colours=256)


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
