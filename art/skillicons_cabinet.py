"""Icons of the cabinet: what hangs in a cloakroom, what stands behind glass, and what one needs for the last ladder."""
import numpy as np
from skillicons_bill import *

OWN = {}
B_COAT = ramp('143440 1c5460 3c8488 78b8b0 b4e4d4 f0fff4')
B_HALL = ramp('20204c 38407c 6070ac 98a8d4 ccdcf4 ffffff')
B_WARM = ramp('6c3418 b06c30 e4a450 fcd484 fff0c0 ffffff')
B_VEL = ramp('34184c 5c307c 8c58b0 bc90d4 e4c4f0 fff8ff')
BRASS = ramp('5c3410 9c6420 dca038 fcd870 fffcd8')
COATB = ramp('18243c 34486c 5c7ca4 9cbcd4 e4f4fc')
COATP = ramp('3c2454 6c4888 a07cb8 d4b4e0 f8ecfc')
COATG = ramp('1c3c34 3c6c58 6ca084 a8d0ac e4f8dc')
LINING = ramp('8c4c1c d08c3c f4c470 fff0bc')
GLASS_ = ramp('3c6c8c 74b0c4 b8e4ec f4ffff')
TOY = ramp('6c3c20 a86c38 d8a058 f4d090 fff4d0')
STEEL = ramp('242c44 4c5c7c 8c9cb8 ccd8e4 ffffff')
SOUPC = ramp('a05820 e09c40 fcd890 fff8d8')


def icon(skill, stage=0):
    def reg(f): OWN[skill, stage] = f; return f
    return reg


@icon('coatcheck_hook')
def f(c):
    c.bg(B_COAT, 24, 22, 42, 1.4, rays=11, seed=4001); c.put(rect(9, 4, 39, 13, 3), WOOD, 2.6); [c.flat(ell(x, 8.4, 1.6, 1.6), '3c2010') for x in (14, 34)]; c.put(line([(24, 9), (24, 25), (26, 35), (34, 38), (40, 32), (39, 26)], 6.4), BRASS, 2.6); c.put(line([(24, 17), (33, 18), (36, 13)], 4.6), BRASS, 2); c.put(ell(39, 25, 4.2, 4.2), BRASS, 1.6); c.put(ell(36.6, 13, 3.4, 3.4), BRASS, 1.4)


@icon('coatcheck_lining')
def f(c):
    c.bg(B_WARM, 24, 25, 42, 1.3, rays=12, seed=4002); c.put(blob((16, 7), (32, 7), (44, 18), (46, 45), (2, 45), (4, 18)), COATB, 4); c.put(blob((18, 9), (30, 9), (36, 26), (34, 46), (14, 46), (12, 26)), LINING, 3.4); [c.flat(line([(x, y), (x + 3, y + 3), (x + 6, y)], 1.3), 'c47c30') for x, y in ((17, 20), (25, 20), (17, 30), (25, 30), (21, 38))]; c.put(poly((13, 8), (20, 6), (17, 20), (9, 17)), COATB, 1.8); c.put(poly((35, 8), (28, 6), (31, 20), (39, 17)), COATB, 1.8)


@icon('coatcheck_number')
def f(c):
    c.bg(B_COAT, 24, 26, 42, 1.7, rays=13, seed=4003); c.put(line([(24, 11), (30, 4), (40, 5)], 1.8), STEEL, .8); c.put(ell(24, 27, 17.6, 17.6), BRASS, 3.6); c.flat(ell(24, 13.4, 2.6, 2.4), '4c2810'); c.flat(ell(24, 28, 12.6, 12.6), 'b87c28'); c.flat(ell(24, 28, 11.6, 11.6), 'ecb848')
    for q, col in ((2.6, '4c2810'),): c.flat(ell(23.6, 24.6, 5.6, 5.4), col); c.flat(ell(23.6, 24.6, 2.4, 2.2), 'ecb848'); c.flat(line([(28, 25), (27.4, 32), (22, 36.4)], 3.4), col)


@icon('coatcheck_avalanche')
def f(c):
    c.bg(B_COAT, 20, 40, 44, 1.6, rays=13, seed=4004); c.put(blob((2, 46), (6, 34), (20, 29), (36, 32), (47, 40), (48, 50), (0, 50)), COATG, 3)
    for x, y, a, pal in ((33, 26, 34, COATP), (15, 24, -22, COATB), (25, 11, 12, LINING)):
        t = np.radians(a); q = lambda u, v: (x + u * np.cos(t) - v * np.sin(t), y + u * np.sin(t) + v * np.cos(t)); c.put(poly(q(-5, -9), q(5, -9), q(8, 9), q(-8, 9)), pal, 2.6); c.put(line([q(-5, -7), q(-12, 1), q(-13, 6)], 4.4), pal, 1.6); c.put(line([q(5, -7), q(12, 1), q(13, 6)], 4.4), pal, 1.6)


@icon('favourites_spot')
def f(c):
    c.bg(B_HALL, 24, 40, 42, 1.0, seed=4005); c.flat(poly((17, 18), (31, 18), (45, 46), (3, 46)), 'fff4b4'); c.flat(poly((20, 18), (28, 18), (36, 46), (12, 46)), 'ffffff'); c.put(line([(24, -2), (24, 7)], 3), STEEL, 1); c.put(poly((17, 6), (31, 6), (37, 19), (11, 19)), BRASS, 3); c.put(ell(24, 19.6, 12, 3), LINING, 1); [c.flat(line([a, b], 2), 'fff4b4') for a, b in (((7, 22), (2, 27)), ((41, 22), (46, 27)))]


@icon('favourites_bear')
def f(c):
    c.bg(B_VEL, 24, 24, 42, 1.4, rays=11, seed=4006); c.put(ell(37, 10, 7, 7), TOY, 2.4); c.flat(ell(37, 10.6, 3.4, 3.4), 'fce0b0'); c.put(ell(24, 25, 18, 16.6), TOY, 5); c.put(ell(24, 32, 8.4, 6.6), LINING, 2); c.flat(ell(24, 28.8, 3.2, 2.4), '3c2018'); c.flat(line([(24, 31), (24, 34), (20.6, 36)], 1.4), '3c2018'); c.flat(line([(24, 34), (27.4, 36)], 1.4), '3c2018'); [c.flat(ell(x, 21.4, 2.6, 3), '2c1810') for x in (16, 32)]; [c.flat(ell(x - .8, 20.4, .9, .9), 'ffffff') for x in (16, 32)]; [c.flat(line([(8 + 3 * i, 13 - 1.6 * i), (12 + 3 * i, 15.6 - 1.6 * i)], 1.5), 'fff8e0') for i in range(3)]


@icon('favourites_ribbon')
def f(c):
    c.bg(B_HALL, 24, 22, 42, 1.5, rays=12, seed=4007); [c.put(p, COATP, 3) for p in (poly((21, 22), (27, 24), (19, 45), (13, 40), (8, 44)), poly((21, 24), (27, 22), (41, 43), (34, 41), (30, 46)))]; c.put(blob((23, 20), (13, 6), (3, 9), (3, 27), (12, 30)), COATP, 3.6); c.put(blob((25, 20), (35, 6), (45, 9), (45, 27), (36, 30)), COATP, 3.6); c.flat(blob((20, 20), (12, 13), (7, 17), (9, 24)), '5c3478'); c.flat(blob((28, 20), (36, 13), (41, 17), (39, 24)), '5c3478'); c.put(rect(18.6, 13, 29.4, 27, 4), COATP, 2.6)


@icon('favourites_train')
def f(c):
    c.bg(B_WARM, 34, 18, 42, 1.5, rays=11, seed=4008); c.flat(line([(-2, 41), (50, 37)], 2.4), '6c3c18')
    for x, y, pal in ((1, 28, COATG), (14, 27, COATP)): c.put(rect(x, y - 5, x + 11, y + 7, 1.6), pal, 2); [c.put(ell(q, y + 9, 2.9, 2.9), BRASS, 1) for q in (x + 2.6, x + 8.6)]; c.flat(line([(x + 11, y + 4), (x + 14, y + 3.6)], 2), '3c2018')
    c.put(rect(27, 14, 36, 33, 1.6), COATB, 2); c.flat(rect(29.4, 17, 34, 23, 1), 'fff0a8'); c.put(rect(35, 21, 46, 33, 4), COATB, 2.6); c.put(rect(39, 12, 44, 22, 1), BRASS, 1.4); [c.put(ell(q, 35, r, r), BRASS, 1.2) for q, r in ((31, 4.2), (41, 3.8))]; c.put(ell(39, 7, 4.4, 3.4), ramp('b0b8d0 e4e8f0 ffffff'), 1); c.put(ell(31, 4, 3, 2.4), ramp('b0b8d0 e4e8f0 ffffff'), 1)


@icon('topshelf_cutter')
def f(c):
    c.bg(B_HALL, 20, 20, 42, 1.0, seed=4009); c.put(rect(1, 3, 37, 45, 1), GLASS_, 2.6); c.flat(ell(18, 23, 12, 12), '20386c'); c.put(ell(18, 23, 11, 11) & ~ell(18, 23, 9.4, 9.4), GLASS_, .8); [c.flat(line([(x, 9), (x - 5, 16)], 1.8), 'ffffff') for x in (9, 14)]; c.flat(line([(32, 34), (27, 42)], 1.8), 'ffffff'); c.put(line([(29, 29), (43, 44)], 6), WOOD, 2.2); c.put(line([(25.6, 25.6), (31, 31)], 4.4), STEEL, 1.4); c.put(ell(25.6, 26, 3, 3), BRASS, 1)


@icon('topshelf_ladder')
def f(c):
    c.bg(B_WARM, 30, 8, 42, 1.6, rays=12, seed=4010); [c.put(line([(10.5 + 17 * t, 41 - 36 * t), (27 + 13 * t, 43 - 38 * t)], 3.4), WOOD, 1.2) for t in (.06, .26, .46, .66, .86)]; c.put(line([(9, 45), (28, 2)], 4.6), WOOD, 1.8); c.put(line([(27, 47), (41, 3)], 4.6), WOOD, 1.8); [c.put(ell(x, y, 3.4, 3.4), BRASS, 1.2) for x, y in ((9, 45), (27, 46))]


@icon('topshelf_flask')
def f(c):
    c.bg(B_VEL, 18, 20, 42, 1.4, rays=11, seed=4011); c.put(rect(6, 14, 24, 45, 4), COATB, 3.4); c.put(rect(8, 5, 22, 15, 2), STEEL, 2.4); c.flat(rect(6, 27, 24, 34, 0), 'f0c050'); [c.flat(line([(x, 3), (x + 2, 0), (x, -3)], 1.6), 'ffffff') for x in (12, 18)]
    for x0, a in ((31, -.12), (41, .10)): q = lambda t, x0=x0, a=a: (x0 + a * t, 12 + t); c.put(line([q(8), q(33)], 2.8), STEEL, 1); c.put(ell(*q(2), 5, 7), STEEL, 2); c.flat(ell(q(2)[0] + 1.2, q(2)[1] + 1, 2.2, 2.6), '6c7c9c'); c.flat(ell(q(2)[0] - 1.8, q(2)[1] - 2.6, 1, 1.4), 'ffffff')


@icon('topshelf_collapse')
def f(c):
    c.bg(B_WARM, 14, 36, 44, 1.6, rays=13, seed=4012); q = lambda u, v: (24 + u * .93 - v * .37, 25 + u * .37 + v * .93)
    c.put(poly(q(-23, 3), q(23, 3), q(23, 8), q(-23, 8)), WOOD, 2)
    for u, w, h, pal in ((-19, 7, 19, COATG), (-11, 5, 15, COATP), (-5, 7, 21, COATB)): c.put(poly(q(u, 3 - h), q(u + w, 3 - h), q(u + w, 3), q(u, 3)), pal, 2)
    c.put(ell(*q(10, -4), 6.4, 6.4), BRASS, 2.2); c.put(rect(36, 6, 45, 15, 1.4), TOY, 2); [c.flat(line([(x, y), (x + 4, y + 6)], 2), 'ffffff') for x, y in ((3, 33), (11, 38), (20, 41))]
