"""Concept drawings of the acts 34 to 41 (SPOILER for Martin): python3 art/concept/golden.py <folder> <act or picture ...>"""
import quiet
from quiet import *
from passage import riva as riva_, tau as tau_

CALM = dict(sheathed=True, bare=True)
tau, riva = functools.partial(tau_, look='bigbow'), functools.partial(riva_, look='sash')
OWN = {'34': 'skillicons_bill'}
def sets(act, which, name, names): SKILLS.extend((i, 0, t) if len(q) == 0 else (i, q[0], t) for i, t, *q in names); K = __import__(OWN[act]); sugar.round_icons(K.OWN, [(i, n, t) for i, n, t in SKILLS if i.split('_')[0] in which], f'{OUT}/{name}.png')


# ---------------------------------------------------------------- the look of the saga

MOVES = (('at rest', 'idle', 0), ('strike', 'slash', 1), ('big, start', 'raise', 3), ('big', 'final', 1), ('hit', 'hurt', 0), ('beaten', 'down', 3))
def look34():
    line_up(f'{OUT}/kleidung-tau.png', [[('until now', tau_('rest', 1, 'nest', **CALM)), ('with a hat', tau_('rest', 1, 'hat', **CALM)), ('look of the saga', tau('rest', 1, **CALM)), ('sits', tau('sit', **CALM)), ('the bow from near by', tau('idle', 2)), ('in the wind', tau('idle', 4))], [(t, tau(a, i)) for t, a, i in MOVES], [('with a hat, ' + t, tau_(a, i, 'hat')) for t, a, i in MOVES[:3]] + [(t, tau(a, i)) for t, a, i in (('aims', 'aim', 3), ('shoots', 'shoot', 1), ('kicks', 'kick', 0))]], k=3, back=BACK, width=2500)
    line_up(f'{OUT}/kleidung-riva.png', [[('until now', riva_('rest', 1, 'nest', tool=False)), ('look of the saga', riva('rest', 1, tool=False)), ('sits', riva('sit', tool=False)), ('the sash', riva('idle', 2)), ('in the wind', riva('idle', 4)), ('beside him', riva('rest', 3, tool=False)), ('beside her', tau('rest', 3, **CALM))], [(t, riva(a, i)) for t, a, i in MOVES], [(t, riva(a, i)) for t, a, i in (('open hand', 'cast', 0), ('guard', 'guard', 1), ('shield', 'shield', 3), ('kicks', 'kick', 0), ('thumb', 'thumb', 1))]], k=3, back=BACK, width=2500)


# ---------------------------------------------------------------- a bill for a childhood

BILL = (('Price Gun', 'pricegun', ''), ('Hard Hat', 'tinhelmet', 'Oldest Hard Hat'), ('Fine Print', 'fineprint', 'Smallest Print'))
def foes34(): rows(BILL, 'gegner', 2700)
def tidy34(): boss('The Repossessor', 'repossessor', [('bows to it', 'bows', 1), ('looks up', 'bows', 2), ('takes it', 'takes', 0), ('in the sack', 'takes', 1), ('picks up a spoon', 'spoons', 0), ('somebody\'s hat', 'suits', 0), ('it suits him', 'suits', 1)], 3500)
def carat34(): boss('Uncle Carat', 'unclecarat', [('dull', 'dull', 0), ('polishes', 'polish', 1), ('shines again', 'polish', 3)], 2900)
def arm34(): boss('The Long Arm', 'grabarm', [('holds the chain', 'holds', 0), ('it jolts', 'jolt', 1), ('lifts', 'lifts', 1)], 3300)
def tare34(): line_up(f'{OUT}/mr-tare.png', [[('Mr. Tare', of('mrtare')), ('weighs', of('mrtare', 'weighs', 0)), ('exactly', of('mrtare', 'weighs', 2)), ('reads it out', of('mrtare', 'reads', 1)), ('bows', of('mrtare', 'bows', 0)), ('very low', of('mrtare', 'bows', 1)), ('without his hat', of('mrtare', 'bare', 0))], [(t, of('mrtare', a, i)) for t, a, i in USUAL]], k=2, back=BACK, width=3000)
def shapes34(): shapes_([(n, m) for n, m, _ in BILL], 'silhouetten'); line_up(f'{OUT}/silhouetten-bosse.png', [[('The Repossessor', black(of('repossessor'))), ('Uncle Carat', black(of('unclecarat'))), ('The Long Arm', black(of('grabarm'))), ('Mr. Tare', black(of('mrtare')))]], k=2, back=BACK, width=2100)


ACTS = {'34': [look34, foes34, tidy34, carat34, arm34, tare34, shapes34]}
STILLS = {}
JOBS = {f.__name__: f for q in ACTS.values() for f in q}
for a_, m_ in STILLS.items(): JOBS |= scenes(m_, a_)


def run(n): JOBS[n](); return n


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); want = []
    for a in sys.argv[2:]: want += [f.__name__ for f in ACTS[a]] + [n for n in JOBS if n.startswith(a + '_')] if a in ACTS else [a]
    with ProcessPoolExecutor(4) as ex:
        for n in ex.map(run, want): print(n)
