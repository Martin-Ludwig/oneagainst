"""The pictures of the act "sock". acts.py says what may stand here."""
import numpy as np


HERO, PARTNER = ('hood',), ('thimble',)


def FOES():
    import dustbunny, loosethread
    return [dustbunny, loosethread]


def BOSSES():
    import oldfluff
    return [oldfluff]


def ICONS():
    import skillicons_sock
    skillicons_sock.PAINT = skillicons_sock.OWN
    return [skillicons_sock]


def STILLS():
    import story_sock
    story_sock.ALL = tuple(story_sock.SCENES)
    return [story_sock]


def LATER():
    """Step 5 of the map: the rug. The sewing basket is dark by then."""
    import map_stove as m
    return dict(stove_5=('stove', lambda open_way: m.paint(open_way, 5, bright=False)))


def LIDS():
    from tin import R
    return {'rug': ('2c1848 50306c 8054a0 b48ccc e4c8f0 ffffff', R('0c4450 18747c 34b0a8 90ecd4 e0fff4 ffffff'))}


def STICKERS():
    el = lambda u, v, x, y, a, b: np.hypot((u - x) / a, (v - y) / b) < 1

    def sock(u, v):
        """One sock without the other."""
        s = lambda g: (np.abs(u - 3) < 4.6 + g) & (v > -12 - g) & (v < 5) | el(u, v, 3, 5, 4.8 + g, 5.4 + g) | (np.abs(v - 6 - .10 * u) < 4.2 + g) & (u > -8 - g) & (u < 3) | el(u, v, -7.4, 5.4, 4 + g, 4.2 + g)
        return 'd8f4ec', [(s(1.3), '4c3410'), (s(0), 'dcaa3c'), (s(0) & ((np.abs(v + 6) < 1.4) | (np.abs(v + 1) < 1.4)), '8c58b0'), (s(0) & ((v < -9) | (u < -6)), '8c58b0')]

    return dict(rug=sock)


def GEMS():
    from gear import ramp
    return {'seraphinite': ramp('0c2c24', '1c5440', '3c8460', '8cc49c', 'ecfcec')}


SHINE = {'seraphinite': .4}
