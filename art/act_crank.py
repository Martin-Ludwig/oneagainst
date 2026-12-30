"""The pictures of the act "crank", and the second map of the saga. acts.py says what may stand here."""
import numpy as np


HERO, PARTNER = ('hood',), ('thimble',)


def FOES():
    import battery, driedpen, oldmanual
    return [battery, driedpen, oldmanual]


def BOSSES():
    import knotofbands, sparekey, sugarcoach
    return [knotofbands, sparekey, sugarcoach]


def rubber(p):
    """The band has no light and no points to hold, build.py wants both."""
    import ringband
    a = ringband.draw(p)[0]
    return a, np.zeros_like(a), dict(hilt=(0, 0), tip=(0, 0), off=(0, 0))


def FIGURES():
    import brasscrank, coachclip, ringband
    return [(n, m.frames(), draw, m.OX, m.OY, m.H) for n, m, draw in (('coach_clip', coachclip, coachclip.draw), ('brass_crank', brasscrank, brasscrank.draw), ('ring_band', ringband, rubber))]


def ICONS():
    import skillicons_crank
    skillicons_crank.PAINT = skillicons_crank.OWN
    return [skillicons_crank]


def STILLS():
    import story_crank
    story_crank.ALL = tuple(story_crank.SCENES)
    return [story_crank]


def TOWNS():
    """The drawer's town by the fallen box, the same picture as the quay in act_spoon."""
    def quay():
        import story_spoon                                                                       # village needs town.py, so only when it is painted
        return story_spoon.port_()
    return dict(boxshop=quay)


def MAPS():
    import map_oldsun
    return dict(oldsun=map_oldsun)


def LIDS():
    from tin import R
    return {'bands': ('5c2810 a4541c e08c3c f8c07c ffe8c4 ffffff', R('143c5c 24648c 4c9cc4 a0d8ec e8fcff ffffff')), 'keys': ('3c3014 6c5828 a8904c d8c484 f8ecc4 ffffff', R('2c3458 546494 94a8d0 d0dcf4 ffffff ffffff'))}


def STICKERS():
    el = lambda u, v, x, y, a, b: np.hypot((u - x) / a, (v - y) / b) < 1

    def band(u, v):
        """A bow made of a rubber band."""
        w = np.abs(u); r = lambda x, y, a, b: np.abs(np.hypot((w - x) / a, (v - y) / b) - 1); m = lambda g: (r(6.6, -2, 6.4, 5.4) * 5.6 < 1.5 + g) | ((w < 8) & (np.abs(v - 2 - w * 1.0) < 1.8 + g)) | el(u, v, 0, -.6, 2.8 + g, 3 + g)
        return 'dcecf4', [(m(1.2), '6c300c'), (m(0), 'f09c44'), (el(u, v, 0, -1.4, 1.4, 1.2), 'fce0a8')]

    def key(u, v):
        """A key with a small sun on its bow."""
        r = np.hypot(u, v + 6); m = lambda g: (r < 6.6 + g) | ((np.abs(u) < 1.8 + g) & (v > -1) & (v < 13 + g)) | ((u > 0) & (u < 7 + g) & ((np.abs(v - 11) < 1.8 + g) | (np.abs(v - 5.6) < 1.8 + g)))
        return 'f4ecd4', [(m(1.2), '3c2c10'), (m(0), 'd8a83c'), (r < 3.6, 'f4ecd4'), (r < 2, 'f09c44')]

    return dict(bands=band, keys=key)


def GEMS():
    from gear import ramp
    return {'scapolite': ramp('7c5c14', 'c4982c', 'f0d050', 'fcec98', 'fffce0'), 'staurolite': ramp('241410', '4c2c1c', '7c4c2c', 'b47c4c', 'ecc49c')}


SHINE = {'scapolite': .7, 'staurolite': .3}


def PLANETS():
    """The other side of the same small sky: boards, a drawer, and the sun from above, as far as the map has come (step 1)."""
    return dict(oldsun=lambda: ball(1))


def ball(step=0, lit=False):
    """step: as in map_oldsun.paint."""
    import map_oldsun as m
    from chart import Ball, rgb
    s = Ball(40, 471); s.free = True; s.paint(s.on, ('c4845c', 'dca070', 'f0c08c', 'fcdcac') if lit else ('20243f', '2c3254', '3a4268', '4e5884')); d = s.on & (s.y > .22 + .04 * np.sin(s.x * 7)); s.a[d, :3] = rgb('d0a068' if lit else '6c5458') / 255; s.a[d & (np.sin(s.y * 24) > .96), :3] = rgb('94683c' if lit else '3c2c3c') / 255
    if step > 1: d = s.on & (s.x > .34) & (s.y > -.16) & (s.y < .24); s.a[d, :3] = rgb('e4bc80' if lit else '78645c') / 255
    e = np.hypot((s.x + .22) / .46, (s.y + .30) / .22); d = s.on & (e < 1); s.a[d, :3] = rgb('fcd050' if lit else '0c0e20') / 255; [s.a.__setitem__((s.on & (np.abs(e - r) < .08), slice(0, 3)), rgb('fff4c0' if lit else '4c5684') / 255) for r in (.95, .5)]
    s.light(.6)
    if step > 0: s.put(m, m.town, -.32, .66, .46); s.put(m, m.grove, .36, .66, .44)
    if step > 1: s.put(m, m.broomfield, .80, .12, .36)
    if step > 2: s.put(m, m.flue_, .30, -.10, .38)
    return s.finish('ffd070' if lit else 'fcb860')
