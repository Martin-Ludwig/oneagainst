"""The pictures of the act "knock". acts.py says what may stand here."""
import numpy as np


def FOES():
    import floorboard, souppot
    return [floorboard, souppot]


def BOSSES():
    import nightlight
    return [nightlight]


class Flat:
    """The figures of knockbits.py have no light and no points to hold, build.py wants both."""

    def __init__(self, name): self.name = name

    def __call__(self, p):
        import knockbits
        a = getattr(knockbits, self.name)(p)[0]
        return a, np.zeros_like(a), dict(hilt=(0, 0), tip=(0, 0), off=(0, 0))


def FIGURES():
    import knockbits
    return [(n, F, Flat(f.__name__), ox, oy, h) for n, f, F, w, h, ox, oy in knockbits.ALL]


def ICONS():
    import skillicons_knock
    skillicons_knock.PAINT = skillicons_knock.OWN
    return [skillicons_knock]


def STILLS():
    import story_knock
    story_knock.ALL = tuple(story_knock.SCENES)
    return [story_knock]


def LATER():
    """Step 2 of the map: the jar with the old ship."""
    import map_littledoor as m
    return dict(littledoor_2=('littledoor', lambda open_way: m.paint(open_way, 2)))


def PLANETS():
    import act_jar
    return dict(littledoor_2=lambda: act_jar.ball(2))


def LIDS():
    from tin import R
    return {'sleepingship': ('101428 28345c 445884 7088b0 b4cce4 ffffff', R('8c5418 d09434 f8cc68 fcecac fffce4 ffffff'))}


def STICKERS():
    def night(u, v):
        """A round window with a moon in it."""
        r = np.hypot(u, v); m = (np.hypot(u + 1, v) < 6.4) & (np.hypot(u - 2.4, v + 1.4) > 5.4)
        return 'dce8f8', [(r < 13, '141828'), (r < 11.6, '8ca0c4'), (r < 9, '141828'), (r < 8.2, '2c3870'), (m, 'fce8a0'), *[(np.hypot(u - x, v - y) < .9, 'ffffff') for x, y in ((4, -4), (5.4, 2))]]
    return dict(sleepingship=night)


def GEMS():
    from gear import ramp
    return {'dioptase': ramp('0c4038', '148068', '3cb890', '94e4bc', 'ecfff0')}


SHINE = {'dioptase': .6}
