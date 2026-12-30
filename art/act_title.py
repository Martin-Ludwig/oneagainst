"""The pictures of the act "title". acts.py says what may stand here."""
import numpy as np


HERO, PARTNER = ('hood',), ('thimble',)


def FOES():
    import hookandeye, needleguard, ribbonfoe
    return [needleguard, hookandeye, ribbonfoe]


def BOSSES():
    import dukebodkin, madampinking
    return [dukebodkin, madampinking]


def FIGURES():
    import titlesash as t
    return [('title_sash', t.frames(), sash, t.OX, t.OY, t.H)]


def sash(p):
    """A sash has no light of its own and no hands."""
    import titlesash
    a = titlesash.draw(p)[0]
    return a, np.zeros_like(a), dict(hilt=(0, 0), tip=(0, 0), off=(0, 0))


def ICONS():
    import skillicons_title
    skillicons_title.PAINT = skillicons_title.OWN
    return [skillicons_title]


def STILLS():
    import story_title
    story_title.ALL = tuple(story_title.SCENES)
    return [story_title]


def LATER():
    """Step 4 of the map: the sewing basket, the only bright house. Once the act has ended, it is dark."""
    import map_stove as m
    return dict(stove_4=('stove', lambda open_way: m.paint(open_way, 4)), stove_4_dark=('stove', lambda open_way: m.paint(open_way, 4, bright=False)))


def LIDS():
    from tin import R
    return {'pins': ('341c5c 6034a0 9464d0 c49cf0 ecd8ff ffffff', R('5c3818 a06c2c d8a848 f8dc8c fff8d8 ffffff')), 'ribbons': ('0c3c48 18707c 38aca8 88e0d0 d8fcec ffffff', R('5c2448 a04878 dc80a8 fcc0d4 fff0f4 ffffff'))}


def STICKERS():
    el = lambda u, v, x, y, a, b: np.hypot((u - x) / a, (v - y) / b) < 1

    def cushion(u, v):
        """The cushion, and three pins in it."""
        m = [(np.abs((u - x * (6 - v) / 14)) < 1.1 * ((v < 4) & (v > -9)), '6c7894') for x in (-9, 0, 9)] + [(el(u, v, x * 15 / 14, -9, 2.6, 2.6), c) for x, c in ((-9, 'e8a838'), (0, '34b0a8'), (9, 'e8a838'))]
        return 'f4e4b8', m + [(el(u, v, 0, 5, 12.4, 7.4), '34184c'), (el(u, v, 0, 4.6, 11.2, 6.2), '8c58b0'), (el(u, v, -3, 2, 6, 2.4), 'c094dc')]

    def bow(u, v):
        """A bow that is tied for good."""
        w = np.abs(u); return 'fce0ec', [((w > 1) & (w < 9) & (v > 2) & (v < 12) & (np.abs(w - v * .55) < 2.8), '0c4450'), (el(w, v, 7.4, -2, 6.6, 6.2), '0c4450'), (el(w, v, 7.4, -2, 5.4, 5), '34b0a8'), (el(w, v, 7.6, -1.4, 2.4, 2.2), '0c4450'), (el(u, v, 0, -1.4, 3.4, 3.8), '0c4450'), (el(u, v, 0, -1.4, 2.3, 2.7), '90ecd4')]

    return dict(pins=cushion, ribbons=bow)


def GEMS():
    from gear import ramp
    return {'epidote': ramp('0c2410', '1c4c1c', '3c7c2c', '80b850', 'e0f4b0'), 'pietersite': ramp('101c44', '24407c', '6c6c74', 'd49c3c', 'ffecb0')}


SHINE = {'epidote': .4, 'pietersite': .5}
