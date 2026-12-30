"""The pictures of the act "jail". acts.py says what may stand here."""
import numpy as np


def FOES():
    import ballchain, doorknob, masterkey
    return [doorknob, ballchain, masterkey]


def BOSSES():
    import tumbler, wardenwicket
    return [wardenwicket, tumbler]


def FIGURES():
    """Tumbler with one to five locks on her ball, and one of the two cells above the ring."""
    import jailcell as j, tumbler as t
    return [(f'tumbler_{n}', t.locked(t.frames(), n), t.draw, t.OX, t.OY, t.H) for n in range(1, 6)] + [('jailcell', j.frames(), j.draw, j.OX, j.OY, j.H)]


def ICONS():
    import skillicons_jail
    return [skillicons_jail]


def LIDS():
    from tin import R
    return {'outerdoors': ('24543c 408050 70b064 b0d880 e4f4b0 fcfff0', R('4c2c14 9c6420 dca038 fcd870 fffad0 ffffff')), 'innercell': ('141c38 283858 485c84 7c94b4 b8ccdc f4fcff', R('4c2c14 9c6420 dca038 fcd870 fffad0 ffffff'))}


def STICKERS():
    el = lambda u, v, x, y, a, b: np.hypot((u - x) / a, (v - y) / b) < 1; bx = lambda u, v, x0, y0, x1, y1: (u > x0) & (u < x1) & (v > y0) & (v < y1)

    def cap(u, v):
        """The cap of a gate."""
        return 'fcfff0', [(bx(u, v, -10, -7, 10, 1), '142044'), (bx(u, v, -9, -6, 9, 0), '3c64a0'), (bx(u, v, -7.4, 0, 7.4, 4.4), '243c70'), (bx(u, v, -7.4, 2, 7.4, 3.8), 'dca038'), (el(u, v, -1, 5, 9, 2.6), '142044'), (el(u, v, 0, -3, 2.6, 2.6), 'fcd870')]

    def lock(u, v):
        """A lock, and it is open."""
        return 'f4fcff', [((np.abs(np.hypot((u - 3) / 6, (v + 4) / 6.4) - 1) < .24) & (v < -2), '7084a0'), (bx(u, v, -9, -2, 8, 10), '6c4818'), (bx(u, v, -7.8, -.8, 6.8, 8.8), 'e0ac40'), (el(u, v, -.6, 3, 2.2, 2.2), '3c2434'), (bx(u, v, -1.6, 3, .5, 7), '3c2434')]

    return dict(outerdoors=cap, innercell=lock)


def GEMS():
    from gear import ramp
    return {'aventurine': ramp('10543c', '249460', '54c884', 'a8f0b8', 'f4fff4'), 'astrophyllite': ramp('241814', '54381c', '9c6c28', 'e0b050', 'fff0b4')}


SHINE = {'aventurine': .8, 'astrophyllite': .7}


def LATER():
    """Step 2 of the map of the favours: the meadow and the cube of doors."""
    import map_favours
    return dict(favours_2=('favours', lambda open_way: map_favours.paint(open_way, 2)))


def STILLS():
    """The stills of the act, under the keys of the game."""
    from types import SimpleNamespace
    import story_jail as S
    paint = {n: getattr(S, f) for n, f in S.NAMES.items()}
    return [SimpleNamespace(ALL=tuple(paint), NAMES={n: n for n in paint}, **paint)]
