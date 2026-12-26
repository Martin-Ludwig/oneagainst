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


def runny(im, seed=4):
    """Fresh paint has run over the head and the shoulders of whoever stands in town on the wet road."""
    im = im.copy(); h, w = im.shape[:2]; seen = im[..., 3] > 127; r = np.random.default_rng(seed); top = np.where(seen.any(0), seen.argmax(0), h); depth = h * (.07 + .08 * noise(1, w, 7, 2, seed)[0])
    for x in range(2, w, 5): depth[x:x + 2] += r.uniform(0, h * .11)
    y = np.arange(h)[:, None] - top[None]; m = seen & (y < depth) & (im[..., :3].max(-1) > 70); tone = np.array([hx('d6ded0'), hx('a899a6'), hx('806a82')])[np.clip((y > 2).astype(int) + (y > depth - 3), 0, 2)]; im[m, :3] = (tone[m] * (.55 + .7 * im[m, :3].mean(-1, keepdims=True) / 255) * 255).clip(0, 255); return im


def knee(s, q, x, y, deep=13):
    """The hard road at the beach: the water, still only ink, reaches the knees. Everybody sinks a little and has lines around the legs."""
    im, ox, oy = q; im = im.copy(); h, w = im.shape[:2]; Y, X = np.mgrid[:h, :w]; im[Y > oy - deep + 1.2 * np.sin(X / 4.), 3] = 0; legs = np.nonzero((im[..., 3] > 127)[int(oy - deep - 3)])[0]; a, b = legs.min(), legs.max(); s.sprite(im, ox, oy, x, y + deep, 2)
    c, half = x + (a + b) / 2 * 2 - ox * 2, (b - a) + 6; yy, xx = np.mgrid[0:240, 0:320] * 2.; y0 = y - deep
    for k, col, al in ((1., '4c404c', .95), (1.35, '6c6068', .7), (1.8, '8c8086', .5)):
        d = np.hypot((xx - c) / (half * k), (yy - y0 - 1) / (7 * k)); m = (np.abs(d - 1) < .16 / k) & ((yy > y0) | (k > 1) & (np.abs(xx - c) > half)) & (np.sin(xx / 7 + k * 9) > -.75); m = np.kron(m, np.ones((2, 2))) > 0; s.a[m] = s.a[m] * (1 - al) + hx(col) * al


def fight(place_, foe, hard=False, blue=None):
    """A fight on one of the two roads: shallow or deep, dry or wet. For the last fight blue is the line at which the wave stands."""
    import story
    from august import her, hero_
    from stage import ASSETS
    swap = {('beach', True): ('beach_ground', 'beach_deep_ground'), ('town', True): ('town_ground', 'town_wet_ground')}.get((place_, hard)); keep = story.Stage.layer
    if swap: story.Stage.layer = lambda s, name, *a, **k: keep(s, swap[1] if name == swap[0] else name, *a, **k)
    s = story.place(place_, sky=(1, 1, 1), land=(1, 1, 1), rays=.28); story.Stage.layer = keep
    if blue is not None:
        t = story.place(place_, sky=(1, 1, 1), land=(1, 1, 1), rays=0., far='skies_blue_far'); w = story.place(place_, sky=(1, 1, 1), land=(1, 1, 1), rays=0., show=lambda x, k: False, far='skies_blue_far'); same = (np.abs(t.a - w.a).max(-1) < .01) & (np.arange(480)[:, None] < 226); t.a = np.where(same[..., None], t.a, bluer(t.a))
        s.a = tide_over(s.a, bluer(t.a), blue)
    foe = (runny(foe[0]), *foe[1:]) if place_ == 'town' and hard else foe; at = 512 if blue == 560 else 484 if blue is not None else 452
    for q, x, y in ((her(), 118, 282), (hero_(), 200, 290), (foe, at, 290)):
        if place_ == 'beach' and hard: knee(s, q, x, y)
        else: s.sprite(*q, x, y, 2, shadow=.32 if q[0].shape[1] < 200 and q[0].shape[0] < 170 else None)
    s.layer(place_ + '_near', 330, 200, x=-40, tint=np.ones(3, np.float32)); s.vignette(); return s


def bluer(a):
    """What the blue has passed: the plum goes out of the walls, they are white again and their shade is blue."""
    l = a @ np.array([.3, .59, .11], np.float32); k = np.clip(1 - np.abs(a - l[..., None]).max(-1) * 3, 0, 1)[..., None]; return np.clip(a * (1 - k) + ramp(l, [(0, '14245c'), (.25, '3c62a8'), (.45, '8cb0d8'), (.66, 'e8e4dc'), (1, 'fffaf0')]) * k, 0, 1)


def tide_over(a, b, x):
    """b comes in from the right. In the sky it bleeds like wet colour, on the ground it is a wave with foam."""
    h, w = a.shape[0] // 2, a.shape[1] // 2; Y, X = np.mgrid[:h, :w] * 2.; e = x + 60 * (noise(h, w, 50, 3, 5) - .5) * 2 + 26 * (noise(h, w, 9, 2, 6) - .5) + 10 * np.sin(Y / 23.); up = lambda m: np.kron(m, np.ones((2, 2), np.float32)); d = X - e
    k = np.where(d > 0, 1., np.where((d > -70) & (noise(h, w, 6, 2, 7) > .60 - d * .003), .7, 0.)); k = np.where((d > 0) & (d < 26) & (noise(h, w, 5, 2, 9) > .62), .55, k); o = a * (1 - up(k)[..., None]) + b * up(k)[..., None]
    f = np.interp(Y, [214, 236], [0, 1]) * 1.; n = noise(h, w, 4, 2, 11); n2 = noise(h, w, 7, 2, 12); size = 5 + (Y - 214).clip(0) * .07
    for lo, hi, c, need in ((-1.2, 6, '2c80ec', .30), (-1, 3.2, '8cd0ff', .40), (-.6, 1.4, 'f4fcff', .42), (3.6, 4.6, 'd0f0ff', .5)): m = up(((d > lo * size) & (d < hi * size) & (f > 0) & ((n if c != 'd0f0ff' else n2) > need)).astype(np.float32)) > 0; o[m] = hx(c)
    return o


def area(name, place_, rows):
    a = [fight(place_, *q[:2], **(q[2] if len(q) > 2 else {})).a for q in rows]; g = lambda q: np.repeat((q @ np.array([.3, .59, .11], np.float32))[..., None], 3, -1); s = Stage(640 * len(a), 960); s.a = np.concatenate([np.concatenate(a, 1), np.concatenate([g(q) for q in a], 1)], 0); s.save(f'{OUT}/ort-{name}.png', 1)


def tilt(s, side):
    """The sign for his wave: the edge of the water in front of everybody runs to the side that it will heal next, 1 to the right."""
    h, w = 240, 320; Y, X = np.mgrid[:h, :w] * 2.; u = np.clip(X / 640 if side > 0 else 1 - X / 640, 0, 1); top = 333 - 52 * u ** 1.25 + 2.4 * np.sin(X / 19) * (1 - u * .4); n = noise(h, w, 7, 2, 21); d = Y - top; up = lambda m: np.kron(m, np.ones((2, 2))) > 0; body = up((d > 0) & (Y < 338)); s.a[body] = s.a[body] * .28 + (np.kron(ramp(np.clip(d / 34, 0, 1), [(0, '9cdcff'), (.25, '50a8fc'), (1, '1c50c0')]), np.ones((2, 2, 1))) * .72)[body]
    for m, c in (((d > -2.4) & (d < 2 + 7 * u ** 2 * (n > .46)), 'f4fcff'), ((np.abs(d - 10 - 3 * np.sin(X / 13)) < 1.1) & (n > .42), 'c0ecff')): s.a[up(m)] = hx(c)
    r = np.random.default_rng(4)
    for i in range(26): q = r.uniform(.62, 1) ; x = int(q * 640 if side > 0 else (1 - q) * 640) // 2 * 2; y = int(328 - 52 * q ** 1.25 - r.uniform(4, 40)) // 2 * 2; z = 2 * int(r.integers(1, 4)); s.a[y:y + z, x:x + z] = hx(('f4fcff', '9cdcff', '9cf07c')[i % 3])
    return s


def wave():
    a = [tilt(fight('skies', of('oldblue', size=.8), False, blue=330), k).a for k in (-1, 1)]; s = Stage(1280, 480); s.a = np.concatenate(a, 1); s.save(f'{OUT}/ort-welle.png', 1)


def poles(): area('fahne', 'town', [(of('flagbearer'), False), (of('flagbearer', 'drop', 2), False), (of('flagbearer', 'pull', 3), False)])
def drops(): b = lambda *a, **k: of('drip', *a, **k); line_up(f'{OUT}/drip.png', [[('holds on', b()), ('drinks tea', b('tea', 2)), ('charges', b('wind', 3)), ('kicks', b('slash', 0)), ('is hit', b('hurt', 0)), ('lets go', b('down', 1)), ('was not bad at all', b('down', 2))]], back=BACK, width=1900)


def beach(): area('strand', 'beach', [(of('drip'), False), (of('lightpainter', wet=1.), False), (of('raincoat'), True)])
def town(): area('stadt', 'town', [(of('raincoat', town=1), False), (of('flagbearer'), False), (of('paintpot', full=1.), True)])
def finale(): area('finale', 'skies', [(of('oldblue'), False, dict(blue=560)), (of('oldblue', 'wind', 3, size=.8), False, dict(blue=330)), (of('oldblue', 'down', 3, size=.62), False, dict(blue=60))])


def world():
    """The map in its five states."""
    import map_bay
    s = Stage(1280, 1176); done = dict(painter=True, bearer=True)
    for i, w in enumerate((dict(), dict(painter=True), done | dict(step=1), done | dict(end='morning'), done | dict(end='evening'))): m = np.kron(map_bay.paint(**w), np.ones((2, 2, 1))); s.a[392 * (i // 2):392 * (i // 2) + 392, 640 * (i % 2):640 * (i % 2) + 640] = m[:392, :640]
    import chart
    s.a[784:, 640:] = hx('100e2c')
    if 'bay' in chart.PLANETS: p = chart.PLANETS['bay'](); s.sprite(p, p.shape[1] // 2, p.shape[0], 960, 1170, 3)
    s.save(f'{OUT}/karte-planet.png', 1)


def clothes():
    """What Tau brings home: a patch on the arm, half blue and half Almost. The seam between them trembles."""
    import hero; H = hero.frames(); t = lambda f, an, i, **k: (f(H[an][i] | k)[0], hero.OX, hero.H - hero.OY)
    line_up(f'{OUT}/kleidung.png', [[('before', t(hero.draw_holder, 'idle', 1)), ('Two skies', t(hero.draw_skies, 'idle', 1)), ('it trembles', t(hero.draw_skies, 'idle', 1, wind=.75)), ('in a run', t(hero.draw_skies, 'slash', 1)), ('at rest', t(hero.draw_skies, 'rest', 1, sheathed=True, bare=True))]], k=4, back='a8b8d0', width=1700)


def scene(n):
    import story_bay; getattr(story_bay, n)().save(f'{OUT}/szene-{n.replace("_", "-")}.png', 2)


SCENES = ('lid', 'no', 'runs', 'face', 'stroke', 'rail', 'rail_before', 'bench')


def clamp_(v): return np.clip(v, 0, 1)


JOBS = dict(colour=colour, figures=figures, moves=moves, painter=painter, bearer=bearer, shapes=shapes, whale=whale, beach=beach, town=town, finale=finale, wave=wave, poles=poles, drops=drops, world=world, clothes=clothes)


def run(n): scene(n) if n in SCENES else JOBS[n]()


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    with ProcessPoolExecutor(4) as ex: list(ex.map(run, sys.argv[2:] or [*JOBS, *SCENES]))
