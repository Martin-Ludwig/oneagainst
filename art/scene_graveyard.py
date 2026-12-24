"""Paints the layers of the Graveyard: a full moon over crooked stones and a chapel without a roof."""
import sys
import numpy as np
from scipy.ndimage import gaussian_filter as gf
from scipy.spatial import cKDTree
from scene import C, G0, GH, W, blur, clamp, noise, over, ramp, save
from scene_cinder import Sheet

MOON = (508, 66, 31)        # where it stands and how large it is, on the far layer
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


def arch(s, x, foot, w, h):
    """The mask of a pointed window or door."""
    d = abs(s.xx - x); t = foot - s.yy
    return (t > 0) & (d < w) & ((t < h - w * 1.5) | (np.hypot(d + w * .9, t - (h - w * 1.5)) < w * 1.9))


def far():
    H = 300; yy, xx = np.mgrid[0:H, 0:W].astype(float); mx, my, mr = MOON
    img = ramp(yy / H, [(0, '182050'), (.22, '2a3a78'), (.45, '4c62a4'), (.62, '7c94c8'), (.76, 'a8bcdc'), (1, 'a0b4d8')])
    r = np.random.default_rng(3)
    for _ in range(70):
        x, y = r.integers(0, W), int(r.integers(2, 120)); img[y:y + 2, x:x + 2] = np.maximum(img[y:y + 2, x:x + 2], C('d8e4fc') * (.45 + .5 * r.random()))
    d = np.hypot(xx - mx, yy - my)
    img = clamp(img + np.exp(-(d / 34) ** 1.2)[..., None] * C('b8d0f0') * .50 + np.exp(-(d / 130) ** 2)[..., None] * C('6c8cd0') * .30)
    # clouds with silver edges, torn towards the left
    n = noise(H, W * 2, 90, 5, 11)[:, ::2] * .6 + noise(H * 3, W, 60, 4, 12)[::3] * .4; cl = clamp((n - .50) * 7) * clamp(1.25 - abs(yy - 92) / 88)
    edge = clamp(np.exp(-(d / 110) ** 2) * 1.3 + .25) * clamp(1.2 - 1.1 * cl)
    img = over(img, ramp(clamp(edge), [(0, '3c4a88'), (.5, '7488c0'), (1, 'e8f0f4')]), cl * .72)
    moon = ramp(clamp(.86 - 1.3 * clamp(noise(H, W, 19, 3, 5) - .50) - .10 * (xx - mx + my - yy < -14)), [(0, '8c9cc0'), (.6, 'd4dcdc'), (1, 'fffdec')])
    img = over(img, moon, clamp(mr - d + .5) * (1 - .55 * cl * (yy > my + 4)))
    # hill behind hill in the fog, with stones and trees on them
    for i, (base, amp, c0, c1, sd, tint) in enumerate(((190, 26, '7088bc', 'a0b6dc', 21, '8098c8'), (208, 24, '5870a8', '98b0d8', 22, '6078b0'))):
        ridge = base - amp * (noise(1, W, 130, 3, sd)[0] - .5) * 3
        s = Sheet(H); cols = [(0, tint), (1, 'c0d4ec')]
        for k in range(26):
            x = r.integers(4, W - 4); headstone(s, x, ridge[x] + 3, r.uniform(3, 5.5), r.uniform(9, 17), r.normal(0, 7), int(r.integers(0, 4)), cols, .10)
        for x in ((90, 262, 640) if i else (30, 196, 330, 604, 700)): tree(s, x, ridge[x] + 3, 3.4 + i, 22 + 8 * i, r.normal(0, 8), cols, 60 + x, 5, 22, .08)
        img = over(img, s.img, s.al)
        img = over(img, ramp(clamp((yy - ridge) / 46), [(0, c0), (1, c1)]), clamp((yy - ridge) / 2))
        fog = np.exp(-((yy - base - 22) / 13) ** 2) * (.45 + .8 * (noise(H, W, 70, 3, sd + 5) - .3)); img = over(img, np.broadcast_to(C('b8cce8'), img.shape), clamp(fog) * .75)
    save('graveyard_far', clamp(blur(img, 2.2)), scale=3, quant=3)


def chapel(s):
    """Small, crooked and open to the sky; somebody still lights the candles."""
    H = s.h; xx, yy = s.xx, s.yy; light = np.zeros((H, W)); n = noise(H, W, 9, 3, 71)
    # rafters without a roof, seen against the sky; a few shingles are left
    for i, x in enumerate(range(322, 418, 13)):
        if i in (3,): limb(s, x, 190, x + 6, 172, 2.0, 1.8, STONE, .22); continue
        limb(s, x, 190, x + 15, 144, 2.1, 1.8, STONE, .22)
    limb(s, 336, 145, 372, 143.5, 2.3, 2.2, STONE, .3); limb(s, 384, 145, 424, 144, 2.2, 2.2, STONE, .3)
    m = (yy > 143) & (yy < 190) & (xx > 318 + (190 - yy) * .33) & (xx < 352 + (190 - yy) * .1 + 9 * (noise(H, W, 8, 2, 72) - .5))
    s.put(m, ramp(clamp(.20 + .22 * ((yy + 3 * (xx.astype(int) // 7 % 2)) % 9 < 2) + .3 * (n - .5)), STONE))
    m = (xx > 318) & (xx < 424) & (yy > 188 + 5 * (noise(H, W, 14, 2, 73) - .5) * (xx > 356)) & (yy < 262)
    block = (yy.astype(int) % 11 < 1) | ((xx.astype(int) + 9 * (yy.astype(int) // 11 % 2)) % 18 < 1)
    s.put(m, ramp(clamp(.40 + .10 * (xx - 370) / 50 + .34 * (n - .5) - .13 * block + .25 * (yy < 191)), STONE))
    # the tower
    m = (abs(xx - 437) < 17 + 2 * (yy > 214)) & (yy > 118) & (yy < 262)
    s.put(m, ramp(clamp(.40 + .30 * (xx - 437) / 17 + .34 * (n - .5) - .13 * block + .22 * (abs(yy - 122) < 2.5) + .2 * (abs(yy - 214) < 2) + .28 * (xx > 450)), STONE))
    m = (yy > 60) & (yy < 119) & (abs(xx - 437 - (yy - 119) * -.03) < 21 * (clamp((yy - 60) / 59)) ** 1.15)
    s.put(m, ramp(clamp(.24 + .42 * (xx - 437) / 20 + .10 * ((yy.astype(int) + 2 * (xx.astype(int) // 5 % 2)) % 8 < 2) + .2 * (n - .5)), STONE))
    limb(s, 439, 62, 439, 44, .9, .8, STONE, .3); limb(s, 431, 50, 447, 50, .8, .8, STONE, .4)            # weathercock
    for a, b, c, d, w in ((432, 45, 441, 44, 2.2), (440, 44, 445, 38, 1.6), (433, 45, 428, 39, 1.8)): limb(s, a, b, c, d, w, w * .7, STONE, .22)
    # windows, a door and a bell in the tower
    for x, f, w, h in ((348, 240, 7.5, 34), (374, 240, 7.5, 34), (400, 240, 7.5, 34), (437, 256, 8.5, 30), (437, 154, 8, 27)):
        frame = arch(s, x, f + 1, w + 2.6, h + 4); s.put(frame, ramp(clamp(.62 + .3 * (xx - x) / w), STONE))
        hole = arch(s, x, f, w, h); v = clamp((yy - f + h) / h); s.put(hole, ramp(v, [(0, '184c78'), (.5, '34a8b4'), (1, 'b8fff0')])); light = np.maximum(light, hole * (.35 + .65 * v))
        if h > 28 and f < 250: s.put(hole & ((abs(xx - x) < .9) | (abs(yy - f + h * .45) < .9)), C('283468')); 
    m = (abs(xx - 437) < 3 + 3.6 * clamp((yy - 134) / 12) ** 1.6) & (yy > 134) & (yy < 147); s.put(m, C('e0b060') * .75); light[m] = 0
    # what the stones say when they fall
    for x, y, q in ((330, 260, 6), (342, 261, 4), (412, 260, 5), (464, 260, 7), (474, 262, 4)): s.put((abs(xx - x) + abs(yy - y) * 1.2 < q), ramp(clamp(.4 + (xx - x) / q * .3), STONE))
    return light


def fence(s, x0, x1, foot, seed, tall=30):
    """Wrought iron with spikes; some bars are missing, some lean."""
    r = np.random.default_rng(seed); bow = lambda x: foot + 3 * np.sin(x / 37 + seed) - 2
    for x in np.arange(x0, x1, 9.):
        if r.random() < .12: continue
        l = r.normal(0, 1.2) + (6 if r.random() < .08 else 0); y = bow(x); h = tall + 3 * (int(x) // 9 % 2)
        limb(s, x, y, x + l, y - h, 1.15, 1.0, NIGHT, .32); limb(s, x + l, y - h, x + l, y - h - 5, 1.9, .3, NIGHT, .45)
    for k in (.30, .82):
        xs = np.arange(x0, x1, 24.)
        for a, b in zip(xs, xs[1:]): limb(s, a, bow(a) - tall * k, b, bow(b) - tall * k, 1.3, 1.3, NIGHT, .4)
    for x in np.arange(x0 + 4, x1, 92.):
        y = bow(x); limb(s, x, y + 2, x, y - tall - 5, 3.6, 3.4, NIGHT, .36); s.put(np.hypot(s.xx - x, s.yy - y + tall + 8) < 3.8, ramp(clamp(.45 + .3 * (s.xx - x) / 4), NIGHT))


def mid():
    H = 300; s = Sheet(H); yy, xx = s.yy, s.xx; r = np.random.default_rng(17)
    light = chapel(s); s.img = over(s.img, np.broadcast_to(C('6478b0'), s.img.shape), .26 * (light < .1) * s.al)      # it is a little way off
    for x, f, w, h, l, k in ((286, 258, 13, 38, -10, 0), (310, 260, 8, 22, 12, 1), (482, 258, 13, 40, 9, 0), (512, 260, 10, 24, -14, 2), (538, 258, 9, 44, 4, 3), (566, 260, 12, 30, 12, 0), (254, 259, 9, 44, -5, 3), (228, 260, 12, 30, 13, 0)):
        headstone(s, x, f, w, h, l, k, STONE, .36)
    fence(s, -6, 226, 258, 3); fence(s, 566, 730, 258, 5)
    for x, f, w, h, l, k in ((196, 262, 13, 36, -9, 0), (164, 262, 10, 25, 7, 2), (24, 262, 14, 44, 6, 1), (592, 262, 13, 38, 8, 0), (624, 262, 10, 46, -4, 3), (706, 262, 15, 42, -7, 2)): headstone(s, x, f, w, h, l, k, STONE, .28)
    # trees that frame it all; one twig reaches for the moon
    tree(s, 78, 262, 17, 74, -5, NIGHT, 4, 7, 17, .26); tree(s, 664, 262, 18, 78, 4, NIGHT, 23, 7, 17, .30); tree(s, 134, 262, 6, 52, 9, NIGHT, 9, 6, 22, .28)
    for x, y in ((226, 262), (328, 262), (470, 262), (574, 262), (120, 262)):            # dry grass at the foot of it
        for _ in range(26):
            a = x + r.normal(0, 16); limb(s, a, y, a + r.normal(-2, 5), y - r.uniform(6, 17), 1.0, .4, NIGHT, .42 + .3 * r.random())
    a = gf(s.al, 1.5); img = clamp(blur(s.img * s.al[..., None], 1.5) / np.maximum(a, .02)[..., None])
    halo = gf(light, 12) * 1.7 + gf(light, 4) * .5; img = clamp(img + halo[..., None] * SOUL * .55)
    # fog between the stones
    fog = clamp(np.exp(-((yy - 254) / 20) ** 2) * (.30 + 1.1 * (noise(H, W, 64, 4, 31) - .28))) * .85
    img = over(img, np.broadcast_to(C('a4bce0'), img.shape), clamp(fog + (a < .3) * fog)); a = np.maximum(a, fog * .8)
    # lights out of focus, on their way between the graves
    for x, y, q, k in ((116, 196, 5, .8), (212, 176, 4, .7), (268, 208, 5.5, .8), (30, 150, 4, .5), (488, 200, 5, .8), (560, 176, 4, .7), (612, 152, 5, .6), (694, 196, 5, .7), (180, 128, 3, .5), (306, 168, 3, .6)):
        d = np.hypot(xx - x, yy - y); disc = clamp(q - d + .5) * (.6 + .4 * clamp((d / q) ** 3)) * k; img = clamp(img + disc[..., None] * SOUL); a = np.maximum(a, disc)
        g = np.exp(-(d / (q * 2.6)) ** 2) * k * .4; img = over(img, np.broadcast_to(SOUL, img.shape), g * (1 - .6 * a)); a = np.maximum(a, g * .8)
    save('graveyard_mid', img, clamp(a) * clamp((262 - yy) / 12), scale=2, quant=8)


def ground():
    w, h = W // 2, GH // 2
    yh = (212 - G0) / 2; yy, xx = np.mgrid[0:h, 0:w].astype(float); d = 40 / (yy - yh); u, v = (xx - w / 2) * d, d; line = (290 - G0) / 2
    ui, vi = np.clip((u * 3.2 + 600).astype(int), 0, 1199), np.clip((v * 38).astype(int), 0, 399)
    base, fine = noise(400, 1200, 60, 4, 51)[vi, ui], noise(400, 1200, 14, 3, 52)[vi, ui]
    G = np.array([C(c) for c in ('121a40', '1c2c54', '2a4264', '3e5e74', '5e8088', '8ca8a4')])
    E = np.array([C(c) for c in ('201c40', '363260', '565482', '7e80a8', 'aab0cc', 'dce4e4')])
    moonlit = np.exp(-(((xx - 225) / 120) ** 2 + ((yy - line + 4) / 24) ** 2))
    t = clamp(.34 + .9 * (base - .5) + .35 * (fine - .5) + .22 * moonlit); img = G[np.clip((t * 6).astype(int), 0, 5)]
    r = np.random.default_rng(6); wob = 11 * (noise(1, w, 50, 3, 55)[0] - .5)
    lane = np.exp(-np.abs((yy - line - .5 - wob * .7) / 6.8) ** 3) * clamp(1.15 - ((xx - w / 2) / (w * .48)) ** 6) * clamp(.10 + 1.6 * noise(h, w, 18, 3, 58))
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
    m = (lane > .34 + .20 * r.random((h, w))); et = clamp(.36 + .30 * (tone - .5) + .45 * (fine - .5) + .26 * moonlit)
    soil = np.clip((et * 6 - 1.2 + (r.random((h, w)) < .06)).astype(int), 0, 5); img[m] = E[soil[m]]
    flag = m & there & (gap > 2.4); up = clamp((pts[cell][..., 1] - (yy - wob * .7)) / 3)
    img[flag] = E[np.clip((et * 6 + .5 + 1.0 * (up > .55)).astype(int), 0, 5)][flag]; img[m & there & (gap <= 2.4)] = E[0] * .9
    moss = flag & (noise(h, w, 7, 3, 61) > .60); img[moss] = G[np.clip((t * 6).astype(int) + 1, 0, 4)][moss]
    for _ in range(60):                                         # leaves from last autumn
        x, y = r.integers(4, w - 4), int(r.normal(line + 2, 11))
        if 2 < y < h - 2: img[y, x:x + 2] = C(r.choice(['7c5c80', '9c7088', '6c5880'])); img[y + 1, x] = C('2a2450')
    img = np.kron(img, np.ones((2, 2, 1))); H = GH; Y, X = np.mgrid[0:H, 0:W].astype(float); Y += G0
    shade = np.interp(Y, [226, 300, 326, 350, 480], [1.06, 1.06, .72, .34, .12])[..., None]
    img = clamp(img * (shade + (1 - shade) * C('141a40') * .5) + (1 - shade) * C('0c1028') * .5)
    fog = clamp(np.interp(Y, [226, 244, 268], [.72, .40, 0]) * (.6 + .9 * (noise(H, W, 60, 3, 62) - .2))); img = over(img, np.broadcast_to(C('9cb4dc'), img.shape), clamp(fog))
    lv = [img] + [blur(img, k) for k in (1.2, 2.6, 5, 9)]
    focus = np.interp(Y, [226, 246, 264, 276, 308, 322, 345, 380, 480], [2.2, 1.4, .5, 0, 0, .7, 2, 3.2, 4])
    save('graveyard_ground', clamp(sum(l * clamp(1 - np.abs(focus - i))[..., None] for i, l in enumerate(lv))), clamp((Y - 226) / 16), quant=4, colours=200)


def lava():
    """Light only, half as large, added to the ground: the glow of the candles and the fog it hangs in."""
    w, h = W // 4, GH // 4; yy, xx = np.mgrid[0:h, 0:w].astype(float); x, y = xx * 4, yy * 4 + G0; v = np.zeros((h, w))
    for a, b, k, q in ((126, 268, .8, 52), (270, 262, .7, 48), (372, 256, .7, 80), (478, 258, .8, 60), (560, 264, .7, 50), (642, 276, .8, 50), (52, 262, .7, 50), (40, 312, .45, 46), (674, 316, .45, 46)):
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
    beam = sum(p * np.exp(-((ang - a) / q) ** 2) for a, q, p in ((68, 5, .7), (92, 6, .8), (113, 5, 1), (129, 4, .8), (143, 5, .9), (156, 3, .6)))
    beam *= np.exp(-d / 62) * clamp((d - 7) / 10) * clamp((h - yy) / 34) * .62
    glow = np.exp(-(d / 13) ** 1.3) * .34 * clamp((d - 5.5) / 5)
    v = gf(beam, 1.2) + glow
    save('graveyard_rays', clamp((beam[..., None] * C('a8c8f8') + glow[..., None] * C('d0e0ff')) / np.maximum(beam + glow, 1e-3)[..., None]), clamp(v * .8))


if __name__ == '__main__':
    for t in sys.argv[1:] or ['far', 'mid', 'ground', 'lava', 'near', 'rays']: globals()[t]()
