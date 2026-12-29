"""The pictures of the act "hats". acts.py says what may stand here."""
import os, sys
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'concept'))         # the stills and the small things need the stage

HERO = ['snow', 'tied']                                                                           # Tau in the snow clothes and with the knot of the scarf
PARTNER = ['snow']                                                                               # Riva in her vest, with the mitten of the machine


def FOES():
    import snowglobe, icicle, holepunch, bootrack
    return [snowglobe, icicle, holepunch, bootrack]


def BOSSES():
    """The Rescuer, the Sentry, the Big Letterbox at the third hut, Aunt Winter. Colonel Latch is small and walks in the back."""
    import rescuer, sentry, doorbox, auntwinter, latch
    return [rescuer, sentry, doorbox, auntwinter, latch]


def FIGURES():
    """The blanket that Aunt Winter lays round Tau."""
    import tucked
    return [('tucked', tucked.frames(), tucked.draw, tucked.SIZE[2], tucked.SIZE[3], tucked.SIZE[1])]


def ICONS():
    import skillicons_peak
    return [skillicons_peak]


def STILLS():
    import story_peak
    return [story_peak]


def GEMS():
    """The three stones of the mountain, the same colours as in concept/peak.py."""
    from gear import ramp
    return dict(chalcedony=ramp('142448', '24407c', '3c68b0', '6c9cd8', 'a8ccf0'),
                angelite=ramp('34607c', '5c94b4', '80b8d4', 'a4d4e8', 'c8ecf8'),
                iolite=ramp('18143c', '2c2468', '4c409c', '7c70cc', 'b8b0f0'))


SHINE = dict(chalcedony=.1, angelite=.3, iolite=.3)


def banded(img, stone):
    """Chalcedony has bands, and turned round iolite is yellow."""
    img = img.copy(); yy, xx = np.mgrid[0:img.shape[0], 0:img.shape[1]]
    m = (img[..., 3] > 0) & (img[..., :3].astype(int).sum(-1) > 130)
    if stone == 'chalcedony': v = m & (np.abs(np.sin((yy + 1.6 * np.sin(xx / 3)) * .9)) > .94); img[v, :3] = (img[v, :3] * .84 + 24).astype(np.uint8)
    else: v = m & (np.abs(xx + yy - 26) < 2.6); img[v, :3] = (img[v, :3] * .3 + np.array([250, 206, 90]) * .7).astype(np.uint8)
    return img


GROWN = dict(chalcedony=lambda img: banded(img, 'chalcedony'), iolite=lambda img: banded(img, 'iolite'))


def PARTS():
    """The hat that is left in each of the three huts."""
    import story_peak
    return dict(first_hut=story_peak.green_hat()[0], second_hut=story_peak.post_hat()[0], third_hut=story_peak.wool_hat()[0])


def MAPS():
    import map_peak
    return dict(hushmount=map_peak)


def OVER():
    """The table on the ridge, lanterns down to the ship."""
    import map_peak
    return dict(hushmount=lambda open_way: map_peak.paint(open_way, 3, True))


def TOWNS():
    """The bells, where one whispers."""
    def bells():
        import story_peak                                                                        # village needs town.py, so only when it is painted
        return story_peak.mountain()
    return dict(bells=bells)


def LATER():
    """A hut is lit after every area, and at the end Drydock lies under a cap of snow with a door in it."""
    import map_low, map_peak
    from map import Map
    steps = {f'hushmount_lit_{n}': ('hushmount', lambda open_way, n=n: map_peak.paint(open_way, n)) for n in (1, 2, 3)}

    def asleep(open_way):
        s = Map(); s.a[:] = map_low.paint(open_way, True); x, y = map_low.PLACES['drydock']; s.put(map_peak.snowed_in(), x, y + 6, .3); return s.a
    return steps | dict(low_2=('low', asleep))
