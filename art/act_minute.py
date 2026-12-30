"""The pictures of the act "minute". acts.py says what may stand here."""
import numpy as np


HERO, PARTNER = ('thursday',), ('thursday',)


def FOES():
    import eggtimer, loosespring, secondthought, stagehand
    return [eggtimer, loosespring, stagehand, secondthought]


def BOSSES():
    import auntieonce, theprompter, themillstone
    return [themillstone, theprompter, auntieonce]


class Flat:
    """The figures of boardbits.py have no light and no points to hold, build.py wants both."""

    def __init__(self, name): self.name = name

    def __call__(self, p):
        import boardbits
        a = getattr(boardbits, self.name)(p)[0]
        return a, np.zeros_like(a), dict(hilt=(0, 0), tip=(0, 0), off=(0, 0))


def FIGURES():
    """The small thief who holds the door, and what lies on the way: boardbits.py."""
    import boardbits, nearly
    return [('nearly', nearly.frames(), nearly.draw, nearly.OX, nearly.OY, nearly.H)] + [(n, F, Flat(f.__name__), ox, oy, h) for n, f, F, w, h, ox, oy in boardbits.ALL if n != 'mouldseat']


def ICONS():
    import skillicons_minute
    skillicons_minute.PAINT = skillicons_minute.OWN
    return [skillicons_minute]


def STILLS():
    import story_minute
    story_minute.ALL = tuple(story_minute.SCENES)
    return [story_minute]


def MAPS():
    """Yesterday from behind. What the small cog on it turns like is in map_backstage.wheel."""
    import map_backstage
    return dict(backstage=map_backstage)


def TOWNS():
    """The Green Room has no still of its own: the boards behind the meadow, with nobody on them."""
    def greenroom():
        import story_minute                                                                     # village needs town.py, so only when it is painted
        return story_minute.at_('backmeadow')
    return dict(greenroom=greenroom)


def PLANETS(): return dict(backstage=lambda: ball(1))


def ball(step=1):
    """A ball of boards, as if somebody had only built its back. step: as in map_backstage.paint."""
    import map_backstage as m
    from chart import Ball, rgb
    s = Ball(40, 500); s.free = True; s.paint(s.on, ('6c4c3c', '8c6444', 'ac8250', 'd0a468')); s.a[s.on & (np.abs((s.x * 7) % 1 - .5) > .44), :3] = rgb('4c3028') / 255; d = s.on & (s.y < -.06 + .05 * np.sin(s.x * 5)); s.paint(d, ('342446', '48305e', '5c407a', '745494')); s.a[d & (np.abs((s.x * 4) % 1 - .5) > .40), :3] = rgb('2c1c3c') / 255; e = s.on & (np.abs(s.y + .06 - .05 * np.sin(s.x * 5)) < .04); s.a[e, :3] = rgb('e0b050') / 255
    w = s.on & (np.abs(s.x) < .34) & (s.y > -.66) & (s.y < -.24); s.a[s.on & (np.abs(s.x) < .39) & (s.y > -.71) & (s.y < -.19), :3] = rgb('1c1428') / 255; s.a[w, :3] = rgb('98d4f4') / 255; s.a[w & (s.y < -.52 + .04 * np.sin(s.x * 9)), :3] = rgb('9cd870') / 255
    s.light(.6); s.put(m, m.mill, -.44, .44, .46); s.put(m, m.hills, .36, .50, .46); [s.put(m, f, x, y, k) for i, f, x, y, k in ((2, 'foundry', .66, .02, .40), (3, 'harbour', .04, .14, .36), (4, 'tables', -.62, .02, .38)) if step >= i for f in [getattr(m, f)]]; return s.finish('ffd890')


def LIDS():
    from tin import R
    return {'millworks': ('281c24 6c4a34 a87c50 c8b088 f0e8d0 ffffff', R('1c3440 2c6874 54a8a8 a4e0d4 e8fff8 ffffff')), 'backmeadow': ('302430 6c5038 a8804c c89858 f0d070 fffbe0', R('1c4030 2f7048 80b868 c4e898 f4ffe0 ffffff'))}


def STICKERS():
    el = lambda u, v, x, y, a, b: np.hypot((u - x) / a, (v - y) / b) < 1

    def mill(u, v):
        """A millstone with a moustache."""
        r = np.hypot(u, v); a = np.arctan2(v, u); mo = lambda g: el(u, v, -3.4, 4, 3.8 + g, 1.7 + g) | el(u, v, 3.4, 4, 3.8 + g, 1.7 + g)
        return 'f4e8cc', [(r < 13.4, '2c2030'), (r < 12, 'b8a8a4'), ((r < 11.4) & (r > 8.2) & (np.abs(np.sin(a * 5)) < .3), '685c70'), (r < 7.8, 'd8c8c0'), *[(el(u, v, x, -1.4, 1.4, 2), '2c2030') for x in (-3, 3)], (mo(.8), '685c70'), (mo(0), 'ffffff')]

    def sun(u, v):
        """A sun from behind: two slats and a rope."""
        r = np.hypot(u, v - 2); a = np.arctan2(v - 2, u); ray = lambda g: (r < 12.6 + g) & (np.cos(a * 8) > .3 - g * .2); x = lambda g: (np.abs(np.abs(u) - np.abs(v - 2)) < 1.4 + g) & (r < 7)
        return 'e4f0f4', [((np.abs(u) < 1) & (v < -6), '8c6448'), (ray(1.2) | (r < 9.6), '3c2430'), (ray(0) | (r < 8.4), 'f0c048'), (r < 7, 'c89858'), (x(.8), '3c2430'), (x(0), 'f4d8a8')]

    return dict(millworks=mill, backmeadow=sun)


def GEMS():
    """The one with the spot: it is orange here, because red belongs to the cloth of the two."""
    from gear import ramp
    return {'bloodstone': ramp('0c2c24', '185040', '2c7c5c', '6cb888', 'e08848'), 'hiddenite': ramp('4c6c14', '84a82c', 'bcdc50', 'e4f898', 'ffffe4')}


SHINE = {'bloodstone': .5, 'hiddenite': .9}
