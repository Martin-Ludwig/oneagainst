"""Lich: the king who would not lie down. He rules the Graveyard, reads to his guests and keeps a light burning."""
import numpy as np
from raster import Canvas, bezier, ik, lerp, mix, rot, slab, hexc
from graveyard import BONE, GHOST, R, SOUL, axis, pose as make, rags, sheet, spirit, threads, wisp

MATS = GHOST | BONE | {
    'robe':  (R('190b36', '321660', '562a90', '8448b8', 'c088e4'), .3, -.02),
    'cape':  (R('220a36', '461456', '762670', 'a84284', 'dc80a4'), .3, -.03),
    'under': (R('0e1230', '1a2450', '2c4076', '46689c', '80a8c8'), .2),
    'lining': (R('0a2030', '12384a', '1c5a68', '30888a', '68c4b4'), .1),
    'page':  (R('6a5c70', 'b0a08c', 'e4d4ac', 'fcf4d4', 'ffffff'), .1, .08),
    'cover': (R('2c0c24', '581834', '902c40', 'c4504c', 'f09470'), .4),
    'gem':   (R('1c8c98', '48dcc8', 'c0fff0'), 'glow'),
}
W, H, OX, OY = 196, 150, 104, 14
SIZE = (W, H, OX, OY)

BASE = dict(pos=(0, 0, 0), lean=4, face=30, nod=0, tilt=0, jaw=.08, crown=(0, 0, 0), wave=1.0, phase=0.0, flare=0.0, blow=0.0, glow=0.0,
            handF=(33, 45, -17), staff=(4, 0), orb=.55, handN=(13, 36, 33), palm=0.0, book=(24, 40, 27), open=.8, turn=0.0, eyes='open', fire=0.0, howl=0.0, guests=0.0, flat=0.0, robe=1.0)


def pose(**kw): return make(BASE, **kw)


def draw(p):
    c = Canvas(W, H, OX, OY, yaw=36, pitch=9, mirror=True)
    a0 = 2 * np.pi * p['phase']; fl = p['flat']
    o = np.array(p['pos'], float); T = rot('z', -p['lean'])
    TOP = 61 * (1 - .74 * fl); at = lambda v: o + T @ np.array(v, float)
    low = lambda y: y * TOP / 61              # heights shrink when he falls into himself

    # the robe: narrow in the waist, wide on the ground, open in front
    def robe(u, v):
        a = 2 * np.pi * u - np.pi; w = max(v - .30, 0) / .70
        r = np.interp(v, (0, .10, .22, .42, .72, 1), (6, 12.5, 14.2, 12.6, 18, 25.5)) * (1 + .10 * fl * w) + p['flare'] * 17 * w ** 1.6
        fold = (2.0 * np.cos(a * 9 + a0) + 1.1 * np.cos(a * 5 - a0)) * w ** .8 * p['wave']
        x = (r * .92 + fold) * np.cos(a) - p['blow'] * 22 * w ** 1.7 + 1.3 * np.sin(a0 - v * 5) * w * p['wave']
        y = TOP * (1 - v) + (2.2 * np.cos(a * 4 + a0) * p['wave'] + 6 * p['flare'] * (.4 + np.cos(a * 3 + a0))) * w ** 3 + 4 * p['blow'] * w ** 2 * (np.cos(a) < 0)
        return at((x, y, (r + fold) * np.sin(a)))
    def cloth(u, v):
        d = abs(u - .5) + .012 * np.sin(v * 9)
        if d < .055 + .05 * v: return 'under'
        if d < .085 + .05 * v: return 'gold'
        return 'robe'
    torn = rags(13, 4, .13); reach = lambda u: torn(u) + .05
    if p['glow'] > 0:                          # light that lifts him
        for i in range(5):
            w = i * 2.51 + a0; q = at((13 * np.cos(w), 3, 13 * np.sin(w)))
            wisp(c, q * (1, 0, 1) + (0, 0, 0), 13 + 8 * p['glow'] + 4 * np.sin(a0 + i), 5.4 * p['glow'], (-6 * p['blow'], 0), p['phase'] + i * .3, 3)

    # the staff grew in a churchyard; a light sits in its crook
    fh = o * (1, .8, 1) + np.array(p['handF'], float); S = rot('z', -p['staff'][0]) @ rot('x', p['staff'][1]); st = lambda v: fh + S @ np.array(v, float)
    butt, head = -44, 40
    c.tube([st((0, butt, 0)), st((1.0, butt * .45, .5)), st((-.8, 0, 0)), st((.8, head * .55, -.4)), st((-1.5, head, 0))], [1.5, 2.0, 1.8, 2.1, 2.3], 'wood')
    crook = [st((-1.5 + 11.0 * k * np.sin(w) , head + 12 - 12.0 * k * np.cos(w), 0)) for w, k in zip(np.linspace(0, 4.9, 15) * -1, np.linspace(1, .86, 15))]
    c.tube(crook, [2.3, 2.2, 1.9, 1.5, .8], 'wood')
    for i, l in ((3, 5), (6, 6), (9, 4.5)): d = crook[i] - st((-1.5, head + 12, 0)); d /= np.linalg.norm(d); c.tube([crook[i], crook[i] + d * l + np.array([-.6, .8, 0])], [1.3, .4], 'wood')
    c.tube([st((-.6, 5 + .5, 0)), st((-.4, 9, 0))], [2.7], 'gold'); c.tube([st((-1.4, head - 3, 0)), st((-1.5, head, 0))], [2.9], 'gold')
    orb = st((-1.5, head + 12, 0)); k = p['orb']
    if k > .12:
        if k > .5: wisp(c, orb + np.array([0, -2, 0]), 15 * k + 3, 4.4 * min(k, 1.2), (-4 * p['blow'], 0), p['phase'], 2)
        c.blob(orb + c.toward(5), 3.0 + 2.4 * min(k, 1.4), 'orb')

    def hand(q, e, up, mat='bone', grip=False):
        c.blob(q, (3.0, 3.0, 2.8), mat)
        side = np.cross(e, (0, 0, 1)); side /= np.linalg.norm(side) + 1e-6
        if grip:
            for z in (-2.4, 0, 2.4): c.tube([q + np.array([2.4, z, 1]), q + np.array([3.4, z - .3, 3.4]), q + np.array([.6, z - .6, 4.2])], [1.2, 1.1], mat)
            return
        for i, s in enumerate((-1.5, -.5, .5, 1.5)):
            k1 = q + e * 4 + side * 1.9 * s + np.array([0, 0, .8]); d = lerp(e, np.array([.1, 1, 0]), up); d = d / np.linalg.norm(d)
            c.tube([q + e * 1.5 + side * 1.2 * s, k1, k1 + d * 5.0 + side * .9 * s * (1 + up)], [1.15, 1.25, .7], mat); c.blob(k1, 1.35, mat)
        c.tube([q + np.array([0, 0, 1.5]), q + e * 2 + side * 3.6 + np.array([0, 0, 2])], [1.1, .8], mat)

    def sleeve(target, s, grip):
        sh = at((0, low(53), 11.5 * s)); target = np.array(target, float)
        el, wrist = ik(sh, target, 19, 19, (-.6, -.9, .5 * s))
        pts = np.array(bezier([sh, lerp(sh, el, .9), lerp(el, wrist, .75)], 10)); d = np.gradient(pts, axis=0); d /= np.linalg.norm(d, axis=1, keepdims=True); cut = rags(5, 20 + s, .14)
        def tube(u, v):
            q = np.array([np.interp(v * 9, range(10), pts[:, k]) for k in range(3)]); e = np.array([np.interp(v * 9, range(10), d[:, k]) for k in range(3)])
            n1 = np.cross(e, (0, 0, 1)) + 1e-6; n1 = n1 / np.linalg.norm(n1); n1 = n1 * np.sign(n1[1] + 1e-6); n2 = np.cross(e, n1); a = 2 * np.pi * u; r = 5.4 + 4.2 * v ** 2
            hang = -7.5 * v ** 2 * max(-np.cos(a), 0)             # the lower edge hangs
            return q + r * (np.cos(a) * n1 + np.sin(a) * n2) + np.array([0, hang, 0])
        c.tube([lerp(el, wrist, .1), wrist], [1.7, 1.5], 'bone')
        sheet(c, tube, 22, 10, lambda u, v: 'gold' if v > .84 else 'robe', 'lining', lambda u, v: v < cut(u) + .06)
        e = wrist - el; e /= np.linalg.norm(e) + 1e-6
        if grip: hand(wrist, e, 0, grip=True)
        else: hand(wrist + e, e, p['palm'])
        return wrist + e * 6
    far = sleeve(fh + np.array([-3, 0, 0]), -1, True)

    # collar behind the head, robe, mantle
    neck = at((1.5, TOP, 0))
    hw = 1 - .35 * fl
    def collar(u, v):
        a = np.radians(lerp(62, 298, u)); r = lerp(7.5, 17.5, v ** .8) * hw; back = -np.cos(a)
        return at((r * np.cos(a) * .85 - 1.5 - 4 * v * back, TOP - 4 + (19 + 7 * max(back, 0) + 5 * abs(np.sin(a)) ** 8) * v * (1 - .5 * fl), r * np.sin(a) * 1.08))
    sheet(c, collar, 30, 9, 'cape', 'under', lambda u, v: v < .90)
    edge = [collar(u, .90) for u in np.linspace(0, 1, 25)]; c.tube(edge, [1.1], 'gold')
    sheet(c, robe, 78, 26, cloth, 'lining', lambda u, v: v < reach(u))
    scallop = lambda u: .80 + .20 * abs(np.cos(u * np.pi * 8)) ** .7
    def mantle(u, v):
        a = 2 * np.pi * u - np.pi; r = np.interp(v, (0, .35, .7, 1), (6.5, 14.5, 18.6, 20.6)) * hw + .8 * v * np.cos(a * 8)
        return at((r * np.cos(a) * .84 - 2.5 * p['blow'] * v, TOP + 1.5 - 17.5 * (1 - .4 * fl) * v ** 1.35 - 1.0 * np.cos(a) * v, r * np.sin(a) * 1.04))
    sheet(c, mantle, 64, 14, lambda u, v: 'gold' if v > scallop(u) - .15 else 'cape', 'lining', lambda u, v: v < scallop(u))
    c.blob(at((14.0 * hw, TOP - 7, 0)), (1.8, 2.7, 2.7), 'gold', R=T); c.blob(at((15.4 * hw, TOP - 7, 0)), (1.2, 1.7, 1.7), 'gem', R=T)

    # the skull
    F = T @ rot('y', -p['face']) @ rot('x', p['tilt']) @ rot('z', -p['nod']); g = 1.12
    hc = neck + T @ np.array([3.2 + 5 * fl, 15.0 - 5.5 * fl, 0]); h = lambda v: hc + F @ (np.array(v, float) * g)
    if fl < .4: c.tube([neck + np.array([0, -2, 0]), h((-2.5, -6, 0))], [2.8, 2.6], 'bone')
    j = p['jaw']; J = F @ rot('z', -34 * j); m = lambda v: h((-3.5, -3.5 - 3.0 * j, 0)) + J @ (np.array(v, float) * g)
    c.blob(h((2.6, -4.6 - 2 * j, 0)), np.array((5.4, 3.6 + 3.2 * j, 5.6)) * g, 'hole', R=F)
    c.tube([m((0, -1, -6.6)), m((3.0, -5.2, -5.6)), m((10.0, -6.4, -2.6)), m((10.8, -6.4, 0)), m((10.0, -6.4, 2.6)), m((3.0, -5.2, 5.6)), m((0, -1, 6.6))], [1.6, 2.1, 2.5, 2.7, 2.5, 2.1, 1.6], 'bone')
    c.blob(h((-1.6, 4.0, 0)), np.array((11.2, 10.0, 10.2)) * g, 'bone', R=F)
    c.blob(h((4.6, -1.4, 0)), np.array((6.0, 4.6, 6.6)) * g, 'bone', R=F)
    for s in (-1, 1): c.blob(h((5.0, -.6, 6.0 * s)), np.array((3.2, 2.0, 2.4)) * g, 'bone', R=F)      # cheekbones
    ink = hexc('1c1028')
    for z in (-4.4, -2.2, 0, 2.2, 4.4):
        x = 9.6 - .09 * z * z
        c.tube([h((x, -4.6, z)), h((x + .1, -6.9, z))], [1.45, 1.1], 'page')
        if abs(z) < 3 or j > .5: c.tube([m((x + .6, -5.2, z)), m((x + .8, -3.4, z))], [1.3, .9], 'page')
    c.blob(h((10.2, -.9, 0)), np.array((1.6, 2.0, 1.3)) * g, 'hole', R=F)
    fierce = p['eyes'] == 'fierce'
    for s in (-1, 1):
        E = F @ rot('x', (20 if fierce else -8) * s)
        c.blob(h((7.6, 3.2, 4.5 * s)), np.array((2.8, 3.9, 3.7)) * g, 'hole', R=E)
        if p['eyes'] != 'shut':
            c.blob(h((9.7, 2.8, 4.3 * s)), np.array((1.4, 2.3 if fierce else 1.8, 2.1 if fierce else 1.7)) * g, 'orb', R=E)
            if p['fire'] > 0: wisp(c, h((10.0, 3.4, 5.2 * s)) + c.toward(3), 10 * p['fire'], 1.9, (-9 * p['fire'], 0), p['phase'] + .4 * s, 1)
        c.tube([h((8.0, 5.4 if fierce else 7.2, 1.2 * s)), h((7.6, 8.0, 4.8 * s)), h((5.4, 7.2, 8.0 * s))], [1.6, 1.7, 1.2], 'bone')
    # the crown is a little too large for him by now
    cr = hc + F @ (np.array([-2.0, 10.8, 0]) * g) + np.array([p['crown'][0], p['crown'][1], 0]); C = F @ rot('z', 7 + p['crown'][2])
    k = lambda v: cr + C @ (np.array(v, float) * g)
    for y in np.linspace(0, 3.4, 4): c.tube([k((9.8 * np.cos(a), y, 9.4 * np.sin(a))) for a in np.linspace(0, 2 * np.pi, 21)], [1.25], 'gold', new=y == 0)
    for i in range(8):
        a = i * np.pi / 4 + .2; ln = (13, 9, 12, 8.5, 11, 8.5, 12, 5)[i]; d = np.array([np.cos(a), 0, np.sin(a)])
        c.tube([k(d * 9.8 * (1, 1, .96) + (0, 2, 0)), k(d * 10.8 + (0, 2 + ln * .5, 0)), k(d * 11.8 + (0, 2 + ln, 0))], [2.7, 1.8, .5], 'gold')
        if ln > 8.6: c.blob(k(d * 11.9 + (0, 2.6 + ln, 0)), 1.35, 'gold')
    c.blob(k((10.4, 2.6, .6)), 2.1 * g, 'gem', R=C)

    # his book lies on the air
    if p['open'] > 0:
        b0 = o * (1, .7, 1) + np.array(p['book'], float); B = rot('y', -28) @ rot('x', 38) @ rot('z', p['turn'])
        for s in (-1, 1):
            D = B @ rot('z', s * (90 - 82 * p['open']))
            l = lambda v: b0 + D @ np.array(v, float)
            c.hull(l((6.2 * s, 0, 0)), slab(6.4, .9, 8.4), 'cover', R=D)
            c.hull(l((5.7 * s, 1.9, 0)), slab(5.6, 1.3, 7.4, .9), 'page', R=D)
            for zz in (-4.6, -1.6, 1.4, 4.4): c.tube([l((2.6 * s, 3.4, zz)), l((8.6 * s, 3.4, zz))], [.55], 'gem' if p['palm'] > .3 else 'cover')
        if p['palm'] > .3: wisp(c, b0 + np.array([0, 3, 0]) + c.toward(2), 13 * p['palm'], 3.8, (0, 0), p['phase'], 2)
    near = sleeve(o * (1, .8, 1) + np.array(p['handN'], float), 1, False)

    if p['guests'] > 0:                       # those who come when he calls
        for i in range(3):
            w = a0 + i * 2.1; q = np.array([6 + 36 * np.cos(w), 58 + 16 * np.sin(w * 1.0 + 1), 34 * np.sin(w)]) + o; r = 4.2 * p['guests']
            spirit(c, q, (-np.sin(w), .3 * np.cos(w + 1), np.cos(w)), r, p['phase'])
    if p['howl'] > 0:                         # and they leave with him
        k = p['howl']; mouth = h((9, -8.0, 0)); way = np.array([1, -.10, .10])
        threads(c, mouth, way, 44 * k, 15, p['phase'], 14)
        for i, (t, y, r) in enumerate(((1.02, 8, 7.0), (.74, -13, 5.8), (.42, 6, 4.4))):
            t = t * min(k, 1.1) + .05 * np.sin(a0 + i * 2); spirit(c, mouth + way * (6 + 46 * t) + np.array([0, y * t + 1.5 * np.sin(a0 + i), 0]) + c.toward(18 + 4 * i), way + np.array([0, y * .02, 0]), r * min(k, 1.1) * (.45 + .55 * t), p['phase'] + i * .3)
    c.cut(H - OY + 6)
    img, twin = c.finish(MATS, front=-1, ember=SOUL)
    ax = axis(c, W, H, OX, OY)
    return img, twin, dict(hilt=ax(fh), tip=ax(orb), off=ax(m((12, -2, 0)) if p['howl'] > 0 or p['fire'] > .6 else near if p['palm'] > .5 else orb))


def frames():
    F = {}
    F['idle'] = []
    for i in range(6):
        t = i / 6; s, k = np.sin(2 * np.pi * t), np.cos(2 * np.pi * t)
        F['idle'].append(pose(phase=t, pos=(0, .5 + .6 * s, 0), nod=1.5 * k, handF=(33, 45 + .6 * s, -17), handN=(13 + .6 * k, 36 + 1.2 * k, 33), book=(24, 40 + 1.8 * k, 27), turn=3 * s, orb=.55 + .08 * s))
    idle = F['idle'][0]
    go = lambda b, **kw: [mix(idle, b, t) | dict(phase=i / 4) | kw for i, t in enumerate((.35, .7, .9, 1))]
    # the staff goes up, and comes down like a bell rope
    lift = pose(pos=(-4, 1, 0), lean=-7, face=36, nod=-4, handF=(30, 62, -15), staff=(-14, 0), orb=1.2, handN=(-4, 40, 36), book=(18, 45, 29), eyes='fierce', jaw=.3, blow=.12)
    F['gather'] = go(lift)
    toll = pose(pos=(5, 0, 0), lean=13, face=26, nod=3, handF=(41, 44, -14), staff=(16, 0), orb=1.5, handN=(8, 26, 38), book=(26, 34, 31), eyes='fierce', jaw=.8, blow=.5, wave=1.5, phase=.2, flare=.14)
    F['cast'] = [toll, toll | dict(phase=.6, orb=1.15), mix(toll, idle, .55) | dict(eyes='fierce', phase=.8)]
    beckon = pose(pos=(-1, 2, 0), lean=-3, face=34, nod=-3, handN=(13, 58, 34), palm=1.0, book=(27, 42, 26), open=1.0, turn=-6, orb=.8, eyes='open', jaw=.35, guests=.7)
    F['call'] = go(beckon)
    greet = beckon | dict(pos=(2, 2, 0), lean=5, handN=(27, 53, 32), guests=1.15, orb=1.0, jaw=.6, phase=.2, book=(27, 36, 26))
    F['come'] = [greet, greet | dict(phase=.5), mix(greet, idle, .6) | dict(guests=.7, phase=.8)]
    # nothing holds him on the ground any more
    rise = pose(pos=(-2, 12, 0), lean=-10, face=36, nod=-8, handF=(30, 50, -20), staff=(-6, 0), orb=1.5, handN=(-9, 58, 36), palm=.9, book=(24, 34, 33), open=1.0, turn=10, eyes='fierce', fire=1.1, jaw=.55, crown=(0, 5.5, -6),
                wave=1.8, flare=.55, blow=.25, glow=1.0)
    F['summon'] = [mix(idle, rise, t) | dict(phase=i / 5, eyes='fierce', palm=pl, fire=f, glow=gl) for i, (t, pl, f, gl) in enumerate(((.25, 0, 0, 0), (.55, .2, .5, .5), (.82, .7, .8, .75), (1, 1, 1.1, 1.0), (1.05, 1, 1.3, 1.1)))]
    howl = pose(pos=(6, 9, 0), lean=15, face=24, nod=-18, handF=(37, 46, -24), staff=(24, 0), orb=1.2, handN=(-6, 34, 40), palm=.2, book=(12, 24, 38), open=1.0, turn=-20, eyes='fierce', fire=.8, jaw=1.1, crown=(-3, 3, 14),
                wave=1.8, flare=.4, blow=1.1, glow=.5, howl=1.1, phase=.1)
    F['erupt'] = [howl, howl | dict(phase=.45, howl=1.25), howl | dict(phase=.8, howl=.8, fire=.5), mix(howl, idle, .5) | dict(howl=0, fire=0, glow=0, eyes='fierce'), mix(howl, idle, .8) | dict(howl=0, glow=0, fire=0)]
    hurt = pose(pos=(-7, 1, 0), lean=-15, face=40, nod=-12, tilt=8, handF=(27, 50, -20), staff=(-20, 0), orb=.3, handN=(14, 48, 38), palm=.4, book=(30, 50, 26), turn=30, eyes='shut', jaw=1.0, crown=(-2, 4, 20), wave=1.6, blow=-.5)
    F['hurt'] = [hurt, mix(hurt, idle, .5) | dict(eyes='shut')]
    # only the crown is still what it was
    d1 = pose(pos=(-3, 0, 0), lean=-2, nod=8, handF=(28, 36, -20), staff=(20, 0), orb=.25, handN=(12, 22, 37), book=(26, 22, 30), open=.6, eyes='shut', jaw=.6, flat=.4, crown=(0, 2, 6), wave=1.4)
    d2 = d1 | dict(flat=.8, handF=(26, 13, -22), staff=(62, 0), handN=(18, 9, 36), book=(30, 7, 32), open=.9, nod=14, crown=(2, .5, 12), pos=(-1, 0, 0), orb=.15, jaw=.3)
    d3 = d1 | dict(flat=1.0, handF=(24, 4, -24), staff=(84, 0), handN=(21, 4, 36), book=(33, 2.5, 34), open=1.0, nod=20, tilt=-8, crown=(3, -1, 16), pos=(0, 0, 0), orb=.0, jaw=.12)
    F['down'] = [mix(hurt, d1, .6) | dict(eyes='shut'), d1, d2, d3]
    F['wind'], F['slash'] = F['gather'], F['cast']           # he has people for that
    return F
