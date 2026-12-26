"""The two neighbours of Evenfield, on the rig of the heroes. They wear the same things and have never noticed: one is wide and one is tall.

who: one (Neighbour, mint) and other (Other neighbour, lavender)."""
import numpy as np
import rig
from rig import OX, OY, H, R, V, pose
from raster import hexc, rot, slab

WIDE = dict(leg=7.4, thigh=4.4, shin=3.6, foot=1.2, hip=4.2, torso=15, waist=(8.6, 8.4), chest=(7.6, 7.4), sho=7.8, sho_y=11.6, arm=7.4, upper=3.7, fore=3.1, fist=3., stance=1.1, lean=0, head_x=1.4, head_y=8.8)
TALL = dict(leg=11.4, thigh=3.2, shin=2.7, foot=1.25, hip=2.9, torso=18.6, waist=(4.4, 4.4), chest=(4.9, 5.1), sho=5.8, sho_y=15.6, arm=9.2, upper=2.9, fore=2.5, fist=2.8, stance=.9, lean=3, head_x=2.0, head_y=9.8)
MATS = dict(shirt=(R('a08c88', 'd4c0ac', 'f4e8d0', 'fffcf0'), .05, .12), trousers=(R('30385c', '4c5c84', '7488ac', 'a4b8d0'), .05, .06), boot=(R('3c3428', '685c3c', '98885c', 'c8bc8c'), .3, .05), straw=(R('8c6028', 'c49440', 'ecc870', 'fff0b4'), .1, .1), glove=(R('6c5030', 'a07c48', 'd4b074', 'f4dca4'), .02, .1), hem=(R('3c6448', '64946c', 'a0c898'), .02, .1),
            paper=(R('a8a0b0', 'dcd4d4', 'fcf8ec', 'ffffff'), 0, .3), glass=(R('6c7890', 'b0c0d0', 'f0fafc'), .8, .1), wood=(R('4c3024', '7c5038', 'ac7850', 'd8a878'), .1), bowl=(R('7c7898', 'b8b8cc', 'e8ecf0', 'ffffff'), .6, .1), soup=(R('9c5c20', 'd8943c', 'f8cc70'), .3, .2), spoon=(R('6c7488', 'b0bcc8', 'f0f8fc'), .8))
WHO = dict(one=(WIDE, R('844030', 'c07050', 'ecac84', 'fcd8b4', 'fff0d8'), R('8c8898', 'c8c4cc', 'f4f0ec', 'ffffff'), R('2c6860', '449c88', '84d0b0', 'd0f4dc')), other=(TALL, R('5c2c20', '8c5034', 'bc8054', 'e0b080', 'f8d8ac'), R('4c4858', '7c7888', 'b4b0bc', 'e4e0e4'), R('4c4080', '7868b0', 'b0a0d8', 'e0d4f4')))


def dress(s):
    c, p, b = s.c, s.p, s.b; one = p['who'] == 'one'; w, wz = b['waist']; ch, cz = b['chest']; t = b['torso']
    s.legs('trousers', 'boot', high=.52)
    s.trunk('shirt', belt=None, buckle=None)
    c.new(); n = 9; low = -9 if one else -13                                                                # the apron: a bib, a skirt, and a pocket with what a gardener needs
    for z in np.linspace(-.66, .8, n): c.tube([s.at((ch + .4 - 1.6 * z * z, t * .74, z * cz * .66)), s.at((w + .9 - 2 * z * z, t * .3, z * wz)), s.pel + V(w + 1.2 - 2.6 * z * z, -2, z * wz * 1.06), s.pel + V(w + 1. - 2.6 * z * z, low, z * wz * 1.16)], [1.3, 1.5, 1.6, 1.4], 'apron', new=False)
    a = [V(w + 2.2 - 2.4 * z * z, low - .4, z * wz * 1.16) for z in np.linspace(-.66, .8, 12)]; [s.line(s.pel + u, s.pel + v, hexc('fff8e4')) for u, v in zip(a, a[1:])]
    for z in (-.5, .62): c.tube([s.at((ch - .2, t * .74, z * cz)), s.at((1, t * .9, z * cz * 1.15)), s.at((-ch * .6, t * .86, z * cz * .8))], [1.], 'apron')
    c.blob(s.pel + V(w + 1.4, -2.2, wz * .3), (1.4, 2.6, wz * .42), 'apron'); q = s.pel + V(w + 2.4, .6, wz * .3); c.tube([q + V(0, 0, -1), q + V(.6, 4.4, -1.4)], [.7], 'wood'); c.tube([q + V(0, 0, 1.4), q + V(.2, 3, 2)], [1.1, .5], 'hem')
    for z in (-1, 1): s.line(s.pel + V(w + 2.9, -.2, wz * .3 + z * wz * .3), s.pel + V(w + 2.9, -.2, wz * .3), hexc('fff8e4'))
    if p.get('far_long'): b['arm'] *= p['far_long']; s.hands[-1] = s.sh[-1] + (s.hands[-1] - s.sh[-1]) * p['far_long']                    # up over the brim of the hat
    far = s.arm(-1, 'shirt', 'skin', 'glove', 'shirt', roll=.3, wrap=.4); b['arm'] /= p.get('far_long') or 1; near = s.arm(1, 'shirt', 'skin', 'glove', 'shirt', roll=.3, wrap=.4)
    from raster import ik
    for side, hand, el in ((-1, far, 'elbowL'), (1, near, 'elbowR')):                                       # garden gloves, far too large, with a green cuff
        l = b['arm'] * (side < 0 and p.get('far_long') or 1); e = ik(s.sh[side], hand, l, l, p[el])[0]; d = (hand - e) / np.linalg.norm(hand - e); c.tube([hand - d * 4.6, hand - d * 1.6], [b['fore'] * 1.3, b['fore'] * 1.2], 'hem'); c.blob(hand, b['fist'] * 1.18, 'glove', new=True)
        m = p.get('near' if side > 0 else 'far')
        if m == 'point': c.tube([hand + d * 1, hand + d * 6.4], [1.6, 1.4], 'glove'); c.tube([hand + V(0, 2, 0), hand + d * 2 + V(0, 3.8, 0)], [1.3, 1], 'glove', new=False)
        elif m == 'open': [c.tube([hand + d * 1.6, hand + d * 5.4 + V(0, k * 1.0, k * 2.4)], [1.5, 1.2], 'glove', new=True) for k in (-1, 0, 1)]
    if p.get('paper'):                                                                                      # the paper, held as if somebody might want to see it
        g = near + V(2.4, 2.6, .4); Q = rot('y', -34) @ rot('z', 8); c.hull(g, slab(5.2, 7., .5, .1), 'paper', R=Q); f = lambda x, y: g + Q @ V(x, y, .9)
        for k, l in enumerate((3.4, 2.8, 3.4, 1.4)): s.line(f(-3.4, 4.4 - 1.9 * k), f(-3.4 + 2 * l, 4.4 - 1.9 * k), hexc('8c8498'))
        c.dot(f(2.4, -4.6), 2, 2, hexc('5ca89c' if one else '8c78c4')); c.blob(near + V(.4, 0, 2), b['fist'] * 1.05, 'glove', new=True)
    if p.get('bowl'):
        g = near + V(3.4, 1.6, -1); c.blob(g, (5.4, 3.8, 5.4), 'bowl'); c.blob(g + V(0, 2.2, 0), (4.8, 1.4, 4.9), 'soup')
    if p.get('ladle'): c.tube([near + V(-1, -3, 1), near + V(4, 12, 1)], [.9], 'spoon'); c.blob(near + V(5, 13, 1), (3, 2, 3), 'spoon')
    s.hilt = s.tip = near; s.off = far; h = s.skull(); Hd = s.Hd
    c.tube([s.neck + V(-.4, -2, 0), s.neck + V(.4, 3, 0)], [3.2 if one else 2.3], 'skin', new=False)
    k = (8.8, 7.6, 8.8) if one else (7.2, 9., 7.2); c.blob(h((1, 0, 0)), k, 'skin', R=Hd); c.blob(h((3, -4.2, 0)), (5.8, 4., 6.4) if one else (4.8, 4.8, 4.8), 'skin', R=Hd, new=False)
    c.blob(h((k[0] + 1.6, -1.4, .6)), (2.4, 2.2, 2.5) if one else (3.2, 1.6, 1.6), 'skin', R=Hd); c.blob(h((-1, -1.4, k[2] - .4)), (1.7, 2.3, 1.3), 'skin', R=Hd)
    c.blob(h((-3.6, 0, 0)), (k[0] * .72, 5.6, k[2] * .98), 'hair', R=Hd)
    loud = p.get('mouth')
    if one:                                                                                                 # a moustache like a brush for shoes
        [c.tube([h((k[0] + .8, -3.4, .6 + i * .6)), h((k[0] - .2, -4.4 + (loud and .6 or 0), .6 + i * 4.2)), h((k[0] - 3, -5 + (loud and 1.6 or 0), .4 + i * 6.8))], [2, 2., .7], 'hair', new=i > 0) for i in (-1, 1)]
    else: c.tube([h((k[0] - 1, -7.4, .4)), h((k[0] - .2, -10.4, .4)), h((k[0] + 1.4, -13, .4))], [2.2, 1.8, .5], 'hair'); c.tube([h((0, -1, k[2])), h((1.4, -5.4, k[2] - .6))], [1.8, .8], 'hair')
    if loud: c.blob(h((k[0] - .3, -6.4 if one else -4.8, 2.2)), (1.4, 2.2, 2.4), 'boot', R=Hd)
    elif not one: m = [h(v) for v in ((7.6, -3.6, 4.6), (8., -4.9, 3), (8.4, -5.2, 1), (8, -4.4, -.6))]; [s.line(u, v, hexc('6c2c28')) for u, v in zip(m, m[1:])]
    if one and not loud: m = [h(v) for v in ((7.6, -5.8, 4.2), (8, -7, 2.4), (8.2, -7, .6))]; [s.line(u, v, hexc('84302c')) for u, v in zip(m, m[1:])]
    s.face(h((k[0] - 2, .6, k[2] * .62)), h((k[0] - .2, .6, -k[2] * .36)), hexc('2c5048') if one else hexc('403468'), hexc('b4a8ac') if one else hexc('5c5868'))
    if not one:                                                                                             # glasses that he looks over
        for z, r in ((k[2] * .56, 2.5), (-1.4, 2)): o = h((k[0] + .6 - (z > 0) * 1.6, -1.6, z)); q = [o + V(.6, r * np.sin(a), r * np.cos(a)) for a in np.linspace(0, 6.283, 13)]; [s.line(u, v, hexc('f4e4b0')) for u, v in zip(q, q[1:])]
    if not p.get('bare'):                                                                                   # the same hat from the same shop, and each is sure that his is the better one
        T = Hd @ rot('z', 4); o = h((-.6, k[1] * .62, 0)); rr = k[2] + 6.4; c.new()
        for r in np.linspace(rr * .4, rr, 5): c.tube([o + T @ V(r * np.cos(a), -.9 * (r / rr) ** 2 * (1.6 + 1. * np.sin(3 * a)), r * np.sin(a)) for a in np.linspace(0, 6.283, 25)], [1.5], 'straw', new=False)
        c.blob(o + T @ V(-.4, 3.2, 0), (k[0] * .86, 5.4, k[2] * .86), 'straw', new=True); c.tube([o + T @ V(-.4 + k[0] * .92 * np.cos(a), 1.6, k[2] * .92 * np.sin(a)) for a in np.linspace(0, 6.283, 21)], [1.3], 'apron')
        for a in np.linspace(.2, 6.1, 17): c.mark(o + T @ V(rr * .82 * np.cos(a), 1.2, rr * .82 * np.sin(a)), hexc('b08038'), 2)


STAND = pose(lean=0, pelvis=(0, 20, 0), handR=(6, 19, 12), handL=(7, 20, -9), footR=(-4, 0, 4.5), footL=(4.5, 0, -4), elbowR=(-1, -.2, .6), nod=0, wind=.2)
POSES = dict(stand={}, paper=dict(paper=True, handR=(13, 27, 6), elbowR=(0, -1, .6), eyes='shut'), show=dict(paper=True, handR=(19, 31, 6), elbowR=(0, -1, .5), lean=3), hush=dict(handR=(12.5, 38.5, 4), elbowR=(.3, -1, .6), handL=(8, 24, -8), eyes='wide', nod=-3, lean=-3),
             point=dict(handR=(22, 28, 6), near='point', elbowR=(0, -1, .4), lean=5, mouth=True, eyes='fierce', handL=(-6, 22, -9)), shout=dict(handR=(17, 36, 9), near='open', handL=(14, 33, -9), far='open', elbowR=(0, -1, .6), elbowL=(0, -1, -.6), lean=7, nod=-6, mouth=True, eyes='fierce'),
             arm=dict(far_long=1.8, handL=(22, 58, -10), far='open', elbowL=(1, -.8, -.6), lean=-3, nod=-6, mouth=True), bowl=dict(bowl=True, handR=(12, 25, 4), handL=(13, 24, -6), elbowR=(-.4, -1, .5), eyes='shut'), ladle=dict(ladle=True, handR=(17, 27, 8), elbowR=(0, -1, .4), nod=6, lean=5), gate=dict(handR=(17, 26, 8), elbowR=(-.2, -1, .4)))


def figure(who, p):
    """The same for the game: with its light and the places where light gathers."""
    p = dict(p); b, skin, hair, apron = WHO[who]
    return rig.render(STAND | POSES[p.pop('does', 'stand')] | dict(who=who) | p, dict(b), MATS | dict(skin=(skin, .1, .34), hair=(hair, .1, .08), apron=(apron, .1, .08)), dress)


def draw(who='one', does='stand', **kw):
    b, skin, hair, apron = WHO[who]
    return rig.render(STAND | POSES[does] | dict(who=who) | kw, dict(b), MATS | dict(skin=(skin, .1, .34), hair=(hair, .1, .08), apron=(apron, .1, .08)), dress)[0], OX, H - OY
