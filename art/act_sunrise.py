"""The pictures of the act "sunrise". acts.py says what may stand here."""
import numpy as np


HERO, PARTNER = ('hood',), ('thimble',)


def FOES():
    import matchguard, sootmite
    return [matchguard, sootmite]


def BOSSES():
    import captainflint, crumbboss, sootking
    return [captainflint, sootking, crumbboss]


class Flat:
    """The figures of lampbits.py have no light and no points to hold, build.py wants both."""

    def __init__(self, name): self.name = name

    def __call__(self, p):
        import lampbits
        a = getattr(lampbits, self.name)(p)[0]
        return a, np.zeros_like(a), dict(hilt=(0, 0), tip=(0, 0), off=(0, 0))


def FIGURES():
    """The lamp over the ring and what glows in the dark, the second door in the galley: lampbits.py. The crank is in act_crank.py."""
    import lampbits
    return [(n, F, Flat(f.__name__), ox, oy, h) for n, f, F, w, h, ox, oy in lampbits.ALL]


def ICONS():
    import skillicons_sunrise
    skillicons_sunrise.PAINT = skillicons_sunrise.OWN
    return [skillicons_sunrise]


def STILLS():
    import story_sunrise
    story_sunrise.ALL = tuple(story_sunrise.SCENES)
    return [story_sunrise]


def MAPS():
    """The small sky has turned what its map turns since act_crank.py."""
    import map_oldsun
    return dict(oldsun=map_oldsun)


def LATER():
    """Step 3 of the small sky, up the stove. From six o'clock on the sun is on, there and over the drawer's neighbours."""
    import map_oldsun as small, map_stove as stove
    return dict(oldsun_3=('oldsun', lambda open_way: small.paint(open_way, 3)), oldsun_3_lit=('oldsun', lambda open_way: small.paint(open_way, 3, True)),
                stove_5_lit=('stove', lambda open_way: stove.paint(open_way, 5, lit=True)))


def PLANETS():
    import act_crank, act_spoon
    return dict(oldsun_3=lambda: act_crank.ball(3), oldsun_lit=lambda: act_crank.ball(3, lit=True), stove_lit=lambda: act_spoon.ball(5, lit=True))


def LIDS():
    from tin import R
    return {'ovendoor': ('10142c 283054 48507c 7c88b4 c0cce8 ffffff', R('3c1c0c 84481c c88434 f0c068 fff0c0 ffffff')), 'flue': ('14142a 303050 50527c 8488b0 c4c8e4 ffffff', R('544420 947c34 d4b858 f8e898 fffce0 ffffff'))}


def STICKERS():
    el = lambda u, v, x, y, a, b: np.hypot((u - x) / a, (v - y) / b) < 1

    def oven(u, v):
        """A small helmet with a plume."""
        m = lambda g: (el(u, v, 0, 5, 11 + g, 10 + g) & (v < 6 + g)); b = lambda g: (np.abs(u + 1) < 14 + g) & (np.abs(v - 6.4) < 1.8 + g); p = lambda g: (np.abs(np.hypot((u - 1) / 10, (v + 2) / 10) - 1) < .26 + g / 10) & (v < -2 + g) & (u > -10)
        return 'e4e8f4', [(m(1.2) | b(1.2) | p(1.2), '3c2010'), (p(0), 'e88430'), (m(0), 'e0b044'), (b(0), 'f8e08c'), (el(u, v, -4, 1, 2.4, 3), 'fff8e0')]

    def soot(u, v):
        """A clump of soot with two eyes and a crown."""
        r = np.hypot(u, v - 3); a = np.arctan2(v - 3, u); m = lambda g: r < 9 + g + 1.6 * np.sin(a * 9); c = lambda g: (np.abs(u) < 6.4 + g) & (v < -4) & (v > -13 - g + 4 * np.abs(((u + 40) % 5) / 2.5 - 1))
        return 'f4ecd4', [(m(1.2) | c(1.2), '10101f'), (c(0), 'e8b848'), (m(0), '484a78'), *[(el(u, v, x, 2, 3, 3.6), 'ffffff') for x in (-3.4, 3.4)], *[(el(u, v, x, 2.6, 1.4, 1.8), '10101f') for x in (-4, 2.8)]]

    return dict(ovendoor=oven, flue=soot)


def GEMS():
    from gear import ramp
    return {'sphene': ramp('4c5c10', '8ca020', 'c8dc3c', 'ecf88c', 'ffffd8'), 'schorl': ramp('08080f', '181824', '34344c', '686c8c', 'c8d0e8')}


SHINE = {'sphene': .9, 'schorl': .5}
