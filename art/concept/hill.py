"""Concept drawings of the tenth act (SPOILER for Martin): python3 art/concept/hill.py <folder> [picture ...]"""
import os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stage import *
from august import her, hero_, line_up
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/hill'
BACK = 'e8dce0'


def of(name, an='idle', i=1, F=None, **kw):
    m = __import__(name); return m.draw((F or m.frames())[an][i] | kw)[0], m.OX, m.H - m.OY


def king():
    k = lambda *a, **q: of('kingant', *a, **q)
    line_up(f'{OUT}/king-ant.png', [[('Riva', her()), ('Tau', hero_()), ('King Ant', k()), ('biscuit', k('biscuit')), ('jar', k('jar')), ('basket', k('basket'))],
        [('picks a crumb', k('wind', 3)), ('starts to lift', k('raise', 1)), ('stopped early', k('under_biscuit', 1)), ('stopped later', k('under_jar', 1)), ('stopped late', k('under_basket', 1)), ('is done', k('down', 1))]], back=BACK, width=1900)


FOES = [('Crumb Guard', 'crumbguard', {}), ('Heaviest Crumb', 'crumbguard', dict(big=1.)), ('Sugar Porter', 'sugarporter', {})]


def moves(): line_up(f'{OUT}/bewegungen.png', [[(f'{t} {a}', of(n, a, i, **kw)) for a, i in (('idle', 3), ('wind', 3), ('slash', 0), ('raise', 3), ('final', 1), ('hurt', 0), ('down', 3))] for t, n, kw in FOES], back=BACK, width=2300)


def fight(foe, hard=False, near=True):
    """A fight on the cloth, or in the tall grass at its edge."""
    import story
    keep = story.Stage.layer
    if hard: story.Stage.layer = lambda s, name, *a, **k: keep(s, 'hill_tall_ground' if name == 'hill_ground' else name, *a, **k)
    s = story.place('hill', rays=.3); story.Stage.layer = keep
    for q, x, y in ((her(), 118, 282), (hero_(), 200, 290), (foe, 456, 290)): s.sprite(*q, x, y, 2, shadow=.30)
    if hard: s.layer('hill_drift', 232, 120)
    if near: s.layer('hill_near', 330, 200, tint=np.ones(3, np.float32))
    s.vignette(); return s


def area(name, rows):
    a = [fight(*q).a for q in rows]; g = lambda q: np.repeat((q @ np.array([.3, .59, .11], np.float32))[..., None], 3, -1); s = Stage(640 * len(a), 960); s.a = np.concatenate([np.concatenate(a, 1), np.concatenate([g(q) for q in a], 1)], 0); s.save(f'{OUT}/ort-{name}.png', 1)


def hill(): area('huegel', [(of('crumbguard'),), (of('sugarporter'), True), (of('kingant', 'basket'),)])


def shapes(): k = lambda a: of('kingant', a); line_up(f'{OUT}/silhouetten.png', [[('biscuit', k('biscuit')), ('jar', k('jar')), ('basket', k('basket')), ('under the basket', of('kingant', 'under_basket', 1)), ('Crumb Guard', of('crumbguard')), ('Sugar Porter', of('sugarporter'))]], back=BACK, black=True, width=1900)
def loads(): area('lasten', [(of('kingant', a, i),) for a, i in (('biscuit', 1), ('jar', 1), ('basket', 1), ('under_basket', 1))])


JOBS = dict(king=king, moves=moves, shapes=shapes, hill=hill, loads=loads)
SCENES = ()


def run(n): scene(n) if n in SCENES else JOBS[n]()


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    with ProcessPoolExecutor(4) as ex: list(ex.map(run, sys.argv[2:] or [*JOBS, *SCENES]))
