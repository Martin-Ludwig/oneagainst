"""The pictures of the act "alone". acts.py says what may stand here."""
import numpy as np


def FOES():
    import card, casserole, houseplant, metronome
    return [casserole, card, metronome, houseplant]


def BOSSES():
    import goose, philippa
    return [goose, philippa]


def FIGURES():
    """potring: the casseroles that land in the ring, one, two and three of them."""
    import potring
    return [('potring', potring.frames(), potring.draw, potring.OX, potring.OY, potring.H)]


def ICONS():
    import skillicons_alone
    return [skillicons_alone]


def LIDS():
    from tin import R
    return {'ringboats': ('24405c 44708c 78a8bc b0d4dc dcf0f0 fcffff', R('7c4c24 b88040 e4b468 f8d898 fcf0cc ffffff')), 'oneroom': ('243c34 48685c 7c9c84 b0c8a4 dce8c8 fcfff0', R('4c2c34 7c5050 ac7c6c d8b094 f4dcbc ffffff'))}


def STICKERS():
    from tin import rounded
    el = lambda u, v, x, y, a, b: np.hypot((u - x) / a, (v - y) / b) < 1

    def thirty_one(u, v):
        """A pot with a number, and it steams."""
        v = -v; L = [(rounded(u, v, 0, -4, 9.6, 7, 3) > 0, '5c90c4'), (rounded(u, v, 0, 3, 11.4, 1.6, 1) > 0, 'fcfcff'), (el(u, v, 0, 5, 9, 2.6), '5c90c4'), (el(u, v, 0, 8, 2.2, 1.8), 'fcfcff')] + [(rounded(u, v, s * 11.6, 0, 2.2, 1.4, 1) > 0, 'fcfcff') for s in (-1, 1)] + [((np.abs(u - x - 1.2 * np.sin(v * 1.1)) < .9) & (v > 10) & (v < 15), 'ffffff') for x in (-6, 6)]
        for x0, rows in ((-6.4, ('111', '001', '111', '001', '111')), (1.6, ('010', '110', '010', '010', '111'))): L += [((np.abs(u - x0 - .9 - 1.8 * i) < .95) & (np.abs(v + .4 + 1.9 * j) < 1.), 'fff4d8') for j, r in enumerate(rows) for i, on in enumerate(r) if on == '1']
        return 'f0c8a0', L

    def one_chair(u, v):
        """A tree, and below it one chair."""
        v = -v; L = [(el(u, v, 0, -15, 16, 6), 'fcfcff'), ((np.abs(u + 3 - .1 * (v + 4)) < 1.5) & (v > -11) & (v < 6), '7c5044')] + [(el(u, v, x, y, r, r), '6ca884') for x, y, r in ((-9, 5, 4.6), (3, 6, 5), (-3, 10, 5.4), (-3, 4, 4.6))] + [((np.abs(u - x) < a) & (np.abs(v - y) < b), 'd89c3c') for x, y, a, b in ((7, -7, 3.4, .8), (10, -4, .8, 3.8), (4.4, -9.4, .8, 2.4), (10, -9.4, .8, 2.4))]
        return 'c4d8ec', L

    return dict(ringboats=thirty_one, oneroom=one_chair)


def GEMS():
    from gear import ramp
    return {'variscite': ramp('1c5c48', '3c9474', '78c8a0', 'b4ecc8', 'f0fff0'), 'serpentine': ramp('142c1c', '28503c', '44805c', '7cb488', 'c8e8b8')}


SHINE = {'variscite': .15, 'serpentine': .4}
