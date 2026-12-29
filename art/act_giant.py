"""The pictures of the act "giant". acts.py says what may stand here."""
import numpy as np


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
