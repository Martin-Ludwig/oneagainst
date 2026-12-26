"""Designs for a new hero. One rig for all: it takes the poses of art/hero.py and fits them to another build.

A design is a build (how long, how wide), its colours, and what is drawn on top: clothes, cloth and head.
"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import hero
from raster import Canvas, ik, rot, hexc, lerp

W, H, OX, OY = 176, 128, 78, 12
R = lambda *c: [hexc(x) for x in c]
V = lambda *v: np.array(v, float)
INK, WHITE = hexc('241430'), hexc('ffffff')
RED = (R('56102c', '8c1a34', 'c62c38', 'ec5240', 'ff9660'), .2)
STEEL = hero.MATS['steel']; BRASS = hero.MATS['trim']; GRIP = hero.MATS['grip']; BOOT = hero.MATS['boot']
FAIR = (R('7a3f3c', 'b56a50', 'e09a6c', 'f6c796', 'ffe9c4'), .2, .12)

BUILD = dict(leg=9, thigh=4.1, shin=3.3, foot=1., hip=3.3, torso=16, waist=(4.9, 4.9), chest=(5.3, 5.3), chest_y=.72, sho=6.2, sho_y=13.2, arm=7.6,
             upper=3.4, fore=2.7, fist=2.7, neck=0, stance=1., lean=0, stoop=0, head_x=1.0, head_y=9.6, blade=1.)


class Rig:
    """The body of one design in one pose. Clothes and head are drawn in its coordinates."""

    def __init__(s, c, p, b):
        s.c, s.p, s.b = c, p, b
        k = b['leg'] / 9
        pel = V(*p['pelvis']); s.pel = V(pel[0], (pel[1] - 3.6) * k + 3.6, pel[2])
        lean = p['lean'] + b['lean']; s.lean = lean
        s.T = rot('z', -lean); s.Tw = s.T @ rot('y', p['twist'])
        s.U = rot('z', -b['stoop']) @ s.T                       # the upper back, bent further than the lower
        old = V(*p['pelvis']); To = rot('z', -p['lean']) @ rot('y', p['twist'])
        s.bob = p['bob']
        s.neck = s.at((.8, b['torso'] + s.bob, 0)) + s.U @ V(0, b['neck'], 0)
        s.hands, s.sh = {}, {}
        for side, name in ((-1, 'handL'), (1, 'handR')):
            was = old + To @ V(.1, 13.2, 6.2 * side)
            sh = s.at((.1, b['sho_y'] + s.bob, b['sho'] * side))
            s.sh[side] = sh; s.hands[side] = sh + (V(*p[name]) + V(0, s.bob * .6, 0) - was) * (b['arm'] / 7.6)

    def at(s, v): return s.pel + s.Tw @ V(*v)

    def legs(s, mat, boot, cuff=None, high=.28, shin=None):
        c, p, b = s.c, s.p, s.b
        for foot, side, toe in ((p['footL'], -1, p['toeL']), (p['footR'], 1, p['toeR'])):
            f = V(*foot) * (b['stance'], b['leg'] / 9, 1); F = rot('z', toe); q = b['foot']
            hip = s.pel + V(0, -.5, b['hip'] * side)
            ankle = f + F @ V(-.8, 3.6, 0)
            knee, ankle = ik(hip, ankle, b['leg'], b['leg'], (1, .15, .12 * side))
            c.tube([hip, knee, lerp(knee, ankle, .5)], [b['thigh'], b['shin'], b['shin'] * .88], mat)
            if shin: c.tube([lerp(knee, ankle, .4), ankle], [b['shin'] * .84, b['shin'] * .7], shin)
            c.tube([lerp(knee, ankle, high), ankle], [b['shin'] * 1.1, b['shin'] * .94], boot)
            base = ankle - F @ V(-.8, 3.6, 0)
            c.tube([base + F @ V(-1.4, 2.3, 0), base + F @ V(3.8 * q, 1.9, 0)], [2.5, 2.1 + .4 * (q - 1)], boot, new=False)
            if cuff: c.tube([lerp(knee, ankle, high - .02), lerp(knee, ankle, high + .06)], [b['shin'] * 1.24] * 2, cuff)

    def trunk(s, mat, belt='grip', buckle='trim'):
        c, b = s.c, s.b; t = b['torso'] / 16; (w, wz), (ch, cz) = b['waist'], b['chest']
        for k in np.linspace(0, 1, 9):
            u = k ** .8; c.blob(s.at((.4 * k, (1.5 + 10.5 * k) * t + s.bob * k, 0)), (lerp(w, ch, u), 3.0, lerp(wz, cz, u)), mat, R=s.Tw, new=k == 0)
        c.blob(s.at((.2, b['sho_y'] - .7 + s.bob, 0)), (ch * .88, 3.6 * t, b['sho'] + .5), mat, R=s.Tw, new=False)
        if belt: c.blob(s.at((0, 2.4, 0)), (w + .6, 1.5, wz + .6), belt, R=s.Tw)
        if buckle: c.blob(s.at((w + .3, 2.4, 1.2)), (1.1, 1.6, 1.5), buckle, R=s.Tw)

    def arm(s, side, sleeve, fore, fist, cuff=None, roll=.35, wrap=.45):
        c, p, b = s.c, s.p, s.b
        el, hand = ik(s.sh[side], s.hands[side], b['arm'], b['arm'], p['elbowR' if side > 0 else 'elbowL'])
        s.hands[side] = hand; u, f = b['upper'], b['fore']
        c.tube([s.sh[side], el, lerp(el, hand, roll)], [u, u * .84, u * .84], sleeve)
        c.tube([lerp(el, hand, wrap), lerp(el, hand, .92)], [f * 1.04, f * .92], fore)
        if cuff: c.tube([lerp(el, hand, roll - .04), lerp(el, hand, roll + .14)], [u * .97] * 2, cuff)
        c.blob(hand, b['fist'], fist)
        return hand

    def skirt(s, mat, hem, length=9., wide=7.4, inner=None, tail=0.):
        """The lower part of a coat, open in front. tail: how far it reaches further down at the back."""
        c, fl = s.c, s.p['flare']; w = s.b['waist'][0]; n = 9 + int(tail / 1.4)
        for j, k in enumerate(np.linspace(0, 1, n)):
            r = lerp(w, wide + 1.6 * fl, k)
            c.blob(s.pel + V(-1.0 * k - 2.6 * k * fl - tail * .22 * k, 2.0 - length * k + 1.2 * k * fl, 0), (r * (1 - .03 * tail * k), 1.7, r * .92), hem if j == n - 1 else mat, new=j in (0, n - 1))
        if inner: c.poly([s.pel + V(*v) for v in ((w + .3, 1, 1.4), (wide + 1.4, -length + .4, 4.2), (wide + 1.7, -length + .4, -1.4), (w + .5, 1, -.6))], inner, normal=(.2, -.2, .3))

    def sword(s, prof=((4, 2.0), (10, 2.7), (18, 3.6), (24, 3.1), (31, 0)), curve=0.):
        c = s.c; hr = s.hands[1]; k = s.b['blade']; yaw, el, roll = s.p['blade']
        B = rot('z', el) @ rot('y', -yaw * .4) @ rot('x', roll); q = lambda v: hr + B @ (V(*v) * k)
        c.tube([q((-4.5, 0, 0)), q((2.2, 0, 0))], [1.2], 'grip'); c.blob(q((-5.2, 0, 0)), 1.6, 'trim')
        c.tube([q((2.6, 4.4, 0)), q((3.4, 0, 0)), q((2.6, -4.4, 0))], [1.2, 1.7, 1.2], 'trim')
        y = lambda x: curve * (x / 31) ** 2
        for side, n in ((1, (.35, .75, .5)), (-1, (.1, .1, .9))):
            c.new()
            for (x0, r0), (x1, r1) in zip(prof, prof[1:]):
                c.poly([q((x0, y(x0), .5)), q((x1, y(x1), .5)), q((x1, y(x1) + side * r1, 0)), q((x0, y(x0) + side * r0, 0))], 'steel', normal=V(*n), new=False)

    def tails(s, ends, start, mat='scarf'):
        w = s.p['wind']
        for ln, dr, zz, ph, radii in ends:
            pts = []
            for t in np.linspace(0, 1, 16):
                wave = np.sin(ph + w * 2 * np.pi - t * 5.2) * 2.7 * t * min(1.6, ln / 26)
                pts.append(start + V(-ln * t, dr * t * t + wave + 1.5 * np.sin(t * 3.1), zz * t))
            s.c.tube(pts, radii, mat)

    def skull(s, k=1.):
        """Returns the way from head coordinates to the figure. k makes the head larger."""
        b, p = s.b, s.p; s.Hd = rot('z', -s.lean * .35 - p['nod'])
        s.hc = s.neck + V(p['head'][0] + b['head_x'], b['head_y'] + p['head'][1], 0)
        return lambda v: s.hc + s.Hd @ (V(*v) * k)

    def lock(s, h, pts, radii, mat='hair', new=True): s.c.tube([h(v) for v in pts], radii, mat, new=new)

    def eyes(s, e1, e2, brow=None, tall=4, sleepy=False):
        c, eyes = s.c, s.p['eyes']
        for e in (e1, e2):
            if eyes == 'shut': c.dot(e, 3, 1, INK, dy=1); continue
            fierce = eyes == 'fierce' or sleepy
            c.dot(e, 2, tall - 1 if fierce else tall, INK, dy=1 if fierce else 0); c.dot(e, 1, 1, WHITE, dy=0 if fierce else -1)
            if sleepy and eyes != 'fierce': c.dot(e, 3, 1, brow, dy=-1)
            elif brow and fierce: c.dot(e, 3, 1, brow, dy=-2)


# ---------------------------------------------------------------- 1: shoulders like a door

def bull(s):
    s.tails(((24, -8, 2, 0, [2.6, 3.4, 3.8, 3.8, 3.2, 1.6]), (17, -15, -4, 1.7, [2.4, 3.0, 3.4, 3.2, 1.4])), s.at((-8, 18, 3)))
    s.legs('pants', 'boot', 'grip', high=.42)
    s.trunk('shirt', belt='sash', buckle=None)
    s.arm(-1, 'skin', 'tape', 'tape', roll=.5, wrap=.55); s.arm(1, 'skin', 'tape', 'tape', roll=.5, wrap=.55)
    for side in (-1, 1): s.c.blob(s.sh[side] + s.Tw @ V(0, .8, .4 * side), (6.8, 6.2, 5.6), 'skin', R=s.Tw)
    s.sword()
    c = s.c
    c.blob(s.at((.8, 18.6, 0)), (8.6, 3.2, 9.6), 'scarf', R=s.T); c.blob(s.at((3.0, 20.4, 0)), (6.0, 2.2, 6.6), 'scarf', R=s.T)
    h = s.skull(); Hd = s.Hd
    c.blob(h((0, .6, 0)), (6.6, 6.6, 6.2), 'skin', R=Hd)
    c.blob(h((2.2, -3.2, 0)), (6.0, 4.0, 6.0), 'skin', R=Hd, new=False)               # jaw
    c.tube([h((6.2, .8, 1.0)), h((8.0, -.9, 1.6)), h((7.4, -2.0, 1.0))], [1.3, 1.7, 1.5], 'skin')     # a nose broken twice
    c.blob(h((-1.6, -.6, 6.0)), (1.8, 2.2, 1.4), 'skin', R=Hd)
    c.blob(h((-2.4, 4.0, 0)), (6.2, 4.2, 6.4), 'hair', R=Hd); c.blob(h((-4.6, .4, 0)), (3.0, 4.6, 5.8), 'hair', R=Hd, new=False)
    s.lock(h, ((-1.6, -2.6, 5.6), (1.6, -5.6, 5.4), (5.0, -6.6, 3.6)), [1.3, 1.8, 1.6])  # a beard along the jaw
    c.blob(h((-3.8, 8.6, 0)), (2.0, 1.6, 2.0), 'scarf', R=Hd)
    s.lock(h, ((-3.8, 9.4, 0), (-4.6, 13.0, 0), (-7.6, 14.2, 0)), [2.6, 3.2, 1.6])     # knot
    s.eyes(h((6.0, 1.2, 3.4)), h((7.0, 1.2, -2.6)), hexc('30243c'), tall=3)


# ---------------------------------------------------------------- 2: a heron in a coat

def heron(s):
    s.tails(((46, -6, 2, 0, [1.8, 2.2, 2.6, 2.8, 2.8, 2.6, 1.2]), (34, -20, -3, 1.7, [1.8, 2.2, 2.6, 2.8, 2.4, 1.0])), s.neck + V(-3.0, -1.6, 2.0))
    s.legs('pants', 'boot', None, high=.55)
    s.skirt('coat', 'trim', length=15, wide=7.0, inner='pants', tail=4)
    s.trunk('coat')
    for y in (6, 9.4, 12.8): s.c.blob(s.at((s.b['chest'][0] + .2, y, 1.6)), .85, 'trim')
    s.arm(-1, 'coat', 'grip', 'skin', 'trim', roll=.62, wrap=.7); s.arm(1, 'coat', 'grip', 'skin', 'trim', roll=.62, wrap=.7)
    s.sword(((4, 1.3), (16, 1.6), (30, 1.4), (39, 0)))
    c = s.c
    c.tube([s.at((.4, s.b['torso'] - 2, 0)), s.neck + V(.6, 1.5, 0)], [2.9, 2.6], 'skin')
    for i, y in enumerate((-6.0, -3.4, -.8, 1.8, 4.0)): c.blob(s.neck + s.U @ V(.3 + .2 * i, y, 0), (4.8 - .25 * i, 1.9, 5.0 - .25 * i), 'scarf', R=s.U @ rot('z', (-8, 7, -5, 8, -4)[i]))
    h = s.skull(); Hd = s.Hd
    c.blob(h((0, 1.0, 0)), (5.8, 7.4, 5.8), 'skin', R=Hd); c.blob(h((1.6, -4.0, 0)), (4.6, 4.6, 4.4), 'skin', R=Hd, new=False)
    c.tube([h((5.0, 2.4, .2)), h((9.4, 1.0, .3)), h((12.0, -2.6, .3)), h((7.6, -2.8, .3))], [1.1, 1.6, 1.7, 1.2], 'skin')   # the nose
    c.blob(h((-1.0, -.8, 5.6)), (1.6, 2.6, 1.1), 'skin', R=Hd)
    c.blob(h((-1.6, 4.4, 0)), (6.4, 5.4, 6.4), 'hair', R=Hd); c.blob(h((-3.4, 0, 0)), (4.0, 6.0, 5.8), 'hair', R=Hd, new=False)
    s.lock(h, ((-4, 7.6, 0), (-9.0, 9.0, 0), (-13.5, 6.8, .4), (-16.5, 8.4, .4)), [3.0, 2.6, 1.8, .5])                    # crest at the back
    s.lock(h, ((-5, 3.4, 1), (-9.4, 3.0, 1), (-12.6, .6, 1)), [2.6, 2.0, .5])
    s.lock(h, ((3.2, 7.8, 2), (6.4, 6.6, 3.4), (6.8, 3.6, 4.2)), [1.8, 1.4, .5])
    e = h((4.8, 1.4, 3.6)); s.eyes(e, e, hexc('443c64'), tall=4, sleepy=True)


# ---------------------------------------------------------------- 3: a thundercloud on short legs

def cloud(s):
    s.tails(((25, -4, 2, 0, [2.0, 2.8, 3.2, 3.0, 2.2, 1.0]), (18, -12, -3, 1.7, [2.0, 2.6, 2.8, 2.2, 1.0])), s.at((-4, 12.6, 2.4)))
    s.legs('pants', 'boot', None, high=.74, shin='skin')
    s.trunk('shirt', belt='trim', buckle=None)
    s.c.tube([s.at((5.0, 3.4, .8)), s.at((5.3, 7.5, .8)), s.at((4.6, 11, .8))], [.9], 'line')
    s.arm(-1, 'shirt', 'skin', 'skin', 'line', roll=.12, wrap=.2); s.arm(1, 'shirt', 'skin', 'tape', 'line', roll=.12, wrap=.2)
    s.sword(((4, 2.2), (10, 3.2), (17, 4.2), (22, 4.0), (26, 2.6), (29, 0)))
    c = s.c
    c.blob(s.neck + s.T @ V(.3, .2, 0), (6.0, 2.5, 6.2), 'scarf', R=s.T); c.blob(s.neck + s.T @ V(1.0, 2.0, 0), (5.0, 1.9, 5.2), 'scarf', R=s.T)
    h = s.skull(); Hd = s.Hd
    c.blob(h((2.4, .4, 0)), (7.0, 7.0, 7.2), 'skin', R=Hd); c.blob(h((3.0, -2.8, 0)), (5.2, 4.2, 5.2), 'skin', R=Hd, new=False)
    c.blob(h((8.6, -1.2, .4)), (1.5, 1.4, 1.9), 'skin', R=Hd)
    w = np.sin(s.p['wind'] * 2 * np.pi) * .5
    puffs = [(-4, 7, 0, 10.5), (1.6, 11.2, 1.0, 6.4), (-3, 15, 1, 7.4), (-11, 12, 1, 7.4), (-15, 4.4, 1, 7.0), (-12, -3.4, 1.6, 6.4), (-5.6, 1.4, 4.4, 6.0), (3.0, 8.6, -4, 5.0)]
    for i, (x, y, z, r) in enumerate(puffs): c.blob(h((x - w * (y > 8), y, z)), r, 'hair', new=i in (0, 1, 3, 5, 6))
    s.lock(h, ((5.4, 9.0, 5.6), (1.0, 14.6, 7.4), (-3.4, 12.0, 9.4), (-8.0, 15.0, 8.4), (-11.6, 9.4, 9.0), (-17.4, 10.4, 6.4)), [1.2, 1.8, 1.7, 1.7, 1.4, .5], 'flash')      # the white streak
    c.blob(h((-.8, -2.6, 6.6)), (1.5, 2.0, 1.1), 'skin', R=Hd); c.blob(h((-.8, -5.4, 7.0)), 1.0, 'trim')
    s.eyes(h((7.8, .8, 4.2)), h((9.2, .8, -2.6)), hexc('2a1420'), tall=5)
    if s.p['eyes'] != 'shut': c.dot(h((8.0, -4.0, 1.8)), 5, 2, WHITE); c.dot(h((8.0, -4.0, 1.8)), 1, 2, INK)


# ---------------------------------------------------------------- 4: the bow wave

def wave(s):
    s.tails(((29, -2, 2, 0, [2.2, 2.8, 3.4, 3.4, 2.6, 1.0]), (21, -12, -3, 1.7, [2.0, 2.6, 3.0, 2.4, 1.0])), s.at((-4.4, 15, 2.4)))
    s.legs('pants', 'boot', None, high=.6)
    s.trunk('shirt', belt='pants', buckle=None)
    c = s.c
    for y in (4.2, 5.8): c.blob(s.at((0, y, 0)), (s.b['waist'][0] + .7, 1.4, s.b['waist'][1] + .7), 'pants', R=s.Tw, new=False)     # worn high
    for z in (3.8, -3.0): c.tube([s.at((4.8, 6, z)), s.at((6.4, 10.4, z)), s.at((4.6, 14.6, z)), s.at((0, 16.6, z * 1.2))], [.8], 'pants')      # braces
    s.arm(-1, 'shirt', 'skin', 'skin', 'shirt', roll=.1, wrap=.12); s.arm(1, 'shirt', 'skin', 'grip', 'shirt', roll=.1, wrap=.12)
    s.sword(((4, 2.2), (12, 2.6), (22, 3.4), (28, 2.2), (32, 0)), curve=4)
    c.blob(s.neck + s.T @ V(.2, .2, 0), (6.2, 2.7, 6.4), 'scarf', R=s.T); c.blob(s.neck + s.T @ V(.6, 2.2, 0), (5.2, 2.0, 5.4), 'scarf', R=s.T)
    h = s.skull(); Hd = s.Hd
    c.blob(h((0, .4, 0)), (7.0, 7.0, 6.8), 'skin', R=Hd)
    c.tube([h((1.4, -3.4, 0)), h((6.6, -5.0, 0))], [4.8, 3.8], 'skin', new=False)     # the chin
    c.blob(h((8.0, -.8, .4)), (1.5, 1.5, 1.4), 'skin', R=Hd); c.blob(h((-1.8, -.8, 6.4)), (1.6, 2.2, 1.1), 'skin', R=Hd)
    c.blob(h((-2.4, 3.0, 0)), (7.0, 6.2, 7.2), 'hair', R=Hd); c.blob(h((-4.2, -1.2, 0)), (4.6, 5.0, 6.4), 'hair', R=Hd, new=False)
    s.lock(h, ((-7, 5.4, 0), (-3, 10.6, 0), (4, 13.0, 0), (11.5, 13.2, 0), (15.6, 9.8, 0), (13.4, 6.6, 0)), [3.4, 5.6, 6.0, 4.6, 3.0, 1.2])
    s.lock(h, ((-6, 7.6, 3.6), (0, 12.2, 4.6), (7, 14.6, 4.2), (13, 14.4, 3.2)), [.9, 1.6, 1.6, .7], 'crest')
    s.lock(h, ((13.0, 15.0, 1), (17.6, 11.6, 1), (16.4, 7.2, 1), (12.8, 6.0, 1)), [1.8, 2.4, 2.2, .8], 'crest')
    s.lock(h, ((-8, 1, 0), (-11.5, 0, 0), (-13.5, 2, 0)), [3.0, 2.0, .5])
    s.eyes(h((6.8, .4, 3.2)), h((7.0, .4, -2.4)), None, tall=4)
    if s.p['eyes'] != 'shut': c.dot(h((7.0, 3.4, 3.2)), 5, 2, hexc('1c2448')); c.dot(h((7.2, 3.4, -2.6)), 3, 2, hexc('1c2448'))


# ---------------------------------------------------------------- 5: the old fencing master

def master(s):
    c = s.c; h = s.skull(); w = s.p['wind']
    pts = [h((-6, 3, 0)), h((-10, .5, 0))]                                             # the plait, down to the knees
    for t in np.linspace(.12, 1, 10): pts.append(h((-10, .5, 0)) + V(-13 * t ** .7 - 3 * t * np.sin(w * 2 * np.pi - 3 * t), -40 * t + 7 * t * t, 1))
    for i, (a, b) in enumerate(zip(pts, pts[1:])): c.blob(lerp(a, b, .5), 3.7 - .13 * i, 'hair', new=i % 2 == 0)
    c.blob(pts[-1], 1.8, 'trim'); c.tube([pts[-1], pts[-1] + V(-2.5, -3.5, 0)], [2.2, .5], 'hair')
    s.tails(((21, -9, 2, 0, [2.4, 3.2, 3.6, 3.2, 1.4]), (15, -15, -3, 1.7, [2.2, 2.8, 3.0, 1.2])), s.at((-5, 13.6, 2.4)))
    s.legs('pants', 'boot', 'boot', high=.06)
    s.skirt('coat', 'trim', length=11, wide=8.6, inner='pants', tail=2)
    s.trunk('coat', belt='scarf', buckle='trim')
    for y in (6.4, 9.6): c.tube([s.at((s.b['chest'][0] + .3, y, 3.4)), s.at((s.b['chest'][0] + .7, y, -1.0))], [.7], 'trim')
    s.arm(-1, 'coat', 'coat', 'skin', 'trim', roll=.66, wrap=.7); s.arm(1, 'coat', 'coat', 'grip', 'trim', roll=.66, wrap=.7)
    s.sword(((4, 1.2), (20, 1.3), (32, .9), (37, 0)))
    c.blob(s.neck + s.U @ V(-.8, -1.0, 0), (7.4, 3.2, 8.0), 'scarf', R=s.U); c.blob(s.neck + s.U @ V(.8, 1.4, 0), (5.6, 2.2, 5.8), 'scarf', R=s.U)
    Hd = s.Hd
    c.blob(h((0, .2, 0)), (7.0, 7.2, 6.8), 'skin', R=Hd); c.blob(h((2.0, -3.4, 0)), (5.0, 4.0, 5.0), 'skin', R=Hd, new=False)
    c.tube([h((6.4, 1.2, .4)), h((9.4, -.6, .5)), h((9.6, -2.4, .5))], [1.2, 1.9, 1.7], 'skin')
    c.blob(h((-1.6, -.8, 6.4)), (1.8, 2.8, 1.2), 'skin', R=Hd)
    c.blob(h((-3.4, 2.4, 0)), (6.4, 6.4, 7.0), 'hair', R=Hd); c.blob(h((-1.4, 5.2, 0)), (6.2, 3.6, 6.2), 'hair', R=Hd, new=False)
    s.lock(h, ((-.4, 1.4, 6.6), (.6, -3.0, 7.0), (-1.0, -7.4, 7.4), (-4.0, -9.4, 7.6)), [1.6, 2.4, 2.0, .5])                  # whiskers
    s.lock(h, ((5.6, 4.0, 4.4), (8.2, 4.6, 3.4), (9.6, 6.6, 3.4)), [1.5, 1.3, .4]); s.lock(h, ((6.2, 4.0, -3.4), (8.6, 4.8, -3.0), (10.4, 6.6, -3.0)), [1.4, 1.2, .4])
    s.eyes(h((6.8, .4, 3.4)), h((7.0, .4, -2.4)), None, tall=3)


SKINS = dict(tan=(R('5c2c30', '94503e', 'c88254', 'eab27a', 'fbdca8'), .2, .12), dark=(R('3a1a24', '64303a', '935043', 'c8835c', 'f0ba8c'), .3, .24), pale=(R('74424a', 'b07468', 'dca588', 'f4cfae', 'fff0dc'), .2, .12))
DESIGNS = dict(
    bull=(bull, dict(size=1.16, leg=7.4, thigh=4.4, hip=3.8, torso=20, waist=(5.4, 5.6), chest=(9.4, 11.4), sho=12.4, sho_y=16.4, arm=11.2, upper=5.4, fore=5.2, fist=5.0, stance=1.1, head_x=4.4, head_y=6.8, lean=4, blade=.86), {
        'skin': SKINS['tan'], 'hair': (R('1c1428', '30243c', '4c3c54', '746078', 'a898a4'), .5), 'shirt': (R('4c4458', '887c84', 'c4b8a8', 'ece0c8', 'fffaec'), .1),
        'pants': (R('161c40', '243666', '34568f', '4f84ba', '94c8e2'), .2), 'sash': BRASS, 'tape': (R('6c5c60', 'a89890', 'dccfb8', 'f8f0dc', 'ffffff'), .1, .06)}),
    heron=(heron, dict(leg=13, thigh=3.1, shin=2.6, hip=2.6, foot=1.25, torso=17, waist=(3.9, 3.9), chest=(4.4, 4.6), sho=5.0, sho_y=14.4, arm=10.6, upper=2.6, fore=2.0, fist=2.5, neck=6.4, stance=1.1, stoop=10, lean=2, head_x=1.8, head_y=9.6), {
        'skin': SKINS['pale'], 'hair': (R('18142c', '2a2444', '443c64', '6c6490', 'a8a4c4'), .6), 'coat': (R('5c3418', '94602a', 'cc9438', 'ecc456', 'fcec9c'), .15),
        'trim': (R('4c2418', '84482c', 'b87440', 'e0a868', 'fcdca4'), .3), 'pants': (R('28243c', '443c58', '685c78', '948aa0', 'c8c0cc'), .1)}),
    cloud=(cloud, dict(leg=7.8, thigh=4.4, shin=3.4, hip=3.4, foot=1.35, torso=13.4, waist=(5.0, 5.0), chest=(5.2, 5.4), sho=5.9, sho_y=11.0, arm=7.0, upper=3.3, fore=2.5, fist=2.9, stance=1.15, head_x=1.2, head_y=8.6, blade=1.0), {
        'skin': SKINS['dark'], 'hair': (R('1e1024', '3a1c34', '5c2c40', '8a4448', 'c07058'), .2), 'flash': (R('a89cac', 'd8d0d4', 'f4f0ec', 'ffffff'), .3, .1),
        'shirt': (R('1a2454', '28458c', '3a74c4', '62a8e4', 'b4e0f8'), .2), 'line': (R('8c8494', 'c4bcc4', 'f0ece8', 'ffffff'), .1), 'pants': (R('5c5060', '94888c', 'ccc0b4', 'f0e8d4', 'fffdf0'), .1),
        'tape': (R('6c5c60', 'a89890', 'dccfb8', 'f8f0dc', 'ffffff'), .1, .06)}),
    wave=(wave, dict(leg=9.4, thigh=4.3, hip=3.2, torso=17, waist=(4.6, 4.6), chest=(6.2, 6.6), sho=7.2, sho_y=14.2, arm=8.0, upper=3.5, fore=3.3, fist=3.1, stance=1.1, lean=-9, head_x=.6, head_y=9.4), {
        'skin': FAIR, 'hair': (R('10183c', '1c3068', '2c5498', '4c88c8', '98ccec'), .5), 'crest': (R('8ca8c8', 'c8dcec', 'f0f8fc', 'ffffff'), .3, .12),
        'shirt': (R('584c60', '94888c', 'd0c4b4', 'f4ead4', 'ffffff'), .1), 'pants': (R('3c2420', '643c2c', '946040', 'c48c5c', 'ecc490'), .1)}),
    master=(master, dict(leg=9.6, thigh=3.5, shin=3.2, hip=2.9, torso=15, waist=(4.8, 4.8), chest=(5.0, 5.2), sho=5.8, sho_y=12.4, arm=8.2, upper=3.0, fore=2.4, fist=2.6, stoop=24, lean=10, stance=.95, head_x=4.6, head_y=6.8), {
        'skin': SKINS['pale'], 'hair': (R('60607c', '9898b0', 'd0d0dc', 'f4f4f8', 'ffffff'), .3, .08), 'coat': (R('241c44', '3c3068', '5c5094', '887cc0', 'c4bcec'), .2),
        'pants': (R('584c60', '94888c', 'd0c4b4', 'f4ead4', 'ffffff'), .1)}),
)


def draw(p, kind):
    fn, build, mats = DESIGNS[kind]
    c = Canvas(W, H, OX, OY, yaw=30, pitch=8); c.world = np.eye(3) * build.get('size', 1); c.stretched = True; fn(Rig(c, p, BUILD | build))
    img, twin = c.finish(dict(scarf=RED, steel=STEEL, trim=BRASS, grip=GRIP, boot=BOOT) | mats, front=1)
    return img, twin, {}


if __name__ == '__main__':  # champions.py <out.png> [scale]: every design in a few poses
    from concurrent.futures import ProcessPoolExecutor
    from PIL import Image
    F = hero.frames(); k = int((sys.argv + ['3'])[2]); show = [F['idle'][0], F['wind'][3], F['slash'][1], F['kick'][0], F['raise'][3], F['down'][1]]
    with ProcessPoolExecutor(4) as ex: jobs = {n: [ex.submit(draw, p, n) for p in show] for n in DESIGNS}
    sheet = Image.new('RGBA', (len(show) * W * k, len(jobs) * H * k), (92, 78, 88, 255))
    for y, row in enumerate(jobs.values()):
        for x, j in enumerate(row): sheet.alpha_composite(Image.fromarray(j.result()[0]).resize((W * k, H * k), 0), (x * W * k, y * H * k))
    sheet.save(sys.argv[1])
