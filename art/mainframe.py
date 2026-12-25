"""Mainframe: every screen the alley ever threw away, stacked up around the one that still sees."""
import numpy as np
from raster import Canvas, bezier, lerp, mix, rot, slab, hexc
from neon import PINK, R, STREET, axes, bolt, disc, drone, orb, pose as make, sheet

MATS = STREET | {
    'beige': (R('30203c', '6c5460', 'ac9484', 'e0ccac', 'fff8dc'), .3),
    'case':  (R('14122c', '282850', '444a80', '7880b4', 'c0ccec'), .4),
    'rack':  (R('0e0c20', '1c1a3a', '302e5c', '504e88', '8c8cc0'), .5),
    'wood':  (R('28142c', '542c3c', '8c4c48', 'c47c58', 'f0b888'), .4),
    'dark':  (R('0c0a1c', '18183a', '28305c', '405080'), .4),
    'white': (R('d8f4f8'), 'glow'), 'bright': (R('ffffff'), 'glow'), 'pupil': (R('180828'), 'glow'), 'night': (R('10204c'), 'glow'), 'blue': (R('2c58c8'), 'glow'), 'deep': (R('500c40'), 'glow'),
}
W, H, OX, OY = 208, 150, 112, 14
SIZE = (W, H, OX, OY)
BASE = dict(pos=(0, 0, 0), sway=0.0, lean=0, look=(0, 0), lid=0.0, iris=1.0, hue='cy', gun=0.0, charge=0.0, beam=0.0, armN=(26, 40, 40), armF=(32, 66, -32), claw=.4, legs=0.0, tv=0,
            fly=0.0, spin=0.0, off=0.0, fall=0.0, dish=0.0, phase=0.0)
# the other screens: where, how large, how they are turned, what they are made of
SETS = [((2, 20, 15), (11, 9, 12), (-8, 4), 'wood', 0), ((1, 21, -13), (11, 10, 12), (4, -5), 'beige', 1), ((-2, 88, 11), (9, 7.6, 10), (-14, 9), 'beige', 2), ((-1, 88, -10), (9, 7, 9), (8, -7), 'case', 3), ((-3, 102, 0), (7, 6, 8), (-6, -10), 'wood', 4)]


def pose(**kw): return make(BASE, **kw)


def draw(p):
    c = Canvas(W, H, OX, OY, yaw=34, pitch=9, mirror=True)
    o = np.array(p['pos'], float); fall = p['fall']
    def at(v):                                                # the tower bends, more so at the top
        v = np.array(v, float); u = v[1] / 90
        return o + (v[0] + p['lean'] * u * u + 1.2 * p['lean'] * u, v[1], v[2] + p['sway'] * u * u)
    tilt = lambda y: rot('z', -p['lean'] * (.35 + y / 90)) @ rot('x', p['sway'] * y / 90)

    # it walks on what it was plugged in with
    for i, (x, z) in enumerate(((-19, -20), (12, -27), (-29, 4), (25, -13), (-19, 25), (26, 15), (6, 33))):
        w = np.sin(p['phase'] * 2 * np.pi + i * 2.1); base = at((x * .25, 12, z * .3)); foot = np.array([x + p['legs'] * 3 * w, 0, z]) + o * (.5, 0, .5)
        c.tube(bezier([base, lerp(base, foot, .45) + (0, 13 + 2 * w, 0), foot + (0, 7, 0), foot + (x * .10, 1.4, z * .10)], 11), [3.6, 3.0, 2.4], 'rubber' if i % 2 else 'black')
        d = np.array([x, 0, z], float); d /= np.linalg.norm(d); e = foot + (x * .10, 1.8, z * .10); c.tube([e, e + d * 3], [3.0], 'steel')
        for s in (-1, 1): q = e + d * 4 + np.cross(d, (0, 1, 0)) * 1.4 * s; c.tube([q, q + d * 3.4], [.7], 'chrome')

    def arm(hand, s):
        hand = np.array(hand, float) + o; sh = at((-1, 52, 20 * s)); d0 = hand - sh
        c.blob(sh, 6, 'steel'); pts = bezier([sh, sh + (-12, 8, 15 * s), lerp(sh, hand, .55) + (-6, -20, 9 * s), hand], 15)
        c.tube(pts, [4.0, 3.6, 3.2], 'rubber')
        for k in (3, 6, 9, 12): c.tube([lerp(pts[k], pts[k + 1], t) for t in (.1, .7)], [4.1], 'steel' if k % 2 else ('mg0' if p['hue'] == 'mg' else 'cy0'))
        d = pts[-1] - pts[-3]; d /= np.linalg.norm(d) + 1e-6; n = np.cross(d, (0, 0, 1)); n /= np.linalg.norm(n) + 1e-6
        c.blob(hand + d * 2, 5.0, 'chrome'); m = hand + d * 9
        for k, a in enumerate((0, 2.1, 4.2)):                 # three fingers around a lamp
            r = n * np.cos(a) + np.cross(d, n) * np.sin(a); g = 3.4 + 4.6 * p['claw']
            c.tube([hand + d * 3 + r * 3, hand + d * 8 + r * g, hand + d * (14 - 3 * p['claw']) + r * (g - 2.6)], [2.2, 1.9, .8], 'steel')
        if p['off'] < .5: orb(c, m, 2.0 + 1.6 * p['claw'], p['hue'])
        return m
    far = arm(p['armF'], -1)

    def screen(pos, size, turn, mat, k):
        x, y, z = size; v = np.array(pos, float)
        drop = fall * max(v[1] - 30, 0) / 72
        if drop > 0: v = v + (24 * drop * (1 if k % 2 else -.8), -(v[1] - y - 1) * min(drop * 1.25, 1), 20 * drop * (1 if v[2] > 0 else -1))
        q = at(v); T = tilt(v[1]) @ rot('y', turn[0] - 14) @ rot('x', turn[1] + 60 * drop * (1 if k % 2 else -1)); f = lambda u: q + T @ np.array(u, float)
        c.hull(q, slab(x, y, z, 2.2), mat, R=T); c.hull(f((-x * .8, 0, 0)), slab(x * .7, y * .72, z * .72, 2), 'case', R=T)
        if mat == 'wood': c.hull(f((x - .3, 0, 0)), slab(.9, y - 1, z - 1, .5), 'black', R=T)
        gx = x + .4; w = z * .66; off = z * .20
        c.hull(f((gx, .3, off)), slab(1.0, y * .74, w, 1.2), 'dark', R=T)
        for a in (-.4, .3): c.blob(f((gx + .2, y * a, -z * .72)), 1.3, 'chrome')
        if p['off'] > .5: return
        g = lambda u, vv: f((gx + 1.2, .3 + u * y * .7, off + vv * w)); tv = int(p['tv']); s = (k + tv) % 5; hot = p['hue'] == 'mg'
        c.hull(f((gx + .3, .3, off)), slab(1.0, y * .66, w * .9, .8), 'deep' if hot else 'night', R=T)
        one, two = ('mg1', 'mg2') if hot else (('cy1', 'cy2') if k % 2 else ('mg1', 'ye1'))
        if hot: c.tube([g(.6, 0), g(-.15, 0)], [1.3], one); c.blob(g(-.62, 0), 1.3, one)                      # all of them warn
        elif s == 0:
            for i in range(4): c.tube([g(-.6, .66 - .44 * i), g(-.4 + (.9, .3, .7, .1)[(i + tv) % 4], .66 - .44 * i)], [1.2], one)
        elif s == 1: c.tube([g(.5 * np.sin(i * 1.35 + tv), .8 - .2 * i) for i in range(9)], [.9], one)
        elif s == 2:
            for i in (-.4, .4): c.blob(g(.32, i), 1.3, two)
            c.tube([g(-.15, .55), g(-.5, .2), g(-.5, -.2), g(-.15, -.55)], [.9], one)
        elif s == 3:
            for i in range(3): c.tube([g(.5 - .5 * i, .7), g(.5 - .5 * i, (-.6, .1, -.3)[i])], [.9], two if i == 0 else one)
        else: c.tube([g(.5, .5), g(-.5, -.5)], [1.0], one); c.tube([g(-.5, .5), g(.5, -.5)], [1.0], one)

    # a rack full of blinking things holds it all together
    c.hull(at((-5, 9, 0)), slab(14, 5, 22, 2), 'rack'); c.hull(at((-8, 46, 0)), slab(10, 40, 15, 2), 'rack', R=tilt(46))
    for i in range(5): c.tube(bezier([at((-6, 26 + 11 * i, 16)), at((0, 21 + 9 * i, 25 + 2 * (i % 2))), at((4, 34 + 9 * i, 17))], 9), [1.5], ('rubber', 'mg0' if p['off'] < .5 else 'rubber', 'steel', 'rust', 'rubber')[i])
    for s in SETS: screen(*s)
    # antenna and dish
    if fall < .5:
        top = at((-3, 107, 0)); T = tilt(107)
        for z, L in ((-1, 17), (1, 13)): e = top + T @ np.array([-3, L, 11 * z]); c.tube([top, e], [1.0, .7], 'chrome'); c.blob(e, 1.6, 'mg1' if p['off'] < .5 else 'steel')
    dq = at((-7, 78, 25)); D = tilt(78) @ rot('y', -38 + 40 * p['dish']) @ rot('z', 24)
    c.tube([at((-7, 70, 15)), dq], [2.0], 'steel'); c.hull(dq, disc(1.6, 9.0, 16), 'beige', R=D); c.hull(dq + D @ np.array([1.4, 0, 0]), disc(.8, 6.6, 14), 'case', R=D); c.tube([dq, dq + D @ np.array([7, 0, 0])], [.9], 'chrome'); c.blob(dq + D @ np.array([7.5, 0, 0]), 1.6, 'rust')

    # the great screen and the eye
    E = tilt(54) @ rot('y', -17); m = at((5, 54, 0)); f = lambda v: m + E @ np.array(v, float)
    c.hull(f((-3, 0, 0)), slab(13, 23, 27, 4), 'case', R=E); c.hull(f((8.4, 0, 0)), slab(3.4, 22, 26, 3), 'beige', R=E); c.hull(f((11.2, 1, 0)), slab(1.6, 18, 22, 3), 'black', R=E)
    for i in range(3): c.blob(f((12.2, -20, 19 - 5 * i)), 1.3, ('mg1', 'ye1', 'cy1')[i] if p['off'] < .5 else 'steel')
    c.tube([f((12, -20, -8)), f((12, -20, -20))], [1.0], 'black')
    tip = f((14, 1, 0))
    if p['off'] > .5:
        c.hull(f((12.4, 1, 0)), slab(1.0, 15.6, 19.6, 3), 'dark', R=E)
        c.tube([f((13.6, 7, 9)), f((13.6, 1, 1)), f((13.6, 4, -4)), f((13.6, -8, -11))], [.8], 'steel'); c.tube([f((13.6, 1, 1)), f((13.6, -9, 5))], [.8], 'steel')
        if fall < 1: c.tube([f((13.8, 1, 13)), f((13.8, 1, -13))], [.8], 'white')
    else:
        hot = p['hue'] == 'mg'
        c.hull(f((12.4, 1, 0)), slab(1.0, 15.6, 19.6, 3), 'deep' if hot else 'night', R=E)
        for y in (-12, -8, -4, 4, 8, 12): c.tube([f((13.2, 1 + y, 18.4)), f((13.2, 1 + y, -18.4))], [.45], 'mg0' if hot else 'blue')
        op = max(1 - p['lid'], .06); L, r = 17.0, 12.4 * op
        # an almond in slices, so that the lids can close
        ys = lambda z: r * (1 - (z / L) ** 2) ** .75
        zs = np.linspace(-L + .3, L - .3, 23)
        for a, b in zip(zs, zs[1:]): c.poly([f((14.0, 1 + ys(a), a)), f((14.0, 1 + ys(b), b)), f((14.0, 1 - ys(b), b)), f((14.0, 1 - ys(a), a))], 'white')
        ly, lz = p['look']; q = p['iris']
        for k, (rad, mat) in enumerate(((9.4, p['hue'] + '0'), (8.0, p['hue'] + '1'), (4.6 * q, 'pupil'))):
            cz = lz; pts = []
            for t in np.linspace(0, 2 * np.pi, 21)[:-1]:
                z = np.clip(cz + rad * np.cos(t), -L + 1, L - 1); y = np.clip(ly + rad * np.sin(t), -ys(z), ys(z)); pts.append(f((14.4 + .4 * k, 1 + y, z)))
            c.poly(pts, mat)
        if op > .4: c.blob(f((16, 1 + ly + 3.6, lz + 3.4)), 1.7, 'bright')
        for u in (1, -1): c.tube([f((14.6, 1 + u * ys(z), z)) for z in np.linspace(-L, L, 15)], [1.2], 'mg1' if hot else 'cy1')
        if hot: c.tube([f((15, 1 + r + 6, 14)), f((15.4, 1 + r * .6 + 2.4, 0)), f((15, 1 + r + 6, -14))], [1.8], 'mg2')        # a brow of light
        gz = p['gun']                                         # and out of the eye comes the rail
        if gz > .05:
            n = lambda x, y, z: f((15 + x, 1 + ly + y, lz + z)); G = 22 * gz
            for y, z in ((4.2, 0), (-4.2, 0)): c.tube([n(0, y, z), n(G, y, z)], [2.4, 2.0], 'chrome')
            for x in np.linspace(.2, .92, 4): c.hull(n(G * x, 0, 0), disc(1.0, 6.4, 12), 'steel', R=E); 
            tip = n(G + 3, 0, 0)
            if p['charge'] > 0: bolt(c, n(2, 0, 3), n(G, 0, 3), 1.6 * p['charge'], 'mg'); orb(c, tip, 7.5 * p['charge'], 'mg')
            if p['beam'] > 0: bolt(c, tip, tip + (60, -8, 0), 5.4 * p['beam'], 'mg')
        elif p['charge'] > 0: tip = f((18, 1 + ly, lz)); orb(c, tip, 7 * p['charge'], p['hue'])
    near = arm(p['armN'], 1)
    if p['fly'] > 0:
        u = p['fly']
        for i, s in enumerate((-1, 1)): drone(c, at((lerp(0., 26., u), lerp(84., 100., u) + 7 * i, lerp(18., 24., u) * s)), p['spin'] + i, 'cy', .7 + .4 * u)
    c.cut(H - OY + 4)
    img, twin = c.finish(MATS, front=-1, ember=PINK); ax = axes(c, H, OX, OY)
    return img, twin, dict(hilt=ax(f((14, 1, 0))), tip=ax(tip), off=ax(near))


def frames():
    F = {'idle': []}
    for i in range(6):                                        # the eye looks left, looks right and blinks
        t = i / 6; s, k = np.sin(2 * np.pi * t), np.cos(2 * np.pi * t)
        F['idle'].append(pose(sway=2.4 * s, lean=.8 * k, look=(0, (0, 4, 4, 0, -4, -3)[i]), lid=1. if i == 3 else .12, tv=i // 3, phase=t, legs=.4, dish=.3 * s, armN=(26 + 2 * k, 40 + 2 * s, 40), armF=(32 - 2 * k, 66 - 2 * s, -32), claw=.4 + .25 * s))
    idle = F['idle'][0]
    a = pose(pos=(-4, 0, 0), lean=-5, look=(0, 3), lid=.4, iris=.6, charge=1, armN=(14, 22, 48), armF=(14, 82, -34), claw=1, tv=1, legs=1)
    F['gather'] = [mix(idle, a, t) | dict(charge=u, tv=i % 2, phase=i / 4, hue='cy') for i, (t, u) in enumerate(((.4, 0.), (.8, .3), (1, .65), (1, 1.)))]
    b = pose(pos=(5, 0, 0), lean=8, look=(0, 3), lid=0, iris=1.4, charge=1.35, armN=(38, 38, 34), armF=(44, 58, -28), claw=1.3, tv=2, legs=1, phase=.5)
    F['cast'] = [b, b | dict(charge=.7, claw=1), mix(b, idle, .5) | dict(charge=0, tv=2), mix(b, idle, .8) | dict(charge=0, tv=0)]
    v = pose(lean=-2, look=(6, 0), lid=0, armN=(8, 22, 50), armF=(24, 98, -32), claw=1.4, dish=1, fly=.1, tv=3)
    F['call'] = [mix(idle, v, t) | dict(fly=u, spin=i, tv=3, dish=.3 * i) for i, (t, u) in enumerate(((.5, 0.), (.9, .05), (1, .25), (1, .5)))]
    w = pose(lean=5, look=(0, 3), lid=0, armN=(42, 18, 44), armF=(42, 76, -30), claw=1.4, dish=.5, fly=1, tv=3)
    F['come'] = [w, w | dict(fly=1.12, spin=1), mix(w, idle, .5) | dict(fly=1.25, spin=2), mix(w, idle, .8) | dict(fly=0)]
    # every screen turns red and the eye becomes a gun
    r = pose(pos=(-7, 0, 0), lean=-9, look=(0, 3), lid=.25, iris=.8, hue='mg', gun=1, charge=1.1, armN=(-8, 22, 44), armF=(-2, 34, -38), claw=.2, legs=1.4)
    F['summon'] = [mix(idle, r, t) | dict(hue='mg', gun=g, charge=u, phase=i / 4, lid=l, sway=(-1) ** i * 1.2) for i, (t, g, u, l) in enumerate(((.35, 0., 0., .5), (.7, .45, 0., .3), (1, 1., .5, .2), (1, 1., 1.1, .1)))]
    x = pose(pos=(-3, 0, 0), lean=-6, look=(0, 3), lid=0, hue='mg', gun=.75, charge=1.6, beam=1, armN=(-14, 28, 46), armF=(-8, 40, -40), claw=1.3, legs=2)
    F['erupt'] = [x, x | dict(gun=.5, beam=.75, charge=1.3, lean=-9), x | dict(gun=.4, beam=.3, charge=.6, lean=-10), mix(x, idle, .5) | dict(hue='cy', gun=0, beam=0, charge=0, lid=.7), mix(x, idle, .8) | dict(hue='cy', gun=0, beam=0, charge=0, lid=.3)]
    F['wind'], F['slash'] = F['gather'], F['cast']
    hurt = pose(pos=(-8, 0, 0), lean=-13, sway=-5, look=(0, -5), lid=.75, iris=.5, armN=(2, 22, 50), armF=(18, 90, -36), claw=1.4, tv=4, legs=2)
    F['hurt'] = [hurt, mix(hurt, idle, .5) | dict(lid=.6, tv=4)]
    k1 = pose(pos=(-2, -3, 0), lean=5, sway=6, lid=1, armN=(26, 10, 44), armF=(32, 14, -36), claw=.1, tv=4, legs=1)
    k2 = pose(pos=(0, -9, 0), lean=7, sway=8, off=1, fall=.55, armN=(30, 5, 44), armF=(36, 6, -36), claw=.1)
    F['down'] = [mix(hurt, k1, .6) | dict(lid=1), k1 | dict(off=1), k2, k2 | dict(pos=(0, -13, 0), lean=9, fall=1)]
    return F
