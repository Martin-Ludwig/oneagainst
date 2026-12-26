"""The stills around the last fight of the fourth act, painted by art/story.py.

The pictures of the ending get emptier one by one. Two of them have no words at all."""
import numpy as np
import hero
from clock import R, drum
from raster import Canvas, slab
from scene import noise, ramp
from stage import *
from story import baron, big, dark, place
from story_case import INK, MATS, RED, chair, done, galley, grid, hole, part, riva, sheet, stand, tau
from story_low import soften

CLOTH = ('5c1428', '94202c', 'c8303a', 'e04c44')
FOLK = lambda x, k: k > .8 or k < .3                                              # the trees stay, the queue has gone home


def brush(pose='rest', i=1): return tau(pose, i, hero.draw_brush)


def evening(show=lambda x, k: True): return place('ring', rays=.5, show=show)


def cloth(s, points, w=15, gap=None, seam=None):
    """A band of the red cloth. gap leaves out a piece between two shares, seam is where it is sewn with turquoise thread."""
    T = np.linspace(0, 1, 220)[:, None]; A, B, C_, D = (np.array(q, float) for q in points); p = A * (1 - T) ** 3 + 3 * B * T * (1 - T) ** 2 + 3 * C_ * T ** 2 * (1 - T) + D * T ** 3
    for i, (x, y) in enumerate(p):
        t = i / len(p); q = w * (1 + .22 * np.sin(t * 13)); fray = 0
        if gap: d = min(abs(t - gap[0]), abs(t - gap[1])); fray = (i * 7 % 5) * 2 if d < .03 else 0
        if gap and gap[0] < t < gap[1]: continue
        X, Y = int(x) // 2 * 2, int(y) // 2 * 2; a, b = int(Y - q + fray) // 2 * 2, int(Y + q - fray) // 2 * 2; n = len(CLOTH); fold = .5 + .5 * np.sin(t * 13 + 1)
        for k in range(a, b, 2): z = (k - a) / max(b - a, 1); s.a[k:k + 2, X:X + 4] = hx(CLOTH[int(np.clip((1 - z) * n * (.55 + .5 * fold), 0, n - 1))])
    if seam:
        for q in (seam,) if np.isscalar(seam) else seam:
            x, y = p[int(q * len(p))]
            for j in range(-w - 3, w + 4, 6): X, Y = int(x + 3 * np.sin(j)) // 2 * 2, int(y + j) // 2 * 2; s.a[Y:Y + 2, X - 6:X + 8] = hx('34b0a8'); s.a[Y + 2:Y + 4, X - 6:X + 8] = hx('1c7478')


def sewing():
    """In the middle of the night, by the light of the hearth."""
    s = galley(430); stand(s, part('hearth'), 566, 392, 2); s.glow(560, 330, 420, 320, 'ff9848', .40); big(s, riva('sit'), 330, 392, 4, True); big(s, brush(), 104, 392, 3); cloth(s, ((250, 318), (300, 388), (400, 330), (470, 392)), 14, seam=.46)
    for t in np.linspace(0, 1, 60): x, y = int(362 + 46 * t) // 2 * 2, int(346 - 74 * t + 26 * np.sin(t * 3.1)) // 2 * 2; s.a[y:y + 2, x:x + 2] = hx('7ce0d0')
    dark(s, 364, 404, .14); return s


def gloves():
    """She holds them out to him, and the morning is bright."""
    s = soften(place('square', rays=.8, show=lambda x, k: k < .3 or k > .8), 3); s.glow(330, 170, 480, 380, 'fff0cc', .26); big(s, brush(), 160, 392, 4); big(s, riva('rest'), 492, 392, 4, True)
    c = Canvas(100, 84, 50, 30, yaw=0, pitch=6)
    for z, dy in ((-5, 4), (5, 0)):
        c.tube([(18, dy, z), (4, dy + 2, z)], [8.4, 6.6], 'gray'); c.tube([(20, dy, z), (15, dy, z)], [9.6], 'brass'); c.blob((-6, dy + 3, z), (8, 7, 6), 'gray')
        for k in range(4): c.tube([(-10, dy + 8 - 4 * k, z + 1), (-20, dy + 7 - 4 * k, z + 1)], [2.2, 1.8], 'gray')
    im, ox, oy = done(c); s.sprite(im, ox, oy, 338, 262, 3); dark(s, 356, 398, .12); return s


def fists():
    """Fist against fist. Hers stays there a moment longer."""
    s = soften(place('square', rays=.8, show=lambda x, k: k < .2), 6); s.glow(320, 200, 420, 360, 'fff4d8', .34); mats = MATS | {'dusky': (R('341c20', '5c3428', '8c5438', 'b87c50', 'd8a474'), 0), 'sleeve': (R('142c5c', '24508c', '3c7cb8', '7cb0dc'), .1), 'steel': (R('343c54', '5c6c84', '94a8b8', 'd0dce0', 'ffffff'), .1)}
    c = Canvas(320, 150, 160, 74, yaw=0, pitch=0)
    c.tube([(-160, -26, 0), (-78, -7, 0)], [30, 22], 'sleeve'); c.tube([(-86, -9, 0), (-72, -6, 0)], [25], 'cream'); c.tube([(-72, -6, 0), (-46, -1, 0)], [15, 16], 'dusky'); c.blob((-29, 1, 0), (23, 22, 17), 'dusky')
    for k in range(4): c.blob((-12, 15 - 9.6 * k, 8), (10, 5.4, 9), 'dusky', new=False)
    c.tube([(-34, 16, 12), (-20, 10, 18)], [6, 5], 'dusky')
    c.tube([(160, -24, 0), (84, -7, 0)], [29, 21], 'steel'); c.tube([(92, -9, 0), (80, -6, 0)], [24], 'brass'); c.tube([(80, -6, 0), (50, -1, 0)], [14, 15], 'steel'); c.blob((33, 1, 0), (22, 22, 17), 'steel')
    for k in range(4): c.hull((14, 15 - 9.6 * k, 8), slab(9, 4.4, 8, 2), 'steel')
    c.tube([(38, 16, 12), (24, 10, 18)], [5.6, 4.8], 'brass'); im = c.finish(mats, front=1)[0]; s.sprite(im, c.ox, c.h - c.oy, 320, 214, 2)
    for a in np.linspace(.35, 2.8, 9):                                                # where they meet
        for q in range(54, 78, 2): x, y = int(320 + q * np.cos(a)) // 2 * 2, int(204 - q * np.sin(a)) // 2 * 2; s.a[y:y + 2, x:x + 2] = hx('fff4c0')
    dark(s, 356, 398, .12); return s


def gong400():
    """The same evening as on the first day. Only the chair on the other side is empty."""
    s = evening(); chair(s, 470, 318, 2); s.sprite(*brush(), 176, 316, 2, shadow=.3); s.sprite(*riva(), 104, 312, 2, shadow=.3); dark(s, 344, 392, .12); return s


def won400():
    """He sits in the grass and puts his hat right."""
    s = evening(); s.sprite(*figure('inspector', 'down', 1), 440, 330, 2, shadow=.3); s.sprite(*brush('raise', 3), 190, 320, 2, shadow=.3); s.sprite(*riva(), 108, 314, 2, shadow=.3); r = np.random.default_rng(4)
    for _ in range(90): x, y = int(r.uniform(0, 636)) // 4 * 4, int(r.uniform(0, 300)) // 4 * 4; s.a[y:y + 4, x:x + int(r.integers(1, 3)) * 4] = hx(('ffe090', 'f0f4f0', 'e8646c', '8cb4d8')[int(r.integers(4))])
    dark(s, 350, 392, .12); return s


def form(s, x0, y0, x1, y1):
    sheet(s, x0, y0, x1, y1); mid = (x0 + x1) // 2; s.text('Case 400', mid, y0 + 18, INK, 3, None, True); s.a[y0 + 50:y0 + 52, x0 + 16:x1 - 16] = hx(INK)
    for j in range(5): s.a[y0 + 66 + 14 * j:y0 + 68 + 14 * j, x0 + 20:x1 - (24, 40, 20, 60, 34)[j]] = hx('8c7c88')


def sign():
    s = soften(evening(), 4); big(s, figure('inspector', 'idle', 0), 540, 392, 3); x0, y0, x1, y1 = 150, 22, 420, 326; form(s, x0, y0, x1, y1)
    for j in range(3): y = y0 + 176 + 32 * j; s.text('X', x0 + 22, y - 6, RED, 3, None); s.a[y + 14:y + 16, x0 + 46:x1 - 22] = hx(INK)
    for x in range(x0 + 22, x1 - 50, 6): s.a[y1 - 16:y1 - 14, x:x + (2 if x % 5 else 4)] = hx('a08c90')                                         # the last line
    dark(s, 372, 404, .12); return s


def fee():
    """Now he reads it as well."""
    s = soften(evening(lambda x, k: k > .8), 4); s.a *= .82; big(s, figure('inspector', 'idle', 1), 350, 392, 3); c = Canvas(60, 76, 30, 38, yaw=14, pitch=0); c.hull((0, 0, 0), slab(21, 29, .8, .6), 'paper')
    for j in range(7): c.hull((-3 + (j % 2), 21 - 6 * j, 1), slab(14 - (j % 3) * 2, .8, .4, .1), 'gray')
    im, ox, oy = done(c); s.sprite(im, ox, oy, 262, 268, 2); dark(s, 356, 398, .12); return s


def torn():
    """It gives way at the seam that she sewed last night."""
    s = soften(evening(FOLK), 4); s.a *= np.array([.86, .82, .94], np.float32); big(s, brush(), 112, 392, 4); keep = s.a.copy(); big(s, riva('away'), 536, 392, 4, True); s.a = keep * .28 + s.a * .72; cloth(s, ((158, 218), (250, 268), (380, 190), (496, 232)), 14, gap=(.47, .56), seam=(.455, .575))
    for t in np.linspace(0, 1, 70): x, y = int(312 + 40 * t) // 2 * 2, int(232 + 18 * np.sin(t * 9) + 20 * t) // 2 * 2; s.a[y:y + 2, x:x + 2] = hx('7ce0d0')
    dark(s, 356, 398, .12); return s


def gap():
    """Straight as a line and very clean."""
    s = evening(FOLK); s.a *= np.array([.74, .72, .90], np.float32); hole(s, 330, 282, 330, 74, 104, 5); s.a = np.clip(s.a, 0, 1).astype(np.float32); dark(s, 356, 404, .14); return s


def served():
    """Two bowls, both full and both still warm."""
    s = galley(320); c = Canvas(150, 80, 75, 6, yaw=0, pitch=10); c.hull((0, 30, 0), slab(62, 2.4, 17), 'wood')
    for x in (-52, 52): c.hull((x, 14, 0), slab(2.6, 14, 12), 'bark')
    for x in (-28, 28): c.hull((x, 36, 4), drum(4, 7, 18, 11), 'white'); c.hull((x, 40.6, 4), drum(.6, 9.8, 18), 'wood')
    stand(s, done(c), 320, 396, 3)
    for x0 in (236, 404):
        for k in (-10, 8):
            for t in np.linspace(0, 1, 80): x, y = int(x0 + k + 7 * np.sin(t * 7 + k)) // 2 * 2, int(256 - 74 * t) // 2 * 2; s.a[y:y + 4, x:x + 2] = s.a[y:y + 4, x:x + 2] * (.45 + .5 * t) + hx('fff0e0') * (.5 - .5 * t)
    s.glow(320, 250, 420, 300, 'ffc880', .16); dark(s, 372, 404, .14); return s


def notice4():
    """The hatch of the ship, from outside, at night."""
    s = Stage(); yy, xx = grid(); s.a[:] = hx('3c4464') * 1.; n = noise(480, 640, 80, 3, 8)[..., None]; s.a *= .86 + .28 * n
    for x in range(40, 640, 140): s.a[:, x:x + 4] *= .6; s.a[:, x + 4:x + 6] *= 1.2
    d = np.maximum(np.abs(xx - 320) - 150, 0) + np.maximum(np.abs(yy - 250) - 230, 0); s.a[d < 26] = hx('7c5830'); s.a[d < 16] = hx('4c5474')
    for x in (150, 482):
        for y in (60, 200, 340): s.a[y:y + 8, x:x + 8] = hx('a8a0b8')
    x0, y0, x1, y1 = 178, 52, 462, 340; sheet(s, x0, y0, x1, y1); mid = 320; s.text('Case 400', mid, y0 + 26, INK, 4, None, True)
    for y in (y0 + 12, y0 + 72): s.a[y:y + 2, x0 + 16:x1 - 16] = hx('58486c')
    for j, t in enumerate(('Closed', 'and paid', 'in full.')): s.text(t, mid, y0 + 96 + 34 * j, INK, 3, None, True)
    s.a[y0 + 206:y0 + 208, x0 + 16:x1 - 16] = hx('a898a0'); d = np.hypot(xx - 410, yy - 296); s.a[(np.abs(d - 32) < 2.4) | (np.abs(d - 25) < 1.4)] = hx(RED); s.text('400', 410, 290, RED, 2, None, True); s.a = s.a.astype(np.float32); s.glow(320, 190, 420, 380, 'ffd8a0', .12); s.a[340:] *= np.interp(np.arange(140), [20, 70], [1, .16])[:, None, None]; s.a = s.a.astype(np.float32); return s


def button():
    """For once he has nothing to sell."""
    s = soften(place('ring', sky=(.42, .40, .66), land=(.42, .42, .62), rays=0, show=FOLK), 3); s.glow(360, 210, 420, 360, 'ffd8a0', .16); big(s, brush(), 132, 392, 4); big(s, baron('reach'), 500, 392, 4, tint=np.array([.94, .90, .96])); chair(s, 336, 402, 3); yy, xx = grid(); d = np.hypot(xx - 296, yy - 228)
    for q, tone in ((18, '2c1810'), (16, 'a86c38'), (13, 'd89c5c'), (11, 'b87840')): s.a[d < q] = hx(tone)
    for x in (290, 300): s.a[226:230, x:x + 4] = hx('2c1810')
    dark(s, 356, 398, .12); return s


def berth(top):
    """One of the two lies awake, and a light burns where nobody does. The upper bunk is the one at the window."""
    s = galley(320); s.a *= np.array([.34, .34, .54], np.float32); yy, xx = grid(); x0, y0 = 104, 150; d = np.hypot(xx - x0, yy - y0); s.a[d < 78] = hx('4c4468'); s.a[d < 70] = hx('8c86a8'); m = d < 62; s.a[m] = ramp((yy - y0 + 60) / 120, [(0, '141c48'), (1, '3c3c78')])[m]; r = np.random.default_rng(6)
    for _ in range(28):
        a, q = r.uniform(0, 6.28), 58 * np.sqrt(r.random()); x, y = int(x0 + q * np.cos(a)) // 2 * 2, int(y0 + q * np.sin(a)) // 2 * 2; s.a[y:y + 2, x:x + 2] = hx('e8f0ff')
    stand(s, part('bunks'), 390, 392, 4); room = s.a.copy(); s.a *= np.array([.40, .40, .62], np.float32); y = 166 if top else 304                      # the light reaches one bunk
    lit = np.exp(-((xx - 390) / 170.) ** 4 - ((yy - y) / 58.) ** 4)[..., None]; s.a = (s.a * (1 - lit) + room * lit).astype(np.float32); s.glow(390, y, 330, 170, 'ffb050', .42)
    c = Canvas(110, 40, 55, 6, yaw=0, pitch=10); c.blob((10, 9, 0), (36, 8, 12), 'red'); c.blob((-36, 13, 2), (11, 10, 10), 'black'); c.blob((-29, 9, 9), (6, 6, 5), 'bark')      # somebody under a blanket
    im, ox, oy = done(c); s.sprite(im, ox, oy, 400, 318 if top else 180, 2, tint=np.array([.34, .34, .56])); dark(s, 374, 406, .12); return s


def light_riva(): return berth(True)


def light_tau(): return berth(False)


ALL = ('sewing', 'gloves', 'fists', 'gong400', 'won400', 'sign', 'fee', 'torn', 'gap', 'served', 'notice4', 'button', 'light_riva', 'light_tau')
