"""Icons of the auction: what a receipt can still be good for, and what nobody can pay for."""
import numpy as np
from skillicons_bill import *

OWN = {}
B_PAP = ramp('8c6430 c08c4c e4bc74 f8dca4 fff4d4 ffffff')
B_NIGHT = ramp('1c2050 343c80 5c68b0 98a4d8 ccd8f4 ffffff')
B_COUNT = ramp('143440 1c5460 3c8488 78b8b0 b4e4d4 f0fff4')
B_VEL = ramp('34184c 5c307c 8c58b0 bc90d4 e4c4f0 fff8ff')
PAPER_ = ramp('a08c74 dcc8a0 f8ecd0 ffffff')
WOODB = ramp('3c2018 6c4028 a06c40 d0a070 f4d8b0')
GOLDT = ramp('8c5c14 d09c28 f8d050 fff0a0 ffffff')
CLOTHB = ramp('1c4c58 2c7c84 5cb8b0 b4ecd8 f4fff8')
MILK = ramp('acb4d0 e4e8f4 ffffff')
CUP = ramp('24406c 3c6ca4 74a8d4 bce0f4 ffffff')
STICK = ramp('6c3c10 b86c20 f0a03c fcd078 fff4c8')
STEEL = ramp('242c44 4c5c7c 8c9cb8 ccd8e4 ffffff')
SHADOW = ramp('24284c 3c4474 6470a0 a4b0d4')


def icon(skill, stage=0):
    def reg(f): OWN[skill, stage] = f; return f
    return reg


@icon('longreceipt_wrap')
def f(c):
    c.bg(B_PAP, 24, 24, 42, 1.5, rays=12, seed=4101); c.put(blob((15, 8), (33, 8), (36, 24), (34, 46), (14, 46), (12, 24)), SHADOW, 4); [c.flat(ell(x, 13, 2.4, 2.8), 'ffffff') for x in (20, 28)]; [c.flat(ell(x, 13.4, 1.1, 1.4), '14142c') for x in (20, 28)]
    for y in (21, 30, 39): c.put(poly((8, y), (40, y - 5), (41, y + 2), (9, y + 7)), PAPER_, 1.6); [c.flat(line([(14 + 8 * i, y + 2.6 - 1.2 * i), (18 + 8 * i, y + 2 - 1.2 * i)], 1.2), '8488a8') for i in range(3)]
    c.put(poly((38, 36), (47, 40), (44, 47), (37, 42)), PAPER_, 1.4)


@icon('longreceipt_sticker')
def f(c):
    c.bg(B_NIGHT, 24, 24, 42, 1.8, rays=14, seed=4102); a = np.linspace(0, 6.283, 33)[:-1]; c.put(poly(*[(24 + (20 if i % 2 else 17) * np.cos(t), 24 + (20 if i % 2 else 17) * np.sin(t)) for i, t in enumerate(a)]), STICK, 3); c.flat(ell(24, 24, 13.6, 13.6), 'fff4c8')
    c.flat(line([(17, 33), (31, 15)], 3), '6c3c10'); c.flat(line([(16, 14), (16, 22)], 3), '6c3c10'); c.flat(line([(13, 16.6), (16, 13.6)], 2.4), '6c3c10'); c.flat(line([(28, 27.4), (31, 26), (33.4, 28), (32, 31), (28, 35), (34.4, 35)], 2.6), '6c3c10'); c.put(poly((36, 32), (43, 28), (37, 41)), ramp('b06820 e09c48 fcd890'), 1)


@icon('longreceipt_milk')
def f(c):
    c.bg(B_NIGHT, 36, 10, 42, 1.3, seed=4103); c.put(ell(38, 9, 6.4, 6.4), GOLDT, 2); c.flat(ell(35, 7.6, 5, 5), '5c68b0'); c.put(ell(38, 28, 7.4, 8), CUP, 2.4); c.flat(ell(38, 28, 3.4, 4), '343c80'); c.put(blob((6, 19), (36, 19), (34, 38), (28, 45), (14, 45), (8, 38)), CUP, 5); c.put(ell(21, 19.6, 15, 4.6), MILK, 1.4); [c.flat(line([(x, 12), (x + 3, 8), (x, 4)], 1.8), 'ffffff') for x in (13, 21)]; c.flat(ell(16, 32, 2.6, 2.6), 'fcf0a0')


@icon('longreceipt_unrolled')
def f(c):
    c.bg(B_PAP, 14, 14, 42, 1.6, rays=12, seed=4104); c.put(poly((6, 15), (31, 5), (47, 40), (36, 48), (20, 48)), PAPER_, 2.4); [c.flat(line([(15 + 3.4 * i, 24 + 6 * i), (25 + 3.4 * i, 20 + 6 * i)], 1.6), '8488a8') for i in range(4)]; [c.flat(line([(30 + 3 * i, 18 + 6 * i), (33 + 3 * i, 16.8 + 6 * i)], 2), 'd09448') for i in range(4)]; c.put(line([(6, 14), (31, 4)], 11), PAPER_, 4); c.put(ell(6.4, 14, 5, 6.4), PAPER_, 1.6); c.flat(ell(6.4, 14, 2.4, 3.2), '8c6c4c'); c.flat(ell(6.4, 14, 1, 1.4), 'fff4d4')


@icon('counting_beads')
def f(c):
    c.bg(B_COUNT, 30, 18, 42, 1.4, rays=11, seed=4105); c.put(line([(-2, 32), (18, 27), (34, 15), (50, 12)], 2.2), STEEL, .8)
    for x, y, r, p in ((9, 30, 8.6, WOODB), (23, 23.6, 8.6, STICK), (37, 14, 8, WOODB)): c.put(ell(x, y, r, r), p, 3); c.flat(ell(x - 2.6, y - 3, 1.8, 1.4), 'fff8e0')
    c.put(ell(34, 38, 7.4, 7.4), STICK, 2.6); c.flat(ell(34, 38, 1.8, 1.8), '4c2810'); [c.flat(line([a, b], 1.8), 'ffffff') for a, b in (((24, 41), (20, 43)), ((26, 34), (22, 33)))]


@icon('counting_thread')
def f(c):
    c.bg(B_VEL, 26, 22, 42, 1.4, rays=12, seed=4106); c.put(rect(-2, 31, 50, 50, 0), CLOTHB, 3); [c.put(line([(x, 37), (x + 6, 37)], 3.2), GOLDT, 1) for x in (2, 12, 22)]; c.put(line([(28, 37), (37, 33), (43, 20), (34, 10), (22, 12), (15, 8)], 2.4), GOLDT, .8); c.put(line([(10, 4), (33, 31)], 4), STEEL, 1.6); c.flat(line([(12, 6.6), (15, 10)], 1.6), '5c307c')


@icon('counting_button')
def f(c):
    c.bg(B_COUNT, 24, 24, 42, 1.8, rays=13, seed=4107); c.put(ell(24, 25, 18.6, 17.6), WOODB, 5); c.put(ell(24, 25, 13, 12.2), ramp('6c4028 9c6840 c8986c e8c498'), 2); [c.flat(ell(24 + dx, 25 + dy, 2.9, 2.9), '3c2018') for dx, dy in ((-5.6, -3.4), (3.6, -6), (-3.6, 6), (5.6, 3.4))]; c.put(line([(18.4, 21.6), (29.6, 28.4)], 3), GOLDT, 1); c.put(line([(27.6, 19), (20.4, 31)], 3), GOLDT, 1); c.put(line([(29.6, 28.4), (38, 38), (46, 40)], 2), GOLDT, .8)


@icon('counting_plate')
def f(c):
    c.bg(B_PAP, 24, 18, 42, 1.4, rays=12, seed=4108)
    for i in range(6): y = 41 - 5 * i; dx = (0, 1.4, -1, .8, -1.4, .4)[i]; c.put(ell(24 + dx, y, 20 - .4 * i, 5.4), PAPER_, 1.6); c.flat(line([(6 + dx, y + 1.6), (24 + dx, y + 4.4), (42 + dx, y + 1.6)], 1.2), ('4c8ca8', 'c88c40')[i % 2])
    c.put(ell(24.4, 14.6, 18, 5.6), PAPER_, 1.4); c.flat(ell(24.4, 14.8, 11.4, 3), 'e8dcc0'); c.flat(ell(24.4, 14.4, 10, 2.2), 'fffcf0')


@icon('counting_gavel')
def f(c):
    c.bg(B_VEL, 16, 38, 44, 1.8, rays=14, seed=4109); c.put(ell(16, 43, 15, 4.6), WOODB, 2); c.put(line([(24, 21), (45, 7)], 5), WOODB, 1.8); q = lambda u, v: (18 + u * .55 + v * .83, 25 + u * .83 - v * .55); c.put(poly(q(-15, -8), q(15, -8), q(15, 8), q(-15, 8)), WOODB, 4)
    for u in (-12, 9): c.put(poly(q(u, -9), q(u + 3.6, -9), q(u + 3.6, 9), q(u, 9)), GOLDT, 1.2)
    [c.flat(line([a, b], 2.2), 'ffffff') for a, b in (((4, 36), (-1, 32)), ((36, 38), (42, 35)), ((34, 43), (41, 44)))]
