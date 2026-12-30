"""The pictures of the act "rusk". acts.py says what may stand here."""
import numpy as np


HERO, PARTNER = ('hood',), ('thimble',)


def FOES():
    import crustfoe, raisin
    return [raisin, crustfoe]


def BOSSES():
    import kingantbig
    return [kingantbig]


def ICONS():
    import skillicons_rusk
    return [skillicons_rusk]


def LIDS():
    from tin import R
    return {'crumbs': ('5c3018 a0602c d89c50 f4d08c fff0c8 ffffff', R('1c4028 34743c 64ac50 a8dc80 e8fcc4 ffffff'))}


def STICKERS():
    el = lambda u, v, x, y, a, b: np.hypot((u - x) / a, (v - y) / b) < 1

    def roll(u, v):
        """A roll, and what falls off it."""
        return 'cce8b8', [(el(u, v, 0, -2, 12.6, 8.6), '7c3c14'), (el(u, v, 0, -2.6, 11.4, 7.4), 'dc9840'), (el(u, v, -2, -5, 8, 3.4), 'f8d08c')] + [(np.abs((u - x) - (v + 3) * .5) < 1.3 * (np.abs(v + 3) < 5), 'fff0c8') for x in (-6, 0, 6)] + [(el(u, v, x, y, r, r), 'b8702c') for x, y, r in ((-6, 10, 1.8), (1, 12, 2.2), (7, 9.4, 1.6))]

    return dict(crumbs=roll)


def GEMS():
    from gear import ramp
    return {'magnesite': ramp('6c6878', 'a8a4b0', 'dcd8dc', 'f8f4f0', 'ffffff')}


SHINE = {'magnesite': .2}
