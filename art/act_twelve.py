"""The pictures of the act "twelve". acts.py says what may stand here."""
import numpy as np


class Flat:
    """The figures of twelvebits.py have no light and no points to hold, build.py wants both."""

    def __init__(self, draw): self.draw = draw

    def __call__(self, p):
        a = self.draw(p)[0]
        return a, np.zeros_like(a), dict(hilt=(0, 0), tip=(0, 0), off=(0, 0))


def FOES():
    import leftoverminute, snooze
    return [snooze, leftoverminute]


def BOSSES():
    """The last one is Rush Hour (rushhour.py), whom the players know. m1_ to m3_ in front of its poses: as much of it has been fetched."""
    import elevenfiftynine, rushhour, thepile
    return [elevenfiftynine, thepile, rushhour]


def FIGURES():
    import twelvebits
    return [(n, F, Flat(f), ox, oy, h) for n, f, F, w, h, ox, oy in twelvebits.ALL]


def ICONS():
    import skillicons_twelve
    skillicons_twelve.PAINT = skillicons_twelve.OWN
    return [skillicons_twelve]


def STILLS():
    import story_twelve
    story_twelve.ALL = tuple(story_twelve.SCENES)
    return [story_twelve]


def LATER():
    """Step 4 of the map, the last one: stairs in a jar, a heap of cog wheels, and the big clock with its small door."""
    import map_littledoor as m
    return dict(littledoor_4=('littledoor', lambda open_way: m.paint(open_way, 4)))


def PLANETS():
    import act_jar
    return dict(littledoor_4=lambda: act_jar.ball(4))


def LIDS():
    from tin import R
    return {'lastminute': ('141838 2c3468 505ca0 8c98d0 d0d8f4 ffffff', R('8c5c14 d8a034 fcd868 fcf0b4 fffce4 ffffff')), 'timepile': ('3c2820 7c5434 b8885c e4c08c fcecc8 ffffff', R('1c4c74 3884b4 80c0e0 ccecf8 f4fcff ffffff'))}


def STICKERS():
    el = lambda u, v, x, y, a, b: np.hypot((u - x) / a, (v - y) / b) < 1

    def seg(u, v, x0, y0, x1, y1, w): t = np.clip(((u - x0) * (x1 - x0) + (v - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2), 0, 1); return np.hypot(u - x0 - t * (x1 - x0), v - y0 - t * (y1 - y0)) < w

    def dial(u, v):
        """One minute to twelve."""
        return 'fff4c8', [(el(u, v, 0, 0, 12.4, 12.4), '1c1c3c'), (el(u, v, 0, 0, 11, 11), 'd8a034'), (el(u, v, 0, 0, 8.8, 8.8), 'fffbe8'), (seg(u, v, 0, 1, -1.6, -7, 1.), '2c3468'), (seg(u, v, 0, 1, .4, -4.4, 1.5), '2c3468'), (el(u, v, 0, 1, 2, 2), 'd8a034')]

    def bag(u, v):
        """A suitcase on which it snows."""
        b = lambda g: (np.abs(u) < 10 + g) & (v > -2 - g) & (v < 9.6 + g); h = (np.abs(u) < 4.6) & (v > -5.4) & (v < -1) & ~((np.abs(u) < 2.4) & (v > -3.2))
        return 'c8e8f8', [(b(1.4) | h, '2c2430'), (b(0), 'c08048'), (b(0) & (np.abs(np.abs(u) - 6) < 1.3), 'fce0a0'), (b(0) & (v < .4), 'ffffff'), (el(u, v, -7, -8, 1.6, 1.6) | el(u, v, 7, -9, 1.6, 1.6) | el(u, v, 0, -10.4, 1.6, 1.6), 'ffffff')]

    return dict(lastminute=dial, timepile=bag)


def GEMS():
    from gear import ramp
    return {'barite': ramp('5c4424', 'a47c44', 'dcb878', 'f8e4b4', 'fffcec'), 'enstatite': ramp('2c3424', '5c6c44', '94a868', 'ccdc9c', 'f8ffe0')}


SHINE = {'barite': .5, 'enstatite': .7}


def SOUVENIRS():
    """The minute that they would take twice. Only one of the three ever hangs."""
    def small(k):
        def paint():
            from PIL import Image
            import twelvebits
            im = Image.fromarray(np.asarray(twelvebits.minute(dict(k=k))[0])).resize((24, 19), Image.BOX); a = np.asarray(im).copy(); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); return a
        return paint
    return dict(twice_landing=small(0), twice_breakfast=small(1), twice_feast=small(2))
