"""The pictures of the act "pinch". acts.py says what may stand here."""
from act_course import ball, flat


def FOES():
    import drycough, grain, sunkbuoy
    return [sunkbuoy, grain, drycough]


def BOSSES():
    """Salt Cellar: l_ once he has lost a good part of it. The Catch: his lamp shines on himself, f_ on the two, d_ it is out."""
    import saltcellar, thebiglump, thecatch
    return [saltcellar, thebiglump, thecatch]


def FIGURES():
    import pinchbits as bits
    return [(n, F, flat(bits.__name__, f.__name__), ox, oy, h) for n, f, F, w, h, ox, oy in bits.ALL]


def ICONS():
    import skillicons_pinch as K
    K.PAINT = K.OWN
    return [K]


def STILLS():
    import story_pinch as S
    S.ALL = tuple(S.SCENES)
    return [S]


def LATER():
    """Three courses have colour, the boats lie high again, and the icebox is next."""
    import map_sevencourses as m
    return dict(sevencourses_3=('sevencourses', lambda open_way: m.paint(open_way, 3)))


def PLANETS(): return dict(sevencourses_3=lambda: ball(3))


def LIDS():
    from tin import R
    return {'lowwater': ('1c3c54 34708c 6cacc0 acd8dc e4f8f4 ffffff', R('8c4c18 d08434 f8bc68 fce4a8 fffbe4 ffffff')), 'saltworks': ('5c6c94 94a8cc c8d8ec ecf4fc ffffff ffffff', R('28345c 4c649c 88a4d0 c8dcf4 f8fcff ffffff'))}


def STICKERS():
    el = lambda u, v, x, y, a, b: __import__('numpy').hypot((u - x) / a, (v - y) / b) < 1

    def boat(u, v):
        """A boat that lies in the water up to its rail."""
        h = lambda g: (v > -1 - g) & (v < 6 + g) & (abs(u) < 10 - .5 * (v + 1) + g)
        return 'd4f0f4', [(h(1.6) | ((abs(u) < 1.4) & (v > -12) & (v < 0)), '1c2c44'), (h(0), 'e0944c'), (h(0) & (v < 1), 'fffaf0'), ((abs(u) < .6) & (v > -11.4) & (v < -1), '8c6048'), ((u > .8) & (u < 7) & (v > -11) & (v < -6 + .0 * u), 'f0c450'), ((v > 3) & (v < 11) & (abs(u) < 12.6), '4c9cbc'), ((abs(v - 3) < .9) & (abs(u) < 12.6), 'ffffff')]

    def shaker(u, v):
        """A salt cellar on its head."""
        import numpy as np
        b = lambda g: (abs(u) < 4.6 + .18 * (-v) + g) & (v > -11 - g) & (v < 1 + g); G = np.zeros_like(u) > 1
        for x, y in ((-4, 8), (0, 7), (4, 8.6), (-2, 11), (2, 11.4)): G = G | (np.hypot(u - x, v - y) < 1.3)
        return '8ca8d4', [(b(1.6) | el(u, v, 0, 1, 7.2, 5), '1c2848'), (b(0), 'fcfeff'), (b(0) & (u > 2), 'c4d4ec'), (el(u, v, 0, 1.4, 5.6, 3.4), '7484a8'), (G, 'ffffff')]

    return dict(lowwater=boat, saltworks=shaker)


def GEMS():
    from gear import ramp
    return {'wavellite': ramp('3c5444', '6c9478', 'a8ccac', 'dcf0d4', 'fbfff4'), 'halite': ramp('7c6480', 'b8a0bc', 'e4d4e4', 'faf0f8', 'ffffff')}


SHINE = {'wavellite': .6, 'halite': 1.}


def PARTS():
    """What the two find: a wooden spoon for one pinch, and the tag from the hook of The Catch."""
    import pinchbits as bits
    return dict(small_wooden_spoon=bits.found('spoon'), silver_tag_on_a_hook=bits.found('tag'))
