"""The pictures of the act "lemon". acts.py says what may stand here."""
from act_course import ball, flat


def FOES():
    import coldspoon, smallcube
    return [smallcube, coldspoon]


def BOSSES():
    """Brain Freeze: w1_ and w2_ are smaller, he drips while the fight goes on."""
    import brainfreeze
    return [brainfreeze]


def FIGURES():
    import lemonbits as bits
    return [(n, F, flat(bits.__name__, f.__name__), ox, oy, h) for n, f, F, w, h, ox, oy in bits.ALL]


def ICONS():
    import skillicons_lemon as K
    K.PAINT = K.OWN
    return [K]


def STILLS():
    import story_lemon as S
    S.ALL = tuple(S.SCENES)
    return [S]


def LATER():
    """Four courses have colour."""
    import map_sevencourses as m
    return dict(sevencourses_4=('sevencourses', lambda open_way: m.paint(open_way, 4)))


def PLANETS(): return dict(sevencourses_4=lambda: ball(4))


def LIDS():
    from tin import R
    return {'icebox': ('2c5484 5c94c4 a0cce8 d8f0fc ffffff ffffff', R('8c5c14 d49c24 f8d03c fff080 fffcd8 ffffff'))}


def STICKERS():
    el = lambda u, v, x, y, a, b: __import__('numpy').hypot((u - x) / a, (v - y) / b) < 1

    def lemon(u, v):
        """A lemon with a bite in it."""
        b = lambda g: (el(u, v, -1, 1, 10 + g, 7.6 + g) | el(u, v, 9.6, .6, 2.6 + g, 2.2 + g) | el(u, v, -11, 1.4, 2.4 + g, 2 + g)) & ~el(u, v, 5, -6.6, 4.6 - g, 4.6 - g)
        return 'c4e4f8', [(b(1.6), '2c2838'), (b(0), 'f8cc3c'), (b(0) & el(u, v, -4, -1.6, 4, 2.6), 'fff4a0'), (b(0) & el(u, v, 5, -6.6, 6.2, 6.2), 'fffbe0')]

    return dict(icebox=lemon)


def GEMS():
    from gear import ramp
    return {'cryolite': ramp('5c7c94', '9cbcd0', 'd4e8f0', 'f4fcff', 'ffffff')}


SHINE = {'cryolite': 1.}


def PARTS():
    """What the two find: a place card without a name."""
    import lemonbits as bits
    return dict(blank_place_card=bits.found('card'))
