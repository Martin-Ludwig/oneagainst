"""The pictures of the act "giant". acts.py says what may stand here."""
import os, sys
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'concept'))         # the stills and the small things need the stage


def FOES():
    import shoehorn, doorstep
    return [shoehorn, doorstep]


def BOSSES():
    import little
    return [little]


def ICONS():
    import skillicons_tracks
    return [skillicons_tracks]


def LIDS():
    from tin import R
    return {
        'tallorder': ('143028 1c5040 34805c 60ac7c a0d8a4 e8fce0', R('8c6c54 c0a484 e8d4b4 f8ecd4 fffaf0 ffffff')),
    }


def STICKERS():
    from tin import rounded

    def eleven(u, v):
        """A very large hand waves, and on its forefinger sits a very small hat."""
        v = -v; bar = lambda x0, y0, x1, y1, r: np.hypot(u - x0 - np.clip(((u - x0) * (x1 - x0) + (v - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2), 0, 1) * (x1 - x0), v - y0 - np.clip(((u - x0) * (x1 - x0) + (v - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2), 0, 1) * (y1 - y0)) < r
        hand = (rounded(u, v, 0, -3, 4.8, 4.8, 2.4) > 0) | bar(-3.6, 1, -5.4, 6.4, 1.5) | bar(-1.2, 2, -1.2, 9, 1.5) | bar(1.6, 2, 2.4, 8.2, 1.5) | bar(4, 0, 6, 5.4, 1.4) | bar(-4, -4, -8.4, -.4, 1.5); cuff = rounded(u, v, 0, -10, 5.4, 2.6, .8) > 0; rim = rounded(u, v, 0, -7.8, 6, 1.1, .8) > 0
        return 'bce0f4', [(hand, 'f0b898'), (cuff, '4c8c5c'), (rim, 'fcf4dc'), (rounded(u, v, -1.2, 10.4, 3.4, .7, .5) > 0, 'e0a030'), (rounded(u, v, -1.2, 11.8, 1.8, 1.4, .6) > 0, 'e0a030'), (bar(-3, -2, 3, -1, .4), 'c88470')]

    return dict(tallorder=eleven)


def GEMS():
    from gear import ramp
    return dict(amazonite=ramp('0c4850', '1c8080', '40b8ac', 'b8f4e4', 'fcfffc'))


SHINE = dict(amazonite=.2)


def STILLS():
    import story_giant
    story_giant.ALL = tuple(story_giant.NAMES)
    return [story_giant]


def PARTS():
    """The pocket fluff, as in concept/tracks.py."""
    import story_harbour

    def fluff(c):
        c.new(); [c.blob((x, y, z), r, 'liner', new=False) for x, y, z, r in ((0, 13, 0, (17, 11, 12)), (-13, 9, 3, (9, 7, 8)), (13, 10, 2, (10, 8, 8)), (4, 22, 0, (9, 6, 7)))]
        [c.tube([(9 * np.cos(a) + 2, 13 + 6 * np.sin(a), 12), (23 * np.cos(a), 13 + 16 * np.sin(a), 6), (25 * np.cos(a + .3), 13 + 18 * np.sin(a + .3), 3)], [2.6, 1.6, .6], 'liner', new=False) for a in np.arange(0, 6.2, .52)]
        c.tube([(-6, 15, 13), (2, 18, 14), (8, 12, 13)], [.7], 'gold')
    return dict(pocket_fluff=story_harbour.made(60, 48, fluff)[0])


def LATER():
    """The village on the hill."""
    import map_tracks
    return dict(tracks_4=('tracks', lambda open_way: map_tracks.paint(open_way, 4)))
