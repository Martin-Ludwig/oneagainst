"""Concept drawings of the twentieth act (SPOILER for Martin): python3 art/concept/casting.py <folder> [picture ...]"""
import functools, os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stage import *
import passage, sugar
from august import line_up
from passage import INK, finish, grey, of, tau as tau_
from sugar import glyph, riva
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/casting'
BACK = 'c0b8c8'
tau = functools.partial(tau_, look='bow')                                      # the rope of the last act is round the cloth
black = lambda q: (np.where(np.array(q[0])[..., 3:] > 0, np.array([24, 28, 52, 255], np.uint8), 0).astype(np.uint8), *q[1:])
def halved(q): im = np.asarray(Image.fromarray(np.asarray(q[0]).astype(np.uint8)).resize((q[0].shape[1] // 2, q[0].shape[0] // 2), 0)); return im, q[1] // 2, q[2] // 2


def sheet_of(a, name): passage.OUT = OUT; passage.sheet_of(a, name)


# ---------------------------------------------------------------- the figures

FOES = (('Offcut', 'offcut', 'Biggest Offcut'), ('Tongs', 'tongs', None), ('Sawhorse', 'sawhorse', 'Fastest Sawhorse'), ('Knothole', 'knothole', 'Oldest Knothole'), ('Sandbag', 'sandbag', 'Heaviest Sandbag'))


def foes():
    P = (('at rest', 'idle', 0), ('strike, start', 'wind', 2), ('strike', 'slash', 0), ('big, start', 'raise', 3), ('big', 'final', 1), ('hit', 'hurt', 0), ('beaten', 'down', 3)); own = dict(knothole=[('shield', 'guard', 0)], sandbag=[('shield', 'guard', 0)])
    line_up(f'{OUT}/gegner.png', [[(n if t == 'at rest' else t, of(m, a, i)) for t, a, i in P] + [(t, of(m, a, i)) for t, a, i in own.get(m, ())] + ([(lead, of(m, big=1.))] if lead else []) for n, m, lead in FOES], k=2, back=BACK, width=3000)


def shapes(): line_up(f'{OUT}/silhouetten.png', [[(n, black(of(m))) for n, m, _ in FOES], [(lead or 'Tongs, big', black(of(m, big=1.))) for n, m, lead in FOES]], k=2, back=BACK, width=1900)


def clinker():
    D = functools.partial(of, 'clinker'); R = [[('smooth place in front', D()), ('turned away', D('away')), ('on the way', D('turn', 1)), ('he rings', D('ring', 2))], [('strike, start', D('wind', 2)), ('strike', D('slash')), ('big, start', D('raise', 3)), ('big', D('final', 1))], [('gives a speech', D('speech', 1)), ('hit', D('hurt')), ('beaten', D('down', 3)), ('', black(D()))]]; line_up(f'{OUT}/old-clinker.png', R, k=2, back=BACK, width=2300)


def plan():
    D = functools.partial(of, 'blueprint'); R = [[('open', D()), ('folded', D('folded')), ('on the way', D('unfold', 1)), ('almost', D('unfold', 2))], [('strike, start', D('wind', 2)), ('strike', D('slash')), ('big, start', D('raise', 3)), ('big', D('final', 1))], [('hit', D('hurt')), ('beaten', D('down', 3)), ('', black(D())), ('', black(D('folded')))]]; line_up(f'{OUT}/the-blueprint.png', R, k=2, back=BACK, width=2400)


def watch():
    D = functools.partial(of, 'nightwatch'); R = [[('light on our side', D()), ('light on his side', D('right')), ('a second before', D('sway', 2)), ('on the way', D('sway', 4))], [('strike, start', D('wind', 2)), ('strike', D('slash')), ('big, start', D('raise', 3)), ('big', D('final', 1))], [('hit', D('hurt')), ('beaten', D('down', 3)), ('', black(D())), ('', black(D('right')))]]; line_up(f'{OUT}/the-night-watch.png', R, k=2, back=BACK, width=2500)


def mum(an='idle', i=0, **kw): import mother as m; p = m.at_home()[an]; return m.draw(p[min(i, len(p) - 1)] | kw)[0], m.OX, m.H - m.OY
def mother():
    R = [[('as before', of('mother')), ('in her apron', mum()), ('the ladle fills', mum('ladle', 1)), ('almost full', mum('ladle', 4)), ('it spills', mum('spill', 1))], [('strike, start', mum('wind', 3)), ('strike', mum('slash')), ('big, start', mum('summon', 4)), ('big', mum('erupt')), ('hit', mum('hurt'))], [('ladle on the ground', mum('laid')), ('she sits', mum('sit')), ('she hums', mum('hum', 2)), ('', black(mum('ladle', 4))), ('', black(mum('sit')))]]; line_up(f'{OUT}/foundry-mother.png', R, k=2, back=BACK, width=2600)


def at(place, foe, **kw): import story; s = story.place(place, rays=.35); kw.get('hot') and s.layer('furnace_lava', 216, 270); return sugar.two(s, him=tau(), her=riva(), foe=foe)
def yards(): sheet_of([at('slag_heap', of('clinker')), at('pattern_loft', of('blueprint')), at('cooling_yard', of('nightwatch'))], 'orte')
def hall(): sheet_of([at('furnace', mum()), at('furnace', mum('ladle', 4), hot=True)], 'ort-furnace')
def more(): sheet_of([at('slag_heap', of('offcut')), at('pattern_loft', of('sawhorse')), at('cooling_yard', of('sandbag'))], 'orte-mit-gegnern')


def clothes():
    """In the apron, as they work there, and afterwards with the piece of it on his sleeve."""
    w, r = (functools.partial(tau_, look=q) for q in ('smock', 'scorch')); still = dict(sheathed=True, bare=True); P = (('at rest', 'idle', 1), ('strike, start', 'wind', 3), ('strike', 'slash', 1), ('stab', 'stab', 1), ('big', 'final', 1), ('hit', 'hurt', 0))
    line_up(f'{OUT}/kleidung.png', [[('Apron and Casting Ladle' if i == 0 else t, w(a, n)) for i, (t, a, n) in enumerate(P)], [('before', tau_('rest', look='rope', **still)), ('in the apron', w('rest', **still)), ('afterwards', r('rest', **still)), ('afterwards, in a fight', r()), ('strike', r('slash', 1)), ('hit', r('hurt', 0))]], k=3, back=BACK, width=3000)


# ---------------------------------------------------------------- the signs of the fight

DIGIT = {'0': ('www', 'w w', 'w w', 'w w', 'www'), '1': (' w ', 'ww ', ' w ', ' w ', 'www'), '2': ('www', '  w', 'www', 'w  ', 'www'), '4': ('w w', 'w w', 'www', '  w', '  w'), '6': ('www', 'w  ', 'www', 'w w', 'www'), '8': ('www', 'w w', 'www', 'w w', 'www')}
def drawn(s, number, share, only_time=False, x=320, y=314):
    """What the Blueprint has drawn on the floor: how much it will hurt, where it goes and how much time is left. Below half only the time."""
    s.a = s.a.astype(np.float32); yy, xx = np.mgrid[0:s.h, 0:s.w]; half = 26 if only_time else 68; t = (yy - y) / 19; edge = half + 12 * t; m = (np.abs(t) <= 1) & (np.abs(xx - x) <= edge); s.a[(np.abs(yy - y) <= 23) & (np.abs(xx - x) <= edge + 4)] = hx(INK); s.a[m] = hx('2450a0'); s.a[m & ((np.abs(t) > .84) | (np.abs(xx - x) > edge - 3))] = hx('f4faff')
    cx = x if only_time else x + 50; d = np.hypot((xx - cx) / 1.35, yy - y); a = (np.degrees(np.arctan2(xx - cx, y - yy)) + 360) % 360; s.a[d < 13.5] = hx('102458'); s.a[(d < 13.5) & (a > 360 * (1 - share))] = hx('ffd878'); s.a[np.abs(d - 13.5) < 1.6] = hx('f4faff')
    if not only_time:
        for i, q in enumerate(str(number)): glyph(s, DIGIT[q], x - 20 + 22 * i, y - 12, 'ffffff', 5)
        for r in range(12): s.a[y - r:y + r + 1, x - 66 + 2 * r:x - 64 + 2 * r] = hx('ffffff')
        s.a[y - 4:y + 5, x - 44:x - 30] = hx('ffffff')
    s.a = s.a.astype(np.float32)


def lit(s, ours=True):
    """The light of the lantern lies on one half of the ring, and whoever stands in it loads faster."""
    s.a = s.a.astype(np.float32); yy, xx = np.mgrid[0:s.h, 0:s.w]; x = 176 if ours else 470; d = np.hypot((xx - x) / 150, (yy - 296) / 34); k = np.clip((1.06 - d) * 6, 0, 1); lampx, lampy = (360, 210) if ours else (514, 210); land = (yy > 226) & (yy < 340); q = np.where(land, k, 0)[..., None]; s.a = s.a * (1 + q * np.array([.42, .30, .02], np.float32)) + q * np.array([.10, .07, 0], np.float32); e = land & (np.abs(d - 1) < .03); s.a[e] = hx('ffe8a0'); s.a = np.clip(s.a, 0, 1).astype(np.float32)


NOTE = ('    ww ', '    www', '    w w', '    w  ', '    w  ', ' wwww  ', 'wwwww  ', ' www   ')
def lines(s, n, x=320, y=30):
    """The three lines of the song: his in red, that of our ship in teal, that of the white one in white."""
    s.a = s.a.astype(np.float32); yy, xx = np.mgrid[0:s.h, 0:s.w]
    for i, c in enumerate(('e85448', '4cc4b4', 'fcfcff')):
        X = x + 62 * (i - 1); Y = y + 3 * np.sin((xx - X) / 9.); m = (np.abs(xx - X) < 27) & (np.abs(yy - Y) < 11); o = (np.abs(xx - X) < 29) & (np.abs(yy - Y) < 13); s.a[o] = hx(INK); s.a[m] = hx(c if i < n else '4c4460'); i < n and glyph(s, NOTE, X - 7, y - 9, '2c1c44', 2)
    s.a = s.a.astype(np.float32)


def fight(place, foe, hp, ring, extra, him=None, her=None, hot=False):
    import story; keep = story.place
    def place_(*a, **k): s = keep(*a, **k); hot and s.layer('furnace_lava', 216, 270); return s
    story.place = place_
    try: return sugar.fight(place, foe, '', hp, ring, him=him or tau(), her=her or riva(), extra=extra)
    finally: story.place = keep


def fights1(): sheet_of([fight('slag_heap', of('clinker', 'away'), (90, .8, 264), .4, None), fight('slag_heap', of('clinker'), (86, .7, 231), .6, None), fight('slag_heap', of('clinker', 'ring', 2), (86, .6, 198), 0., None, him=tau('slash', 1))], 'anzeigen-1-glatter-fleck')
def fights2(): sheet_of([fight('pattern_loft', of('blueprint', 'wind', 2), (90, .8, 272), .4, lambda s: drawn(s, 24, .6)), fight('pattern_loft', of('blueprint', 'raise', 3), (80, .7, 238), .8, lambda s: drawn(s, 48, .2)), fight('pattern_loft', of('blueprint', 'wind', 2), (70, .4, 136), .5, lambda s: drawn(s, 0, .5, True))], 'anzeigen-2-zeichnung')
def fights3(): sheet_of([fight('cooling_yard', of('nightwatch'), (90, .8, 272), .4, lit), fight('cooling_yard', of('nightwatch', 'sway', 2), (80, .7, 238), .5, lit), fight('cooling_yard', of('nightwatch', 'right'), (80, .6, 204), .6, lambda s: lit(s, False))], 'anzeigen-3-licht')
def fights4(): sheet_of([fight('furnace', mum(), (90, .9, 297), .4, None), fight('furnace', mum('wind', 2), (80, .6, 198), .5, None, hot=True), fight('furnace', mum('ladle', 3), (60, .33, 110), None, lambda s: lines(s, 1), hot=True)], 'anzeigen-4-finale')


JOBS = dict(fights1=fights1, fights2=fights2, fights3=fights3, fights4=fights4, clothes=clothes, yards=yards, hall=hall, more=more, mother=mother, clinker=clinker, plan=plan, watch=watch, foes=foes, shapes=shapes)


def one(n): JOBS[n]()


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); L = sys.argv[2:] or list(JOBS)
    with ProcessPoolExecutor(4) as ex: list(ex.map(one, L))
