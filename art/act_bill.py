"""The pictures of the act "bill". acts.py says what may stand here."""
import os
import sys

import numpy as np


def FOES():
    import fineprint, pricegun, tinhelmet
    return [pricegun, tinhelmet, fineprint]


def BOSSES():
    import grabarm, repossessor, unclecarat
    return [repossessor, unclecarat, grabarm]


def FIGURES():
    """The polite man with the hat that he took, and the one who weighs."""
    import mrtare as m, repossessor as r
    return [('repossessor_hat', r.hats(r.frames()), r.draw, r.OX, r.OY, r.H), ('mr_tare', m.frames(), m.draw, m.OX, m.OY, m.H)]


HERO = ('nest', 'hat', 'bigbow')
PARTNER = ('nest', 'sash')


def STILLS():
    """The stills of the act, and the one of the next act that the evenings without a ship need already."""
    from types import SimpleNamespace
    import story_bill, story_piggy
    branch = 'piggy_in_the_gutter'
    return [story_bill, SimpleNamespace(ALL=(branch,), NAMES={branch: branch}, **{branch: getattr(story_piggy, branch)})]


def MAPS():
    import map_nestborough
    return dict(nestborough=map_nestborough)


def TOWNS():
    """The helmet stand, as it stands before anything falls on it."""
    def stand():
        import story_bill
        return story_bill.drop_()
    return dict(helmetstand=stand)


def ICONS():
    import skillicons_bill
    return [skillicons_bill]


def LIDS():
    from tin import R
    return {'drop': ('1c4038 34684c 5c9458 98bc68 d8dc90 fcf8d4', R('74481c b47c34 e8b85c fce094 fff4c8 ffffff')), 'ledger': ('6c3c3c a07058 d0a47c ecd0a4 fcecd0 fffcf4', R('342448 5c4474 8c70a4 bca4cc e8dcf4 ffffff'))}


def STICKERS():
    from tin import rounded
    el = lambda u, v, x, y, a, b: np.hypot((u - x) / a, (v - y) / b) < 1

    def fork(u, v):
        """A fork that stands in moss, head first."""
        v = -v; up = v + 3; s = (np.abs(u) < 1.7) & (up > 0) & (v < 13); return 'd0dc90', [(s | el(u, v, 0, 12, 2.6, 2.6), '6c7ca0'), ((np.abs(u) < 6.4) & (np.abs(v + 3.4) < 2.6), '6c7ca0')] + [((np.abs(u - x) < 1.3) & (v < -3) & (v > -12), '6c7ca0') for x in (-5, 0, 5)] + [((np.abs(u + .7) < .6) & (v > 0) & (v < 12), 'f4f8ff'), (el(u, v, 0, -13.4, 13, 4.4), '3c7450')]

    def sum_(u, v):
        """A sheet with a sum below the line. The paper is longer than the lid."""
        L = [(rounded(u, v, 0, 0, 9.6, 14, 1) > 0, '7c5464'), (rounded(u, v, 0, 0, 8, 13, .4) > 0, 'fffaf0')]
        return 'e8c088', L + [((np.abs(v - y) < .9) & (u > a) & (u < b), '8c70a4') for y, a, b in ((-9, -5, 5), (-5.6, -2, 5), (-2.2, -4, 5), (1.2, 0, 5))] + [((np.abs(v - 4.6) < .7) & (np.abs(u) < 6.4), '5c3c5c'), ((np.abs(v - 9) < 1.8) & (u > -4) & (u < 5), 'c88c2c')]

    return dict(drop=fork, ledger=sum_)


def GEMS():
    from gear import ramp
    return {'heliodor': ramp('8c5c0c', 'd49c1c', 'fcd83c', 'fff090', 'ffffe4'), 'bronzite': ramp('2c1810', '5c3820', '946038', 'd09c60', 'fce4b0')}


SHINE = {'heliodor': .5, 'bronzite': .7}


def PLANETS():
    """One tree has grown round the whole ball."""
    return dict(nestborough=nest)


def nest(step=0):
    """step: as in map_nestborough.paint."""
    import map_nestborough as m
    from chart import Ball, rgb
    s = Ball(46, 341); s.free = True; s.paint(s.on, ('3c7450', '548854', '6c9c58', '8cb464')); d = s.on & (np.hypot(s.x, (s.y + .52) / .8) < .50); s.a[d, :3] = rgb('946850') / 255; g = np.sin(np.arctan2(s.y + 1.3, s.x) * 34) > .5; s.a[d & g, :3] = rgb('6c4840') / 255
    s.light(.55); way = [(-.86, -.30), (-.40, -.10), (0., .02), (.40, -.06), (.84, -.26)]; P = [np.add(a, np.multiply(np.subtract(b, a), t)) for a, b in zip(way, way[1:]) for t in np.linspace(0, 1, 7)[:-1]]
    for x, y in P: s.a[s.on & (np.hypot(s.x - x, s.y - y) < .036), :3] = rgb('fce8b8') / 255
    s.put(m, crown, 0., .97, .60)
    if step > 0: s.put(m, m.bucket_, -.72, .36, .62); s.put(m, m.lane, .66, .52, .62)
    if step > 1: s.put(m, m.gutter, .98, .02, .5)
    if step > 3: s.put(m, m.cabinet, -.95, -.10, .52)
    if step > 4: s.put(m, m.bank, .10, .30, .5)
    return s.finish('fce48c')


def crown():
    """The tree itself: a trunk and four clouds of golden leaves."""
    import map_nestborough as m
    c = m.canvas(70, 80, 0); c.tube([(0, -4, 0), (1, 14, 0), (-1, 30, 0)], [7, 5, 4], 'n bark'); [c.tube([(0, 20, 0), (x, 30, 0)], [2.6, 1.6], 'n bark') for x in (-15, 16)]
    [c.blob(p, r, 'n leaf') for p, r in (((-17, 34, 0), (13, 9, 10)), ((17, 35, 1), (13, 9, 10)), ((0, 44, -1), (16, 12, 11)), ((-3, 33, 5), (11, 7, 7)))]; [c.blob(p, 1.9, 'n lamp') for p in ((-19, 32, 11), (5, 41, 11), (17, 33, 11), (-4, 48, 11))]; return m.cut(c)


def boats():
    """The boat of the post, which stands where the ship stood: assets/boat_menu.png for the main menu and
    assets/boat_chart.png for the star chart. Both are the one of the stills. python3 art/act_bill.py paints them."""
    from PIL import Image
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'concept'))   # the stills stand on its stage.py
    import build, raster, story_piggy
    from raster import hexc
    raster.FINE = 2                                                                 # nothing else is painted by this program
    story_piggy.pic = lambda s, im, x, y, k: im                                     # the boat alone, not in a still
    img = build.sharp(story_piggy.postboat(None, 0, 0)[0]); im = Image.fromarray(img); im = im.crop(im.getbbox()); here = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')
    im.save(os.path.join(here, 'boat_menu.png'), optimize=True)
    a = np.array(im.resize((80, round(im.height * 80 / im.width)), Image.LANCZOS)); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); a = np.pad(a, ((1, 1), (1, 1), (0, 0))); m = a[..., 3] > 0
    a[~m & (np.roll(m, 1, 0) | np.roll(m, -1, 0) | np.roll(m, 1, 1) | np.roll(m, -1, 1))] = (*hexc('181230'), 255)
    Image.fromarray(a).save(os.path.join(here, 'boat_chart.png'), optimize=True)


if __name__ == '__main__': boats()
