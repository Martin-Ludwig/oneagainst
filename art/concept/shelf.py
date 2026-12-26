"""Concept drawings of the fifteenth act (SPOILER for Martin): python3 art/concept/shelf.py <folder> [picture ...]"""
import os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stage import *
from august import line_up
import hero, partner, undertow
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/shelf'
BACK = '6c94b8'
GREY = np.array([.3, .59, .11], np.float32)


def grey(a): return np.repeat((a @ GREY)[..., None], 3, -1)


def tau(an='idle', i=1, look='stamp', **kw):
    p = dict(hero.stills(), **{k: v[min(i, len(v) - 1)] for k, v in hero.frames().items()})[an]; return getattr(hero, 'draw_' + look)(p | kw)[0], hero.OX, hero.H - hero.OY


def riva(an='idle', i=1, look='parcel', **kw):
    p = dict(partner.stills(), **{k: v[min(i, len(v) - 1)] for k, v in partner.frames().items()})[an]; return getattr(partner, 'draw_' + look)(p | kw)[0], partner.OX, partner.H - partner.OY


def she(an='idle', i=0, **kw): return undertow.draw(undertow.frames()[an][i] | kw)[0], undertow.OX, undertow.H - undertow.OY


def place(state, pull=False, rays=.35):
    """One of the three states. pull: the second before the current comes."""
    import story
    if not pull: return story.place(state, rays=rays)
    kept = story.Stage.layer; story.Stage.layer = lambda s, n, *a, **k: kept(s, n.replace('_low_ground', '_pull_ground').replace('_low_rays', '_rays'), *a, **k)
    try: return story.place(state + '_low', rays=rays, far=state + '_far')
    finally: story.Stage.layer = kept


def boss():
    L = lambda *a: [(t, she(n, i, **k)) for t, n, i, k in a]
    line_up(f'{OUT}/the-undertow.png', [L(('at rest', 'idle', 0, {}), ('Fold, start', 'wind', 2, {}), ('Fold', 'slash', 0, {})), L(('Tuck In, start', 'raise', 3, {}), ('Tuck In', 'final', 1, {}), ('hit', 'hurt', 0, {})), L(('drifts', 'drift', 1, {}), ('empty hem', 'empty', 0, {}), ('pulls', 'pull', 1, {})),
        L(('the helmet', 'idle', 1, dict(wear='helm')), ('the beard', 'idle', 1, dict(wear='beard')), ('the feathers', 'idle', 1, dict(wear='plumes'))), L(('beaten', 'down', 1, {}), ('folds herself', 'down', 2, {}), ('asleep', 'down', 3, {}))], k=3, back=BACK, width=2100)


def places():
    """Every state as it is and as it looks when the current is about to pull, and the same in grey."""
    import story
    for state, foe, two in (('shelf', None, False), ('shelf_lit', None, True), ('shelf_top', she('idle', 0), True)):
        a = []
        for pull in (False, True):
            s = place(state, pull); s.a = s.a.astype(np.float32)
            if two: s.sprite(*riva(), 112, 282, 2, shadow=.3)
            s.sprite(*tau(), 184, 290, 2, shadow=.3); foe and s.sprite(*foe, 456, 290, 2, shadow=.3); s.a = s.a.astype(np.float32); a.append(np.concatenate([s.a, grey(s.a)], 0))
        a = np.concatenate(a, 1); s = Stage(*a.shape[1::-1]); s.a = a.astype(np.float32); s.save(f'{OUT}/ort-{state}.png', 1)


JOBS = dict(boss=boss, places=places)


def one(n): JOBS[n]()


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); L = sys.argv[2:] or list(JOBS)
    with ProcessPoolExecutor(4) as ex: list(ex.map(one, L))
