"""The pictures of the act "bottle". acts.py says what may stand here."""
import os, sys, types
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'concept'))         # the stills and the small things need the stage


def FOES():
    import tweezers, gluepot
    return [tweezers, gluepot]


def BOSSES():
    """Finnick."""
    import finnick
    return [finnick]


def ICONS():
    import skillicons_tracks
    return [types.SimpleNamespace(PAINT=skillicons_tracks.OWN)]


def STILLS():
    import story_bottle
    return [story_bottle]


def GEMS():
    """The stone of the bottle, the same colours as in concept/tracks.py."""
    from gear import ramp
    return dict(labradorite=ramp('1c2430', '34505c', '2c8c94', '6cd0c0', '586878'))


SHINE = dict(labradorite=.3)


def PARTS():
    """The tiny sail, hemmed with eleven stitches on either side, as in concept/tracks.py."""
    import story_bottle                                                                          # the materials of the bottle
    from raster import hexc

    def sail(c):
        [c.tube([(x, 34 - 1.2 * abs(x) * .2, 0), (x, 18, 2.4), (x, 4 + 1.4 * np.sin(x / 4), 3)], [2.6], 'sail', new=x == -15) for x in range(-15, 17, 3)]
        [c.mark((sx, y, 6), hexc('c87848'), 4) for sx in (-15, 15) for y in np.arange(6, 32, 2.5)]
    return dict(tiny_sail=story_bottle.made(52, 46, sail, -8, 18, 6)[0])


def MAPS():
    import map_tracks
    return dict(tracks=map_tracks)


def TOWNS():
    """The Rest Stop: a post with three arms, a kettle, a board full of notes, and Emil."""
    def reststop():
        import story_bottle                                                                      # village needs town.py, so only when it is painted
        return story_bottle.rest_stop()
    return dict(reststop=reststop)
