"""Concept drawings of the acts 21 to 23 (SPOILER for Martin): python3 art/concept/ships.py <folder> [picture ...]"""
import functools, os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stage import *
from august import line_up
from passage import INK, finish, of, tau, two
from passage import riva as riva_
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/ships'
BACK = 'b8c4d4'
riva = functools.partial(riva_, look='band')
MOVES = (('at rest', 'idle', 0), ('strike, start', 'wind', 2), ('strike', 'slash', 0), ('big, start', 'raise', 3), ('big', 'final', 1), ('hit', 'hurt', 0), ('beaten', 'down', 3))
black = lambda q: (np.where(np.array(q[0])[..., 3:] > 0, np.array([24, 28, 52, 255], np.uint8), 0).astype(np.uint8), *q[1:])


def row(n, m, lead=None, extra=()):
    F = __import__(m).frames(); out = [(n if t == 'at rest' else t, of(m, a, i)) for t, a, i in MOVES]
    if 'shield' in F: out.append(('shield', of(m, 'shield')))
    return out + [(t, of(m, *a, **k)) for t, a, k in extra] + ([(lead, of(m, big=1.))] if lead else [])


def foes21(): line_up(f'{OUT}/21-gegner.png', [row('Footnote', 'footnote', 'Longest Footnote'), row('Life Ring', 'lifering', 'Freshest Ring'), row('Chalk', 'chalk', 'Squeakiest Chalk')], k=2, back=BACK, width=2700)



def bosses21():
    D, P, A = (functools.partial(of, m) for m in ('dictionary', 'pointer', 'actually'))
    line_up(f'{OUT}/21-the-dictionary.png', [row('at rest', 'dictionary'), [('turns its pages', D('turn')), ('open, room for a letter', D('open')), ('with a letter', D('open', letter='S')), ('open, hit', D('open_hurt')), ('looks something up', D('listen')), ('turned towards you', D('ovation', 1))]], k=2, back=BACK, width=2700)
    line_up(f'{OUT}/21-the-pointer.png', [row('at rest', 'pointer'), [('points at a skill', P('aim')), ('without glasses', P('blind')), ('without glasses, 2', P('blind', 1)), ('without glasses, hit', P('blind_hurt')), ('asks', P('ask'))]], k=2, back=BACK, width=2700)
    line_up(f'{OUT}/21-actually.png', [row('at rest', 'actually'), [('corrects', A('correct')), ('corrects, 2', A('correct', 2)), ('out of breath', A('tired')), ('alone with her sentence', A('alone')), ('afterwards', A('soft'))]], k=2, back=BACK, width=2900)


# ---------------------------------------------------------------- the places

def at(place, *foe, him=None, her=None, **kw): import story; return two(story.place(place, rays=.35), him=him, her=her or riva(), foe=of(*foe, **kw) if foe else None)
def sheet_of(a, name): import passage; passage.OUT = OUT; passage.sheet_of(a, name)
def places21(): sheet_of([at('emptydeck', 'lifering'), at('lecture', 'pointer'), at('bow', 'actually')], '21-orte')
def places22(): sheet_of([at('corridor', 'footnote'), at('concord', 'footnote')], '22-ort')
def places23(): sheet_of([at('concord', 'footnote'), at('longtable', 'footnote'), at('tablehead', 'footnote')], '23-orte')


JOBS = dict(places21=places21, places22=places22, places23=places23, foes21=foes21, bosses21=bosses21)
def one(n): JOBS[n]()


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); L = sys.argv[2:] or list(JOBS)
    with ProcessPoolExecutor(4) as ex: list(ex.map(one, L))
