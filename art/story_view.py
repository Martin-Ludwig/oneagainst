"""Key scenes of Number 44, painted by art/concept/view.py and meant as drafts for its stills."""
import numpy as np
import doormat, hero, lodger, number44, partner, postsnail, scene_house as sh, sleepwalker
from clock import drum
from guffaw import FAIR, facing, hexc
from raster import Canvas, bezier, rot, slab
from scene import noise, ramp
from stage import *
from story import big, dark, place
from story_august import rect
from story_guffaw import deck, done, dust, lifted, tau
from story_low import grid, soften

PF = partner.frames() | partner.stills(); MATS = sh.low.SEA


def prop(w, h, paint, yaw=0, pitch=10, oy=8): c = Canvas(w, h, w // 2, oy, yaw=yaw, pitch=pitch); paint(c); return done(c, MATS)
def riva(pose='rest', i=1, draw=partner.draw_cave, **kw): f = PF[pose]; return draw((f if isinstance(f, dict) else f[i]) | dict(tool=False) | kw)[0], partner.OX, partner.H - partner.OY
def of(m, an='idle', i=1, **kw): return m.draw(m.frames()[an][i] | kw)[0], m.OX, m.H - m.OY
def tiny():
    """The very small Hopper that is always there before the two."""
    import build
    im = build.early()[0]; return im, im.shape[1] // 2, im.shape[0]


def far_away(evening=False):
    """The view of Case 44: hill behind hill, a river, a strip of sea, and at the very end one white dot that is on no map."""
    s = Stage(); yy, xx = grid(); n = noise(480, 640, 90, 4, 3); f = noise(480, 640, 6, 2, 9)
    day = [(0, '4c94d8'), (.45, '94ccf0'), (.8, 'b4dcec'), (1, 'c8e4e4')]; eve = [(0, '2c2c6c'), (.4, '6c4c94'), (.72, 'd47c94'), (.9, 'fcb888'), (1, 'ffe0a0')]; s.a[:] = ramp(np.clip(yy / 206, 0, 1), eve if evening else day)
    for j, (y0, h) in enumerate(((60, 50), (112, 40), (160, 24))): t = y0 - (noise(480, 640, 110, 4, 41 + j)[60:61] - .5).clip(0) * h * 5; m = (yy > t) & (yy < y0 + 6 * (f - .5)); s.a[m] = s.a[m] * .35 + hx('f0a4a0' if evening else 'ffffff') * .65
    m = (yy > 204) & (yy < 222); s.a[m] = (hx('8c6ca4') if evening else hx('8cc4dc')); m &= (np.sin(xx / 9 + yy * 2.) > .7); s.a[m] = hx('f4b4a0' if evening else 'e4f8f8')
    P = [(214, 9, 70, 'a8c8d0', '7c6c9c'), (226, 12, 90, '94c0bc', '6c5c90'), (244, 16, 120, '80b89c', '5c4c84'), (270, 22, 150, '6cac7c', '4c4074'), (306, 26, 190, '58985c', '3c3464')]
    for j, (y0, h, w, c, d) in enumerate(P):
        e = y0 - h * np.sin(xx / w * 2 + j * 1.9) - h * .5 * np.sin(xx / w * 4.3 + j); m = yy > e; k = np.clip((yy - e) / 40, 0, 1); col = hx(d if evening else c); s.a[m] = (col * (1.14 - .30 * k + .10 * (f - .5))[..., None])[m]; m = np.abs(yy - e) < 1.6; s.a[m] = np.clip(col * 1.28 + .03, 0, 1); r = np.random.default_rng(j)
        for _ in range(10 + 8 * j): x = r.uniform(0, 640); y = float(e[0, int(x)]) + r.uniform(2, 26 + 6 * j); q = 1.6 + 1.5 * j; m = (np.abs(xx - x) < (yy - y + 4 * q) * .4) & (yy > y - 4 * q) & (yy < y); s.a[m] = col * .70
        if j > 1 and not evening:
            for _ in range(5): x, y = r.uniform(0, 640), y0 + r.uniform(6, 26); m = (np.abs(xx - x + (yy - y) * .8) < 22 + 5 * j) & (np.abs(yy - y) < 5 + j) & (yy > e + 3); s.a[m] = (hx('d8cc80') if _ % 2 else hx('a4c878')) * (.94 + .06 * (np.floor(xx / 4) % 2))[m][..., None]
        if evening and j > 1:
            for _ in range(4): x = r.uniform(20, 620); y = float(e[0, int(x)]) + r.uniform(4, 20); rect(s, x, y, x + 2, y + 2, 'ffe090')
    c = 330 + 46 * np.sin((yy - 222) / 25) + (yy - 222) * .5; m = (yy > 222) & (yy < 330) & (np.abs(xx - c) < 1.6 + (yy - 222) * .075); s.a[m] = hx('c88ca8' if evening else 'b4e4f4')
    s.a = s.a.astype(np.float32); evening and s.glow(452, 200, 300, 120, 'ffd090', .35); rect(s, 446, 199, 452, 205, 'ffffff'); rect(s, 448, 197, 450, 199, 'ffffff'); s.a = s.a.astype(np.float32); return s


def garden(clear=False, k=.95): return place('garden', rays=.3 if not clear else .5, show=lambda x, k_: k_ < k)


def crate(open_=False):
    """Five times as wide as it is high. Along its side the ship has painted an arrow to both ends."""
    def paint(c):
        w, h, d = 66, 8, 13; r = np.random.default_rng(3)
        for y in (3.4, 10.6): c.hull((0, y, d), slab(w, 3.3, 1.1), 'bake'); [c.hull((s * w, y, 0), slab(1.1, 3.3, d), 'bake') for s in (-1, 1)]
        for x in (-w + 3, -w / 3, w / 3, w - 3): c.hull((x, 7, d + 1.3), slab(2.6, 7.6, .8), 'cream'); [c.blob((x, y, d + 2.4), .9, 'black') for y in (3, 11)]
        if open_: c.hull((0, 14, 0), slab(w - 1.4, .6, d - 1.4), 'pane')
        else: [c.hull((0, 15.6, z), slab(w + 1.4, 1.2, 4.2), 'bake') for z in (-9, 0, 9)]; [c.hull((x, 17.2, 0), slab(2.4, .8, d + 1.6), 'cream') for x in (-w + 12, w - 12)]
        c.hull((0, 7, d + 1.5), slab(13, 4.6, .5), 'white'); [c.mark((x, 7, d + 2.4), hexc('4c3460'), 3) for x in np.arange(-10, 10.4, .5)]; [c.mark((s * (10 - k), 7 + e * k, d + 2.4), hexc('4c3460'), 3) for s in (-1, 1) for e in (-1, 1) for k in np.arange(0, 3, .5)]
        for x in np.arange(-w + 6, w, 9): [c.mark((x + k, y + .8 * np.sin(k), d + 1.2), -1, 2) for y in (3, 10) for k in range(5)]
    return prop(150, 44, paint, -10, 14, 10)


def shine(s, x, y, w, h=30, col='bce8ff'): s.glow(x, y, w, h * 2, col, .5)


# ---------------------------------------------------------------- arrival

def wide():
    """A crate that is very flat and very wide. Light of the open air comes out between its boards."""
    s = deck(); yy, xx = grid(); d = np.hypot((xx - 320) / 230, (yy - 398) / 12); s.a[d < 1] *= .6; s.a = s.a.astype(np.float32); shine(s, 320, 322, 520, 60); big(s, crate(), 320, 392, 3)
    big(s, tau('rest', 1, nod=8), 60, 404, 3); big(s, riva('rest', 1, nod=8), 584, 404, 3, True); s.vignette(); dark(s, 408, 438, .2); return s


def fog():
    """Where the hill should end there is a house, and behind the house there is nothing at all."""
    s = garden(); big(s, of(number44, 'straight', 1), 392, 372, 3); big(s, of(lodger, 'show', 1), 498, 404, 3); big(s, tau('rest', 1), 96, 404, 3); big(s, riva('rest', 1), 190, 406, 3); s.vignette(); dark(s, 408, 438, .2); return s


def stuck():
    """It would fit if somebody moved."""
    s = garden(); big(s, of(number44, 'backward', 1, lean=-3.), 446, 366, 3); shine(s, 214, 332, 420, 50); big(s, crate(), 206, 398, 3); big(s, tau('rest', 1, nod=-4), 44, 404, 3); big(s, riva('rest', 1, nod=-14, handR=(20, 26, 6)), 566, 406, 3, True); s.vignette(); dark(s, 408, 438, .2); return s


def tiptoe():
    """It has heard them. Now it stands on its toes, so that one can look below it."""
    s = garden(); im, ox, oy = of(number44, 'edge', 1, lean=0., door=0., tiptoe=1.5, cap=0., pos=(0, 5, 0), flap=.35); big(s, (im, ox, oy), 340, 372, 3)
    for x, y, a in ((222, 150, -1), (222, 196, -1), (452, 150, 1), (452, 196, 1)): [rect(s, x + a * q, y - q // 3, x + a * q + 4, y - q // 3 + 4, 'fff8e8') for q in range(0, 16, 4)]                # it wobbles
    s.a = s.a.astype(np.float32); big(s, of(lodger, 'look', 1), 524, 404, 3); big(s, tau('rest', 1, nod=-14), 84, 404, 3); big(s, riva('rest', 1, nod=-14), 178, 406, 3); s.vignette(); dark(s, 408, 438, .2); return s


# ---------------------------------------------------------------- inside

def wall(windows=(116, 524), out=None, curtains=0.):
    """The parlour seen across the house: a window to the street on the left, one to the back on the right, and both are open."""
    s = Stage(); H_, W_ = sh.H, sh.W; img = np.zeros((H_, W_, 3)); sh.paper(img, np.ones((H_, W_), bool), -10, '7cac9c', '5c8c84', 'b4d4b8'); s.a[:300] = img[:, 40:680]; s.a[300:] = s.a[299]; yy, xx = grid(); f = noise(480, 640, 5, 2, 3)
    m = yy > 268; k = np.clip((yy - 268) / 66, 0, 1); s.a[m] = (hx('8c6c74') * (1.05 - .2 * k + .08 * (f - .5))[..., None])[m]; m = (yy > 268) & (yy < 274); s.a[m] = hx('b8948c'); m = (yy >= 274) & (yy < 278); s.a[m] = hx('5c4458'); q = (xx % 80); m = (yy > 288) & (yy < 326) & (q > 12) & (q < 68); s.a[m] *= .88; m &= (yy < 292) | (q < 15); s.a[m] *= .74
    m = yy > 334; b = (320 + (xx - 320) / np.maximum(1 + (yy - 334) / 150, .2)) // 40; t = np.random.default_rng(2).random(40)[b.astype(int) % 40]; s.a[m] = (hx('9c746a') * (.86 + .22 * t + .16 * (f - .5) - .2 * np.clip((yy - 334) / 140, 0, 1))[..., None])[m]; e = m & (np.abs((320 + (xx - 320) / np.maximum(1 + (yy - 334) / 150, .2)) % 40) < 1.6); s.a[e] = hx('5c4450')
    m = (yy > 362) & (yy < 410); s.a[m] = hx('70a094') * (.94 + .12 * f)[m][..., None]
    for y in (364, 404): m = np.abs(yy - y - 1) < 2; s.a[m] = hx('e4c884')
    s.a = s.a.astype(np.float32)
    for i, x in enumerate(windows):
        w, h, y = 62, 92, 146; m = (np.abs(xx - x) < w + 12) & (np.abs(yy - y) < h + 12); s.a[m] = hx('b4a4b4'); m = (np.abs(xx - x) < w + 8) & (np.abs(yy - y) < h + 8); s.a[m] = hx('fff4e4'); m = (np.abs(xx - x) < w) & (np.abs(yy - y) < h)
        if out is None: n = noise(480, 640, 60, 4, 21 + i); s.a[m] = (hx('ccd4e0') + (hx('fffcf4') - hx('ccd4e0')) * np.clip(1.6 * (n - .3), 0, 1)[..., None])[m]
        else: s.a[m] = np.roll(out.a, (-64, x - 420), (0, 1))[m]
        rect(s, x - w - 18, y + h + 4, x + w + 18, y + h + 14, 'fff4e4'); rect(s, x - w - 18, y + h + 14, x + w + 18, y + h + 18, 'a08ca4')
        for d in (-1, 1):                                                                         # the casements stand open to the room
            a, b = x + d * (w + 2), x + d * (w + 44)
            for u in np.arange(0, 1, .02):
                X = a + (b - a) * u; y0, y1 = y - h - 2 - 12 * u, y + h + 2 + 14 * u; edge = u < .10 or u > .88; X = 2 * int(X // 2); s.a[int(y0):int(y1), X:X + 2] = hx('f4e8dc') if edge else s.a[int(y0):int(y1), X:X + 2] * .45 + hx('d8ecf4') * .5
                for Y in (y0, (y0 + y1) / 2 - 3, y1 - 6): s.a[int(Y):int(Y) + 6, X:X + 2] = hx('f4e8dc')
        c = 14 * curtains; rect(s, x - w - 34, y - h - 24, x + w + 34, y - h - 18, '6c4c54'); s.a = s.a.astype(np.float32)
        for d in (-1, 1):
            u = (xx - x) * d; t = np.clip((yy - y + h + 18) / 210, 0, 1); inn = w - 6 - 16 * np.sin(t * 2.6) - d * c * t * 3.4 * (1 if i == 0 else 1); m = (u > inn) & (u < inn + 34 - 10 * np.sin(t * 3)) & (yy > y - h - 20) & (yy < y + h + 30 - 22 * abs(curtains) * t); s.a[m] = (hx('a4844c') + (hx('f0dca0') - hx('a4844c')) * (.3 + .7 * (.5 + .5 * np.sin(u * .5 + 5 * t)))[..., None])[m]
        s.a = s.a.astype(np.float32); s.glow(x, y + 40, 330, 330, 'f0f8ff', .20 if out is None else .05)
    return s


def hop():
    """In at the front, out at the back. It has not even wiped its feet."""
    s = wall(curtains=.3); big(s, sh.lamp(-8.), 320, -4, 2); P = bezier([(110, 150), (210, 80), (410, 70), (560, 176)], 26)
    for i, (x, y) in enumerate(P[:14]): i % 2 == 0 and (rect(s, x - 4, y + 36, x + 4, y + 44, '3c5c58'), rect(s, x - 2, y + 38, x + 2, y + 42, 'fcf4a8'))
    s.a = s.a.astype(np.float32); big(s, tiny(), 378, 124, 3); big(s, prop(80, 60, lambda c: sh.table(1)[4](c), 14, 12, 8), 320, 398, 3); big(s, of(lodger, 'look', 1), 480, 408, 3); big(s, of(doormat, 'hug', 0), 150, 408, 2); s.vignette(); dark(s, 412, 440, .2); return s


def draught():
    """Two open windows, and nobody in between."""
    s = wall(curtains=.8); big(s, sh.lamp(-12.), 320, -4, 2); r = np.random.default_rng(4)
    for i in range(9): x, y = r.uniform(180, 440), r.uniform(90, 250); [rect(s, x + q, y + 3 * np.sin(q / 9), x + q + 2, y + 2 + 3 * np.sin(q / 9), 'f4fcf4') for q in range(0, int(r.integers(24, 60)), 2)]
    s.a = s.a.astype(np.float32); big(s, riva('rest', 1, nod=-4), 262, 412, 4); big(s, tau('rest', 1, nod=0), 420, 412, 4, True); s.vignette(); dark(s, 412, 440, .2); return s


def through():
    """The view goes through the house like a draught, and for a moment the wallpaper is ashamed of itself."""
    s = wall(out=far_away(), curtains=.8); yy, xx = grid(); v = far_away().a; band = np.exp(-((yy - 170 - 26 * np.sin(xx / 90)) / 60) ** 2) * (np.abs(xx - 320) < 150) * .9; band = np.round(band * 8) / 8; s.a = (s.a * (1 - band[..., None]) + np.roll(v, -64, 0) * band[..., None]).astype(np.float32); big(s, sh.lamp(-16.), 320, -4, 2)
    r = np.random.default_rng(4)
    for i in range(18): x, y = r.uniform(120, 520), r.uniform(80, 270); [rect(s, x + q, y + 4 * np.sin(q / 11), x + q + 2, y + 2 + 4 * np.sin(q / 11), 'ffffff') for q in range(0, int(r.integers(30, 90)), 2)]
    s.a = s.a.astype(np.float32); big(s, tau('hurt', 1, eyes='open'), 96, 412, 3); big(s, riva('rest', 1, nod=-10), 190, 412, 3); big(s, of(lodger, 'look', 1), 500, 410, 3); s.vignette(); dark(s, 412, 440, .2); return s


def night_fog():
    """The window at night while the fog is still there: a piece of the path, a lantern, and nothing else."""
    s = Stage(); yy, xx = grid(); n, f = noise(480, 640, 60, 4, 15), noise(480, 640, 6, 2, 9); s.a[:] = ramp(np.clip((yy - 110) / 200 + .5 * (n - .5), 0, 1), [(0, '6c74a4'), (.5, '8c90b8'), (1, 'a8a8c4')])
    e = 270 + 5 * np.sin(xx / 40) + 12 * (n - .5); k = np.clip((yy - e) / 30, 0, 1)[..., None]; k = np.round(k * 5) / 5; land = hx('54648c') * (.9 + .25 * f)[..., None]; c = 416 + 16 * np.sin((yy - 262) / 13); land = np.where((np.abs(xx - c) < 4 + (yy - 262) * .16)[..., None], hx('c4b4b0') * (.9 + .2 * f)[..., None], land); s.a = (s.a * (1 - k) + land * k).astype(np.float32); return s


def bedside(after=False):
    """A bed at a window, in the middle of the night. Below there are the path and a lantern. after: the view is back, and somebody small stands at the lantern."""
    s = wall((420,), out=far_away(True) if after else night_fog()); night = np.array([.42, .44, .72], np.float32); yy, xx = grid(); w = (np.abs(xx - 420) < 62) & (np.abs(yy - 146) < 92); keep = s.a.copy(); s.a *= night; s.a[w] = keep[w] * np.array([.62, .58, .86], np.float32); s.glow(446, 190, 50, 50, 'ffd880', .9 if after else .5); X, Y = 432, 204; s.a = s.a.astype(np.float32); after and small_(s, X - 10, Y + 12); rect(s, X + 12, Y - 8, X + 14, Y + 12, '2c2440'); rect(s, X + 10, Y - 14, X + 16, Y - 8, 'fff0b0'); s.a = s.a.astype(np.float32); after or s.glow(446, 192, 90, 80, 'ffd890', .22)
    def bed(c):
        c.hull((0, 12, 0), slab(44, 3, 16), 'bake'); [c.hull((x, h, 0), slab(1.8, h, 16.6, .6), 'bake') for x, h in ((-45, 17), (45, 12))]; c.hull((0, 17.6, 0), slab(43, 3.4, 15, 1.4), 'cream'); c.blob((-32, 23.6, 0), (9, 4.4, 12), 'white'); c.hull((10, 21.6, .4), slab(33, 2.8, 16, 1.6), 'mint')
        for i in range(8): [c.hull((-19 + 8 * i, 21.6, z), slab(3.6, 3, 3.4, .6), ('mustard', 'cream', 'dust2', 'mint')[(i + j) % 4]) for j, z in enumerate((-12.4, -5.2, 2, 9.2, 14))]
        c.hull((-27, 2, 24), slab(5, 1, 2.4, .6), 'mint'); c.hull((-15, 2, 23), slab(5, 1, 2.4, .6), 'mint')
    big(s, prop(120, 60, bed, 10, 16, 10), 236, 404, 3, tint=np.array([.60, .60, .88], np.float32)); big(s, riva('rest', 1, nod=6), 520, 412, 3, True, tint=np.array([.74, .72, .94], np.float32)); s.glow(420, 200, 420, 420, '8c9cff', .12); s.vignette(); dark(s, 412, 440, .2); return s


# ---------------------------------------------------------------- the end

def tea():
    """Everybody has a cup, and one of them has to move."""
    s = garden(k=.7); big(s, of(number44, 'straight', 1, blush=1.), 290, 366, 3); cupped = lambda x, y, k=2: big(s, prop(24, 20, lambda c: sh.cup(c, (0, 0, 0), 1.7), 0, 14, 6), x, y, k)
    big(s, of(sleepwalker, 'idle', 2), 566, 366, 2); big(s, of(lodger, 'proud', 1), 408, 408, 3); big(s, of(doormat, 'idle', 1), 516, 402, 2); big(s, tau('rest', 1), 58, 408, 3); big(s, riva('rest', 1), 150, 410, 3)
    for x, y in ((108, 328), (198, 324), (460, 366), (536, 354)): cupped(x, y)
    s.vignette(); dark(s, 412, 440, .2); return s


def shelf(seed):
    """What a kitchen of many lodgers has: a cup for everyone, and no two alike."""
    def paint(c):
        for y in (0, 20): c.hull((0, y, 0), slab(26, 1.1, 5, .4), 'bake'); [c.tube([(x, y - 1, 3), (x, y - 5, -3)], [.8], 'bake') for x in (-20, 20)]
        for i, m in enumerate(('mint', 'mustard', 'cream', 'door', 'shutter')): sh.cup(c, (-19 + 9.4 * i, 1.2, 0), 1.3 + .2 * (i % 2), m, False)
        sh.pot(c, (-12, 21, 0), 1.1, 'cream'); c.hull((6, 25, 0), drum(4, 3.6, 12), 'glass'); c.hull((6, 29.4, 0), drum(.8, 3.9, 12), 'mustard'); c.hull((17, 24, 0), drum(3, 4, 12), 'shutter'); c.hull((17, 27.4, 0), drum(.7, 4.3, 12), 'cream')
    return prop(64, 48, paint, 14, 12, 8)


def table(things):
    return prop(110, 60, lambda c: (c.hull((0, 21, 0), slab(36, 1.6, 13, .6), 'bake'), [c.hull((x, 10, z), slab(2, 10, 2), 'bake') for x in (-31, 31) for z in (-9, 9)], things(c)), 6, 14, 8)


def kitchen():
    """The kitchen of Number 44. On its way through the house the view has got caught here, over the table, where people sit down. It takes so much room that the hills of the wallpaper have become smaller."""
    s = wall(()); img = np.zeros((sh.H, sh.W, 3)); sh.paper(img, np.ones((sh.H, sh.W), bool), -10, '7cac9c', '5c8c84', 'b4d4b8', 23, 15); s.a[:268] = img[:268, 40:680]; yy, xx = grid(); n = noise(480, 640, 34, 3, 12)
    d = (np.abs(xx - 330) / 214) ** 3.4 + (np.abs(yy - 140 - 8 * np.sin(xx / 70)) / 104) ** 3.4 + .55 * (n - .5); v = np.roll(far_away().a, (-54, -30), (0, 1))
    for r, c in ((1.16, 'a4d0c4'), (1.06, 'fffcf0')): s.a[d < r] = s.a[d < r] * .35 + hx(c) * .65
    s.a[d < .97] = v[d < .97]; s.a = s.a.astype(np.float32); big(s, shelf(1), 54, 178, 2); s.glow(330, 250, 460, 260, 'e0f4ff', .12)
    big(s, table(lambda c: (sh.pot(c, (-3, 22.4, 0), 1.5), [sh.cup(c, (x, 22.4, z), 1.3, m) for x, z, m in ((-26, 3, 'mint'), (-15, 6, 'cream'), (13, 5, 'mustard'), (26, -2, 'mint'))])), 354, 408, 3)
    big(s, of(lodger, 'look', 1), 560, 412, 3); big(s, tau('rest', 1, nod=-10), 82, 412, 3); big(s, riva('rest', 1, nod=-12), 184, 412, 3); s.vignette(); dark(s, 414, 440, .2); return s


def board_():
    """On board, later. The board leans at the window with an open knothole, and the two find out whether it is long enough for a table."""
    import board, galley
    s = galley.kitchen(); T = rot('z', 5); c = Canvas(60, 100, 30, 10, yaw=-14, pitch=8); board.board(c, T=T, cork=False); big(s, (c.finish(MATS | board.MATS, front=1)[0], 30, 90), 252, 372, 2, tint=np.array([.86, .82, .90], np.float32))
    cork = lambda c: c.hull((0, 2.4, 0), drum(2.4, 3.2, 14, 2.6), 'cork'); im = Canvas(16, 14, 8, 4, yaw=0, pitch=14); cork(im)
    big(s, table(lambda c: None), 322, 408, 3); big(s, (im.finish(MATS | board.MATS, front=1)[0], 8, 10), 292, 340, 3)
    big(s, tau('rest', 1, nod=12, handR=(19, 25, 5)), 146, 412, 3); big(s, riva('rest', 1, nod=14, handL=(17, 25, -4)), 502, 412, 3, True)
    x0, x1, y = 200, 448, 316
    for x in range(x0, x1, 2): t = (x - x0) / (x1 - x0); q = 2 * int((y + 10 * np.sin(np.pi * t)) // 2); rect(s, x, q - 2, x + 2, q + 8, '4c3460'); rect(s, x, q, x + 2, q + 6, 'e8fcf0'); (x - x0) % 12 == 0 and rect(s, x, q, x + 2, q + (6 if (x - x0) % 60 == 0 else 2), '4c3460')      # the tape
    s.a = s.a.astype(np.float32); s.vignette(); dark(s, 414, 440, .2); return s


def mail():
    """Postmaster Snail holds an envelope to the light."""
    im, ox, oy = postsnail.draw(postsnail.frames()['idle'][1])[0], postsnail.OX, postsnail.H - postsnail.OY; return im, ox, oy


def small_(s, x, y):
    """The same, as small as one sees it from a bed: twelve pixels that everybody knows by the shell."""
    for j, row in enumerate(('....ss......', '...ssss.....', '..ssssss..w.', '..sSsSss.ww.', '..ssssss.b..', '.bbbbbbbbb..')):
        for i, q in enumerate(row):
            if q != '.': rect(s, x + 2 * i - 12, y + 2 * j - 12, x + 2 * i - 10, y + 2 * j - 10, dict(s='5c6ca8', S='ffd880', w='fff8e0', b='a094b4')[q])


def letter():
    """In the new view it is evening. Quite small, in front of a lantern, somebody holds a letter to the light and does not open it."""
    from story import half
    s = far_away(True); yy, xx = grid(); n, f = noise(480, 640, 60, 3, 8), noise(480, 640, 5, 2, 7); t = 336 - 26 * np.sin((xx + 60) / 210) + 5 * (f - .5); m = yy > t; s.a[m] = (ramp(np.clip((yy - t) / 110 + (n - .5) * .3, 0, 1), [(0, 'a08c78'), (.1, '64587c'), (1, '241c44')]) * (.9 + .2 * f)[..., None])[m]; s.a = s.a.astype(np.float32)
    X, Y = 372, 318; s.glow(X, Y - 60, 330, 260, 'ffc870', .60); s.glow(X, Y + 4, 360, 60, 'ffd890', .45); big(s, prop(24, 60, lambda c: sh.post(1)[4](c), 16, 8, 6), X, Y + 10, 2)
    im, ox, oy = mail(); h = half(im); big(s, (h, ox // 2, oy // 2), X - 74, Y + 8, 2, True)
    big(s, prop(26, 20, lambda c: (c.hull((0, 7, 0), slab(8, 5.4, .6), 'white', R=rot('z', 12)), [c.mark(rot('z', 12) @ np.array([x, 4.6 - abs(x) * .62, 1.]) + (0, 7, 0), hexc('c89870'), 4) for x in np.arange(-7, 7.4, .5)]), 0, 4, 4), X - 22, Y - 50, 2); s.glow(X - 22, Y - 62, 60, 50, 'fff0c0', .55)
    for x in range(X - 330, X - 140, 6): y = 336 - 26 * np.sin((x + 60) / 210); rect(s, x, y + 2 * np.sin(x / 9), x + 4, y + 2 + 2 * np.sin(x / 9), 'd8dcf0')                                      # his trail
    s.a = s.a.astype(np.float32); s.vignette(); dark(s, 420, 446, .25); return s


def logbook():
    """The page of the log book for the view, which has a kitchen in it now."""
    from story_rounds import page
    def thing(s):
        v = far_away().a[60:420, 80:560]; v = v.reshape(90, 4, 120, 4, 3).mean((1, 3)); v = np.kron(v, np.ones((2, 2, 1))); s.a[142:142 + 2 * 71, 192:192 + 2 * 60] = v[:142, 40:160]
        for x0, y0, x1, y1 in ((188, 138, 316, 144), (188, 280, 316, 288), (188, 138, 194, 288), (310, 138, 316, 288), (250, 144, 254, 280), (194, 206, 310, 210)): s.a[y0:y1, x0:x1] = hx('a07cc4' if x1 - x0 != 4 and y1 - y0 != 4 else 'd8c4e4')
    return page(soften(garden(True), 5), 'Case 44', 'One view', thing, 'Returned')


# Two lines are said here, and nobody may stand behind them.
for n in ('wide', 'fog', 'stuck', 'tiptoe', 'tea', 'draught'): globals()[n] = lifted(globals()[n])
bedside_after = lifted(lambda f=bedside: f(True)); bedside = lifted(bedside)

# The stills carry the keys of their slides.
NAMES = dict(flatcrate='wide', housefog='fog', stuck='stuck', tiptoe='tiptoe', teatime='tea', windowhop='hop', draught='draught', through='through', viewkitchen='kitchen', snailletter='letter', viewboard='board_', case44='logbook', bedside='bedside', bedside_after='bedside_after')
ALL = tuple(NAMES)
