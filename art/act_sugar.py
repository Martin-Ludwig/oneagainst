"""The pictures of the act "sugar". acts.py says what may stand here."""
import os, sys
import numpy as np
from PIL import Image

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'concept'))         # the stills and the baker need the stage

HERO = ['bow']


def FOES():
    import applause, bitteralmond, bouquet
    return [bouquet, applause, bitteralmond]


def BOSSES():
    """The Portrait loses its colours, the cake its layers, and the dumpling of the last night is a day old."""
    import dumpling, portrait, seventhlayer, sugarloaf
    old = {a: [p | dict(old=1.) for p in ps] for a, ps in dumpling.frames().items()}
    old['shy'] = [old['idle'][1] | sugarloaf.SHY['dumpling']] * 4
    return ([(portrait, '', portrait.frames(), {}), (portrait, '_pale', portrait.pale(), {})]
            + [(seventhlayer, f'_{n}' if n < 7 else '', seventhlayer.frames(n), {}) for n in range(7, 0, -1)]
            + [(dumpling, '_old', old, {})])


# The Baker is painted as single pictures. Here they are put on one canvas, with his table.
W, H, OX, OY = 128, 130, 64, 12


def draw_baker(pose):
    import baker
    (im, x, y), twin = baker.baker(pose, table=True), baker.baker(pose, table=True, twin=True)[0]
    out = [np.zeros((H, W, 4), np.uint8) for _ in range(2)]
    ys, xs = np.nonzero(im[..., 3]); left, top = round(OX - x), round(H - OY - y)
    for to, a in zip(out, (im, twin)): to[ys + top, xs + left] = a[ys, xs]
    return *out, dict(hilt=[-18., -34.], tip=[-30., -34.], off=[8., -34.])                    # his hands over the table


def FIGURES():
    kneads, turns = ['knead'] * 3, ['knead2'] * 3
    frames = dict(idle=kneads + turns, wind=turns, slash=['knead'] * 4, draw=turns, stab=['knead'] * 4,
                  gather=['pour'] * 4, cast=['pour'] * 4, hurt=['sour'] * 2, ovation=['happy'] * 4, down=['happy'] * 4,
                  taste=['taste'] * 4, sour=['sour'] * 2, peek=['peek'] * 4)
    frames |= {'raise': ['pour'] * 4, 'final': ['pour'] * 4}
    return [('baker', frames, draw_baker, OX, OY, H)]


def POSES():
    """How the guests take it when somebody turns down what they said."""
    import sugarloaf
    return {who: dict(shy=pose) for who, pose in sugarloaf.SHY.items()}


def LATER():
    import map_smooth
    return dict(smooth_2=('smooth', lambda open_way: map_smooth.paint(open_way, 2)))


def STILLS():
    import story_sugar
    return [story_sugar]


def ICONS():
    import skillicons_sugar
    return [skillicons_sugar]


def GEMS():
    from gear import ramp
    return dict(rhodonite=ramp('4c1838', '943c64', 'd8708c', 'f8b0b4', 'ffe8e4'), alabaster=ramp('8c7878', 'c8b8b0', 'f0e4d8', 'fffaf0', 'ffffff'))


SHINE = dict(rhodonite=.3, alabaster=.12)


def veined(img, stone):
    """Rhodonite has dark veins, alabaster has clouds."""
    img = img.copy(); yy, xx = np.mgrid[0:img.shape[0], 0:img.shape[1]]
    v = np.abs(yy - 11 - 3 * np.sin(xx / 2.4) - .3 * xx + 3) < .8 if stone == 'rhodonite' else np.abs(yy - 13 - 1.6 * np.sin(xx / 3)) < 1.2
    v &= (img[..., 3] > 0) & (img[..., :3].astype(int).sum(-1) > 240); img[v, :3] = (img[v, :3] * (.42 if stone == 'rhodonite' else .90)).astype(np.uint8)
    return img


GROWN = dict(rhodonite=lambda img: veined(img, 'rhodonite'), alabaster=lambda img: veined(img, 'alabaster'))


def paper(a, width):
    """A picture on paper, small enough to lie beside the other finds."""
    im = Image.fromarray((np.clip(a, 0, 1) * 255).round().astype(np.uint8))
    a = np.array(im.resize((width, round(width * im.height / im.width)), Image.BOX)); a[..., 3] = np.where(a[..., 3] > 110, 255, 0)
    out = np.zeros((a.shape[0] + 2, a.shape[1] + 2, 4), np.uint8); out[1:-1, 1:-1] = a
    solid = out[..., 3] > 0; near = solid | np.roll(solid, 1, 0) | np.roll(solid, -1, 0) | np.roll(solid, 1, 1) | np.roll(solid, -1, 1)
    out[near & ~solid] = (24, 18, 48, 255)
    return out


def PARTS():
    import story_sugar
    return dict(sketch=paper(story_sugar.sketch(), 56), first_recipe=paper(story_sugar.card_first(), 56))
