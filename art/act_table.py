"""The pictures of the act "table". acts.py says what may stand here."""
import numpy as np

HERO = ['napkin', 'dinner', 'towel']                                                             # Tau's napkin as a guest, the half napkin, the towel after the act
PARTNER = ['napkin', 'dinner']                                                                   # Riva's the same two, after the act she has the feather of the act before


def FOES():
    import napkinring, coaster, centerpiece
    return [napkinring, coaster, centerpiece]


def BOSSES():
    """The Maître with his sign, the Toast with his speech and Agreeable at the head of the table: their forms are poses of one figure each."""
    import maitre, thetoast, hostess
    return [maitre, thetoast, hostess]


def LATER():
    """The map after the finale: the three ships, and the one of the table is lit."""
    import map_ships
    return dict(ships_3=('ships', lambda open_way: map_ships.paint(open_way, 3)))


def SOUVENIRS():
    return dict(second_bell=bell)


def bell():
    """A second bell, small enough for the wall: at most 24 wide and 20 high."""
    from PIL import Image
    import story_ships
    im = Image.fromarray(np.asarray(story_ships.second_bell()[0])).convert('RGBA'); im = im.crop(im.getbbox())
    k = min(20 / im.height, 24 / im.width); size = (max(1, round(im.width * k)), max(1, round(im.height * k)))
    a = np.asarray(im.resize(size, Image.BOX)).copy(); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); return a


def PARTS():
    """The coat check with what hangs on it, and the bay leaf."""
    from clock import drum
    from raster import bezier, rot, slab
    from story_ships import made

    def check(c):
        c.hull((0, 20, 0), slab(11, 16, 1.6, 3), 'brass')
        c.hull((0, 31, 1.4), drum(1, 2.4, 14), 'slate_', R=rot('x', 90))
        for y, w in ((22, 6), (16, 7), (10, 5)): c.tube([(-w, y, 2.6), (w, y, 2.6)], [.9], 'slate_')
        c.tube(bezier([(0, 33, 2), (-4, 46, 2), (8, 50, 2), (3, 33, 2)], 16), [.9], 'pencil_')

    def leaf(c):
        c.hull((0, 24, 0), drum(1.2, 15, 28), 'teal', R=rot('z', -28) @ np.diag([.46, 1., 1.]) @ rot('x', 90))
        c.tube([(-10, 5, 1.6), (0, 24, 2.2), (7, 38, 1.6)], [1.3, .7], 'milk')
        for k in (-1, 0, 1): c.tube([(2.8 * k, 24 + 6 * k, 2), (2.8 * k + 4, 25 + 6 * k, 1.8)], [.6], 'milk'); c.tube([(2.8 * k, 24 + 6 * k, 2), (2.8 * k - 2, 28 + 6 * k, 1.8)], [.6], 'milk')
    return dict(coat_check=made(44, 56, check, 0, 6, 4)[0], bay_leaf=made(48, 50, leaf, 0, 6, 4)[0])
