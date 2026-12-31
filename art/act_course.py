"""The pictures of the act "course". acts.py says what may stand here."""
import numpy as np

# the look of the eighth saga: his apron and her knotted cape with the tea towel (tablewear.py)
HERO, PARTNER = ('course',), ('course',)


class Flat:
    """The figures of coursebits.py have no light and no points to hold, build.py wants both."""

    def __init__(self, name, module='coursebits'): self.name, self.module = name, module

    def __call__(self, p):
        import importlib
        a = getattr(importlib.import_module(self.module), self.name)(p)[0]
        return a, np.zeros_like(a), dict(hilt=(0, 0), tip=(0, 0), off=(0, 0))


def flat(module, name):
    """The same for the small things of a later act that lie in a file of their own."""
    return Flat(name, module)


def FOES():
    import glassbell, pricesticker, prizepea, radish, stallawning
    return [radish, pricesticker, stallawning, glassbell, prizepea]


def BOSSES():
    """Old Onion has five states, c4_ to c0_ in front of its poses. The Crust: cold_ and gold_. Miss Thyme: n_ once she has no list."""
    import missthyme, oldonion, thecrust
    return [oldonion, thecrust, missthyme]


# the keys of core/content_dish.go, in the order of coursebits.DISHES without the empty plate
DISHES = ('radish_surprise', 'pea_for_two', 'emils_crust', 'captains_noodles', 'salted_toast', 'lemon_face', 'thimble_stew',
          'bread_pudding', 'long_chew', 'cherry_something', 'lawn_salad', 'quiet_pickle', 'pocket_lunch')


def FIGURES():
    import coursebits
    out = [(n, F, Flat(f.__name__), ox, oy, h) for n, f, F, w, h, ox, oy in coursebits.ALL if n != 'dish']
    ox, oy, h = next((ox, oy, h) for n, f, F, w, h, ox, oy in coursebits.ALL if n == 'dish')
    plates = {key: [dict(k=k)] for key, k in zip(DISHES, coursebits.DISHES[1:])}
    return out + [('dishes', dict(idle=[dict(k='empty')], plate=[dict(k='empty')], **plates), Flat('dish'), ox, oy, h)]


def ICONS():
    import skillicons_course
    skillicons_course.PAINT = skillicons_course.OWN
    return [skillicons_course]


def STILLS():
    import story_course
    story_course.ALL = tuple(story_course.SCENES)
    return [story_course]


def TOWNS():
    """The stall of the trader, who minds the back table."""
    def table():
        import story_course                                                                      # village needs town.py, so only when it is painted
        return story_course.course_forty_apples()
    return dict(backtable=table)


def MAPS():
    """A menu card. sevencourses is quite grey, act 58 is not finished yet."""
    import map_sevencourses
    return dict(sevencourses=map_sevencourses)


def LATER():
    """The first course is finished and has colour, the place of the second one stands there."""
    import map_sevencourses as m
    return dict(sevencourses_1=('sevencourses', lambda open_way: m.paint(open_way, 1)))


def PLANETS(): return dict(sevencourses=lambda: ball(0), sevencourses_1=lambda: ball(1))


def ball(step=0):
    """A table that is a ball: a cloth with checks, a menu card on it, and as many dishes as there are finished courses. step: as in map_sevencourses.paint."""
    import map_sevencourses as m
    from chart import Ball, rgb
    s = Ball(40, 580); s.free = True; c8 = lambda c: rgb(c) / 255; s.paint(s.on, ('3c7480', '4c8890', '5c98a0')); q = (np.floor((s.x + 9) / .16) + np.floor((s.y + 9) / .16)) % 2 == 0; s.a[s.on & q, :3] = c8('f4ecd4'); w = lambda g: s.on & (np.abs(s.x * .98 + s.y * .20) < .62 + g) & (np.abs(s.y * .98 - s.x * .20) < .42 + g); s.a[w(.05), :3] = c8('241c30'); s.a[w(0), :3] = c8('fff4d8'); s.a[w(-.05) & ~w(-.08), :3] = c8('c89438')
    s.light(.6); T = [(m.market, -.34, .20, .44), (m.potdeck, .42, .12, .38), (m.shaker, .30, .62, .34), (m.icehouse, -.34, .66, .38)]
    for i, (f, x, y, k) in enumerate(T): s.put(m, f if i < step else m.cover, x, y, k)
    return s.finish('fce4b0')


def LIDS():
    from tin import R
    return {'tasteless': ('3c3c34 6c7058 a0a880 ccd0a8 f0f0d8 ffffff', R('1c4c54 34848c 74bcb8 bce4d8 f4fff8 ffffff')), 'larder': ('2c2044 544074 8c74b0 bca8dc e8dcf8 ffffff', R('8c5418 d09434 f8cc68 fcecac fffce4 ffffff'))}


def STICKERS():
    el = lambda u, v, x, y, a, b: np.hypot((u - x) / a, (v - y) / b) < 1

    def apple(u, v):
        """A green apple, and nothing beside it."""
        b = lambda g: el(u, v, -2.6, 1.6, 6.4 + g, 8 + g) | el(u, v, 2.6, 1.6, 6.4 + g, 8 + g)
        return 'fff0d0', [(b(1.4) | ((np.abs(u - .4) < 1.8) & (v > -12) & (v < -4)) | el(u, v, 5, -8.4, 4.6, 2.8), '2c3424'), (b(0), '88b044'), (el(u, v, -4.4, -1.6, 2, 2.6), 'e0f0a0'), ((np.abs(u - .4) < .8) & (v > -11) & (v < -5), '8c5c3c'), (el(u, v, 5, -8.4, 3.4, 1.6), '5c9c4c')]

    def bell(u, v):
        """A pea on a cushion under glass."""
        g = lambda r: (np.hypot(u, np.minimum(0, v + 1)) < 9 + r) & (v < 8 + r)
        return 'd8c8f0', [(g(1.6), '2c2440'), (el(u, v, 0, -11.4, 2, 2), '2c2440'), (g(0), 'dcf4f8'), ((np.abs(u) < 7.4) & (v > 4) & (v < 8), '8c74c4'), (el(u, v, 0, .6, 4.2, 4.2), '7cb848'), (el(u, v, -1.4, -1, 1.4, 1.4), 'd4f0a0'), ((np.abs(u + 6.4) < .8) & (v > -5) & (v < 2), 'ffffff')]

    return dict(tasteless=apple, larder=bell)


def GEMS():
    from gear import ramp
    return {'thulite': ramp('6c2c44', 'b85878', 'e88ca8', 'fcc4d4', 'fff0f4'), 'taaffeite': ramp('3c2c54', '74589c', 'ac8cd0', 'dcc4f4', 'fbf4ff')}


SHINE = {'thulite': .4, 'taaffeite': .9}


def PARTS():
    """What the two find: the shopping list, and a very small shoe."""
    import coursebits
    return dict(shopping_list=coursebits.found('list'), very_small_shoe=coursebits.found('shoe'))
