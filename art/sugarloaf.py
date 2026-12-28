"""What the people of Sugarloaf have in common: icing, ribbons and gold, and nothing red, for the red belongs to the cloth."""
from evenfield import *


def faded(ramp, k=.72, light=.34):
    """The same paint once most of it is gone: nearly grey, and light."""
    out = []
    for q in ramp: g = .3 * q[0] + .59 * q[1] + .11 * q[2]; out.append(tuple(int(np.clip((v * (1 - k) + g * k) * (1 - light) + 236 * light, 0, 255)) for v in q))
    return tuple(out)


SUGAR = EVEN | {
    'icing':  (R('8c90b8', 'c8cce0', 'f0f0f4', 'ffffff', 'ffffff'), .5, .10),
    'sponge': (R('6c4018', 'b07830', 'e4b050', 'fcd884', 'fff4c0'), .1, .05),
    'soapy':  (R('3c6480', '6ca4b4', 'a4d8d8', 'd8f8f0', 'ffffff'), .9, .06),
    'stale':  (R('404c40', '6c7c60', '98a880', 'c4d0a4', 'ecf4cc'), .1, .04),
    'grape':  (R('241844', '483078', '7850ac', 'b088d8', 'e8d0ff'), .4, .05),
    'gold':   (R('643c0c', 'a87418', 'e8b434', 'fce474', 'fffcd0'), 1., .04),
    'cherry': (R('1c0c28', '3c1840', '64285c', '9c4c84', 'f4d0e8'), 1.1, .02),
    'wax':    (R('9c8c6c', 'd4c49c', 'f4ecc8', 'fffcec', 'ffffff'), .3, .10),
    'flame':  (R('f0a020', 'ffd840', 'fff490', 'ffffff'), 'glow'),
    'almond': (R('3c2014', '6c3c20', '9c6030', 'c88c4c', 'ecc484'), .15, .04),
    'husked': (R('3c4c2c', '64783c', '90a854', 'c0d080', 'e8f4b4'), .1, .04),
    'hairp':  (R('1c1c44', '343c78', '5464a8', '849cd4', 'c4d8f8'), .3, .05),
    'wood':   (R('3c2418', '6c4428', '9c6c3c', 'c89c5c', 'ecd098'), .15, .04),
    'glove':  (R('6c6c90', 'a8a8c4', 'dcd8e4', 'fcf8f8', 'ffffff'), .1, .10),
}
PAINTED = ('mintp', 'lilac', 'skin', 'hairp', 'grape', 'honey', 'water')
SUGAR |= {'p_' + n: (faded(SUGAR[n][0]), 0., .06) for n in PAINTED}


sorry = eyes                                                                     # the brows from Evenfield go up in the middle. The cake keeps them


def eyes(c, h, gap, kind='open', k=1.):
    """The same two berries, but whoever is fierce here draws the brows down in the middle."""
    sorry(c, h, gap, 'open' if kind == 'fierce' else kind, k)
    if kind == 'fierce': [c.mark(h(gap * s + x, y + x * s * .5), INK, 10) for s in (-1, 1) for x in np.arange(-3.4, 3.5, .5) for y in (3.2, 4)]


def bow(c, p, F, s=1., mat='lilac', knot='gold'):
    """A ribbon that is tied, with both ends hanging down."""
    at = lambda x, y, z=0.: p + F @ np.array([x, y, z]) * s; c.new()
    for q in (-1, 1): c.tube([at(5.4 * q, 2.6), at(1 * q, 0, .6), at(5.4 * q, -2.2)], [2.1 * s, 1.3 * s, 2.1 * s], mat, new=False); c.tube([at(5.4 * q, 2.6), at(5.4 * q, -2.2)], [2.1 * s], mat, new=False); c.tube([at(1.2 * q, -1), at(3.6 * q, -8, .4)], [1.5 * s, 1.8 * s], mat)
    c.blob(at(0, 0, 1.6), 2.2 * s, knot)


# how the guests look when somebody turns a compliment down: the same two pictures for all of them, hands together and eyes away
SHY = dict(label=dict(handN=(15, 30, 13), handF=(17, 31, -4), eyes='shut', nod=14, lean=-3, turn=10), dumpling=dict(handN=(15, 26, 12), handF=(17, 26, -5), eyes='shut', nod=10, squash=.9), toast=dict(handN=(15, 26, 13), handF=(17, 27, -4), eyes='shut', nod=8, squash=.94),
           yesbird=dict(eyes='shut', nod=34., lean=-4, crest=-.2, wa=.15, wb=.15))
