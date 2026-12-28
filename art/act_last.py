"""The pictures of the act "last". acts.py says what may stand here."""
import os, sys
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'concept'))         # the stills and the small things need the stage

PARTNER = ['slate']                                                                              # Riva's patch on the front boot, after the act


def FOES():
    import footnote, chalk, lifering
    return [footnote, chalk, lifering]


def BOSSES():
    """The Pointer points: "aim" belongs to those who shoot, so his pose has a name of its own here."""
    import dictionary, pointer, actually
    points = {'point' if pose == 'aim' else pose: frames for pose, frames in pointer.frames().items()}
    return [dictionary, (pointer, '', points, {}), actually]


def ICONS():
    import skillicons_ships
    return [skillicons_ships]


def STILLS():
    import story_ships
    return [story_ships]


def MAPS():
    """Three Ships: the two ships on the right are veiled at the start, see map_ships.paint."""
    import map_ships
    return dict(ships=map_ships)


def LATER():
    """The map after the finale: a light burns in cabin 117."""
    import map_ships
    return dict(ships_1=('ships', lambda open_way: map_ships.paint(open_way, 1)))


def SOUVENIRS():
    return dict(half_pencil=pencil)


def pencil():
    """Half a red pencil, small enough for the wall: at most 24 wide and 20 high."""
    from PIL import Image
    import story_ships
    im = Image.fromarray(np.asarray(story_ships.half_pencil()[0])).convert('RGBA'); im = im.crop(im.getbbox())
    k = min(20 / im.height, 24 / im.width); size = (max(1, round(im.width * k)), max(1, round(im.height * k)))
    a = np.asarray(im.resize(size, Image.BOX)).copy(); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); return a


def TOWNS():
    """The round table in the galley of the third ship, at which nobody sits at the end."""
    def table():
        import story_ships                                                                       # village needs town.py, so only when it is painted
        return story_ships.second_helping()
    return dict(roundtable=table)


def PARTS():
    """The guest book of the first deck, and the pointer that points at itself."""
    import story_ships
    from story_ships import bezier, made, rot, slab

    def book(c):
        lean = rot('z', -6)
        c.hull((0, 20, -3), slab(18, 15, 1.2, 1), 'wood', R=lean)
        for k in (-1, 1): c.hull((8.4 * k, 20 - k, 0), slab(8, 13.4, 1.6, 1), 'milk', R=lean)
        for y in (28, 23, 18): c.tube([(-14, y + 1.4, 2.4), (-4, y + .4, 2.4)], [.6], 'slate_')
        c.tube([(3, 24, 2.6), (7, 22, 2.6), (13, 25, 2.6)], [.8], 'pencil_')
        c.tube([(3, 15, 2.6), (13, 14, 2.6)], [.8], 'pencil_')

    def pointer(c):
        c.tube(bezier([(-13, 5, 0), (-6, 30, 0), (6, 48, 0), (14, 34, 0), (8, 22, 0)], 24), [1.9, 1.2], 'wood')
        c.tube([(-14, 2, 0), (-11.6, 11, 0)], [2.8], 'brass')
        c.blob((7.6, 21, 0), 2.6, 'pencil_')
    return dict(guest_book=made(56, 50, book, 0, 6, 6)[0], bent_pointer=made(44, 60, pointer, 0, 6, 4)[0])
