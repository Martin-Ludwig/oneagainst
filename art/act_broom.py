"""The pictures of the act "broom". acts.py says what may stand here."""
import numpy as np


HERO, PARTNER = ('hood',), ('thimble',)


def FOES():
    import splinter
    return [splinter]


def BOSSES():
    import thebroom
    return [thebroom]


def FIGURES():
    import broomshadow
    return [('broom_shadow', broomshadow.frames(), broomshadow.draw, broomshadow.OX, broomshadow.OY, broomshadow.H)]


def ICONS():
    import skillicons_broom
    return [skillicons_broom]


def LIDS():
    from tin import R
    return {'floor': ('38200c 6c4420 a87848 d8b888 f4e0bc ffffff', R('2c2438 54486c 8c80a8 c8c0dc f4f0fc ffffff'))}


def STICKERS():
    def floor(u, v):
        """A small broom that sweeps."""
        c, s = np.cos(.42), np.sin(.42); a, b = u * c - v * s, u * s + v * c; m = lambda g: ((np.abs(a) < 1.6 + g) & (b > -14 - g) & (b < 2)) | ((np.abs(a) < 6.4 + g) & (np.abs(b - 2.6) < 2 + g)) | ((b > 3) & (b < 11.4 + g) & (np.abs(a) < 6 + g + .25 * (b - 3)))
        return 'f4ece0', [(m(1.2), '3c2010'), (m(0), 'f0cc6c'), ((np.abs(a) < 1.6) & (b > -14) & (b < 1), '3c9c9c'), ((np.abs(a) < 6.4) & (np.abs(b - 2.6) < 2), 'b87840'), ((b > 5.4) & (b < 11.4) & (np.abs(a) < 6) & (np.abs(np.mod(a, 3) - 1.5) < .5), 'b88430')]

    return dict(floor=floor)


def GEMS():
    from gear import ramp
    return {'goshenite': ramp('7c90a4', 'acc4d4', 'd8ecf4', 'f4fcff', 'ffffff')}


SHINE = {'goshenite': .9}
