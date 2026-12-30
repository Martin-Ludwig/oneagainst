"""The pictures of the act "cabinet". acts.py says what may stand here."""
import numpy as np

HERO = ['cloak']
PARTNER = ['cloak']


def FOES():
    import displaylight, favouritetoy, glasspane, nightporter
    return [nightporter, displaylight, favouritetoy, glasspane]


def BOSSES():
    import cabinetdoor, cloakroom, grandfatherclause
    return [cloakroom, grandfatherclause, cabinetdoor]


def FIGURES():
    """Bells, the number on an empty place, the signs with the rules, somebody in an armchair, the scale, and Mr. Tare at the size in which he fits below the ceiling."""
    import bigscale, callbell, grandma, mrtare
    less = lambda F, k: {a: [q | dict(big=k) for q in v] for a, v in F.items()}
    F = {k: [q | dict(plain=False, bag=True) for q in grandma.frames()[k]] for k in ('sits', 'sits_talk', 'home', 'home_talk')}
    return [('call_bell', callbell.frames(), callbell.draw, callbell.OX, callbell.OY, callbell.H), ('armchair_lady', {k: F[k] for k in ('sits', 'sits_talk')}, grandma.draw, grandma.SEAT[2], grandma.SEAT[3], grandma.SEAT[1]),
            ('tare_fight', less(mrtare.frames(), .70), mrtare.draw, mrtare.OX, mrtare.OY, mrtare.H), ('big_scale', less(bigscale.frames(), .72), bigscale.draw, bigscale.OX, bigscale.OY, bigscale.H)]


def ICONS():
    from types import SimpleNamespace
    import skillicons_cabinet
    return [SimpleNamespace(PAINT=skillicons_cabinet.OWN)]


def LIDS():
    from tin import R
    return {'coatcheck': ('143440 1c5460 3c8488 78b8b0 b4e4d4 f0fff4', R('4c2c14 9c6420 dca038 fcd870 fffad0 ffffff')),
            'favourites': ('20204c 38407c 6070ac 98a8d4 ccdcf4 ffffff', R('4c2c14 9c6420 dca038 fcd870 fffad0 ffffff')),
            'topshelf': ('4c2418 84482c c07c44 e8b474 fce0ac fffcec', R('242c44 4c5c7c 8c9cb8 ccd8e4 f8fcff ffffff'))}


def STICKERS():
    el = lambda u, v, x, y, a, b: np.hypot((u - x) / a, (v - y) / b) < 1; bx = lambda u, v, x0, y0, x1, y1: (u > x0) & (u < x1) & (v > y0) & (v < y1)

    def hanger(u, v):
        """A coat hanger, and a number."""
        roof = (np.abs(v - np.abs(u) * .55 + 2) < 1.5) & (np.abs(u) < 11); return 'f0fff4', [(roof, '9c6420'), ((np.abs(v - 4.4) < 1.4) & (np.abs(u) < 11), '9c6420'), ((np.abs(np.hypot(u - .6, v + 7) - 3) < 1.2) & ((u > .4) | (v < -7)), '5c6c8c'), (bx(u, v, -.9, -4.6, .9, -1), '5c6c8c'), (el(u, v, 0, 9, 4.4, 4), 'dca038'), (el(u, v, 0, 9, 1.6, 1.5), '7c4c1c')]

    def bear(u, v):
        """A bear with one ear."""
        return 'f4f0ff', [(el(u, v, 7, -7, 4.4, 4.4), 'a86c38'), (el(u, v, 7, -7, 2.2, 2.2), 'fce0b0'), (el(u, v, 0, 1, 11, 10), 'c88c48'), (el(u, v, 0, 5, 5, 4), 'fce8c0'), (el(u, v, 0, 3, 1.9, 1.5), '3c2018'), (el(u, v, -4.6, -1.6, 1.5, 1.8), '2c1810'), (el(u, v, 4.6, -1.6, 1.5, 1.8), '2c1810')]

    def ladder(u, v):
        """A ladder that leads to a lamp."""
        return 'fffcec', [((np.abs(np.abs(u + v * .24) - 4.6 - v * .12) < 1.2) & (v > -8) & (v < 12), '84482c')] + [((np.abs(v - y) < 1.1) & (np.abs(u + v * .24) < 4.6 + v * .12), 'c07c44') for y in (-5, -1, 3, 7)] + [(el(u, v, 2.4, -10, 4, 3.4), 'f4c850'), (el(u, v, 1.6, -11, 1.5, 1.2), 'ffffff')]

    return dict(coatcheck=hanger, favourites=bear, topshelf=ladder)


def GEMS():
    from gear import ramp
    return {'sugilite': ramp('380c54', '6c2490', 'a04cc4', 'd090e8', 'fcecff'), 'morganite': ramp('9c5c64', 'd8949c', 'f8c4c4', 'fce4e0', 'ffffff'), 'danburite': ramp('78949c', 'b4ccd0', 'e4f0ec', 'fcfcf4', 'ffffff')}


SHINE = {'sugilite': .7, 'morganite': 1.1, 'danburite': 1.4}


def LATER():
    """Step 4 of the map of the tree: the lower bough with its cabinets."""
    import map_nestborough as m
    return {'nestborough_4': ('nestborough', lambda o: m.paint(o, 4))}


def STILLS():
    """The stills of the act, under the keys of the game."""
    from types import SimpleNamespace
    import story_cabinet as S
    paint = {n: getattr(S, f) for n, f in S.NAMES.items()}
    return [SimpleNamespace(ALL=tuple(paint), NAMES={n: n for n in paint}, **paint)]
