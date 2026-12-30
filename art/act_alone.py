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
    return [('potring', potring.frames(), pots_in_ring, potring.OX, potring.OY, potring.H)]


def pots_in_ring(p):
    """As build.py wants it: a casserole holds no weapon."""
    import potring
    return (*potring.draw(p)[:2], dict(hilt=(0, 0), tip=(0, 0), off=(0, 0)))


def ICONS():
    import skillicons_alone
    return [skillicons_alone]


def STILLS():
    import story_alone
    story_alone.ALL = tuple(story_alone.SCENES)
    return [story_alone]


def LATER():
    """Step 2 of the map: the ring of boats round one room."""
    import map_quietside
    return dict(quietside_2=('quietside', lambda open_way: map_quietside.paint(open_way, 2)))


def PARTS():
    """The bench without snow and half a biscuit with its note, as in concept/quiet.py."""
    import story_alone as S
    from raster import hexc, rot, slab
    from clock import drum
    import story_evenfield

    def bench(s):
        S.rect(s, 20, 40, 300, 74, '4c3440'); S.rect(s, 24, 44, 296, 70, 'c8946c'); [S.rect(s, x0, 34, x1, 52, 'f4f6ff') for x0, x1 in ((24, 110), (210, 296))]; [S.rect(s, x, 44, x + 3, 70, '7c5444') for x in (114, 204)]

    def biscuit(c):
        c.new(); [c.hull((x, 2.6, 0), drum(2, np.sqrt(max(1, 256 - x * x)) * .5, 16), 'spongec', new=False) for x in np.arange(-15, 1, 2)]; [c.blob((x, 5, z), 1.4, 'planks2') for x, z in ((-10, 3), (-5, -4), (-4, 5), (-9, -3))]; c.hull((16, 1, 0), slab(11, .8, 8, .2), 'icing_', R=rot('y', 12)); [c.mark((x, 2, z), hexc('6c6880'), 4) for z in (-4, 0, 4) for x in np.arange(9, 23, .5)]

    # painted on black and on white: the difference says where nothing is
    a, b = S.f32(S.Stage()), S.f32(S.Stage()); a.a[:] = 0; b.a[:] = 1; bench(a); bench(b); al = 1 - np.abs(b.a - a.a).mean(-1)
    boat = np.dstack([np.clip(a.a, 0, 1) * 255, np.where(al > .9, 255, 0)]).astype(np.uint8)[30:76:2, 18:302:2]
    return dict(empty_boat=boat, half_a_biscuit=np.asarray(story_evenfield.made(70, 30, biscuit, -10, 14, 8)[0]))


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
