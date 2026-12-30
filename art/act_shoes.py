"""The pictures of the act "shoes". acts.py says what may stand here."""
import numpy as np


def FOES():
    import droppedfork, tableleg
    return [droppedfork, tableleg]


def BOSSES():
    import hourcandle
    return [hourcandle]


class Flat:
    """The figures of shoebits.py have no light and no points to hold, build.py wants both."""

    def __init__(self, name): self.name = name

    def __call__(self, p):
        import shoebits
        a = getattr(shoebits, self.name)(p)[0]
        return a, np.zeros_like(a), dict(hilt=(0, 0), tip=(0, 0), off=(0, 0))


def FIGURES():
    import shoebits
    return [(n, F, Flat(f.__name__), ox, oy, h) for n, f, F, w, h, ox, oy in shoebits.ALL]


def ICONS():
    import skillicons_shoes
    skillicons_shoes.PAINT = skillicons_shoes.OWN
    return [skillicons_shoes]


def STILLS():
    import story_shoes
    story_shoes.ALL = tuple(story_shoes.SCENES)
    return [story_shoes]


def LATER():
    """Step 4 of the map: the curtain is gone."""
    import map_backstage as m
    return dict(backstage_4=('backstage', lambda open_way: m.paint(open_way, 4)))


def PLANETS():
    import act_minute
    return dict(backstage_4=lambda: act_minute.ball(4))


def LIDS():
    from tin import R
    return {'underneath': ('2c1818 6c3c2c a86444 dc9c64 fce0a8 ffffff', R('6c4c1c b08430 f0c050 fce498 fffce0 ffffff'))}


def STICKERS():
    def shoe(u, v):
        """A party shoe with a buckle."""
        f = lambda g: ((np.hypot((u - 3) / (8.4 + g), (v - 4) / (4.6 + g)) < 1) | (np.abs(u + 4) < 5 + g) & (v > -8 - g)) & (v < 6 + g); sole = lambda g: (np.abs(u - 1) < 10.4 + g) & (np.abs(v - 7.4) < 1.4 + g)
        return 'fce8c0', [(f(1.4) | sole(1.4), '241828'), (f(0), '7058a4'), (f(0) & (v < -4.6), 'fff4e0'), (sole(0), 'c08850'), ((np.abs(u - 1) < 2.6) & (np.abs(v - 1) < 2.4), 'f0c050'), ((np.abs(u - 1) < 1.) & (np.abs(v - 1) < .9), '7058a4')]
    return dict(underneath=shoe)


def GEMS():
    from gear import ramp
    return {'wulfenite': ramp('8c3c0c', 'd0701c', 'f4a438', 'fcd47c', 'fff8d4')}


SHINE = {'wulfenite': 0.6}
