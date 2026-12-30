"""The pictures of the act "ladle". acts.py says what may stand here."""
from act_course import ball, flat


def FOES():
    import breadheel, secondspoon
    return [secondspoon, breadheel]


def BOSSES():
    """The Critic: b_idle and asks with a bowl, drops when the notebook falls, reads on a bench."""
    import thecritic
    return [thecritic]


def FIGURES():
    import ladlebits as bits
    return [(n, F, flat(bits.__name__, f.__name__), ox, oy, h) for n, f, F, w, h, ox, oy in bits.ALL]


def ICONS():
    import skillicons_ladle as K
    K.PAINT = K.OWN
    return [K]


def STILLS():
    import story_ladle as S
    S.ALL = tuple(S.SCENES)
    return [S]


def LATER():
    """Two courses have colour, the harbour is next."""
    import map_sevencourses as m
    return dict(sevencourses_2=('sevencourses', lambda open_way: m.paint(open_way, 2)))


def PLANETS(): return dict(sevencourses_2=lambda: ball(2))


def LIDS():
    from tin import R
    return {'queueup': ('4c2c24 8c5438 c88c54 ecc088 fce8c0 ffffff', R('1c4454 34788c 74b4c0 bce0e4 f4fcff ffffff'))}


def STICKERS():
    el = lambda u, v, x, y, a, b: __import__('numpy').hypot((u - x) / a, (v - y) / b) < 1

    def pot(u, v):
        """A pot, and one star that is missing."""
        b = lambda g: (abs(u) < 9.4 + g) & (v > -3 - g) & (v < 8.6 + g)
        return 'fff0d0', [(b(1.6) | el(u, v, 0, -3, 12, 4.6) | el(u, v, -11.4, 1, 3, 2.4) | el(u, v, 11.4, 1, 3, 2.4), '242038'), (b(0), '6484a0'), (b(0) & (u < -5), 'a4bccc'), (el(u, v, 0, -3, 10.6, 3.2), 'e09848'), (el(u, v, -3, -3, 2.4, .9) | el(u, v, 4, -2.6, 2, .8), 'fcdca0'), (((abs(u + 4) < .8) | (abs(u - 3) < .8)) & (v > -12) & (v < -8), '8c94b0')]

    return dict(queueup=pot)


def GEMS():
    from gear import ramp
    return {'petalite': ramp('5c5868', '9c98ac', 'd0ccd8', 'f4f0f4', 'ffffff')}


SHINE = {'petalite': .9}


def PARTS():
    """What the two find: a page from a notebook."""
    import ladlebits as bits
    return dict(page_from_a_notebook=bits.found())
