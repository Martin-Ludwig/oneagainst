"""Concept drawings of the eighteenth act (SPOILER for Martin): python3 art/concept/sugar.py <folder> [picture ...]"""
import functools, os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stage import *
import passage
from august import line_up
from passage import INK, bar, finish, grey, of, tau, tiny, two
from passage import riva as riva_
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/sugar'
BACK = 'b8c4d4'
riva = functools.partial(riva_, look='band')                                    # she wears the ribbon of the last act


def sheet_of(a, name): passage.OUT = OUT; passage.sheet_of(a, name)


# ---------------------------------------------------------------- the figures

def portrait():
    D = functools.partial(of, 'portrait'); P = lambda *a: of('portrait', *a, pale=1.)
    line_up(f'{OUT}/the-portrait.png', [[('at rest', D()), ('Brush, start', D('wind', 2)), ('Brush', D('slash')), ('Varnish, start', D('raise', 3)), ('Varnish', D('final', 1))], [('steps back and looks', D('look', 1)), ('paints the hero', D('paint', 1)), ('holds the picture out', D('offer')), ('hit', D('hurt')), ('beaten', D('down', 3))],
        [('from half HP on', P()), ('Brush', P('slash')), ('Varnish', P('final', 1)), ('steps back', P('look', 1)), ('beaten', P('down', 3))]], k=2, back=BACK, width=2300)


def cake():
    D = functools.partial(of, 'seventhlayer')
    line_up(f'{OUT}/the-seventh-layer.png', [[(f'{n} layers' if n > 1 else 'the lowest one', D(n=n)) for n in range(7, 0, -1)], [('Crumb, start', D('wind', 2)), ('Crumb', D('slash')), ('Big Slice, start', D('raise', 3)), ('Big Slice', D('final', 1)), ('hit', D('hurt')), ('worn', D('worn')), ('beaten', D('down', 3))],
        [('embarrassed', D('shy')), ('embarrassed, 4 left', D('shy', n=4)), ('Crumb, 4 left', D('slash', n=4)), ('Big Slice, 2 left', D('final', 1, n=2)), ('hit, 4 left', D('hurt', n=4)), ('embarrassed, 1 left', D('shy', n=1)), ('beaten, 1 left', D('down', 3, n=1))]], k=2, back=BACK, width=3000)


def bake():
    import baker; B = lambda *a, **k: baker.baker(*a, **k)
    line_up(f'{OUT}/der-baecker.png', [[('at rest', B()), ('wrings his hands', B('wring')), ('hugs', B('hug')), ('hugs, from the left', B('hug', flip=True)), ('glad', B('happy'))], [('kneads', B('knead')), ('kneads, 2', B('knead2')), ('pours', B('pour')), ('tastes', B('taste')), ('grimaces', B('sour')), ('looks over', B('peek'))]], k=3, back=BACK, width=2700)


FOES = (('Bouquet', 'bouquet', 'Biggest Bouquet'), ('Applause', 'applause', 'Longest Applause'), ('Bitter Almond', 'bitteralmond', 'Most Honest Almond'))
GUESTS = (('Label', 'label'), ('Yes-Bird', 'yesbird'), ('Dumpling', 'dumpling'), ('Toast', 'toast'))


def shy(m):
    import sugarloaf; return of(m, 'idle', 1, **sugarloaf.SHY[m])


def foes():
    P = (('at rest', 'idle', 0), ('strike, start', 'wind', 2), ('strike', 'slash', 0), ('big, start', 'raise', 3), ('big', 'final', 1), ('hit', 'hurt', 0), ('beaten', 'down', 3), ('embarrassed', 'shy', 0))
    line_up(f'{OUT}/gegner.png', [[(n if t == 'at rest' else t, of(m, a, i)) for t, a, i in P] + [(lead, of(m, big=1.))] for n, m, lead in FOES] + [[(n + ', embarrassed', shy(m)) for n, m in GUESTS] + [('Day-Old Dumpling', of('dumpling', old=1.)), ('strike', of('dumpling', 'slash', old=1.)), ('hit', of('dumpling', 'hurt', old=1.))]], k=2, back=BACK, width=3000)


def shapes():
    """Only the outlines, beside the guests from earlier worlds."""
    black = lambda q: (np.where(np.array(q[0])[..., 3:] > 0, np.array([24, 28, 52, 255], np.uint8), 0).astype(np.uint8), *q[1:])
    line_up(f'{OUT}/silhouetten.png', [[(n, black(of(m))) for n, m, _ in FOES] + [(n, black(of(m))) for n, m in GUESTS], [(l, black(of(m, big=1.))) for _, m, l in FOES] + [('Day-Old Dumpling', black(of('dumpling', old=1.)))] + [(n + ', embarrassed', black(of(m, 'shy'))) for n, m, _ in FOES], [('The Portrait', black(of('portrait'))), ('steps back', black(of('portrait', 'look', 1)))] + [(f'{n} layers' if n > 1 else 'the lowest one', black(of('seventhlayer', n=n))) for n in (7, 4, 1)] + [('Big Slice', black(of('seventhlayer', 'final', 1)))]], k=2, back=BACK, width=2700)


# ---------------------------------------------------------------- the places

def at(place, *foe, **kw): import story; return two(story.place(place, rays=.35), her=riva(), foe=of(*foe, **kw))
def avenue(): sheet_of([at('avenue', 'bouquet'), at('shouting', 'applause'), at('avenue', 'portrait')], 'ort-compliment-avenue')
def kitchen(): sheet_of([at('shelves', 'bitteralmond'), at('ovens', 'dumpling', old=1.), at('baking', 'seventhlayer')], 'ort-backstube-und-markt')


# ---------------------------------------------------------------- the signs of the fight

FIST = ('  wwwwww ', ' ww w w w', 'www w w w', 'wwwwwwwww', 'wwwwwwwww', ' wwwwwww ', '  wwwwww ', '  wwwwww ')
CLOCK = ('  wwwww  ', ' w     w ', 'w   w   w', 'w   w   w', 'w   www w', 'w       w', 'w       w', ' w     w ', '  wwwww  ')
UP = ('   w   ', '  www  ', ' wwwww ', 'wwwwwww', '  www  ', '  www  ', '  www  ')
DOWN = UP[::-1]
KNOT = (' ww     ww ', 'wwww   wwww', 'wwwww wwwww', 'wwww w wwww', ' ww www ww ', '   ww ww   ', '  ww   ww  ')
CREAM, SHADE, LILAC, GOLD = 'fff8e0', '4c4474', 'b894ec', 'ffd860'


def glyph(s, rows, x, y, col, k=2):
    for j, r in enumerate(rows):
        for i, q in enumerate(r):
            if q == 'w' and y + j * k >= 0: s.a[y + j * k:y + (j + 1) * k, x + i * k:x + (i + 1) * k] = hx(col)


def card(s, x, y, fist=True, bent=False, k=2, fall=0):
    """A compliment. The fist is always on the left and the clock on the right: what gets better stands on the light half and has an arrow up, what gets worse on the dark half and has an arrow down.

    bent: the first of two skills has folded one corner. fall: it is turned down, folds in the middle and falls."""
    W, H = 46 * k, 19 * k; x -= W // 2; q = Stage(W + 8 * k, H + 14 * k); q.a = np.zeros((q.h, q.w, 4), np.float32); X, Y = 4 * k, 8 * k; col = lambda c: (*hx(c), 1.)
    q.a[Y - k:Y + H + k, X - k:X + W + k] = col(INK); q.a[Y:Y + H, X:X + W // 2] = col(CREAM if fist else SHADE); q.a[Y:Y + H, X + W // 2:X + W] = col(SHADE if fist else CREAM)
    def put(rows, a, b, c):
        for j, r in enumerate(rows):
            for i, v in enumerate(r):
                if v == 'w': q.a[b + j * k:b + (j + 1) * k, a + i * k:a + (i + 1) * k] = col(c)
    for i, (sign, good) in enumerate(((FIST, fist), (CLOCK, not fist))): c = '2c2450' if good else 'c0b4e0'; put(sign, X + (2 + 23 * i) * k, Y + 5 * k, c); put(UP if good else DOWN, X + (13 + 23 * i) * k, Y + (5 if good else 7) * k, '1c8068' if good else 'f0a090')
    for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)): put(KNOT, X + W // 2 - 5 * k + dx * k, 2 * k + dy * k, INK)
    put(KNOT, X + W // 2 - 5 * k, 2 * k, LILAC); a = q.a
    if bent:                                                                     # the right corner below is folded over
        yy, xx = np.mgrid[0:q.h, 0:q.w] // k * k; d = (X + W - xx) + (Y + H - yy); n = 15 * k; a[(d < n) & (xx >= X - k) & (yy >= Y - k)] = 0; m = (d >= n - k) & (d < n + k) & (xx < X + W + k) & (yy < Y + H + k) & (xx > X + W - n - k) & (yy > Y + H - n - k); a[m] = col(INK); m = (d >= n + k) & (xx >= X + W - n + k) & (yy >= Y + H - n + k) & (xx < X + W) & (yy < Y + H); a[m] = col('d8ccb8'); m = ((xx == X + W - n) | (yy == Y + H - n)) & (d >= n) & (xx >= X + W - n) & (yy >= Y + H - n) & (xx < X + W) & (yy < Y + H); a[m] = col(INK)
    if fall:                                                                     # folded in half along the middle, and on its way down
        im = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)); im = im.resize((int(q.w * .62), q.h), 0).rotate(-24 * fall, 0, expand=True); a = np.asarray(im).astype(np.float32) / 255
    s.a = s.a.astype(np.float32); s.paint(a, x - X, y - Y); return s


def flattered(s, x, share, him, base=290):
    """The picture that The Portrait paints: the hero as a hero, taller, on mint, in gold. The light on the upper edge of the frame runs out."""
    im, ox, oy = him; v = np.where(im[..., 3].any(1))[0]; q = im[v[0]:v[-1] + 1]; q = np.asarray(Image.fromarray(q).resize((q.shape[1], int(q.shape[0] * 1.36)), 0)).astype(np.float32) / 255; k = 2; q = np.kron(q, np.ones((k, k, 1), np.float32)); w, h = 116, q.shape[0] + 14; T, L = base - h - 2, x - w // 2
    box = lambda a, b, c, d, col: s.a.__setitem__((slice(max(b, 0), d), slice(max(a, 0), c)), hx(col))
    box(L - 14, T - 14, L + w + 14, T + h + 14, INK); box(L - 12, T - 12, L + w + 12, T + h + 12, 'b87c1c'); box(L - 12, T - 12, L + w + 10, T + h + 10, 'f0c040'); box(L - 2, T - 2, L + w + 2, T + h + 2, INK); box(L, T, L + w, T + h, '9cdccc'); box(L, T + h - 30, L + w, T + h, '6cb4b0')
    n = max(0, min(q.shape[1], w)); a = int(ox * k - w // 2 + 22); a = max(0, min(a, q.shape[1] - w)); q = q[:, a:a + w].copy(); q[..., :3] = np.clip(q[..., :3] * .82 + .20, 0, 1); s.a = s.a.astype(np.float32); s.paint(q, L, T + 8)
    box(L, T - 12, L + w, T - 2, INK); u = int(w * share) // 2 * 2; box(L + 2, T - 10, L + 2 + u, T - 4, 'fffbe0')
    for a, b in ((L - 12, T - 12), (L + w + 2, T - 12), (L - 12, T + h + 2), (L + w + 2, T + h + 2)): box(a, b, a + 10, b + 10, 'fff0a0'); box(a + 3, b + 3, a + 7, b + 7, LILAC)
    return s


WAVE = ('   www     www   ', '  wwwww   wwwww  ', ' ww   ww ww   ww ', 'ww     www     ww', '                 ', '   www     www   ', '  wwwww   wwwww  ', ' ww   ww ww   ww ', 'ww     www     ww')
STAMP = ('     www     ', '    wwwww    ', '    wwwww    ', '     www     ', '     www     ', '     www     ', '  wwwwwwwww  ', ' wwwwwwwwwww ', ' wwwwwwwwwww ', '             ', 'wwwwwwwwwwwww')
RIBBON = (' wwww     wwww ', 'wwwwww   wwwwww', 'wwwwwww wwwwwww', 'wwwwwwwwwwwwwww', 'wwwwwwwwwwwwwww', 'wwwwww   wwwwww', ' wwww     wwww ', '    www www    ', '   www   www   ', '  www     www  ')
SIGNS = (('layer 2', WAVE, '3c8cc8'), ('layer 4', STAMP, '5c4898'), ('layer 6', RIBBON, 'a878e0'))


def badge(s, i, x, y, k=2):
    """The rule of a layer, on a little plate of icing. x, y is its middle."""
    _, rows, col = SIGNS[i]; yy, xx = np.mgrid[0:s.h, 0:s.w] // k * k + k / 2; m = np.hypot((np.abs(xx - x) - 7 * k).clip(0), (np.abs(yy - y) - 4 * k).clip(0)); s.a[m < 7 * k] = hx(INK); s.a[m < 6 * k] = hx('fffaf0'); glyph(s, rows, int(x - len(rows[0]) * k / 2) // 2 * 2, int(y - len(rows) * k / 2) // 2 * 2, col, k)


def bowl(s, x, n, col, y=26, mine=True, k=2):
    """24 strokes at the rim of a bowl, every fifth one is taller. The bowl fills up with them."""
    w = 24 * 3 * k + 4 * k; L = x - w // 2; yy, xx = np.mgrid[0:s.h, 0:s.w] // k * k; t = (yy - y - 11 * k) / (15 * k); half = w / 2 * np.sqrt(np.clip(1 - (t * .92).clip(0) ** 2, 0, 1)); m = (t >= 0) & (t < 1)
    s.a[(np.abs(xx - x) < half + 2 * k) & (t >= -.13) & (t < 1.13)] = hx(INK); s.a[m & (np.abs(xx - x) < half)] = hx(col); s.a[m & (np.abs(xx - x) < half) & (t < .16)] = hx('ffffff'); s.a[m & (np.abs(xx - x) < half) & (xx - x > half * .55)] *= .8; s.a[m & (np.abs(xx - x) < half) & (np.abs(t - .55) < .1)] = hx(CREAM)
    for i in range(24):
        a = L + 2 * k + 3 * k * i; h = (9 if i % 5 == 4 else 6) * k; b = y + 10 * k; s.a[max(b - h - k, 0):b, a - k:a + 3 * k] = hx(INK)
        if i < n: s.a[max(b - h, 0):b, a:a + 2 * k] = hx(GOLD if i % 5 == 4 else CREAM)
        else: s.a[b - 2 * k:b - k, a:a + 2 * k] = hx('8478a4')
    s.a = s.a.astype(np.float32)


EGG = ('  www  ', ' wwwww ', ' wwwww ', 'wwwwwww', 'wwwwwww', ' wwwww ', '  www  ')


def fly(s, a, b, k=2):
    """What the button has made on its way to the bowl."""
    for i, t in enumerate((.25, .45, .62)): x, y = [int(p + (q - p) * t) for p, q in zip(a, b)]; x += int(70 * np.sin(np.pi * t)); tiny(s, EGG if i == 2 else ('ww', 'ww'), x, y, CREAM, k + (i == 2))


def fight(place, foe, title, hp, ring=.5, big=False, him=None, her=None, picture=None, extra=None, both=True):
    import even, story; s = story.place(place, rays=.3); s.a = s.a.astype(np.float32)
    if ring is not None: passage.dial(s, 455, 200, ring, col='ff7a50' if big else 'ffa437', gap=False)
    him = him or tau()
    if picture is not None: flattered(s, 134, picture, tau('stab', 1))
    two(s, him, her or riva(), foe); title and s.text(title, 520, 26, 'ffd08a', 3, middle=True)
    if hp: finish(s, hp[0], hp[1:], False)
    else: s.a[336:] *= .25
    passage.clock(s); [even.button(s, i, 0, 0, 'YXAB'[i]) for i in range(4)]; s.a = s.a.astype(np.float32); extra and extra(s); return s


def praise():
    """Paid, half refused with one corner folded, refused."""
    A = functools.partial(of, 'bouquet'); sheet_of([fight('avenue', A('raise', 3), '', (92, .8, 88), .4, extra=lambda s: card(s, 255, 20)), fight('avenue', A(), '', (92, .7, 74), .7, him=tau('slash', 1), extra=lambda s: card(s, 255, 20, bent=True)), fight('avenue', A('shy'), '', (92, .55, 60), 0., her=riva('slash', 0), extra=lambda s: card(s, 262, 76, bent=True, fall=1))], 'anzeigen-1-kompliment')


def bosses():
    P = functools.partial(of, 'portrait'); L = functools.partial(of, 'seventhlayer'); sheet_of([fight('avenue', P('offer'), '', (88, .8, 264), .3, picture=.7), fight('avenue', P('wind', 2, pale=1.), '', (70, .45, 148), .6), fight('shelves', L(n=6), '', (90, .8, 296), .4, extra=lambda s: badge(s, 0, 397, 28))], 'anzeigen-2-bosse')


def contest():
    import baker; B = baker.baker
    sheet_of([fight('baking', B(p), '', None, r, him=h, extra=e) for p, r, h, e in (('knead', .5, tau('slash', 1), lambda s: (bowl(s, 160, 7, '4c88c0'), bowl(s, 480, 5, 'a878d8'), fly(s, (200, 350), (160, 60)))), ('sour', None, tau(), lambda s: (bowl(s, 160, 12, '4c88c0'), bowl(s, 480, 10, 'a878d8'))), ('peek', .3, tau('hurt', 0), lambda s: (bowl(s, 160, 18, '4c88c0'), bowl(s, 480, 20, 'a878d8'))))], 'anzeigen-3-wettbacken')


def signs():
    """Twice as large, on dark, on the street and on something very bright, and in grey."""
    s = Stage(1500, 560); s.a = np.zeros_like(s.a, dtype=np.float32)
    for i, c in enumerate(('3c3454', 'd8c4a0', 'fcfcff')): X = 500 * i; s.a[:, X:X + 500] = hx(c); card(s, X + 125, 40, k=4); card(s, X + 375, 40, fist=False, k=4); card(s, X + 100, 170, bent=True, k=4); card(s, X + 350, 190, bent=True, fall=1, k=3); [badge(s, j, X + 90 + 160 * j, 340, 4) for j in range(3)]; bowl(s, X + 250, 13, '4c88c0', y=410, k=3)
    q = Stage(1500, 1120); q.a = np.concatenate([s.a, grey(s.a)], 0).astype(np.float32); q.save(f'{OUT}/zeichen.png', 1)


# ---------------------------------------------------------------- small things

def clothes():
    """Both weapons in every pose of a fight, and the bow that the baker ties into the red cloth."""
    p, r, b = (functools.partial(tau, look=q) for q in ('popper', 'pin', 'bow')); calm = dict(sheathed=True, bare=True); P = (('at rest', 'idle', 1), ('strike, start', 'wind', 3), ('strike', 'slash', 1), ('stab', 'stab', 1), ('big', 'final', 1), ('hit', 'hurt', 0))
    line_up(f'{OUT}/kleidung.png', [[('Party Popper' if i == 0 else t, p(a, n)) for i, (t, a, n) in enumerate(P)], [('Rolling Pin' if i == 0 else t, r(a, n)) for i, (t, a, n) in enumerate(P)], [('before', tau('rest', **calm)), ('with the bow', b('rest', **calm)), ('in a fight', b()), ('strike', b('slash', 1)), ('big', b('final', 1)), ('hit', b('hurt', 0))]], k=3, back=BACK, width=3000)


SKILLS = (('avenue_popper', 0, 'Party Popper'), ('avenue_popper', 1, 'second'), ('avenue_words', 0, 'Kind Words'), ('avenue_toss', 0, 'Bouquet Toss'), ('avenue_curtsy', 0, 'Curtsy'), ('avenue_bow', 0, 'Take a Bow'), ('bakery_pin', 0, 'Rolling Pin'), ('bakery_pin', 1, 'second'), ('bakery_soap', 0, 'Soap Bubbles'), ('bakery_layers', 0, 'Seven Layers'), ('bakery_mitt', 0, 'Oven Mitt'), ('bakery_floor', 0, 'Slippery Floor'))


def round_icons(paint, names, path):
    """The skills as they stand in their round buttons, at their real size and three times larger, and in grey."""
    import skills; w = 186 * len(names) + 20; s = Stage(w, 330); s.a = np.zeros_like(s.a, dtype=np.float32) + hx('3c3454')
    for i, (n, k, t) in enumerate(names):
        im = np.asarray(skills.paint(paint, n, k).convert('RGB')).astype(np.float32) / 255; yy, xx = np.mgrid[0:48, 0:48] - 23.5; m = np.hypot(xx, yy) < 23.5
        for q, x, y in ((3, 100 + 186 * i, 100), (2, 60 + 186 * i, 262), (1, 150 + 186 * i, 262)):
            big = np.kron(np.dstack([im, m]).astype(np.float32), np.ones((q, q, 1), np.float32)); Y, X = np.mgrid[0:s.h, 0:s.w]; s.a[np.hypot(X - x, Y - y) < 24 * q + 5] = hx(INK); s.a[np.abs(np.hypot(X - x, Y - y) - 24 * q - 1.5) < 1.5] = hx('ffb84c'); s.paint(big, x - 24 * q, y - 24 * q)
        s.a = s.a.astype(np.float32); s.text(t, 100 + 186 * i, 184, 'f0dcc8', 2, None, True)
    q = Stage(w, 660); q.a = np.concatenate([s.a, grey(s.a)], 0).astype(np.float32); q.save(path, 1)


def icons(): round_icons(__import__('skillicons_sugar').PAINT, SKILLS, f'{OUT}/skills.png')


def world():
    """The road as it is now, and afterwards with the town in its colors."""
    import map_smooth as m; a = [np.kron(m.paint(True, k), np.ones((2, 2, 1))) for k in (1, 2)]; s = Stage(1280, 392); s.a = np.concatenate(a, 1).astype(np.float32); s.save(f'{OUT}/karte.png', 2)


def medal():
    """The medal for modesty. The baker does not need it any more."""
    M = {'l': 'a884dc', 'd': '6c4cac', 'w': 'fff8e4', 'g': 'f0c040'}; rows = ('  lllll  ', ' lwwwwwl ', 'llwgggwll', 'dlwgggwld', 'llwgggwll', ' lwwwwwl ', '  lllll  ', ' ll   ll ', ' dl   ld ', ' ll   ll ', ' l     l '); a = np.zeros((len(rows), 9, 4), np.uint8)
    for y, r in enumerate(rows):
        for x, q in enumerate(r):
            if q != ' ': a[y, x] = (*(hx(M[q]) * 255).astype(np.uint8), 255)
    return a


def small():
    """Both lids, both stones, what is found, and what hangs in the galley afterwards."""
    import tin, gear; gear.MATS |= {'rhodonite': (gear.ramp('4c1838', '943c64', 'd8708c', 'f8b0b4', 'ffe8e4'), .3), 'alabaster': (gear.ramp('8c7878', 'c8b8b0', 'f0e4d8', 'fffaf0', 'ffffff'), .12)}
    s = Stage(1700, 760); s.a = np.zeros_like(s.a, dtype=np.float32) + hx('3c3454'); cap = lambda t, x, y: s.text(t, x, y, 'f0dcc8', 2, None, True); put_ = lambda im, x, y, k: s.paint(np.kron(np.asarray(im).astype(np.float32) / 255, np.ones((k, k, 1), np.float32)), x, y)
    for i, (n, t) in enumerate((('avenue', 'the tin of Compliment Avenue'), ('bakery', 'the tin of The Back Kitchen'))): put_(Image.fromarray(tin.lid(n)).resize((600, 252), 0), 10, 30 + 340 * i, 1); cap(t, 310, 300 + 340 * i)
    for i, n in enumerate(('rhodonite', 'alabaster')):
        a, b = gear.cut(n).copy(), gear.raw(n).copy()
        for im in (a, b):                                                               # one has dark veins, the other clouds
            yy, xx = np.mgrid[0:24, 0:24]; v = np.abs(yy - 11 - 3 * np.sin(xx / 2.4) - .3 * xx + 3) < .8 if i == 0 else np.abs(yy - 13 - 1.6 * np.sin(xx / 3)) < 1.2; v &= (im[..., 3] > 0) & (im[..., :3].astype(int).sum(-1) > 240); im[v, :3] = (im[v, :3] * (.42 if i == 0 else .90)).astype(np.uint8)
        y = 40 + 340 * i; put_(a, 640, y, 8); put_(b, 840, y + 20, 4); put_(a, 850, y + 140, 2); put_(a, 910, y + 152, 1); cap(n.capitalize(), 760, 300 + 340 * i)
    import story_sugar as S
    for i, (im, t) in enumerate(((S.sketch(), 'Sketch'), (S.card_first(), 'First recipe'))): s.paint(im, 1000, 40 + 340 * i); cap(t, 1000 + im.shape[1] // 2, 300 + 340 * i)
    put_(medal(), 1480, 90, 12); cap('hangs in the galley', 1534, 300); s.a = s.a.astype(np.float32); s.save(f'{OUT}/kleines.png', 1)


JOBS = dict(clothes=clothes, icons=icons, world=world, small=small, praise=praise, bosses=bosses, contest=contest, signs=signs, portrait=portrait, cake=cake, bake=bake, foes=foes, shapes=shapes, avenue=avenue, kitchen=kitchen)
def still(name, title): import story_sugar; getattr(story_sugar, name)().save(f'{OUT}/szene-{title}.png', 2)
def scenes(): import story_sugar; return {f'scene_{n}': functools.partial(still, n, f'{i + 1:02d}-{t}') for i, (n, t) in enumerate(story_sugar.SCENES.items())}


SCENES = scenes()


def one(n): (JOBS | SCENES)[n]()


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); L = sys.argv[2:] or list(JOBS | SCENES)
    with ProcessPoolExecutor(4) as ex: list(ex.map(one, L))
