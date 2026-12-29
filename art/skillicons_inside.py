"""Icons of the three sets of The Inside: upholstery and warm lamps, costumes, wet umbrellas. Few large shapes on a calm ground."""
from skillicons_tracks import *

OWN = {}
B_ROOM = ramp('34202c 5c3440 8c5448 c08460 e8b888 fff0cc')
B_LINING = ramp('1c1430 34244c 584070 8c6c9c c0a0c4 f8e8f8')
B_RAIN = ramp('182438 2c4460 4c7090 80a4bc b4d0dc f0fcff')
TERRA = ramp('5c2c1c 98543c cc8860 ecb890 fce0c0')
UPH = ramp('183c3c 2c6860 50988c 88c4b0 ccecd8')
QUILT = ramp('5c3c14 a07020 dcac40 f8dc80 fffad0')
MAUVE = ramp('4c2854 804c78 b484a8 dcb4cc fcecf4')
VELV = ramp('24183c 443060 70508c a480b4 dcc0e4')
CREAM_ = ramp('8c7468 c4ac94 ecdcbc fcf4e0 ffffff')
DOG = ramp('4c2818 8c5430 c48c5c e8bc88 fce8c4')
HOLE = ramp('08060f 140e20 201830')


def icon(skill, stage=0):
    def reg(f): OWN[skill, stage] = f; return f
    return reg


def beater(c):
    """Cane that has been plaited into a flower, on a long handle."""
    c.put(line([(0, 6), (0, 34)], 4), WOOD_, 1.6)
    for s in (-1, 1): c.put(line([(0, 8), (s * 13, 0), (s * 12, -15), (0, -9), (-s * 3, -2)], 3), BRASS, 1.2)
    c.put(line([(0, 7), (-7, -9), (0, -22), (7, -9), (0, 7)], 3), BRASS, 1.2); c.put(rect(-3.4, 4, 3.4, 11, 1), ROPE, 1.4)


@icon('carpet_beater')
def f(c):
    c.bg(B_ROOM, 32, 14, 42, 1.1, seed=1401)
    with at(27, 22, 36, 1.06): beater(c)


@icon('carpet_beater', 1)
def f(c):
    c.bg(B_ROOM, 14, 20, 42, 1.1, rays=9, seed=1402); c.put(rect(24, -4, 52, 52, 1), VELV, 3); [c.flat(rect(x, -4, x + 3, 52, 0), 'f0c868') for x in (28,)]; [c.flat(poly((42, y), (46, y + 5), (42, y + 10), (38, y + 5)), 'f0c868') for y in (4, 20, 36)]
    [c.put(ell(x, y, r), SNOW, r * .4) for x, y, r in ((21, 17, 6), (13, 25, 7.4), (20, 34, 6), (7, 36, 4.4), (9, 13, 4), (4, 25, 3))]


@icon('carpet_beater', 2)
def f(c):
    c.bg(VELV, 34, 32, 40, 1.1, seed=1403); c.put(ell(31, 32, 15, 12), ramp('9478ac c4a8d8 e8d4f4 fcf4ff ffffff'), 1.6); [c.flat(line(p, 1.8), 'ffffff') for p in (((38, 14), (38, 21)), ((34.5, 17.5), (41.5, 17.5)))]
    with at(18, 17, -36, .84): beater(c)


@icon('carpet_bottle')
def f(c):
    c.bg(B_ROOM, 24, 26, 42, 1.2, seed=1404)
    with at(24, 26, 10):
        c.put(rect(-4, -25, 4, -14, 1), UPH, 1.6); c.put(rect(-7, -22, 7, -18, 1.6), UPH, 1.6); c.put(blob((-9, -14), (9, -14), (15, -6), (15, 14), (12, 21), (-12, 21), (-15, 14), (-15, -6)), TERRA, 4.4)
        [c.flat(line([(-13, y + 1.6 * (i % 2)) if i == 0 else (-13 + 26 * i / 8, y + 2.4 * (i % 2)) for i in range(9)], 1.8, False), 'fcecc8') for y in (-4, 4, 12)]; c.put(rect(-10, -17, 10, -12.6, 2), CREAM_, 1.4)
    [c.flat(line(p, 2.4), 'fff4d0') for p in (((6, 20), (3, 14), (7, 8)), ((42, 24), (45, 17), (41, 11)))]


@icon('carpet_coat')
def f(c):
    c.bg(B_ROOM, 24, 18, 42, 1.1, seed=1405)
    for s in (-1, 1): c.put(blob((24 + s * 9, 10), (24 + s * 17, 14), (24 + s * 22, 36), (24 + s * 14, 38), (24 + s * 11, 22)), UPH, 3)
    c.put(blob((13, 9), (35, 9), (38, 24), (40, 46), (8, 46), (10, 24)), UPH, 4); [c.flat(line([(24 + s * x, 10), (24 + s * (x - 16), 46)], .9), '2c6860') for s in (-1, 1) for x in (8, 18, 28)]; c.put(line([(24, 11), (24, 47)], 4.4), CREAM_, 1.4); c.put(blob((13, 11), (24, 15), (35, 11), (33, 5), (24, 7), (15, 5)), CREAM_, 2.4); [c.put(ell(31, y, 3.4), QUILT, 1.4) for y in (21, 30.6, 40)]


@icon('carpet_snuffer')
def f(c):
    c.bg(ramp('1c1430 342044 6c3c4c c4784c f8c878 fff4cc'), 17, 28, 36, 1.2, seed=1406); c.put(rect(10, 34, 24, 52, 2), CREAM_, 3); c.put(line([(17, 35), (17, 30)], 1.8), HOLE, .6); c.halo(blob((17, 32), (12, 27), (17, 16), (22, 27)), 'ffe090', 6, .7); c.put(blob((17, 32), (12, 27), (17, 16), (22, 27)), ramp('f08828 fcb848 ffe890 ffffff'), 2.4)
    with at(26, 13, 20): c.put(line([(4, -3), (28, 7)], 3.2), BRASS, 1.2); c.put(poly((-3, -9), (3, -9), (9, 8), (-9, 8)), BRASS, 3.4); c.put(ell(0, -10, 2.8), BRASS, 1.2); c.put(rect(-10, 6, 10, 9.4, 1.4), BRASS, 1.2)


@icon('carpet_story')
def f(c):
    c.bg(B_ROOM, 24, 16, 42, 1.2, seed=1407); c.put(blob((11, 44), (9, 24), (11, 9), (19, 4), (29, 4), (37, 9), (39, 24), (37, 44)), UPH, 4); [c.put(blob((24 + s * 11, 28), (24 + s * 19, 26), (24 + s * 20, 46), (24 + s * 11, 46)), UPH, 3) for s in (-1, 1)]; c.put(rect(13, 32, 35, 40, 3), UPH, 2.6); [c.flat(ell(x, 14, 1.2), 'f8dc80') for x in (17, 24, 31)]
    for x, y, w, h, d in ((14, 12, 11, 7, 1), (35, 21, 11, 7, -1)): c.put(poly((x + 3 * d, y + 4), (x + 9 * d, y + 5), (x + 9 * d, y + 13)), SNOW, .8); c.put(ell(x, y, w, h), SNOW, 1.6); [c.flat(ell(x + q, y, 1.6), '583c58') for q in (-5, 0, 5)]


@icon('costumes_patch')
def f(c):
    c.bg(B_LINING, 24, 24, 42, 1.1, seed=1408)
    with at(22, 27, -9): c.put(rect(-14, -13, 14, 14, 3), MAUVE, 3); c.flat(poly((0, -7), (6, 1), (0, 9), (-6, 1)), 'fcecf4'); [c.flat(line(p, 1.8), 'f8dc80') for i in range(3) for p in (((-8 + 8 * i, -17), (-8 + 8 * i, -9)), ((-18, -7 + 8 * i), (-10, -7 + 8 * i)), ((-8 + 8 * i, 10), (-8 + 8 * i, 18)))]
    c.put(line([(29, 22), (45, 4)], [1.6, 3.2]), STEEL, 1); c.flat(ell(43, 6.4, 1, 1), '241c34'); c.flat(line([(43, 6), (46, 16), (38, 28), (42, 40)], 1.6), 'f8dc80')


@icon('costumes_hanger')
def f(c):
    c.bg(B_LINING, 32, 20, 42, 1.1, rays=9, seed=1409); [c.flat(line(p, 2), 'e8d8f4') for p in (((4, 12), (14, 15)), ((2, 24), (12, 25)), ((6, 36), (15, 34)))]
    with at(27, 28, 24): c.put(line([(0, -6), (0, -11), (5, -15), (3, -21), (-3, -20)], 2.6), STEEL, 1); c.put(line([(-20, 8), (-10, -3), (0, -6), (10, -3), (20, 8)], [5, 6.4, 7.4, 6.4, 5]), WOOD_, 2.6); c.put(line([(-19, 9), (19, 9)], 3.2), WOOD_, 1.3)


@icon('costumes_disguise')
def f(c):
    c.bg(B_LINING, 24, 20, 42, 1.2, seed=1410); c.put(blob((8, 50), (10, 26), (15, 9), (24, 3), (33, 9), (38, 26), (40, 50)), WOOL, 4.4); c.put(blob((15, 24), (17, 13), (24, 8), (31, 13), (33, 24), (24, 33)), HOLE, 1.4); c.put(blob((17, 20), (19, 13), (24, 11), (29, 13), (31, 20), (28, 28), (24, 31), (20, 28)), SNOW, 2.6); [c.flat(ell(x, 20, 2, 2.8), '181028') for x in (21, 27.4)]; c.flat(line([(24, 34), (24, 49)], 1.6), '1c3c30'); c.put(ell(24, 35, 2.8), BRASS, 1.2)


@icon('costumes_hat')
def f(c):
    c.bg(B_LINING, 24, 40, 42, 1.1, rays=8, seed=1411)
    with at(23, 15, 158): c.put(rect(-13, -17, 13, 6, 2), VELV, 4); c.put(rect(-13.4, -2, 13.4, 3.4, 1), QUILT, 1.4); c.put(ell(0, 7, 21, 4.6), VELV, 2); c.put(ell(0, 8, 12.4, 2.6), HOLE, .6)
    with at(30, 34, 10): c.put(blob((-9, 9), (-7, -3), (-3, -7), (3, -7), (7, -3), (9, 9)), STEEL, 3); c.put(line([(-4, -7), (-3, -12), (3, -12), (4, -7)], 2.6), STEEL, 1); c.flat(rect(-4, 0, 4, 2, 0), '4c5878')
    [c.flat(line(p, 2), 'f8e8f8') for p in (((15, 31), (14, 40)), ((44, 28), (45, 36)))]


@icon('porch_ears')
def f(c):
    c.bg(B_RAIN, 20, 18, 42, 1.1, seed=1412); c.put(blob((2, 20), (14, 9), (28, 11), (36, 22), (34, 36), (20, 42), (4, 38), (-6, 32)), DOG, 5); c.put(ell(4, 29, 5, 4.4), HOLE, 1.4); c.flat(line([(6, 38), (14, 36), (22, 38)], 1.6), '6c3c28'); c.flat(ell(14, 24, 2.2, 3), '181028'); c.flat(ell(13.4, 23, .8), 'ffffff'); c.put(blob((26, 14), (36, 14), (43, 28), (40, 42), (31, 42), (26, 30)), ramp('3c2018 6c3c28 a06c48 cc9c70 f0d0a4'), 3.4); [c.flat(line([(30 + d, y), (32 + d, y + 2), (34 + d, y)], 1, False), '6c3c28') for y in (22, 28, 34) for d in (0, 4)]
    c.put(line([(50, -2), (41, 8)], 10), LIVERY, 3); [c.put(line([(39 + 1.6 * i, 7 + 1.4 * i), (31 + 2.6 * i, 14 + 2 * i)], 4), SKIN_, 1.4) for i in (0, 1.8, 3.4)]


@icon('porch_umbrella')
def f(c):
    c.bg(B_RAIN, 24, 14, 42, 1.1, seed=1413); c.put(line([(24, 20), (24, 41), (28, 44), (32, 40)], 2.6), WOOD_, 1.2); c.put(blob((3, 26), (8, 12), (24, 4), (40, 12), (45, 26), (38, 23), (31, 26), (24, 23), (17, 26), (10, 23)), UPH, 4); [c.flat(line([(24, 5), (x, 24)], 1.1), '183c3c') for x in (10, 17.4, 30.6, 38)]
    [c.put(blob((x, y - 4), (x + 2.4, y + 1), (x, y + 3), (x - 2.4, y + 1)), ramp('3c78ac 78b4dc c0e8fc ffffff'), 1) for x, y in ((6, 34), (13, 40), (36, 35), (43, 40), (17, 32))]


@icon('porch_gap')
def f(c):
    c.bg(ramp('4c6c98 80a4cc b8d4f0 e4f0fc ffffff'), 22, 24, 40, 1.3, rays=10, seed=1414); c.put(rect(30, -4, 52, 52, 1), UPH, 3); [c.put(rect(37, y0, 50, y1, 1), UPH, 1.2) for y0, y1 in ((4, 21), (27, 46))]; c.put(rect(-4, -4, 9, 52, 1), WOOD_, 2.4); c.put(ell(33.6, 24, 1.8), BRASS, 1); [c.flat(ell(x, y, 1.4), 'ffffff') for x, y in ((14, 10), (21, 17), (15, 27), (23, 35), (13, 41))]
    [c.put(line([(25.4, y), (34, y + .4)], 4.4), SKIN_, 1.6) for y in (15, 20, 25, 30)]


@icon('porch_tail')
def f(c):
    c.bg(B_RAIN, 30, 14, 42, 1.1, seed=1415); P = [(17, 41), (34, 41), (41, 34), (36, 27), (18, 26), (9, 20), (13, 13)]; c.put(line(P, [11, 11.4, 11.4, 11, 10.4, 9, 7]), DOG, 4); [c.flat(line(p, 3.4), k) for p, k in ((((26, 36.6), (26, 45)), 'f8dc80'), (((29, 22), (28.6, 30.8)), '50988c'))]; c.put(line([(13, 13), (22, 7), (33, 8)], [6, 4.4, 2.8]), DOG, 1.8)
    c.put(blob((3, 41), (7, 34), (15, 32), (21, 36), (20, 44), (10, 46)), DOG, 3); c.put(ell(4, 40, 2.8, 2.4), HOLE, .8); c.flat(ell(11.4, 37, 1.3, 1.8), '181028'); c.put(blob((16, 34), (22, 35), (23, 45), (17, 45)), ramp('3c2018 6c3c28 a06c48 cc9c70'), 1.6); [c.flat(line(p, 1.8), 'ffffff') for p in (((36, 2), (41, 4)), ((37, 13), (42, 12)))]


@icon('dressed')
def f(c):
    """What all four buttons show while the Tailor's Doll has dressed them up: a hood, and nobody in it."""
    c.bg(B_LINING, 24, 22, 42, 1.1, seed=1416); c.put(blob((6, 50), (9, 27), (14, 10), (24, 3), (34, 10), (39, 27), (42, 50)), MAUVE, 4.4); c.put(blob((14, 25), (16, 14), (24, 9), (32, 14), (34, 25), (24, 35)), HOLE, 1.6); [c.flat(poly((x, y - 4), (x + 3, y), (x, y + 4), (x - 3, y)), 'f8dc80') for x, y in ((15, 40), (24, 43), (33, 40))]; c.put(line([(15, 34), (24, 38), (33, 34)], 3), QUILT, 1.2)


PAINT = OWN                                                                     # what skills.py asks for
