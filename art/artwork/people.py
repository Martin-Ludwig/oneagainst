"""Tau and Riva for the large pictures: the bodies, poses and colours of art/hero.py and art/partner.py, with
faces, fingers, folds and hair that the sprites have no room for."""
import numpy as np
from model import ART, Model, V, hexc, rot, smooth_path, unit          # model puts art/ on the path
import hero, partner, rig
from raster import ik, lerp, slab

R = rig.R
FACE = {'_white': (R('b8a8c0', 'e8e0ec', 'ffffff'), .2, .2), '_ink': (R('140a1c', '1c1028', '2a1a38'), .1), '_shine': (R('ffffff', 'ffffff', 'ffffff'), 'glow'), '_lip': (R('200c18', '4c1c28', '6c2c34'), .1), '_teeth': (R('c8b8c8', 'f4ecec', 'ffffff'), .2, .2), '_tongue': (R('7c2838', 'c04c54', 'e87878'), .3)}


class Body(rig.Rig):
    """The rig of the game with round things instead of pixels."""

    def __init__(s, c, p, b): super().__init__(c, p, b); s.lines = 0

    def line(s, a, b, color):
        key = '_l%02x%02x%02x' % tuple(int(q) for q in color); s.c.mats.setdefault(key, ([color, color, color], 0, 0)); a, b = V(*a), V(*b)
        if np.linalg.norm(a - b) < .1: s.c.blob(a, .62, key)
        else: s.c.tube([a, b], [.30], key, sides=8)

    def draw_lines(s): pass

    def lathe(s, rows, mat, a0=0., a1=360., n=56, at=None, fold=0., folds=9, phase=0., new=True):
        """A coat of rings: rows of (y, radius to the front, radius to the side, x). Angle 0 is in front, 90 at his right side."""
        at = at or s.at; y, rx, rz, x = np.array(rows, float).T; t = np.linspace(0, 1, len(y)); q = np.linspace(0, 1, max(12, 5 * len(y))); y, rx, rz, x = (smooth_path(np.c_[t, v], len(q))[:, 1] for v in (y, rx, rz, x))
        full = a1 - a0 >= 360; a = np.radians(np.linspace(a0, a1, n, endpoint=not full)); P = np.zeros((len(y), n, 3))
        for i in range(len(y)):
            w = 1 + fold * (i / (len(y) - 1)) ** 1.3 * np.sin(a * folds + phase + i * .03)
            for j in range(n): P[i, j] = at((x[i] + rx[i] * w[j] * np.cos(a[j]), y[i], rz[i] * w[j] * np.sin(a[j])))
        s.c.surface(P, mat, closed=full, new=new); return P

    def sheet(s, path, side, width, mat, wave=.8, folds=2.4, phase=0., notch=0., n=22, new=True):
        """A band of cloth along a path. side(t) is its direction across, width(t) half of its breadth, notch cuts the end."""
        u = np.linspace(-1, 1, n); m = len(path); t = np.linspace(0, 1, m); d = unit(np.gradient(path, axis=0)); P = np.zeros((m, n, 3)); L = np.linalg.norm(np.diff(path, axis=0), axis=1).sum()
        for i in range(m):
            e = unit(V(*side(t[i]))); e = unit(e - d[i] * (d[i] @ e)); f = np.cross(d[i], e)
            for j in range(n):
                back = notch * max(0, 1 - abs(u[j]) * 1.0) * t[i] ** 6
                P[i, j] = path[i] + e * u[j] * width(t[i]) + f * wave * np.sin(u[j] * folds * np.pi + phase + t[i] * 3) * min(1, .25 + t[i]) - d[i] * back * L
        s.c.surface(P, mat, new=new)

    def limbs(s, pants, boot, cuff, sole, high=.36, knee=None):
        c, p, b = s.c, s.p, s.b; late = []
        for foot, side, toe, turn in ((p['footL'], -1, p['toeL'], p.get('turnL', 6)), (p['footR'], 1, p['toeR'], p.get('turnR', -6))):
            f = V(*foot) * (b['stance'], b['leg'] / 9, 1); F = rot('y', turn) @ rot('z', toe); q = b['foot']; hip = s.pel + V(0, -.5, b['hip'] * side); ankle = f + F @ V(-.8, 3.6, 0)
            k, ankle = ik(hip, ankle, b['leg'], b['leg'], p.get('knees', (1, .15, .12 * side))); th, sh = b['thigh'], b['shin']
            c.tube([hip, lerp(hip, k, .5), k, lerp(k, ankle, .5)], [th, th * .98, sh * 1.02, sh * .95, sh * .9], pants, curve=True, new=side < 0) if side < 0 else late.append([hip, lerp(hip, k, .5), k, lerp(k, ankle, .5)])
            if knee: c.blob(k + V(1.2, 0, 0), (sh * .8, sh * .95, sh * .85), knee)
            c.tube([lerp(k, ankle, high), lerp(k, ankle, .75), ankle], [sh * 1.12, sh * 1.0, sh * .9], boot)
            if cuff: c.tube([lerp(k, ankle, high - .05), lerp(k, ankle, high + .10)], [sh * 1.22, sh * 1.30, sh * 1.22], cuff)
            base = ankle - F @ V(-.8, 3.6, 0); g = lambda x, y, z=0: base + F @ V(x * q, y, z)
            c.tube([g(-1.7, 2.5), g(0, 2.7), g(2.6, 2.3), g(4.6, 1.8)], [2.3, 2.6, 2.3, 1.75], boot, new=False)
            c.hull(g(1.5, .42), [((0, 1, 0), .45), ((0, -1, 0), .45)] + [((np.cos(a) / (4.6 * q), 0, np.sin(a) / 2.5), 1.) for a in np.arange(24) * np.pi / 12], sole, R=F)
            for i in range(3): c.tube([g(1.3 + i * .9, 4.5 - i * .75, -1.0), g(1.7 + i * .9, 4.75 - i * .72, 0), g(1.3 + i * .9, 4.5 - i * .75, 1.0)], [.28], 'grip' if boot != 'grip' else 'trim', sides=8)
        c.tube(late[0], [th, th * .98, sh * 1.02, sh * .95, sh * .9], pants, curve=True)

    def sleeve(s, side, mat, skin, cuff, roll=.2, bulge=1.):
        """Returns the hand and the direction of the forearm."""
        c, p, b = s.c, s.p, s.b; sh = s.sh[side]; el, hand = ik(sh, s.hands[side], b['arm'], b['arm'], p['elbowR' if side > 0 else 'elbowL']); s.hands[side] = hand; u, f = b['upper'], b['fore']; end = lerp(el, hand, roll)
        c.tube([sh, lerp(sh, el, .5), el, end], [u * 1.12, u * 1.02 * bulge, u * .92, u * .98, u * .95], mat, curve=True)
        for t in (.72, .86): m = lerp(sh, el, t); d = unit(el - sh); c.tube([m - d * .25, m + d * .25], [u * 1.0], mat, new=False)
        c.tube([lerp(el, hand, roll - .02), lerp(el, hand, roll + .16)], [u * 1.02, u * 1.10, u * 1.02], cuff); c.tube([lerp(el, hand, .2), lerp(el, hand, .6), lerp(el, hand, .95)], [f * 1.05, f * 1.0, f * .74], skin)
        return hand, unit(hand - el)

    def hand(s, at, d, up, side, curl=1., skin='skin', k=1., thumb=1., spread=0.):
        """Four fingers and a thumb. d: where it points, up: across the knuckles towards the thumb, side: 1 for his right hand."""
        c = s.c; d = unit(d); up = unit(up - d * (d @ up)); palm = np.cross(up, d) * (-side) ; g = lambda x, y, z: at + (d * x + up * y + palm * z) * k
        B = np.stack([d, up, palm], 1); c.blob(g(.7, 0, 0), V(2.5, 2.35, 1.5) * k, skin, R=B); new = True
        for i, (y, L) in enumerate(((1.65, 2.5), (.55, 2.8), (-.55, 2.6), (-1.6, 2.0))):
            a = np.radians(78 * curl); pt = V(2.3, y, .1); pts = [g(*pt)]; ang = 0.; sp = spread * (y / 1.6) * .3
            for seg in (1.0, .72, .55): ang += a * (1.05 if seg == 1 else .92); pt = pt + V(np.cos(ang), sp, np.sin(ang)) * L * seg * .78; pts.append(g(*pt))
            c.tube(pts, [.92 * k, .88 * k, .80 * k, .66 * k], skin, sides=12)
        t = thumb; c.tube([g(-.3, 1.7, .6), g(1.2, 2.7, .9 + .9 * t), g(2.6, 2.6 - .9 * t, 1.2 + 1.7 * t)], [1.05 * k, .95 * k, .72 * k], skin, sides=12)

    # ---- the head

    def skull_(s, mat='skin', size=(7.6, 7.8, 7.3), jaw=.30, chin=1.0):
        """A head with cheeks and a chin. Afterwards s.on(az, el) finds a place on it, az towards his right side."""
        s.h = s.skull(); c = s.c; size = V(*size)
        def raw(az, el):
            d = V(np.cos(el) * np.cos(az), np.sin(el), np.cos(el) * np.sin(az)); low = max(0., -d[1]); q = d * size; w = 1 - jaw * low ** 1.7; q[2] *= w; q[0] = q[0] * (1 - .5 * jaw * low ** 1.6) + chin * 1.6 * low ** 1.4 * max(np.cos(az), 0); q[1] *= 1 + .06 * low; return q + V(1.2, 0, 0)
        s.raw = raw; els = np.linspace(-np.pi / 2, np.pi / 2, 40); azs = np.linspace(0, 2 * np.pi, 64, endpoint=False); c.surface([[s.h(raw(a, e)) for a in azs] for e in els], mat, closed=True)

    def on(s, az, el, out=0.):
        """Point in the space of the head, and the axes there: outwards, up and across."""
        a, e = np.radians(az), np.radians(el); p = s.raw(a, e); q = s.raw(a, e + .01) - p; r = s.raw(a + .01, e) - p; n = unit(np.cross(q, r)); n = n if n @ p > 0 else -n; u = unit(V(0, 1, 0) - n * n[1]); return p + n * out, n, u, np.cross(n, u)

    def eye(s, az, el, side, iris, lash, brow, open_=1., look=(0, 0), k=1., angry=0., brow_y=0., thick=.55, lashes=False):
        c = s.c; p, n, u, w = s.on(az, el); w = w * np.sign((w @ V(0, 0, 1)) * side or 1); E = s.Hd @ np.stack([n, u, w], 1); at = lambda o, y, x: s.h(p + n * o + u * y * k + w * x * k)                     # x grows to the outside
        ht, wd = 2.5 * k * max(open_, .12), 1.75 * k; bend = lambda x: -.10 * x * x
        if open_ > .2:
            c.blob(at(-.12, 0, 0), (.75, ht, wd), '_white', R=E); ix, iy = look[0] * side * .6, look[1] * .6; clip = min(1, .35 + .65 * open_)
            c.blob(at(.12, iy, ix - .12), (.72, min(1.95 * k, ht * .92), 1.22 * k), iris, R=E); c.blob(at(.32, iy - .05, ix - .12), (.64, min(1.25 * k, ht * .62), .72 * k), '_ink', R=E)
            c.blob(at(.74, iy + .85 * clip, ix + .42 * side * s.sunny), .42 * k, '_shine'); c.blob(at(.76, iy - .8 * clip, ix - .5 * side * s.sunny), .2 * k, '_shine')
            lid = [at(.62 + bend(x) * .35, (ht / k) * (np.sqrt(max(0, 1 - (x / 2.05) ** 2)) * 1.02) - angry * (1.75 - x) * .42 * (abs(x) < 9), x) for x in np.linspace(-1.75, 2.0, 11)]; c.tube(lid, [.24 * k, .42 * k, .48 * k, .36 * k], '_ink', sides=10)
            if angry > .2:                                                                     # the lid hangs over the eye
                c.blob(at(.16, ht / k * 1.0, -.4), (.9, 1.1 * k * angry, 1.9 * k), 'skin', R=E @ rot('x', 14 * side), new=False)
            if lashes: c.tube([at(.6, .9 * ht / k * .75, 1.75), at(.7, 1.35 * ht / k * .8, 2.7)], [.36 * k, .1], '_ink', sides=8)
            c.tube([at(.35, -ht / k * .98 + .10 * x * x, x) for x in np.linspace(-.9, 1.3, 6)], [.08, .14 * k, .08], '_ink', sides=8)
        else: c.tube([at(.45, (-.9 if open_ > 0 else .55) * np.cos(x / 1.9 * 1.5) * (1 if open_ > 0 else 1), x) for x in np.linspace(-1.9, 1.9, 11)], [.2 * k, .42 * k, .2 * k], '_ink', sides=10)
        b0 = 4.1 + brow_y; c.tube([at(.75 - .10 * abs(x), b0 - .16 * (x - .3) ** 2 - angry * (1.6 - x) * .55, x) for x in np.linspace(-1.7, 2.2, 9)], [thick * .8 * k, thick * k, thick * .9 * k, thick * .3 * k], brow, sides=10)

    def mouth(s, kind='smile', k=1., el=-37., az=0.):
        c = s.c; p, n, u, w = s.on(az, el); at = lambda o, y, x: s.h(p + n * o + u * y * k + w * x * k); E = s.Hd @ np.stack([n, u, w], 1)
        if kind == 'open': c.blob(at(-.15, -.1, 0), (.6, 1.25 * k, 1.55 * k), '_lip', R=E); c.blob(at(.02, .62, 0), (.55, .42 * k, 1.15 * k), '_teeth', R=E); c.blob(at(.0, -.8, 0), (.56, .5 * k, .85 * k), '_tongue', R=E); return
        if kind == 'grin':
            c.tube([at(.12 - .06 * x * x, .20 * x * x - .1, x) for x in np.linspace(-2.1, 2.1, 11)], [.2, .56 * k, .68 * k, .56 * k, .2], '_lip', sides=10); c.tube([at(.42 - .07 * x * x, .20 * x * x + .05, x) for x in np.linspace(-1.6, 1.6, 9)], [.12, .40 * k, .48 * k, .40 * k, .12], '_teeth', sides=10); return
        f = dict(smile=lambda x: .22 * x * x - .2, flat=lambda x: .03 * x, smirk=lambda x: .10 * (x + 1.4) ** 2 - .3, sad=lambda x: -.18 * x * x + .2)[kind]
        c.tube([at(.12, f(x), x) for x in np.linspace(-1.7, 1.7, 11)], [.14 * k, .27 * k, .14 * k], '_lip', sides=10)


def around(a, h, r, tilt=0., drop=0.):
    return V(r[0] * np.cos(a), h + drop * np.cos(a) + tilt * np.sin(a), r[1] * np.sin(a))


def wrap(s, mat='scarf', r=(6.0, 6.6), rows=((-2.0, 1.9, -1.3, .4), (-.2, 1.7, -1.1, -.5), (1.2, 1.35, -.9, .3))):
    """The cloth lies around the neck in rolls, lower in front."""
    for i, (h, thick, drop, tilt) in enumerate(rows):
        a = np.linspace(0, 2 * np.pi, 48); k = 1 - .10 * i; pts = [s.neck + s.T @ around(q, h, (r[0] * k, r[1] * k), tilt, drop) for q in a]
        s.c.tube(pts, [thick * (1 + .13 * np.sin(q * 5 + i * 2)) for q in a], mat)


def coat(s, fl):
    c, p = s.c, s.p; g = 30; long = -9 - p.get('long', 0); P = s.lathe([(long, 9.0 + 2 * fl, 9.4 + fl, -2.2 - 2.4 * fl), (-4.4, 7.4 + fl, 7.9, -1.2 - fl), (0, 6.0, 6.7, -.4), (3.0, 5.0, 5.2, -.1), (7.2, 5.4, 5.9, .1), (11.6, 5.6, 6.7, .3), (14.0, 4.6, 5.8, .2), (15.4, 3.4, 3.8, .2)], 'coat', g + 6, 360 - g - 6, n=72, fold=0.)
    for j in (0, -1): c.tube(P[:, j][::2], [.42], 'trim', sides=8)
    c.tube(P[0], [.45], 'trim', sides=8)
    for sg in (-1, 1):                                                                       # lapels and buttons
        c.poly([s.at(v) for v in ((5.2, 13.6, 2.0 * sg), (5.9, 11.6, 5.0 * sg), (6.3, 8.6, 3.4 * sg), (5.7, 5.6, 2.9 * sg))], 'lapel')
        for y in (4.8, 6.9): c.blob(s.at((5.0, y, 3.9 * sg)), .62, 'trim')


def jersey(s):
    """What Tau wears since Low Tide: a jersey with a wide stripe round the chest and a short hem."""
    s.lathe([(-1.6, 6.5, 7.3, -.3), (.4, 5.9, 6.5, -.1), (2.6, 5.0, 5.2, 0), (7.2, 5.4, 5.9, .1), (11.6, 5.6, 6.7, .3), (14.0, 4.6, 5.8, .2), (15.4, 3.4, 3.8, .2)], 'coat', fold=.02)
    for y, r, mat in ((8.2, (5.62, 6.22), 'stripe'), (-1.4, (6.55, 7.35), 'trim')):
        a = np.linspace(0, 2 * np.pi, 48); h = 1.5 if mat == 'stripe' else .35; x = .15 if mat == 'stripe' else -.3
        s.c.surface([[s.at((x + r[0] * np.cos(t), y + v, r[1] * np.sin(t))) for t in a] for v in np.linspace(-h, h, 5)], mat)


def tau_dress(s):
    c, p = s.c, s.p; w = p['wind'] * 2 * np.pi; fl = p['flare']; s.sunny = p.get('sunny', 1); c.mats.update(FACE)
    # two ends of the scarf fly behind him
    for L, dr, z, ph, wd in p.get('tails', ((36, -2, 3, 0., 4.4), (25, -14, -4, 1.9, 3.8))):
        t = np.linspace(0, 1, 40); q = np.stack([-L * t, dr * t * t + np.sin(ph + w - t * 5.2) * 3.2 * t + 1.6 * np.sin(t * 3.1), z * t + 2.4 * np.sin(t * 4 + ph) * t], 1) + s.at((-4.6, 14.2, 1.6))
        s.sheet(q, lambda k: (0.15, 1, .55 + .5 * np.sin(k * 4 + ph)), lambda k: wd * (.42 + .72 * np.sin(min(k * 1.5, 1.35))), 'scarf', wave=.75, phase=ph, notch=.17)
    s.limbs('pants', 'boot', 'trim', 'grip')
    # shirt, belt, coat
    s.lathe([(-1.5, 3.6, 3.6, 0), (1.5, 4.3, 4.3, 0), (7, 4.7, 5.1, .2), (11.5, 4.9, 5.9, .4), (14, 3.8, 5.0, .4), (15.6, 2.4, 2.6, .5)], 'shirt')
    s.lathe([(-3.0, 3.4, 4.2, -.1), (0, 4.5, 4.6, 0), (2.2, 4.4, 4.45, 0)], 'pants', new=False)
    s.lathe([(1.2, 4.75, 4.75, 0), (2.4, 4.95, 4.95, 0), (3.5, 4.75, 4.75, 0)], 'grip'); c.hull(s.at((5.1, 2.4, 0)), slab(.5, 1.5, 1.6, .5), 'trim', R=s.Tw); c.hull(s.at((5.5, 2.4, 0)), slab(.35, .8, .9, .3), 'grip', R=s.Tw)
    low = p.get('low')
    if low: jersey(s)
    else: coat(s, fl)
    left, dl = s.sleeve(-1, 'coat', 'skin', 'shirt'); right, dr = s.sleeve(1, 'coat', 'skin', 'shirt')
    s.off = s.hilt = s.tip = right
    hold = p.get('hold', 'both')
    if hold in ('both', 'gun'): hero.pistol(s, left + V(1.2, 0, 0) * .6, p['aim']); u = rot('z', p['aim']) @ V(.25, 1, 0); s.hand(left - dl * .8, rot('z', p['aim']) @ V(1, 0, 0), u, -1, curl=1.0, k=1.2)
    else: s.hand(left, p.get('dirL', dl), p.get('upL', (0, 0, 1) if abs(dl[2]) < .7 else (0, 1, 0)), -1, curl=p.get('curlL', .35), spread=p.get('spreadL', 0), thumb=p.get('thumbL', .5))
    if hold in ('both', 'dagger'): B = rot('z', p['blade'][1]); (hero.brush if low == 'court' else hero.dagger)(s, right, p['blade'][1]); s.hand(right - B @ V(0, 0, 0), B @ V(0, -1, 0) if p['blade'][1] > -100 else B @ V(0, 1, 0), B @ V(1, 0, 0), 1, curl=1.0)
    else: s.hand(right, p.get('dirR', dr), p.get('upR', (0, 0, -1) if abs(dr[2]) < .7 else (0, 1, 0)), 1, curl=p.get('curlR', .35), spread=p.get('spreadR', 0), thumb=p.get('thumbR', .5))
    c.tube([s.at((.6, 13.6, 0)), s.neck + s.U @ V(.8, 5, 0)], [3.0, 2.8], 'skin'); wrap(s)
    if low: c.tube([s.neck + s.T @ around(q, -2.9, (7.5, 8.2), .4, -1.4) for q in np.linspace(0, 2 * np.pi, 48)], [.5], 'salt')     # the sea left a hem
    # head
    s.skull_(size=(7.5, 7.9, 7.2), jaw=.24, chin=1.0); h = s.h; k = p.get('eye', {})
    for sg in (-1, 1): s.eye(25 * sg, -3, sg, 'iris', '_ink', 'hair', **({'thick': .7, 'open_': .86 if p['eyes'] == 'open' else .7 if p['eyes'] == 'fierce' else .1, 'angry': .8 if p['eyes'] == 'fierce' else .12} | k))
    c.blob(s.h(s.on(0, -15, .35)[0]), (1.35, 1.0, 1.55), 'skin', R=s.Hd); s.mouth(p.get('mouth', 'smirk'), el=-39)
    ch = [s.h(s.on(a, -66 + abs(a) * .10, .15)[0]) for a in np.linspace(-46, 46, 15)]; c.tube(ch, [.2, .6, .95, .6, .2], 'hair', sides=12)                                         # a short beard
    for sg in (-1, 1): c.blob(h((-.6, -1.2, 7.2 * sg)), (1.5, 2.2, 1.0), 'skin', R=s.Hd); c.tube([h(V(-.6 + 1.0 * np.sin(a), -4.4 - 1.0 * np.cos(a), 7.6 * sg)) for a in np.linspace(0, 2 * np.pi, 16)], [.32], 'trim', sides=8)
    o = V(-3.6, 7.0, 0); r = V(12.4, 12.0, 12.4); c.blob(h(o), r * .93, 'hair', R=s.Hd, new=True); n = 760; rg = np.random.default_rng(5)
    for i in range(n):
        y = 1 - 2 * (i + .5) / n; a = i * 2.399963; d = V(np.sqrt(1 - y * y) * np.cos(a), y, np.sqrt(1 - y * y) * np.sin(a)); q = o + d * r * (.95 + .05 * rg.random())
        if q[0] > 3.2 and q[1] < 6.0 - .03 * q[2] ** 2 and abs(q[2]) < 8.2: continue
        c.blob(h(q), 1.25 + .75 * rg.random(), 'hair', new=False)
    for x, y in ((3.4, 8.0), (7.4, 5.4)):                                                    # two cartridges of the pistol
        z = np.sqrt(max(0, 1 - (x / 12.4) ** 2 - (y / 12) ** 2)) * 12.4; a = V(x, y, z - .4); d = unit(V(.42, .80, .16)); q = lambda t: h(o + a + d * t)
        c.tube([q(-2.2), q(3.4)], [1.55], 'trim'); c.tube([q(-2.8), q(-2.2)], [1.8], 'trim'); c.tube([q(3.6), q(5.0), q(6.8)], [1.5, 1.3, .35], 'edge')


def machine(s):
    """Her arm: a plate on the shoulder, a dark joint, a forearm of rings and a hand of steel. whip: the forearm has come apart into a chain."""
    c, p = s.c, s.p; sh = s.sh[1] + s.Tw @ V(0, .4, 1.8); el, hand = ik(sh, s.hands[1], 8.2, 9.6, p['elbowR']); d = unit(hand - el); up = V(*p.get('upR', (0, 1, 0) if abs(d[1]) < .8 else (1, 0, 0))); up = unit(up - d * (d @ up)); B = np.stack([d, up, np.cross(d, up)], 1)
    o = [el]; q = lambda x, y=0, z=0: o[0] + B @ V(x, y, z)
    def ringed(x, r, half, mat, bev=.5):
        a = np.linspace(0, 2 * np.pi, 40, endpoint=False); prof = ((-half, r - 1.4), (-half, r - bev), (-half + bev, r), (half - bev, r), (half, r - bev), (half, r - 1.4)); new = True
        for (x0, r0), (x1, r1) in zip(prof, prof[1:]): c.surface([[q(x + X, k * np.cos(b), k * np.sin(b)) for b in a] for X, k in ((x0, r0), (x1, r1))], mat, closed=True, new=new); new = False
    c.tube([sh, el], [2.3, 2.1], 'dark'); u = unit(el - sh)
    for t in (.45, .62, .79): c.tube([lerp(sh, el, t) - u * .35, lerp(sh, el, t) + u * .35], [2.75], 'iron', sides=20)
    c.blob(sh + s.Tw @ V(-.2, 1.2, .6), (5.0, 4.6, 4.4), 'plate', R=s.Tw); c.tube([sh + s.Tw @ V(-.2 + 4.6 * np.cos(a), -1.2, .6 + 4.1 * np.sin(a)) for a in np.linspace(0, 2 * np.pi, 36)], [.7], 'trim', sides=10); c.blob(sh + s.Tw @ V(.4, 1.4, 4.9), (1.3, 1.3, .7), 'trim', R=s.Tw)
    c.blob(el, 3.1, 'iron'); c.tube([el - B[:, 2] * 3.2, el + B[:, 2] * 3.2], [1.3], 'trim')
    if p.get('whip') is None: c.tube([q(1), q(9)], [2.9], 'dark'); ringed(2.6, 4.0, 1.5, 'plate'); ringed(6.1, 4.4, 1.5, 'plate')
    else:
        k = p['whip']; ringed(3.4, 4.2, 2.2, 'plate'); ringed(6.0, 4.4, .5, 'teal'); c.blob(q(6.6), 2.6, 'lamp'); path = p.get('chain')
        pts = [V(*v) for v in smooth_path(path(q(7)), 60)] if path else [q(7 + (3 + 44 * k) * t, 7 * np.sin(t * 6.6) * (1 - t) * k) for t in np.linspace(0, 1, 40)]
        partner.links(c, pts)
        if path: d = unit(pts[-1] - pts[-4]); up = unit(up - d * (d @ up)); B = np.stack([d, up, np.cross(d, up)], 1)
        o[0] = pts[-1] - B @ V(8.4, 0, 0)
    ringed(9.2, 4.9, 1.2, 'teal', .4); k = 1.45; w = q(11.8); s.hands[1] = w; s.fist = q(17); c.tube([q(9), q(11)], [2.7], 'dark')
    curl = .06 if p.get('open') else p.get('curlR', 1.); n = len(c.meshes); s.hand(w, d, up, 1, curl=curl, skin='fist', k=k, thumb=p.get('thumbR', .3 if p.get('open') else 1.), spread=.5 if p.get('open') else 0.)
    c.hull(w + B @ V(.8, 0, -1.5), slab(2.6, 3.2, 1.0, .8), 'plate', R=B); palm = np.cross(up, d) * -1
    for y in (1.65, .55, -.55, -1.6): c.blob(w + (d * 2.3 + up * y) * k, 1.42, 'iron')
    if p.get('open'):
        for y, L in ((1.65, 2.5), (.55, 2.8), (-.55, 2.6), (-1.6, 2.0)): c.blob(w + (d * (2.3 + L * 1.72) + up * y * 1.22 + palm * L * .20) * k, 1.15, 'lamp')
    return q, d


def hair_strip(s, pts, w0, mat='hair', lift=0., new=True):
    s.c.tube([s.h(V(*q)) for q in pts], w0, mat, curve=True, new=new, sides=14)


def suit(s, fl):
    """The suit that Riva borrowed from a doorman: wide lapels, two rows of buttons and a teal tie."""
    c = s.c; P = s.lathe([(-6.6, 7.0 + fl, 7.6, -.6), (-2.4, 5.9, 6.5, -.3), (1.6, 4.9, 5.2, 0), (5, 4.8, 5.0, .1), (8.6, 5.6, 5.7, .5), (11.6, 5.1, 6.1, .3), (13.6, 3.9, 5.2, .3), (15, 2.7, 3.2, .4)], 'suit', 14, 346, n=60)
    for y0, y1, n in ((2.6, 8, 1.4), (8, 13.2, 3.2)): c.poly([s.at(v) for v in ((5.15, y0, n - .8), (6.35 if y1 < 9 else 5.5, y1, n), (6.35 if y1 < 9 else 5.5, y1, -n), (5.15, y0, .8 - n))], 'shirt')
    c.tube([s.at((6.0, 12.4, 0)), s.at((6.75, 8.4, .2)), s.at((5.7, 3.4, .3))], [.8, 1.35, .5], 'tie', curve=True)
    for sg in (-1, 1):
        c.poly([s.at(v) for v in ((5.0, 13.4, 1.8 * sg), (5.9, 11.0, 4.6 * sg), (6.5, 7.8, 3.6 * sg), (5.4, 3.6, 1.0 * sg))], 'suit')
        for y in (-.6, 2.6): c.blob(s.at((5.6 if y < 0 else 5.2, y, 2.9 * sg)), .55, 'trim')
    c.tube(P[0], [.35], 'suit', sides=8)


def riva_dress(s):
    c, p = s.c, s.p; w = p['wind'] * 2 * np.pi; fl = p['flare']; worn = p.get('worn'); s.sunny = p.get('sunny', 1); c.mats.update(FACE)
    # cape
    m, n = 34, 60; P = np.zeros((m, n, 3)); long = p.get('cape', 24.)
    for i, t in enumerate(np.linspace(0, 1, m)):
        for j, u in enumerate(np.linspace(-1, 1, n)):
            a = u * np.radians(94 - 14 * t); f = np.sin(u * 13 + w * .5) * (.25 + 1.5 * t) + np.sin(u * 6 + 1) * 1.1 * t; rr = 7.2 + (5.0 + 7 * fl) * t ** .8 + f
            P[i, j] = s.neck + s.T @ V(-rr * np.cos(a) * (.82 + .12 * t) - (3 + 13 * fl) * t * t, .6 - 2.6 * np.sin(min(t * 6, 1.57)) * (abs(u) ** 2 * .8 + .2) - (long - 9 * fl) * t + 1.7 * np.sin(w - 4 * t + u) * t, rr * np.sin(a) * (1.0 + .10 * t))
    if p.get('cape', 1): c.surface(P, 'scarf'); c.tube(P[-1], [.5], 'trim', sides=8)
    if worn: partner.shield(s, s.at((-9.4, 6.4, .5)), 8, back=True)
    s.limbs('pants', 'boot', 'dark', 'grip', high=.42, knee='dark')
    s.lathe([(-3.0, 3.6, 4.4, -.1), (0, 4.7, 5.0, 0), (3, 4.2, 4.2, 0)], 'pants', new=False); s.lathe([(1.0, 4.2, 4.2, 0), (5, 4.0, 4.1, .1), (8.6, 5.0, 5.0, .5), (11.4, 4.6, 5.4, .3), (13.4, 3.4, 4.6, .3), (15, 2.1, 2.2, .4)], 'shirt')
    s.lathe([(1.4, 4.7, 4.7, 0), (2.4, 4.9, 4.9, 0), (3.4, 4.6, 4.6, 0)], 'grip'); c.hull(s.at((4.9, 2.4, 0)), slab(.5, 1.3, 1.5, .4), 'trim', R=s.Tw)
    court = p.get('court')
    if court: suit(s, fl)
    else: s.lathe([(3.0, 4.5, 4.4, .1), (6, 4.45, 4.5, .3), (9.2, 5.2, 5.2, .6)], 'pants', -46, 46, n=26)
    for z in () if court else (3.0, -3.0): c.tube([s.at((5.2, 9.2, z)), s.at((4.6, 12.4, z * 1.1)), s.at((1.5, 14.4, z * 1.2)), s.at((-3.4, 12.5, z * 1.1))], [.85], 'pants', curve=True); c.blob(s.at((5.7, 8.9, z)), .75, 'trim')
    if not court: c.hull(s.at((4.9, 6.2, 0)), slab(.4, 1.3, 1.9, .3), 'pants', R=s.Tw)
    left, dl = s.sleeve(-1, 'suit' if court else 'shirt', 'skin', 'shirt', roll=.74 if court else .12)
    if court: c.hull(s.sh[-1] + s.Tw @ V(0, 1.0, -.6), slab(3.9, 2.0, 4.2, 1.3), 'suit', R=s.Tw)                 # shoulders of somebody else
    if not worn: partner.shield(s, left + s.T @ V(2.4, 0, 1.0), p.get('shield_turn', -12)); s.hand(left, V(0, 0, 1), V(0, 1, 0), -1)
    elif p.get('bowl'): bowl(s, V(*p['bowl_at']) if 'bowl_at' in p else (left + s.hands[1]) / 2 + V(2.6, 1.0, 0)); s.hand(left, p.get('dirL', V(1, .1, .5)), p.get('upL', V(0, 1, .0)), -1, curl=.45, thumb=.2)
    else: s.hand(left, p.get('dirL', dl), p.get('upL', (0, 0, 1) if abs(dl[2]) < .7 else (0, 1, 0)), -1, curl=p.get('curlL', .4), spread=p.get('spreadL', 0), thumb=p.get('thumbL', .5))
    q, d = machine(s); s.off = s.tip = s.fist; s.hilt = q(4)
    c.tube([s.at((.4, 12.6, 0)), s.neck + s.U @ V(.8, 5, 0)], [2.5, 2.3], 'skin'); wrap(s, rows=((-1.8, 1.8, -1.3, .3), (-.1, 1.5, -1.0, -.3))); c.blob(s.neck + s.T @ V(6.6, -2.3, 1.4), 1.5, 'trim'); c.blob(s.neck + s.T @ V(7.6, -2.3, 1.4), .8, 'lamp')
    s.skull_(size=(7.3, 7.7, 7.2), jaw=.36, chin=.9); h = s.h; k = p.get('eye', {})
    for sg in (-1, 1): s.eye(26 * sg, -5, sg, 'iris', '_ink', 'brow', **({'thick': .42, 'k': 1.06, 'lashes': True, 'open_': .92 if p['eyes'] == 'open' else .74 if p['eyes'] == 'fierce' else .1, 'angry': .7 if p['eyes'] == 'fierce' else 0} | k)); c.blob(h((-.6, -1.2, 7.1 * sg)), (1.4, 2.0, .9), 'skin', R=s.Hd)
    c.blob(h(s.on(0, -17, .1)[0]), (.95, .7, .9), 'skin', R=s.Hd, new=False); s.mouth(p.get('mouth', 'smile'), k=.9, el=-41)
    for sg in (-1, 1): q_, n_, u_, w_ = s.on(43 * sg, -27); c.blob(h(q_), (.12, .75, 1.3), '_blush', R=s.Hd @ np.stack([n_, u_, w_], 1))
    hair(s, w)


def hair(s, w):
    """Blonde locks that all start at the crown, a fringe to one side and a ponytail."""
    c = s.c; h = s.h; o = V(.2, .8, 0); knot = V(-7.6, 7.6, 0); rg = np.random.default_rng(3)
    c.blob(h((-1.6, 2.2, 0)), (8.2, 7.9, 8.0), 'hair', R=s.Hd); c.blob(h((-3.6, -1.6, 0)), (5.8, 6.0, 7.2), 'hair', R=s.Hd, new=False)
    for i in range(30):                                                                      # combed back from the hairline to the knot
        a = -np.pi * .5 + (i + .5) / 30 * np.pi; a *= 1.24; st = V(4.8 * np.cos(a) + (1.2 if abs(a) < 1 else -.6), 7.7 - 7.0 * (abs(a) / 1.95) ** 1.6, 8.0 * np.sin(a)); mid = st * .5 + knot * .5; mid = o + unit(mid - o) * (9.1 + .5 * rg.random())
        hair_strip(s, (st, st * .8 + mid * .3 + V(-.3, .3, 0), mid, knot + V(0, 0, st[2] * .12)), [.6, 1.5, 1.7, 1.0], new=True)
    for z0, z1, x1, y1, r in ((-3.4, -7.6, 3.4, -2.6, 1.5), (-2.8, -6.2, 5.6, .4, 1.6), (-2.2, -4.0, 7.8, 3.0, 1.5), (-1.6, .8, 9.2, 3.4, 1.7), (-1.2, 3.0, 8.9, 2.2, 1.9), (-.4, 5.0, 7.4, .6, 1.9), (.8, 6.9, 5.2, -1.4, 1.8), (2.4, 7.9, 3.2, -4.0, 1.6)):      # the fringe, parted on her left
        hair_strip(s, ((1.2, 9.6, z0), (5.4, 9.4, (z0 * .6 + z1 * .4)), (max(x1, 6.0) + .4 * (abs(z1) < 6), 5.6, z1 * .84), (x1, y1, z1)), [1.4, r, r * .86, .16])
    for sg in (-1, 1): hair_strip(s, ((.6, 8.6, 5.2 * sg), (2.4, 4.6, 7.9 * sg), (2.6, -1.6, 8.2 * sg), (2.6, -5.4, 7.6 * sg), (3.2, -8.6, 6.8 * sg)), [.7, 1.2, 1.2, .9, .12])
    f = s.p.get('tail', 1.); lag = s.p.get('tail_up', 0.)
    for i in range(15):
        a = i * 2.4; r = .5 + 1.9 * np.sqrt(i / 15); y, z = r * np.cos(a), r * np.sin(a); L = 1 - .06 * (i % 4)
        hair_strip(s, (knot + V(.4, 0, 0) + V(0, y * .35, z * .35), V(-12.5, 10.6 + lag * 2 + .5 * np.sin(w), 0) + V(0, y * 1.15, z * 1.2), V(-18.5 * f, 6.6 + lag * 8 + 1.2 * np.sin(w + 1), .8) + V(0, y * 1.35, z * 1.35), V(-21.6 * f, -.6 + lag * 14 + 2.2 * np.sin(w + 2), 1.6) + V(0, y, z), V((-21.2 - 2 * lag) * f, (-8.4 - 1.4 * (i % 3)) * L + lag * 21, 1.8) + V(0, y * .4, z * .5)), [1.3, 1.9, 1.75, 1.35, .15])
    c.tube([h(knot + V(-.6, 0, 0) + V(.6 * np.sin(a) * 0, 2.5 * np.cos(a), 2.5 * np.sin(a))) for a in np.linspace(0, 2 * np.pi, 24)], [.95], 'teal', sides=12)


def bowl(s, at, r=5.2):
    c = s.c; a = np.arange(40) * np.pi / 20; prof = [(0, 1.6), (.5, 2.2), (1.6, 3.9), (3.0, 4.9), (4.2, 5.2)]; k = r / 5.2
    c.surface([[at + V(q * np.cos(b), y, q * np.sin(b)) * k for b in a] for y, q in prof], 'enamel', closed=True); c.tube([at + V(5.2 * np.cos(b), 4.2, 5.2 * np.sin(b)) * k for b in np.linspace(0, 2 * np.pi, 40)], [.34 * k], '_rim'); c.hull(at + V(0, .2, 0), [((0, 1, 0), .5), ((0, -1, 0), .5)] + [((np.cos(b), 0, np.sin(b)), 2.4 * k) for b in a[::2]], 'enamel')
    c.blob(at + V(0, 3.5, 0) * k, (4.9 * k, .25, 4.9 * k), 'soup')
    for i, (x, z, m) in enumerate(((1.6, 1.2, '_carrot'), (-1.8, .6, '_herb'), (.2, -1.9, '_carrot'), (-.8, 2.4, '_herb'), (2.6, -1.0, '_herb'))): c.blob(at + V(x, 3.75, z) * k, (.8 * k, .3, .6 * k), m)
    c.names.append(('steam', at + V(0, 5, 0)))


def figure(p, build, mats, dress):
    c = Model(rig.W, rig.H, rig.OX, rig.OY, yaw=30, pitch=8); c.world = np.eye(3) * rig.SIZE_UP; s = Body(c, p, rig.BUILD | build); c.mats.update(rig.MATS | mats); dress(s); c.body = s; return c


TAU = hero.MATS | {'lapel': (R('142044', '1e3a78', '2c60a8', '4688cc'), .1), '_lip': (R('1c0a10', '4c1a20', '8c3c3c'), .1), 'iris': (R('2c1420', '5c2c1c', '94502c', 'c88040'), .3, .1), 'skin': (hero.MATS['skin'][0], .3, .16), 'hair': (hero.MATS['hair'][0], .1, .02)}
RIVA = partner.MATS | {'iris': (R('0c3440', '18707c', '34b0a8', '90ecd4'), .4, .1), 'brow': (R('5c3014', '8c5020', 'b07030'), .1), '_blush': (R('b06850', 'e88868', 'f8a088'), 0, .1), '_rim': (R('244878', '3c70b0', '6ca0dc'), .4), '_carrot': (R('a04418', 'e87830', 'ffb060'), .2), '_herb': (R('1c5030', '3c9048', '80c860'), .1)}
tau = lambda **kw: figure(rig.pose(**kw), hero.BUILD, TAU, tau_dress)
riva = lambda **kw: figure(rig.pose(**kw), partner.BUILD, RIVA, riva_dress)


def cast(module, p, call=None):
    """Any other figure of the game in one of its poses."""
    from model import record
    if module.__name__ == 'another': import champion; return record(champion, lambda: module.draw(p))
    return record(module, call or (lambda: module.draw(p)))
