"""The king whose name is to follow. He is the largest person in this story and the most patient one: he sits upright, because somebody could come.

On the rig of the heroes. His coat is a travelling rug with a fringe, his crown is folded from an old newspaper, and there is a daisy in his beard."""
import numpy as np
import rig
from picnic import PICNIC
from raster import bezier, hexc, rot
from rig import H, OX, OY, R, V, pose

BUILD = dict(leg=17, thigh=5.2, shin=4.2, foot=1.35, hip=5, torso=23, waist=(9, 9), chest=(8.4, 9), sho=9.4, sho_y=19.4, arm=12.4, upper=4.6, fore=3.8, fist=3.9, stance=1.2, lean=0, head_x=1.8, head_y=11.4)
MATS = {k: PICNIC[k] for k in ('crumb', 'grass', 'sun', 'white')} | dict(skin=(R('6c342c', 'a86450', 'dc9c78', 'f8ccA4'.lower(), 'ffe8cc'), .1, .3), beard=(R('8088a4', 'b8c0d0', 'e4e8ec', 'fcfcf8', 'ffffff'), .15, .06), rug=(R('1c3444', '2c5460', '4c8480', '84b49c', 'c4dcb4'), .05, .05), stripe=(R('7c5420', 'b88430', 'e4b44c', 'fcdc84'), .05, .06),
             knit=(R('4c3c5c', '746084', 'a08cac', 'ccbccc', 'ece0e4'), .05, .07), slipper=(R('2c2440', '4c3c5c', '746484', 'a090a8'), .1, .05), paper=(R('8c8478', 'bcb4a4', 'e4dccc', 'f8f4e8', 'ffffff'), .05, .1))
STAND = pose(lean=-1, pelvis=(0, 19.6, 0), handR=(3, 17, 13), handL=(5, 18, -10), footR=(-3, 0, 6), footL=(4, 0, -5.6), elbowR=(-1, -.2, .6), nod=0, wind=.2)
DOES = dict(stand={}, wait=dict(pelvis=(-3, 13.4, 0), lean=-3, nod=-3, footR=(7, 0, 5.6), footL=(8, 0, -5), handR=(7.6, 16.4, 10), handL=(8.4, 16.4, -8), seat=True), rise=dict(pelvis=(-1, 17.4, 0), lean=9, nod=-6, footR=(3, 0, 6), footL=(6, 0, -5.4), handR=(9, 21, 12), handL=(10, 21, -9), eyes='wide', mouth=True),
            heart=dict(handR=(7.4, 27, 5), elbowR=(-.2, -1, .8), nod=5), view=dict(handR=(15, 36, 9), elbowR=(0, -1, .5), nod=-8), fold=dict(handR=(27, 33, 8), handL=(27, 33, -7), elbowR=(0, -1, .5), elbowL=(0, -1, -.3), nod=4, lean=4), bow=dict(lean=24, nod=14, handR=(13, 14, 11), handL=(13, 14, -9), eyes='wide'))


def crown(c, h, Hd):
    """Folded from a newspaper: broad points with a crease in the middle, and one can still read a headline."""
    n = 6; A = 2 * np.pi / n; q = lambda a, r, y: h((r * np.cos(a) - 1.4, y, r * np.sin(a)))
    for i in range(n):
        a, m, b = A * i + .3, A * (i + .5) + .3, A * (i + 1) + .3
        for u, v, k in ((a, m, 0), (m, b, 1)): c.poly([q(u, 9, 5.2), q(v, 9, 5.2), q(v, 10 if v == m else 9.4, 17.4 if v == m else 10.6), q(u, 10 if u == m else 9.4, 17.4 if u == m else 10.6)], 'paper', normal=Hd @ (np.cos(m) + (.5, -.5)[k] * np.sin(m), .15, np.sin(m) - (.5, -.5)[k] * np.cos(m)), new=True)
        for y in (6.6, 8.2, 9.8, 11.6): [c.mark(q(a + A * t, 9.6, y), hexc('5c5c70') if y < 12 else -1, 2) for t in np.arange(.1, .92, .055) if int((t * 37 + y * 5 + i * 3)) % 4 and (y < 11 or .25 < t < .75)]
    c.new()
    for i in range(25): a = .2618 * i; c.blob(q(a, 9.4, 5.4), (1.2, 1.5, 1.2), 'paper', new=False)


def dress(s):
    c, p = s.c, s.p; w = s.b['chest'][0]; seat = p.get('seat')
    s.legs('knit', 'slipper'); s.trunk('knit', belt=None, buckle=None); c.new()
    for a in np.linspace(64, 326, 25):                                                                                       # a rug round the shoulders, open in front, down to the calves
        q = np.radians(a); at = lambda y, r: s.at((r * np.cos(q) - .4, y, (r + 1) * np.sin(q))); f = lambda y, r: s.pel + V(r * np.cos(q) - 1.2, y, (r + .6) * np.sin(q)); i = int(round((a - 64) / 10.9)); low = (-7, -11) if seat else (-9, -23)
        pts = [at(20.4, w - 1.6), at(13, w + 1.6), at(4, w + 2.6), f(-2, w + 3.4), f(low[0], w + 4.4), f(low[1], w + 5)]; c.tube(pts, [2.2, 2.5, 2.5, 2.3], 'stripe' if i % 6 == 2 else 'rug', new=a in (64, 326) or i % 6 in (2, 3))
        c.tube([pts[-1], pts[-1] - V(0, 3.4, 0)], [.8, .5], 'stripe', new=False)
    for y in (3, 9.6): c.tube([s.at(((w + 4.7 - .1 * y) * np.cos(a) - .4, y, (w + 5.7 - .1 * y) * np.sin(a))) for a in np.linspace(1.15, 5.7, 31)], [.9], 'stripe')
    for y in (-4, -10, -16)[:1 if seat else 3]: c.tube([s.pel + V((w + 5.4 - .1 * y) * np.cos(a) - 1.2, y, (w + 5.9 - .1 * y) * np.sin(a)) for a in np.linspace(1.15, 5.7, 31)], [.9], 'stripe')
    far = s.arm(-1, 'rug', 'knit', 'skin', 'stripe', roll=.62, wrap=.5); near = s.arm(1, 'rug', 'knit', 'skin', 'stripe', roll=.62, wrap=.5); s.hilt = s.tip = near; s.off = far
    h = s.skull(1.14); Hd = s.Hd; c.tube([s.neck + V(-.4, -2, 0), s.neck + V(.6, 3, 0)], [4], 'skin', new=False)
    c.blob(h((1, 0, 0)), (9.2, 9, 9), 'skin', R=Hd); c.blob(h((9.4, -.8, .4)), (2.6, 2.2, 2.4), 'skin', R=Hd, new=False); c.blob(h((1.6, -.6, 8.4)), (1.8, 2.8, 1.6), 'skin', R=Hd)
    for z, l in ((-6.4, 12), (6.6, 13), (-3.6, 17), (4, 18), (.3, 21)): c.tube([h((5.6, -3.6, z)), h((9, -9, z * .9)), h((8 + .5 * np.sin(z), -3 - l, z * .55))], [3.8, 4.2, 1.5], 'beard', new=True)
    for k in (-1, 1): c.tube([h((9.4, -3, .8 * k)), h((9.6, -4.6, 4.6 * k)), h((6.6, -3.4, 8.4 * k))], [2, 1.9, .7], 'beard', new=True); c.tube([h((8.8, 4.4, 1.8 * k)), h((8.6, 5.4, 4.6 * k)), h((6.4, 4, 7.4 * k))], [1.3, 1.5, .8], 'beard')
    c.blob(h((-5, -1, 0)), (6.4, 7.4, 8.6), 'beard', R=Hd); d = h((10.6, -14, 3)); [c.blob(d + V(.4, 2.4 * np.cos(a), 2.4 * np.sin(a)), (.9, 1.4, 1.4), 'white') for a in np.arange(6) * 1.047]; c.blob(d + V(1.4, 0, 0), 1.3, 'sun')                                # a daisy somebody has put there
    s.face(h((7.4, 1, 4.6)), h((9.2, 1, -2.6)), hexc('3c5c7c'), hexc('e4e8ec')); crown(c, h, Hd)
    if p.get('mouth'): c.blob(h((10.6, -6.4, 1)), (1, 1.7, 1.8), 'slipper', R=Hd)


def draw(does='stand', **kw): return rig.render(STAND | DOES[does] | kw, BUILD, MATS, dress)[0], OX, H - OY
