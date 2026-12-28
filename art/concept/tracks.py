"""Concept drawings of the acts 25 to 28 (SPOILER for Martin): python3 art/concept/tracks.py <folder> [picture ...]"""
import functools, os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stage import *
import gear, passage, story_evenfield, sugar
from clock import disc, drum
from raster import hexc, rot, slab
from august import line_up
from passage import INK, finish, grey, of, riva as riva_, tau as tau_
from sugar import glyph
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/tracks'
BACK = 'a8b4cc'
tau, riva = functools.partial(tau_, look='snow'), functools.partial(riva_, look='snow')
black = lambda q: (np.where(np.array(q[0])[..., 3:] > 0, np.array([24, 28, 52, 255], np.uint8), 0).astype(np.uint8), *q[1:])


def sheet_of(a, name): passage.OUT = OUT; passage.sheet_of(a, name)


def blank(w, h): s = Stage(w, h); s.a = np.zeros_like(s.a, dtype=np.float32) + hx('3c3454'); return s
def lay(s, im, x, y, k): s.paint(np.kron(np.asarray(im).astype(np.float32) / 255, np.ones((k, k, 1), np.float32)), x, y); s.a = s.a.astype(np.float32)
def label(s, t, x, y): s.text(t, x, y, 'f0dcc8', 2, None, True)


# ---------------------------------------------------------------- the figures

P = (('at rest', 'idle', 0), ('strike, start', 'wind', 2), ('strike', 'slash', 0), ('big, start', 'raise', 3), ('big', 'final', 1), ('hit', 'hurt', 0), ('beaten', 'down', 3)); USUAL = P[1:]
def rows(foes, name, width=2500, own=None): line_up(f'{OUT}/{name}.png', [[(n if t == 'at rest' else t, of(m, a, i)) for t, a, i in P] + [(t, of(m, a, i)) for t, a, i in (own or {}).get(m, ())] + ([(lead, of(m, big=1.))] if lead else []) for n, m, lead in foes], k=2, back=BACK, width=width)
def boss(name, m, own, width=2300, usual=USUAL): line_up(f'{OUT}/boss-{m}.png', [[(name, of(m))] + [(t, of(m, a, i)) for t, a, i in own], [(t, of(m, a, i)) for t, a, i in usual]], k=2, back=BACK, width=width)
def shapes_(names, name): line_up(f'{OUT}/{name}.png', [[(n, black(of(m))) for n, m in names]], k=2, back=BACK, width=1700)


BOTTLE = (('Tweezers', 'tweezers', 'Finest Tweezers'), ('Glue Pot', 'gluepot', 'Stickiest Pot'))
def foes25(): rows(BOTTLE, 'gegner', 2100)
def finnick(): boss('Finnick', 'finnick', [('takes the rope', 'reach', 2), ('he builds', 'build', 1), ('cross', 'cross', 1), ('it is finished', 'done', 0)], 2700)
def shapes25(): shapes_([(n, m) for n, m, _ in BOTTLE] + [('Finnick', 'finnick')], 'silhouetten')

def at(place, foe, far=None): import story; return sugar.two(story.place(place, rays=.35, **({'far': far} if far else {})), him=tau(), her=riva(), foe=foe)
def places25(): sheet_of([at('bottleneck', of('tweezers')), at('bottleneck', of('gluepot'), 'bottleneck_far_1'), at('bottleneck', of('finnick', 'build', 1), 'bottleneck_far_2'), at('bottleneck', of('finnick', 'done', 0), 'bottleneck_far_3')], 'ort-vier-stufen')


def sets(which, name): import skillicons_tracks as K; sugar.round_icons(K.OWN, [(i, n, t) for i, n, t in SKILLS if i.split('_')[0] in which], f'{OUT}/{name}.png')
SKILLS = [('bottleneck_tweezers', 0, 'Fine Tweezers'), ('bottleneck_tweezers', 1, 'Again'), ('bottleneck_tweezers', 2, 'Got It'), ('bottleneck_plaster', 0, 'Sticky Plaster'), ('bottleneck_anchor', 0, 'Tiny Anchor'), ('bottleneck_cork', 0, 'Cork Pop'), ('bottleneck_glass', 0, 'Behind Glass'), ('bottleneck_stool', 0, 'Quiet Stool')]
def icons25(): sets(('bottleneck',), 'skills')


def world():
    """The one map of the four acts, with a picture for every step, and the planet on the star chart."""
    import map_tracks as m, chart; s = blank(1960, 1270)
    for i in range(5): a = m.paint(True, i + 1); lay(s, np.dstack([np.clip(a, 0, 1) * 255, np.full(a.shape[:2], 255.)]), 650 * (i % 3), 430 * (i // 3), 2); label(s, ('tracks_1, act 25', 'tracks_2, act 26', 'tracks_3, act 27', 'tracks_4, act 28', 'tracks_5, afterwards')[i], 650 * (i % 3) + 320, 430 * (i // 3) + 400)
    for i, n in enumerate(('tracks', 'tracks_1', 'tracks_2', 'tracks_3')): im = chart.PLANETS[n](); lay(s, im, 120 + 440 * i, 880, 3); label(s, n, 120 + 440 * i + im.shape[1] * 3 // 2, 1240)
    s.save(f'{OUT}/karte-und-planet.png', 1)


STONES = dict(labradorite=(gear.ramp('1c2430', '34505c', '2c8c94', '6cd0c0', '586878'), .3))
def small(lids, stones, things, name='kleines'):
    """The lids, the stones, and what one finds."""
    import tin; gear.MATS |= STONES; n = max(len(lids) + len(stones), 1); s = blank(max(640 * len(lids) + 330 * len(stones), 330 * len(things)) + 20, 640)
    for i, (k, t) in enumerate(lids): im = Image.fromarray(tin.lid(k)); lay(s, im.resize((im.width * 2, im.height * 2), 0), 10 + 640 * i, 10, 1); label(s, t, 320 + 640 * i, 290)
    for i, (k, t) in enumerate(stones): x = 640 * len(lids) + 330 * i + 20; lay(s, gear.cut(k), x, 40, 8); lay(s, gear.raw(k), x + 200, 130, 4); label(s, t, x + 150, 290)
    for i, (im, t, k) in enumerate(things): lay(s, im, 330 * i + 165 - im.shape[1] * k // 2, 600 - im.shape[0] * k, k); label(s, t, 330 * i + 165, 620)
    s.save(f'{OUT}/{name}.png', 1)


def small25():
    import story_bottle as S, scene_bottle as B
    def sail(c): [c.tube([(x, 34 - 1.2 * abs(x) * .2, 0), (x, 18, 2.4), (x, 4 + 1.4 * np.sin(x / 4), 3)], [2.6], 'sail', new=x == -15) for x in range(-15, 17, 3)]; [c.mark((sx, y, 6), hexc('c87848'), 4) for sx in (-15, 15) for y in np.arange(6, 32, 2.5)]
    def cork(c, door=False): c.hull((0, 18, 0), drum(17, 15, 26, 18), 'corkm'); door and (c.hull((0, 13, 16.4), slab(6, 11, 1, 1), 'teal'), c.blob((3.4, 13, 18), 1.3, 'gold'))
    lid_ = lambda f, *a: story_evenfield.made(52, 46, lambda c: f(c, *a), -8, 18, 6)[0]
    small([('bottleneck', 'Bottleneck')], [('labradorite', 'Labradorite')], [(lid_(sail), 'Tiny sail', 4), (S.stool_()[0], 'One of the stools', 4), (lid_(cork), 'The cork', 4), (lid_(cork, True), 'after the run: a door', 4)] + [(B.ship(i, .8, i > 0, i == 3)[0], f'ship, {i} parts', 1) for i in range(4)])


def still(mod, name, title): m = __import__(mod); getattr(m, name)().save(f'{OUT}/szene-{title}.png', 2)
def scenes(mod, act): m = __import__(mod); return {f'{act}_{n}': functools.partial(still, mod, n, f'{i + 1:02d}-{t}') for i, (n, t) in enumerate(m.SCENES.items())}


ACTS = {'25': [foes25, finnick, shapes25, places25, icons25, world, small25]}
STILLS = {'25': 'story_bottle'}
JOBS = {f.__name__: f for q in ACTS.values() for f in q}
for a_, m_ in STILLS.items(): JOBS |= scenes(m_, a_)


def run(n): JOBS[n](); return n


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); want = []
    for a in sys.argv[2:]: want += [f.__name__ for f in ACTS[a]] + [n for n in JOBS if n.startswith(a + '_')] if a in ACTS else [a]         # an act by its number, or one picture by its name
    with ProcessPoolExecutor(4) as ex:
        for n in ex.map(run, want): print(n)
