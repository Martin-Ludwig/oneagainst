"""The pictures of the act "sink". acts.py says what may stand here."""
import numpy as np


HERO, PARTNER = ('hood',), ('thimble',)


def FOES():
    import bottlebrush, forkpirate, soapbubble
    return [soapbubble, forkpirate, bottlebrush]


def BOSSES():
    import plugboss, spongeboss
    return [spongeboss, plugboss]


def ICONS():
    import skillicons_sink
    skillicons_sink.PAINT = skillicons_sink.OWN
    return [skillicons_sink]


def STILLS():
    import story_sink
    story_sink.ALL = tuple(story_sink.SCENES)
    return [story_sink]


def LATER():
    """Step 2 of the map: the grey sea. Once the act has ended, the lighthouse beside the drain shines."""
    import map_stove as m

    def shines(open_way):
        drain = m.drain; m.drain = lambda light=True: drain(True)
        try: return m.paint(open_way, 2)
        finally: m.drain = drain
    return dict(stove_2=('stove', lambda open_way: m.paint(open_way, 2)), stove_2_lit=('stove', shines))


def LIDS():
    from tin import R
    return {'plates': ('343c5c 5c6c94 94a4c4 c4d0e4 ecf4fc ffffff', R('1c2c58 34549c 6c8cd0 acc4f0 e4f0ff ffffff')), 'whirl': ('10283c 1c5068 3c849c 7cbccc c0e8ec f8ffff', R('3c4664 6c7a98 a8b4cc e0e8f4 ffffff ffffff'))}


def STICKERS():
    el = lambda u, v, x, y, a, b: np.hypot((u - x) / a, (v - y) / b) < 1; bx = lambda u, v, x0, y0, x1, y1: (u > x0) & (u < x1) & (v > y0) & (v < y1)

    def plate(u, v):
        """A plate, and one bubble."""
        return 'fff4c4', [(el(u, v, 0, 1, 12.6, 12.6), '7488b4'), (el(u, v, 0, 1, 11.4, 11.4), 'f4f8ff'), (el(u, v, 0, 1, 9.4, 9.4), '4468b0'), (el(u, v, 0, 1, 7.8, 7.8), 'f4f8ff'), (el(u, v, 0, 1, 5.4, 5.4), 'c4d0e4'), (el(u, v, 9, -9, 4.4, 4.4), '64a4d4'), (el(u, v, 8, -10, 2, 2), 'ffffff')]

    def swirl(u, v):
        """Water that turns round a dark hole."""
        r, a = np.hypot(u, v), np.arctan2(v, u); return 'd4f0f4', [((r < 13) & (np.sin(2 * a + r * .62) > -.1), '3484a4'), ((r < 13) & (np.sin(2 * a + r * .62) > .66), '88ccdc'), (r < 4.2, '10283c')]

    return dict(plates=plate, whirl=swirl)


def GEMS():
    from gear import ramp
    return {'chrysocolla': ramp('0c4c54', '14848c', '3cbcb4', '90e8d4', 'e8fff4'), 'andalusite': ramp('4c2018', '94482c', 'd08450', 'c4c878', 'f8f8d0')}


SHINE = {'chrysocolla': .3, 'andalusite': 1.}
