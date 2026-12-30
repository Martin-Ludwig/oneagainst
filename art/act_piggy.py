"""The pictures of the act "piggy". acts.py says what may stand here."""
import numpy as np


def FOES():
    import jackinthebox, tinsoldier
    return [tinsoldier, jackinthebox]


def BOSSES():
    import clink
    return [clink]


def FIGURES():
    """Clink with less and less in its belly, and somebody new."""
    import bo, clink as k
    return [(n, k.level(k.frames(), f), k.draw, k.OX, k.OY, k.H) for n, f in (('clink_half', .5), ('clink_empty', .1))] + [('bo', bo.frames(), bo.draw, bo.OX, bo.OY, bo.H)]


def ICONS():
    import skillicons_piggy
    return [skillicons_piggy]


def LIDS():
    from tin import R
    return {'nursery': ('38544c 5c8474 8cb498 bcd4ac e4ecc8 fcfce8', R('3c2458 64408c 9870c0 c8a8e4 f0e0fc ffffff'))}


def STICKERS():
    el = lambda u, v, x, y, a, b: np.hypot((u - x) / a, (v - y) / b) < 1

    def pig(u, v):
        """A piggy bank from the side. No price hangs on it."""
        L = [(el(u, v, 1, 0, 11, 8.4), 'b05c88'), (el(u, v, 1, 0, 9.6, 7), 'f09cb8'), (el(u, v, 0, -3.4, 7, 2.6), 'fcd0d8'), ((np.abs(u - 1) < 3.6) & (np.abs(v + 7) < 1), '3c2850')]
        L += [((np.abs(u - x) < 1.9) & (v > 5) & (v < 11), 'd07ca0') for x in (-4.6, 6.4)] + [(el(u, v, -9.6, .6, 3.4, 3.2), 'd07ca0'), (el(u, v, -10.6, .4, .8, 1), '6c2c58'), (el(u, v, -8.4, .4, .8, 1), '6c2c58'), (el(u, v, -5, -2.6, 1, 1.2), '3c2850')]
        return 'e4ecc8', L

    return dict(nursery=pig)


def GEMS():
    from gear import ramp
    return {'chrysoprase': ramp('1c5c30', '3c9c48', '74d064', 'b8f098', 'f0ffe0')}


SHINE = {'chrysoprase': .25}


def STILLS():
    """The stills of the act. The one in the gutter is painted by the act before."""
    from types import SimpleNamespace
    import story_piggy as S
    paint = {n: getattr(S, f) for n, f in S.NAMES.items() if n not in ('piggy_in_the_gutter', 'piggy_room_for_bo', 'piggy_room_empty')}
    paint |= {f'piggy_room_for_bo_{who.replace(" ", "_")}': sent_by(S, who) for who in ('somebody', 'your neighbour', 'the ship')}
    return [SimpleNamespace(ALL=tuple(paint), NAMES={n: n for n in paint}, **paint)]


def sent_by(S, who):
    """The parcel with its sender on the note, in place of the three strokes."""
    def still():
        s = S.piggy_room_for_bo(); s.a[240:304, 240:354] = S.hx('fcf4dc'); S.write(s, 'From', 250, 262, 9, '3c4c80', 41, k=1.8); S.write(s, who, 246, 291, 7, '3c4c80', 42, k=1.6); return s
    return still


def LATER():
    """The room in the gutter shows on the map, and the way reaches it."""
    import map_nestborough as m
    return {'nestborough_2': ('nestborough', lambda o: m.paint(o, 2))}
