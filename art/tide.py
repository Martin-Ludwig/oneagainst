"""What the figures of Low Tide have in common: old wood, wet stone, ice, and arms that swing the same way."""
import numpy as np
from clock import METAL, R, axes, disc, drum, pose as make, sheet
from dusk import SOFT, eye, sleepy
from raster import Canvas, bezier, hexc, ik, lerp, mix, rot, slab

GLOW = hexc('5aa8b8')    # wet air under an evening sky

SEA = SOFT | {
    'wood':   (R('2c1620', '5c3428', '985c34', 'cc8c48', 'f4d088'), .25, .05),
    'bark':   (R('201820', '40302c', '6c5038', '9c7c50', 'd4b47c'), .05, .05),
    'leaf':   (R('0c2c30', '1c5440', '3c8844', '80bc48', 'd8ec80'), .15, .06),
    'fresh':  (R('1c5440', '3c9048', '84cc4c', 'c8f070', 'f8ffc0'), .2, .08),
    'cream':  (R('6c5464', 'b09488', 'e4ccac', 'fcf0d4', 'ffffff'), .15, .08),
    'coral':  (R('5c1430', '9c2c3c', 'dc5444', 'fc9868', 'ffd8b0'), .3, .05),
    'stone':  (R('2c2c40', '505468', '80869a', 'b4bac4', 'eceef0'), .1, .05),
    'dark':   (R('1c1c30', '34384c', '545a70', '7c8498', 'acb4c0'), .1, .04),
    'sand':   (R('5c3c38', '94684c', 'c89c64', 'ecd090', 'fff4c8'), .1, .05),
    'mud':    (R('281820', '4c3030', '785040', 'a47c5c', 'e0c090'), .7, .03),
    'ice':    (R('2c4c8c', '4c88c4', '88c8ec', 'c8f0fc', 'ffffff'), .8, .1),
    'deep':   (R('1c2c64', '2c4c8c', '4878b4', '80b0d8', 'c0e4f4'), .5, .04),
    'snow':   (R('6c80b4', 'a8bcdc', 'dceaf8', 'ffffff', 'ffffff'), .1, .12),
    'navy':   (R('10183c', '1c2c5c', '304c88', '5078b4', '98bce0'), .2, .05),
    'skin':   (R('5c2c30', '9c5840', 'd89468', 'f8c898', 'fff0d0'), .1, .06),
    'cloud':  (R('5c6490', '9098bc', 'c8d0e4', 'f4f8fc', 'ffffff'), .1, .12),
    'spark':  (R('f0a020', 'ffd840', 'fff490', 'ffffff'), 'glow'),
    'frost':  (R('60b8e8', 'a0e4fc', 'e0fcff', 'ffffff'), 'glow'),
    'red':    (R('4c1020', '8c2030', 'd03c3c', 'f47c60', 'ffc8a0'), .2, .05),
}

BASE = dict(pos=(0, 0, 0), lean=3, twist=0, squash=1.0, handN=(14, 18, 12), handF=(14, 20, -12), aimN=40.0, aimF=40.0, footN=(3, 0, 7), footF=(2, 0, -7),
            nod=0, turn=0, eyes='open', sway=0.0, glow=0.0, mouth=0.0, sleep=-1.0, phase=0.0, hop=0.0, loose=0.0)


class Figure:
    """A body that knows where its parts are. S is how large it is."""
    def __init__(s, p, size, S=1., yaw=32, pitch=9):
        s.p, s.size = p, size; W, H, OX, OY = size
        s.c = Canvas(W, H, OX, OY, yaw=yaw, pitch=pitch, mirror=True); s.c.world = np.eye(3) * S; s.c.stretched = S != 1
        s.q = p['squash']; s.w = s.q ** -.5; s.o = np.array(p['pos'], float); s.B = rot('z', -p['lean']); s.T = s.B @ rot('y', p['twist'])

    def at(s, v): return s.o + s.T @ (np.array(v, float) * (s.w, s.q, s.w))

    def head(s, v, look=-16):
        """Where the head sits, how it is turned, and a function for its parts."""
        F = s.T @ rot('y', look + s.p['turn']) @ rot('z', -s.p['nod']); o = s.at(v)
        return o, F, lambda v: o + F @ np.array(v, float)

    def arm(s, side, shoulder, l1, l2, radii, mat, bend=(-.5, -.8, .6), cuff=None):
        """side: 1 near, -1 far. Returns the hand, the elbow and the direction of the forearm."""
        a = s.at(shoulder); hand = np.array(s.p['handN' if side > 0 else 'handF'], float) + s.o
        el, hand = ik(a, hand, l1, l2, (bend[0], bend[1], bend[2] * side)); d = (hand - el) / (np.linalg.norm(hand - el) + 1e-6)
        s.c.tube([a, el, hand], radii, mat)
        if cuff: s.c.tube([hand - d * 3, hand - d * 1.6], [radii[-1] + 1], cuff)
        return hand, el, d

    def leg(s, side, hip, l1, l2, radii, mat, foot=None, shoe=(4, 2.4, 2.8), bend=(1, 0, 0)):
        a = s.at(hip); f = np.array(s.p['footN' if side > 0 else 'footF'], float) + s.o * (1, 0 if s.o[1] < 0 else 1, 1) + (0, shoe[1], 0)
        kn, f = ik(a, f, l1, l2, bend); s.c.tube([a, kn, f], radii, mat)
        if foot: s.c.blob(f + (shoe[0] * .45, -.3, 0), shoe, foot)
        return f

    def finish(s, mats, hilt, tip, off, ember=GLOW):
        W, H, OX, OY = s.size
        s.c.cut(H - OY + 5); img, twin = s.c.finish(mats, front=-1, ember=ember); ax = axes(s.c, W, H, OX, OY)
        return img, twin, dict(hilt=ax(hilt), tip=ax(tip), off=ax(off))


def frames(base, reach=26, top=44, low=14, step=9, jump=0, wide=1., slam=None, down=None, idle=None, nap=False, sink=4, heavy=1.):
    """The moves of a figure with two arms. reach: how far they get to the front, top: how high, low: where a blow
    ends, step: how far it comes, jump: how high it leaps for the great blow, heavy: how much it leans."""
    P = lambda **kw: make(base, **kw); hn, hf = np.array(base['handN'], float), np.array(base['handF'], float); zn, zf = hn[2], hf[2]; L = base['lean']; k = heavy
    F = {'idle': []}
    for i in range(6):
        t = i / 6; s, c = np.sin(2 * np.pi * t), np.cos(2 * np.pi * t)
        kw = dict(squash=1 + .022 * s, lean=L + 1.4 * c, sway=.2 * c, phase=t, nod=2 * s, handN=tuple(hn + (0, 1.4 * s, 0)), handF=tuple(hf + (0, -1.2 * s, 0)), aimN=base['aimN'] + 3 * c, aimF=base['aimF'] - 3 * c, loose=c)
        F['idle'].append(P(**(kw | (idle(t) if idle else {}))))
    first = F['idle'][0]; go, back = sheet(first, mix)
    air = lambda y, f: tuple(np.array(base[f], float) + (0, y, 0))
    a = P(pos=(-step * .7, 0, 0), lean=L - 13 * k, twist=-24, handN=(-reach * .45, top, zn * wide), aimN=115, handF=(reach * .8, hf[1] + 3, zf), eyes='fierce', sway=-.5, loose=-1)
    F['wind'] = go(a)
    b = P(pos=(step, 0, 0), lean=L + 14 * k, twist=24, handN=(reach + 4, low + 6, zn * .6), aimN=-18, handF=(0, hf[1], zf * 1.2), aimF=100, eyes='fierce', sway=1, mouth=.6, loose=1.4)
    F['slash'] = [b, b | dict(aimN=-34, handN=(reach + 1, low, zn * .3), sway=1.2)] + back(b, eyes='fierce')
    d = P(pos=(-step * .6, 0, 0), lean=L - 8 * k, twist=22, handF=(-reach * .3, top * .8, zf), aimF=20, handN=(reach * .7, hn[1], zn), eyes='fierce', sway=-.4)
    F['draw'] = go(d)
    e = P(pos=(step * 1.2, 0, 0), lean=L + 16 * k, twist=-24, handF=(reach + 8, hf[1] + 6, zf * .4), aimF=0, handN=(0, hn[1], zn * 1.2), aimN=70, eyes='fierce', sway=1.2, mouth=.8, loose=1.4)
    F['stab'] = [e, e | dict(handF=(reach + 9, hf[1] + 5, zf * .4))] + back(e, eyes='fierce')
    g = P(pos=(-2, 0, 0), lean=L - 7 * k, handN=(reach * .55, top * .95, zn * .8), aimN=80, handF=(reach * .55, top, zf * .8), aimF=88, eyes='shut', nod=-6, glow=.8, squash=1.04)
    F['gather'] = [mix(first, g, t) | dict(eyes='shut', glow=u) for t, u in ((.4, 0), (.8, .3), (1, .7), (1, 1))]
    v = P(pos=(step * .5, 0, 0), lean=L + 11 * k, handN=(reach + 4, hn[1] + 8, zn), aimN=10, handF=(reach + 5, hf[1] + 10, zf), aimF=20, eyes='fierce', sway=.8, glow=.4, mouth=1)
    F['cast'] = [v, v | dict(sway=1, glow=0)] + back(v, glow=0)
    r = P(pos=(-step * .6, jump, 0), lean=L - 14 * k, squash=1.06, handN=(reach * .1, top * 1.25, zn * .8), aimN=100, handF=(reach * .15, top * 1.25, zf * .8), aimF=100, eyes='fierce', nod=-10, sway=-.6, glow=1, mouth=.4,
          footN=air(jump * .1, 'footN'), footF=air(jump * .16, 'footF'))
    F['raise'] = [mix(first, r, t) | dict(eyes='fierce', glow=u) for t, u in ((.35, 0), (.65, .3), (.9, .7), (1, 1.2))]
    x = P(pos=(step * 1.4, -1, 0), lean=L + 24 * k, squash=.9, handN=(reach + 4, low * .5, zn * .6), aimN=-40, handF=(reach + 5, low * .6, zf * .6), aimF=-34, eyes='fierce', sway=1.6, mouth=1, loose=2) | (slam or {})
    F['final'] = [mix(r, x, .55) | dict(eyes='fierce', glow=0), x, x | dict(squash=.87, sway=1.8)] + back(x, eyes='fierce')
    hurt = P(pos=(-step, 1, 0), lean=L - 17 * k, handN=(reach * .5, hn[1] + 14, zn * 1.4), aimN=80, handF=(reach * .5, hf[1] + 16, zf * 1.4), aimF=100, eyes='shut', nod=-12, sway=-.8, mouth=.8, loose=-2)
    F['hurt'] = [hurt, mix(hurt, first, .5) | dict(eyes='shut')]
    d1 = P(pos=(-1, -sink * .6, 0), lean=L + 5, nod=14, squash=.92, handN=(reach * .5, low * .7, zn), aimN=-40, handF=(reach * .5, low * .7, zf), aimF=-40, eyes='shut', sway=.2) | (down or {})
    d2 = d1 | dict(pos=(0, -sink, 0), squash=.86, nod=22)
    F['down'] = [mix(hurt, d1, .6) | dict(eyes='shut'), d1, d2 | dict(sleep=.1), d2 | dict(sleep=.45, squash=.88)]
    return F


def face(c, h, x, y, gap, kind, w=3, height=5, mouth=0., brow='cream'):
    for s in (-1, 1): eye(c, h((x, y, gap * s)), kind, w, height)


def ring(c, mid, u, v, r, wire, mat, n=17, new=True):
    """A ring that lies in the plane of u and v."""
    c.tube([mid + np.array(u) * r * np.cos(a) + np.array(v) * r * np.sin(a) for a in np.linspace(0, 2 * np.pi, n)], [wire], mat, new=new)


def leaf(c, a, b, w, mat='leaf', side=(0, 0, 1)):
    """A flat leaf from a to b."""
    a, b = np.array(a, float), np.array(b, float); m = lerp(a, b, .45); s = np.array(side, float) * w
    c.poly([a, m + s, b, m - s], mat); c.tube([a, lerp(a, b, .85)], [.7], mat)
