"""Concept drawings of the eighteenth act (SPOILER for Martin): python3 art/concept/sugar.py <folder> [picture ...]"""
import functools, os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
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


JOBS = dict(portrait=portrait, cake=cake, bake=bake, foes=foes, shapes=shapes, avenue=avenue, kitchen=kitchen)
SCENES = {}


def one(n): (JOBS | SCENES)[n]()


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); L = sys.argv[2:] or list(JOBS | SCENES)
    with ProcessPoolExecutor(4) as ex: list(ex.map(one, L))
