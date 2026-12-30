"""The pictures of the act "plank". acts.py says what may stand here."""
import numpy as np


def FOES():
    import lifebuoy, slosh, ticketgull
    return [lifebuoy, ticketgull, slosh]


def BOSSES():
    import bucketchain, loudestgull, thetidetable
    return [thetidetable, loudestgull, bucketchain]


class Flat:
    """The figures of plankbits.py have no light and no points to hold, build.py wants both."""

    def __init__(self, name): self.name = name

    def __call__(self, p):
        import plankbits
        a = getattr(plankbits, self.name)(p)[0]
        return a, np.zeros_like(a), dict(hilt=(0, 0), tip=(0, 0), off=(0, 0))


def FIGURES():
    """plankbits: the signs of the rules. The captain without his beard sits in the last row."""
    import oldcaptain as o, plankbits
    return [(n, F, Flat(f.__name__), ox, oy, h) for n, f, F, w, h, ox, oy in plankbits.ALL] + [('young_captain', o.younger(), o.draw, o.OX, o.OY, o.H)]


def ICONS():
    import skillicons_plank
    skillicons_plank.PAINT = skillicons_plank.OWN
    return [skillicons_plank]


def STILLS():
    import story_plank
    story_plank.ALL = tuple(story_plank.SCENES)
    return [story_plank]


def LATER():
    """Step 3 of the map: the curtain is open as far as the boxes."""
    import map_backstage as m
    return dict(backstage_3=('backstage', lambda open_way: m.paint(open_way, 3)))


def PLANETS():
    import act_minute
    return dict(backstage_3=lambda: act_minute.ball(3))


def LIDS():
    from tin import R
    return {'fullharbour': ('14283c 2c6084 4c94bc 94d0e0 f0e8c8 ffffff', R('74340c b4601c e8984c fcc888 fff0c0 ffffff')), 'frontseats': ('3c2818 80542c c08c50 e8bc80 fce8b8 ffffff', R('14385c 2c6c9c 4ca0cc 98d8ec e0f8fc ffffff'))}


def STICKERS():
    def ring(u, v):
        """A life ring with four bands."""
        d = np.hypot(u, v); a = np.arctan2(v, u); f = lambda g: (d < 10.4 + g) & (d > 4.6 - g)
        return 'e4f4f0', [(f(1.4), '14283c'), (f(0), 'fcf8f0'), (f(0) & (np.abs(((a + .4) % 1.5708) - .785) < .36), 'e8883c'), (f(0) & (np.abs(d - 9) < .8) & (u + v < -4), 'ffffff')]

    def chair(u, v):
        """A chair from behind, with a number on it."""
        back = lambda g: (np.abs(u) < 8 + g) & (np.abs(v + 3) < 5.4 + g); legs = lambda g: (np.abs(np.abs(u) - 7) < 1.1 + g) & (v > -10 - g) & (v < 11 + g)
        return 'dcecf0', [(back(1.4) | legs(1.4), '3c2818'), (legs(0), 'a87850'), (back(0), '4c94bc'), (back(0) & (np.abs(v + 3) < 2.6), 'fff8ec'), ((np.abs(u) < .9) & (np.abs(v + 3) < 2.4), '3c2818')]
    return dict(fullharbour=ring, frontseats=chair)


def GEMS():
    from gear import ramp
    return {'lazulite': ramp('14245c', '2c4ca4', '5484dc', '94c0f8', 'e4f4ff'), 'phenakite': ramp('5c6474', '94a4b4', 'c8d8e0', 'ecf6f8', 'ffffff')}


SHINE = {'lazulite': 0.4, 'phenakite': 0.8}
