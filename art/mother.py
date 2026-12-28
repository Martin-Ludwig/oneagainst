"""Foundry Mother: a crucible that kept growing after the workers left. She rules the
Cinder Works. The furnace door is her mouth, and it opens when she means it."""
import numpy as np
from raster import Canvas, bezier, ik, mix, rot, slab, hexc, lerp
from cinder import EMBER, FIRE, IRON, R, flame, jet, pose as make

MATS = FIRE | IRON | {
    'pot':   (R('17131f', '2c2638', '494258', '716a82', 'b0aab8'), .5),
    'band':  (R('201828', '3c3244', '5e5468', '8a7e8e', 'c4b4b4'), .4),
    'door':  (R('1c1018', '3a2026', '643630', '945844', 'd09468'), .4),
    'pool':  (R('f86a1c', 'ff9628', 'ffbe46', 'ffe27c', 'fffbd0'), 'glow'),
    'soot':  (R('100c16', '1c1622', '2c2432', '453a48', '6c6068'), .2),
    'apron': (R('4c2818', '804c2c', 'b47c48', 'd8a870', 'f4d8a8'), .2, .05),      # leather, and every spark has left a hole in it
    'strap': (R('38201c', '643c28', '94603c', 'bc8854', 'e4bc88'), .2),
}
W, H, OX, OY = 190, 138, 100, 14
SIZE = (W, H, OX, OY)

BASE = dict(pos=(0, 0, 0), lean=0, face=34, squash=1.0, door=0.0, heat=.6, slosh=0.0, pipes=.5, phase=0.0,
            handN=(24, 20, 42), handF=(24, 38, -36), ladle=(52, 0), eyes='open', lids=.3, burn=0.0, blast=0.0,
            footNF=(17, 0, 19), footFF=(19, 0, -17), footNB=(-18, 0, 19), footFB=(-16, 0, -17), pour=0.0, alive=1.0)


def pose(**kw): return make(BASE, **kw)


def draw(p):
    c = Canvas(W, H, OX, OY, yaw=34, pitch=11, mirror=True)
    q = p['squash']; hot = p['heat']; ph = p['phase']
    T = rot('z', -p['lean'])
    o = np.array([0, 12, 0]) + np.array(p['pos'], float)
    at = lambda v: o + T @ (np.array(v, float) * (1, q, 1))
    fire = 'lava' if hot > .45 else 'coal' if hot > .15 else 'soot'

    def leg(foot, hip, s):                      # bowed, like those of an old stove
        hip = at(hip); foot = np.array(foot, float); out = np.array([np.sign(hip[0]) * .7, 0, s * .7])
        knee = lerp(hip, foot, .42) + out * 5 + (0, 1.5, 0)
        c.tube(bezier([hip, knee, foot + out * .5 + np.array([0, 6, 0]), foot + np.array([0, 3, 0])], 8), [7.5, 6.4, 4.4, 4.2], 'pot')
        c.blob(foot + np.array([1, 2.6, 0]), (5.6, 3.6, 5.2), 'pot')
        for z in (-3.6, 0, 3.6): c.tube([foot + np.array([4.4, 2.2, z]), foot + np.array([7.6, 1.0, z * 1.15])], [1.9, 1.1], 'brass')
    leg(p['footFB'], (-15, 6, -14), -1); leg(p['footFF'], (15, 6, -14), -1)

    # chimneys for a bun
    for i, (x, z, top, r) in enumerate(((-19, -9, 70, 4.6), (-23, 6, 80, 5.2), (-15, 15, 66, 4.2))):
        foot, head = at((x, 40, z)), at((x - 5, top, z * 1.1))
        c.tube([foot, lerp(foot, head, .5), head], [r + 1.4, r, r], 'soot')
        up = T @ rot('z', 5)
        for t in (.70, .985): c.blob(lerp(foot, head, t) + up @ np.array([0, .6, 0]), (r + 1.5, 1.7, r + 1.5), 'band', R=up)
        c.blob(head + up @ np.array([0, 2.2, 0]), (r - .7, 1.3, r - .7), fire if hot > .15 else 'black', R=up)
        if p['pipes'] > .2: flame(c, head + np.array([0, 2, 0]), (9 + 6 * (i == 1)) * p['pipes'] * 1.5, (r - .6) * min(.6 + p['pipes'] * .5, 1.2), (-4, 0), ph + i * .31, 2)

    # arms: the far one with the ladle
    def arm(sh, hand, s):
        sh = at(sh); hand = at(np.array(hand, float) - (0, 12, 0))
        el, hand = ik(sh, hand, 21, 21, (-.5, -.8, .55 * s))
        c.blob(sh, (6.6, 6.6, 5.2), 'brass'); c.blob(sh + np.array([0, 0, 3.4 * s]), (3.8, 3.8, 3), 'band')
        for a, b, r in ((sh, el, 4.6), (el, hand, 4.4)):
            c.tube([lerp(a, b, .14), lerp(a, b, .9)], [r, r], 'band')
            for t in (.36, .66): c.blob(lerp(a, b, t), r + .9, 'soot')
        c.blob(el, 6.0, 'pot')
        return el, hand
    el, far = arm((3, 42, -31), p['handF'], -1)
    a, r = p['ladle']; big, fill = p.get('big', 0.), p.get('fill', 1.)
    D = rot('z', a) @ rot('x', r)
    l = lambda v: far + D @ np.array(v, float)
    c.tube([l((-7, 0, 0)), l((17, 0, 0))], [1.7], 'rust')
    c.blob(far, (5.6, 5.4, 5.4), 'pot')
    for z in (-2.6, .4, 3.4): c.tube([far + np.array([3, 3, z]), far + np.array([5, -2.4, z])], [1.9], 'band')
    if big:                                    # the ladle for whole ships
        c.tube([l((-16, 0, 0)), l((34, 0, 0))], [2.4], 'rust'); q0 = l((40, 0, 0)); Q = rot('z', p.get('tip', 0.)); c.new()
        for k in np.linspace(0, 1, 11): c.blob(q0 + Q @ np.array([0, -15 + 17 * k, 0]), (6 + 10 * k ** .5, 1.8, 6 + 10 * k ** .5), 'band' if k == 1 else 'pot', R=Q, new=k == 1)
        c.blob(q0 + Q @ np.array([0, 2.6, 0]), (13.6, 1.6, 13.6), 'soot', R=Q); c.blob(q0 + Q @ np.array([-15, 2, 5]), (4.4, 1.6, 4), 'band', R=Q)
        if fill > .05: c.blob(q0 + Q @ np.array([0, 3.2, 0]), (13 * min(1, .35 + .7 * fill), 2 + 1.6 * fill, 13 * min(1, .35 + .7 * fill)), 'pool', R=Q)
        if fill > 1: [c.tube([q0 + Q @ np.array([15 * np.cos(t), 2, 15 * np.sin(t)]), q0 + Q @ np.array([16.4 * np.cos(t), -4, 16.4 * np.sin(t)]), q0 + Q @ np.array([15 * np.cos(t), -6 - n, 15 * np.sin(t)])], [2.4, 2, 2.6], 'lava') for t, n in ((.4, 9), (1.4, 14), (2.5, 7))]
    else:
        c.new()
        for k in np.linspace(0, 1, 9): c.blob(l((23, 0, 0)) + np.array([0, -9 + 10 * k, 0]), (3.4 + 5.2 * k ** .5, 1.4, 3.4 + 5.2 * k ** .5), 'band' if k == 1 else 'pot', new=k == 1)
        c.blob(l((23, 0, 0)) + np.array([0, 1.6, 0]), (6.8, 1.5, 6.8), {'lava': 'pool'}.get(fire, fire))
    if p['burn'] and hot > .45 and not big: flame(c, l((23, 0, 0)) + np.array([0, 1.5, 0]), 14 + 6 * p['burn'], 5.6, (-7 * p['burn'], 0), ph + .4, 3)

    # the pot
    c.blob(at((0, 26, 0)), (33.5, 27 * q, 33.5), 'pot', R=T)
    c.new()
    for k in np.linspace(0, 1, 10):
        rr = 29.5 - 2.6 * np.sin(np.pi * k) + 1.0 * k
        c.blob(at((0, 42 + 13 * k, 0)), (rr, 1.8, rr), 'pot', R=T, new=False)
    c.blob(at((0, 38.5, 0)), (32.4, 2.2, 32.4), 'band', R=T)
    c.blob(at((0, 57, 0)), (34, 3.6, 34), 'band', R=T)
    c.blob(at((0, 60.4, 0)), (30, 1.6, 30), 'soot', R=T)
    # what boils in her head, and what runs over
    s = p['slosh']
    c.blob(at((0, 60.6, 0)), (28, 2.6, 28), {'lava': 'pool'}.get(fire, fire), R=T @ rot('z', 5 * s))
    if hot > .15:
        for i, (x, z, r0) in enumerate(((8, 12, 5), (-6, 18, 4), (14, -6, 4.4), (-10, -4, 5), (2, 4, 3.6))):
            f = (ph + i * .37) % 1
            c.blob(at((x, 61 + 2.2 * np.sin(np.pi * f), z)), (r0 * (.6 + .5 * f), 3.2 * np.sin(np.pi * f) + .6, r0 * (.6 + .5 * f)), 'lava', R=T)
        for i, (a0, ln, w) in enumerate(((52, 17, 2.2), (66, 9, 1.8), (0, 6, 2.0), (-46, 11, 2.0), (112, 13, 2.0))):
            a0 += p['face']; d = np.array([np.cos(np.radians(a0)), 0, np.sin(np.radians(a0))])
            ln = ln * (.7 + .5 * hot) + 12 * p['pour'] * (i < 2)
            c.tube([at(d * 30 + (0, 60.5, 0)), at(d * 34.6 + (0, 58, 0)), at(d * 34.0 + (0, 54, 0)), at(d * (31.0 + 1.6 * (ln > 14)) + (0, 58 - ln, 0))], [w, w * 1.1, w * .7, w * 1.15], 'lava' if hot > .45 else 'coal')
    if p['pipes'] > .8:      # she loses her temper
        for i, (x, z) in enumerate(((10, 8), (-6, 14), (-2, -12))):
            flame(c, at((x, 60, z)), (17 + 8 * (i == 1)) * (p['pipes'] - .4), 7, (-5, 0), ph + i * .29, 3)

    # the face looks a little towards the viewer
    F = T @ rot('y', -p['face'])
    f = lambda v: at((0, 0, 0)) + F @ (np.array(v, float) * (1, q, 1))
    y0 = 20
    c.hull(f((26, y0, 0)), slab(9, 16, 18.5, 7), 'band', R=F)
    c.hull(f((30.2, y0, 0)), slab(5.6, 13.0, 15.5, 5.5), 'soot', R=F)
    c.hull(f((31.0, y0, 0)), slab(5.6, 11.6, 14.0, 5), fire if p['door'] > .12 else 'coal' if hot > .15 else 'soot', R=F)
    if p['door'] > .3 and hot > .45:    # deep inside it is white
        c.blob(f((36.0, y0 - 2, 0)), (1.4, 6 + 2.5 * p['door'], 9 + 2 * p['door']), 'lava', R=F)
    for i, z in enumerate((-9.5, -3.2, 3.2, 9.5)):   # the grate hangs from above like teeth
        L = 8.5 if i in (1, 2) else 6.5
        c.tube([f((37.0, y0 + 11.5, z)), f((37.6, y0 + 11.5 - L, z))], [2.5, .8], 'band')
    hinge = f((36.4, y0 - 11.8, 0)); O = F @ rot('z', -96 * p['door'])
    g = lambda v: hinge + O @ (np.array(v, float) * (1, q, 1))
    c.hull(g((1.6, 11.6, 0)), slab(1.7, 11.6, 14.4, 5), 'door', R=O)
    c.hull(g((2.2, 11.6, 0)), slab(1.7, 1.6, 14.8, .8), 'band', R=O)
    c.hull(g((2.2, 2.4, 0)), slab(1.7, 1.5, 13.0, .8), 'band', R=O)
    if p['door'] < .75:
        for z in (-8.4, -2.8, 2.8, 8.4):             # what shines through the slits is a grin
            c.hull(g((2.0, 17.2, z)), slab(1.7, 2.9, 1.5, .6), fire if hot > .15 else 'black', R=O)
            c.hull(g((2.0, 7.0, z)), slab(1.7, 2.4, 1.5, .6), 'coal' if hot > .15 else 'black', R=O)
    for z in (-10, 10): c.tube([hinge + F @ np.array([.4, 0, z - 2.5]), hinge + F @ np.array([.4, 0, z + 2.5])], [2.2], 'brass')
    c.blob(g((4.6, 20.5, 0)), (1.6, 1.3, 4.6), 'brass', R=O)

    if p.get('apron'):                         # tied on below the furnace door
        G = lambda a_, y, r_: at(rot('y', -p['face'] - a_) @ np.array([r_, 0, 0]) + (0, y, 0)); A_ = np.arange(-78, 78.1, 6); rim = lambda a_, y: 28 + 9.5 * np.exp(-(a_ / 34) ** 4) + (8 - y) * .10
        for y in np.arange(8.4, -3.9, -1.1): c.tube([G(a_, y, rim(a_, y)) for a_ in A_ if y > -4 + 5 * (abs(a_) / 78) ** 4], [1.5], 'apron', new=y > 8)
        c.tube([G(a_, 9.4, rim(a_, 8) + .6) for a_ in np.arange(-100, 100.1, 6)], [1.9], 'strap'); [c.tube([G(-62, 9, 31), G(-62 + d, 9 + e, 36), G(-62 + d * 1.2, 4 + e, 35)], [2, 1.7], 'strap') for d, e in ((-9, 4), (9, 3))]
        for a_, y, r0 in ((-40, 2.4, 5.), (0, 1.6, 5.4), (40, 2.6, 5.), (66, 1, 3.6)):                    # the holes look like stars
            o_, n_ = G(a_, y, rim(a_, y) + 1.8), rot('y', -p['face'] - a_)
            for u in np.arange(-r0, r0 + .1, .45):
                for v in np.arange(-r0, r0 + .1, .45):
                    t = np.arctan2(v, u); R0 = np.hypot(u, v); R0 <= r0 * (.42 + .58 * abs(np.cos(2.5 * (t - np.pi / 2))) ** 3) and c.mark(o_ + n_ @ np.array([0, v, u]), hexc('ffb040' if hot > .3 else '2c1820') if R0 < r0 * .62 else hexc('5c2c18'), 3)

    # eyes under heavy brows
    for s in (-1, 1):
        E = F @ rot('y', -23 * s)
        e = lambda v: at((0, 0, 0)) + E @ (np.array(v, float) * (1, q, 1))
        c.blob(e((28.2, 47.5, 0)), (3.4, 7.4, 7.4), 'brass', R=E)
        c.blob(e((30.0, 47.5, 0)), (2.6, 5.6, 5.6), 'soot', R=E)
        shut = p['eyes'] == 'shut'
        if not shut:
            c.blob(e((31.2, 47.2, 0)), (2.0, 4.7, 4.7), 'lava', R=E)
            c.dot(e((33.4, 46.8, 0)), 2, 4, hexc('5a1210'))
        low = 1 if shut else p['lids']
        tilt = {'fierce': 24, 'open': -10, 'shut': -4, 'soft': -18}[p['eyes']]
        c.hull(e((31.0, 53.6 - 6.4 * low, 0)), slab(3.6, 2.4 + 3.4 * (low == 1), 7.6, 1.8), 'pot', R=E @ rot('x', -tilt * s))
    for a in range(-80, 130, 15):                       # rivets
        d = rot('y', -a) @ np.array([1., 0, 0])
        if abs(a - p['face']) > 34: c.dot(at(d * 33.2 + (0, 38.8, 0)), 1, 1, hexc('f0c04c'))
        c.dot(at(d * 34.6 + (0, 56.5, 0)), 1, 1, hexc('2c2638'))

    leg(p['footNB'], (-15, 6, 15), 1); leg(p['footNF'], (15, 6, 15), 1)

    # the near arm ends in a fist
    el, near = arm((-2, 42, 32), p['handN'], 1)
    d = near - el; d = d / np.linalg.norm(d)
    if p['burn'] and hot > .45: flame(c, near + np.array([-2, 4, 0]) - d * 3 + c.toward(-6), 20 * p['burn'] + 4, 9, (-8 * p['burn'], 0), ph, 3, .7)
    c.blob(near - d * 5.5, 6.2, 'brass')
    c.hull(near + d * 2.4, slab(8.2, 7.6, 7.4, 4.6), 'pot', R=rot('z', np.degrees(np.arctan2(d[1], d[0]))))
    N = rot('z', np.degrees(np.arctan2(d[1], d[0])))
    for y in (-5, -1.7, 1.7, 5): c.blob(near + d * 2.4 + N @ np.array([7.6, y, 2.6]), (2.6, 2.1, 5), 'band', R=N)
    c.tube([near + N @ np.array([1, 6.6, 6]), near + N @ np.array([7, 5.0, 8])], [2.6, 2.2], 'band')

    if p['blast'] > 0:
        k = p['blast']
        jet(c, f((36, y0 - 1, 0)), rot('y', -6) @ np.array([1, -.05, .10]), 42 * k, 8 * min(k, 1.25), ph, 16)
    c.cut(H - OY + 5)
    img, twin = c.finish(MATS, front=-1, ember=EMBER)
    ax = lambda v: [round(float(t), 1) for t in (lambda s: (s[0] - OX, s[1] - (H - OY)))(c.project(v))]
    return img, twin, dict(hilt=ax(near), tip=ax(near + d * 10 if p['blast'] == 0 else near), off=ax(f((38, y0, 0))))


def frames():
    F = {}
    F['idle'] = []
    for i in range(6):
        t = i / 6; s, k = np.sin(2 * np.pi * t), np.cos(2 * np.pi * t)
        F['idle'].append(pose(phase=t, squash=1 + .018 * s, slosh=.5 * k, door=.05 + .05 * max(s, 0), handN=(24 + k, 20 + 1.2 * s, 42), handF=(24 - k, 39 + 1.4 * k, -36), ladle=(52 + 3 * k, 0)))
    idle = F['idle'][0]
    go = lambda b, **kw: [mix(idle, b, t) | dict(phase=i / 4) | kw for i, t in enumerate((.35, .7, .9, 1))]
    back = pose(pos=(-7, -1, 0), lean=-9, face=44, handN=(-20, 34, 50), handF=(28, 44, -32), ladle=(60, 0), eyes='fierce', lids=.42, burn=.8, slosh=-1.2, footNB=(-24, 0, 19), footFB=(-22, 0, -17), pipes=.65)
    F['wind'] = go(back)
    punch = pose(pos=(7, 0, 0), lean=11, face=22, handN=(50, 46, 24), handF=(16, 48, -36), ladle=(60, 0), eyes='fierce', lids=.35, burn=1, slosh=1.4, door=.25, footNF=(25, 0, 19), footFF=(27, 0, -17), pipes=.7, phase=.2)
    F['slash'] = [punch, punch | dict(phase=.5, burn=.7), mix(punch, idle, .4) | dict(eyes='fierce', phase=.7, burn=0), mix(punch, idle, .75) | dict(burn=0, phase=.9)]
    swing = pose(pos=(-5, 0, 0), lean=-7, face=24, handN=(20, 24, 44), handF=(12, 68, -32), ladle=(104, 0), eyes='fierce', lids=.42, burn=.7, slosh=-1, pipes=.65)
    F['draw'] = go(swing)
    scoop = pose(pos=(7, -1, 0), lean=10, face=36, handN=(8, 24, 46), handF=(42, 36, -14), ladle=(-14, 0), eyes='fierce', lids=.35, burn=1.2, slosh=1.4, door=.2, footNF=(23, 0, 19), footFF=(26, 0, -17), pipes=.7, phase=.3)
    F['stab'] = [scoop, scoop | dict(phase=.6, burn=.8), mix(scoop, idle, .4) | dict(eyes='fierce', phase=.8, burn=0), mix(scoop, idle, .75) | dict(burn=0)]
    # small magic: the door opens a hand's breadth
    ajar = pose(pos=(-3, -.5, 0), lean=-4, face=38, door=.5, heat=.8, handN=(26, 34, 40), handF=(36, 50, -28), ladle=(40, 0), eyes='fierce', lids=.4, slosh=-.6, pipes=.75)
    F['gather'] = go(ajar)
    puff = pose(pos=(5, 0, 0), lean=6, face=30, door=.95, heat=1, blast=.8, handN=(14, 18, 48), handF=(26, 34, -40), ladle=(10, 0), eyes='fierce', lids=.3, slosh=1, pipes=.75, phase=.2)
    F['cast'] = [puff, puff | dict(blast=1.0, phase=.6), mix(puff, idle, .5) | dict(blast=0, eyes='fierce')]
    # the big one: door wide open, arms to the sky, everything boils
    call = pose(pos=(-5, 1, 0), lean=-11, face=38, door=1.0, heat=1, handN=(2, 64, 46), handF=(20, 66, -32), ladle=(66, 0), eyes='fierce', lids=.25, slosh=-.8, pipes=1.25, pour=.8, burn=1.0, squash=1.03)
    F['summon'] = [mix(idle, call, t) | dict(phase=i / 6, eyes='fierce', door=d, burn=b, pipes=v) for i, (t, d, b, v) in enumerate(((.3, .35, 0, .7), (.6, .75, .4, .9), (.85, .95, .7, 1.05), (1, 1, 1, 1.2), (1.03, 1.03, 1.05, 1.3)))]
    F['summon'][4]['phase'] = .92
    roar = pose(pos=(9, -1.5, 0), lean=11, face=28, door=1.08, heat=1, blast=1.45, handN=(6, 16, 52), handF=(22, 30, -46), ladle=(-20, 0), eyes='fierce', lids=.25, slosh=1.6, pipes=1.2, pour=1, squash=.96,
                footNF=(24, 0, 21), footFF=(27, 0, -19), phase=.1)
    F['erupt'] = [roar, roar | dict(blast=1.65, phase=.35), roar | dict(blast=1.2, phase=.7), mix(roar, idle, .4) | dict(blast=0, eyes='fierce', pipes=.7), mix(roar, idle, .75) | dict(blast=0, pipes=.5)]
    hurt = pose(pos=(-6, 1, 0), lean=-14, face=38, door=.3, heat=.6, handN=(20, 38, 50), handF=(34, 58, -36), ladle=(64, 0), eyes='shut', slosh=-2, pipes=.3, pour=.6, footNF=(17, 5, 21), footFF=(20, 4, -19))
    F['hurt'] = [hurt, mix(hurt, idle, .5) | dict(eyes='shut')]
    k1 = pose(pos=(-1, -5, 0), lean=8, door=.55, heat=.4, handN=(24, 14, 46), handF=(34, 22, -38), ladle=(-10, 0), eyes='shut', slosh=1, pipes=.1, footNF=(24, 0, 25), footFF=(26, 0, -22), footNB=(-22, 0, 25), footFB=(-20, 0, -22), squash=.97)
    k2 = pose(pos=(2, -9, 0), lean=17, face=30, door=.85, heat=.1, handN=(26, 7, 48), handF=(38, 10, -38), ladle=(-14, 0), eyes='shut', slosh=1.5, pipes=0, footNF=(28, 0, 28), footFF=(30, 0, -24), footNB=(-22, 0, 27), footFB=(-20, 0, -24), squash=.94)
    F['down'] = [mix(hurt, k1, .6) | dict(eyes='shut'), k1, k2 | dict(heat=.3), k2]
    return F


HOME = dict(apron=True, big=1., fill=0., eyes='soft', lids=.18, heat=.6)            # as she is in her own yard


def at_home():
    """The same moves in an apron and with the large ladle, and what she does only there."""
    F = {k: [q | dict(apron=True, big=1., fill=.0) for q in v] for k, v in frames().items()}; idle = frames()['idle']
    F['idle'] = [q | HOME for q in idle]; up = dict(handF=(16, 70, -34), ladle=(28, 0), lean=-5, eyes='soft', lids=.3, pipes=.8)
    F['ladle'] = [q | HOME | up | dict(fill=f) for q, f in zip(idle, (0., .2, .4, .6, .8, 1.))]                            # it fills in ten seconds
    F['spill'] = [q | HOME | up | dict(fill=1.4, tip=t, eyes='open', lids=.1) for q, t in zip(idle, (10, 18, 10))]
    F['laid'] = [q | HOME | dict(handF=(30, 13, -40), ladle=(-4, 0), handN=(16, 16, 40), lean=3, pipes=.3, fill=0.) for q in idle]
    F['sit'] = [q | HOME | dict(pos=(0, -10, 0), big=0., ladle=(20, 0), handF=(26, 30, -34), handN=(24, 24, 40), footNF=(46, 2, 24), footFF=(48, 2, -14), footNB=(24, 0, 28), footFB=(22, 0, -24), pipes=.3) for q in idle]
    F['hum'] = [q | dict(eyes='shut') for q in F['sit']]; return F
