"""The pictures of the act "jar". acts.py says what may stand here."""
import numpy as np


def FOES():
    import jamjar
    return [jamjar]


def BOSSES():
    import fullestjar, nearlyboss, rushhour
    return [fullestjar, nearlyboss, rushhour]


class Flat:
    """The figures of jarbits.py have no light and no points to hold, build.py wants both."""

    def __init__(self, name): self.name = name

    def __call__(self, p):
        import jarbits
        a = getattr(jarbits, self.name)(p)[0]
        return a, np.zeros_like(a), dict(hilt=(0, 0), tip=(0, 0), off=(0, 0))


def FIGURES():
    import jarbits
    return [(n, F, Flat(f.__name__), ox, oy, h) for n, f, F, w, h, ox, oy in jarbits.ALL]


def ICONS():
    import skillicons_jar
    skillicons_jar.PAINT = skillicons_jar.OWN
    return [skillicons_jar]


def STILLS():
    import story_jar
    story_jar.ALL = tuple(story_jar.SCENES)
    return [story_jar]


def TOWNS():
    """Fenna's ferry with nobody on it."""
    def soupferry():
        import story_jar                                                                       # village needs town.py, so only when it is painted
        return story_jar.ferry()
    return dict(soupferry=soupferry)


def MAPS():
    """The shelves behind the little door."""
    import map_littledoor
    return dict(littledoor=map_littledoor)


def PLANETS(): return dict(littledoor=lambda: ball(1))


def ball(step=1):
    """A ball of shelves with a little house on top. step: as in map_littledoor.paint."""
    import map_littledoor as m
    from chart import Ball, rgb
    s = Ball(40, 540); s.free = True; s.paint(s.on, ('4c3440', '64483c', '84604c', 'a87c58')); r = np.random.default_rng(4); c8 = lambda c: rgb(c) / 255
    for j, y in enumerate((-.50, -.10, .30, .70)):
        b = s.on & (np.abs(s.y + y) < .045); s.a[s.on & (np.abs(s.y + y) < .07), :3] = c8('24182c'); s.a[b, :3] = c8('e0b070')
        for i, x in enumerate(np.arange(-.86, .9, .27)): h = .24 + .04 * r.random(); m_ = s.on & (np.abs(s.x - x) < .10) & (-s.y > y - .07 - h) & (-s.y < y - .06); s.a[s.on & (np.abs(s.x - x) < .125) & (-s.y > y - .10 - h) & (-s.y < y - .06), :3] = c8('24182c'); s.a[m_, :3] = c8(('8cd0dc', 'fce090', 'b4e4d8', 'f0c0d8')[int(r.integers(4))]); s.a[m_ & (-s.y < y - h), :3] = c8(('c06898', '4c9c94', 'd8a034')[(i + j) % 3])
    s.light(.6); s.put(m, m.little, -.06, .66, .50); s.put(m, m.halfnight, .62, .36, .36)
    for i, q in enumerate((('sleepingship', -.64, .30, .34), ('villagebefore', -.02, .10, .34), ('rushhour', -.46, -.20, .32))):
        if step >= i + 2: s.put(m, m.LATER[i + 2][q[0]], *q[1:])
    return s.finish('b8e8ec')


def LIDS():
    from tin import R
    return {'cuckoohouse': ('241828 5c3848 9c5c78 d88cac f8c8d8 ffffff', R('1c4c54 2c8088 64c4c0 b8f0e4 f4fffc ffffff'))}


def STICKERS():
    def jar(u, v):
        """A jar with a small cuckoo in it."""
        el = lambda x, y, a, b: np.hypot((u - x) / a, (v - y) / b) < 1; g = lambda e: (np.abs(u) < 8.4 + e) & (v > -6 - e) & (v < 12 + e); l = lambda e: (np.abs(u) < 7.4 + e) & (v > -11 - e) & (v < -6.4 + e)
        return 'fce8f0', [(g(1.4) | l(1.4), '241828'), (g(0), 'a4dce0'), (l(0), 'c06898'), (l(0) & (v < -9.4), 'f0b0d0'), (el(0, 5, 5, 4.6), '4c6c94'), (el(0, 5, 4, 3.6), 'c8dcf0'), (el(-2, 1, 3.4, 3.2), 'c8dcf0'), (el(-6, 2, 2.4, 1.1), 'e8a030'), (el(-3, .4, .9, 1.1), '241828'), ((np.abs(u - 6.6) < .8) & (v > -4) & (v < 9), 'ffffff')]
    return dict(cuckoohouse=jar)


def GEMS():
    from gear import ramp
    return {'rhodochrosite': ramp('6c2850', 'b05484', 'e88cb4', 'fcc4d8', 'fff0f4')}


SHINE = {'rhodochrosite': 0.4}
