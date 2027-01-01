"""One body for the two heroes: it takes the poses of art/champion.py and fits them to another build.

A build says how long and how wide somebody is. Clothes, head and weapons are drawn on top in the coordinates of the Rig.
"""
import numpy as np
import champion
from champion import pose
from raster import Canvas, ik, rot, hexc, lerp

W, H, OX, OY = 176, 128, 78, 12
SIZE = (W, H, OX, OY)
R = lambda *c: [hexc(x) for x in c]
V = lambda *v: np.array(v, float)
INK, WHITE = hexc('1c1028'), hexc('ffffff')
SIZE_UP = 1.1   # both are a little larger than the moves were made for
BEHIND = .9     # and whoever stands behind the other one a little smaller, see drawMate in pair.go
MATS = dict(scarf=(R('56102c', '8c1a34', 'c62c38', 'ec5240', 'ff9660'), .2), steel=champion.MATS['steel'], trim=champion.MATS['trim'], grip=champion.MATS['grip'], boot=champion.MATS['boot'],
            iron=(R('2c3048', '505a78', '8490a8', 'bcc8d4', 'f4fafc'), .7))

def mix(a, b, t):
    """The pose between two. What only one of them says gets lost."""
    return champion.mix({k: v for k, v in a.items() if k in b}, b, t)


def behind(frames):
    """The same as seen a step further away."""
    return [f | dict(small=BEHIND) for f in frames]


BUILD = dict(leg=9, thigh=4.1, shin=3.3, foot=1., hip=3.3, torso=16, waist=(4.9, 4.9), chest=(5.3, 5.3), chest_y=.72, sho=6.2, sho_y=13.2, arm=7.6,
             upper=3.4, fore=2.7, fist=2.7, neck=0, stance=1., lean=0, stoop=0, head_x=1.0, head_y=9.6, blade=1., size=1.)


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
        s.hands, s.sh, s.marks = {}, {}, []
        for side, name in ((-1, 'handL'), (1, 'handR')):
            was = old + To @ V(.1, 13.2, 6.2 * side)
            sh = s.at((.1, b['sho_y'] + s.bob, b['sho'] * side))
            s.sh[side] = sh; s.hands[side] = sh + (V(*p[name]) + V(0, s.bob * .6, 0) - was) * (b['arm'] / 7.6)

    def at(s, v): return s.pel + s.Tw @ V(*v)

    def line(s, a, b, color):
        """One pixel wide from a to b, as far as nothing lies in front of it. Lines are drawn last."""
        n = max(int(np.linalg.norm(s.c.view(b) - s.c.view(a)) * 1.5), 1); s.marks += [(lerp(a, b, i / n), color) for i in range(n + 1)]

    def draw_lines(s):
        F, S = s.c.F, s.c.S
        for p, color in s.marks:
            x, y = s.c.project(p); X, Y = int(np.floor(x * F - (F - 1) / 2)), int(np.floor(y * F - (F - 1) / 2)); u, v = (int(x * S), int(y * S)) if F > 1 else (X * S + S // 2, Y * S + S // 2)
            if 0 <= X < W * F and 0 <= Y < H * F and 0 <= v < H * S and 0 <= u < W * S and s.c.z[v, u] < s.c.view(p)[2] + .8: s.c.dots.append((X, Y, F, F, color))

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

    def shorts(s, mat, skin, sock, boot, cuff=None):
        """The legs of a child: trousers down to the knee, a bare knee, socks of two heights and shoes. cuff: a plaster on one knee."""
        c, p, b = s.c, s.p, s.b
        for foot, side, toe, high in ((p['footL'], -1, p['toeL'], .5), (p['footR'], 1, p['toeR'], .74)):
            f = V(*foot) * (b['stance'], b['leg'] / 9, 1); F = rot('z', toe); hip = s.pel + V(0, -.5, b['hip'] * side); ankle = f + F @ V(-.8, 3.6, 0)
            knee, ankle = ik(hip, ankle, b['leg'], b['leg'], (1, .15, .12 * side))
            c.tube([hip, lerp(hip, knee, .5), lerp(hip, knee, .74)], [b['thigh'], b['thigh'] * 1.1, b['thigh'] * 1.16], mat); c.tube([lerp(hip, knee, .6), knee, ankle], [b['shin'] * .8, b['shin'] * .86, b['shin'] * .7], skin)
            c.tube([lerp(knee, ankle, high), ankle], [b['shin'] * .94, b['shin'] * .86], sock); c.tube([lerp(knee, ankle, high - .04), lerp(knee, ankle, high + .1)], [b['shin'] * 1.06] * 2, sock)
            if cuff and side > 0: q = knee + V(b['shin'] * .62, 0, b['shin'] * .5); c.blob(q, (1.1, 1.3, 1.5), cuff, R=rot('y', -40))
            base = ankle - F @ V(-.8, 3.6, 0); c.tube([base + F @ V(-1.4, 2.3, 0), base + F @ V(3.8 * b['foot'], 1.9, 0)], [2.7, 2.4 + .4 * (b['foot'] - 1)], boot)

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

    def tails(s, ends, start, mat='scarf'):
        w = s.p['wind']
        for ln, dr, zz, ph, radii in ends:
            pts = []
            for t in np.linspace(0, 1, 16):
                wave = np.sin(ph + w * 2 * np.pi - t * 5.2) * 2.7 * t * min(1.6, ln / 26)
                pts.append(start + V(-ln * t, dr * t * t + wave + 1.5 * np.sin(t * 3.1), zz * t))
            s.c.tube(pts, radii, mat)

    def train(s, ends, start, mat='scarf'):
        """Cloth that is too long for whoever wears it: it falls to the ground and is pulled along there."""
        w = s.p['wind'] * 2 * np.pi; fl = s.p['flare']
        for ln, zz, ph, radii in ends:
            pts = []
            for t in np.linspace(0, 1, 18):
                y = start[1] * (1 - min(t / .68, 1) ** (1.5 + fl)) + fl * 7 * t; pts.append(V(start[0] - ln * t ** 1.4 - 1.2 * np.sin(w - 5 * t + ph) * t, max(y + 1.2 * np.sin(w + ph - 6 * t) * t, radii[min(int(t * len(radii)), len(radii) - 1)] * .5), start[2] + zz * t))
            s.c.tube(pts, radii, mat)

    def skull(s, k=1.):
        """Returns the way from head coordinates to the figure. k makes the head larger."""
        b, p = s.b, s.p; s.Hd = rot('z', -s.lean * .35 - p['nod'])
        s.hc = s.neck + V(p['head'][0] + b['head_x'], b['head_y'] + p['head'][1], 0)
        return lambda v: s.hc + s.Hd @ (V(*v) * k)

    def face(s, e1, e2, tone, brow, lash=False):
        """Two eyes with white in them, looking to the front, and a brow over each."""
        look = s.p['eyes']
        for e, w in ((e1, 4), (e2, 2)):
            tall = 3 if look == 'fierce' else 5 if look != 'shut' else 1
            s.c.eye(e, w, tall, tone, brow, lift=2, lash=lash, shut=look == 'shut')

    def lock(s, h, pts, radii, mat='hair', new=True): s.c.tube([h(v) for v in pts], radii, mat, new=new)

    def eyes(s, e1, e2, brow=None, tall=4, sleepy=False):
        c, eyes = s.c, s.p['eyes']
        for e in (e1, e2):
            if eyes == 'shut': c.dot(e, 3, 1, INK, dy=1); continue
            fierce = eyes == 'fierce' or sleepy
            c.dot(e, 2, tall - 1 if fierce else tall, INK, dy=1 if fierce else 0); c.dot(e, 1, 1, WHITE, dy=0 if fierce else -1)
            if sleepy and eyes != 'fierce': c.dot(e, 3, 1, brow, dy=-1)
            elif brow and fierce: c.dot(e, 3, 1, brow, dy=-2)


stools = False                                                                       # see story.STOOLS
STOOL = {'stool': (R('4c2c28', '7c4c34', 'ac7448', 'd8a468', 'f4cc8c'), .15, .1)}


def sits(p):
    """Whether somebody sits as if on a chair."""
    return 8 < p['pelvis'][1] < 17 and max(p[f][1] for f in ('footR', 'footL')) < 4


def stool(c, x, y):
    """Something to sit on, with its top at y."""
    for a in (.5, 2.1, 3.7, 5.3): c.tube([(x + 5 * np.cos(a), y - 1.6, 5 * np.sin(a)), (x + 7.4 * np.cos(a), 0, 7.4 * np.sin(a))], [1.3, 1.1], 'stool')
    c.hull((x, y - 1.4, 0), [((np.cos(a), 0, np.sin(a)), 8) for a in np.arange(14) * .4488] + [((0, 1, 0), 1.4), ((0, -1, 0), 1.4)], 'stool')


def render(p, build, mats, dress):
    """dress draws somebody on the rig and sets where light gathers: hilt, tip and off."""
    b = BUILD | build; c = Canvas(W, H, OX, OY, yaw=30, pitch=8); c.world = np.eye(3) * SIZE_UP * b['size'] * p.get('small', 1.); c.stretched = True; s = Rig(c, p, b); dress(s); stools and sits(p) and stool(c, p['pelvis'][0], p['pelvis'][1] - 3); s.draw_lines()
    img, twin = c.finish(MATS | STOOL | mats, front=1, crisp=True)
    at = lambda v: (lambda q: [round(float(q[0] - OX), 1), round(float(q[1] - (H - OY)), 1)])(c.project(v))
    return img, twin, dict(hilt=at(s.hilt), tip=at(s.tip), off=at(s.off))
