"""Paints the places of the fifty-seventh act: python3 art/scene_twelve.py [place] [layer]

lastminute  stairs in the clock tower. Out of every door another weather falls on the steps
timepile    a room full of cog wheels and lost things, and it snows in one corner
rushhour    the clock room: the big clock and the small door in it. Further skies: rushhour_near_far, rushhour_twelve_far (the hand gets there)
In all three the big clock stands at one minute to twelve."""
import sys
import numpy as np
import scene_spoon as sp
from scene_cherry import *

low.SCRIPT = 'scene_twelve.py'
low.SEA = low.SEA | {'tbra': (R('5c3c18', 'a87434', 'e0b05c', 'fce8a8'), .6, .04), 'tsto': (R('34305c', '5c5890', '8c88bc', 'c0bce0'), .05, .08), 'tsnw': (R('9cacd4', 'dce8f8', 'ffffff'), .1, .02), 'tpnk': (R('8c3c68', 'd070a0', 'f4b0cc'), .2, .03), 'ttea': (R('1c5458', '349488', '80d0b8'), .2, .03)}


def dial(img, x, y, r, gap=1., door=True, k=1.):
    """The big clock. gap: how far the long hand still is from twelve (1 is one minute, 0 is midnight)."""
    glow(img, x, y, r * 1.9, 'ffe8a0', .42 * k); D = np.hypot(XX - x, YY - y); img[D < r + 9] = C('1c1c38'); q = D < r + 7; img[q] = ramp(clamp((XX - YY - x + y) / (2.6 * r) + .5), [(0, 'fce8a8'), (.5, 'd0984c'), (1, '7c4c28')])[q]; img[D < r + 1.4] = C('4c3428'); q = D < r; img[q] = ramp(clamp(D / r), [(0, 'fffbe0'), (.7, 'fcecb4'), (1, 'ecc880')])[q]
    for i in range(60): a = i * np.pi / 30; s, c = np.sin(a), -np.cos(a); b = i % 5 == 0; beam(img, x + s * r * (.80 if b else .88), y + c * r * (.80 if b else .88), x + s * r * .93, y + c * r * .93, r * (.045 if b else .012), '4c3860', '4c3860')
    if door: w, h = r * .15, r * .22; yo = y + r * .50; box(img, x - w - 2, yo - h - 2, x + w + 2, yo + h, '3c2838'); box(img, x - w, yo - h, x + w, yo + h - 2, 'a86c3c'); box(img, x - w, yo - h, x + w, yo - h + 2, 'e0a868'); img[el(x + w * .5, yo + 1, 1.6, 1.6)] = C('fce080'); box(img, x - w - 5, yo + h - 1, x + w + 5, yo + h + 2.4, '3c2838')
    for a, L, w in ((-gap * .5, .50, .075), (-6 * gap, .80, .05)):
        t = np.radians(a); s, c = np.sin(t), -np.cos(t); beam(img, x - s * r * .14, y - c * r * .14, x + s * r * L * .8, y + c * r * L * .8, r * w + 1, '241c40', '241c40'); u = (XX - x) * s + (YY - y) * c; v = np.abs((XX - x) * -c + (YY - y) * s); img[(u > r * L * .68) & (u < r * L * 1.10) & (v < (r * L * 1.10 - u) * .36)] = C('241c40')
    img[np.hypot(XX - x, YY - y) < r * .07] = C('241c40'); img[np.hypot(XX - x, YY - y) < r * .035] = C('fce080')


def bricks(img, k=1.):
    n = noise(H, W, 80, 4, 301); img[:] = ramp(clamp(YY / 215 * .7 + .3 * n), [(0, '30305c'), (.6, '484880'), (1, '5c5c98')]) * k; r = np.floor(YY / 13); img[(YY % 13 < 1) | ((XX + 14 * (r % 2)) % 28 < 1)] *= .88; img[((r * 7 + np.floor((XX + 14 * (r % 2)) / 28) * 5) % 11 < 1)] *= 1.10; img[:] = clamp(img)


def flight(img, x0, y0, x1, y1, n):
    """Steps from one point to another."""
    for i in range(n):
        a, b = x0 + (x1 - x0) * i / n, x0 + (x1 - x0) * (i + 1) / n; y = y0 + (y1 - y0) * i / n; l, r = min(a, b), max(a, b); box(img, l - 1, y - 2, r + 1, y + 15, '1c1c3c'); box(img, l, y, r, y + 13, '6c68a0'); box(img, l, y, r, y + 3, 'b4b0dc')


def way_(img, x, foot, inside, w=32, h=54):
    """An open door, painted by its inside (a function that gets the mask)."""
    q = lambda g: (np.abs(XX - x) < w / 2 + g) & (YY < foot) & ((YY > foot - h + w / 2) | (np.hypot(XX - x, YY - foot + h - w / 2) < w / 2 + g)); img[q(5)] = C('1c1c3c'); img[q(3.4)] = C('a8784c'); img[q(.6)] = C('1c1c3c'); inside(q(-.6)); return q


def weather(img, x0, x1, y0, y1, kind, seed=1):
    """What comes out of a door and falls on the steps."""
    r = np.random.default_rng(seed)
    for _ in range(46):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        if kind == 'rain': beam(img, x, y, x - 3, y + 9, .8, 'b4dcf8', '7cb4e4')
        elif kind == 'snow': img[el(x, y, 1.8, 1.8)] = C('ffffff')
        else: img[el(x, y, 3, 1.5)] = C(('f8c850', 'e89450', 'fce498')[int(r.integers(3))])


def far_lastminute():
    img = np.zeros((H, W, 3)); bricks(img); dial(img, 384, 70, 50)
    box(img, 0, 118, 170, 126, '1c1c3c'); box(img, 0, 119, 169, 124, 'b4b0dc'); box(img, 598, 92, W, 100, '1c1c3c'); box(img, 599, 93, W, 98, 'b4b0dc')
    flight(img, 312, 200, 168, 120, 11); flight(img, 452, 200, 600, 94, 13)
    def sky(a, b): return lambda m: img.__setitem__(m, ramp(clamp((YY - 60) / 60), [(0, a), (1, b)])[m])
    q = way_(img, 66, 118, sky('5c78a0', '94b4c8')); img[q(-.6) & (YY > 108)] = C('74a868'); weather(img, 48, 128, 66, 190, 'rain', 2); [img.__setitem__(el(x, 122, 11, 1.8), C('a0d0f0')) for x in (70, 112)]; [img.__setitem__(el(x, y, 9, 1.6), C('8cc0e8')) for x, y in ((188, 133), (214, 148), (238, 162))]
    q = way_(img, 690, 92, sky('8cb0d8', 'd8ecf8')); img[q(-.6) & (YY > 80)] = C('ffffff'); weather(img, 624, 720, 44, 170, 'snow', 3); [img.__setitem__(el(x, y, w, 4), C('f4f8ff')) for x, y, w in ((690, 92, 30), (640, 93, 18), (594, 98, 9), (571, 114, 8), (548, 130, 8))]
    q = way_(img, 250, 74, sky('f8b860', 'fce8a8')); box(img, 226, 74, 274, 80, '1c1c3c'); box(img, 227, 75, 273, 78, 'b4b0dc'); weather(img, 236, 296, 40, 150, 'leaf', 4)
    q = way_(img, 526, 62, sky('fcd880', 'fff8d0')); box(img, 502, 62, 550, 68, '1c1c3c'); box(img, 503, 63, 549, 66, 'b4b0dc'); m = (np.abs(XX - 526 + (YY - 60) * .22) < 15 + (YY - 50) * .20) & (YY > 50) & (YY < 200); img[m] = clamp(img[m] * .84 + C('fff0b0') * .20)
    box(img, 0, 200, W, 216, '484880'); box(img, 0, 200, W, 203, 'b4b0dc'); finish(img, 'lastminute', .45, .10)


def cog(img, x, y, r, n, a, b, c, hole=.36):
    t = np.arctan2(YY - y, XX - x); d = np.hypot(XX - x, YY - y); e = r * (1 + .11 * np.clip(3 * np.cos(t * n), -1, 1)); img[d < e + 2] = C('241c30'); q = d < e; img[q] = ramp(clamp((XX - x + YY - y) / (2.6 * r) + .5), [(0, c), (.5, b), (1, a)])[q]; q = np.abs(d - r * .74) < 1.4; img[q] = C(a); s = (d > r * hole) & (d < r * .66) & (np.abs(np.sin(2.5 * t)) > .32); img[s] = img[s] * .45 + C('241c30') * .3; img[d < r * .12] = C('241c30')


def far_timepile():
    img = np.zeros((H, W, 3)); n = noise(H, W, 80, 4, 302); img[:] = ramp(clamp(YY / 215 * .7 + .3 * n), [(0, '3c3040'), (.6, '64505c'), (1, '7c6464')]); img[(XX % 36 < 1.4)] *= .82
    for x, y, r, m in ((92, 74, 64, 15), (196, 24, 42, 11), (210, 128, 36, 9), (588, 40, 58, 14), (506, 134, 30, 8), (690, 128, 50, 12)): cog(img, x, y, r, m, '6c4830', 'a07848', 'd8b478')
    img[:] = img * .86 + C('5c4c58') * .10; dial(img, 384, 74, 50)
    # shelves of lost things: suitcases, umbrellas, a cup, one shoe less
    def case(x, y, w, h, c): box(img, x - 2, y - h - 2, x + w + 2, y, '241c30'); box(img, x, y - h, x + w, y - 2, c); box(img, x, y - h, x + w, y - h + 3, 'f4e0b0'); [box(img, a, y - h, a + 3, y - 2, 'f4e0b0') for a in (x + w * .2, x + w * .74)]; box(img, x + w * .4, y - h - 6, x + w * .6, y - h - 2, '241c30')
    def brolly(x, y, a, c): t = np.radians(a); beam(img, x, y, x + 46 * np.sin(t), y - 46 * np.cos(t), 6, '241c30', '241c30'); beam(img, x, y, x + 44 * np.sin(t), y - 44 * np.cos(t), 4, c, c); beam(img, x + 44 * np.sin(t), y - 44 * np.cos(t), x + 58 * np.sin(t), y - 58 * np.cos(t), 1.6, 'e0b478', 'e0b478')
    for x, y, w, h, c in ((8, 204, 60, 34, '4c8c88'), (70, 204, 44, 26, 'c08048'), (22, 170, 48, 24, '8c6ca8'), (126, 204, 52, 30, '5c7cac'), (132, 174, 36, 20, 'd0a050'), (560, 204, 56, 32, 'c08048'), (566, 172, 40, 22, '4c8c88'), (470, 204, 40, 24, '8c6ca8')): case(x, y, w, h, c)
    brolly(196, 204, -14, 'd878a4'); brolly(214, 204, 10, '58a89c'); brolly(536, 204, -6, 'e0a040')
    # the corner in which it snows
    m = (XX > 622) & (YY > 200 - 34 * np.sin(clamp((XX - 622) / 146) * 1.7) - 4 * np.sin(XX / 13)); img[m] = ramp(clamp((YY - 160) / 50), [(0, 'ffffff'), (1, 'b8ccec')])[m]; [img.__setitem__(el(x, y, a, b), C(c)) for x, y, a, b, c in ((668, 22, 34, 13, 'c0cce4'), (700, 16, 38, 17, 'dce4f4'), (738, 23, 34, 13, 'c0cce4'))]; weather(img, 632, 766, 34, 176, 'snow', 6); case(668, 190, 40, 20, 'e0a040')
    box(img, 0, 203, W, 216, '7c5c44'); box(img, 0, 203, W, 206, 'dcb880'); finish(img, 'timepile', .45, .10)


def far_rushhour(kind=''):
    img = np.zeros((H, W, 3)); bricks(img, .92); [cog(img, x, y, r, m, '5c4838', '94744c', 'd0b078') for x, y, r, m in ((150, 60, 52, 13), (92, 142, 40, 10), (232, 132, 30, 8), (618, 60, 52, 13), (678, 142, 40, 10), (536, 132, 30, 8))]; img[:] = img * .84 + C('343468') * .14
    for x in (30, 738): box(img, x - 13, 0, x + 13, 204, '1c1c3c'); m = (np.abs(XX - x) < 11) & (YY < 204); img[m] = ramp(clamp((XX - x) / 22 + .5), [(0, 'b48858'), (.5, '7c5438'), (1, '4c3030')])[m]
    dial(img, 384, 98, 88, {'': 1., 'near': .5, 'twelve': 0.}[kind], k=1.4 if kind == 'twelve' else 1.); box(img, 0, 202, W, 216, '5c4850'); box(img, 0, 202, W, 205, 'd0a878'); finish(img, 'rushhour', .45, .10)


def cases(seed=1):
    """Suitcases that somebody forgot, and an umbrella."""
    def paint(c): c.hull((-3, 9, 0), slab(18, 9, 7, 1.4), 'ttea'); [c.hull((x, 9, 0), slab(1.6, 9.4, 7.4, .4), 'tbra') for x in (-13, 7)]; c.hull((-6, 25, 0), slab(13, 7, 6, 1.2), 'jwoo'); [c.hull((x, 25, 0), slab(1.2, 7.4, 6.4, .4), 'tbra') for x in (-13, 1)]; c.tube([(18, 0, 5), (12, 34, 0)], [2.8, 1.4], 'tsto'); c.tube([(12, 34, 0), (10, 42, 0), (15, 44, 0)], [1.2], 'tbra')
    return 58, 54, 29, 10, paint, None


def gears(seed=1):
    """Cog wheels that lean on each other."""
    def paint(c):
        for x, y, z, r, n, a in ((-6, 17, 0, 15, 12, 6), (13, 10, 6, 9, 8, -10)): R_ = rot('z', a) @ rot('x', 86); c.hull((x, y, z), drum(2.4, r, 28), 'tbra', R=R_); [c.hull(np.array([x, y, z]) + R_ @ np.array([(r + 1) * np.cos(t), 0, (r + 1) * np.sin(t)]), slab(2.2, 2.2, 2.2, .3), 'tbra') for t in np.arange(n) * 6.283 / n]; c.hull((x, y, z + 2.4), drum(1, r * .34, 18), 'jwoo', R=rot('x', 86))
    return 60, 50, 30, 10, paint, None


def rail(seed=1):
    """The end of a banister, with a lamp on it."""
    def paint(c): c.hull((0, 3, 0), slab(8, 3, 7, .6), 'tsto'); c.hull((0, 24, 0), drum(19, 3.4, 16, 4.6), 'tsto'); c.hull((0, 44, 0), drum(1.6, 7, 18), 'tbra'); c.blob((0, 53, 0), 7.4, 'jin_'); c.hull((0, 61, 0), drum(1.6, 4, 16, 2), 'tbra')
    return 40, 78, 20, 10, paint, None


low.PLACES |= {'lastminute': ('6c70b0', 'fce8b0', '1c1c40', '484880', [(rail, 6, 1.35, 1), (cases, 184, .72, 1), (rail, 718, 1.35, 1)]), 'timepile': ('b08c70', 'fce8c0', '2c2030', '7c5c44', [(cases, 8, 1.4, 1), (gears, 716, 1.35, 1)]), 'rushhour': ('7470a8', 'ffe8b0', '1c1c3c', '5c4850', [(gears, 8, 1.4, 1), (cases, 184, .72, 1), (cases, 716, 1.3, 1)])}
low.FLOORS |= dict(lastminute=slabs('1c1a40', '3c3c74', '545490', '7470ac', 'a8a4d8'), timepile=wide('342430', '6c4c40', '8c6850', 'ac8864', 'dcbc90'), rushhour=wide('241c34', '4c3c54', '685468', '887080', 'bca4a4'))
q0 = {'lastminute': ('181838', '343468', '7470ac'), 'timepile': ('2c2030', '5c4448', 'a08068'), 'rushhour': ('1c1830', '443858', '806c8c')}
low.FRONTS |= {p: (lambda s, r, a, b, q=q: [s.heap(x, 212, 104, 38, [(0, q[0]), (.55, q[1]), (1, q[2])], int(x)) for x in (0, 720)]) for p, q in q0.items()}; low.NEAR |= {p: q[:2] for p, q in q0.items()}; low.RAYS |= {p: ('ffe8a8', 384, 5, 70, 5) for p in q0}
sp.ALL = ALL = ('lastminute', 'timepile', 'rushhour'); sp.SHADE = {**sp.SHADE, **{p: q[0] for p, q in q0.items()}}; sp.MORE = {**sp.MORE, 'lastminute': {}, 'timepile': {}, 'rushhour': {'near': 'near', 'twelve': 'twelve'}}; sp.far_lastminute, sp.far_timepile, sp.far_rushhour = far_lastminute, far_timepile, far_rushhour


if __name__ == '__main__':
    n = [a for a in sys.argv[1:] if a in ALL] or ALL; t_ = [a for a in sys.argv[1:] if a not in ALL] or ['far', 'mid', 'ground', 'near', 'rays']
    for q in n:
        for t in t_: far(q) if t == 'far' else ground(q) if t == 'ground' else getattr(low, t)(q)
