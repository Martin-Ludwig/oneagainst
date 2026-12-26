"""Paints the two places of Guffaw: python3 art/scene_guffaw.py [place] [layer]

serious  a fair in clear daylight where everything works and nobody screams. The gravel is raked, the balloons stand in rows,
         and in the roller coaster they read the newspaper
hats     lanes full of hat shops, narrow and crooked, where a laugh looks for hats that nobody wears any more

The other roads: serious_drift is a serious crowd in front of whoever fights, hats_drift are hats on lines above them. hats_cloud is what giggles in the sky."""
import os, sys
import numpy as np
from PIL import Image
import scene_low as low
from clock import drum
from guffaw import FAIR, INK, facing, ring, stamp
from raster import Canvas, bezier, crag, hexc, lerp, rot, slab
from scene import C, W, blur, clamp, noise, over, ramp, save
from scene_low import H, XX, YY, finish, glow, sky, soft

HATS = ('suit', 'mint', 'mustard', 'bake', 'plume', 'cream', 'jam')
low.SEA = low.SEA | FAIR | {'plaster': FAIR['cream'], 'slate': FAIR['faded']}
low.SCRIPT = 'scene_guffaw.py'


# ---------------------------------------------------------------- hats and people

def hat(c, o, kind, mat, s=1., R=None, band='mustard'):
    """Hats of long ago: top hat, bowler, boater, bonnet, tricorn, and one with a feather."""
    R = np.eye(3) if R is None else R; o = np.array(o, float); g = lambda *v: o + R @ (np.array(v, float) * s); d = lambda y, h, r, t=None: c.hull(g(0, y, 0), drum(h * s, r * s, 14, (t or r) * s), mat, R=R)
    if kind == 0: d(.4, .4, 4.6); d(4, 3.4, 2.8, 3.2); b = 2.9
    elif kind == 1: d(.4, .4, 4.6); c.blob(g(0, .6, 0), (3.4 * s, 3.8 * s, 3.4 * s), mat, R=R); b = 3.3
    elif kind == 2: d(.4, .4, 5.2); d(1.9, 1.4, 3.4); b = 3.4
    elif kind == 3: c.blob(g(0, 1.6, 0), (3.6 * s, 3.4 * s, 3.6 * s), mat, R=R); ring(c, g(0, .8, 0), R @ (1, 0, 0), R @ (0, 0, 1), 4 * s, 1. * s, 'cream', 15); b = 0
    elif kind == 4: d(.6, .5, 4.2); [c.blob(g(4.2 * np.cos(a), 2, 4.2 * np.sin(a)), (1.6 * s, 1.5 * s, 1.6 * s), mat, R=R, new=False) for a in np.arange(12) * .5236]; c.blob(g(0, 1.4, 0), (3 * s, 2.8 * s, 3 * s), mat, R=R); b = 0
    else: d(.4, .4, 5.4); d(2.2, 1.6, 3, 2.6); c.tube([g(2.6, 1.4, 1), g(4, 6, 0), g(1.4, 9.4, -1)], [.6 * s, 1.1 * s, .3 * s], 'mint' if mat != 'mint' else 'mustard'); b = 3.1
    if b: ring(c, g(0, 1.4, 0), R @ (1, 0, 0), R @ (0, 0, 1), b * s, .5 * s, band, 15)


def paper(c, o, F, s=1.):
    """A newspaper, held open with both hands."""
    g = lambda x, y, z=0.: np.array(o, float) + F @ (np.array([x, y, z], float) * s)
    for k in (-1, 1):
        c.poly([g(0, -4.2, 0), g(5.4 * k, -4, 1.4), g(5.4 * k, 4, 1.4), g(0, 3.8, 0)], 'white', normal=F @ (.35 * k, .2, 1))
        for i in range(4): [c.mark(g(x * k, 2.4 - 1.6 * i, .6 + .2 * x), -2, 3) for x in np.arange(1, 4.8, .6) if (int(x * 3) + i) % 4]
        c.blob(g(5 * k, -3, 1.8), 1. * s, 'face')


def person(c, o, F, seed=0, s=1., sit=False, what='', laugh=False):
    """Somebody from Guffaw: hat, coat, and a straight face."""
    r = np.random.default_rng(seed + 11); coat = ('suit', 'plume', 'bake', 'slate', 'brocade', 'mint')[seed % 6]; w = (1., 1.3, .85)[seed % 3]; t = (1.05, .86, 1.15)[seed % 3]; g = lambda x, y, z=0.: np.array(o, float) + F @ (np.array([x, y, z], float) * s); y0 = 0 if sit else 7 * t
    if not sit: [c.tube([g(1.7 * k * w, y0 + 1), g(1.8 * k * w, .8)], [1.5 * w * s, 1.2 * s], 'suit') for k in (-1, 1)]; [c.blob(g(1.9 * k * w, .7, 1), (1.4 * s, .8 * s, 2 * s), 'black', R=F) for k in (-1, 1)]
    c.hull(g(0, y0 + 4.4 * t), drum(4.6 * t * s, 4.2 * w * s, 12, 3.2 * w * s), coat, R=F); c.blob(g(0, y0 + 8.6 * t), (3.5 * w * s, 1.8 * s, 2.8 * w * s), coat, R=F, new=False); hd = g(0, y0 + 13.4 * t)
    c.blob(hd, (3.3 * s, 3.5 * s, 3.2 * s), 'face', R=F); f = hd + F @ np.array([0, 0, 3.4 * s])
    if s > 2: stamp(c, f, [' ##    ## ', '#  #  #  #', '          ', ' ######## ', '  #*##*#  ', '   ####   '] if laugh else ['##    ##', '##    ##', '##    ##', '        ', '        ', ' ###### '], 4)
    elif s > .7: stamp(c, f, ['# #', '   ', '###'] if not laugh else ['#   #', '     ', '#####', ' ### '], 3)
    hat(c, hd + F @ np.array([0, (2.2 + (4 if laugh and seed % 2 else 0)) * s, 0]), (1, 0, 2, 5, 3, 4)[(seed * 5) % 6], HATS[(seed * 3 + 1) % 7], .86 * s, R=F, band='cream')
    if what == 'paper': paper(c, g(0, y0 + 7.4 * t, 5), F, s)
    elif what == 'case': c.hull(g(5.4 * w, 5 * t, 0), slab(.9 * s, 2.4 * s, 3 * s, .4 * s), 'bake', R=F); c.tube([g(3.6 * w, y0 + 8 * t), g(5.2 * w, 8.4 * t, .6)], [1.2 * s], coat)
    else: [c.tube([g(3.4 * k * w, y0 + 8 * t), g(4.4 * k * w, y0 + 3.4 * t, .8), g(3 * k * w, y0 + .8, 1.6)], [1.3 * s, 1.1 * s], coat) for k in (-1, 1)]
    return y0 + 18 * t


# ---------------------------------------------------------------- the fair

def coaster(seed):
    """White timber, painted every spring. The wagons run to the minute, and nobody looks up from the paper."""
    def paint(c):
        F = facing(c); n = 121; X = np.linspace(-108, 108, n); y = lambda x: 40 + 30 * np.exp(-((x + 14) / 34.) ** 2) + 40 * np.exp(-((x + 100) / 24.) ** 2) + 26 * np.exp(-((x - 84) / 20.) ** 2); P = [np.array([x, y(x), 0.]) for x in X]
        for z in (-5, 5):
            for i in range(0, n, 10):
                x = X[i]; c.tube([(x, 0, z * 1.5), (x, y(x) - 2, z)], [1.3], 'cream')
                if i + 10 < n:
                    for j in range(int(min(y(x), y(X[i + 10])) // 18)): u = 18 * j; s = (i // 10 + j) % 2; c.tube([(x, u + 18 * s, z * 1.4), (X[i + 10], u + 18 - 18 * s, z * 1.3)], [.7], 'cream'); c.tube([(x, u + 18, z * 1.3), (X[i + 10], u + 18, z * 1.3)], [.8], 'whip')
        for z in (-5, 5): c.tube([q + (0, 1, z) for q in P], [1.5], 'mint')
        for i in range(0, n, 2): c.tube([P[i] + (0, 0, -6), P[i] + (0, 0, 6)], [.7], 'bake')
        for k, i in enumerate((30, 42, 54, 66)):                                                                               # four wagons on the highest hill, and nobody holds on
            a = np.degrees(np.arctan2(y(X[i + 1]) - y(X[i - 1]), X[i + 1] - X[i - 1])); T = rot('z', a); o = P[i] + T @ np.array([0, 7, 0]); c.hull(o, slab(9.4, 4.6, 6, 1.6), 'mustard' if k % 2 else 'plume', R=T); c.hull(o + T @ np.array([0, -.4, 6.2]), slab(7, .9, .4), 'cream', R=T); [c.blob(o + T @ np.array([x, -5, 6]), 1.9, 'black') for x in (-6, 6)]; person(c, o + T @ np.array([0, 2.4, 0]), F, (3, 7, 5, 10)[k], 1.42, True, 'paper')
    return 232, 120, 12, 6, paint, None


def wheel(turned=0.):
    """The big wheel. It turns by one place whenever a form has been filled in."""
    def paint(c):
        F = facing(c); o = np.array([0, 54, 0.]); n = 12
        for s in (-1, 1): c.tube([(24 * s, 0, 0), o], [2.2, 1.6], 'cream'); c.tube([(24 * s, 0, -8), o], [1.8, 1.4], 'whip')
        c.tube([(-13, 25, 0), (13, 25, 0)], [1], 'cream')
        for r, w, m in ((44, 1.4, 'mint'), (38, .8, 'cream')): c.tube([o + (r * np.cos(a), r * np.sin(a), 0) for a in np.linspace(0, 6.2832, 61)], [w], m)
        for i in range(n):
            a = (i + turned) * 6.2832 / n; v = np.array([np.cos(a), np.sin(a), 0]); c.tube([o, o + v * 44], [.6], 'cream'); q = o + v * 44 - (0, 5, 0); c.hull(q, slab(4.6, 3.2, 3.6, 1), 'mustard' if i % 2 else 'plume'); c.hull(q + (0, 7, 0), drum(.8, 5.4, 12, 3), 'mint'); [c.tube([q + (4 * s, 2, 2), q + (4 * s, 7, 2)], [.4], 'cream') for s in (-1, 1)]; i % 3 != 2 and person(c, q + (0, .6, 0), F, i, .5, True)
        c.blob(o + (0, 0, 3), 4, 'gold')
    return 118, 116, 18, 6, paint, None


def tent(seed):
    """Canvas in mustard and cream, every fold the same width, and a number above the door as at a counter."""
    def paint(c):
        n = 20; r, h = 30, 27; F = facing(c)
        for i in range(n):
            a, b = 6.2832 * i / n, 6.2832 * (i + 1) / n; m = (a + b) / 2; mat = ('mustard' if seed % 2 else 'mint') if i % 2 else 'cream'; p = lambda t, q, y: (q * np.cos(t), y, q * np.sin(t)); c.poly([p(a, r, 0), p(b, r, 0), p(b, r - 2, h), p(a, r - 2, h)], mat, normal=(np.cos(m), .1, np.sin(m)), new=True)
            for j in range(5): t0, t1 = j / 5, (j + 1) / 5; R = lambda t: (r + 3) * (1 - t) ** 1.25 + 1; Y = lambda t: h + 34 * t ** .9; c.poly([p(a, R(t0), Y(t0)), p(b, R(t0), Y(t0)), p(b, R(t1), Y(t1)), p(a, R(t1), Y(t1))], mat, normal=(np.cos(m), .8, np.sin(m)), new=j == 0)
            c.poly([p(a, r + 3, h), p(b, r + 3, h), p(m, r + 3.4, h - 6)], mat, normal=(np.cos(m), .1, np.sin(m)))
        n_ = F[:, 2] * np.array([1, 0, 1]); n_ /= np.linalg.norm(n_); G = np.stack([F[:, 0], (0, 1, 0), n_], 1); o = n_ * (r - .4); c.poly([o + G @ np.array(v, float) for v in ((-6, 0, 0), (6, 0, 0), (0, 21, .4))], 'black', normal=n_); [c.poly([o + G @ np.array(v, float) for v in ((7 * s, 0, 1), (11 * s, 0, 2), (0, 21.6, 1))], 'cream', normal=G @ (.5 * s, .1, 1)) for s in (-1, 1)]
        c.hull(o + G @ np.array([0, 25, 4]), slab(6, 4, .8, .6), 'white', R=G); stamp(c, o + G @ np.array([0, 25, 6]), [('# ###', '#   #', '#  # ', '#  # '), ('### #', '  # #', ' #  #', '### #')][seed % 2], 4)
        c.tube([(0, h + 33, 0), (0, h + 46, 0)], [1], 'bake'); c.poly([(0, h + 46, 0), (13, h + 43, 2), (0, h + 39, 0)], 'mint' if seed % 2 else 'mustard', normal=(.1, .3, 1))
        for i in range(8): a = i * .7854 + .2; c.tube([((r + 1) * np.cos(a), h, (r + 1) * np.sin(a)), ((r + 11) * np.cos(a), 0, (r + 11) * np.sin(a))], [.4], 'cream')
    return 92, 82, 24, 9, paint, None


def booth(seed):
    """A stall like a counter: grille, bell, a rubber stamp, and prizes that are sorted by size."""
    def paint(c):
        w = 19; c.hull((0, 8, 0), slab(w, 8, 8, .6), 'mint' if seed % 2 else 'plume'); c.hull((0, 16.6, 1), slab(w + 1.6, 1.1, 9.4, .4), 'bake'); [c.hull((x, 8, 8.3), slab(3.6, 5.6, .5, .3), 'cream') for x in (-13, -4.4, 4.4, 13)]
        c.hull((0, 28, -7), slab(w, 12, 1), 'bake'); [c.hull((s * (w - 1), 27, 0), slab(1, 11, 8), 'cream') for s in (-1, 1)]
        for j, y in enumerate((20, 28)):
            c.hull((0, y - 1.2, -4), slab(w - 2, .5, 2.6), 'cream')
            for i in range(7 - j): x = -15 + 5 * i + 2.4 * j; k = .8 + .16 * i; m = HATS[(j * 2) % 7] if seed % 2 else ('butter', 'glass')[j]; c.blob((x, y + 1.7 * k, -3), (1.9 * k, 2 * k, 1.6 * k), m); c.blob((x, y + 4.4 * k, -3), 1.4 * k, m); [c.blob((x + s * 1.2 * k, y + 5.6 * k, -3), .7 * k, m, new=False) for s in (-1, 1)]; c.mark((x, y - 1, -1), hexc('ffffff'), 3)
        for i in range(10):                                                                                                    # the awning
            x = -w - 2 + (2 * w + 4) * i / 10; d = (2 * w + 4) / 10; m = ('mustard' if seed % 2 else 'mint') if i % 2 else 'cream'; c.poly([(x, 41, -6), (x + d, 41, -6), (x + d, 35, 13), (x, 35, 13)], m, normal=(0, .8, .5)); c.poly([(x, 35, 13), (x + d, 35, 13), (x + d / 2, 31.4, 13.2)], m, normal=(0, .1, 1), new=False)
        c.hull((0, 45, -5), slab(13, 4, .8, .5), 'white'); [stamp(c, (x, 45, -3.4), rows, 4) for x, rows in ((-5, ('# #', '###', '# #')), (0, ('###', '# #', '###')), (5, ('## ', '# #', '## ')))] if False else [c.mark((x, 45 + y, -3.4), -3, 4) for y in (-1.4, 1.2) for x in np.arange(-10, 10, .8) if int(x * 1.3 + y) % 4]
        c.blob((-14, 18.4, 7), (1.7, 1.4, 1.7), 'gold'); [c.hull((9 + .3 * (i % 2), 18 + .7 * i, 6), slab(3.4, .4, 2.6), 'white') for i in range(6)]; person(c, (2, 9, 2), np.eye(3), seed + 5, 1., True)
    return 62, 66, 22, 9, paint, None


def queue(seed):
    """They queue with the same distance between them, along a rope, for the ghost train."""
    def paint(c):
        for i in range(4): x = -36 + 24 * i; c.tube([(x, 0, 12), (x, 13, 12)], [.9], 'gold'); c.blob((x, 14, 12), 1.6, 'gold'); c.blob((x, .6, 12), (2.8, .8, 2.8), 'gold')
        for i in range(3): x = -36 + 24 * i; c.tube(bezier([(x, 12.4, 12), (x + 8, 7, 12), (x + 16, 7, 12), (x + 24, 12.4, 12)], 13), [1.1], 'mint')
        for i in range(5): person(c, (-30 + 15 * i, 0, 0), facing(c) if i % 2 else rot('y', 60), seed + i * 2, 1.2, what=('case', 'paper', '')[i % 3])
    return 104, 40, 20, 8, paint, None


def balloons(seed):
    """Balloons in rows of four, and every string has the same length."""
    def paint(c):
        o = np.array([0, 20, 2.]); F = facing(c); person(c, (0, 0, 0), F, seed, 1.5, what='')
        for j in range(3):
            for i in range(4): q = np.array([-13.5 + 9 * i, 42 + 10.5 * j, -2 + (i % 2)]); c.blob(q, (4, 4.8, 4), ('mint', 'mustard', 'cream', 'plume')[(i + j) % 4]); c.blob(q - (0, 5, 0), .8, 'cream'); j == 0 and c.tube([q - (0, 5, 0), (6, 16, 5)], [.35], 'cream')
    return 46, 76, 18, 8, paint, None


def striker(seed):
    """Test your strength: the bell at the top is dusted every day, for nobody makes it ring."""
    def paint(c):
        c.hull((0, 34, 0), slab(4.6, 34, 1.4, .8), 'cream'); [c.hull((0, 8 + 6.4 * i, 1.6), slab(3.2, .8, .4), ('mint', 'mint', 'mint', 'mustard', 'mustard', 'mustard', 'mustard', 'plume', 'plume')[i]) for i in range(9)]; c.hull((0, 3, 4), slab(7, 3, 7, 1), 'bake'); c.hull((0, 6.6, 6), drum(1.2, 4, 14), 'plume'); c.blob((0, 71, 1), (5, 5, 4), 'gold'); c.blob((0, 66, 3), 1.4, 'gold'); c.tube([(8, 0, 8), (11, 17, 5)], [1], 'bake'); c.hull((11.2, 18.5, 5), drum(3.6, 2.7, 12), 'bake', R=rot('z', 80)); c.hull((0, 14, 2), slab(3, 1.6, .5), 'tin')
    return 38, 82, 22, 8, paint, None


def bench(seed):
    def paint(c):
        for y, z in ((8, 3), (8, 0), (8, 6), (13, -2), (16.4, -2.4)): c.hull((0, y, z), slab(17, .8, 1.2), 'mint')
        for x in (-14, 14): c.tube([(x, 0, 6), (x, 8, 6)], [1], 'black'); c.tube([(x, 0, -2), (x, 17, -2.4)], [1], 'black')
        F = facing(c)
        for i, x in enumerate((-8, 7)):
            person(c, (x, 9, 2), F, seed + i, 1.25, True, ('paper', '')[(i + seed) % 2]); [c.tube([(x + s * 2.4, 9.6, 4), (x + s * 2.4, 9, 10), (x + s * 2.4, 1, 10)], [1.6, 1.3], 'suit') for s in (-1, 1)]
        c.tube([(24, 0, 0), (24, 12, 0)], [.8], 'black'); c.hull((24, 9, 0), drum(6, 4, 14, 4.6), 'tin')                         # a bin, and it is empty
    return 62, 38, 22, 9, paint, None


def flags(seed):
    """A post with a lamp, a clock that is right, and bunting that has been ironed."""
    def paint(c):
        c.tube([(0, 0, 0), (0, 58, 0)], [1.8, 1.2], 'plume'); c.hull((0, 2, 0), drum(2, 4, 12), 'plume'); c.blob((0, 62, 0), 4.6, 'whip'); F = facing(c); q = np.array([0, 44., 0]) + F[:, 2] * 1.6; c.hull(q, [((np.cos(a), np.sin(a), 0), 6) for a in np.arange(16) * .3927] + [((0, 0, 1), 1), ((0, 0, -1), 1)], 'mustard', R=F); c.hull(q + F[:, 2], [((np.cos(a), np.sin(a), 0), 4.8) for a in np.arange(16) * .3927] + [((0, 0, 1), .6), ((0, 0, -1), 1)], 'white', R=F); [c.mark(q + F @ np.array([x, y, 2]), INK, 4) for x, y in ((0, 0), (0, 1), (0, 2), (0, 3), (1, 0), (2, 0))]
    return 26, 74, 18, 8, paint, None


# ---------------------------------------------------------------- the lanes with the hats

def shop(seed):
    """A narrow house that leans a little, with a window full of hats and a hat for a sign."""
    def paint(c):
        g = np.random.default_rng(seed); w, h = 17 + 3 * (seed % 3), 44 + 9 * (seed % 2); wall = ('cream', 'butter', 'mint', 'slate')[seed % 4]; T = rot('z', (-1) ** seed * 2.2); p = lambda x, y, z=0.: T @ np.array([x, y, z], float)
        c.hull(p(0, 12), slab(w, 12, 12, .5), 'bake', R=T); c.hull(p(0, 24 + (h - 24) / 2, 1.4), slab(w + 2, (h - 24) / 2, 13, .5), wall, R=T); beam = lambda a, b, r=1.1: c.tube([p(*a, 15), p(*b, 15)], [r], 'bake'); H_ = [24.6, 24 + (h - 24) * .52, h]
        for y in H_: beam((-w - 1.6, y), (w + 1.6, y), 1.4)
        for x in (-w - 1, -w / 3, w / 3, w + 1): beam((x, 24), (x, h))
        beam((-w - 1, 25), (-w / 3, H_[1])); beam((w + 1, 25), (w / 3, H_[1]))
        for y in (H_[0] + (H_[1] - H_[0]) * .5, H_[1] + (h - H_[1]) * .5): c.hull(p(0, y, 14.6), slab(4.2, 4.6, .7), 'whip', R=T); c.hull(p(0, y, 15.2), slab(3, 3.6, .6), 'air' if (seed + int(y)) % 3 else 'glass', R=T); c.tube([p(0, y - 3.6, 16), p(0, y + 3.6, 16)], [.4], 'whip'); [c.blob(p(x, y - 5.4, 16), (1.5, 1.7, 1.5), ('leaf', 'mustard', 'shawl')[(int(x) + seed) % 3]) for x in (-3.4, -1.2, 1.2, 3.4)]
        roof = 'slate' if wall != 'slate' else 'jam'; e = w + 5; t = h + 19
        for s in (-1, 1): c.poly([p(0, t, 16), p(0, t, -12), p(e * s, h - 2, -12), p(e * s, h - 2, 16)], roof, normal=T @ (.6 * s, .7, .3)); c.tube([p(0, t, 16), p(e * s, h - 2, 16)], [1.3], 'whip')
        c.poly([p(-w - 1.6, h, 14.4), p(w + 1.6, h, 14.4), p(0, t - 2, 14.4)], wall, normal=T @ (0, .1, 1)); c.hull(p(0, h + 6, 15), [((np.cos(a), np.sin(a), 0), 3) for a in np.arange(12) * .5236] + [((0, 0, 1), .6), ((0, 0, -1), 1)], 'air', R=T); c.tube([p(9 * (-1) ** seed, h + 8, 0), p(9 * (-1) ** seed, t + 5, 0)], [2.6], 'bake'); c.hull(p(9 * (-1) ** seed, t + 6, 0), slab(3.4, 1, 3.4), 'crust', R=T)
        # the window: three shelves, and not two hats are the same
        d = 1 if seed % 2 else -1; x0 = 5. * d; c.hull(p(x0, 12, 12.4), slab(10.6, 9.6, .8), 'whip', R=T); c.hull(p(x0, 12, 12.9), slab(9.4, 8.6, .6), 'black' if seed % 3 else 'air', R=T); [c.hull(p(x0, y, 14.2), slab(9.4, .4, 1.6), 'butter', R=T) for y in (4.4, 12)]
        for j, y in enumerate((5, 12.6)):
            for i in range(3): hat(c, p(x0 - 6.2 + 6.2 * i, y, 14.6), int(g.integers(0, 6)), HATS[int(g.integers(0, 7))] if True else 0, .62, R=T)
        q = -11.4 * d; c.hull(p(q, 8.6, 12.4), slab(4.4, 8.6, .8), 'plume', R=T); c.hull(p(q, 12.4, 13), slab(2.8, 3.2, .6), 'air', R=T); c.blob(p(q + 2.8, 8, 13.8), .8, 'gold')
        for i in range(8): x = x0 - 11.6 + 2.9 * i; c.poly([p(x, 23.4, 13), p(x + 2.9, 23.4, 13), p(x + 2.9, 20, 20), p(x, 20, 20)], ('mustard', 'cream')[i % 2] if seed % 2 else ('mint', 'cream')[i % 2], normal=(0, .8, .5))
        k = (w + 2) * -d; c.tube([p(k, 27, 13), p(k - 9 * d, 28, 16)], [.7], 'black'); c.tube([p(k - 8 * d, 28, 16), p(k - 8 * d, 25, 16)], [.4], 'black'); hat(c, p(k - 8 * d, 18, 16), seed % 6, HATS[(seed * 2) % 7], 1.15)
    return 84, 88, 20, 8, paint, None


def big_hat(seed):
    """The oldest shop is a top hat itself, with a door in the brim and smoke from the crown."""
    def paint(c):
        c.hull((0, 2, 0), drum(2, 32, 28), 'suit'); c.hull((0, 30, 0), drum(27, 20, 28, 24), 'suit'); c.hull((0, 57.6, 0), drum(1.2, 24.4, 28), 'plume'); ring(c, (0, 11, 0), (1, 0, 0), (0, 0, 1), 20.6, 3.4, 'mustard', 41); F = facing(c); n = F[:, 2]
        o = n * 21; c.hull(o + (0, 11, 0), slab(6, 8.4, 1.4), 'whip', R=F); c.hull(o + (0, 10.6, 0) + n * .8, slab(4.6, 7, 1.2), 'mint', R=F); c.blob(o + F @ np.array([3, 10, 3]), .9, 'gold')
        for x, y, r in ((-9, 31, 21.6), (9, 31, 21.6), (0, 44, 22.4)): q = n * (r - abs(x) * .16) + F[:, 0] * x + (0, y, 0); c.hull(q, slab(4.4, 5, .8), 'whip', R=F); c.hull(q + n * .5, slab(3.2, 3.8, .7), 'air', R=F); c.tube([q + n * 1.4 - (0, 3.6, 0), q + n * 1.4 + (0, 3.6, 0)], [.4], 'whip')
        c.tube([(8, 58, -4), (8, 70, -4)], [2.2, 2.6], 'crust'); c.tube(bezier([(-20, 58, 6), (-30, 66, 6), (-28, 78, 6), (-16, 86, 6)], 13), [1, 3, .6], 'mint'); [c.blob(n * 24 + F[:, 0] * x + (0, 4.6, 0), (2.4, 2.8, 2.4), ('leaf', 'mustard')[i % 2]) for i, x in enumerate((-15, -11, 11, 15))]
    return 74, 96, 22, 9, paint, None


def rack(seed):
    """Hats on a stand, and a card that says what they cost thirty years ago."""
    def paint(c):
        c.tube([(0, 0, 0), (0, 38, 0)], [1.2], 'bake'); [c.tube([(0, 2.4, 0), (8 * np.cos(a), .6, 8 * np.sin(a))], [1.1], 'bake') for a in (.5, 2.6, 4.7)]
        for i in range(6): a = i * 1.9 + seed; y = 15 + 4.4 * i; q = np.array([9 * np.cos(a), y, 9 * np.sin(a)]); c.tube([(0, y - 2, 0), q], [.7], 'bake'); hat(c, q, (i + seed) % 6, HATS[(i * 3 + seed) % 7], 1.1)
        hat(c, (0, 38, 0), seed % 3, HATS[seed % 7], 1.2); F = facing(c); c.hull(F[:, 2] * 7 + (0, 11, 0), slab(3.6, 2.6, .4), 'white', R=F)
    return 40, 58, 18, 9, paint, None


def boxes(seed):
    """Hat boxes in towers, tied up with ribbon."""
    def paint(c):
        g = np.random.default_rng(seed); y = 0
        for x, n in ((-9, 3 + seed % 2), (6, 2), (17, 1)):
            y = 0
            for i in range(n): h, r = g.uniform(3, 4.6), 7.6 - .9 * i; m = ('mint', 'cream', 'mustard', 'cloth', 'plume')[int(g.integers(0, 5))]; c.hull((x, y + h, 0), drum(h, r, 18), m); c.hull((x, y + 2 * h - .4, 0), drum(1, r + .7, 18), 'whip' if m != 'cream' else 'mint'); c.tube([(x, y, r + .4), (x, y + 2 * h, r + .6)], [.6], 'gold'); y += 2 * h
            c.blob((x, y + .8, 1), (1.8, 1, 1.4), 'gold')
        hat(c, (17, 9, 0), 3, 'jam', .9)
    return 48, 46, 22, 10, paint, None


low.PLACES |= {   # near and far air, darkest tone, tone in the shade, then what stands where
    'serious': ('fcecd0', 'd4e8f0', '4c5070', 'b8b4d4', [(coaster, 352, .46, 1), (wheel, 560, .24, 0.), (tent, 88, .84, 1), (booth, 648, .92, 1), (tent, 196, .30, 0), (booth, 452, .30, 2), (queue, 262, .60, 2), (balloons, 566, .62, 4), (striker, 180, .62, 1), (bench, 470, .56, 1), (flags, 28, .60, 1), (flags, 704, .62, 1), (bench, 60, .40, 4), (queue, 610, .36, 1)]),
    'hats': ('fce0c4', 'd8d4f0', '4c3c64', 'b49cc8', [(shop, 78, .90, 1), (shop, 652, .92, 2), (big_hat, 364, .34, 1), (shop, 176, .56, 4), (shop, 560, .56, 7), (shop, 250, .32, 3), (shop, 492, .34, 6), (shop, 300, .22, 5), (shop, 432, .22, 8), (rack, 20, 1.0, 1), (rack, 590, .80, 4), (boxes, 700, 1.04, 1), (boxes, 296, .52, 2), (boxes, 520, .46, 3)]),
}


# ---------------------------------------------------------------- sky, ground, and what stands in front

def clouds(img, rows, lit, dim, seed=3):
    for i, (y, s) in enumerate(rows): n = noise(H, W, s * 2, 4, seed + i)[40:41]; d = noise(H, W, s * .5, 3, seed + 9 + i); top = y - (n - .46).clip(0) * s * 5 - (d - .5) * s * .3; m = (YY > top) & (YY < y + (d - .5) * 3) & (n > .47); q = clamp((y - YY) / (s * .8) + (d - .5)); img = over(img, ramp(q, [(0, dim), (1, lit)]), m * .8)
    return img


def far_serious():
    """A sky without a wrinkle, and hedges cut with a ruler."""
    img = sky((0, '68b0dc'), (.4, 'a4d8ec'), (.66, 'e4f4ec'), (.74, 'fcf4d8'), (1, 'c4dcb0')); img = clouds(img, ((52, 40), (104, 24)), 'fffcf4', 'c4dcec')
    for j, (base, col, lite) in enumerate(((186, '8cbcc4', 'a4ccc8'), (200, '78b49c', '98c8a4'), (214, '5ca078', '88c084'))):
        e = base - 8 * (noise(H, W, 120, 2, 20 + j)[0:1] - .4); m = YY > e; img[m] = (C(col) + (C(lite) - C(col)) * clamp(1 - (YY - e) / 10)[..., None])[m]
        for i in range(24): x = 15 + i * 30 + j * 11; y = np.interp(x, np.arange(W), e[0]) + 2; s = 4 + 1.4 * j; m = (np.abs(XX - x) < s * (.4 + .6 * clamp((YY - y + 3.4 * s) / (3.4 * s)))) & (YY < y) & (YY > y - 3.4 * s) if j % 2 else np.hypot(XX - x, YY - y + s * 1.4) < s; img[m] = C(col) * .92; k = m & (XX < x - s * .2); img[k] = C(lite)
    m = YY > 224; img[m] = C('b8cc98'); finish(img, 'serious', .5, .03)


def far_hats():
    """Roofs behind roofs, late in the afternoon."""
    img = sky((0, '8c9cdc'), (.35, 'c4bcec'), (.6, 'fcdcd4'), (.72, 'fff0cc'), (1, 'd8b8a8')); glow(img, 380, 176, 190, 'fff0b8', .28); img = clouds(img, ((60, 44), (118, 26)), 'fff4ec', 'd4c0e4', 6); r = np.random.default_rng(5)
    for j, (base, col, lite) in enumerate(((196, 'b4a4d0', 'ccb8dc'), (212, '9484b8', 'b8a0c8'), (228, '74689c', 'a08cb4'))):
        x = -10
        while x < W + 20:
            w = r.uniform(16, 30); h = r.uniform(16, 40); y = base - h; wall = (np.abs(XX - x) < w * .5) & (YY > y); d = w * .62 - (y - YY) * .8; roof = (np.abs(XX - x) < d) & (YY <= y) & (d > 0); img[wall] = C(lite) * .96; img[roof] = C(col); m = (np.abs(XX - x - w * .22) < 2) & (YY < y - w * .2) & (YY > y - w * .8); img[m] = C(col) * .94
            for q in (-.22, .22): m = (np.abs(XX - x - w * q) < 1.7) & (np.abs(YY - y - 7) < 2.4); img[m] = C('fff0b8')
            x += w * .9
    finish(img, 'hats', .5, .03)


def floor_serious(g):
    """Raked gravel: every line runs straight, and white lines say where one queues."""
    pick, u, v, d = g['pick'], g['u'], g['v'], g['d']; n = noise(g['h'] * 3, g['w'], 3, 2, 71)[::3]; rake = np.sin(u * 1.05 + .2 * np.sin(v / 30)); t = .52 + .34 * (n - .5) + .09 * rake * (d < 4) + .16 * g['pool'] + .12 * (g['big'] - .5); img = pick(t, 'b89c78', 'ccb48c', 'dcc8a0', 'ecdcb4', 'f8ecc8', 'fff8dc')
    lawn = (np.abs(u + 6 * np.sin(v / 50)) > 118) & (v > 60); e = noise(g['h'], g['w'] * 3, 4, 3, 83)[:, ::3]; img[lawn] = pick(.25 + .8 * e + .14 * (np.floor(v / 26) % 2), '5c9c58', '78b464', '98cc74', 'b4dc88')[lawn]; m = np.abs(np.abs(u + 6 * np.sin(v / 50)) - 118) < 2.2; img[m & (v > 60)] = C('f8f4e4')
    for a in (-46, 46): m = (np.abs(u - a) < 1.5) & (v > 50) & ((v // 20) % 2 == 0); img[m] = img[m] * .25 + C('fffcf0') * .75
    m = (np.abs(v - 146) < 3) & (np.abs(u) < 46); img[m] = img[m] * .25 + C('fffcf0') * .75
    r = np.random.default_rng(4)
    for i in range(70): x, y = r.uniform(-230, 230), 30 + 180 * r.random() ** 1.4; q = np.hypot(u - x, (v - y) * .7) < r.uniform(.8, 1.8); img[q] = img[q] * .8
    return img


def floor_hats(g):
    """Round cobbles, worn in the middle, with a gutter on each side."""
    pick, u, v = g['pick'], g['u'], g['v']; row = np.floor(v / 9); a = u / 11 + .5 * (row % 2) + .2 * np.sin(row); col = np.floor(a); r = np.random.default_rng(3).random((600, 300)); t = r[row.astype(int) % 600, (col.astype(int) + 150) % 300]; q = np.hypot((a - col - .5) * 2, (v / 9 - row - .5) * 2); worn = np.exp(-((u + 14 * np.sin(v / 70)) / 40) ** 2)
    img = pick(.24 + .30 * t + .26 * worn + .2 * g['pool'] - .20 * q + .2 * (g['fine'] - .5), '6c5878', '8c7490', 'ac90a0', 'c8acac', 'e0c8b8', 'f4e4cc'); m = q > 1.02; img[m] = pick(.3 + .4 * worn, '54446c', '6c587c', '84708c')[m]
    for s in (-1, 1): m = np.abs(u * s - 104 - 5 * np.sin(v / 40)) < 6; img[m] = img[m] * .5 + C('5c6c98') * .4
    return img


low.FLOORS |= {'serious': floor_serious, 'hats': floor_hats}


def front_serious(s, r, a, b):                                                                     # boxes of clipped hedge
    for x, w, h in ((14, 86, 66), (706, 92, 72)): s.put((np.abs(s.xx - x) < w) & (s.yy > 200 - h + 2 * np.sin(s.xx / 5)), ramp(clamp((s.yy - 200 + h) / h), [(0, 'a4d480'), (.2, b), (1, a)]))


def front_hats(s, r, a, b):
    for x, w, h in ((-4, 70, 90), (66, 46, 50), (724, 74, 96), (650, 42, 48)): s.put((np.abs(s.xx - x) < w) & (s.yy > 200 - h) | (np.abs(s.xx - x) < w + 5) & (np.abs(s.yy - 200 + h - 6) < 7), ramp(clamp((s.yy - 200 + h) / h), [(0, 'c4a8cc'), (.3, b), (1, a)]))


low.FRONTS |= {'serious': front_serious, 'hats': front_hats}
low.NEAR |= {'serious': ('2c5c4c', '5c9c5c'), 'hats': ('3c2c54', '7c649c')}
low.RAYS |= {'serious': ('fff8dc', 560, -16, 46, 8), 'hats': ('ffe4b0', 420, -16, 50, 13)}


def crowd():
    """The other road of the fair: people in front of the picture who watch the fight like a file. Only their shoulders and hats are in the way."""
    w, h = 360, 106; c = Canvas(w, h, w / 2, 32, yaw=0, pitch=6); F = np.eye(3)
    for i, x in enumerate((-172, -146, -121, -98, 96, 119, 145, 171)):
        k = 1 if x > 0 else -1; s = 2.5 + .3 * (i * 7 % 3); T = rot('y', 180 + 32 * k); o = np.array([x, -10 - 9 * ((i * 5) % 3) + (0 if abs(x) > 130 else -9), 0.]); coat = ('suit', 'plume', 'slate', 'bake')[i % 4]; c.hull(o + (0, 0, 0), drum(34, 15, 16, 9.4), coat); c.blob(o + (0, 32, 0), (11.4, 6, 8), coat, new=False); c.blob(o + (0, 45, 0), (8, 8.6, 8), 'face'); c.blob(o + (0, 47, 2), (8.6, 7, 7.4), ('bake', 'steam', 'black', 'butter')[i % 4]); hat(c, o + (0, 50.4, 0), (1, 0, 2, 1, 3, 0, 1, 5)[i], HATS[(i * 3) % 7], 2.5, R=T, band='cream')
        if i in (1, 6): paper(c, o + (13 * k, 24, 9), rot('y', 20 * k), 2.4)
    img = c.finish(low.SEA, front=1)[0].astype(float) / 255; img = np.kron(img, np.ones((2, 2, 1))); y = np.linspace(0, 1, img.shape[0])[:, None]; img[..., :3] *= (.80 - .22 * y)[..., None] * (C('d8d0f0') / 1.); a = img[..., 3]; save('serious_drift', clamp(img[..., :3]), a, scale=2, quant=5, colours=64)


def lines():
    """The other road of the lanes: hats on lines between the houses. They hang above the fight and leave room for the names of both moves."""
    w, h = 360, 80; c = Canvas(w, h, w / 2, h, yaw=0, pitch=-4); g = np.random.default_rng(8)
    for j, (y0, y1, sag, at) in enumerate(((-2, -5, 12, (-168, -134, 122, 170)), (-24, 6, 16, (-172, -146, -120, 0)), (6, -30, 14, (120, 140, 160, 178)))):
        y = lambda x: y0 + (y1 - y0) * (x + 184) / 368 - sag * (1 - (x / 184) ** 2); c.tube([(x, y(x), -6. * j) for x in np.linspace(-184, 184, 93)], [.6], 'cream')
        for i, x in enumerate(at):                                                                             # pegged at the crown, and they dry after thirty years in a box
            k = (0, 1, 5, 0, 2, 4, 1)[(i + 2 * j) % 7]; s = 2.1 if j else 1.7; T = rot('z', g.normal(0, 7)) @ rot('x', -16); q = np.array([x, y(x) - 7.6 * s * (1 if k == 0 else .72), 4 - 6. * j]); hat(c, q, k, HATS[(i * 3 + j) % 7], s, R=T, band='cream'); [c.tube([(x + d, y(x) + 1.4, 6), (x + d, y(x) - 2.4, 6)], [.7], 'butter') for d in (-1.6, 1.6)]
    img = np.kron(c.finish(low.SEA, front=1)[0].astype(float) / 255, np.ones((2, 2, 1))); img[..., :3] *= C('f0dcf0'); save('hats_drift', clamp(img[..., :3]), img[..., 3], scale=2, quant=5, colours=64)


def ground(place):
    keep = low.PLACES[place]; low.PLACES[place] = (*keep[:2], dict(serious='9c98a4', hats='7c6c90')[place], *keep[3:]); low.ground(place); low.PLACES[place] = keep


def cloud():
    """The laugh while it is still a cloud. It belongs to the sky: pale, without a line around it, and small."""
    import oldlaugh
    from scipy.ndimage import gaussian_filter
    im = oldlaugh.draw(oldlaugh.frames()['cloud'][1])[0].astype(np.float32) / 255; a = im[..., 3] > .5; edge = a & (im[..., :3] @ np.array([.3, .59, .11], np.float32) < .42); col = im[..., :3] * .45 + np.array(hexc('f0e4fc')) / 255 * .55; inside = (a & ~edge).astype(np.float32)
    col[edge] = (gaussian_filter(col * inside[..., None], (1.2, 1.2, 0)) / (gaussian_filter(inside, 1.2)[..., None] + 1e-3) * .86)[edge]; ys, xs = np.nonzero(a); out = np.dstack([col, a * .8])[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    Image.fromarray((np.clip(out, 0, 1) * 255).round().astype(np.uint8)).save(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'hats_cloud.png'), optimize=True)


if __name__ == '__main__':
    a = sys.argv[1:]
    for p in [x for x in a if x in ('serious', 'hats')] or ('serious', 'hats'):
        for t in [x for x in a if x not in ('serious', 'hats')] or ['far', 'mid', 'ground', 'near', 'rays', 'drift'] + ['cloud'] * (p == 'hats'):
            if t == 'far': dict(serious=far_serious, hats=far_hats)[p]()
            elif t == 'cloud': cloud()
            elif t == 'drift': dict(serious=crowd, hats=lines)[p]()
            elif t == 'ground': ground(p)
            else: getattr(low, t)(p)
