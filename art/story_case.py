"""The stills of the fourth act, painted by art/story.py, and its town, painted by art/town.py.

It is the first world again in bright light. Whatever is missing has a straight edge, and
there is graph paper beneath."""
import numpy as np
import hero, paper, partner, scene_case, ship
from clock import R, drum
from raster import Canvas, bezier, hexc, rot, slab
from scene import ramp
from stage import *
from story import big, dark, place
from story_low import folk, grid, soften, table

MATS = scene_case.DESK | {'pane': (R('ffe07c', 'fff6c8', 'ffffff'), 'glow'), 'scarf': (R('5c1428', '94202c', 'c8303a', 'e04c44', 'f47c60'), 0), 'ember': (R('e05c20', 'ff9838', 'ffd070'), 'glow'), 'graph': (R('8cb4d8', 'c4d8e8', 'e4ecf0', 'ffffff'), .1, .1)}
HF, PF = hero.frames(), partner.frames(); RED, INK = 'c83848', '3a2a4c'


def done(c): return c.finish(MATS, front=1)[0], c.ox, c.h - c.oy


def stand(s, thing, x, y, k=2, flip=False, **kw): s.sprite(*thing, x, y, k, flip, **kw)


def tau(pose='rest', i=1, draw=hero.draw_salt): return draw(HF[pose][i])[0], hero.OX, hero.H - hero.OY


def riva(pose='rest', i=1, draw=partner.draw_court):
    p = partner.stills()[pose] if pose in ('sit', 'bowl', 'away') else PF[pose][i]; return draw(p)[0], partner.OX, partner.H - partner.OY


def hole(s, cx, y0, y1, w0, w1, cell=9):
    """A square that is gone from the ground: graph paper in perspective, with a cut edge at the back."""
    yy, xx = grid(); t = (yy - y0) / (y1 - y0); half = w0 + (w1 - w0) * t; m = (t >= 0) & (t <= 1) & (np.abs(xx - cx) < half); u = (xx - cx) / half; z = t * w0 / (w1 - t * (w1 - w0)); lines = (np.abs((u * cell / 2 + 100) % 1 - .5) > .46) | (np.abs((z * cell + 100) % 1 - .5) > .44)
    s.a[m] = np.where(lines[..., None], hx('8cb4d8'), hx('e8f0f4'))[m]; edge = m & (yy < y0 + 9); s.a[edge] = hx('6c4830'); s.a[m & (yy < y0 + 4)] = hx('a87848'); s.a = s.a.astype(np.float32)


def board(n, k=1.):
    """The board that says whose turn it is."""
    c = Canvas(120, 120, 60, 6, yaw=0, pitch=6)
    for x in (-30, 30): c.tube([(x, 0, 0), (x, 64, 0)], [2.6], 'black')
    c.hull((0, 80, 0), slab(46, 24, 4, 2), 'black'); c.hull((0, 80, 4.4), slab(42, 20, .6, 1), 'gray'); c.hull((0, 80, 5), slab(40, 18, .6, 1), 'black'); im, ox, oy = done(c); return im, ox, oy, n


def show(s, x, y, n, k=2):
    im, ox, oy, n = board(n); stand(s, (im, ox, oy), x, y, k, shadow=.3); s.text('Now serving', x, y - 98 * k + 3 * k, 'fff4dc', 1 if k < 2 else 2, None, True) if k > 1 else None; s.text(str(n), x, y - 82 * k, 'ffc048', 2 * k, None, True)


def luggage(seed=1): fn = scene_case.luggage(seed); w, h, yaw, pitch, paint, _ = fn; c = Canvas(int(w) + 14, int(h) + 14, w / 2 + 4, 5, yaw=yaw, pitch=pitch); paint(c); return done(c)


def rolled(n=1): w, h, yaw, pitch, paint, _ = scene_case.rolls(n); c = Canvas(w + 24, h + 14, w / 2 + 8, 6, yaw=yaw, pitch=pitch); paint(c); return done(c)


def sheet(s, x0, y0, x1, y1, col='f8f0dc'): s.a[y0 + 8:y1 + 8, x0 + 8:x1 + 8] *= .5; s.a[y0:y1, x0:x1] = hx(col); s.a[y1 - 4:y1, x0:x1] = hx(col) * .84


def seal(s, x, y, word, k=2, r=34):
    yy, xx = grid(); d = np.hypot(xx - x, yy - y); s.a[(np.abs(d - r) < 2.4) | (np.abs(d - r * .8) < 1.4)] = hx(RED); s.text(word, x, y - 4 * k, RED, k, 'f8f0dc', True)


def meadow(**kw): return place('square', rays=.6, **kw)


# ---------------------------------------------------------------- the pictures

def town_queue():
    """All of them stand in line, and they have brought cake."""
    s = meadow(show=lambda x, k: k < .5 or k > .85); show(s, 62, 300, 397, 1)
    people = (('red', 'cream', 'bark'), ('leaf', 'gold', 'silver'), ('navy', 'red', 'bark'), ('coral', 'cream', 'silver'), ('coral', 'gold', 'bark'), ('navy', 'gold', 'silver'), ('red', 'navy', 'bark'))
    s.a[262:270, 604:618] = hx('2c4c8c'); s.a[268:270, 598:606] = hx('1c2c5c')                                       # the cap of somebody far behind
    for i, (co, h, ha) in enumerate(people): stand(s, folk(co, h, ('cup', None, 'hat', None)[i % 4], .8 if i % 3 == 1 else 1., ha, -34, hatless=i % 4 == 2, build=('tall', 'round', 'bent')[i % 3], gear=('pail', None, None, 'scarf')[i % 4]), 124 + 58 * i, 330 - (i % 2) * 3, 1, shadow=.35)
    stand(s, figure('hopper', 'idle', 0), 236, 336, 1, shadow=.3); chair(s, 548, 344, 2); stand(s, figure('magpie', 'idle', 0), 548, 336, 1, shadow=.3)
    for x in (182, 414): cake(s, x, 344, 1)
    dark(s, 350, 392, .13); return s


def chair(s, x, y, k):
    c = Canvas(60, 50, 30, 5, yaw=-30, pitch=9)
    for z in (-8, 8): c.tube([(-9, 0, z), (8, 17, z)], [1.3], 'gray'); c.tube([(9, 0, z), (-8, 17, z)], [1.3], 'gray'); c.tube([(8, 17, z), (12, 38, z)], [1.3], 'gray')
    for q in range(6): c.tube([(-9 + 3.4 * q, 18, -8), (-9 + 3.4 * q, 18, 8)], [1.6], 'stamp' if q % 2 else 'paper')
    for q in range(4): c.tube([(9.4 + .6 * q, 26 + 3.4 * q, -8), (9.4 + .6 * q, 26 + 3.4 * q, 8)], [1.6], 'stamp' if q % 2 else 'paper')
    stand(s, done(c), x, y, k)


def cake(s, x, y, k):
    c = Canvas(40, 34, 20, 5, yaw=20, pitch=12); c.hull((0, 1, 0), drum(1, 13, 16), 'white'); c.hull((0, 6, 0), drum(4, 10, 16), 'wood'); c.hull((0, 11, 0), drum(1.6, 10.6, 16), 'rose'); c.hull((0, 15, 0), drum(2.6, 7, 14), 'wood'); c.hull((0, 18.4, 0), drum(1.4, 7.4, 14), 'paper'); c.blob((0, 21.6, 0), 2.4, 'stamp'); stand(s, done(c), x, y, k)


def home():
    """Where it once fell from the sky there is a square missing now."""
    s = meadow(show=lambda x, k: k > .8 or k < .4); hole(s, 420, 292, 372, 150, 236); s.glow(210, 200, 420, 260, 'fff0c0', .2); c = ship.ship(ship.ALL, turn=ship.TURN, legs=False, name=True); c.cut(ship.ROW); stand(s, (ship.finish(c), 150, ship.ROW), 226, 304, 1); stand(s, luggage(1), 566, 330, 2, shadow=.3); stand(s, figure('hopper', 'idle', 0), 494, 288, 1, shadow=.3); dark(s, 356, 398, .12); return s


def inspector():
    """He is polite, he has every form with him, and he does not listen."""
    s = soften(meadow(), 2.6); s.glow(430, 180, 420, 380, 'fff4d8', .16); big(s, figure('inspector', 'idle', 0), 432, 384, 3); big(s, tau(), 104, 384, 3); big(s, riva('away'), 206, 384, 3); dark(s, 354, 398, .12); return s


def number():
    s = soften(meadow(), 2.6); show(s, 470, 402, 397, 3)
    x0, y0, x1, y1 = 92, 96, 296, 318; sheet(s, x0, y0, x1, y1); mid = (x0 + x1) // 2
    for x in range(x0 + 6, x1 - 4, 14): s.a[y0:y0 + 6, x:x + 6] = hx('88b078')
    s.text('Your number', mid, y0 + 24, INK, 2, None, True); s.text('400', mid, y0 + 66, RED, 8, None, True); s.a[y0 + 150:y0 + 152, x0 + 16:x1 - 16] = hx('a898a0'); s.text('Please wait', mid, y0 + 164, INK, 2, None, True); s.text('in line', mid, y0 + 188, INK, 2, None, True)
    c = Canvas(110, 80, 40, 20, yaw=0, pitch=0); c.tube([(-34, -24, 0), (-10, -4, 2)], [11, 9], 'navy'); c.tube([(-12, -6, 2), (-6, -1, 3)], [10], 'white'); c.blob((4, 7, 4), (11, 9, 8), 'black')
    for i in range(3): c.tube([(9, 11 - 6 * i, 7), (20, 14 - 6 * i, 8)], [3], 'black')
    dark(s, 356, 398, .12); return s


def suit():
    """Four sizes too large, and nobody will say so."""
    s = soften(place('square', rays=.7), 2.6); s.glow(330, 180, 420, 360, 'fff4d8', .26); big(s, riva(), 330, 392, 4); big(s, tau(i=3), 150, 392, 4); big(s, figure('doorman', 'idle', 0), 530, 392, 3, tint=np.array([1., .97, .95])); dark(s, 354, 398, .12); return s


def suitcases():
    """The hoppers sit on their luggage at the edge of what was their meadow."""
    s = meadow(show=lambda x, k: k > .8 or k < .5); hole(s, 330, 268, 372, 150, 262)
    for i, (x, y) in enumerate(((150, 330), (516, 322), (582, 352), (76, 356))): stand(s, luggage(i + 1), x, y, 2, i % 2 == 0, shadow=.3); stand(s, figure(('hopper', 'blue')[i % 2], 'idle', i), x + (6 if i % 2 else -6), y - (66 if i % 2 == 0 else 62), 1 if i > 1 else 1, i % 2 == 0)
    big(s, riva('away'), 366, 360, 2, True); big(s, tau(i=3), 290, 360, 2); stand(s, rolled(3), 230, 280, 1, shadow=.3); dark(s, 360, 400, .12); return s


def grey():
    """Not a single red is left in the town, apart from what the two wear."""
    s = place('alley', rays=.6); g = figure('patchwork', 'idle', 0); im = g[0].copy(); m = im[..., :3].mean(-1, keepdims=True); im[..., :3] = (m * .92 + im[..., :3] * .08).astype(np.uint8); big(s, (im, *g[1:]), 470, 376, 3); big(s, tau(), 120, 384, 3); big(s, riva('away'), 222, 384, 3, True); dark(s, 354, 398, .12); return s


def thirteen():
    """There was never a door on this floor."""
    s = Stage(); yy, xx = grid(); s.a[:] = ramp(np.clip(.4 + .3 * (yy / 480) + .06 * (((xx // 64) + (yy // 40)) % 2), 0, 1), [(0, '161a3c'), (.5, '2c3468'), (1, '48508c')])
    for y in range(0, 480, 40): s.a[y:y + 2] *= .7
    m = yy > 330; s.a[m] = ramp((yy - 330) / 90, [(0, '8c6040'), (1, '3c2838')])[m]; x0, y0, x1, y1 = 330, 70, 506, 332
    s.a[y0 - 12:y1, x0 - 12:x1 + 12] = hx('10282c'); s.a[y0:y1, x0:x1] = hx('e8f0b8'); inner = np.asarray(Image.open(f'{ASSETS}/office_far.png').convert('RGB').crop((92, 42, 268, 160)).resize((x1 - x0, y1 - y0), 0)).astype(np.float32) / 255; s.a[y0:y1, x0:x1] = np.minimum(inner * 1.15 + .05, 1)
    s.a[24:54, 372:464] = hx('fcf4d8'); s.a[52:54, 372:464] = hx('b8a888'); s.text('13', 418, 30, RED, 2, None, True); s = shine(s, 418, 220); big(s, figure('keeper', 'idle', 0), 560, 388, 2); big(s, riva('away'), 240, 384, 3); big(s, tau(), 122, 384, 3); dark(s, 354, 398, .12); return s


def shine(s, x, y): s.a = s.a.astype(np.float32); s.glow(x, y, 460, 460, 'e8ffb8', .3); return s


def rollout():
    """It lies a little askew, and that is the best thing about it."""
    s = meadow(show=lambda x, k: k > .8 or k < .5); hole(s, 320, 262, 372, 176, 292); yy, xx = grid(); a = np.radians(-4); cx, cy = 330, 318; X, Y = (xx - cx) * np.cos(a) + (yy - cy) * np.sin(a), -(xx - cx) * np.sin(a) + (yy - cy) * np.cos(a); half = 236 + Y * 1.0; m = (np.abs(Y) < 52) & (np.abs(X) < half); r = np.random.default_rng(4); n = scene_case.noise(480, 640, 14, 3, 5)
    s.a[np.roll(m, 6, 0) & ~m] = hx('6c4830'); s.a[m] = ramp(np.clip(.2 + n, 0, 1), [(0, '2c6438'), (.5, '6cac48'), (1, 'd0e478')])[m]
    for _ in range(70):
        y = int(r.uniform(274, 360)) // 2 * 2; x = int(r.uniform(110, 560)) // 2 * 2
        if m[y, x] and m[y - 6, x]: s.a[y - 6:y, x:x + 2] = hx('3c7c3c'); s.a[y - 10:y - 6, x - 2:x + 4] = hx(('fffbe8', 'e8b0ff', 'ffd860')[int(r.integers(3))])
    s.a = s.a.astype(np.float32); big(s, figure('surveyor_short', 'idle', 0), 490, 340, 2); big(s, tau(), 236, 352, 2); big(s, riva('away'), 304, 352, 2, True)
    for i, x in enumerate((116, 392, 564)): stand(s, figure('hopper', 'idle', i), x, 356 - 26 * (i == 1), 1, i == 0, shadow=.3)
    dark(s, 360, 400, .12); return s


def plan():
    """The whole world on one sheet, and somebody has already signed for it."""
    s = Stage(); yy, xx = grid(); n = scene_case.noise(480, 640, 90, 3, 5); s.a[:] = ramp(np.clip(.5 + .1 * np.sin(yy / 5 + 14 * n) + (n - .5) * .5, 0, 1), [(0, '34283c'), (.5, '5c4448'), (1, '8c6858')])
    x0, y0, x1, y1 = 96, 26, 544, 340; sheet(s, x0, y0, x1, y1, 'e4ecf0'); im = np.asarray(Image.open(f'{ASSETS}/map_green.png').convert('RGB').crop((0, 0, 320, 196)).resize((400, 245), 0)).astype(np.float32) / 255; g = im.mean(-1, keepdims=True); im = np.kron((im * .35 + g * .65)[::2, ::2], np.ones((2, 2, 1)))[:245, :400]; s.a[y0 + 20:y0 + 265, x0 + 24:x0 + 424] = im * np.array([.86, .96, 1.1]) * .8 + .16
    for x in range(x0 + 24, x0 + 425, 40): s.a[y0 + 20:y0 + 265, x:x + 2] = hx('5c8cc0')
    for y in range(y0 + 20, y0 + 266, 35): s.a[y:y + 2, x0 + 24:x0 + 424] = hx('5c8cc0')
    s.text('Case 400', x0 + 76, y0 + 280, INK, 2, None); s.text('To the Claimant', x0 + 206, y0 + 280, INK, 2, None); s.a = np.clip(s.a, 0, 1).astype(np.float32); seal(s, 472, 262, '400', 2, 40); s.glow(320, 160, 700, 420, 'ffe8c0', .16); big(s, riva('away'), 92, 410, 3); dark(s, 356, 398, .12); return s


def footprint():
    """Very carefully inked, and it is not in any list."""
    s = Stage(); s.a[:] = hx('4c5c54'); yy, xx = grid(); s.a[(xx + yy) % 48 < 24] = hx('445048'); x0, y0, x1, y1 = 150, 24, 436, 346; sheet(s, x0, y0, x1, y1); s.text('Form 7: Foot', (x0 + x1) // 2, y0 + 18, INK, 2, None, True); s.a[y0 + 42:y0 + 44, x0 + 16:x1 - 16] = hx('a898a0')
    a = np.radians(8); cx, cy = 292, 190; X, Y = (xx - cx) * np.cos(a) + (yy - cy) * np.sin(a), -(xx - cx) * np.sin(a) + (yy - cy) * np.cos(a); sole = ((X / (34 - 5 * (Y > 0))) ** 2 + ((Y + 30) / 54) ** 2 < 1) | ((X / 25) ** 2 + ((Y - 52) / 30) ** 2 < 1); grip = (Y // 8 % 2 == 0) | (np.abs(X) < 3); m = sole & grip & ~((Y > 14) & (Y < 26)); rnd = scene_case.noise(480, 640, 5, 2, 3); s.a[m & (rnd > .3)] = hx('3c4c84')
    for j, w in enumerate((60, 44, 52)): s.a[y0 + 268 + j * 14:y0 + 270 + j * 14, x0 + 22:x0 + 22 + w * 2] = hx('a898a0')
    s.a = s.a.astype(np.float32); s.text('No entry', x1 - 74, y1 - 40, RED, 2, None, True); s.glow(300, 170, 640, 400, 'fff0d0', .14); big(s, figure('inspector', 'idle', 0), 540, 420, 3); dark(s, 356, 398, .12); return s


def bucket():
    """There is a note on it with a fee."""
    s = soften(place('alley', rays=.6), 3); s.a *= np.array([.86, .86, .9], np.float32); s.glow(330, 210, 420, 380, 'ff6048', .26); c = Canvas(130, 130, 65, 8, yaw=20, pitch=16); c.hull((0, 34, 0), drum(33, 29, 24, 36), 'gray'); c.hull((0, 66, 0), drum(2, 37.4, 24), 'black'); c.hull((0, 67.6, 0), drum(1.6, 34, 24), 'scarf')
    c.tube([(-36, 62, 6), (-30, 92, 8), (0, 104, 8), (30, 92, 8), (36, 62, 6)], [1.6], 'black')
    for a, L in ((.5, 20), (.95, 34), (1.35, 14), (2.0, 26), (2.5, 12)): c.tube([(36.6 * np.cos(a), 68, 36.6 * np.sin(a)), (34 * np.cos(a), 66 - L, 34 * np.sin(a))], [3.4, 2.2], 'stamp')
    im = done(c); stand(s, im, 330, 388, 3); big(s, tau(i=3), 92, 392, 3); big(s, riva('away'), 566, 392, 3, True); sheet(s, 296, 268, 386, 322); s.text('Fee: 13', 341, 288, RED, 2, None, True); dark(s, 358, 400, .12); return s


def red():
    """It runs into the lights, along the gutter and over her toes."""
    s = place('alley', rays=.6); yy, xx = grid(); c = 330 + 60 * np.sin(yy / 34) + (yy - 300) * .5; w = np.interp(yy, [262, 300, 372], [5, 26, 90]) * (1 + .16 * np.sin(yy / 7)); m = (yy > 262) & (np.abs(xx - c) < w); s.a[m] = ramp(np.clip(.5 + .4 * np.sin(xx / 21 + yy / 6) * np.sin(yy / 9), 0, 1), [(0, '9c1826'), (.5, 'd83038'), (1, 'ff7058')])[m]
    for x, y, r in ((186, 104, 9), (440, 190, 5), (182, 194, 5), (520, 190, 7), (526, 122, 9)): s.glow(x, y, r * 12, r * 12, 'ff4838', .8)
    s.a = s.a.astype(np.float32); s.glow(340, 330, 640, 260, 'ff6050', .20); im, ox, oy = figure('beige', 'idle', 0); im = im.copy(); foot = np.zeros(im.shape[:2], bool); foot[-9:] = im[-9:, :, 3] > 0; im[foot, :3] = (im[foot, :3] * np.array([.95, .36, .32])).astype(np.uint8); big(s, (im, ox, oy), 440, 376, 3); big(s, tau(draw=hero.draw_brush), 92, 384, 3); big(s, riva('away'), 196, 384, 3); dark(s, 360, 400, .14); return s


def halves(s, x, y):
    """The two halves of the red cloth side by side, their torn edges fit together."""
    c = Canvas(90, 60, 45, 50, yaw=0, pitch=0)
    for k in (-1, 1):
        for j in range(6): z = 3.6 + 3.4 * j; c.tube([(k * z, 0, 0), (k * z, -14, 1.6 * np.sin(j * 1.7)), (k * (z + .6 * np.sin(j)), -30 - 3 * (j % 3), 0)], [2.4, 2.6, 1.6], 'scarf', new=j == 0)
        for j in range(5): c.blob((k * 2.4 + 1.2 * (-1) ** j, -4 - 6.4 * j, .6), (1.7, 2.2, 1.6), 'scarf', new=False)
    stand(s, done(c), x, y, 2, shadow=0)


def owners():
    """Two halves, and a form with one line."""
    s = soften(place('alley', rays=.6), 3); s.glow(330, 180, 520, 380, 'fff0e4', .16); big(s, figure('inspector', 'idle', 1), 330, 392, 3); big(s, tau(draw=hero.draw_brush), 96, 392, 3); big(s, riva('away'), 566, 392, 3, True)
    x0, y0, x1, y1 = 382, 36, 552, 154; halves(s, 214, 236); sheet(s, x0, y0, x1, y1); s.text('Owner', x0 + 16, y0 + 16, INK, 2, None); s.a[y0 + 62:y0 + 64, x0 + 16:x1 - 16] = hx(INK); s.text('One name', x0 + 16, y0 + 76, 'a08c90', 2, None); s.text('per form', x0 + 16, y0 + 96, 'a08c90', 2, None); dark(s, 356, 398, .12); return s


def sandwich():
    """It has been in the lowest drawer all the time."""
    s = soften(place('office', rays=.6), 3); s.glow(360, 200, 420, 380, 'fff4c0', .2); c = Canvas(150, 130, 75, 8, yaw=18, pitch=15); c.hull((0, 30, -10), slab(44, 30, 20, 1), 'green'); c.hull((0, 14, 24), slab(38, 12, 22, 1), 'green'); c.hull((0, 25.6, 24), slab(34, 1, 19, .4), 'black'); c.hull((0, 44, 10.6), slab(40, 11, 1, .6), 'green'); c.tube([(-8, 42, 13), (8, 42, 13)], [1.8], 'brass'); c.tube([(-8, 13, 48), (8, 13, 48)], [1.8], 'brass')
    c.hull((0, 28, 24), slab(20, 1.4, 12, .5), 'paper'); c.hull((0, 31.4, 24), slab(16, 2.4, 9, 2), 'wood'); c.blob((0, 34.6, 24), (17.4, 1.8, 10.4), 'fresh'); c.hull((0, 36.4, 24), slab(15.4, 1, 8.8, .5), 'yellow'); c.hull((0, 39.6, 24), slab(16, 2.6, 9, 2.2), 'wood'); c.tube([(4, 41, 24), (4, 50, 24)], [.7], 'bark'); c.blob((4, 50, 24), 2.2, 'stamp'); stand(s, done(c), 330, 392, 3)
    big(s, figure('archivist', 'idle', 0), 548, 392, 3); big(s, tau(draw=hero.draw_brush), 92, 392, 3); dark(s, 358, 400, .12); return s


def page():
    """The file of Case 400, and the edge where a page was."""
    s = Stage(); s.a[:] = hx('2c5048'); yy, xx = grid(); s.a[(yy // 30) % 2 == 0] = hx('28483f'); x0, y0, x1, y1 = 70, 34, 570, 340; s.a[y0 + 8:y1 + 14, x0 - 6:x1 + 14] *= .5; s.a[y0 - 10:y1 + 8, x0 - 10:x1 + 10] = hx('4c8c70'); s.a[y0 - 10:y0 - 6, x0 - 10:x1 + 10] = hx('84bc94'); mid = 320
    s.a[y0:y1, x0:mid - 3] = hx('f8f0dc'); s.a[y0:y1, mid + 3:x1] = hx('f4ead0'); s.a[y0:y1, mid - 3:mid + 3] = hx('6c5c5c'); s.a[y0:y1, mid - 14:mid - 3] *= .9
    s.a[y0 + 4:y1 - 4, mid + 4:mid + 22] = hx('fffcf0'); s.a[y0 + 4:y1 - 4, mid + 22:mid + 26] = hx('b8a890')          # what is left of the page, cut along a ruler
    for j in range(13): w = (190, 170, 200, 120)[j % 4]; s.a[y0 + 56 + 18 * j:y0 + 58 + 18 * j, x0 + 20:x0 + 20 + w] = hx('8c7c88'); s.a[y0 + 56 + 18 * j:y0 + 58 + 18 * j, mid + 44:mid + 44 + (180, 196, 140, 170)[j % 4]] = hx('8c7c88')
    s.text('12', x0 + 22, y0 + 18, INK, 3, None); s.text('14', x1 - 52, y0 + 18, INK, 3, None); s.a = s.a.astype(np.float32)
    for t in np.linspace(0, 1, 260): x, y = int(mid + 24 + 70 * t + 22 * np.sin(t * 9)), int(176 + 128 * t - 30 * np.sin(t * 5)); s.a[y:y + 4, x:x + 4] = hx('34b0a8'); s.a[y:y + 2, x:x + 2] = hx('90ecd4')
    s.glow(320, 180, 760, 480, 'fff0c0', .12); dark(s, 356, 398, .12); return s


def galley(x0=400):
    """The kitchen of the ship at night."""
    s = Stage(); yy, xx = grid(); s.a[:] = ramp(np.clip(.6 - np.hypot(xx - x0, yy - 220) / 620 + .05 * ((xx // 80) % 2), 0, 1), [(0, '2c1c34'), (.5, '6c4048'), (1, 'b87850')])
    for x in range(0, 640, 80): s.a[:330, x:x + 2] *= .6; s.a[20:26, x + 8:x + 12] = hx('d8a868'); s.a[300:306, x + 8:x + 12] = hx('d8a868')
    m = yy > 330; s.a[m] = ramp((yy - 330) / 80, [(0, '7c5040'), (1, '34202c')])[m]; s.a = s.a.astype(np.float32); return s


def part(name): img = ship.one(name); return img, img.shape[1] // 2, img.shape[0] - 8


def bag(s, x, y):
    """Somebody is going on a journey: packed, with a tag on the handle."""
    c = Canvas(64, 56, 30, 6, yaw=-14, pitch=14); c.hull((0, 11, 0), slab(18, 11, 8, 3), 'teal' if 'teal' in MATS else 'green')
    for t in (-10, 10): c.hull((t, 11, 8.2), slab(1.6, 11, .6, .2), 'bark')
    c.tube([(-8, 21, 0), (-6, 29, 0), (6, 29, 0), (8, 21, 0)], [1.5], 'bark'); c.tube([(6, 28, 2), (0, 18, 10)], [.8], 'scarf'); c.hull((0, 11, 11), slab(5, 6.4, .8, .3), 'paper')
    stand(s, done(c), x, y, 3, shadow=.3)


def stove():
    """The hearth burns, and nobody is cooking."""
    s = galley(); stand(s, part('hearth'), 312, 396, 3); s.glow(318, 330, 380, 280, 'ff9848', .45); big(s, riva('away'), 470, 392, 3, True); big(s, tau(draw=hero.draw_brush), 120, 392, 3); bag(s, 580, 400); dark(s, 358, 400, .14); return s


def mended():
    """All the chairs are glued and all the pans are clean, and there is one more screw to turn."""
    s = galley(320)
    for i, x in enumerate((214, 258, 306, 350)):                                      # the pans
        r = 17 - 2 * i; s.a[64:70, x - 2:x + 2] = hx('241c2c'); yy, xx = grid(); s.a[(np.abs(xx - x) < 4) & (yy > 68) & (yy < 104)] = hx('5c4c54'); d = np.hypot(xx - x, yy - 104 - r); s.a[d < r + 2] = hx('2c2030'); s.a[d < r] = hx('e0a050'); s.a[np.hypot(xx - x - 5, yy - 98 - r) < r * .4] = hx('fff0b0')
    s.a[60:64, 190:374] = hx('d8a868'); s.a = s.a.astype(np.float32); c = Canvas(90, 100, 45, 6, yaw=-28, pitch=10)
    for x in (-13, 13):
        for z in (-11, 11): c.tube([(x, 0, z), (x * .96, 27, z * .96)], [2.6, 2.2], 'wood')
    c.hull((0, 29, 0), slab(17, 2.2, 15, 1), 'wood'); c.tube([(-13, 10, 11), (13, 10, 11)], [1.5], 'wood'); c.tube([(13, 10, -11), (13, 10, 11)], [1.5], 'wood')
    for z in (-11, 11): c.tube([(14, 28, z), (19, 66, z)], [2.4, 2], 'wood')
    for k in range(3): c.tube([(16 + 1.6 * k, 42 + 10 * k, -11), (16 + 1.6 * k, 42 + 10 * k, 11)], [2], 'wood')
    im = done(c); stand(s, im, 384, 392, 3); stand(s, part('bunks'), 570, 384, 2); bag(s, 505, 400); s.glow(330, 220, 620, 460, 'ffc880', .10); big(s, riva('sit'), 262, 392, 3); big(s, tau(draw=hero.draw_brush), 92, 392, 3); dark(s, 358, 400, .14); return s


def bunk():
    """It has brought its suitcase and a nightcap."""
    s = galley(330); stand(s, part('bunks'), 340, 392, 3); im, ox, oy = figure('hopper', 'idle', 0); stand(s, (im, ox, oy), 354, 318, 1); stand(s, figure('hopper', 'idle', 0), 354, 318, 1)
    yy, xx = grid(); cap = (yy > 238) & (yy < 260) & (np.abs(xx - 338 + (260 - yy) * .4) < (yy - 238) * .62); s.a[cap] = hx('5868b8'); s.a[(yy >= 258) & (yy < 264) & (np.abs(xx - 338) < 15)] = hx('f4f0f8'); s.a[np.hypot(xx - 328, yy - 238) < 5] = hx('f4f0f8')
    stand(s, luggage(1), 482, 392, 1, shadow=.3); s.glow(340, 260, 420, 320, 'ffd890', .2); big(s, riva('away'), 142, 392, 3); big(s, tau(), 566, 392, 3, True); dark(s, 358, 400, .14); return s


ALL = ('home', 'inspector', 'number', 'suit', 'suitcases', 'grey', 'thirteen', 'rollout', 'plan', 'footprint', 'bucket', 'red', 'owners', 'sandwich', 'page', 'stove', 'mended', 'bunk')
