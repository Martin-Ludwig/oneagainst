"""Concept drawings of the ninth act (SPOILER for Martin): python3 art/concept/marrow.py <folder> [picture ...]"""
import os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bay
from bay import BAY
from raster import Canvas, rot, slab
from scene import noise, ramp
from stage import *
from august import line_up
from story_low import grid
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/bay'


def strokes(s, y0, y1, x0, x1, n, seed, col='4c4454', k=.7):
    """Ink that a pen has drawn: a line that swells, thins out and stops."""
    r = np.random.default_rng(seed)
    for i in range(n):
        y = y0 + (y1 - y0) * ((i + r.random() * .6) / n) ** 1.5; L = r.uniform(24, 70) * (.5 + (y - y0) / (y1 - y0)); x = r.uniform(x0, x1); a = 1.5 + 2.4 * (y - y0) / (y1 - y0)
        for q in np.arange(0, L, 2):
            t = q / L; v = y - a * np.abs(np.sin(t * np.pi * 2.)) * 2; w = 4 if .3 < t < .6 and a > 2.6 else 2; X, Y = int(x + q) // 2 * 2, int(v) // 2 * 2
            if x0 <= X < x1: s.a[Y:Y + w // 2 * 2 if w > 2 else Y + 2, X:X + 2] = s.a[Y:Y + w // 2 * 2 if w > 2 else Y + 2, X:X + 2] * (1 - k) + hx(col) * k


def colour():
    """The new colour on a piece of the town, next to the beach that nobody has painted yet."""
    import hero, partner
    s = Stage(); yy, xx = grid(); g, f, n = noise(480, 640, 3, 2, 1), noise(480, 640, 40, 3, 2), noise(480, 640, 120, 3, 3); s.a[:] = (hx('fbf6ea') * (.955 + .05 * g + .03 * f)[..., None])
    edge = 300 + 34 * (noise(480, 640, 26, 3, 5) - .5) * 2 + 10 * np.sin(yy / 5.) * (noise(480, 640, 9, 2, 6) > .5); sky = (xx > edge + (yy - 100) * -.25) & (yy < 300); wash = clamp_(.30 + (n - .5) * .6 + (yy - 60) / 520 + .08 * np.sin((yy + 14 * f) / 4.)); s.a[sky] = ramp(wash, [(0, '765f76'), (.4, '988694'), (.7, 'b4a8ac'), (1, 'd4ccc8')])[sky]; sheen = sky & (np.sin((yy + 26 * f + xx * .10) / 13.) > .80); s.a[sheen] = s.a[sheen] * .45 + hx('b4cca8') * .55                                  # the sky is painted as far as the brush got
    rim = sky & ~np.roll(sky, 4, 1); s.a[rim] = hx('6c5a6c'); s.a = s.a.astype(np.float32)
    for x, y, r in ((64, 74, 24),): d = np.hypot(xx - x, yy - y); s.a[np.abs(d - r) < 1.4] = hx('5c5464'); [s.a.__setitem__((np.abs(np.sin(a) * (xx - x) - np.cos(a) * (yy - y)) < 1.2) & (np.cos(a) * (xx - x) + np.sin(a) * (yy - y) > r + 7) & (d < r + 15 + 5 * (i % 2)), hx('5c5464')) for i, a in enumerate(np.arange(12) * .5236)]      # a sun as a child would draw it
    for cx, cy, w in ((246, 52, 38), (112, 146, 28)):
        d = np.minimum.reduce([np.hypot((xx - cx - a * w), (yy - cy + b * w)) / (c * w) for a, b, c in ((-.7, 0, .36), (-.2, .26, .46), (.36, .16, .42), (.8, -.02, .3))]); m = (np.abs(d - 1) < 1.5 / (w * .4)) & (yy < cy + 4); s.a[m] = hx('5c5464'); s.a[(np.abs(yy - cy - 5) < 1.2) & (np.abs(xx - cx) < w)] = hx('5c5464')
    s.a[(np.abs(yy - 214) < 1.2) & (xx < 330)] = hx('5c5464'); strokes(s, 222, 296, 0, 318, 30, 4)
    sand = yy > 292 + 8 * np.sin(xx / 90.) + 6 * (f - .5); s.a[sand] = (ramp(np.clip((yy - 292) / 130, 0, 1), [(0, 'f4ead4'), (1, 'e8d8bc')]) * (.95 + .08 * g)[..., None])[sand]; s.a[sand & ~np.roll(sand, 2, 0)] = hx('6c6068'); r = np.random.default_rng(7)
    for _ in range(170): x, y = int(r.uniform(0, 640)) // 2 * 2, int(r.uniform(304, 420)) // 2 * 2; s.a[y:y + 2, x:x + 2 * int(r.integers(1, 3))] = hx('9c8c88')
    for i in range(16): x, y = int(20 + i * 13), int(340 + 14 * np.sin(i * .5)); [s.a.__setitem__((slice(y + 2 * j, y + 2 * j + 2), slice(x + 2 * j, x + 2 * j + 2)), hx('b4a49c')) for j in range(5)]                       # hatching instead of a shadow
    s.a = s.a.astype(np.float32); M = BAY | {}
    c = Canvas(70, 130, 35, 6, yaw=10, pitch=6); c.hull((0, 45, 0), [((0, 1, 0), 45), ((0, -1, 0), 45)] + [((np.cos(a), .10, np.sin(a)), 12) for a in np.arange(16) * .3927], 'paper'); c.hull((0, 9, 0), [((0, 1, 0), 10), ((0, -1, 0), 9)] + [((np.cos(a), .10, np.sin(a)), 15.7) for a in np.arange(16) * .3927], 'almost'); bay.drips(c, -9, 9, 24, 12, 3, 5, 4)                                 # the lighthouse: painted as far as he got today
    c.hull((0, 92, 0), bay.drum(1.4, 11, 16), 'paper'); c.hull((0, 98, 0), bay.drum(5, 6, 10), 'paper'); c.hull((0, 107, 0), bay.drum(4, 8, 12, 1), 'paper'); [c.tube([(10 * np.cos(a), 93, 10 * np.sin(a)), (10 * np.cos(a), 99, 10 * np.sin(a))], [.5], 'ink') for a in np.arange(8) * .785]; [c.hull((x, y, 11 - y * .06), slab(1.6, 2.4, .5), 'ink') for x, y in ((0, 40), (2, 66))]; bay.ladder(c, (13, 0, 15), (6, 34, 10)); s.sprite(c.finish(M, front=1)[0], 35, 124, 196, 300, 2)
    c = Canvas(250, 190, 100, 10, yaw=-20, pitch=10)                                                                     # the town on its steps
    for x, y, z, w, h, d, m, rf, sd, fl in ((66, 62, -60, 13, 13, 9, 'pale', 'almost', 7, 2), (98, 58, -62, 12, 16, 9, 'deep', 'almost', 3, 3), (30, 50, -52, 14, 12, 9, 'almost', 'deep', 12, 2), (124, 40, -50, 14, 16, 10, 'almost', 'deep', 5, 3), (62, 28, -30, 15, 14, 10, 'deep', 'pale', 6, 2), (96, 24, -28, 14, 17, 10, 'pale', 'deep', 9, 3), (26, 18, -18, 14, 13, 10, 'pale', 'almost', 4, 2), (52, 0, 4, 16, 14, 10, 'almost', 'deep', 2, 2), (90, 0, 6, 16, 16, 10, 'pale', 'almost', 1, 2), (126, 0, 4, 15, 18, 10, 'deep', 'pale', 8, 3)): bay.casa(c, x, y, z, w, h, d, m, rf, sd, fl); y and c.hull((x, y / 2, z - 2), slab(w + 1, y / 2, d + 4), 'deep')
    bay.ladder(c, (74, 0, 20), (71, 30, 15)); bay.bucket(c, 82, 0, 24, 1.1); bay.bucket(c, 34, 0, 20, .9); c.tube([(37, 22, 15), (60, 17, 19), (75, 24, 17)], [.4], 'rope'); [c.poly([(x, y, 18), (x + 5, y - .6, 18), (x + 5, y - 8, 18.6), (x, y - 7, 18.6)], m, normal=(0, .2, 1)) for x, y, m in ((42, 20.4, 'pale'), (50, 19, 'almost'), (59, 17.6, 'pale'), (66, 19.4, 'paper'))]
    for x, y, z in ((74, 28, 17.6), (107, 32, 18)): c.tube([(x, y + 14, z - 2), (x, y + 14, z + 5)], [.6], 'ink'); c.hull((x, y + 10, z + 5), slab(1.8, 2.6, 1.8), 'lit')
    s.sprite(c.finish(M, front=1)[0], 100, 180, 312, 318, 2)
    for x, y in ((398, 254), (470, 232), (556, 250), (610, 170)): s.glow(x, y, 80, 70, 'ffb860', .20)
    town = (yy > 310) & (xx > 330 + (yy - 310) * -.5 + 16 * (f - .5) * 2); t = ((xx + (yy // 12 % 2) * 14) % 28 < 2) | (yy % 12 < 2); s.a[town & (yy > 324)] = (ramp(np.clip((yy - 320) / 90, 0, 1), [(0, 'a79fa0'), (.4, '92808e'), (1, '765f76')]) * (.9 + .16 * g - .16 * t)[..., None])[town & (yy > 324)]; m = town & (yy > 324) & (noise(480, 640, 34, 3, 21) > .60); s.a[m] = s.a[m] * .6 + hx('b4cca8') * .36; s.a = s.a.astype(np.float32)                                     # the paint ends in the sand
    import neighbor
    s.sprite(partner.draw_vest(partner.frames()['idle'][1])[0], partner.OX, partner.H - partner.OY, 250, 386, 2, shadow=.22); s.sprite(hero.draw_knit(hero.frames()['idle'][1])[0], hero.OX, hero.H - hero.OY, 336, 394, 2, shadow=.22)
    s.a[424:] = hx('181420')
    for i, (name, r) in enumerate((('Almost', bay.ALMOST), ('Deep', bay.DEEP), ('Pale', bay.PALE), ('Paper', bay.PAPER))):
        x0 = 20 + 156 * i; [s.a.__setitem__((slice(446, 470), slice(x0 + 22 * j, x0 + 22 * j + 22)), np.array(c) / 255) for j, c in enumerate(r)]; s.text(name, x0, 430, 'f0ecd8', 1)
    s.a = s.a.astype(np.float32); s.save(f'{OUT}/farbe-almost.png', 2)


def of(name, an='idle', i=1, F=None, **kw):
    m = __import__(name); return m.draw((F or m.frames())[an][i] | kw)[0], m.OX, m.H - m.OY


FOES = [('Drip', 'drip', {}), ('Raincoat', 'raincoat', {}), ('in town', 'raincoat', dict(town=1)), ('Paint Pot', 'paintpot', {}), ('Fullest Paint Pot', 'paintpot', dict(full=1.))]
BACK = 'e8dfcc'


def figures(): line_up(f'{OUT}/figuren.png', [[(t, of(n, **kw)) for t, n, kw in FOES]], back=BACK, width=1500)
def moves(): line_up(f'{OUT}/bewegungen.png', [[(f'{t} {a}', of(n, a, i, **kw)) for a, i in (('idle', 3), ('wind', 3), ('slash', 0), ('raise', 3), ('hurt', 0), ('down', 3))] for t, n, kw in FOES if t != 'in town'], back=BACK, width=1900)


def painter(): line_up(f'{OUT}/maler.png', [[('dry', of('lightpainter')), ('paints itself', of('lightpainter', 'coat', 2)), ('wet', of('lightpainter', wet=1.)), ('half dry', of('lightpainter', wet=.5))], [('charges', of('lightpainter', 'wind', 3)), ('dabs', of('lightpainter', 'slash', 0)), ('is hit', of('lightpainter', 'hurt', 0, wet=.7)), ('is done', of('lightpainter', 'down', 3))]], back=BACK, width=1500)


def bearer(): b = lambda *a, **k: of('flagbearer', *a, **k); line_up(f'{OUT}/fahne.png', [[('up', b()), ('falls', b('drop', 0)), ('down', b('drop', 2)), ('pulls it up', b('pull', 3))], [('charges', b('wind', 3)), ('salutes', b('salute', 2)), ('is hit', b('hurt', 0)), ('at the end', b(pink=1))]], back=BACK, width=1900)
def whale(): b = lambda *a, **k: of('oldblue', *a, **k); line_up(f'{OUT}/oldblue.png', [[('Old Blue', b()), ('below two thirds', b(size=.8)), ('below one third', b(size=.62))], [('charges', b('wind', 3)), ('very wide', b('raise', 3)), ('is calm', b('down', 3))]], back='b0a4a8', width=1900)


def shapes(): line_up(f'{OUT}/silhouetten.png', [[('Drip', of('drip')), ('Raincoat', of('raincoat')), ('Paint Pot', of('paintpot')), ('The Painter', of('lightpainter'))], [('The Flag Bearer', of('flagbearer')), ('Old Blue', of('oldblue'))]], back=BACK, black=True, width=1500)


def clamp_(v): return np.clip(v, 0, 1)


JOBS = dict(colour=colour, figures=figures, moves=moves, painter=painter, bearer=bearer, shapes=shapes, whale=whale)


def run(n): JOBS[n]()


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    with ProcessPoolExecutor(4) as ex: list(ex.map(run, sys.argv[2:] or [*JOBS]))
