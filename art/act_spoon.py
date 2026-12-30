"""The pictures of the act "spoon". acts.py says what may stand here."""
import numpy as np


HERO, PARTNER = ('hood',), ('thimble',)


def FOES():
    import harbourpin, lampreader, pepperguard
    return [pepperguard, harbourpin, lampreader]


def BOSSES():
    import dockmaster, kickwheel, lordmatchbox
    return [dockmaster, lordmatchbox, kickwheel]


def FIGURES():
    """Those who live behind the stove, the five who travel along in the pocket, and somebody who is suddenly tall."""
    import bighopper, riders, smalls as s
    return [(f'small_{w}' if len(w) == 1 else w, s.frames(w), s.draw, s.OX, s.OY, s.H) for w in s.WHO] + [('riders', riders.frames(), riders.draw, riders.OX, riders.OY, riders.H), ('tall_hopper', bighopper.frames(), bighopper.draw, bighopper.OX, bighopper.OY, bighopper.H)]


def ICONS():
    import skillicons_spoon
    return [skillicons_spoon]


def STILLS():
    import story_spoon
    return [story_spoon]


def TOWNS():
    """The quay by the fallen box, as it is painted for the fights."""
    def quay():
        import story_spoon                                                                       # village needs town.py, so only when it is painted
        return story_spoon.port_()
    return dict(freshbox=quay)


def MAPS():
    import map_stove
    return dict(stove=map_stove)


def LIDS():
    from tin import R
    return {'sootport': ('141c3c 283c70 4c68a4 88a4d0 c4d8f0 ffffff', R('4c2c14 9c6420 dca038 fcd870 fffad0 ffffff')), 'match': ('1c1c38 34345c 5c5c8c 9090b8 cccce4 ffffff', R('74340c c86820 f4a044 fcd490 fff4d8 ffffff'))}


def STICKERS():
    el = lambda u, v, x, y, a, b: np.hypot((u - x) / a, (v - y) / b) < 1; bx = lambda u, v, x0, y0, x1, y1: (u > x0) & (u < x1) & (v > y0) & (v < y1)

    def boat(u, v):
        """A spoon with a leaf for a sail."""
        return 'dcecfc', [(bx(u, v, -3, -13, -1.4, 6), 'a86c2c'), (el(u, v, 2, -4, 6, 9) & (u > -1), '4c9450'), (el(u, v, 3.6, -4, 3.6, 7) & (u > 1), '8cc868'), (el(u, v, -2, 7, 9, 4) & (v > 5.6), '7484a4'), (bx(u, v, 6, 5, 14, 7.4), '7484a4'), (bx(u, v, -10, 5, 6, 6.6), 'f4f8ff'), (bx(u, v, -13, 11, 13, 12.6), '6c94d0')]

    def match(u, v):
        """One match, and it is lit."""
        return '34345c', [(bx(u, v, -1.6, -1, 1.6, 13), 'e4c090'), (el(u, v, 0, -5, 6, 8), 'f08c28'), (el(u, v, 0, -3.6, 4, 5.6), 'fccc54'), (el(u, v, 0, -2.6, 2, 3.4), 'fffbe0'), (el(u, v, 0, 0, 2.2, 2), 'c86420')]

    return dict(sootport=boat, match=match)


def GEMS():
    from gear import ramp
    return {'dumortierite': ramp('1c2c78', '3450b4', '6484e0', 'a8c4f8', 'ecf4ff'), 'vesuvianite': ramp('3c3818', '6c6c28', 'a0a440', 'd4d47c', 'fcfcd0')}


SHINE = {'dumortierite': .5, 'vesuvianite': 1.1}


def PLANETS():
    """A small sky for itself: iron, a few lamps, and a round black lid. Later steps of ball() come with their acts."""
    return dict(stove=ball)


def ball(step=0, lit=False):
    """step: as in map_stove.paint."""
    import map_stove as m
    from chart import Ball, rgb
    s = Ball(40, 421); s.free = True; s.paint(s.on, ('a86c54', 'c48464', 'dca078', 'f0c494') if lit else ('1c2040', '282e54', '363e6a', '4a5484')); g = np.sin(s.x * 16) > .985; s.a[s.on & g, :3] = rgb('80503c' if lit else '10122a') / 255
    if step > 1: d = s.on & (np.hypot((s.x - .55) / .42, (s.y - .10) / .34) < 1); s.a[d, :3] = rgb('64b0bc' if lit else '5c7494') / 255
    if step > 2: d = s.on & (np.hypot((s.x + .05) / .28, (s.y - .06) / .24) < 1); s.a[d, :3] = rgb('d8c070' if lit else '7c6454') / 255
    if step > 3: d = s.on & (np.hypot((s.x + .55) / .34, (s.y - .10) / .34) < 1); s.a[d, :3] = rgb('dcb088' if lit else '64547c') / 255
    if step > 4: d = s.on & (np.hypot((s.x - .32) / .44, (s.y + .52) / .18) < 1); s.a[d, :3] = rgb('b888bc' if lit else '7c4c88') / 255
    e = np.hypot((s.x + .34) / .40, (s.y + .52) / .24); d = s.on & (e < 1); s.a[d, :3] = rgb('fcd050' if lit else '0c0e20') / 255; s.a[s.on & (np.abs(e - .96) < .09), :3] = rgb('fff4c0' if lit else '4c5684') / 255; s.a[s.on & (np.abs(e - .5) < .09), :3] = rgb('fff4c0' if lit else '2c3458') / 255
    s.light(.6)
    if step > 0: s.put(m, m.port, -.30, .62, .5); s.put(m, m.street, .40, .62, .46)
    if step > 1: s.put(m, m.pan_, .86, .02, .46)
    if step > 3: s.put(m, lambda: m.basket(step == 4), -.84, .06, .44)
    return s.finish('ffd070' if lit else 'fcb860')
