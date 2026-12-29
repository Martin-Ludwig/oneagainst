"""The pictures of the act "carriage". acts.py says what may stand here."""
import os, sys
from functools import partial
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'concept'))         # the stills and the small things need the stage


def FOES():
    import teatrolley, sleepmask, snoreling
    return [teatrolley, sleepmask, snoreling]


def BOSSES():
    """The Squeaky Door and the Conductor."""
    import squeakydoor, conductor
    return [squeakydoor, conductor]


def bench(p):
    """The bench of the sleepers in the form in which build.py wants a figure."""
    import sleepers
    img = sleepers.bank()[0]
    return img, np.zeros_like(img), dict(hilt=(0, 0), tip=(0, 0), off=(0, 0))


def FIGURES():
    """The three sleepers, one figure each, and the bench on which they sit."""
    import sleepers
    w, h, ox, oy = sleepers.SIZE
    three = [(f'sleeper{k}', {a: [p | dict(kind=k) for p in ps] for a, ps in sleepers.frames().items()}, sleepers.draw, ox, oy, h) for k in range(3)]
    img, x, foot = sleepers.bank()
    return three + [('bench', dict(idle=[{}]), bench, x, 0, foot)]


def STILLS():
    import story_carriage
    story_carriage.ALL = tuple(story_carriage.NAMES)
    return [story_carriage]


def GEMS():
    """The stones of the night train, the same colours as in concept/tracks.py."""
    from gear import ramp
    return {'jet': ramp('08080c', '14141c', '24242e', '3c3c4a', '5c5c6c'), 'smoky quartz': ramp('2c1c18', '5c4034', '946c54', 'd0ac8c', 'fcecd8')}


SHINE = {'jet': .05, 'smoky quartz': .8}


def shrunk(a, width):
    """A picture of the artist, smaller."""
    from PIL import Image
    im = Image.fromarray(np.uint8(np.asarray(a).clip(0, 255))).convert('RGBA'); im = im.crop(im.getbbox())
    out = np.asarray(im.resize((width, max(1, round(im.height * width / im.width))), Image.BOX)).copy(); out[..., 3] = np.where(out[..., 3] > 110, 255, 0); return out


def PARTS():
    """The hinge pin of the door and the sign on the window seat, as in concept/tracks.py."""
    import story_carriage                                                                        # the materials of the train
    from clock import drum
    from raster import hexc
    from story_evenfield import made

    def pin(c): c.hull((0, 14, 0), drum(12, 3.4, 16), 'copper'); c.hull((0, 27.4, 0), drum(1.8, 6, 18), 'gold'); c.hull((0, 25, 0), drum(.6, 4.4, 18), 'copper'); c.mark((-1.4, 19, 5), hexc('fff8dc'), 4); c.mark((-1.4, 14, 5), hexc('fff8dc'), 4)
    return dict(hinge_pin=made(30, 40, pin, -10, 14, 8)[0], window_seat=shrunk(story_carriage.paper_(('Reserved', 'for W.'), 128, 66, 'f8ecd0'), 52))


def SOUVENIRS():
    return dict(timetable=timetable)


def timetable():
    """When it is quiet on board, small enough for the wall: the card of the artist without the wall around it."""
    import story_carriage
    return shrunk(np.dstack([story_carriage.timetable().a[22:200, 34:268].clip(0, 1) * 255, np.full((178, 234), 255.)]), 14)


def LATER():
    """The night train has stopped on the way along the tracks, and Neon Alley in Midnight sleeps under snow."""
    import map_tracks, map_dusk

    def alley(open_way):
        green = np.clip(map_dusk.paint(open_way), 0, 1) * 255
        return map_tracks.neon_asleep(green)[..., :3] / 255.
    return dict(tracks_2=('tracks', lambda open_way: map_tracks.paint(open_way, 2)), dusk_1=('dusk', alley))
