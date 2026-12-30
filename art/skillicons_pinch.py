"""Icons from the harbour and the salt works: a teacup, two boots, and a tower that somebody turns upside down."""
import numpy as np
from skillicons_ladle import *

OWN = {}
SALT = ramp('4c5c84 8c9cc4 c4d0e8 ecf2fc ffffff ffffff')
B_SALT = ramp('2c3c64 4c6094 7c94c4 b4c8e8 ecf6ff ffffff')
FISH = ramp('2c3c54 54708c 88a4b4 c0d4d4 f0f4e4 ffffff')


def icon(skill, stage=0):
    def reg(f): OWN[skill, stage] = f; return f
    return reg


def drops_(c, P, r=2.2): [c.put(ell(x, y, r, r * 1.4), SEA_, 1) for x, y in P]
def cube(c, x, y, r): c.put(poly((x, y - 1.2 * r), (x + 1.1 * r, y - .6 * r), (x + 1.1 * r, y + .6 * r), (x, y + 1.2 * r), (x - 1.1 * r, y + .6 * r), (x - 1.1 * r, y - .6 * r)), SALT, r * .6); c.flat(line([(x - .9 * r, y - .5 * r), (x, y), (x + .9 * r, y - .5 * r)], .9), '8c9cc4')


@icon('lowwater_teacup')
def f(c):
    c.bg(B_ROSE, 24, 24, 42, 1.4, seed=6001); [c.put(line([(37, 19), (45, 21), (44, 31), (34, 33)], 4), PAPER, 1.4)]; c.put(poly((4, 14), (39, 14), (35, 34), (28, 41), (15, 41), (8, 34)), PAPER, 5); c.put(ell(21.5, 14, 17.5, 5.4), PAPER, 1.4); c.put(ell(21.5, 14.6, 14, 3.6), SEA_, 1); c.put(line([(9, 26), (15, 23), (21, 27), (27, 23), (35, 26)], 2.6), TEALR, 1); drops_(c, ((7, 6), (24, 4), (38, 7))); c.put(ell(21.5, 45, 14, 2), PAPER, 1)


@icon('lowwater_boots')
def f(c):
    c.bg(B_TEAL, 24, 24, 42, 1.4, seed=6002)
    for x, y in ((25, 5), (4, 10)): c.put(poly((x, y), (x + 13, y), (x + 13, y + 20), (x + 20, y + 25), (x + 20, y + 33), (x, y + 33)), GOLD, 3); c.put(ell(x + 6.5, y + 1, 7, 3), SEA_, 1.2); c.put(poly((x - 1, y + 30), (x + 21, y + 30), (x + 21, y + 35), (x - 1, y + 35)), PLANK, 1)
    drops_(c, ((42, 8), (20, 6), (2, 6)))


@icon('lowwater_fish')
def f(c):
    c.bg(B_MORN, 24, 24, 42, 1.4, rays=9, seed=6003); c.put(line([(1, 5), (24, 9), (47, 4)], 2.4), CORD, 1); c.put(line([(24, 8), (24, 15)], 2), CORD, 1); c.put(poly((24, 12), (33, 21), (33, 31), (27, 38), (34, 47), (14, 47), (21, 38), (15, 31), (15, 21)), FISH, 4); [c.flat(line([(17.6, y), (30.4, y)], 1.4), '4c6480') for y in (25, 29, 33)]; c.flat(line([(24, 21), (24, 38)], 1.4), '4c6480'); c.flat(line([(19, 16.8), (22, 19.8)], 1.4), '2c3448'); c.flat(line([(22, 16.8), (19, 19.8)], 1.4), '2c3448')


@icon('lowwater_ladder')
def f(c):
    c.bg(B_MEAD, 24, 24, 42, 1.4, rays=11, seed=6004); c.put(line([(24, 4), (24, 24)], 2.6), PLANK, 1); c.put(poly((26, 5), (39, 17), (26, 18)), PAPER, 2); c.put(poly((4, 22), (44, 22), (37, 37), (11, 37)), TEALR, 4); c.put(poly((3, 20), (45, 20), (44, 24.6), (4, 24.6)), PAPER, 1); drops_(c, ((15, 41), (24, 43), (33, 41)), 1.8); c.put(poly((0, 44), (8, 42), (16, 45), (24, 42), (32, 45), (40, 42), (48, 44), (48, 49), (0, 49)), SEA_, 2); [c.put(line(p, 1.8), GOLD, 1) for x in (17, 31) for p in ([(x, 34), (x, 28), (x - 3, 31)], [(x, 28), (x + 3, 31)])]


@icon('lowwater_line')
def f(c):
    c.bg(B_BRAS, 24, 24, 42, 1.4, seed=6005); c.put(poly((16, 7), (33, 7), (31, 45), (18, 45)), PLANK, 4); c.put(poly((12, 3), (37, 3), (35, 11), (14, 11)), PLANK, 2); [c.put(line([(14, y + 2), (24, y + 4.4), (35, y)], 5), CORD, 1.6) for y in (18, 24, 30)]; c.put(line([(33, 32), (49, 39)], 5), CORD, 1.6)


@icon('saltworks_grains')
def f(c):
    c.bg(B_SALT, 24, 24, 42, 1.4, rays=9, seed=6006); c.put(line([(50, 46), (37, 35)], 13), VIOL, 3); c.put(ell(31, 31, 8.4, 7.4), SKN, 3); [c.put(line([(29, 28), (x, y)], 4.4), SKN, 1.6) for x, y in ((20, 20), (25, 16.6), (31, 16))]; c.put(line([(29, 34), (20, 34)], 4.4), SKN, 1.4); [cube(c, x, y, r) for x, y, r in ((8, 9, 4), (17, 6, 3), (5, 20, 3.4), (13, 16, 3), (9, 29, 2.6), (25, 7, 2.4))]


@icon('saltworks_sneeze')
def f(c):
    c.bg(B_ROSE, 34, 22, 42, 1.4, seed=6007); [c.put(ell(x, y, r, r), SALT, r * .5) for x, y, r in ((22, 34, 6), (15, 30, 7), (13, 38, 7), (7, 33, 7))]; c.put(ell(37, 18, 14, 15), SKN, 5); c.put(ell(24, 22, 6, 5), SKN, 2); c.flat(line([(28, 14), (33, 16.6), (28, 18.6)], 2), '3c2430'); c.flat(line([(43, 14), (38, 16.6), (43, 18.6)], 2), '3c2430'); c.put(ell(30, 28.6, 3.4, 3), JAM, 1); [cube(c, x, y, 2.2) for x, y in ((4, 22), (12, 20), (3, 43))]


@icon('saltworks_crust')
def f(c):
    c.bg(B_NITE, 24, 24, 42, 1.4, rays=10, seed=6008); c.put(poly((24, 3), (42, 9), (41, 27), (34, 38), (24, 46), (14, 38), (7, 27), (6, 9)), SALT, 5); [c.flat(line(p, 1.6), '7488b4') for p in ([(9, 17), (18, 20), (26, 15), (40, 19)], [(18, 20), (21, 31), (13, 36)], [(21, 31), (31, 29), (38, 32)], [(26, 15), (25, 5)])]; [cube(c, x, y, 3) for x, y in ((14, 12), (32, 24), (25, 38))]


@icon('saltworks_shaker')
def f(c):
    c.bg(B_TEAL, 24, 16, 42, 1.4, rays=11, seed=6009); c.put(poly((13, 1), (35, 1), (32, 25), (16, 25)), PAPER, 4); [c.flat(line([(14 + .4 * i, 6 + 6 * i), (34 - .4 * i, 6 + 6 * i)], 1.4), 'b4bcd4') for i in range(3)]; c.put(line([(34, 5), (42, 7), (41, 18), (33, 20)], 3.4), STEEL, 1); c.put(ell(24, 26, 10, 7), STEEL, 3); [cube(c, x, y, r) for x, y, r in ((24, 36, 2.6), (17, 38, 2.4), (31, 38, 2.4), (21, 43, 2.6), (28, 44, 2.6), (13, 45, 2.2), (35, 45, 2.2))]


@icon('saltworks_wash')
def f(c):
    c.bg(B_PLUM2, 24, 30, 42, 1.4, rays=9, seed=6010); c.put(poly((3, 45), (6, 30), (2, 18), (12, 26), (15, 9), (22, 24), (28, 4), (31, 24), (42, 12), (38, 28), (47, 24), (43, 45)), SEA_, 4); c.put(poly((12, 45), (14, 34), (20, 37), (25, 27), (29, 37), (35, 33), (37, 45)), PAPER, 2); drops_(c, ((9, 8), (37, 5), (21, 5), (45, 17)))


PAINT = OWN
