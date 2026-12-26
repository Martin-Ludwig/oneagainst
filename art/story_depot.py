"""Key scenes of the fifth act, painted by art/concept/arc5.py and meant as drafts for its stills.

One thing leads through all of them: in the Depot nothing has colour but the end of the red cloth, until something goes home."""
import numpy as np
import emil, hero, partner, ship
from clock import disc as plate_, drum
from depot import STORE
from raster import Canvas, rot, slab
from scene import noise, ramp
from stage import *
from story import NIGHT, big, dark, place, riva
from story_case import INK, chair, folk, sheet
from story_home import bowl_, her, pot, seat, steam, tau
from story_low import grid, pool, sky, soften, stand
import story_home

MATS = story_home.MATS | STORE
EF = emil.frames()
patch = lambda pose='rest', i=1: tau(pose, i, hero.draw_patch)
sewn = lambda pose='rest', i=1: tau(pose, i, hero.draw_sewn)
small = lambda anim='idle', i=0: (emil.draw(EF[anim][i])[0], emil.OX, emil.H - emil.OY)
RED = ('6c1428', 'a82434', 'dc3c3c', 'f87858')
GREYS = (('4c586c', '7c8a9e', 'b4c0cc'), ('58606c', '8c929c', 'c4c8cc'), ('3c4a60', '66788e', '9cb0c0'), ('686460', '9a948c', 'ccc4b8'))


def done(c): return c.finish(MATS, front=1)[0], c.ox, c.h - c.oy


def rect(s, x0, y0, x1, y1, c): s.a[max(int(y0), 0) // 2 * 2:max(int(y1), 0) // 2 * 2, max(int(x0), 0) // 2 * 2:max(int(x1), 0) // 2 * 2] = hx(c)


def mist():
    """Nothing but haze, a little lighter where the eye should go."""
    s = Stage(); yy, xx = grid(); n = noise(480, 640, 120, 3, 4); s.a[:] = ramp(np.round((.15 + yy / 560 + (n - .5) * .3) * 14) / 14, [(0, 'a4b0c4'), (.5, 'ccd4e0'), (1, 'e4e8ec')]); return s


def shelf(s, x0, y0, x1, y1, cell=62, tall=70, seed=1, haze=0., tones=GREYS, skip=()):
    """A row of shelves from the front: a crate in every cell, and on every crate a label that nobody has read."""
    r = np.random.default_rng(seed); before = s.a.copy(); rect(s, x0, y0, x1, y1, '1c2438')
    for j, y in enumerate(range(y0, y1, tall)):
        for i, x in enumerate(range(x0, x1, cell)):
            w, h, (lo, mid, hi) = cell * r.uniform(.60, .82), tall * r.uniform(.45, .74), tones[int(r.integers(len(tones)))]; a, b = x + (cell - w) / 2 + 2, y + tall - 8 - h
            if (i, j) in skip or r.random() < .06: continue
            rect(s, a, b, a + w, y + tall - 8, lo); rect(s, a, b, a + w - 4, y + tall - 12, mid); rect(s, a, b, a + w - 4, b + 4, hi)
            for q in np.arange(b + 16, y + tall - 14, 16): rect(s, a, q, a + w - 4, q + 2, lo)
            for e in (a + 2, a + w - 10): rect(s, e, b + 6, e + 2, b + 8, hi); rect(s, e, y + tall - 18, e + 2, y + tall - 16, lo)
            m, v = a + w / 2, b + h * .5; rect(s, m - 10, v - 7, m + 10, v + 7, 'f0ece0'); rect(s, m - 7, v - 4, m + 7, v - 2, '7c8498'); rect(s, m - 7, v + 1, m + 3, v + 3, '7c8498')
    for y in range(y0, y1 + 1, tall): rect(s, x0 - 4, y - 8, x1 + 4, y, '8492a8'); rect(s, x0 - 4, y - 8, x1 + 4, y - 6, 'c8d2dc'); rect(s, x0 - 4, y, x1 + 4, y + 4, '2c3450')
    for x in range(x0, x1 + 1, cell * 2): rect(s, x - 4, y0 - 8, x + 4, y1, '6c7a90'); rect(s, x - 4, y0 - 8, x - 2, y1, 'b0bccc')
    s.a = (s.a * (1 - haze) + mist().a * haze).astype(np.float32) if haze else s.a.astype(np.float32); out = np.ones(s.a.shape[:2], bool); out[max(y0 - 10, 0):y1 + 4, max(x0 - 6, 0):x1 + 6] = False; s.a[out] = before[out]; return s


def cloth(s, points, w=13):
    """The red cloth along a line of points: folds, and a dark edge below."""
    T = np.linspace(0, 1, 420); P = np.array(points, float); k = np.linspace(0, 1, len(P)); line = np.stack([np.interp(T, k, P[:, i]) for i in (0, 1)], 1); q = 41; pad = np.pad(line, ((q // 2,) * 2, (0, 0)), 'edge'); line = np.stack([np.convolve(pad[:, i], np.ones(q) / q, 'valid') for i in (0, 1)], 1)
    for i, (x, y) in enumerate(line):
        half = (w[0] + (w[1] - w[0]) * T[i] if isinstance(w, tuple) else w) * (1 + .16 * np.sin(T[i] * 21)); fold = .5 + .5 * np.sin(T[i] * 27)
        for v in np.arange(-half, half, 2): z = (v + half) / (2 * half); rect(s, x, y + v, x + 4, y + v + 2, RED[int(np.clip((1 - z) * 4 * (.62 + .5 * fold), 0, 3))])


def slab_door(c):
    """A steel door as high as a house, its frame full of rivets, and the slot of an office in it."""
    c.hull((0, 62, -4), slab(50, 64, 5), 'shelf'); c.hull((0, 60, 1), slab(40, 60, 3), 'slate')
    for y in (20, 60, 100): c.hull((0, y, 4.6), slab(40, 1.6, 1), 'shelf')
    for x in (-45, 45):
        for y in np.arange(6, 124, 10): c.blob((x, y, 2), 1.5, 'enamel')
    for x in (-34, 34):
        for y in (14, 26, 54, 66, 94, 106): c.blob((x, y, 5), 1.2, 'enamel')
    c.hull((27, 52, 5), slab(3.4, 8, 1), 'enamel'); c.tube([(27, 54, 7), (27, 54, 11), (18, 54, 11)], [1.8], 'enamel')
    c.hull((0, 34, 5.4), slab(17, 4, 1), 'enamel'); c.hull((0, 34, 6.6), slab(13.6, 1.3, .6), 'void')


def sign(c, y):
    """The missing piece of the hull. Whoever knows the ship knows the letters, too."""
    c.hull((0, y, 6), slab(19, 12.5, 1, 1.4), 'tape')
    for a in (-1, 1):
        for b in (-1, 1): c.blob((16.4 * a, y + 9.8 * b, 7.4), 1.3, 'brown')
    for x in (-11, 12): c.tube([(x, y + 12, 6.4), (x * .3, y + 21, 5)], [.7], 'brown')


def bag(s, x, y, k):
    """Her travel bag, packed as neatly as nobody else would."""
    c = Canvas(56, 50, 28, 5, yaw=-18, pitch=10); c.hull((0, 11, 0), slab(17, 10, 7, 3), 'teal'); c.hull((0, 21, 0), slab(16, 1.6, 6, 1), 'plum'); c.tube([(-6, 22, 0), (-5, 30, 0), (5, 30, 0), (6, 22, 0)], [1.5], 'bark')
    for q in (-9, 9): c.hull((q, 12, .4), slab(1.6, 10.4, 7.4, .6), 'bark'); c.blob((q, 15, 8.4), 1.7, 'brass')
    stand(s, done(c), x, y, k)


def mitt(c, at, T, k=1.):
    """One of her oven mitts, scorched at the tip and mended with her thread."""
    q = lambda *v: np.array(at, float) + T @ np.array(v, float) * k; c.tube([q(0, 0, 0), q(0, 9, 0), q(0, 20, 0)], [6.4 * k, 7.4 * k, 6 * k], 'check'); c.tube([q(5, 7, 1), q(11, 12, 2), q(12, 16, 2)], [3.4 * k, 3 * k], 'check'); c.tube([q(0, -3, 0), q(0, 2, 0)], [8 * k], 'pillow' if 'pillow' in MATS else 'white'); c.tube([q(-5, 17, 5), q(0, 21, 5), q(4, 17, 5)], [.8 * k], 'thread')


def spoon(c, at, T): q = lambda *v: np.array(at, float) + T @ np.array(v, float); c.tube([q(0, 0, 0), q(0, 17, 0)], [1.5, 1.2], 'enamel'); c.blob(q(0, 22, 0), (4, 5.4, 1.8), 'enamel', R=T)


# ---------------------------------------------------------------- the scenes

def door():
    """Nothing around it, no wall, no bell. A bit of red has been caught in the slot."""
    s = mist()
    for x0, y, h, k in ((-30, 262, 150, .74), (470, 262, 170, .72), (-60, 292, 210, .50), (540, 292, 230, .48)): shelf(s, x0, y - h, x0 + 180, y, 30 if k > .6 else 44, 34 if k > .6 else 48, int(h), k)
    yy, xx = grid(); m = yy > 288; t = (yy - 288) / 192; tile = ((xx - 320) / (40 + 160 * np.clip(t, 0, 1)) // 1 + (np.sqrt(np.clip(t, 0, 1)) * 7) // 1) % 2; s.a[m] = ramp(np.clip(.9 - t * .9 + .09 * tile, 0, 1), [(0, '5c687c'), (.6, '94a0b4'), (1, 'ccd4e0')])[m]
    c = Canvas(130, 150, 65, 6, yaw=-9, pitch=3); slab_door(c); sign(c, 84); ship.paint(c, 'NO', (-8.5, 89.5, 7.6), MATS['navy'][0][0], MATS['brown'][0][-1]) if 'navy' in MATS else None
    d = np.hypot((xx - 336) / 150, (yy - 334) / 20); s.a = np.where((d < 1)[..., None], s.a * .72, s.a).astype(np.float32); s.glow(336, 180, 520, 420, 'f8fbff', .35); s.sprite(*done(c), 336, 340, 2)
    cloth(s, ((330, 274), (326, 300), (316, 330), (270, 352), (214, 358)), (8, 12)); big(s, patch(), 176, 388, 3); dark(s, 366, 404, .14); return s


def letter():
    """Between Amber and Anvil sits somebody who has been filed under a name she no longer uses."""
    s = shelf(mist(), 20, 28, 640, 330, 124, 151, 11, .12, skip=((2, 0), (2, 1))); yy, xx = grid()
    m = (xx > 262) & (xx < 390) & (yy < 330) & (yy > 24); s.glow(330, 210, 420, 380, 'ffe8b8', .34)
    m = yy > 334; s.a[m] = ramp((yy - 334) / 100, [(0, '9ca8bc'), (1, '3c4860')])[m]
    for x, t in ((206, 'Amber'), (454, 'Anvil')): rect(s, x - 46, 176, x + 46, 202, 'f4f0e4'); rect(s, x - 46, 200, x + 46, 202, 'a8a090'); s.text(t, x, 184, INK, 2, None, True)
    rect(s, 296, 6, 364, 46, 'f4f0e4'); rect(s, 296, 44, 364, 46, 'a8a090'); s.text('A', 330, 12, INK, 4, None, True)
    bag(s, 418, 334, 2); big(s, her('sit', handL=(20, 42, -11), nod=-5), 330, 352, 3, True)
    filed(s, 372, 224)
    cloth(s, ((40, 398), (150, 382), (262, 392), (318, 380), (330, 352)), (16, 9)); big(s, patch('raise', 2), 96, 392, 3); dark(s, 368, 406, .14); return s


def lowest():
    """The last drawer goes open from the inside."""
    s = Stage(); s.a[:] = hx('241c30'); yy, xx = grid(); n = noise(480, 640, 60, 2, 9)
    for j, y in enumerate(range(-70, 340, 112)):                                                                # empty drawers all the way up, and no light in them
        for i, x in enumerate(range(-52, 640, 150)):
            if y > 220 and 150 < x < 420: continue
            rect(s, x + 4, y + 4, x + 146, y + 108, '4c5870'); rect(s, x + 4, y + 4, x + 146, y + 8, '8492a8'); rect(s, x + 14, y + 16, x + 136, y + 98, '141828'); rect(s, x + 14, y + 16, x + 136, y + 30, '0c1020'); rect(s, x + 58, y + 82, x + 92, y + 92, '3c465c')
    s.a *= (.86 + .3 * n)[..., None]; m = yy > 340; s.a[m] = ramp((yy - 340) / 110, [(0, '5c5468'), (1, '241c30')])[m]; s.a = s.a.astype(np.float32); s.glow(320, 250, 560, 420, 'ffc060', .5)
    rect(s, 150, 182, 490, 344, '3c2430'); rect(s, 160, 192, 480, 336, 'ffdc90'); s.glow(320, 270, 330, 180, 'fff0c0', .4); keep = s.a[340:].copy(); big(s, small('afraid'), 320, 402, 4); s.a[340:] = keep
    rect(s, 132, 300, 508, 392, '4c2c30'); rect(s, 136, 304, 504, 384, 'a86c40'); rect(s, 136, 304, 504, 312, 'f0c080'); rect(s, 152, 324, 488, 370, '8c5434'); rect(s, 156, 328, 484, 366, 'b87c48')
    for x in range(166, 480, 38): rect(s, x, 334 + x % 5 * 4, x + 22, 336 + x % 5 * 4, '9c6438')
    rect(s, 296, 336, 344, 356, '4c2c30'); rect(s, 298, 336, 342, 350, 'e8c050'); rect(s, 298, 336, 342, 340, 'fff0a0')
    for x in (142, 490):
        for y in (316, 372): rect(s, x, y, x + 6, y + 6, 'e8c050')
    dark(s, 384, 410, .16); return s


def boxes():
    """Three boxes, and every one of them can be ticked. The pen lies there and nobody takes it."""
    s = soften(place('drawer_home' if False else 'drawer', rays=.5), 4); s.a *= np.array([.78, .76, .84], np.float32); x0, y0, x1, y1 = 176, 20, 464, 346; s.glow(320, 180, 560, 460, 'ffe8b0', .3); sheet(s, x0, y0, x1, y1); mid = 320
    s.text('What does', mid, y0 + 24, INK, 3, None, True); s.text('the loser owe?', mid, y0 + 54, INK, 3, None, True); rect(s, x0 + 20, y0 + 90, x1 - 20, y0 + 92, '8c7c98')
    for j, t in enumerate(('Everything', 'A sea', 'A name')): y = y0 + 114 + 50 * j; rect(s, x0 + 34, y, x0 + 62, y + 28, INK); rect(s, x0 + 38, y + 4, x0 + 58, y + 24, 'fffcf0'); s.text(t, x0 + 80, y + 6, INK, 3, None)
    rect(s, x0 + 24, y1 - 44, x1 - 24, y1 - 42, 'a898a0'); s.text('The first form', mid, y1 - 32, 'a898a0', 2, None, True)
    big(s, patch(), 110, 392, 3); big(s, riva('away'), 44, 382, 3); big(s, small('stand'), 548, 392, 3); dark(s, 366, 404, .14); return s


def filed(s, x, y):
    """The label on her ponytail, on a turquoise thread."""
    for i in range(3): rect(s, x + 7 * i, y + 7 * i, x + 7 * i + 6, y + 7 * i + 2, '34b0a8')
    rect(s, x + 12, y + 16, x + 48, y + 40, 'f4f0e4'); rect(s, x + 12, y + 38, x + 48, y + 40, 'a8a090'); s.text('A', x + 30, y + 21, INK, 2, None, True)


def spoons():
    """They were in her glove the whole time."""
    s = soften(place('drawer', rays=.9), 4); s.glow(330, 190, 520, 420, 'ffe8b0', .34); big(s, patch(), 148, 392, 4); big(s, her('away'), 500, 392, 4, True)
    filed(s, 566, 218)
    c = Canvas(120, 120, 60, 60, yaw=0, pitch=0); mitt(c, (-7, 14, 0), rot('z', 158)); mitt(c, (9, 16, 5), rot('z', -166)); im = done(c); s.sprite(*im, 322, 190, 3)
    c = Canvas(120, 90, 60, 45, yaw=0, pitch=0); spoon(c, (-14, 8, 0), rot('z', 148)); spoon(c, (17, 2, 0), rot('z', -128)); s.sprite(*done(c), 322, 286, 3)
    for x, y in ((280, 232), (292, 244), (352, 238), (364, 252)): rect(s, x, y, x + 2, y + 14, 'f4f8ff')
    dark(s, 364, 402, .14); return s


def forest():
    """An old ship remembers that it was one, and takes its whole forest along."""
    s = sky(-30); yy, xx = grid(); y0 = 196; m = yy > y0; w = np.sin(xx / 23 + 3 * np.sin(yy / 17)) * .5 + np.sin(yy / 5 + xx / 60) * .5; n = noise(480, 640, 50, 3, 6); t = np.clip((yy - y0) / 200, 0, 1)
    sea = ramp(np.clip(.95 - .7 * t + (n - .5) * .35 + .06 * w, 0, 1), [(0, '14486c'), (.35, '1c7c9c'), (.65, '3cb0b8'), (.88, 'a0e4d0'), (1, 'fce8b8')]); s.a[m] = sea[m]; r = np.random.default_rng(5)
    for _ in range(130): y = y0 + 170 * r.random() ** 1.5; q = (4 + 26 * (y - y0) / 170) * r.uniform(.5, 1.2); x = r.uniform(0, 640); rect(s, x, y, x + q, y + 2, 'e8fcf0' if r.random() < .5 else '8ce0d4')
    s.a = s.a.astype(np.float32)
    def tree(x, y, k, seed):
        r = np.random.default_rng(seed); c = Canvas(70, 100, 35, 6, yaw=20, pitch=8); c.tube([(0, 0, 0), (1.5, 22, 0), (0, 44, 1)], [4.4, 3], 'bark')
        for _ in range(10): c.blob(((r.random() - .5) * 26, 48 + r.uniform(-9, 20), (r.random() - .5) * 20), r.uniform(7, 11), 'leaf')
        return done(c), x, y, k
    c = Canvas(300, 120, 150, 26, yaw=0, pitch=9)                                                              # his hull: the forest was always its deck
    for q in np.linspace(0, 1, 30):
        x = -128 + 256 * q; wide = 34 * (1 - abs(2 * q - 1) ** 3.4) + 3; lift = 15 * abs(2 * q - 1) ** 3; c.hull((x, 4 + lift, 0), slab(5, 15, wide, 2), 'bark' if int(q * 30) % 2 else 'wood'); c.hull((x, 20 + lift, 0), slab(5, 2.4, wide + 1, .6), 'leaf', new=int(q * 30) % 4 == 0)
    for x in np.linspace(-96, 96, 7): c.blob((x, 8, 33 - abs(x) * .06), (4, 4, 2), 'brass' if 'brass' in MATS else 'tape'); c.blob((x, 8, 35 - abs(x) * .06), (2.4, 2.4, 1.4), 'void')
    hull = done(c); s.glow(330, 150, 620, 330, 'fff0c0', .22)
    sh = np.clip(1.25 - np.hypot((xx - 330) / 290, (yy - 304) / 46), 0, .42)[..., None]; s.a = (s.a * (1 - np.round(sh * 8) / 8)).astype(np.float32)
    for q in (tree(130, 232, 2, 3), tree(226, 214, 2, 5), tree(330, 210, 2, 8), tree(436, 216, 2, 9), tree(530, 232, 2, 12)): stand(s, *q)
    s.sprite(*hull, 330, 262, 2)
    big(s, figure('oldstag', 'idle', 0), 322, 236, 1)
    for q in (tree(176, 240, 1, 13), tree(392, 238, 1, 15), tree(270, 240, 1, 25), tree(478, 240, 1, 35)): stand(s, *q)
    for x, y, k, lean in ((70, 340, 2, 4), (560, 372, 3, -5)):                                                 # and the boats rise, by more than a finger this time
        c = Canvas(80, 70, 40, 8, yaw=22, pitch=12)
        for q in np.linspace(0, 1, 12): c.hull((-22 + 44 * q, 4 + 5 * abs(2 * q - 1) ** 2, 0), slab(2.2, 5, 9 * (1 - abs(2 * q - 1) ** 3) + 1.4, 1), 'wood' if int(q * 12) % 3 else 'white')
        c.tube([(0, 6, 0), (lean * .4, 46, 0)], [1.3], 'bark'); c.poly([(1, 44, 0), (18, 14, 0), (1, 12, 0)], 'paper'); stand(s, done(c), x, y, k)
    for x0, y1, half in ((330, 306, 262), (70, 340, 52), (560, 374, 74)):                                      # foam where they touch the water
        for x in range(x0 - half, x0 + half, 4): y = y1 + int(3 * np.sin(x / 9.)) - int(16 * abs((x - x0) / half) ** 4); rect(s, x, y, x + 4, y + 4, 'f0fff8'); rect(s, x, y + 6, x + 4, y + 8, '8cd8d0')
    dark(s, 376, 408, .16); return s


def feast():
    """The table can be pulled out, and it can be pulled out surprisingly far."""
    s = Stage(); yy, xx = grid(); n = noise(480, 640, 90, 3, 5)[..., None]; s.a[:] = ramp(yy / 330, [(0, '3c3050'), (.5, '6c4c64'), (1, '8c6068')]) * (.88 + .24 * n)
    for x in range(-10, 660, 92): rect(s, x, 0, x + 6, 250, '4c3448'); rect(s, x + 6, 0, x + 8, 250, 'a07078')
    for y in (30, 226): rect(s, 0, y, 640, y + 6, '4c3448'); rect(s, 0, y + 6, 640, y + 8, 'a87880')
    x0 = 320; d = np.hypot(xx - x0, yy - 118); s.a[d < 74] = hx('4c3448'); s.a[d < 68] = hx('d8a860'); s.a[d < 58] = hx('4c3448'); m = d < 54; s.a[m] = ramp((yy - 64) / 108, [(0, '1c2050'), (1, '4c5494')])[m]; r = np.random.default_rng(3)
    for _ in range(26): a, q = r.uniform(0, 6.28), 50 * np.sqrt(r.random()); rect(s, x0 + q * np.cos(a), 118 + q * np.sin(a), x0 + q * np.cos(a) + 2, 120 + q * np.sin(a), 'fff8e0')
    rect(s, 252, 184, 388, 194, 'c08c5c'); rect(s, 252, 184, 388, 186, 'f0c890'); rect(s, 340, 178, 370, 184, 'e8eef4'); rect(s, 340, 182, 370, 184, '94a0b4')                    # a strip of silver lies on the sill
    for i in range(26):                                                                                        # lamps on a string
        x = i * 26; y = 46 + 22 * np.sin(np.pi * (x % 320) / 320); rect(s, x, y, x + 26, y + 2, '2c2038')
        if i % 2: rect(s, x + 8, y, x + 16, y + 10, ('ffd870', 'ff9c74', '8ce0c8')[i % 3]); s.glow(x + 12, y + 6, 70, 70, 'ffd890', .3)
    m = yy > 250; s.a[m] = ramp((yy - 250) / 170, [(0, '8c5c50'), (1, '3c2438')])[m]; s.a = s.a.astype(np.float32); s.glow(320, 230, 760, 300, 'ffc070', .22)
    c = Canvas(90, 130, 45, 8, yaw=0, pitch=6); c.hull((0, 3, 0), slab(18, 1.4, 14), 'white')                                              # as large as he is, made of dough
    for z in (-1, 1): c.tube([(4 * z, 5, 0), (3.6 * z, 20, 0)], [4.4, 4], 'crust'); c.tube([(8 * z, 38, 0), (15 * z, 30, 3), (17 * z, 20, 5)], [3.8, 3.2], 'crust')
    c.blob((0, 31, 0), (10, 13, 7), 'crust'); c.blob((0, 55, 0), (11, 11, 10), 'crust')
    for a in np.linspace(-.35, 3.5, 9): c.blob((11 * np.cos(a), 59 + 9 * np.sin(a), 1), 6, 'bark')                       # chocolate
    for x in (-3.4, 3.4): c.blob((x, 54, 11), 1.5, 'void')
    for a in np.linspace(.2, 2.94, 7): c.blob((11 * np.cos(a), 43.6 - 2.4 * np.sin(a), 8 * np.sin(a)), 2.7, 'fruit')
    for y in (36, 30, 24): c.blob((9, y, 8), 2.6, 'fruit')
    cake = done(c); back = (('mother', 1), ('nightmayor', 1), ('oldstag', 1), ('quarryking', 1), ('puddle', 1), ('inspector', 1), ('magpie', 1))
    for (name, k), x in zip(back, (40, 214, 548, 478, 430, 268, 592)): big(s, figure(name, 'idle', 0), x, 292 if name in ('mother', 'oldstag', 'quarryking') else 300, k, x < 320)
    
    for x0, x1, y in ((30, 610, 322),):                                                                        # the long table
        t = (yy >= y) & (yy < y + 30) & (xx > x0 + (y + 30 - yy) * .5) & (xx < x1 - (y + 30 - yy) * .5); s.a[t] = ramp((yy - y) / 30, [(0, 'fcdca0'), (.3, 'd89c60'), (1, 'a86c44')])[t]; rect(s, x0, y + 30, x1, y + 38, '5c3440')
        for x in range(x0 + 60, x1, 92): rect(s, x, y + 2, x + 2, y + 30, 'a86c44')
        for x in (x0 + 14, 214, 420, x1 - 24): rect(s, x, y + 38, x + 10, y + 82, '4c2c3c')
    s.sprite(*cake, 120, 342, 2)
    for i, x in enumerate(range(182, 600, 58)):
        rect(s, x, 330, x + 22, 336, 'f8f4ec'); rect(s, x + 4, 336, x + 18, 340, 'c0b8c8'); rect(s, x + 4, 328, x + 18, 332, ('f0a050', 'e86c50', '8cc068')[i % 3])
    for x in (214, 220, 232, 456, 464): rect(s, x, 342 - x % 3 * 2, x + 6, 346 - x % 3 * 2, 'c08c50')                                                # his buttons
    big(s, sewn(), 262, 392, 2); big(s, her('rest'), 372, 392, 2, True); big(s, small('idle'), 318, 402, 2); big(s, figure('hopper', 'idle', 0), 520, 392, 1); big(s, figure('hopper', 'idle', 2), 186, 396, 1, True); dark(s, 380, 410, .16); return s


ALL = ('door', 'letter', 'lowest', 'boxes', 'spoons', 'forest', 'feast')
