"""The pictures of the act "night". acts.py says what may stand here."""
import numpy as np

PARTNER = ['feather']                                                                            # Riva's patch on the hatband, a piece of pillowcase with a feather, after the act


def FOES():
    import slipper, draught
    return [slipper, draught]


def BOSSES():
    """The Pillow: fat, thin and falling are all frames of one figure."""
    import thepillow
    return [thepillow]


def SOUVENIRS():
    return dict(feather_glass=glass)


def glass():
    """A feather in a jar, small enough for the wall: at most 24 wide and 20 high."""
    from PIL import Image
    import story_ships
    im = Image.fromarray(np.asarray(story_ships.feather_glass()[0])).convert('RGBA'); im = im.crop(im.getbbox())
    k = min(20 / im.height, 24 / im.width); size = (max(1, round(im.width * k)), max(1, round(im.height * k)))
    a = np.asarray(im.resize(size, Image.BOX)).copy(); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); return a


def PARTS():
    """The corner of the empty pillowcase, with one feather that stayed."""
    import story_ships
    return dict(pillowcase=story_ships.pillow_corner()[0])
