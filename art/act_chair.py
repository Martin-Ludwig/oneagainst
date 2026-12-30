"""The pictures of the act "chair". acts.py says what may stand here."""
import numpy as np


def FOES():
    import curtain, footprint, snowdrift, windowseat
    return [footprint, snowdrift, curtain, windowseat]


def BOSSES():
    import colonel, eraser
    return [eraser, colonel]


def FIGURES():
    """The reflection with three hats, two, one, and none; and somebody who is not a foe at all."""
    import reflection as r, wim
    names = {3: 'reflection', 2: 'reflection_post', 1: 'reflection_wool', 0: 'reflection_none'}
    return [(names[n], r.with_hats(n), r.draw, r.OX, r.OY, r.H) for n in (3, 2, 1, 0)] + [('wim', wim.frames(), wim.draw, wim.OX, wim.OY, wim.H)]


def ICONS():
    import skillicons_chair
    return [skillicons_chair]


def LIDS():
    from tin import R
    return {'whitepage': ('7888b8 a4b4dc ccd8f0 e8eefc fafcff ffffff', R('34508c 5c80bc 94b4e0 c4daf4 ecf6ff ffffff')), 'windows': ('1c2448 34487c 5470a8 84a0d0 bcd0ec f4faff', R('74481c b47c34 e8b85c fce094 fff4c8 ffffff'))}


def STICKERS():
    from tin import rounded
    el = lambda u, v, x, y, a, b: np.hypot((u - x) / a, (v - y) / b) < 1

    def two_halves(u, v):
        """Two halves with a gap between them."""
        v = -v; L = []
        for s in (-1, 1):
            d = (u - v) * s * .707; e = (np.abs(u) < 11.4) & (np.abs(v) < 11.4); L += [(e & (d > 1.2), '8c5428'), (e & (d > 1.2) & (d < 3.2), 'fcd838'), ((np.abs(u) < 9.6) & (np.abs(v) < 9.6) & (d > 3.2), 'f4dcac')]
        return 'dce8fa', L

    def lit_window(u, v):
        """A window with light in it, and from outside a hand."""
        v = -v; L = [(rounded(u, v, 0, 0, 12.6, 13, 1) > 0, '7c5440'), (rounded(u, v, 0, 0, 10.4, 11, .4) > 0, 'ffdc84'), ((np.abs(u) < 10.4) & (np.abs(v - 4.6) < .9), '7c5440'), (el(u, v, 0, -5, 3.6, 3.2), '44588c')]
        return '8ca4d4', L + [((np.abs(u - x - .16 * k * (v + 3)) < 1) & (v > -4) & (v < t), '44588c') for x, k, t in ((-2.8, -1, 1), (-.9, 0, 2.4), (1.1, 0, 2.2), (3, 1, .8))] + [((np.abs(v + 5 - .5 * (u + 4)) < 1.1) & (u > -6) & (u < -2), '44588c')]

    return dict(whitepage=two_halves, windows=lit_window)


def GEMS():
    from gear import ramp
    return {'azurite': ramp('0c1450', '1c3498', '3c64dc', '80a8fc', 'dcecff'), 'apophyllite': ramp('6c98a8', 'a4d0d8', 'd0f0f0', 'ecfcfc', 'ffffff')}


SHINE = {'azurite': .3, 'apophyllite': .5}


def STILLS():
    import story_chair
    story_chair.ALL = tuple(story_chair.SCENES)
    return [story_chair]


def LATER():
    """Step 4 of the map: nothing but white, then a wall of windows and a bench."""
    import map_quietside
    return dict(quietside_4=('quietside', lambda open_way: map_quietside.paint(open_way, 4)))


def PARTS():
    """The one long track and the notebook, as small33 in concept/quiet.py."""
    from story_giant import Stage, f32, rect
    from story_chair import step

    def track(s):
        rect(s, 20, 20, 140, 100, 'e8f0ff')
        for i in range(4): step(s, 36 + 29 * i, 52 + 18 * (i % 2), 2, 0, '7c90cc')

    def book(s):
        rect(s, 20, 20, 110, 140, '1c2448'); rect(s, 24, 24, 106, 136, '34508c'); rect(s, 24, 24, 34, 136, '243868'); rect(s, 46, 44, 96, 70, 'fcf4e0')
        rect(s, 52, 52, 90, 54, '34508c'); rect(s, 52, 60, 80, 62, '34508c'); rect(s, 100, 72, 112, 88, 'd8a040')

    def cut(paint, x1, y1):
        # painted on black and on white: the difference says where nothing is
        a, b = f32(Stage()), f32(Stage()); a.a[:] = 0; b.a[:] = 1; paint(a); paint(b); al = 1 - np.abs(b.a - a.a).mean(-1)
        return np.dstack([np.clip(a.a, 0, 1) * 255, np.where(al > .9, 255, 0)]).astype(np.uint8)[18:y1:2, 18:x1:2]

    return dict(one_long_track=cut(track, 142, 102), his_notebook=cut(book, 114, 142))
