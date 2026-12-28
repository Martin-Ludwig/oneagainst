"""The pictures of the act "moor". acts.py says what may stand here."""
import os, sys
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'concept'))         # the stills and the small things need the stage

def FOES():
    import porthole, teaegg, toastrack
    return [toastrack, porthole, teaegg]


def BOSSES():
    import mooring
    return [mooring]


def FIGURES():
    """Riva's rope is worn by Tau once the act has been told (outfit hero_tar); the knife is his weapon."""
    import hero
    return [('hero_tar', hero.frames(), hero.draw_rope, hero.OX, hero.OY, hero.H)]


def ICONS():
    import skillicons_moor
    return [skillicons_moor]


def STILLS():
    import story_moor
    return [story_moor]


def GEMS():
    from gear import ramp
    return dict(kyanite=ramp('142c5c', '28589c', '5494d0', 'a0d0f0', 'f0fcff'))


SHINE = dict(kyanite=.3)


def PARTS():
    """The tarred rope that the two find on the ships."""
    import story_moor
    return dict(tarred_rope=story_moor.bit()[0])


def LATER():
    """The map of the Smooth Road with the ship at its edge, first with the third place grey, then in colour."""
    import map_smooth
    return dict(smooth_3=('smooth', lambda open_way: map_smooth.paint(open_way, 2, moored=True)),
                smooth_4=('smooth', lambda open_way: map_smooth.paint(open_way, 3, moored=True)))


def SOUVENIRS():
    return dict(ninth_jam=jam)


def jam():
    """The ninth jam, small enough for the wall."""
    from PIL import Image
    import story_moor
    im = Image.fromarray(np.asarray(story_moor.keepsake()[0])).convert('RGBA'); im = im.crop(im.getbbox()); a = np.asarray(im.resize((round(im.width * 20 / im.height), 20), Image.BOX)).copy()
    a[..., 3] = np.where(a[..., 3] > 110, 255, 0); return a
