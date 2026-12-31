"""The hero: tall and slim, a round cloud of hair with two cartridges in it, a red scarf, a pistol and a dagger."""
import numpy as np
import champion, rig
from rig import OX, OY, SIZE, W, H, R, V, mix, pose
from clock import drum
from raster import hexc, ik, lerp, rot, slab

BUILD = dict(leg=10.4, thigh=3.7, shin=3.2, hip=2.9, foot=1.2, torso=15, waist=(4.2, 4.2), chest=(5.4, 6.2), sho=7.0, sho_y=12.6, arm=8.6, upper=3.1, fore=2.5, fist=3.2, stance=1.05, lean=-3, head_x=1.0, head_y=9.4)
MATS = {
    'skin': (R('241018', '42201f', '663427', '8a4e32', 'bc7a4c'), .3, .26), 'hair': (R('100a18', '1e1622', '30242e', '48363e', '685056'), .1, .0),
    'coat': (R('182454', '24488c', '3478c8', '58a4ec', 'a8dcff'), .15, .04), 'shirt': (R('78686c', 'b4a49c', 'e8dcc4', 'fffaec'), .1, .1), 'pants': (R('1c1a30', '302e4c', '484868', '686a88', '9498b0'), .1),
    'gun': (R('1c2036', '343c58', '525e80', '7c8cac', 'b4c4d8'), .5, .0), 'wood': (R('34161c', '6c3020', 'a4542c', 'd8884c'), .3), 'edge': (R('8c9cb8', 'c4d4e4', 'f0f8ff', 'ffffff'), .3, .2), 'lamp': (R('d05020', 'ff9838', 'ffd878', 'fff8d8'), 'glow'),
}
# For Long Dusk: a longer coat in the colour of the evening with a mended shoulder, then a dagger of glass.
DUSK = MATS | {'coat': (R('2c1c4c', '4c3078', '7450a4', 'a07ccc', 'd4b8f0'), .15, .04), 'lining': (R('0c4450', '18747c', '34b0a8', '90ecd4'), .2, .1), 'patch': (R('4c3454', '7c5c78', 'b08c9c', 'dcc0c0'), .1, .1)}
DAYBREAK = DUSK | {'dawn': (R('ff9c50', 'ffd078', 'fff0b0', 'ffffff'), 'glow'), 'glass': (R('b84048', 'f07850', 'ffa860', 'ffd890'), 'glow')}

# For Low Tide: a jersey that knows the wind, and the red cloth is a headscarf, because hats are polite there. Then a
# dagger out of green wood, and in the end the cloth is a scarf again, with a hem of salt.
LOW = DAYBREAK | {'coat': (R('0c3048', '14586c', '209094', '54ccb8', 'b4f4dc'), .2, .04), 'stripe': (R('88909c', 'c4ccd0', 'f0f4ec', 'ffffff'), .1, .1), 'salt': (R('8c98a8', 'c8d4d8', 'f4f8f4', 'ffffff'), .2, .1)}
SPLINTER = LOW | {'dawn': (R('88d850', 'c0f480', 'f0ffc0', 'ffffff'), 'glow'), 'glass': (R('1c7848', '38a858', '70d068', 'b0ec88'), 'glow')}

# For Case 400: a brush with the last red in it, broad and short.
COURT = SPLINTER | {'paint': (R('6c0c1c', 'b01c2c', 'ec3c3c', 'ff8068', 'ffd0b8'), .4, .1)}

# For the Depot: a coat of patches, one from everybody he has helped. His cloth is only half of itself, and in the end he sews
# it together again, crookedly. The first dagger is sharp once more and has kept its notches.
PATCH = COURT | {'coat': (R('28304c', '44547c', '6c80a8', 'a0b4cc', 'dce8ec'), .1, .04), 'lining': (R('4c2c34', '8c5444', 'c88c58', 'f0c888'), .1, .06), 'thread': (R('18747c', '34b0a8', '90ecd4'), .2, .2),
    'swim': (R('8c3c18', 'dc7828', 'fcac48', 'ffe098'), .4, .06), 'night': (R('3c2464', '6c44a0', 'a078d0', 'd4b8f0'), .1, .06), 'moss': (R('1c4c30', '3c8044', '74b450', 'c4e084'), .1, .06),
    'felt': (R('6c5c50', 'a8947c', 'd8c8a4', 'f8f0d8'), .1, .08), 'sun': (R('7c5018', 'c89028', 'f4cc50', 'fff4a8'), .2, .06), 'plum': (R('4c2440', '7c4464', 'b07890', 'e4b8c4'), .1, .06), 'snow': (R('8ca4d0', 'c4d8f0', 'f0f8ff', 'ffffff'), .1, .1), 'knit': (R('98a4c4', 'd4dcec', 'fcfcff', 'ffffff'), 0, .2)}


def patches(s):
    """Every patch is from somebody else, and hardly one is cut straight. Teal thread holds them all."""
    c = s.c; thread = hexc('34b0a8')

    def one(at, out, w, h, mat, a, B=None):
        B = s.Tw if B is None else B; n = V(*out) / np.linalg.norm(out); u = np.cross((0, 1, 0), n); u /= np.linalg.norm(u) + 1e-6; K = np.stack([n, np.cross(n, u), u], 1) @ rot('x', a); o = at + B @ (n * .5); K = B @ K
        c.hull(o, slab(.8, h, w, .3), mat, R=K)
        for y, z in ((h, 0), (-h, 0)): s.line(o + K @ V(1, y * .74, z * .74), o + K @ V(.8, y * 1.2, z * 1.2), thread)
    for v, out, w, h, m, a in (((.6, 10.6, 6.2), (.1, 0, 1), 3.0, 2.8, 'swim', 8), ((2.4, 5.4, 4.8), (.4, 0, 1), 2.8, 2.4, 'felt', -10)): one(s.at(v), out, w, h, m, a)
    fl = s.p['flare']
    for x, y, z, out, w, h, m, a in ((2.6, -3.4, 6.4, (.4, 0, 1), 3.2, 3.2, 'moss', 8), (-3.2, -4.4, 6.6, (-.3, 0, 1), 3.0, 3.4, 'plum', -6), (.6, -9.4, 8.0, (.1, 0, 1), 3.6, 2.8, 'sun', -8)):
        k = (2 - y) / 13; one(s.pel + V(x * (1 + .2 * fl) - 1.4 * k - 2.2 * k * fl, y + 1.2 * k * fl, z * (1 + .16 * fl)), out, w, h, m, a, np.eye(3))
    if s.p.get('holder'):                                            # quilted, with a loop, and scorched at one corner
        v = V(-4.6 * (1 + .2 * fl) - 1.4, -7.6, 8.4); n = np.array([-.35, 0, 1.]) / 1.06; one(s.pel + v, n, 4.4, 4.4, 'pad', 6, np.eye(3)); o = s.pel + v + n * 1.8; u = np.array([1, 0, .35]) / 1.06; q = lambda x, y: o + u * x + V(0, y, 0)
        [s.line(q(x, -3.6), q(x, 3.6), hexc('b48c68')) for x in (-1.6, 1.6)]; [s.line(q(-3.6, y), q(3.6, y), hexc('b48c68')) for y in (-1.6, 1.6)]; c.blob(q(3, -3.2) - n * .7, (2.3, 2.2, 1.2), 'scorch'); c.tube([q(-4, 4), q(-5.4, 6.4), q(-3, 5)], [.7], 'pad')
    if s.p.get('picnic'):                                            # a corner of a tablecloth with a stain of plum jam, in front on the hem, where the basket rested
        o = s.pel + V(6.2 * (1 + .2 * fl), -6.6, 6.2 * (1 + .1 * fl)); n = V(.62, .05, 1.) / 1.18; u = V(1, 0, -.62) / 1.18; one(o, n, 3.7, 4.0, 'linen', -5, np.eye(3)); q = lambda i, j, k=2.0: o + n * k + u * i * .95 + V(0, j * .95, 0)
        for i in range(-3, 4):
            for j in range(-3, 4):
                if ((i + 4) // 2 + (j + 4) // 2) % 2: s.line(q(i, j), q(i + .4, j), hexc('f08ca8'))
        for i, j in ((0, -1), (1, -1), (-1, 0), (0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (1, -2)): s.line(q(i, j, 2.2), q(i + .4, j, 2.2), hexc('643088'))
    if s.p.get('tent'):                                              # a piece of circus tent, on the free corner of the tail. It squeaks when he walks
        o = s.pel + V(-9.2 * (1 + .2 * fl), -12.6, 5.6); n = V(-.45, .05, 1.) / 1.1; u = V(1, 0, .45) / 1.1; one(o, n, 3.9, 3.5, 'canvas', -8, np.eye(3))
        for x in (-1.9, 1.5): s.line(o + n * 1.8 + u * x + V(0, -3, 0), o + n * 1.8 + u * x + V(0, 3, 0), hexc('c88c1c'))
    for t, m, a in ((.45, 'moss', 20), (1.35, 'night', -10)):
        el = s.elbow; at = lerp(s.sh[1], el, t) if t < 1 else lerp(el, s.hands[1], t - 1); o = at + s.Tw @ V(.4, .4, 2.4)
        if t < 1 and s.p.get('knitted'):                             # white wool from Whitecap, and a single red stitch in it
            one(o, (.1, .3, 1), 3.9, 3.6, 'knit', 6); n = s.Tw @ V(.1, .3, 1) / 1.05; [s.line(o + n * 1.7 + V(x, y + .5, 0), o + n * 1.7 + V(x + .5, y - .5, 0), hexc('9cacd0')) for x in (-2.4, -.8, .8, 2.4) for y in (-2, 0, 2)]
            for x in (.6, 1.5): s.line(o + n * 1.9 + V(x, .9, 0), o + n * 1.9 + V(x, -.5, 0), hexc('e83838'))
        elif t > 1 and s.p.get('skies'):                              # half blue, half the color of the bay, and the two never quite keep still. The older patch looks out below it
            n = s.Tw @ V(.2, .3, 1) / 1.06; u = s.Tw @ V(1, 0, -.2) / 1.02; j = .5 * np.sin(s.p['wind'] * 6.283); d = s.hands[1] - el; one(o + d / np.linalg.norm(d) * 3.6 - n * .5, (.2, .3, 1), 3.0, 2.6, m, a); one(o, (.2, .3, 1), 4.0, 3.2, 'almost', 4); one(o - u * 2.1 + n * .5, (.2, .3, 1), 2.0, 3.2, 'blue', 4)
            for k in range(7): y = -2.7 + .9 * k; s.line(o + n * 1.9 + u * (j + .3 * (-1) ** (k // 2)) + V(0, y, 0), o + n * 1.9 + u * (j + .3 * (-1) ** (k // 2)) + V(0, y + .5, 0), hexc('34245c'))
        else: one(o, (.2, .3, 1), 2.7, 2.5, m, a)


def pistol(s, hand, deg):
    """A curved grip, a lock with a hammer, a drum of light and a long barrel: four parts that one can tell apart."""
    c, B = s.c, rot('z', deg); q = lambda x, y, z=0: hand + B @ V(x, y, z)
    c.tube([q(.6, 2.6), q(-1.4, -2.4), q(-4.4, -7.2)], [2.1, 2.2, 2.6], 'wood'); c.blob(q(-4.9, -8.0), (2.9, 1.5, 2.7), 'trim', R=B)
    c.tube([q(7.4, 2.6), q(7.0, -1.2), q(3.6, -2.2), q(1.4, -.6)], [.95], 'trim')                 # guard of the trigger
    c.hull(q(2.2, 4.8), slab(4.6, 2.5, 2.3, 1.0), 'gun', R=B)
    c.tube([q(-1.8, 6.0), q(-3.2, 8.6), q(-5.6, 9.6)], [1.4, 1.2, 1.1], 'steel')                   # hammer
    c.hull(q(15, 5.4), slab(8.6, 1.9, 1.8, .8), 'gun', R=B); c.hull(q(15, 7.4), slab(8.2, .7, .8), 'steel', R=B)
    c.hull(q(23.2, 5.6), slab(1.2, 2.7, 2.5, .8), 'trim', R=B); c.blob(q(6.0, 4.6, .8), (2.4, 2.7, 2.8), 'lamp', R=B)
    s.line(q(9.6, 4.6, 2.2), q(21.4, 4.6, 2.2), hexc('20243c'))
    return q(25, 5.6)


def dagger(s, hand, deg, glass=False):
    """A broad leaf with an edge that shines and a groove, a guard with two horns and a pommel."""
    c, B = s.c, rot('z', deg); q = lambda x, y, z=0: hand + B @ V(x, y, z)
    c.tube([q(-5.2, 0), q(2.8, 0)], [1.5, 1.4], 'wood'); c.blob(q(-6.0, 0), 2.1, 'trim'); c.tube([q(5.0, 5.4), q(3.4, 3.4), q(3.2, 0), q(3.4, -3.4), q(5.0, -5.4)], [.9, 1.4, 1.6, 1.4, .9], 'trim')
    prof = [(4.4, 2.3), (12, 3.5), (18, 2.9), (26, 0)]
    if glass: prof = [(4.4, 2.6), (11, 4.4), (19, 3.8), (30, 0)]
    for side, mat in ((1, 'dawn' if glass else 'edge'), (-1, 'glass' if glass else 'steel')):
        c.new()
        for (x0, r0), (x1, r1) in zip(prof, prof[1:]): c.poly([q(x0, 0, .5), q(x1, 0, .5), q(x1, side * r1), q(x0, side * r0)], mat, normal=V(.2, .4, .8), new=False)
    s.line(q(6, 0, .8), q(19, 0, .8), hexc('4c5a80'))
    return q(4, 0), q(26, 0)


def brush(s, hand, deg):
    """A broad flat brush, held like the dagger was. It still has the last red in it, and a drop that never falls."""
    c, B = s.c, rot('z', deg); q = lambda x, y, z=0: hand + B @ V(x, y, z)
    c.tube([q(-9.0, 0), q(-4, 0), q(5.0, 0)], [1.3, 1.9, 1.7], 'wood'); c.blob(q(-9.4, 0), 1.7, 'trim')
    c.hull(q(8.4, 0), slab(2.6, 5.6, 2.2, .8), 'steel', R=B); s.line(q(7.6, -5, 2.4), q(7.6, 5, 2.4), hexc('4c5a80')); c.new()
    for y, l in ((-4.6, 18.6), (-2.4, 21.6), (0, 24.4), (2.4, 23.0), (4.6, 19.4)): c.tube([q(11, y * .96), q(15.5, y * 1.12), q(l, y * .8)], [1.9, 2.3, .9], 'paint', new=False)
    return q(4, 0), q(25, 0)



def spade(s, hand, deg):
    """A small snow shovel. He holds it like a dagger, for this is the first thing that he has held for years."""
    c, B = s.c, rot('z', deg); q = lambda x, y, z=0: hand + B @ V(x, y, z)
    c.tube([q(-6, 0), q(8, 0)], [1.7, 1.6], 'wood'); c.tube([q(-6, 0), q(-7.6, 3.4), q(-10.6, 3.4), q(-10.6, -3.4), q(-7.6, -3.4), q(-6, 0)], [1.5], 'wood'); c.tube([q(7, 0), q(11, 0)], [2.5, 2.8], 'gun')
    prof = ((9.4, 5.0), (11.4, 8.4), (17, 9.0), (21.6, 9.2)); bow = lambda y: -2.4 * (abs(y) / 9) ** 2                                      # a broad blade, a little hollow, with an edge that has seen gravel
    for side in (1, -1):
        c.new()
        for (x0, r0), (x1, r1) in zip(prof, prof[1:]): c.poly([q(x0, 0, 1), q(x1, 0, 1), q(x1, side * r1, 1 + bow(r1)), q(x0, side * r0, 1 + bow(r0))], 'steel', normal=B @ V(.1, .45 * side, .8), new=False)
    c.tube([q(21.8, -9.2, .4), q(22.4, 0, 1), q(21.8, 9.2, .4)], [1.2], 'edge'); c.tube([q(9.4, 5, 1), q(11.4, 8.4, .4), q(21.6, 9.2, .4)], [.8], 'gun'); c.tube([q(9.4, -5, 1), q(11.4, -8.4, .4), q(21.6, -9.2, .4)], [.8], 'gun')
    c.blob(q(17.6, 1, 2.6), (4.2, 5.6, 2.2), 'snow', R=B); c.blob(q(14, -2.4, 2.4), (2.6, 3, 1.8), 'snow', R=B, new=False)
    return q(4, 0), q(22, 0)


def gloved(s):
    """The palm of a garden glove on his front knee, sewn on with her thread. It still has its thumb."""
    from raster import ik
    c, p, b = s.c, s.p, s.b; f, F = V(*p['footL']) * (b['stance'], b['leg'] / 9, 1), rot('z', p['toeL']); hip = s.pel + V(0, -.5, -b['hip']); knee, ankle = ik(hip, f + F @ V(-.8, 3.6, 0), b['leg'], b['leg'], (1, .15, -.12))
    d = (hip - ankle) / np.linalg.norm(hip - ankle); n = V(.72, 0, .7); n = n - d * (n @ d); n /= np.linalg.norm(n); K = np.stack([np.cross(d, n), d, n], 1); o = knee + n * b['shin'] * .9 + d * .8
    c.blob(o, (3.3, 3.6, 1.2), 'glove', R=K); c.tube([o + K @ V(2.2, .6, .6), o + K @ V(4.4, 2.6, 1)], [1.3, 1.], 'glove'); c.tube([o + K @ V(-2.6, -3.2, .7), o + K @ V(2.6, -3.2, .7)], [.9], 'hem')
    for x, y in ((-2.8, 1.6), (-1.2, 3.2), (1, 3.3), (-3, -.8)): s.line(o + K @ V(x * .8, y * .8, 1.4), o + K @ V(x * 1.3, y * 1.3, .8), hexc('90ecd4'))


def toweled(s, hand):
    """Half a napkin, tied round the sleeve of the arm that holds the pistol. The other half is still somewhere on the table."""
    from raster import ik
    c, p, b = s.c, s.p, s.b; el, _ = ik(s.sh[-1], hand, b['arm'], b['arm'], p['elbowL']); d = (hand - el) / np.linalg.norm(hand - el); u = np.cross(d, (0, 0, 1.)); u /= np.linalg.norm(u); z = np.cross(d, u); o = lerp(el, hand, .34); q = lambda a, y=0., k=1.: o + (u * np.cos(a) + z * np.sin(a)) * (b['upper'] + .5) * k + d * y
    for y in (-1.5, 0, 1.5): c.tube([q(a, y) for a in np.linspace(0, 6.283, 19)], [1.2], 'towel', new=y < -1)
    [c.mark(q(a, 1.8, 1.42), hexc('7c5cb8'), 3) for a in np.arange(0, 6.2, .14)]; k = o + V(0, -b['upper'] - .6, 1.6)
    for x, l in ((-2.4, 6.4), (1.6, 5.2)): c.tube([k, k + V(x * .6, -l * .55, .6), k + V(x, -l, .8)], [1.2, 1.7, 1.5], 'towel', new=False)


def bathed(s):
    """The collar of the Guest Robe, and the bow of its cord."""
    c, p, b = s.c, s.p, s.b; ch, w = b['chest'][0], b['waist'][0]
    c.tube([s.at((w + 1, 2.4, -.6)), s.at((ch + 1.8, 7.6, -3)), s.at((ch - .4, 13.4, -5.4)), s.at((-4.4, 15, -3.6)), s.at((-4.8, 15, 3.6)), s.at((ch - .4, 13.4, 5.4)), s.at((ch + 2, 7.4, 3.4)), s.at((w + 1.4, 2.4, .4))], [1.7, 2.2, 2.2, 2.4, 2.4, 2.2, 2.4, 1.8], 'lining')
    k = s.at((w + 1.8, 2.4, 1.6)); c.blob(k, 1.8, 'grip')
    for z, l in ((2.4, 8), (-1.4, 6)): c.tube([k, k + V(2, -l * .5, z), k + V(1.6, -l, z * 1.4)], [1.1, 1.1, 1.4], 'grip')
    o = s.at((ch + .6, 9.6, 5.6)); [c.mark(o + s.Tw @ V(0, 1.7 * np.sin(q), 1.7 * np.cos(q)), hexc('7c9cc8'), 3) for q in np.linspace(0, 5.6, 9)]


def fork(s, hand, deg):
    """Garden Fork: it has turned over the same bed for twenty years. Three tines, of which one has met a stone, and earth between them."""
    c, B = s.c, rot('z', deg); q = lambda x, y, z=0: hand + B @ V(x, y, z)
    c.tube([q(-6, 0), q(7, 0)], [1.9, 1.6], 'wood'); c.tube([q(-6, 0), q(-7.4, 3.2), q(-10.2, 3.2), q(-10.2, -3.2), q(-7.4, -3.2), q(-6, 0)], [1.4], 'wood'); c.tube([q(3.6, 0), q(5.6, 0)], [2.3], 'cord'); c.tube([q(6.6, 0), q(10.4, 0)], [2.4, 2.1], 'gun')
    c.tube([q(12.4, 8.2), q(11.6, 6.6), q(11.2, 0), q(11.6, -6.6), q(12.4, -8.2)], [1.2, 1.5, 1.8, 1.5, 1.2], 'steel')
    for y, l, d in ((8, 26, 0), (0, 27.4, 0), (-8, 24, -2.6)): c.tube([q(11.8, y), q(19, y * 1.03, 1), q(l, y * 1.02 + d, .2)], [1.25, 1.15, .4], 'steel'); s.line(q(13, y + .2, 1.4), q(22, y + .2, 1.4), hexc('f8fcff'))
    c.blob(q(12.2, 5, .6), (1.6, 1.8, 1.4), 'soil', R=B); c.blob(q(12.4, -4.6, .6), (1.6, 2.2, 1.4), 'soil', R=B, new=False); c.tube([q(12.4, 3.4, 1), q(15, 4.6, 1.4), q(17, 3.4, 1.6)], [.9, .8, .4], 'leaf')
    return q(4, 0), q(22, 0)


def cane(s, hand, deg):
    """Walking Stick: found in the queue, polished by waiting. A straight dark stick, a crook to hold it by, a ferrule of brass, and nothing else."""
    c, B = s.c, rot('z', deg); q = lambda x, y, z=0: hand + B @ V(x, y, z)
    c.tube([q(-5, 0), q(23, 0)], [2.0, 1.6], 'cane'); c.tube([q(-5, 0), q(-9, -.4), q(-11.6, -3.6), q(-10.2, -7.4), q(-6.6, -8)], [2.0, 2.1, 2.1, 2.0, 1.7], 'cane', new=False); c.tube([q(4.4, 0), q(6.8, 0)], [2.5], 'trim'); c.tube([q(22.6, 0), q(27, 0)], [2.2, 1.7], 'trim')
    s.line(q(8, .5, 1.6), q(21, .5, 1.4), hexc('f0bc88')); return q(4, 0), q(27, 0)


def popper(s, hand, deg):
    """Party Popper: a paper cone with gold bands. He holds it like a dagger, and the paper comes out at the wide end."""
    c, B = s.c, rot('z', deg); q = lambda x, y=0, z=0: hand + B @ V(x, y, z)
    c.tube([q(-4), q(-8, -1.6), q(-11, .6)], [.7], 'cord'); R_ = B @ rot('z', -90); [c.hull(q((a + b) / 2), drum((b - a) / 2, 1.6 + .27 * (a + 4), 14, 1.6 + .27 * (b + 4)), m, R=R_, new=a < 0) for a, b, m in ((-4, 3, 'cone'), (3, 6.4, 'trim'), (6.4, 13, 'cone'), (13, 16.4, 'trim'), (16.4, 22, 'cone'))]; c.hull(q(22.4), drum(.5, 6.6, 14), 'mouth', R=R_)
    for i, (x, y, z) in enumerate(((26, 3, 1), (28, -2, 2), (25, -4.6, -1), (30, 1.4, -2))): c.blob(q(x, y, z), 1.2, ('trim', 'cord', 'cone', 'gum')[i])
    return q(4), q(27)


def rolling(s, hand, deg):
    """Rolling Pin: from the kitchen in which it had nothing to do for two years. Flour still sticks to it."""
    c, B = s.c, rot('z', deg); q = lambda x, y=0, z=0: hand + B @ V(x, y, z)
    c.tube([q(-5), q(6)], [1.7, 1.7], 'wood'); c.blob(q(-6), 2.2, 'wood'); c.tube([q(6.4), q(23)], [4, 4], 'beech'); c.tube([q(23), q(28)], [1.7], 'wood'); c.blob(q(28.6), 2.2, 'wood')
    [c.blob(q(x, y, 3.4), (1.6, 1.1, .8), 'gum', R=B) for x, y in ((11, 1), (18, -1))]; return q(4), q(27)


def butter(s, hand, deg):
    """Butter Knife: from a table that does not wobble. It has no edge at all, and there is still butter on it."""
    c, B = s.c, rot('z', deg); q = lambda x, y=0, z=0: hand + B @ V(x, y, z)
    c.tube([q(-8), q(-3), q(6)], [2.4, 1.7, 1.5], 'ivory'); c.hull(q(6.6), slab(1, 2.2, 2, .5), 'trim', R=B); c.hull(q(15.6, .4), slab(8.6, 2.9, .9, .7), 'steel', R=B); c.blob(q(24, 1), (4.6, 4.1, 1.2), 'steel', R=B, new=False)
    s.line(q(9, -1.4, 1.4), q(23, -1.4, 1.4), hexc('8494b0')); c.blob(q(22.4, 2.6, 1.4), (4, 2.4, 1.8), 'pat', R=B); c.blob(q(19.4, 3.4, 1.2), (2, 1.6, 1.5), 'pat', R=B, new=False); return q(4), q(27)


def dipper(s, hand, deg):
    """Casting Ladle: small enough for one hand, and its rim is still glowing."""
    c, B = s.c, rot('z', deg); q = lambda x, y=0, z=0: hand + B @ V(x, y, z); c.tube([q(-9), q(-2), q(12)], [1.7, 1.4, 1.3], 'handle'); c.blob(q(-9.6), 1.9, 'trim'); o = q(19.6, 1.4); c.blob(o + V(0, -2.6, 0), (6.2, 5.2, 6.2), 'pan')
    c.tube([o + V(6.3 * np.cos(a), 1.4, 6.3 * np.sin(a)) for a in np.linspace(0, 6.283, 21)], [1.3], 'ember'); c.blob(o + V(0, 1.2, 0), (5.4, .9, 5.4), 'ember'); return q(4), q(26, 2)


def smocked(s):
    """An apron of leather over the coat. Every spark has burnt a small star into it."""
    c = s.c; q = lambda a, y, k=1.: s.at(((6.9 + .10 * max(0, 4 - y)) * k * np.cos(a), y, (7.5 + .10 * max(0, 4 - y)) * k * np.sin(a)))
    for y in np.arange(5.6, -7.6, -.9): w = 1.35 if y > -5.5 else 1.1; c.tube([q(a, y) for a in np.linspace(-w, w, 13)], [1.], 'smock', new=y > 5.5)
    c.tube([q(a, 5.4, 1.06) for a in np.linspace(-1.9, 1.9, 17)], [1.2], 'strapp')
    for a, y in ((.1, 2.4), (.8, 1.6), (1.2, -3), (.4, -3.6)):
        o = q(a, y, 1.13); Z = s.T @ V(np.cos(a), 0, np.sin(a)); X = s.T @ V(-np.sin(a), 0, np.cos(a)); Y = s.T @ V(0, 1, 0)
        for u, v in ((0, 0), (0, 1), (0, -1), (1, 0), (-1, 0)): c.mark(o + X * u + Y * v, hexc('ffc460' if u or v else '3c1c18'), 2)


def scorched(s, hand):
    """A round piece of leather with a burn in it, on the sleeve of the arm that holds the pistol, for there every spark has landed."""
    c = s.c; el = ik(s.sh[-1], hand, s.b['arm'], s.b['arm'], s.p['elbowL'])[0]; o = lerp(s.sh[-1], el, .80) + c.toward(2.6); F = np.linalg.inv(c.V @ c.world); F = F / np.linalg.norm(F, axis=0); q = lambda x, y, z=0.: o + F @ V(x, y, z)
    c.blob(o, (3.1, 3.1, 2), 'hide'); [c.mark(q(x, y, 2.4), hexc('2c1418' if x * x + y * y < 1.2 else 'fcac48'), 6) for x in np.arange(-1.6, 1.7, .5) for y in np.arange(-1.6, 1.7, .5) if x * x + y * y < 3]


def spoon(s, hand, deg):
    """Wooden Spoon: stirred with so often that one side of it is worn flat. The bowl is still wet from the last soup."""
    c, B = s.c, rot('z', deg); q = lambda x, y=0, z=0: hand + B @ V(x, y, z)
    c.tube([q(-9), q(0), q(16)], [1.9, 1.5, 1.6], 'beech'); c.blob(q(22, .4), (7.2, 5.2, 2.2), 'beech', R=B); c.blob(q(22.6, .8, 1.5), (5.0, 3.5, 1.2), 'broth', R=B); c.blob(q(20.6, 2.0, 2.6), (1.3, .8, .4), 'gum', R=B)
    s.line(q(-6, .4, 1.6), q(13, .4, 1.6), hexc('fff0cc')); return q(4), q(27)


def axe(s, hand, deg):
    """Ice Pick: it knocks before it goes in. A shaft of ash, a head of steel with a long beak in front and a small spade behind."""
    c, B = s.c, rot('z', deg); q = lambda x, y=0, z=0: hand + B @ V(x, y, z)
    c.tube([q(-8), q(0), q(21)], [1.9, 1.6, 1.5], 'beech'); c.tube([q(-8.4), q(-10.6)], [1.5, .5], 'steel'); c.tube([q(-3), q(3)], [2.2], 'mitt'); c.hull(q(22), slab(2.2, 3, 1.8, .6), 'steel', R=B)
    c.tube([q(22, 2), q(23.4, -5), q(21.4, -11), q(17.6, -15.4)], [2, 1.8, 1.4, .4], 'steel'); c.poly([q(20.6, 2.6, .6), q(24, 2.6, .6), q(26.4, 9.4, .4), q(18.4, 9.4, .4)], 'steel', normal=(.1, .4, .8)); s.line(q(23.8, -3, 1.8), q(21.6, -10, 1.4), hexc('f8fcff')); return q(4), q(20, -14)


def furred(s, left, right):
    """What one wears on a mountain: a collar and a hem of fleece on the coat that he has anyway, high boots with a fleece edge, and mittens."""
    c, p, b = s.c, s.p, s.b
    c.tube([s.at((8.2 * np.cos(a) - .4, 12.8 + .8 * np.cos(3 * a), 8.8 * np.sin(a))) for a in np.linspace(0, 6.283, 25)], [2.4], 'fleece')
    for i, hand in ((-1, left), (1, right)):
        el, _ = ik(s.sh[i], hand, b['arm'], b['arm'], p['elbowL' if i < 0 else 'elbowR']); d = (hand - el) / np.linalg.norm(hand - el); c.blob(hand + d * .4, (b['fist'] * 1.24,) * 3, 'mitt'); c.tube([hand - d * 3.4, hand - d * 2], [b['fore'] * 1.5], 'fleece'); c.blob(hand + V(1.6, 2.2, 1), 1.6, 'mitt', new=False)
        f, F = V(*p['footL' if i < 0 else 'footR']) * (b['stance'], b['leg'] / 9, 1), rot('z', p['toeL' if i < 0 else 'toeR']); hip = s.pel + V(0, -.5, b['hip'] * i); knee, ankle = ik(hip, f + F @ V(-.8, 3.6, 0), b['leg'], b['leg'], (1, .15, .12 * i)); o = lerp(ankle, knee, .62); u = (knee - ankle) / np.linalg.norm(knee - ankle); c.tube([o - u * .7, o + u * .7], [b['shin'] * 1.36], 'fleece')


def nightshirt(s):
    """A long nightshirt with three buttons, buttoned one hole too low, and piping in the color of her thread."""
    c, b, p = s.c, s.b, s.p; w, ch = b['waist'][0], b['chest'][0]
    for y in (13.2, 9.8, 6.4, 3): c.blob(s.at((ch + .9 - .1 * (13 - y), y, .8)), 1.0, 'button')
    c.tube([s.at((-3.8, 14.8, -4)), s.at((ch - .2, 14.4, -3)), s.at((ch + .4, 13.8, 1)), s.at((ch - .4, 14.6, 4)), s.at((-3.8, 14.8, 4.6))], [1.5], 'button')
    a = [s.pel + V(-2.6 * p['flare'] - 2.6 + (10.2 + 1.6 * p['flare']) * np.cos(q), -9.8 + 1.2 * p['flare'], 9.8 * np.sin(q)) for q in np.linspace(-.3, 1.9, 9)]; [s.line(u, v, hexc('5cc8bc')) for u, v in zip(a, a[1:])]


def bonnet(s, h, o):
    """His silk bonnet for the night. It sits where it should, with a wide smooth band above the brow."""
    c = s.c; A = rot('z', 20); f = lambda x, y, z: h(o + A @ V(x, y, z)); c.blob(h(o + V(-1.0, 1.0, 0)), (13.2, 12.4, 13), 'silk', R=s.Hd)
    for a in np.linspace(0, 6.283, 12)[:-1]: c.tube([f(-2 + 12.6 * k * np.cos(a), 13 * np.sqrt(max(1 - k * k, 0)) - .4, 12.8 * k * np.sin(a)) for k in (.1, .45, .75, .96)], [.5, 1.2, 1.5, 1.1], 'silk', new=False)
    for a in np.linspace(.2, 6.1, 15): s.line(f(12.6 * np.cos(a), -1.6, 12.6 * np.sin(a)), f(11.6 * np.cos(a), 4.6 + 1.6 * np.sin(5 * a), 11.8 * np.sin(a)), hexc('126470'))
    c.tube([f(12.8 * np.cos(a) - .6, -4.2, 12.4 * np.sin(a)) for a in np.linspace(0, 6.283, 33)], [2.1], 'silkband')


def dined(s):
    """The Dinner Jacket: satin lapels, a white shirt, a small bow tie in teal."""
    c, b = s.c, s.b; w, ch = b['waist'][0], b['chest'][0]
    for z in (-1, 1): c.tube([s.at((w + 1.3, 3.4, .5 + .8 * z)), s.at((ch + 1.5, 8.4, .4 + 3.2 * z)), s.at((ch + .2, 13, .2 + 4.6 * z))], [1.0, 2.0, 1.5], 'satin')
    [c.mark(s.at((ch + 1.3 - .12 * (11 - y), y, .4)), hexc('34b0a8'), 3) for y in (6.2, 8.4)]
    if s.p.get('cloth') != 'napkin': [c.tube([s.at((ch + 1.2, 12.4, .4)), s.at((ch + 1.0, 12.8, .4 + 3.4 * z))], [1.0, 2.1], 'tie') for z in (-1, 1)]


def napkin(s):
    """The red cloth, folded and tucked into the collar. It is not what it was made for."""
    c, b = s.c, s.b; ch = b['chest'][0]; near, far, tip, mid = s.at((ch - 5.4, 14, 8.6)), s.at((ch + 2.6, 13.6, -4.4)), s.at((ch + .8, 1.6, 8.6)), s.at((ch + 4.2, 9.4, 7.6))
    c.poly([near, far, mid], 'scarf', normal=(.4, .6, .6)); c.poly([near, mid, tip], 'scarf', normal=(.1, .2, 1), new=False); c.poly([far, mid, tip], 'scarf', normal=(.9, .1, .3), new=False); c.tube([near, tip, far], [.9], 'scarf', new=False); s.line(mid, tip, hexc('7c1c2c')); [s.line(lerp(near, tip, t), lerp(near, tip, t + .07) + V(.6, .3, .6), hexc('90ecd4')) for t in np.arange(.2, .95, .14)]


def moored(s):
    """A piece of tarred rope, tied round the red cloth below his chin. It still remembers both ends, so both of them hang down."""
    c = s.c; q = lambda a, y=0., k=1.: s.neck + s.T @ V(.4 + 7.4 * k * np.cos(a), .4 + y, 7.9 * k * np.sin(a)); A = np.linspace(-1.9, 2.6, 25); c.tube([q(a) for a in A], [1.15], 'tarred', new=True); [c.mark(q(a, y * .9, 1.18) , hexc('5c3c28'), 2) for a in A[1::2] for y in (-1, 0, 1)]
    k = q(.75, -.4, 1.16); [c.tube([k, k + s.T @ V(.8 + 1.2 * u, -3.4, 1.2 - u), k + s.T @ V(.6 + 2.2 * u, -l, 1 - 1.6 * u)], [1.3, 1.2, 1.6], 'tarred') for u, l in ((-1, 5.), (1, 6.6))]; c.blob(k, 2.1, 'tarred')


def tied(s):
    """A piece of the baker's apron string, tied into the red cloth where it leaves his shoulder. It came out crooked."""
    c, w = s.c, s.p['wind'] * 2 * np.pi; t = .42; o = s.at((-4.2, 13.6, 2.4)) + V(-23 * t, -4 * t * t + np.sin(w - t * 5.2) * 2.7 * t + 1.5 * np.sin(t * 3.1), 2 * t + 4.4); D = rot('y', -90) @ rot('x', 12) * 1.15; q = lambda x, y, z=0: o + D @ V(z, y, x)
    for k in (-1, 1): c.tube([q(0, 0, .6), q(2.6 * k, 2.1, 1), q(4.7 * k, 1.0, .6), q(3.8 * k, -1.2, .6), q(0, 0, .6)], [1.05], 'apron', new=True); c.tube([q(.4 * k, -.4, .8), q(2.0 * k, -3.6, 1), q((2.4 if k > 0 else 3.6) * k, -6.6 if k > 0 else -5, .6)], [1.0, .9, 1.1], 'apron', new=False)
    c.blob(q(0, 0, 1.6), 1.5, 'apron')


def ironed(s):
    """The red cloth as the white ship gives it back: washed, starched and folded, it sticks out behind him like a board."""
    c = s.c; o = s.at((-4.2, 13.6, 2.4))
    for ln, dr, zz, r in ((25, -5, 1, 5), (18, -13, -3, 4)):
        d = V(ln, -dr, -zz) / np.linalg.norm(V(ln, dr, zz)); u = V(d[1], -d[0], 0); u = u / np.linalg.norm(u) * -1; q = lambda t, y, z=0: o + V(-ln * t, dr * t, zz * t + z) + u * y * (.55 + .45 * min(1, t * 3))
        c.poly([q(0, r), q(1, r), q(1, -r), q(0, -r)], 'scarf', normal=(.1, .5, .85)); c.tube([q(1, r), q(1, -r)], [.8], 'scarf', new=False)
        for t in (.36, .7): s.line(q(t, r, 1), q(t, -r, 1), hexc('8c1a34')); s.line(q(t + .05, r, 1), q(t + .05, -r, 1), hexc('ff9660'))
        s.line(q(.1, 0, 1), q(.98, 0, 1), hexc('ff9660')); [s.line(q(.93, y, 1), q(.93, y + .8, 1), hexc('90ecd4')) for y in np.arange(-r + 1, r - 1, 2.)]


def bowed(s):
    """The red cloth as a large bow at his collar: two full loops, a knot and two ends with the teal hem. One could keep a folded plan in there."""
    c = s.c; w = np.sin(s.p['wind'] * 2 * np.pi); k = s.at((4.6, 11.6, 7.4)); F = np.linalg.inv(c.V @ c.world); F = F / np.linalg.norm(F, axis=0); q = lambda x, y, z=0.: k + F @ V(x, y, z); teal, dark = hexc('90ecd4'), hexc('7c1430')
    for x, y, l in ((-4.6, -8.4, -1), (3.6, -9.8, 1)):                                      # the ends first, they lie below the loops
        e = q(x + .6 * w, y, .6); c.tube([q(.4 * l, -.6, 0), q(x * .55, y * .5, 1), e], [1.3, 2.3, 2.9], 'scarf'); s.line(e + F @ V(-2.4, .3, 3.2), e + F @ V(2.4, .3 + .5 * l, 3.2), teal)
    for m, up in ((-1, 1.6), (1, .6)):
        P = [q(0, 0, .8), q(3.6 * m, 3.6 + up, 1.4), q(8.6 * m, 4.4 + up + .4 * w, 1.2), q(9.8 * m, .2 + .4 * w, 1.0), q(7.2 * m, -2.6, 1.2), q(3 * m, -1.4, 1.4), q(0, 0, .8)]
        c.tube(P, [1.2, 2.1, 2.3, 2.2, 2.0, 1.6, 1.1], 'scarf'); c.blob(q(5.8 * m, 1.2 + up * .5, .4), (4.2, 3.0, 1.4), 'scarfin', R=F, new=True); s.line(q(2.4 * m, .8, 3.6), q(5.4 * m, 2 + up * .5, 3.0), dark)
    c.blob(q(0, .2, 2.4), (2.5, 2.9, 2.3), 'scarf', R=F)


def hooded(s, h, o):
    """The red cloth against the soot: laid over the hair, knotted under the chin, and over the top runs a seam of teal thread."""
    c = s.c; w = np.sin(s.p['wind'] * 2 * np.pi); q = lambda x, y, z: h(o + V(x, y, z)); teal = hexc('90ecd4')
    c.blob(q(-3.6, .6, 0), (13.2, 15.4, 15.6), 'scarf', R=s.Hd); c.blob(q(-10, -9, 0), (7, 9, 9.4), 'scarf', R=s.Hd, new=False)
    c.tube([q(5.4 - 3.4 * (np.cos(a) < 0) * -np.cos(a), .6 + 14.2 * np.cos(a), 14.4 * np.sin(a)) for a in np.linspace(-2.5, 2.5, 25)], [1.7], 'scarf')      # the hem round his hair
    c.tube([q(2.6, -10.6, 9), s.neck + s.T @ V(-1, 1, 7.4), s.neck + s.T @ V(4.6, -1.8, 5)], [2.6, 3, 2.4], 'scarf', new=False)
    for a in np.arange(-1.1, .8, .3): P = [q(-3.6 + 11.2 * np.sin(a + d), .6 + 13.1 * np.cos(a + d), 9.4 + e) for d, e in ((-.1, -1.4), (.1, 1.4))]; [s.line(P[0] + V(u, 0, 0), P[1] + V(u, 0, 0), teal) for u in (0, .6)]
    k = s.neck + s.T @ V(6, -2.4, 5)
    for ln, dr, z, r in ((11, -10, 2.4, [1.4, 2.4, 2.8, 2.2]), (4, -13, 3, [1.4, 2.2, 2.6, 2])): P = [k + V(-ln * t - w * t, dr * t, z * t) for t in np.linspace(0, 1, 6)]; c.tube(P, r, 'scarf'); s.line(P[-1] + V(-1.6, .8, 3), P[-1] + V(2, .6, 3), teal)
    c.blob(k + V(0, 0, 1.4), (2.6, 2.4, 2.2), 'scarf')


def clockpin(c, o, F, line):
    """A safety pin made from the hand of a clock: a ring, a thin hand and its arrow. F: axes of the picture."""
    q = lambda x, y, z=0.: o + F @ V(x, y, z); c.tube([q(-4.6, -1.2, 2.6), q(0, 0, 3.6), q(5.2, 1.6, 2.6)], [.75], 'trim'); c.tube([q(4.2, 3.4, 2.6), q(7.6, 2.3, 2.4), q(5.0, -.3, 2.6)], [.8], 'trim'); c.tube([q(-6 + 1.7 * np.cos(a), -1.7 + 1.7 * np.sin(a), 2.6) for a in np.linspace(0, 6.283, 13)], [.65], 'trim')


def kerchiefed(s, at, out, tone='scarf'):
    """The red cloth as a short neckerchief: a roll round the neck, one corner in front, two short ends behind, and a pin made from the hand of a clock."""
    c, p = s.c, s.p; w = np.sin(p['wind'] * 2 * np.pi); F = np.linalg.inv(c.V @ c.world); F = F / np.linalg.norm(F, axis=0)
    a, b, m, e = s.at((at - 7.6, 14, 6.6)), s.at((at + 1.4, 13.4, -5.4)), s.at((at + 2.4, 9.6, 5.2)), s.at((at - .6 + .4 * w, 3.6, 8.2)); N = V(.3, .2, 1.)
    c.poly([a, b, m], tone, normal=(.4, .5, .7)); c.poly([a, m, e], tone, normal=(.1, .2, 1), new=False); c.poly([b, m, e], tone, normal=(.8, .1, .4), new=False); c.tube([a, e, b], [1.], tone, new=False)
    for t in (.25, .5, .75): s.line(lerp(a, e, t) + V(1.2, -.2, 2), lerp(a, e, t + .1) + V(1.2, -.2, 2), hexc('90ecd4'))
    k = s.neck + s.T @ V(-7.0, -.6, 2.6)
    for ln, dr, z in ((9, 1.5, 1), (7, -5.5, 2.4)): c.tube([k, k + V(-ln * .5, dr * .4 + 1.3 * w, z), k + V(-ln, dr - 1.4 * w, z)], [1.5, 2.5, 1.3], tone)
    c.blob(k, 2.3, tone); clockpin(c, s.at((at + .4, 10.2, 8.6)), F, s.line)


def crowbar(s, hand, deg):
    """Crowbar: a small one, painted teal by somebody who was proud of it, and at both ends the paint is gone."""
    c, B = s.c, rot('z', deg); q = lambda x, y=0, z=0: hand + B @ V(x, y, z)
    c.tube([q(-8), q(0), q(19)], [1.7, 1.7, 1.7], 'teal_'); c.tube([q(-8), q(-10.6, .6), q(-13, 2.4)], [1.7, 1.9, .9], 'steel'); c.tube([q(18), q(22, .4), q(25.4, -1.6), q(26.2, -5.4), q(24.2, -8.6)], [1.8, 2.0, 2.1, 1.9, .8], 'steel'); c.tube([q(-2.6), q(3)], [2.2], 'grip'); s.line(q(5, .6, 1.8), q(17, .6, 1.8), hexc('b4f4e4')); return q(4), q(26, -4)


def hatted(s, h, o):
    """A hat for a town where one wears one: grey felt, a teal ribbon, and wide enough for him."""
    c = s.c; A = rot('z', 14); f = lambda x, y, z=0.: h(o + A @ V(x, y, z)); R_ = s.Hd @ A
    c.hull(f(-.4, 7.6), drum(1.1, 15.6, 26), 'felt_', R=R_); c.hull(f(-.6, 9.8), drum(1.7, 10.4, 24), 'teal_', R=R_); c.hull(f(-.6, 14), drum(3.8, 10.0, 24, 8.8), 'felt_', R=R_); c.blob(f(-.6, 17.6), (8.8, 1.6, 8.6), 'felt_', R=R_, new=False)


def shod(s):
    """Shoes, polished this morning, and above them a hand of pale sock."""
    s.legs('pants', 'shoe', None, high=.9, shin='sock_')


def popgun(s, hand, deg):
    """The pistol of a child: carved out of one piece of wood, painted, with a cork on a string in front."""
    c, B = s.c, rot('z', deg); q = lambda x, y, z=0: hand + B @ V(x, y, z)
    c.tube([q(.6, 2.6), q(-1.4, -2.4), q(-4.0, -6.4)], [2.1, 2.2, 2.6], 'wood'); c.hull(q(3.2, 4.8), slab(5.4, 2.7, 2.4, 1.0), 'wood', R=B); c.tube([q(7.4, 2.6), q(6.6, -1.2), q(2.4, -1.4)], [.9], 'string')
    c.tube([q(8, 5.4), q(19, 5.4)], [2.5, 2.3], 'paint'); c.tube([q(18, 5.4), q(20.4, 5.4)], [3.0], 'wood'); c.tube([q(20, 5.4), q(24.4, 5.6)], [2.1, 2.7], 'cork'); c.blob(q(3.2, 5.2, 2.4), 1.5, 'lamp')
    n = 9; [s.line(q(9 + 13 * a, 2.6 - 5 * np.sin(np.pi * a), 1), q(9 + 13 * (a + 1 / n), 2.6 - 5 * np.sin(np.pi * (a + 1 / n)), 1), hexc('f8ecc8')) for a in np.arange(n) / n]
    return q(25, 5.6)


def stick(s, hand, deg):
    """The dagger of a child: two laths and a lot of string, blunt on purpose."""
    c, B = s.c, rot('z', deg); q = lambda x, y, z=0: hand + B @ V(x, y, z)
    c.tube([q(-6, 0), q(3, 0)], [1.6], 'wood'); c.hull(q(13, 0), slab(10, 2.6, .9, .7), 'lath', R=B); c.hull(q(23.4, 0), slab(2.2, 1.7, .9, .8), 'lath', R=B, new=False); c.hull(q(3.6, 0, .6), slab(1.4, 6, 1.4, .4), 'wood', R=B)
    c.tube([q(2, 2.4, 1.6), q(5.4, -2.4, 2)], [.7], 'string'); c.tube([q(2, -2.4, 1.6), q(5.4, 2.4, 2)], [.7], 'string'); s.line(q(8, .4, 1.4), q(19, .4, 1.4), hexc('a47c50'))
    return q(4, 0), q(25, 0)


def fingers(s, side):
    """Three short lines tell the fist from a ball."""
    c, hand, r = s.c, s.hands[side], s.b['fist']; d = s.Tw @ V(1, 0, 0); f = np.linalg.inv(c.V)
    look = lambda x, y: hand + f @ V(x, y, r * 1.02) / 1.1
    for y in (1.3, -.6): s.line(look(.2, y), look(2.4, y - .3), hexc('381a1c'))


def cartridges(c, at, case='trim', tip='edge'):
    """Two cartridges of the pistol, kept in his hair. As a child he keeps two crayons there."""
    for x, y in ((4.2, 7.6), (8.6, 5.2)): c.tube([at(x, y, 13.4 - x * .35), at(x + 1.8, y + 3.6, 12.6 - x * .35)], [1.7], case); c.tube([at(x + 2.0, y + 4.2, 12.4 - x * .35), at(x + 3.0, y + 6.2, 11.6 - x * .35)], [1.6, .6], tip)


def posted(s):
    """A postage stamp on the shaft of his front boot, postmarked at six. It holds without a thread, for that is what a stamp does."""
    from rig import ik
    c, p, b = s.c, s.p, s.b; f = V(*p['footR']) * (b['stance'], b['leg'] / 9, 1); F = rot('z', p['toeR']); hip = s.pel + V(0, -.5, b['hip']); knee, ankle = ik(hip, f + F @ V(-.8, 3.6, 0), b['leg'], b['leg'], (1, .15, .12)); d = (knee - ankle) / np.linalg.norm(knee - ankle)
    v = c.toward(1); v = v - (v @ d) * d; v = v / np.linalg.norm(v); u = np.cross(d, v); o = lerp(knee, ankle, .82) + v * (b['shin'] * 1.02 + .6); K = np.stack([u, d, v], 1)
    c.hull(o, slab(2.7, 3.0, .4, .1), 'gum', R=K); c.hull(o + v * .5, slab(1.6, 1.9, .3, .1), 'sea', R=K, new=False)
    for a in np.linspace(.2, 6.0, 9): c.mark(o + v * 1.4 + u * (1.1 + 1.9 * np.cos(a)) + d * (1.0 + 1.9 * np.sin(a)), hexc('30284c'), 3)
    c.mark(o + v * 1.4 + u * 1.1 + d * 1.9, hexc('30284c'), 3); c.mark(o + v * 1.4 + u * 1.1 + d * .4, hexc('30284c'), 3)


def salted(s, hand):
    """A strip of sailcloth around the wrist of his pistol hand, and the sea has drawn a white rim on it."""
    c = s.c; d = (s.elbow - hand) / np.linalg.norm(s.elbow - hand); u = np.cross(d, V(0, 0, 1)); u /= np.linalg.norm(u); v = np.cross(d, u); r = s.b['fore'] * 1.22
    c.tube([hand + d * 1.9, hand + d * 5.6], [r, r * 1.08], 'sail', new=True)
    for i, a in enumerate(np.linspace(0, 6.283, 25)): o = hand + (u * np.cos(a) + v * np.sin(a)) * (r + .7); i < 24 and c.blob(o + d * (2 + .7 * np.sin(3 * a)), .8, 'salt', new=False)
    k = hand + d * 4.6 + c.toward(1) / np.linalg.norm(c.toward(1)) * (r + .4); c.blob(k, 1.5, 'sail'); [c.tube([k, k + V(-2.6 * q, -3.4, .8), k + V(-3.6 * q, -6 + q, .6)], [1, 1.1, .8], 'sail') for q in (.4, 1.2)]


def dress(s):
    c, p = s.c, s.p
    low, child = p.get('low'), p.get('child')
    if child: s.train(((15, 1, 0, [2.6, 3.6, 4.2, 4.0, 3.4, 1.4]), (8, -4, 1.7, [2.4, 3.2, 3.4, 2.8, 1.2])), s.at((-4.0, s.b['torso'] - 1.4, 2.0)))       # it has not grown, he has shrunk
    elif p.get('cloth') == 'short': s.tails(((14, -5, 2, 0, [2.6, 3.4, 3.8, 3.0, .9]), (10, -9, -2, 1.7, [2.4, 3.0, 2.8, .8]), (15, -1, 4, .5, [2.2, 2.4, 1.6, .5])), s.at((-4.2, 13.6, 2.4)))       # torn, with threads that hang
    elif p.get('cloth') == 'double': s.tails(((45, -9, 2, 0, [2.6, 3.6, 4.2, 4.2, 4.0, 3.4, 1.4]), (37, -21, -3, 1.7, [2.4, 3.2, 3.8, 3.8, 3.2, 1.2])), s.at((-4.2, 13.6, 2.4)))   # with her half sewn on
    elif p.get('cloth') == 'half' and p.get('ironed'): ironed(s)
    elif p.get('cloth') == 'back': s.tails(((11, -19, 1, 0, [2.6, 3.4, 4.0, 4.0, 3.2, 1.4]), (6, -23, -2, 1.7, [2.4, 3.0, 3.4, 2.8, 1.2])), s.at((-4.6, 12.6, 1.4)))       # out of the way of the sparks
    elif p.get('cloth') == 'half':                                  # his half, and a hem in the color of her thread
        for (ln, dr, zz, ph, rs) in ((23, -4, 2, 0, [2.6, 3.4, 4.0, 3.6, 2.4]), (16, -11, -3, 1.7, [2.4, 3.0, 3.2, 1.8])):
            s.tails(((ln, dr, zz, ph, rs),), s.at((-4.2, 13.6, 2.4))); q = lambda t, y: s.at((-4.2, 13.6, 2.4)) + V(-ln * t, dr * t * t + np.sin(ph + p['wind'] * 2 * np.pi - t * 5.2) * 2.7 * t * min(1.6, ln / 26) + 1.5 * np.sin(t * 3.1) + y, zz * t + 3.6)
            for y in np.arange(-3, 3.1, 1.5): s.line(q(.93, y), q(.84, y + .3), hexc('90ecd4'))
    elif p.get('cloth') in ('napkin', 'none', 'bow', 'hood', 'neck'): pass
    elif low != 'head': s.tails(((31, -3, 2, 0, [2.6, 3.4, 4.0, 4.0, 3.2, 1.4]), (21, -14, -3, 1.7, [2.4, 3.0, 3.4, 2.8, 1.2])), s.at((-4.2, 13.6, 2.4)))
    if p.get('cloth') in ('sewn', 'double'):                        # a seam runs across both ends
        for (ln, dr, zz, ph), n in (((31, -3, 2, 0), 5), ((21, -14, -3, 1.7), 3)) if p['cloth'] == 'sewn' else (((45, -9, 2, 0), 5), ((37, -21, -3, 1.7), 4)):
            q = lambda t, y, x=0: s.at((-4.2, 13.6, 2.4)) + V(-ln * t + x, dr * t * t + np.sin(ph + p['wind'] * 2 * np.pi - t * 5.2) * 2.7 * t * min(1.6, ln / 26) + 1.5 * np.sin(t * 3.1) + y, zz * t + 3.4)
            for i in range(-n + 2, n - 1): x = .5 * i * (-1) ** i; s.line(q(.5, 1.6 * i, x - 1.4), q(.5, 1.6 * i + .8, x + 1.6), hexc('90ecd4'))
    if child: s.shorts('pants', 'skin', 'sock', 'boot', 'plaster')
    elif p.get('shoes'): shod(s)
    else: s.legs('pants', 'boot', 'boot' if p.get('night') else 'trim', high=.36)
    if p.get('stamp'): posted(s)
    if p.get('glove'): gloved(s)
    long = p.get('long')
    if long: s.skirt('coat', 'lining', length=13, wide=9.0, tail=5, inner='lining')
    elif child: s.skirt('coat', 'coat', length=4.6, wide=5.6, tail=1)
    else: s.skirt('coat', 'coat', length=5 if low else 8, wide=6.6, tail=1 if low else 3)
    s.trunk('coat', belt='grip', buckle=None if p.get('robe') else 'trim')
    if p.get('night'): nightshirt(s)
    elif p.get('robe'): bathed(s)
    if low:                                                         # one wide stripe around the jersey
        for y in (7.2, 9.0): c.tube([s.at((5.9 * np.cos(a), y, 6.5 * np.sin(a))) for a in np.linspace(0, 2 * np.pi, 21)], [1.0], 'stripe', new=False)
    c.new()                                                                              # the shirt between the open sides of the coat
    for y0, y1, w in () if low or child or p.get('robe') else ((4, 8, 2.0), (8, 12.6, 2.9)): c.poly([s.at(v) for v in ((5.6, y0, w + .6), (6.9, y1, w + 1), (6.9, y1, -w), (5.6, y0, -w + .4))], 'shirt', normal=(.5, .4, .6), new=False)
    if p.get('dinner'): dined(s)
    if p.get('cook'): import tablewear; tablewear.cook(s); tablewear.bib(s)
    if p.get('cloth') == 'napkin': napkin(s)
    sl = 'sleeve' if p.get('vested') else 'coat'; left = s.arm(-1, sl, 'skin', 'skin', sl if p.get('vested') else 'shirt', roll=.16, wrap=.3); right = s.arm(1, sl, 'skin', 'skin', sl if p.get('vested') else 'shirt', roll=.16, wrap=.3); fingers(s, 1); fingers(s, -1)
    if p.get('towel'): toweled(s, left)
    if long and not p.get('patch') and not p.get('robe') and not p.get('smooth'):                                # mended many times
        at = s.sh[1] + s.Tw @ V(1.0, .6, 3.0); c.blob(at, (2.9, 2.7, 1.6), 'patch', R=s.Tw)
        for x, y in ((-2.6, 1.6), (0, 2.8), (2.6, 1.4), (2.2, -1.8), (-2.2, -1.8)): s.line(at + s.Tw @ V(x * .8, y * .8, 1.4), at + s.Tw @ V(x * 1.4, y * 1.4, .8), hexc('90ecd4'))
    if p.get('patch'):
        s.elbow = ik(s.sh[1], right, s.b['arm'], s.b['arm'], p['elbowR'])[0]; patches(s); p.get('sail') and salted(s, right)
    s.off = left if p.get('bare') else popgun(s, left, p['aim']) if child else pistol(s, left, p['aim']); s.hilt = s.tip = right
    if not p.get('sheathed'): s.hilt, s.tip = stick(s, right, p['blade'][1]) if child else crowbar(s, right, p['blade'][1]) if p.get('crowbar') else axe(s, right, p['blade'][1]) if p.get('axe') else spoon(s, right, p['blade'][1]) if p.get('spoon') else dipper(s, right, p['blade'][1]) if p.get('dipper') else butter(s, right, p['blade'][1]) if p.get('butter') else popper(s, right, p['blade'][1]) if p.get('popper') else rolling(s, right, p['blade'][1]) if p.get('pin') else cane(s, right, p['blade'][1]) if p.get('cane') else fork(s, right, p['blade'][1]) if p.get('fork') else spade(s, right, p['blade'][1]) if p.get('spade') else brush(s, right, p['blade'][1]) if low == 'court' else dagger(s, right, p['blade'][1], p.get('glass'))
    if p.get('patch') and not p.get('sheathed') and not p.get('spade'):                    # it remembers more than it lets on
        B = rot('z', p['blade'][1]); [s.line(right + B @ V(x, 3.0 - .1 * abs(x - 12), .9), right + B @ V(x + .6, 1.8, .9), hexc('20243c')) for x in (10, 15, 19)]; s.line(right + B @ V(4.6, -1.6, .9), right + B @ V(6.6, 1.6, .9), hexc('34b0a8'))
    if p.get('snow'): furred(s, left, right)
    if p.get('cloth') == 'napkin': c.tube([s.neck + s.T @ V(.2 + 6.4 * np.cos(a), -.8, 6.8 * np.sin(a)) for a in np.linspace(0, 6.283, 17)], [1.6], 'shirt')
    elif low == 'head': c.blob(s.neck + s.T @ V(.2, -.6, 0), (5.6, 2.2, 6.0), 'stripe', R=s.T)
    else: c.blob(s.neck + s.T @ V(.2, -.4, 0), (6.8, 3.0, 7.2), 'scarf', R=s.T); c.blob(s.neck + s.T @ V(1.0, 1.8, 0), (5.8, 2.2, 6.0), 'scarf', R=s.T, new=False)
    if p.get('apron') and p.get('cloth') not in ('bow', 'hood', 'neck'): tied(s)
    if p.get('cloth') == 'bow': bowed(s)
    if p.get('cloth') == 'neck': kerchiefed(s, 5.4, 1)
    if p.get('rope') and p.get('cloth') not in ('bow', 'hood', 'neck'): moored(s)
    if p.get('smock'): smocked(s)
    if p.get('scorch'): scorched(s, left)
    if low in ('salt', 'court'): c.tube([s.neck + s.T @ V(.2 + 7.2 * np.cos(a), -2.2, 7.5 * np.sin(a)) for a in np.linspace(-1.7, 1.7, 15)], [.9], 'salt')
    h = s.skull(); Hd = s.Hd; w = np.sin(p['wind'] * 2 * np.pi) * .4
    c.blob(h((1.6, .2, 0)), (7.6, 7.4, 7.4), 'skin', R=Hd); c.blob(h((3.4, -3.6, 0)), (5.6, 4.0, 5.8), 'skin', R=Hd, new=False)
    c.blob(h((9.4, -1.6, .6)), (1.6, 1.7, 1.9), 'skin', R=Hd, new=False)
    if not child: c.tube([h((4.6, -7.0, 3.6)), h((8.2, -6.6, 1.4)), h((8.0, -6.8, -1.6))], [1.5, 1.7, 1.2], 'hair')                 # a short beard on the chin
    o = V(-4.6 - w, 7.2, 0); c.blob(h(o), (10.4, 10.0, 10.8) if p.get('night') else (12.6, 12.0, 12.2), 'hair', R=Hd)                                           # one round cloud, all of it small curls
    for i in range(0 if p.get('night') else 80):
        y = 1 - 2 * (i + .5) / 80; a = i * 2.399963; n = V(np.sqrt(1 - y * y) * np.cos(a), y, np.sqrt(1 - y * y) * np.sin(a))
        if n[0] < .5 or y > .1: c.blob(h(o + n * (11.8, 11.4, 11.4)), 3.0, 'hair', new=False)
    if p.get('hat'): hatted(s, h, o)
    if p.get('cloth') == 'hood': hooded(s, h, o)
    if p.get('night'): bonnet(s, h, o)
    else: cartridges(c, lambda *v: h(o + V(*v)), *(('paint', 'lath') if child else ()))
    if low == 'head':                                               # the cloth holds the hair, with a knot at the back
        band = [h(o + V(12.2 * np.cos(a), 1.6 + 4.6 * np.cos(a) - .8, 12.6 * np.sin(a))) for a in np.linspace(0, 2 * np.pi, 25)]
        c.tube(band, [2.7], 'scarf'); k = h(o + V(-12.6, -4, 2)); c.blob(k, 2.8, 'scarf'); u = np.sin(p['wind'] * 2 * np.pi)
        for y, l in ((4, 25), (-4, 18)): c.tube([k, k + V(-l * .4, y * .5 + 2 * u, 2), k + V(-l * .75, y + 1 - 2.4 * u, 3), k + V(-l, y * 1.3 - 2 + 2 * u, 3)], [2.0, 3.2, 3.0, .9], 'scarf')
    c.blob(h((-1.4, -2.2, 7.0)), (1.8, 2.4, 1.4), 'skin', R=Hd); child or c.blob(h((-1.4, -5.4, 7.8)), 1.3, 'trim')
    s.face(h((6.6, .2, 4.6)), h((9.2, .2, -2.8)), hexc('2c1420'), hexc('1c1018'))


def higher(p):
    """Who wears the cloth on the head touches it there."""
    return {k: v for k, v in dict(handR=p.get('brow'), elbowR=p.get('brow') and (1, -.2, .5)).items() if v}


def draw(p): return rig.render(p, BUILD, MATS, dress)
def draw_dusk(p): return rig.render(p | dict(long=True), BUILD, DUSK, dress)
def draw_low(p): return rig.render(p | dict(low='head', glass=True) | higher(p), BUILD, LOW, dress)
def draw_splinter(p): return rig.render(p | dict(low='head', glass=True) | higher(p), BUILD, SPLINTER, dress)
def draw_salt(p): return rig.render(p | dict(low='salt', glass=True), BUILD, SPLINTER, dress)
def draw_brush(p): return rig.render(p | dict(low='court'), BUILD, COURT, dress)
def draw_double(p): return rig.render(p | dict(low='court', cloth='double'), BUILD, COURT, dress)
def draw_patch(p): return rig.render(p | dict(long=True, patch=True, cloth='short'), BUILD, PATCH, dress)
def draw_sewn(p): return rig.render(p | dict(long=True, patch=True, cloth='sewn'), BUILD, PATCH, dress)
def draw_spade(p): return rig.render(p | dict(long=True, patch=True, cloth='half', spade=True), BUILD, PATCH, dress)
def draw_knit(p): return rig.render(p | dict(long=True, patch=True, cloth='half', spade=True, knitted=True), BUILD, PATCH, dress)
def draw_holder(p): return rig.render(p | dict(long=True, patch=True, cloth='half', spade=True, knitted=True, holder=True), BUILD, PATCH | {'pad': (R('8c6450', 'c4987c', 'f0d4a8', 'fff0d0'), .1, .1), 'scorch': (R('201418', '3c2428', '5c3c34'), 0, 0)}, dress)
def draw_skies(p): return rig.render(p | dict(long=True, patch=True, cloth='half', spade=True, knitted=True, holder=True, skies=True), BUILD, PATCH | {'pad': (R('8c6450', 'c4987c', 'f0d4a8', 'fff0d0'), .1, .1), 'scorch': (R('201418', '3c2428', '5c3c34'), 0, 0), 'blue': (R('1c50c0', '2468d8', '2c80ec', '50a0f8'), 0, 0), 'almost': (R('58425a', '765f76', '8a7888', 'a79fa0'), 0, 0)}, dress)
def draw_picnic(p): return rig.render(p | dict(long=True, patch=True, cloth='half', spade=True, knitted=True, holder=True, skies=True, picnic=True), BUILD, PATCH | {'linen': (R('b87890', 'e0b4bc', 'fce8e0', 'fffaf0'), 0, .1), 'pad': (R('8c6450', 'c4987c', 'f0d4a8', 'fff0d0'), .1, .1), 'scorch': (R('201418', '3c2428', '5c3c34'), 0, 0), 'blue': (R('1c50c0', '2468d8', '2c80ec', '50a0f8'), 0, 0), 'almost': (R('58425a', '765f76', '8a7888', 'a79fa0'), 0, 0)}, dress)
def draw_tent(p): return rig.render(p | dict(long=True, patch=True, cloth='half', spade=True, knitted=True, holder=True, skies=True, picnic=True, tent=True), BUILD, PATCH | {'canvas': (R('a89070', 'd8c8a0', 'fcf0d4', 'fffcf0'), 0, .1), 'linen': (R('b87890', 'e0b4bc', 'fce8e0', 'fffaf0'), 0, .1), 'pad': (R('8c6450', 'c4987c', 'f0d4a8', 'fff0d0'), .1, .1), 'scorch': (R('201418', '3c2428', '5c3c34'), 0, 0), 'blue': (R('1c50c0', '2468d8', '2c80ec', '50a0f8'), 0, 0), 'almost': (R('58425a', '765f76', '8a7888', 'a79fa0'), 0, 0)}, dress)
def draw_stamp(p): return rig.render(p | dict(long=True, patch=True, cloth='half', spade=True, knitted=True, holder=True, skies=True, picnic=True, tent=True, stamp=True), BUILD, PATCH | {'gum': (R('a89c8c', 'e4dcc8', 'fff8e8', 'ffffff'), 0, .1), 'sea': (R('1c5464', '34808c', '5cb0b0', '9cdcd0'), 0, 0), 'ink': (R('241c3c', '30284c', '40365c'), 0, 0), 'canvas': (R('a89070', 'd8c8a0', 'fcf0d4', 'fffcf0'), 0, .1), 'linen': (R('b87890', 'e0b4bc', 'fce8e0', 'fffaf0'), 0, .1), 'pad': (R('8c6450', 'c4987c', 'f0d4a8', 'fff0d0'), .1, .1), 'scorch': (R('201418', '3c2428', '5c3c34'), 0, 0), 'blue': (R('1c50c0', '2468d8', '2c80ec', '50a0f8'), 0, 0), 'almost': (R('58425a', '765f76', '8a7888', 'a79fa0'), 0, 0)}, dress)
SAIL, WORN = PATCH | {'sail': (R('6c6c84', 'a8a8a8', 'dcd4c0', 'fcf4e0'), 0, .06), 'salt': (R('c8d4e0', 'f0f8fc', 'ffffff'), .1, .2), 'gum': (R('a89c8c', 'e4dcc8', 'fff8e8', 'ffffff'), 0, .1), 'sea': (R('1c5464', '34808c', '5cb0b0', '9cdcd0'), 0, 0), 'ink': (R('241c3c', '30284c', '40365c'), 0, 0), 'canvas': (R('a89070', 'd8c8a0', 'fcf0d4', 'fffcf0'), 0, .1), 'linen': (R('b87890', 'e0b4bc', 'fce8e0', 'fffaf0'), 0, .1), 'pad': (R('8c6450', 'c4987c', 'f0d4a8', 'fff0d0'), .1, .1), 'scorch': (R('201418', '3c2428', '5c3c34'), 0, 0), 'blue': (R('1c50c0', '2468d8', '2c80ec', '50a0f8'), 0, 0), 'almost': (R('58425a', '765f76', '8a7888', 'a79fa0'), 0, 0)}, dict(long=True, patch=True, cloth='half', spade=True, knitted=True, holder=True, skies=True, picnic=True, tent=True, stamp=True, sail=True)
def draw_sail(p): return rig.render(p | WORN, BUILD, SAIL, dress)
# Evenfield: the fork instead of the shovel, and in the end the palm of a garden glove on his knee.
EVEN = SAIL | {'glove': (R('6c5030', 'a07c48', 'd4b074', 'f4dca4'), 0, .1), 'hem': (R('3c6448', '64946c', 'a0c898'), 0, .1), 'cord': (R('2c6860', '449c88', '84d0b0'), .1, .1), 'soil': (R('3c2828', '644434', '8c6448'), 0, .05), 'leaf': (R('2c6840', '58a458', 'a8dc80'), .1, .1)}
def draw_fork(p): return rig.render(p | WORN | dict(fork=True), BUILD, EVEN, dress)
def draw_glove(p): return rig.render(p | WORN | dict(fork=True, glove=True), BUILD, EVEN, dress)
# On The Smooth Road he has a walking stick.
def draw_cane(p): return rig.render(p | WORN | dict(cane=True, glove=True), BUILD, EVEN | {'cane': (R('34182c', '6c3430', 'a05c3c', 'd0905c'), .3, .1)}, dress)
# Sugarloaf: the popper from the street and the pin from the kitchen, and then the baker ties a bow into the red cloth.
SUGAR = EVEN | {'cane': (R('34182c', '6c3430', 'a05c3c', 'd0905c'), .3, .1), 'cone': (R('44307c', '7454b8', 'a484e0', 'dcc8fc'), .2, .1), 'mouth': (R('201440', '34205c', '54388c'), 0, 0), 'beech': (R('8c5c3c', 'c8986c', 'f0cc9c', 'fff0cc'), .2, .08), 'apron': (R('a88c6c', 'e4d0a4', 'fff4d4', 'ffffff'), 0, .1)}
def draw_popper(p, **kw): return rig.render(p | WORN | dict(popper=True, glove=True) | kw, BUILD, SUGAR, dress)
def draw_pin(p, **kw): return rig.render(p | WORN | dict(pin=True, glove=True) | kw, BUILD, SUGAR, dress)
def draw_bow(p): return rig.render(p | WORN | dict(cane=True, glove=True, apron=True), BUILD, SUGAR, dress)
# Between the two ships: a knife for butter, and a piece of the rope that held them together.
MOOR = SUGAR | {'ivory': (R('8c7c78', 'd0c0b0', 'f4e8d4', 'fffcf4'), .3, .1), 'pat': (R('c89028', 'f0c848', 'fce888', 'fffcd0'), .3, .12), 'tarred': (R('3c2824', '74503c', 'a87c4c', 'd8b078'), .1, .06)}
def draw_butter(p, **kw): return rig.render(p | WORN | dict(butter=True, glove=True, apron=True) | kw, BUILD, MOOR, dress)
def draw_rope(p, **kw): return rig.render(p | WORN | dict(butter=True, glove=True, apron=True, rope=True) | kw, BUILD, MOOR, dress)
CAST = MOOR | {'smock': (R('1c1420', '3c2430', '603c40', '8c5c54'), .2, .04), 'hide': (R('4c2818', '844c2c', 'b87c48', 'dca870'), .15, .06), 'strapp': (R('643c28', 'a87040', 'e0b070'), .2, 0), 'pan': (R('242840', '484e68', '8088a0', 'c0c8d4'), .6, .05), 'handle': (R('5c3820', '9c6834', 'd49c54'), .1, .04), 'ember': (R('f08028', 'ffb440', 'ffe488', 'fffbd8'), 'glow')}
def draw_dipper(p, **kw): return rig.render(p | WORN | dict(dipper=True, glove=True, apron=True, rope=True) | kw, BUILD, CAST, dress)
def draw_smock(p, **kw): return draw_dipper(p, smock=True, cloth='back', **kw)
def draw_scorch(p, **kw): return draw_dipper(p, scorch=True, **kw)
# At the table of everybody he wears what the coat check had left, and his red cloth is a napkin until he takes it back.
TABLE = CAST | {'coat': (R('241438', '3c2458', '5c3c80', '8460a8', 'b494d0'), .25, .05), 'satin': (R('4c3868', '8468a0', 'bca4d4', 'f0e4fc'), .6, .1), 'tie': (R('0c4450', '18747c', '34b0a8', '90ecd4'), .3, .1), 'towel': (R('a898b8', 'dcd0e4', 'fcf8ff', 'ffffff'), 0, .1), 'broth': (R('a84c28', 'e08c3c', 'f8c468', 'fff0b0'), .6, .1)}
def draw_napkin(p, **kw): return rig.render(p | dict(dinner=True, glove=True, stamp=True, cloth='napkin') | (dict(spoon=True) | kw), BUILD, TABLE, dress)
def draw_dinner(p, **kw): return rig.render(p | dict(dinner=True, glove=True, stamp=True, cloth='half') | (dict(spoon=True) | kw), BUILD, TABLE, dress)
def draw_towel(p, **kw): return draw_spoon(p, towel=True, **kw)          # after the dinner
def draw_spoon(p, **kw): return rig.render(p | WORN | dict(spoon=True, glove=True, apron=True, rope=True, scorch=True) | kw, BUILD, TABLE | {'coat': MOOR['coat']}, dress)
# On the mountain: the same coat with fleece, and mittens. With the knot his cloth goes to her, so it does not blow behind him.
PEAK = TABLE | {'coat': MOOR['coat'], 'fleece': (R('8c7480', 'bca49c', 'e4d4bc', 'fcf4dc', 'ffffff'), 0, .12), 'mitt': (R('0c3440', '185c64', '2c8c8c', '60bcb0', 'b4ecd8'), .1, .08)}
def draw_snow(p, **kw): return rig.render(p | WORN | dict(axe=True, glove=True, apron=True, rope=True, towel=True, snow=True) | kw, BUILD, PEAK, dress)
def draw_tied(p, **kw): return draw_snow(p, cloth='none', **kw)
# In Nestborough: without the winter things and with a crowbar, first with a hat. Then the look of the saga: the cloth is a large bow, and he wears shoes.
NEST = TABLE | {'coat': MOOR['coat'], 'teal_': (R('0c4450', '18747c', '34b0a8', '90ecd4'), .4, .06), 'felt_': (R('342c44', '5c546c', '8c849c', 'bcb4c4', 'e8e0e8'), .05, .06), 'shoe': (R('100c1c', '241c34', '40344c', '7c6c84', 'f4e8f0'), .8, .0), 'sock_': (R('a898b8', 'dcd0e4', 'fcf8ff', 'ffffff'), 0, .12), 'scarfin': (R('4c0c24', '7c1830', 'a42438'), 0, .02)}
def draw_nest(p, wear=None, **kw): return rig.render(p | WORN | dict(crowbar=True, glove=True, apron=True, rope=True, towel=True) | kw, BUILD, wear or NEST, dress)
def draw_hat(p, **kw): return draw_nest(p, hat=True, **kw)
def draw_bigbow(p, **kw): return draw_nest(p, cloth='bow', shoes=True, **kw)
# Behind the stove: the cloth is a hood against the soot. He still wears the shoes.
def draw_hood(p, **kw): return draw_nest(p, cloth='hood', shoes=True, **kw)
# While it stays Thursday they wear what they like best: an old vest over a shirt with its sleeves rolled up, all patches, and the cloth is a short neckerchief.
THURSDAY = NEST | {'coat': (R('142c34', '24505c', '3c7c80', '64a89c', 'a4d8c0'), .1, .08), 'sleeve': (R('8c7c84', 'c8b8b0', 'f0e4d0', 'fffaf0', 'ffffff'), 0, .1), 'moss': (R('4c6420', '789834', 'acc858', 'dcec9c'), 0, .1)}
def draw_thursday(p, **kw): return draw_nest(p, cloth='neck', shoes=True, vested=True, towel=False, wear=THURSDAY, **kw)
# At other people's tables: a kitchen apron over the vest, a napkin in the collar under the red scarf, a wooden spoon in the belt.
def draw_course(p, **kw): import tablewear; return draw_nest(p, cloth='half', shoes=True, vested=True, towel=False, cook=True, apron=False, rope=False, wear=THURSDAY | tablewear.COOK, **kw)
# For one night in the Cabinet: a dark coat over everything, and only the bow looks out of it.
CLOAK = NEST | {'coat': (R('0c0e20', '181c38', '2a3054', '444c78', '747ca4'), .12, .05), 'lining': (R('241438', '3c2458', '5c3c80'), .1, .05)}
def draw_cloak(p, **kw): return rig.render(p | dict(long=True, robe=False, smooth=True, glove=True, shoes=True, cloth='bow') | kw, BUILD, CLOAK, dress)
# In the white ship he sits in a bathrobe, his coat hangs on a hook. It is the same one that Riva has, only larger.
GUEST = EVEN | {'coat': (R('9c98b4', 'ccc8d4', 'f0ece4', 'fffcf4', 'ffffff'), 0, .12), 'lining': (R('b4a8b8', 'e4dcd8', 'fffaf0', 'ffffff'), 0, .2), 'grip': (R('5c5490', '8c80bc', 'c0b4e0', 'ece4fc'), .1, .1)}
def draw_robe(p): return rig.render(p | dict(long=True, cloth='half', robe=True), BUILD, GUEST, dress)
# Between two doors, at night: a nightshirt, woollen socks and his silk bonnet.
NIGHT = GUEST | {'coat': (R('7c88b8', 'acbcdc', 'd8e4f4', 'f8fcff', 'ffffff'), 0, .1), 'button': (R('18747c', '34b0a8', '90ecd4'), .2, .1), 'pants': (R('7c88b8', 'acbcdc', 'd8e4f4', 'f8fcff'), 0, .1), 'boot': (R('4c5488', '7c88b8', 'b4c0e0', 'e4ecfc'), 0, .1), 'silk': (R('0c4450', '146874', '1c8c98', '3cb4b4', '8ce4d8'), .3, .02), 'silkband': (R('0c4450', '18808c', '50c4bc', 'b4f4e4'), .5, .1)}
def draw_night(p): return rig.render(p | dict(long=True, cloth='half', robe=True, night=True), BUILD, NIGHT, dress)
# For Yesterday: seven or eight years old. The coat is new and has not met anybody yet, the red cloth reaches the ground.
CHILD = BUILD | dict(leg=6.6, thigh=3.5, shin=3.1, hip=2.7, foot=1.05, torso=10.6, waist=(4.3, 4.4), chest=(4.7, 5.0), sho=5.4, sho_y=8.8, arm=6.2, upper=2.9, fore=2.4, fist=2.8, stance=.8, lean=0, head_x=.8, head_y=8.4, size=.84)
SMALL = MATS | {'sock': (R('8c8c98', 'c4c8cc', 'f0f0e8', 'ffffff'), .1, .1), 'plaster': (R('b08868', 'e4c49c', 'fce8c8'), 0, .2), 'string': (R('b49c78', 'e4d4a8', 'fff4d4'), 0, .1), 'cork': (R('845434', 'b88454', 'e0b47c', 'f8d8a8'), .1, .1), 'paint': (R('14505c', '1c8084', '40b4a8', '98e4cc'), .3, .1), 'lath': (R('8c6440', 'c49c64', 'ecd090', 'fff0c4'), .15, .1), 'boot': (R('2c1820', '543028', '8c5438', 'c08c5c'), .3, .05)}


def draw_child(p): return rig.render(p | dict(child=True), CHILD, SMALL, dress)
def draw_daybreak(p): return rig.render(p | dict(long=True, glass=True), BUILD, DAYBREAK, dress)


# Where the pistol points while the dagger does the work, from the first picture of a move to its last.
AIMS = {'wind': (-10, 30), 'slash': (-60, -70), 'draw': (-10, 10), 'stab': (-120, -80), 'raise': (6, -16), 'final': (-60, -30), 'gather': (-10, 40), 'cast': (4, 0), 'kick': (-40, -40), 'hurt': (30, 0), 'down': (-60, -80)}


def stills():
    """Poses only the pictures of the story need."""
    return dict(sit=pose(pelvis=(-3, 13.5, 0), lean=-4, nod=-4, footR=(8, 0, 4.5), footL=(9, 0, -4), handR=(9, 19, 10), handL=(10, 19, -8), aim=0, sheathed=True, bare=True, wind=.3))


def greeting(out):
    """What he does for her: his fist forward or, after a quarrel, back past himself, a hand on the red cloth, and a rest on the ground."""
    calm = dict(sheathed=True, bare=True, handL=(5, 18, -9), footR=(-5, 0, 4.5), footL=(5, 0, -4), lean=0, pelvis=(0, 19.6, 0))
    stand = pose(handR=(-1, 18.5, 11), wind=.2) | calm
    fist = pose(handR=(27, 30, 9), twist=22, wind=.4, elbowR=(0, -1, .3)) | calm | dict(lean=5)
    past = pose(handR=(-25, 27, 12), twist=-20, wind=.4, nod=4, elbowR=(0, -1, .4)) | calm
    cloth = pose(handR=(6.5, 34, 7), wind=.6, nod=8, elbowR=(.2, -1, .8), eyes='shut') | calm | dict(brow=(9.5, 47, 5))
    out['fist'] = [mix(stand, fist, .5), fist]; out['past'] = [mix(stand, past, .5), past]
    out['cloth'] = [mix(stand, cloth, .6), cloth]
    seat = dict(sheathed=True, bare=True, pelvis=(-3, 5.4, 0), lean=-10, footR=(13, 0, 5), footL=(11, 0, -5), handR=(10, 15, 11), handL=(9, 15, -9), elbowR=(-.6, -.6, .8), elbowL=(-.6, -.6, -.8))
    out['sit'] = [pose(wind=i / 4, nod=-8, bob=.5 * np.sin(i / 2 * np.pi)) | seat for i in range(4)]


def frames():
    """The moves of the training with a pistol in the other hand, two for the pistol alone, and what he does for her."""
    F = champion.frames(); out = {}
    idle = pose(footR=(-7.5, 0, 4.5), footL=(7, 0, -4), handR=(-5, 18.5, 11), blade=(0, -32, 0), handL=(15, 28, -6), aim=10, elbowR=(-1, .1, .4))
    out['idle'] = [idle | dict(wind=i / 6, bob=.7 * np.sin(i / 3 * np.pi)) for i in range(6)]
    for name, fs in F.items():
        if name == 'idle': continue
        a, b = AIMS[name]; out[name] = [f | dict(aim=a + (b - a) * i / max(len(fs) - 1, 1)) for i, f in enumerate(fs)]
    for name, hand in (('raise', (12, 27, -8)), ('final', (-5, 25, -10))):                                             # one hand is enough for a dagger
        for i, f in enumerate(out[name]): f['handL'] = tuple(np.array(idle['handL']) + (np.array(hand) - idle['handL']) * min(1, (i + 1) / 2))
    low = pose(pelvis=(-2, 18, 0), lean=-2, twist=-24, handL=(17, 32, -4), aim=14, handR=(-9, 24, 10), blade=(0, -150, 0), footR=(-10, 0, 4.5), footL=(9, 0, -4), eyes='fierce', elbowL=(0, -1, -.4))
    out['aim'] = [mix(idle, low, t) | dict(wind=.1 + t * .8) for t in (.35, .65, .85, 1)]
    shot = low | dict(pelvis=(-3, 18, 0), handL=(20, 33, -3), aim=4, flare=.5, wind=.3)
    out['shoot'] = [shot, shot | dict(handL=(16, 37, -3), aim=30, lean=-7, wind=.5), mix(shot, idle, .5) | dict(wind=.7)]
    out['rest'] = [pose(lean=0, pelvis=(0, 19.8, 0), handR=(-2, 18.5, 11), handL=(9, 22, -8), aim=-58, sheathed=True, footR=(-4, 0, 4.5), footL=(4, 0, -4), wind=i / 6, bob=.5 * np.sin(i / 3 * np.pi)) for i in range(6)]
    greeting(out); out['back'] = rig.behind(out['idle'])
    return out


def draw_told(p):
    """As the Baron draws him while he tells his plan."""
    import pencil; return pencil.drawn(draw_bigbow, 1)(p)
