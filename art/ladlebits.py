"""What the second course needs on the way and on the screen: five stars, the little Hopper with a bowl that is larger than he is, a chair that is third in line, and whoever stands at the galley with a bowl."""
import numpy as np
from coursebits import *
from coursebits import B_, CR, E_, K, L_, P_


def star_(x, y, r, c, i=.46): return ('polygon', tuple(v for j in range(10) for v in (x + (r if j % 2 == 0 else r * i) * np.sin(j * .6283), y - (r if j % 2 == 0 else r * i) * np.cos(j * .6283))), c)


def star(p):
    """One of the five stars, 24x24. A star that is there is a star, one that is missing is only a small round hole. k: 0 missing, 1 there, 2 all five are there, 3 it falls off."""
    k = p['k']; o = [E_(12, 12.6, 5.4, 5.4, K), E_(12, 12.6, 3.6, 3.6, '5c6880')] if k == 0 else [star_(12, 12.6, 12, K, .56), star_(12, 12.6, 9.4, 'fcc848' if k < 3 else 'a8a4b8', .52), star_(11, 11, 4.4, 'fff8d0' if k < 3 else 'd8d4e0', .5)]
    if k == 2: o += [L_(x0, y0, x1, y1, 1., 'ffffff') for x0, y0, x1, y1 in ((2, 3, 5, 6), (22, 3, 19, 6), (12, 24, 12, 21.4))]
    if k == 3: o += [L_(8, 6, 13, 12, 1.1, K), L_(13, 12, 10, 19, 1.1, K)]
    return art(24, 24, o), None, None


def bigbowl(p):
    """The little Hopper is third in line, and his bowl is larger than he is, 190x150."""
    W, H = 190, 150; a = hopper_at(W, H, 134, 140, p['i']); b = art(W, H, [P_(K, 4, 84, 102, 84, 90, 126, 72, 143, 34, 143, 16, 126), P_('6c98c8', 7, 86, 99, 86, 87.6, 124, 71, 140, 35, 140, 18.4, 124), P_('a4c8ec', 7, 86, 24, 86, 34, 124, 44, 140, 35, 140, 18.4, 124), E_(53, 84, 50, 12, K), E_(53, 84, 47, 9.6, CR), E_(53, 85, 42, 7, 'c8b8a4')]); m = b[..., 3] > 0; a[m] = b[m]; return a, None, None


def chair(p):
    """A chair in the line, with a note on it that says I'M THIRD, 60x84."""
    o = [L_(10, 6, 10, 82, 3.4, K), L_(50, 6, 50, 82, 3.4, K), B_(8, 4, 52, 36, K), B_(6, 46, 54, 56, K), L_(10, 6, 10, 80, 1.8, 'a87850'), L_(50, 6, 50, 80, 1.8, 'a87850'), B_(10, 6, 50, 34, 'c89460'), B_(10, 6, 50, 10, 'ecc490'), B_(8, 48, 52, 54, 'c89460'), B_(8, 48, 52, 50, 'ecc490'), B_(15, 12, 45, 32, K), B_(16.4, 13.4, 43.6, 30.6, 'fff8e8')]
    three = [((26, 16), (33, 16)), ((33, 16), (29.6, 21)), ((29.6, 21), (33.4, 24)), ((33.4, 24), (30, 28)), ((30, 28), (25.6, 27))]; return art(60, 84, o + [L_(*a, *b, 1.2, '3c4c80') for a, b in three]), None, None


def found(k='page'):
    """The page from a notebook: one word, crossed out, and then the same word again."""
    w = lambda y: [L_(18 + 5 * i, y + (2 if i % 2 else -2), 23 + 5 * i, y + (-2 if i % 2 else 2), 1., '3c4c80') for i in range(6)]
    return art(64, 64, [P_(K, 10, 4, 52, 2, 56, 58, 48, 62, 38, 59, 28, 62, 12, 60), P_('fff8e8', 12.4, 6.2, 50, 4.4, 53.4, 56.6, 48, 59.4, 38, 56.4, 28, 59.4, 14, 57.6), *[E_(14 + .1 * i, 12 + 11 * i, 1.8, 1.8, K) for i in range(5)], *w(22), L_(15, 23, 51, 20.6, 1.4, 'e07c98'), *w(40)])


ALL = [('fivestars', star, dict(idle=[dict(k=0)], full=[dict(k=1)], five=[dict(k=2)], falls=[dict(k=3)]), 24, 24, 12, 12), ('bigbowl', bigbowl, dict(idle=[dict(i=i) for i in range(6)]), 190, 150, 95, 6), ('thirdchair', chair, dict(idle=[dict()]), 60, 84, 30, 2)]
