"""The pictures of the act "lamps". acts.py says what may stand here."""
import os, sys
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'concept'))         # the stills and the small things need the stage


def FOES():
    import lanternfish, bollard
    return [lanternfish, bollard]


def BOSSES():
    """Old Tusk, with his table and the chair."""
    import oldtusk
    return [oldtusk]


def STILLS():
    import story_harbour
    story_harbour.ALL = tuple(story_harbour.NAMES)
    return [story_harbour]


def GEMS():
    """The stone of the harbour, the same colours as in concept/tracks.py."""
    from gear import ramp
    return dict(prehnite=ramp('3c5c44', '6c9470', 'a0c89c', 'd0e8c0', 'f0fce4'))


SHINE = dict(prehnite=.12)


def PARTS():
    """The tea bag, as in concept/tracks.py."""
    import story_harbour                                                                         # the materials of the harbour
    from raster import slab

    def bag(c):
        c.hull((0, 9, 0), slab(8, 9, 2, 2), 'whisk'); c.hull((0, 18, 0), slab(5, 2, 1.6, .6), 'whisk'); c.tube([(0, 19, 0), (3, 27, 0), (13, 29, 0), (17, 22, 0)], [.7], 'creamw')
        c.hull((19, 18, 0), slab(4, 5, .6, .6), 'creamw'); c.hull((19, 18, .8), slab(2, 2, .4, .4), 'teal')
    return dict(tea_bag=story_harbour.made(56, 40, bag, -12, 16, 8)[0])


def LATER():
    """The lanterns burn in the harbour of ice."""
    import map_tracks
    return dict(tracks_3=('tracks', lambda open_way: map_tracks.paint(open_way, 3)))
