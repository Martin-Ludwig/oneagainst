"""The pictures of the act "beak". acts.py says what may stand here."""
import numpy as np


def FOES():
    import buoy, fishcrate
    return [buoy, fishcrate]


def BOSSES():
    """He does not fall: he sneezes once and then stands there with an empty beak."""
    import captainbill
    f = captainbill.frames()
    return [(captainbill, '', f | dict(down=f['sneeze'], straight=f['empty_glad']), {})]


def LATER():
    """Steps 3 and 4 of the map of the favours: the harbour without its pier, and with it."""
    import map_favours
    return dict(favours_3=('favours', lambda open_way: map_favours.paint(open_way, 3)), favours_4=('favours', lambda open_way: map_favours.paint(open_way, 4)))


def STILLS():
    """The stills of the act, under the keys of the game. beak_inside has no slide yet."""
    from types import SimpleNamespace
    import story_beak as S
    paint = {n: getattr(S, f) for n, f in S.NAMES.items() if n != 'beak_inside'}
    return [SimpleNamespace(ALL=tuple(paint), NAMES={n: n for n in paint}, **paint)]


def ICONS():
    import skillicons_beak
    return [skillicons_beak]


def LIDS():
    from tin import R
    return {'pier': ('1c4460 2c6c8c 5ca4b8 98d4d4 d8f4e8 fcfff8', R('4c2c14 9c6420 dca038 fcd870 fffad0 ffffff'))}


def STICKERS():
    el = lambda u, v, x, y, a, b: np.hypot((u - x) / a, (v - y) / b) < 1

    def beak(u, v):
        """A beak that holds more than one thinks."""
        return 'fcfff8', [(el(u, v, 7, -5, 5.4, 5.4), '3c5478'), (el(u, v, 7, -5, 4.3, 4.3), 'f4f8ff'), (el(u, v, 6, -6, 1.4, 1.6), '1c2848'), (el(u, v, -3, 2, 9.4, 7.4) & (v > -2), '94501c'), (el(u, v, -3, 2, 8.2, 6.2) & (v > -1), 'f0a850'), ((np.abs(v + 3 - .06 * u) < 2) & (u > -12) & (u < 5), 'b06c1c'), ((np.abs(v + 3.4 - .06 * u) < 1.1) & (u > -11) & (u < 4), 'fcd870')]

    return dict(pier=beak)


def GEMS():
    from gear import ramp
    return {'hemimorphite': ramp('0c4c64', '1c8c9c', '50c8c8', 'a4f0e4', 'f4ffff')}


SHINE = {'hemimorphite': .9}
