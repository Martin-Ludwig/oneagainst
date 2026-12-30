"""The pictures of the act "scarf". acts.py says what may stand here."""
import numpy as np


def FOES():
    import lunchpail, punchcard
    return [punchcard, lunchpail]


def BOSSES():
    import overtime
    return [overtime]


def FIGURES():
    import boardbits
    from act_minute import Flat
    return [(n, F, Flat(f.__name__), ox, oy, h) for n, f, F, w, h, ox, oy in boardbits.ALL if n == 'mouldseat']


def ICONS():
    import skillicons_scarf
    skillicons_scarf.PAINT = skillicons_scarf.OWN
    return [skillicons_scarf]


def STILLS():
    import story_scarf
    story_scarf.ALL = tuple(story_scarf.SCENES)
    return [story_scarf]


def LATER():
    """Step 2 of the map: the curtain on the right is open."""
    import map_backstage as m
    return dict(backstage_2=('backstage', lambda open_way: m.paint(open_way, 2)))


def PLANETS():
    import act_minute
    return dict(backstage_2=lambda: act_minute.ball(2))


def LIDS():
    from tin import R
    return {'shifts': ('1c1820 40485c 586878 a8b4c0 f0dcb8 ffffff', R('54240c a04c1c d87c34 f8b464 ffe8b0 ffffff'))}


def STICKERS():
    def whistle(u, v):
        """A steam whistle with a flat cap."""
        body = lambda g: (np.abs(u) < 5.6 + g) & (v > -5 - g) & (v < 11 + g); foot = lambda g: (np.abs(u) < 7.4 + g) & (np.abs(v - 9) < 3 + g); cap = lambda g: (np.hypot(u / (8.4 + g), (v + 6) / (4 + g)) < 1) | ((np.abs(u + 8) < 4 + g) & (np.abs(v + 4.4) < 1.2 + g))
        return 'fce8c0', [(body(1.3) | foot(1.3) | cap(1.3), '2c1810'), (body(0) | foot(0), 'e0a838'), ((np.abs(u + 2.4) < 1) & body(0) & (v < 5), 'fff0b0'), ((np.abs(v - 5) < 1.2) & (u < 3) & body(0), '2c1810'), (cap(0), '748498'), *[(np.hypot(u - x, (v - .6) / 1.3) < 1.2, '2c1810') for x in (-2.4, 2.2)]]
    return dict(shifts=whistle)


def GEMS():
    from gear import ramp
    return {'tektite': ramp('0c1c1c', '24403c', '4c7464', '8cb498', 'dcf4d8')}


SHINE = {'tektite': 0.4}
