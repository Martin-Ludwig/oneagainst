"""The pictures of the act "cherry". acts.py says what may stand here."""
import numpy as np


def FOES():
    import bunting, cheer, rollingpin
    return [bunting, rollingpin, cheer]


def BOSSES():
    """The last one is Auntie Once (auntieonce.py), whom the players know."""
    import bench, firstrule, thecrowd
    from acts import big
    # The figure "bench" is the one on the night train, so the foe goes under another name.
    return [firstrule, thecrowd, (bench, '_foe', bench.frames(), {}), (bench, '_big', big(bench.frames()), {})]


class Flat:
    """The figures of cherrybits.py have no light and no points to hold, build.py wants both."""

    def __init__(self, name): self.name = name

    def __call__(self, p):
        import cherrybits
        a = getattr(cherrybits, self.name)(p)[0]
        return a, np.zeros_like(a), dict(hilt=(0, 0), tip=(0, 0), off=(0, 0))


def FIGURES():
    import cherrybits, youngemil, youngman
    return [('youngemil', youngemil.frames(), youngemil.draw, youngemil.OX, youngemil.OY, youngemil.H), ('youngman', youngman.frames(), youngman.draw, youngman.OX, youngman.OY, youngman.H)] + [(n, F, Flat(f.__name__), ox, oy, h) for n, f, F, w, h, ox, oy in cherrybits.ALL]


def ICONS():
    import skillicons_cherry
    skillicons_cherry.PAINT = skillicons_cherry.OWN
    return [skillicons_cherry]


def STILLS():
    import story_cherry
    story_cherry.ALL = tuple(story_cherry.SCENES)
    return [story_cherry]


def LATER():
    """Step 3 of the map: a morning in a jar, benches around a ring, and a table with a cake."""
    import map_littledoor as m
    return dict(littledoor_3=('littledoor', lambda open_way: m.paint(open_way, 3)))


def PLANETS():
    import act_jar
    return dict(littledoor_3=lambda: act_jar.ball(3))


def LIDS():
    from tin import R
    return {'villagebefore': ('3c3424 7c6c40 b8a45c e4d490 fff4c8 ffffff', R('246468 34a094 7cd8bc ccf8e0 f8fffc ffffff')), 'firstrow': ('1c3454 34608c 6498bc a4ccdc e4f8f8 ffffff', R('8c5418 d09434 f8cc68 fcecac fffce4 ffffff'))}


def STICKERS():
    el = lambda u, v, x, y, a, b: np.hypot((u - x) / a, (v - y) / b) < 1

    def house(u, v):
        """A house whose sign is still empty."""
        w = lambda g: (np.abs(u) < 8 + g) & (v > -2 - g) & (v < 10.4 + g); r = lambda g: (v > -12.4 - g + np.abs(u) * .86) & (v < -.6 + g)
        return 'e8f8e0', [(w(1.4) | r(1.4) & (np.abs(u) < 13), '2c2430'), (w(0), 'fff0cc'), (r(0) & (np.abs(u) < 11.6), 'cc7c5c'), ((np.abs(u) < 3) & (v > 2.6) & (v < 10.4), '3c8c84'), ((np.abs(u) < 3) & (v > -1.4) & (v < 1), 'ffffff')]

    def hat(u, v):
        """One hat out of forty."""
        t = lambda g: (np.abs(u) < 6.4 + g) & (v > -9.4 - g) & (v < 5 + g); b = lambda g: el(u, v, 0, 5.4, 11.6 + g, 3.2 + g)
        return 'fce8d8', [(t(1.4) | b(1.4), '241c34'), (b(0), '34608c'), (t(0), '4c80b0'), (t(0) & (v > .6) & (v < 4), 'f8cc68'), (t(0) & (u < -4) & (v < .6), 'a4ccdc')]

    return dict(villagebefore=house, firstrow=hat)


def GEMS():
    """Cuprite is as red as a ribbon in the talk of the trader, so it is a dark brick here and never the red of the cloth."""
    from gear import ramp
    return {'cuprite': ramp('3c1418', '74281c', 'ac4828', 'd88450', 'f8d0a0'), 'diopside': ramp('0c2c1c', '1c5430', '3c8c4c', '8ccc80', 'ecffd8')}


SHINE = {'cuprite': .4, 'diopside': .8}
